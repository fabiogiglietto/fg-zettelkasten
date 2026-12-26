"""Per-paper comprehension: full PDF text -> structured summary (Claude/Opus).

The structured summary is the *shared artifact* written to data/summaries/ — it
is what a future research-radio refactor will consume as a scaffold. The raw
PDF text is transient (cached in data/.cache/, gitignored) and never committed:
Paperpile publisher PDFs are not redistributable.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from .claude_client import json_obj
from .grounding import ANCHORED_FIELDS


_SUMMARY_SYSTEM = """\
You are a research analyst writing a structured summary of an academic paper \
for a Zettelkasten knowledge base. The summary is a shared artifact: it must \
stand on its own as a faithful, transformative digest of the paper — never a \
verbatim copy.

Read the source carefully and return ONLY a JSON object, no prose or markdown \
fences, with these fields:
  "abstract"      : a 2-4 sentence plain-language overview of the paper.
  "key_claims"    : array of the paper's central claims or theses.
  "methods"       : array describing the methods, data, or approach used.
  "findings"      : array of the main empirical or analytical findings.
  "contributions" : array of what the paper contributes to its field.
  "limitations"   : array of limitations, caveats or scope conditions the
                    paper itself states (empty if it states none).
  "framing"       : 1-3 sentences on the paper's theoretical or disciplinary
                    framing — the conversation it positions itself within.

Be specific and concrete: name methods, datasets, and figures where the source \
gives them. Every statement must be supported by the source: when a detail is \
not in the text, leave it out rather than infer it. When working from an \
abstract only, summarise what is stated and do not invent detail."""

# Appended when the source is page-marked full text: each item of the three
# anchored fields becomes an object carrying the page and a verbatim quote,
# which `grounding` then looks up in the text.
_ANCHOR_INSTRUCTIONS = """

The full text is split into pages, each opening with a marker such as [p. 7]. \
Each item of "key_claims", "methods" and "findings" must be an object, not a \
string:
  {"text": "<the item, in your own words>",
   "page": <number of the page that supports it>,
   "quote": "<6-25 consecutive words copied exactly from that page>"}
The quote is the evidence for the item: copy it character for character from \
the text, without ellipses or edits. If no single passage supports an item, \
use "page": null and "quote": "". The other fields stay plain strings or \
arrays of strings. The middle of a very long paper may be omitted; do not \
summarise what you were not given."""

_RETRY_NOTE = """

Your previous answer quoted passages that are not in the text:
{failures}
Answer again with the complete JSON object. Copy every quote exactly from the \
page you cite, or drop the claim if the text does not support it."""

_RETRY_NO_ANCHORS = """

Your previous answer gave no page and verbatim quote for its key_claims, \
methods and findings. Answer again with the complete JSON object, every item \
of those three fields an object with "text", "page" and a "quote" copied \
exactly from that page."""


def _retry_note(report: dict) -> str:
    if not report["unverified"]:
        return _RETRY_NO_ANCHORS
    failures = "\n".join(f'- "{u["quote"]}"' for u in report["unverified"])
    return _RETRY_NOTE.format(failures=failures)


def _effective_ratio(summary: dict, report: dict) -> Optional[float]:
    """The grounding ratio, counting a summary with nothing checkable as 0.

    A full-text summary whose items carry no usable quote (plain strings, null
    pages, quotes too short to check) has not been grounded at all; it must
    be retried and flagged like one whose quotes failed. Only a summary with
    no items in the anchored fields has nothing to ground (None).
    """
    if report["ratio"] is not None:
        return report["ratio"]
    if any(summary.get(field) for field in ANCHORED_FIELDS):
        return 0.0
    return None

# Below this share of verified quotes the summary is re-asked once and, if it
# is still below, flagged (summary["grounding"]["flagged"]).
DEFAULT_MIN_GROUNDING = 0.7


def _split_anchors(summary: dict) -> dict:
    """Turn anchored items into plain strings plus a parallel `evidence` map.

    The anchored fields stay arrays of strings — research-radio and the Slack
    digest read them that way — and `summary["evidence"][field][i]` holds the
    page and quote of item i (None when the item had no anchor).
    """
    evidence: dict[str, list] = {}
    for field in ANCHORED_FIELDS:
        items, anchors = [], []
        for item in summary.get(field) or []:
            if isinstance(item, dict):
                text = str(item.get("text") or "").strip()
                if not text:
                    continue
                try:
                    page = int(item.get("page"))
                except (TypeError, ValueError):
                    page = None
                quote = str(item.get("quote") or "").strip()
                items.append(text)
                anchors.append(
                    {"page": page, "quote": quote} if page and quote else None
                )
            else:
                items.append(str(item))
                anchors.append(None)
        summary[field] = items
        evidence[field] = anchors
    summary["evidence"] = evidence
    return summary


def _drop_quotes(summary: dict) -> None:
    """Remove the verbatim quotes once they have been checked.

    Summaries are committed to a public repo and read by research-radio, and
    publisher PDFs are not redistributable: only the page and the `verified`
    flag are kept. The quotes live in memory just long enough for
    `grounding.verify` and the retry prompt.
    """
    for anchors in (summary.get("evidence") or {}).values():
        for anchor in anchors:
            if anchor:
                anchor.pop("quote", None)
    for failure in (summary.get("grounding") or {}).get("unverified", []):
        failure.pop("quote", None)


def summarize_paper(
    paper,
    pdf_text: Optional[str],
    claude,
    model: str,
    text_source: Optional[str] = None,
    min_grounding: float = DEFAULT_MIN_GROUNDING,
) -> dict:
    """Produce a structured summary dict for one paper.

    `pdf_text` is None when no PDF was found -> abstract-only summary.
    Returns a dict with at least: key_claims, methods, findings,
    contributions, framing, pdf_source ("drive" | "abstract_only").

    From page-marked full text (`fulltext`), the summary also carries
    `evidence` (page + verbatim quote per claim, method and finding),
    `limitations`, `text_source` (which source served the text) and a
    `grounding` report from `grounding.verify`. The quotes themselves are
    dropped after the check (`_drop_quotes`): only pages are stored. A summary whose quotes are
    mostly not in the text is re-asked once; if it is still below
    `min_grounding` it is kept but flagged.
    """
    from . import fulltext, grounding

    pdf_source = "drive" if pdf_text else "abstract_only"
    anchored = fulltext.is_marked(pdf_text)

    header = [
        f"Title: {paper.title}",
        f"Authors: {', '.join(paper.authors) or 'unknown'}",
        f"Published: {paper.date_published or 'unknown'}",
    ]
    if pdf_text:
        body = f"Full extracted PDF text follows:\n\n{pdf_text}"
    else:
        body = (
            "No PDF was available — summarise from the abstract only:\n\n"
            f"{paper.abstract or '(no abstract provided)'}"
        )
    prompt = "\n".join(header) + "\n\n" + body
    system = _SUMMARY_SYSTEM + (_ANCHOR_INSTRUCTIONS if anchored else "")

    def ask(extra: str = "") -> dict:
        summary = json_obj(
            claude.complete_json(
                model=model,
                system=system,
                prompt=prompt + extra,
                max_tokens=32000,
            )
        )
        # The caller persists this to data/summaries/ and reads it from cache
        # ever after, so an off-shape reply must fail loudly rather than be
        # coerced to an empty summary that is cached — and never regenerated —
        # for good.
        if not summary:
            raise ValueError(
                f"summary for {paper.bibtex_key} came back malformed; not caching it"
            )
        return summary

    summary = ask()
    if anchored:
        summary = _split_anchors(summary)
        report = grounding.verify(summary, pdf_text)
        ratio = _effective_ratio(summary, report)
        if ratio is not None and ratio < min_grounding:
            print(f"  grounding: {paper.bibtex_key} {ratio:.0%} verified — "
                  f"asking again")
            try:
                retry = _split_anchors(ask(_retry_note(report)))
            except Exception as exc:  # noqa: BLE001 - keep the first summary
                # A malformed or failed retry must not lose a usable first
                # summary, nor abort the run it is part of.
                print(f"  grounding: retry failed for {paper.bibtex_key} ({exc}); "
                      "keeping the first summary")
            else:
                retry_report = grounding.verify(retry, pdf_text)
                retry_ratio = _effective_ratio(retry, retry_report)
                if (retry_ratio or 0) > ratio:
                    summary, report, ratio = retry, retry_report, retry_ratio
        if ratio is not None and ratio < min_grounding:
            report["flagged"] = True
        print(f"  grounding: {paper.bibtex_key} "
              f"{report['verified'] + report['relocated']}/{report['anchored']} "
              f"quotes found in the text")
        _drop_quotes(summary)
    summary["pdf_source"] = pdf_source
    if text_source:
        summary["text_source"] = text_source
    return summary


def load_summary(summaries_dir: str, bibtex_key: str) -> Optional[dict]:
    p = Path(summaries_dir) / f"{bibtex_key}.json"
    return json.loads(p.read_text()) if p.exists() else None


def save_summary(summary: dict, summaries_dir: str, bibtex_key: str) -> None:
    d = Path(summaries_dir)
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{bibtex_key}.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False)
    )
