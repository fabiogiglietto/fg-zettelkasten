"""fg-zettelkasten — build a topic-anchored Obsidian Zettelkasten from the toread feed.

Usage:
    python -m src.main refresh-topics
    python -m src.main bootstrap [--limit N]
    python -m src.main summarize
    python -m src.main update [--recluster]
    python -m src.main recluster
    python -m src.main export-site
    python -m src.main retract <bibtex-key> --notice <doi> --date <YYYY-MM-DD>
    python -m src.main check-retractions [--apply]
    python -m src.main slack-test <bibtex-key>
    python -m src.main social-post [--dry-run] [--key <bibtex-key>]

See README.md and the implementation plan for architecture detail.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:  # python-dotenv optional at import time
    pass

ROOT = Path(__file__).resolve().parent.parent


def load_config(path: str = "config.yml") -> dict:
    cfg_path = Path(path)
    if not cfg_path.is_absolute():
        cfg_path = ROOT / cfg_path
    with open(cfg_path) as fh:
        cfg = yaml.safe_load(fh)
    _require_own_config(cfg)
    contact = os.environ.get("CONTACT_EMAIL")
    if contact:
        openalex = cfg.setdefault("supersede", {}).setdefault("openalex", {})
        openalex["mailto"] = openalex.get("mailto") or contact
    return cfg


def _require_own_config(cfg: dict) -> None:
    """Stop a copy of the repo that still carries the original's config.yml.

    Only GitHub Actions says which repo is running; local runs are not checked.
    """
    running = os.environ.get("GITHUB_REPOSITORY")
    named = (cfg.get("skill") or {}).get("repo")
    if running and named and running.lower() != named.lower():
        raise SystemExit(
            f"config.yml describes {named}, but this is {running}. "
            "Edit it for your own kasten first (see README)."
        )


# --- helpers --------------------------------------------------------------


def _abs(rel: str) -> str:
    """Resolve a config-relative path against the project root."""
    p = Path(rel)
    return str(p if p.is_absolute() else ROOT / p)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _drop_skipped(papers: list, cfg: dict) -> list:
    """Drop the papers quarantined in `processing.skip_keys`.

    Applied at the moment a feed is fetched — the single choke point every
    command shares — so a quarantined paper is never summarized, assigned,
    written to a note or posted to Slack by any code path.
    """
    skip = set(cfg.get("processing", {}).get("skip_keys") or ())
    return [p for p in papers if p.bibtex_key not in skip]


def _fetch_feed(cfg: dict) -> list:
    """The toread feed, minus the quarantined keys."""
    from . import feed_client

    return _drop_skipped(feed_client.fetch_feed(cfg["inputs"]["feed_url"]), cfg)


def _fetch_own_publications(cfg: dict) -> list:
    """The own-publications feed, minus the quarantined keys."""
    from . import feed_client

    return _drop_skipped(
        feed_client.fetch_own_publications(cfg["inputs"]["own_publications_url"]),
        cfg,
    )


def _note_url(cfg: dict, bibtex_key: str) -> str | None:
    """Live website URL of a paper's note, for the Slack digest's Full-note link.

    The bibtex key is also the Quartz page slug, so the published URL is just
    `note_base_url/<bibtex_key>` (extensionless — Quartz serves no `.md`).
    Returns None when `slack.note_base_url` is unset so the link is omitted."""
    base = cfg.get("slack", {}).get("note_base_url")
    return f"{base.rstrip('/')}/{bibtex_key}" if base else None


def _claude(cfg: dict):
    """Build the Claude SDK wrapper from config (lazy import keeps --help cheap)."""
    from .claude_client import ClaudeClient

    cc = cfg["claude"]
    return ClaudeClient(
        summary_model=cc["summary_model"],
        reasoning_model=cc["reasoning_model"],
        assign_model=cc.get("assign_model"),
        note_model=cc.get("note_model"),
        structure_model=cc.get("structure_model"),
        effort=cc.get("effort"),
    )


def _slack_wait_expired(entry: dict, max_days: float) -> bool:
    """True once a paper has waited longer than `max_days` for its episode.

    The fallback that lets a paper whose podcast episode never appears still
    be announced. Measured from `last_processed` — when the paper was first
    seen — so the wait does not restart on unrelated re-processing."""
    ts = entry.get("last_processed")
    if not ts:
        return True
    age = datetime.now(timezone.utc) - datetime.fromisoformat(ts)
    return age.total_seconds() >= max_days * 86400


def _drive_client(cfg: dict):
    """Build a DriveClient from the environment, or None when unavailable.

    The Google-Drive PDF source is optional: without it papers fall back to
    abstract-only summaries rather than failing the run.
    """
    creds = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    folder = os.environ.get("GOOGLE_DRIVE_FOLDER_ID")
    if not creds or not folder or not Path(creds).exists():
        print("WARN: Google Drive not configured — using abstract-only summaries")
        return None
    # The team fork also searches team-toread's Slack-inbox Drive folder, where
    # team-submitted PDFs are uploaded (separate from the Paperpile folder).
    folders = [folder]
    inbox_folder = os.environ.get("SLACK_INBOX_DRIVE_FOLDER_ID")
    if inbox_folder:
        folders.append(inbox_folder)
    # Paperpile syncs each folder's PDFs to its own Drive folder, so papers in
    # the Classics folder (toread `_classic`) have their PDFs apart from To Read.
    classics_folder = os.environ.get("CLASSICS_DRIVE_FOLDER_ID")
    if classics_folder:
        folders.append(classics_folder)
    try:
        from .drive_client import DriveClient

        return DriveClient(creds, folders)
    except Exception as exc:  # noqa: BLE001 - Drive is optional, never fatal
        print(f"WARN: could not initialise Drive client ({exc}) — abstract-only")
        return None


def _pdf_source(cfg: dict):
    """The PDF-text source for toread papers: Paperpile API, then Drive.

    The Paperpile API looks a paper up by its citekey (the feed's join key),
    so it needs no filename matching. It is used only when `paperpile.enabled`
    is set in config.yml and PAPERPILE_API_KEY is in the environment; the
    Drive client stays as the fallback (and is the only source for papers not
    in Paperpile, such as Slack suggestions). Returns None when neither is
    available, which means abstract-only summaries.
    """
    sources = []
    if (cfg.get("paperpile") or {}).get("enabled"):
        key = os.environ.get("PAPERPILE_API_KEY")
        if key:
            from .paperpile_client import PaperpileClient

            sources.append(("paperpile", PaperpileClient(key)))
        else:
            print("WARN: paperpile.enabled but PAPERPILE_API_KEY unset — Drive only")
    drive = _drive_client(cfg)
    if drive is not None:
        sources.append(("drive", drive))
    if not sources:
        return None
    from .paperpile_client import ChainedPdfSource

    return ChainedPdfSource(sources)


def _pdf_text(cfg: dict, drive, paper):
    """Extracted full PDF text for `paper` (see `_pdf_text_and_source`)."""
    return _pdf_text_and_source(cfg, drive, paper)[0]


def _pdf_text_and_source(cfg: dict, drive, paper) -> tuple:
    """(page-marked full text, source name) for `paper`; (None, None) if none.

    Own publications carry an `open_access_pdf_url` (the green-OA PDF resolved
    from ORA) and are fetched directly (source `oa_pdf`); toread papers use
    `drive`, the source built by `_pdf_source` (Paperpile API, then the
    Paperpile Drive folder). The text is cached transiently in data/.cache/
    under a v2 header line naming the source (`fulltext.to_cache`); a cache file
    without it predates page markers and is fetched again.
    """
    from . import fulltext

    cache_dir = Path(_abs(cfg["paths"]["cache_dir"]))
    cache_file = cache_dir / f"{paper.bibtex_key}.txt"
    if cache_file.exists():
        cached = fulltext.from_cache(cache_file.read_text(encoding="utf-8"))
        if cached is not None:
            return cached
    max_chars = cfg["claude"].get("max_pdf_chars", 250000)

    text, source = None, None
    oa_pdf_url = (paper.academic or {}).get("open_access_pdf_url")
    if oa_pdf_url:
        from .pdf_fetcher import pdf_text_from_url

        text = pdf_text_from_url(oa_pdf_url, max_chars=max_chars)
        source = "oa_pdf" if text else None
    if text is None and drive is not None:
        if hasattr(drive, "get_pdf_text_with_source"):
            text, source = drive.get_pdf_text_with_source(paper, max_chars=max_chars)
        else:
            text = drive.get_pdf_text(paper, max_chars=max_chars)
            source = "drive" if text else None

    if text:
        # Some malformed PDFs yield lone surrogate code points that cannot be
        # UTF-8 encoded — neither for the cache file nor the Claude API request.
        text = text.encode("utf-8", "ignore").decode("utf-8")
        cache_dir.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(fulltext.to_cache(text, source), encoding="utf-8")
    return text, source


def _hold_pdfless_suggestions(cfg: dict, drive, papers: list, summaries_dir):
    """Split `papers` into (to summarize, held): Slack suggestions without PDF text.

    toread accepts a Slack suggestion only with its PDF, so its note must come
    from the full text. A suggestion that still needs a summary but whose PDF
    text cannot be found (Drive folder unset or unshared, filename mismatch) is
    held instead of being summarized from the abstract: no summary and no state
    entry, so the next run tries again. Active only when
    `slack.require_pdf_for_suggestions` is set. The text fetched here is cached
    in data/.cache, so the summarizer's own call costs nothing extra.
    """
    if not (cfg.get("slack") or {}).get("require_pdf_for_suggestions"):
        return list(papers), []
    from . import summarizer

    keep, held = [], []
    for paper in papers:
        if (paper.is_slack_suggestion
                and summarizer.load_summary(summaries_dir, paper.bibtex_key) is None
                and not _pdf_text(cfg, drive, paper)):
            held.append(paper)
        else:
            keep.append(paper)
    if held:
        keys = ", ".join(p.bibtex_key for p in held)
        print(f"WARN: holding {len(held)} Slack suggestion(s) with no PDF text: {keys}")
        _alert_held_suggestions(held)
    return keep, held


def _alert_held_suggestions(held: list) -> None:
    """One ops message naming every held suggestion. Never raises."""
    token = os.environ.get("SLACK_BOT_TOKEN")
    channel = os.environ.get("OPS_SLACK_CHANNEL")
    if not (token and channel):
        print("  (no SLACK_BOT_TOKEN / OPS_SLACK_CHANNEL — alert not posted)")
        return
    from . import slack_client

    lines = [
        f":rotating_light: {len(held)} Slack suggestion(s) held: no PDF text "
        "found, so no note was built from the abstract. Check that the PDF is "
        "in the Slack-inbox Drive folder (named `<bibkey> - …`) and that this "
        "repo's service account can read it. Retried on every run."
    ]
    for p in held:
        link = f" (<{p.slack_permalink}|Slack>)" if p.slack_permalink else ""
        lines.append(f"• `{p.bibtex_key}` {p.title or '(untitled)'}{link}")
    slack_client.post_ops(token, channel, "\n".join(lines))


def _summarize(cfg: dict, drive, paper, claude) -> dict:
    """Summarize `paper` from its page-marked full text, or its abstract.

    The one entry point for a new summary, so every path (bootstrap,
    summarize, update, own papers, resummarize) anchors and grounds it the
    same way. A summary whose quotes are mostly not in the text is flagged by
    the summarizer; the flags are reported to ops once per run
    (`_report_grounding_flags`).
    """
    from . import summarizer

    text, source = _pdf_text_and_source(cfg, drive, paper)
    min_ratio = (cfg.get("grounding") or {}).get(
        "min_ratio", summarizer.DEFAULT_MIN_GROUNDING
    )
    summary = summarizer.summarize_paper(
        paper, text, claude, claude.summary_model,
        text_source=source, min_grounding=min_ratio,
    )
    if (summary.get("grounding") or {}).get("flagged"):
        _GROUNDING_FLAGS.append((paper.bibtex_key, summary["grounding"]))
    return summary


def _new_note_text(cfg: dict, drive, paper, summary: dict, new_ids: set):
    """The full text to write a note from, or None for a summary-only note.

    Only a paper's first note (`id(paper)` in `new_ids`) and only when its
    summary came from full text: a re-render, or an abstract-only paper, gets
    no download. The `summarize` stage runs in a separate workflow run, so the
    text is usually fetched once more here — one fetch per new paper.
    """
    if id(paper) not in new_ids or summary.get("pdf_source") != "drive":
        return None
    return _pdf_text(cfg, drive, paper)


# (bibtex key, grounding report) of each summary flagged during this run.
_GROUNDING_FLAGS: list = []


def _report_grounding_flags() -> None:
    """One ops message naming every summary flagged in this run. Never raises."""
    if not _GROUNDING_FLAGS:
        return
    keys = ", ".join(k for k, _ in _GROUNDING_FLAGS)
    print(f"::warning::grounding below threshold for: {keys}")
    token = os.environ.get("SLACK_BOT_TOKEN")
    channel = os.environ.get("OPS_SLACK_CHANNEL")
    if not (token and channel):
        print("  (no SLACK_BOT_TOKEN / OPS_SLACK_CHANNEL — alert not posted)")
        return
    from . import slack_client

    lines = [
        f":mag: {len(_GROUNDING_FLAGS)} summary(ies) quote passages that are "
        "not in the paper's text, even after one retry. The notes were built; "
        "check them, then `resummarize` if needed."
    ]
    for key, report in _GROUNDING_FLAGS:
        lines.append(
            f"• `{key}` {report['verified'] + report['relocated']}"
            f"/{report['anchored']} quotes found"
        )
    slack_client.post_ops(token, channel, "\n".join(lines))
    _GROUNDING_FLAGS.clear()


def _paper_catalog(papers_path: Path, papers: list) -> dict[str, dict]:
    """`{bibtex key: {title, authors, year}}` for the vault and this run's papers.

    Read from the notes' frontmatter, because older state entries hold no title
    and none holds authors. `papers` (the feed) adds those whose note is not
    written yet, and wins over a note: its metadata is the fresher of the two.
    """
    from . import note_builder, supersede

    catalog = {}
    for path in sorted(papers_path.glob("*.md")):
        fm = supersede.read_frontmatter(path.read_text(encoding="utf-8"))
        if fm.get("title"):
            catalog[path.stem] = {
                "title": fm["title"],
                "authors": fm.get("authors") or [],
                "year": fm.get("year") or "",
            }
    for paper in papers:
        catalog[paper.bibtex_key] = note_builder.paper_metadata(paper)
    return catalog


def _related_papers(
    state: dict, paper_id: str, topics: list[str], catalog: dict[str, dict]
) -> list[dict]:
    """The other papers sharing a topic with `paper_id`, as the note writer sees
    them: `{key, title, authors, year}`. The bibliographic fields are missing
    for a paper `catalog` does not know."""
    wanted = set(topics)
    out = []
    for pid, entry in state["papers"].items():
        if pid == paper_id:
            continue
        if wanted & set(entry.get("topics", [])):
            key = pid.split(":", 1)[-1]
            out.append({"key": key, **catalog.get(key, {})})
    return out


def state_mod_content_hash(abstract: str | None, podcast: bool) -> str:
    """`state.content_hash`, importable at module level for `mark_processed`."""
    from . import state as state_mod
    return state_mod.content_hash(abstract, podcast)


def mark_processed(entry: dict, abstract: str | None, podcast: bool) -> None:
    """Record that `entry`'s note has been rendered at its current content.

    Split out of `cmd_update` so the ordering it encodes is stated once: this
    must run *after* `write_note`, never before. `content_hash` is the only
    signal that a paper still needs re-rendering, and the render loop bails
    for a paper whose summary is missing from disk. Advancing the hash first
    therefore consumes the signal for a paper that was never re-rendered — the
    next run classifies it "unchanged" and never looks at it again, freezing
    the stale note in the vault for good.

    Only a `changed` paper can hit that: the `new` path summarizes on the spot
    when no summary exists, so its render is never skipped. A metadata
    backfill produces exactly `changed` papers, and deleting a junk summary so
    it regenerates is exactly the state that would have been lost.
    """
    entry["podcast_linked"] = podcast
    entry["content_hash"] = state_mod_content_hash(abstract, podcast)
    entry["last_processed"] = _now()


def link_podcast(
    entry: dict, note_path: Path, abstract: str | None, episode: dict | None,
    kind: str | None,
) -> bool:
    """Settle a changed paper whose podcast episode is all that changed.

    `content_hash` covers the abstract and whether an episode exists. When the
    abstract still matches what was last processed, the note's body is current
    and only its podcast link is not, so the link is edited in place
    (`note_builder.apply_podcast`) with no Claude call. Returns False when the
    note needs a full render instead: the abstract changed, or there is no
    usable note on disk.
    """
    from . import note_builder

    known = state_mod_content_hash(abstract, bool(entry.get("podcast_linked")))
    if entry.get("content_hash") != known or not note_path.exists():
        return False
    text = note_path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return False
    note_path.write_text(
        note_builder.apply_podcast(text, episode, kind), encoding="utf-8"
    )
    mark_processed(entry, abstract, episode is not None)
    return True


def refresh_podcast_links(state: dict, papers_path: Path, episodes: dict) -> list[str]:
    """Bring the links in already-linked notes up to date; return the keys changed.

    An episode is linked as soon as it exists, days or weeks before Spotify and
    Apple publish it, and `content_hash` records only *whether* there is one. So
    the episode pages research-radio finds later would never reach the note.
    Compares text on disk, no Claude call. A note that inherited its episode
    from the working paper it replaced is matched by the audio URL. A note not
    linked yet is `link_podcast`'s job, and an inactive one is left alone.
    """
    from . import note_builder, state as state_mod, supersede

    by_audio = {ep["audio_url"]: ep for ep in episodes.values()}
    changed = []
    for pid, entry in state["papers"].items():
        key = pid.split(":", 1)[-1]
        linked = "" if state_mod.is_inactive(entry) else supersede.podcast_url_of(
            papers_path, key
        )
        episode = linked and (episodes.get(pid) or by_audio.get(linked))
        if not episode:
            continue
        path = supersede.note_path(papers_path, key)
        text = path.read_text(encoding="utf-8")
        new_text = note_builder.apply_podcast(text, episode, entry.get("kind"))
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            changed.append(key)
    return changed


def digest_queued(paper, digest_scope: str) -> bool:
    """Whether a newly-seen paper is queued for a #toread digest.

    "all" (fg default) queues every new paper; "team" (mine) queues only team
    Slack submissions — Paperpile-origin papers flow through both kastens and
    fg-zettelkasten already announces them. A classic (toread's `_classic`:
    Paperpile's Classics folder) is never queued: foundational works arrive in
    bulk and would flood the channel, so they get a note and an episode only.
    """
    if paper.is_classic:
        return False
    return paper.is_team_submission if digest_scope == "team" else True


def social_queued(paper) -> bool:
    """Whether a newly-seen paper is queued for a social-media announcement.

    Every new reading-list paper is, except a classic — same reasoning as the
    #toread digest: foundational works arrive in bulk. Own publications never
    reach this: they are processed by a separate path that sets no flag.
    Whether anything is actually posted is decided later, by `social-post`
    (config switch, per-platform tokens, the note being live).
    """
    return not paper.is_classic


def drop_unresolved_rekeys(
    new_papers: list, rekeys: set[str], supersedes_map: dict[str, str]
) -> list:
    """Drop re-keyed papers that supersede resolution did not merge.

    A paper let past the exact-match dedup because it re-keys a placeholder
    note must either supersede that note or fall back to the old skip. Kept as
    an ordinary new paper it would get a second note and a second #toread /
    social announcement — and a hedged or deferred verdict is enough for that.
    It is retried next run (no state entry is written).
    """
    kept = []
    for paper in new_papers:
        if paper.bibtex_key in rekeys and paper.bibtex_key not in supersedes_map:
            print(f"  dedup: {paper.bibtex_key} re-key not merged "
                  f"— skipping until it is")
            continue
        kept.append(paper)
    return kept


def classify_feed_paper(entry: dict | None, new_hash: str) -> str:
    """How `update` should treat one feed paper: new / changed / tombstoned / unchanged.

    Split out of `cmd_update` so the tombstone guard is testable as itself. A
    tombstoned paper is still delivered by the feed — it was merged into its
    published version here, not withdrawn upstream — so its content hash keeps
    moving as episodes appear and abstracts are edited. It must reach neither
    bucket: `new` would re-summarize it and `changed` would re-render its note,
    overwriting the stub with a full paper note again. A retracted paper is
    routed the same way: its note carries a hand-applied retraction banner that
    a re-render would wipe.
    """
    from .state import is_inactive

    if entry is None:
        return "new"
    if is_inactive(entry):
        return "tombstoned"
    if entry.get("content_hash") != new_hash:
        return "changed"
    return "unchanged"


def _resolve_supersedes(
    cfg: dict,
    state: dict,
    new_papers: list,
    claude,
    vault: str,
    papers_dir: str,
    summaries_dir: str,
) -> tuple[
    list, dict[str, str], dict[str, str], list[tuple[str, str]], dict[str, str]
]:
    """Merge each new paper that is the same work as a note already in the vault.

    Returns `(remaining_papers, supersedes_map, inherit_podcast, merged,
    inherit_announcement)`: papers still to be processed normally, a
    `{winner_key: loser_key}` map for the note frontmatter, `{winner_key:
    podcast_url}` for episodes inherited from a superseded note, the `(loser,
    winner)` pairs actually applied, and `{winner_key: loser_paper_id}` for
    winners that must not be announced again.

    A winner inherits the loser's announcement when it is *not* more published
    than the loser and the loser was already posted: that is upstream re-keying
    the same record (a `noauthor_undated-xx` key replaced once Paperpile's
    metadata is fixed), not a version of record, and re-announcing it would
    post the same paper twice on #toread and every social platform.

    Runs *before* summarization deliberately: a paper about to become a
    tombstone must not cost a full-PDF summary first. The consequence is that
    the incoming side is matched on its feed abstract while the vault side uses
    its structured summary — the prefilter thresholds were measured on
    summary-to-summary pairs, so this direction is slightly noisier. That only
    costs recall, and only for the abstract-similarity rule.
    """
    from . import supersede, note_builder

    sup_cfg = cfg.get("supersede", {})
    if not new_papers or not sup_cfg.get("enabled", True):
        return new_papers, {}, {}, [], {}

    papers_path = Path(vault) / papers_dir
    records = supersede.load_vault_records(papers_path, Path(summaries_dir))
    index = supersede.build_candidate_index(records)
    decisions = state.setdefault("supersede_decisions", {})
    budget = int(sup_cfg.get("max_adjudications_per_run", 5))
    model = claude.reasoning_model

    kept: list = []
    supersedes_map: dict[str, str] = {}
    inherit_podcast: dict[str, str] = {}
    merged: list[tuple[str, str]] = []
    inherit_announcement: dict[str, str] = {}

    for paper in new_papers:
        incoming = supersede.record_from_paper(paper)
        match = None
        for cand in supersede.find_candidates(incoming, records, index):
            other = records[cand.key]
            cached = supersede.pair_key(incoming.paper_id, other.paper_id) in decisions
            if not cand.auto and not cached and budget <= 0:
                print(f"  supersede: adjudication budget spent, deferring "
                      f"{incoming.key} ~ {other.key}")
                continue
            verdict = supersede.adjudicate(
                incoming, other, cand, claude, model, decisions
            )
            if verdict.source == "claude":
                budget -= 1
            if verdict.applies:
                match = (other, cand, verdict)
                break
            print(f"  supersede: {incoming.key} != {other.key} "
                  f"({cand.rule}, {verdict.confidence}) — {verdict.reason}")

        if match is None:
            kept.append(paper)
            continue

        other, cand, verdict = match
        # A chain (v1 -> v2 -> journal) must collapse: every stub points at the
        # note that still has content, never at another stub.
        head = supersede.resolve_head(other.key, records)
        other = records.get(head, other)
        winner, loser = supersede.direction(incoming, other)
        now = _now()

        if winner.key == incoming.key:
            # The published version has arrived. The incumbent note becomes a
            # stub; the incoming paper goes on to the normal pipeline below and
            # renders with `supersedes:` in its frontmatter.
            # Read the episode link before tombstoning — the stub clears it.
            podcast_url = supersede.podcast_url_of(papers_path, loser.key)
            if podcast_url:
                inherit_podcast[winner.key] = podcast_url
            # Read before tombstoning — tombstone_state sets `slack_posted`.
            loser_entry = state["papers"].get(loser.paper_id) or {}
            if winner.rank <= loser.rank and loser_entry.get("slack_posted"):
                inherit_announcement[winner.key] = loser.paper_id
            supersede.write_tombstone(papers_path, loser.key, winner)
            supersede.tombstone_state(
                state, loser.paper_id, winner.paper_id,
                f"{papers_dir}/{loser.key}.md", now,
            )
            if loser.key in records:
                records[loser.key] = supersede.dataclass_replace(
                    records[loser.key], superseded_by=winner.key
                )
            # Anything already pointing at the note we just tombstoned must
            # follow it, or a stub ends up redirecting to another stub.
            moved = supersede.retarget_chain(
                papers_path, records, state, loser.key, winner.key, now
            )
            if moved:
                print(f"  supersede: retargeted {', '.join(moved)} -> {winner.key}")
            supersedes_map[winner.key] = loser.key
            merged.append((loser.key, winner.key))
            kept.append(paper)
            print(f"  supersede: {loser.key} -> {winner.key} "
                  f"({verdict.source}: {verdict.reason})")
        else:
            # A preprint of something already held in published form. Write it
            # out as a stub rather than dropping it: a dropped paper leaves no
            # state entry, so the same decision gets re-made every single run.
            supersede.tombstone_from_record(papers_path, loser, winner)
            supersede.tombstone_state(
                state, loser.paper_id, winner.paper_id,
                f"{papers_dir}/{loser.key}.md", now,
            )
            supersede.mark_supersedes(papers_path, winner.key, loser.key)
            merged.append((loser.key, winner.key))
            print(f"  supersede: {loser.key} filed under existing {winner.key} "
                  f"({verdict.source}: {verdict.reason})")

    return kept, supersedes_map, inherit_podcast, merged, inherit_announcement


def _prune_stale_notes(notes_dir: Path, keep: set[str]) -> list[str]:
    """Delete *.md files in `notes_dir` whose slug is not in `keep`.

    Derived note directories (Topics/, Structures/) are regenerated by
    slug-named filename. Topic slugs are re-synthesized on every run, so a
    slug that disappears would otherwise leave an orphan note behind; pruning
    to exactly the slugs just written keeps reruns free of stale notes.
    """
    if not notes_dir.is_dir():
        return []
    removed = [f.name for f in notes_dir.glob("*.md") if f.stem not in keep]
    for name in removed:
        (notes_dir / name).unlink()
    return removed


def _regenerate_topic_notes(cfg: dict, register: list[dict], state: dict) -> None:
    """Deterministically rewrite every Topics/*.md register entry note."""
    from . import note_builder

    vault = _abs(cfg["vault"]["path"])
    topics_dir = cfg["vault"]["topics_dir"]
    written: set[str] = set()
    for topic in register:
        members = [
            pid.split(":", 1)[-1]
            for pid, entry in state["papers"].items()
            if topic["slug"] in entry.get("topics", [])
        ]
        content = note_builder.build_topic_note(topic, members)
        note_builder.write_note(vault, topics_dir, topic["slug"], content)
        written.add(topic["slug"])
    stale = _prune_stale_notes(Path(vault) / topics_dir, written)
    if stale:
        print(f"  pruned {len(stale)} stale topic note(s)")


def _rewrite_note_topics(note_path: str, topics: list[str]) -> None:
    """Update a paper note's frontmatter `topics:` line in place (no LLM)."""
    p = Path(note_path)
    if not p.exists():
        return
    lines = p.read_text(encoding="utf-8").splitlines()
    new_line = f"topics: [{', '.join(topics)}]"
    for i, line in enumerate(lines):
        if line.startswith("topics:"):
            lines[i] = new_line
            break
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _sanitize_vault_links(cfg: dict, verbose: bool = False) -> dict:
    """Repair / de-link unresolved [[wikilinks]] in paper and structure notes.

    LLM-written "Connections" sometimes link bibtex keys absent from the vault
    (year-typos or invented citations). This pass resolves every wikilink
    against the actual note filenames on disk — no LLM, idempotent.
    """
    from . import note_builder

    vault = Path(_abs(cfg["vault"]["path"]))
    papers_dir = vault / cfg["vault"]["papers_dir"]
    structures_dir = vault / cfg["vault"]["structures_dir"]
    topics_dir = vault / cfg["vault"]["topics_dir"]

    known = {f.stem for f in papers_dir.glob("*.md")}
    known |= {f.stem for f in topics_dir.glob("*.md")}

    notes_changed = 0
    repaired: dict[str, str] = {}
    delinked: set[str] = set()
    for note_dir in (papers_dir, structures_dir):
        for note in sorted(note_dir.glob("*.md")):
            original = note.read_text(encoding="utf-8")
            fixed, changes = note_builder.sanitize_links(original, known)
            if not changes:
                continue
            note.write_text(fixed, encoding="utf-8")
            notes_changed += 1
            for change in changes:
                if change[0] == "repaired":
                    repaired[change[1]] = change[2]
                else:
                    delinked.add(change[1])
            if verbose:
                detail = ", ".join(
                    f"{c[1]}->{c[2]}" if c[0] == "repaired" else f"-{c[1]}"
                    for c in changes
                )
                print(f"  {note.name}: {detail}")
    return {
        "notes_changed": notes_changed,
        "repaired": repaired,
        "delinked": sorted(delinked),
    }


# --- commands -------------------------------------------------------------
# Each command is a thin orchestrator over src/* modules.


def _build_register(cfg: dict, claude) -> list[dict]:
    """Fetch the live github.io signals and synthesize the anchor topics."""
    from . import topics_client

    signals = topics_client.fetch_signals(
        cfg["inputs"]["github_io_base"], cfg["inputs"]["github_io_signals"]
    )
    if not signals:
        raise RuntimeError("no research-agenda signals could be fetched")
    return topics_client.synthesize_register(signals, claude, cfg["topics"])


def _topic_members(slug: str, state: dict, papers_by_key: dict) -> list:
    """The `Paper` objects assigned to `slug`, in feed order."""
    return [
        papers_by_key[key]
        for pid, entry in state["papers"].items()
        for key in (pid.split(":", 1)[-1],)
        if slug in entry.get("topics", []) and key in papers_by_key
    ]


def _generate_structure_notes(
    cfg, register, state, papers_by_key, summaries, claude, force: bool = False,
    only: set[str] | None = None, batch: bool = False,
):
    """Render one Structures/<slug>.md hub note per non-empty topic.

    With `processing.incremental_recluster` on, a topic whose inputs (name,
    description, membership, member digests, model) are unchanged since the
    last run keeps its existing note instead of re-billing the LLM call.

    `only` restricts the pass to those slugs and leaves every other Structure,
    its fingerprint and the stale-note pruning alone — a retraction between
    reclusters must not re-bill topics that merely gained papers since.

    `batch` lets the pass use one half-price Message Batch, if
    `processing.structure_batch` is enabled. It can wait an hour or more, so
    only the recluster asks for it. Notes the batch does not deliver are written
    with normal calls."""
    from . import note_builder, themes, state as state_mod

    incremental = cfg.get("processing", {}).get("incremental_recluster", False)
    vault = _abs(cfg["vault"]["path"])
    structures_dir = cfg["vault"]["structures_dir"]
    fps = state.setdefault("structure_fps", {})
    written: set[str] = set()
    skipped = 0
    pending: list[tuple[dict, str, dict]] = []  # topic, fingerprint, request
    for topic in register:
        if only is not None and topic["slug"] not in only:
            continue
        members = _topic_members(topic["slug"], state, papers_by_key)
        if not members:
            continue
        member_keys = [p.bibtex_key for p in members]
        digests = "\n".join(
            themes.summary_digest(summaries.get(k, {})) for k in sorted(member_keys)
        )
        fp = state_mod.structure_fingerprint(
            topic, member_keys, digests, claude.structure_model
        )
        note_file = Path(vault) / structures_dir / f"{topic['slug']}.md"
        if (incremental and not force
                and fps.get(topic["slug"]) == fp and note_file.exists()):
            written.add(topic["slug"])  # keep — _prune_stale_notes must not delete it
            skipped += 1
            continue
        pending.append((topic, fp, note_builder.structure_request(
            topic, members, summaries, claude.structure_model
        )))

    batch_cfg = cfg.get("processing", {}).get("structure_batch") or {}
    bodies: dict[str, str] = {}
    if batch and pending and batch_cfg.get("enabled", False):
        bodies = claude.complete_batch(
            {topic["slug"]: request for topic, _, request in pending},
            max_wait_minutes=batch_cfg.get("max_wait_minutes", 90),
        )
        if len(bodies) < len(pending):
            print(f"  structure notes: {len(pending) - len(bodies)} not delivered "
                  "by the batch — writing them with normal calls", flush=True)
    for topic, fp, request in pending:
        slug = topic["slug"]
        body = bodies[slug] if slug in bodies else claude.complete(**request)
        note_builder.write_note(
            vault, structures_dir, slug,
            note_builder.render_structure_note(topic, body),
        )
        fps[slug] = fp
        written.add(slug)
    generated = len(pending)
    if only is not None:
        print(f"  structure notes: {generated} generated, {skipped} skipped "
              f"(limited to {', '.join(sorted(only))})")
        return
    # Fingerprints of topics that vanished (or emptied out) go with their notes.
    for slug in list(fps):
        if slug not in written:
            del fps[slug]
    if incremental:
        print(f"  structure notes: {generated} generated, {skipped} skipped (unchanged)")
    stale = _prune_stale_notes(Path(vault) / structures_dir, written)
    if stale:
        print(f"  pruned {len(stale)} stale structure note(s)")


def cmd_refresh_topics(cfg: dict, args) -> int:
    """Rebuild the topic register from the live github.io research-agenda signals."""
    from . import topics_client, state as state_mod

    topics_file = _abs(cfg["paths"]["topics_file"])
    state_file = _abs(cfg["paths"]["state_file"])
    state = state_mod.load_state(state_file)

    existing = topics_client.load_topics(topics_file)
    every = cfg.get("topics", {}).get("refresh_every_days", 0)
    age = topics_client.days_since_synthesis(topics_file)
    if existing and every and age is not None and 0 <= age < every:
        # A re-synthesis re-words and renames topics, which makes every
        # assignment and structure note stale — so it runs on its own, slower
        # clock, and the reclusters in between only redo what really changed.
        print(f"refresh-topics: register is {age} day(s) old, next synthesis "
              f"after {every} — kept ({len(existing)} topics, no Claude call)")
        _regenerate_topic_notes(cfg, existing, state)
        return 0

    signals = topics_client.fetch_signals(
        cfg["inputs"]["github_io_base"], cfg["inputs"]["github_io_signals"]
    )
    if not signals:
        raise RuntimeError("no research-agenda signals could be fetched")
    sig_hash = state_mod.signals_hash(signals)

    skip_unchanged = cfg.get("topics", {}).get("skip_unchanged_signals", False)
    if (skip_unchanged and existing
            and state.get("register_signals_hash") == sig_hash):
        # The github.io agenda is byte-identical to what the last synthesis
        # saw. Re-running the LLM would only re-word the same topics — and
        # needlessly invalidate every assignment fingerprint downstream.
        register = existing
        print(f"refresh-topics: signals unchanged — register kept "
              f"({len(register)} topics, no Claude call)")
    else:
        claude = _claude(cfg)
        register = topics_client.synthesize_register(signals, claude, cfg["topics"])
        # Anchor topics are re-synthesized; emergent topics (created at
        # bootstrap/recluster) are carried over so existing assignments survive.
        register = register + [t for t in existing if t.get("is_emergent")]
        topics_client.save_topics(register, topics_file)
        topics_client.mark_synthesized(topics_file)
        state["register_signals_hash"] = sig_hash
        state_mod.save_state(state, state_file)
        print(f"refresh-topics: {len(register)} topics written to the register")

    _regenerate_topic_notes(cfg, register, state)
    return 0


def cmd_bootstrap(cfg: dict, args) -> int:
    """Process the whole archive: register, per-paper notes, themes, hub notes."""
    from . import (
        episodes_client,
        topics_client,
        summarizer,
        themes,
        note_builder,
        state as state_mod,
    )

    claude = _claude(cfg)
    drive = _pdf_source(cfg)

    register = _build_register(cfg, claude)
    papers = _fetch_feed(cfg)
    episodes = episodes_client.fetch_episodes(cfg["inputs"]["episodes_url"])
    if args.limit:
        papers = papers[: args.limit]
    print(f"bootstrap: {len(papers)} papers, {len(register)} anchor topics")

    summaries_dir = _abs(cfg["paths"]["summaries_dir"])
    papers_dir = cfg["vault"]["papers_dir"]
    state = {"papers": {}, "last_full_cluster": _now(), "papers_since_cluster": 0}
    summaries: dict[str, dict] = {}
    # Keys summarized in this run: only their notes are written from the full
    # text (already cached by `_summarize`). A paper whose summary was reused
    # keeps a summary-only note, so a resumed or repeated bootstrap does not
    # re-download every PDF and send it to the note model.
    fresh: set[str] = set()

    # 1. summarize every paper (full PDF when available, else abstract).
    #    Reuse an existing summary when present so an interrupted run can be
    #    resumed without re-billing the per-paper Claude pass.
    for i, paper in enumerate(papers, 1):
        cached = summarizer.load_summary(summaries_dir, paper.bibtex_key)
        if cached is not None:
            print(f"  [{i}/{len(papers)}] cached   {paper.bibtex_key}")
            summary = cached
        else:
            print(f"  [{i}/{len(papers)}] summarize {paper.bibtex_key}")
            summary = _summarize(cfg, drive, paper, claude)
            fresh.add(paper.bibtex_key)
            summarizer.save_summary(summary, summaries_dir, paper.bibtex_key)
        summaries[paper.bibtex_key] = summary
        podcast = paper.id in episodes
        state["papers"][paper.id] = {
            "note_path": f"{papers_dir}/{paper.bibtex_key}.md",
            "topics": [],
            "pdf_source": summary["pdf_source"],
            "content_hash": state_mod.content_hash(paper.abstract, podcast),
            "podcast_linked": podcast,
            "last_processed": _now(),
        }

    # 2. topic-anchored assignment + emergent sub-themes.
    reg_fp = state_mod.register_fingerprint(register)
    unassigned = []
    for paper in papers:
        slugs = themes.assign_paper(
            paper, summaries[paper.bibtex_key], register, claude, claude.assign_model
        )
        state["papers"][paper.id]["topics"] = slugs
        state["papers"][paper.id]["assign_fp"] = state_mod.assign_fingerprint(
            reg_fp, themes.summary_digest(summaries[paper.bibtex_key]),
            claude.assign_model,
        )
        if not slugs:
            unassigned.append(paper)

    emergent = themes.find_emergent(
        unassigned, summaries, claude, claude.reasoning_model,
        cfg["topics"]["emergent_min_papers"],
    )
    for topic in emergent:
        register.append(
            {
                "slug": topic["slug"],
                "name": topic["name"],
                "description": topic["description"],
                "source_signals": [],
                "is_emergent": True,
            }
        )
        for key in topic["members"]:
            entry = state["papers"].get(f"bibtex:{key}")
            if entry is not None:
                entry["topics"].append(topic["slug"])

    topics_client.save_topics(register, _abs(cfg["paths"]["topics_file"]))
    topics_client.mark_synthesized(_abs(cfg["paths"]["topics_file"]))
    print(f"  {len(unassigned)} unassigned, {len(emergent)} emergent topic(s)")

    # 3. render paper notes, then regenerate Topics/ and Structures/.
    vault = _abs(cfg["vault"]["path"])
    catalog = _paper_catalog(Path(vault) / papers_dir, papers)
    for paper in papers:
        entry = state["papers"][paper.id]
        related = _related_papers(state, paper.id, entry["topics"], catalog)
        note = note_builder.build_paper_note(
            paper, summaries[paper.bibtex_key], entry["topics"], related,
            episodes.get(paper.id), claude, claude.note_model,
            source_text=(
                _pdf_text(cfg, drive, paper) if paper.bibtex_key in fresh else None
            ),
        )
        note_builder.write_note(vault, papers_dir, paper.bibtex_key, note)

    _regenerate_topic_notes(cfg, register, state)
    papers_by_key = {p.bibtex_key: p for p in papers}
    _generate_structure_notes(cfg, register, state, papers_by_key, summaries, claude)

    sanitised = _sanitize_vault_links(cfg)
    print(
        f"  link sanitiser: {len(sanitised['repaired'])} repaired, "
        f"{len(sanitised['delinked'])} de-linked"
    )

    state_mod.save_state(state, _abs(cfg["paths"]["state_file"]))
    _report_grounding_flags()
    print("bootstrap: done")
    return 0


def cmd_summarize(cfg: dict, args) -> int:
    """Pipeline stage 1: ensure every feed paper has a structured summary.

    Produces data/summaries/<key>.json and stops — no themes, notes or Slack.
    research-radio consumes these summaries as a podcast-script scaffold, so
    they must exist *before* the podcast is generated; hence this runs ahead
    of research-radio in the chain. `update` (which runs after the podcast)
    reuses these summaries and stays self-sufficient: run on its own, the
    daily fallback cron still summarizes anything this stage missed."""
    from . import summarizer, state as state_mod

    claude = _claude(cfg)
    drive = _pdf_source(cfg)
    summaries_dir = _abs(cfg["paths"]["summaries_dir"])
    state = state_mod.load_state(_abs(cfg["paths"]["state_file"]))

    papers = _fetch_feed(cfg)
    # A tombstoned paper stays in the feed forever — it was merged into its
    # published version, not withdrawn upstream. Most keep the summary they were
    # created with, but one filed straight to a stub never had one, and without
    # this it would be summarized once at full price for a note that is a
    # three-line redirect.
    pending = [
        p for p in papers
        if summarizer.load_summary(summaries_dir, p.bibtex_key) is None
        and not state_mod.is_inactive(state["papers"].get(p.id))
    ]
    pending, _held = _hold_pdfless_suggestions(cfg, drive, pending, summaries_dir)
    print(f"summarize: {len(pending)} of {len(papers)} paper(s) need a summary")
    for i, paper in enumerate(pending, 1):
        print(f"  [{i}/{len(pending)}] summarize {paper.bibtex_key}")
        summary = _summarize(cfg, drive, paper, claude)
        summarizer.save_summary(summary, summaries_dir, paper.bibtex_key)
    _report_grounding_flags()
    print("summarize: done")
    return 0


def cmd_resummarize(cfg: dict, args) -> int:
    """Rebuild named papers' summaries and notes from their full PDF text.

    For papers summarized from the abstract although a PDF exists (e.g. a Slack
    suggestion whose PDF the Drive matcher could not find at the time). A
    summary is otherwise never regenerated once it exists. Each key must yield
    PDF text — there is no abstract fallback here, the point is the full text.
    Keeps the paper's topics; updates its `pdf_source` and re-renders its note.
    Posts nothing to #toread or social media; failed keys go to the ops
    channel.
    """
    from . import summarizer, note_builder, episodes_client, state as state_mod

    keys = list(dict.fromkeys(args.keys))
    claude = _claude(cfg)
    drive = _pdf_source(cfg)
    summaries_dir = _abs(cfg["paths"]["summaries_dir"])
    state_file = _abs(cfg["paths"]["state_file"])
    state = state_mod.load_state(state_file)
    papers = {p.bibtex_key: p for p in _fetch_feed(cfg)}
    episodes = episodes_client.fetch_episodes(cfg["inputs"]["episodes_url"])
    papers_dir = cfg["vault"]["papers_dir"]
    vault = _abs(cfg["vault"]["path"])
    catalog = _paper_catalog(Path(vault) / papers_dir, list(papers.values()))

    failed = []
    for key in keys:
        paper = papers.get(key)
        entry = state["papers"].get(f"bibtex:{key}")
        if paper is None or entry is None:
            print(f"  resummarize: {key} is not in the feed and the vault — skipped")
            failed.append(key)
            continue
        if state_mod.is_inactive(entry):
            # Merged into its published version, or retracted: its note is a
            # stub that must never be re-rendered as a full note.
            print(f"  resummarize: {key} is tombstoned or retracted — skipped")
            failed.append(key)
            continue
        # A stale cached extraction would defeat the point: fetch afresh.
        (Path(_abs(cfg["paths"]["cache_dir"])) / f"{key}.txt").unlink(missing_ok=True)
        text = _pdf_text(cfg, drive, paper)
        if not text:
            print(f"  resummarize: {key} — no PDF text found, summary left as is")
            failed.append(key)
            continue
        summary = _summarize(cfg, drive, paper, claude)
        summarizer.save_summary(summary, summaries_dir, key)
        entry["pdf_source"] = summary["pdf_source"]
        related = _related_papers(state, paper.id, entry.get("topics", []), catalog)
        # A version of record keeps the episode made for the working paper it
        # replaced, as `update` does when it merges the two.
        episode = episodes.get(paper.id) or (
            episodes.get(f"bibtex:{entry['supersedes']}")
            if entry.get("supersedes") else None
        )
        note = note_builder.build_paper_note(
            paper, summary, entry.get("topics", []), related,
            episode, claude, claude.note_model,
            kind=entry.get("kind"),
            supersedes=entry.get("supersedes"),
            source_text=text,
        )
        if entry.get("notices"):
            note = note_builder.apply_notices(note, entry["notices"])
        note_builder.write_note(vault, papers_dir, key, note)
        mark_processed(entry, paper.abstract, episode is not None)
        # Save after each paper so a later failure keeps the work done so far.
        state_mod.save_state(state, state_file)
        print(f"  resummarize: {key} rebuilt from full text ({len(text)} chars)")

    _report_grounding_flags()
    print(f"resummarize: {len(keys) - len(failed)} rebuilt, {len(failed)} failed"
          + (f": {', '.join(failed)}" if failed else ""))
    if failed:
        # Exit 0 regardless: a non-zero exit would skip the workflow's commit
        # step and lose the papers that were rebuilt. Report failures instead.
        print(f"::error::resummarize failed for: {' '.join(failed)}")
        token = os.environ.get("SLACK_BOT_TOKEN")
        channel = os.environ.get("OPS_SLACK_CHANNEL")
        if token and channel:
            from . import slack_client

            slack_client.post_ops(
                token, channel,
                ":warning: resummarize could not rebuild from full text: "
                + ", ".join(f"`{k}`" for k in failed)
                + " (not in the feed/vault, or no PDF text found).",
            )
    return 0


def cmd_update(cfg: dict, args) -> int:
    """Daily incremental run: new/changed papers only."""
    from . import (
        feed_client,
        episodes_client,
        topics_client,
        summarizer,
        themes,
        note_builder,
        slack_client,
        state as state_mod,
    )

    claude = _claude(cfg)
    drive = _pdf_source(cfg)

    # Post a digest of each newly-added paper to Slack only when the feature is
    # enabled in config *and* a webhook secret is present (so local runs and
    # contributors without the secret are unaffected).
    # Digest scope/timing knobs — defaults are the fg-chain behavior; the
    # team fork sets digest_scope: "team" and episode_wait_days: 0.
    digest_scope = cfg.get("slack", {}).get("digest_scope", "all")
    episode_wait_days = cfg.get("slack", {}).get("episode_wait_days", 2)
    post_to_slack = bool(cfg.get("slack", {}).get("enabled")) and bool(
        os.environ.get("SLACK_WEBHOOK_URL")
    )

    topics_file = _abs(cfg["paths"]["topics_file"])
    register = topics_client.load_topics(topics_file)
    state = state_mod.load_state(_abs(cfg["paths"]["state_file"]))
    if not register:
        print("update: no topic register — run refresh-topics or bootstrap first")
        return 1
    # Fingerprint of the assignment inputs shared by every paper this run;
    # lets Monday's recluster skip papers assigned against the same register.
    reg_fp = state_mod.register_fingerprint(register)

    papers = _fetch_feed(cfg)
    episodes = episodes_client.fetch_episodes(cfg["inputs"]["episodes_url"])
    summaries_dir = _abs(cfg["paths"]["summaries_dir"])
    papers_dir = cfg["vault"]["papers_dir"]
    vault = _abs(cfg["vault"]["path"])

    # Diff the feed against state by id and by content hash.
    new_papers, changed_papers = [], []
    for paper in papers:
        podcast = paper.id in episodes
        new_hash = state_mod.content_hash(paper.abstract, podcast)
        entry = state["papers"].get(paper.id)
        kind = classify_feed_paper(entry, new_hash)
        if kind == "new":
            new_papers.append(paper)
        elif kind == "tombstoned":
            # Keep the bookkeeping current, but never let a stub reach the
            # render loop — see `classify_feed_paper`.
            entry["podcast_linked"] = podcast
            entry["content_hash"] = new_hash
        elif kind == "changed":
            changed_papers.append(paper)

    # Duplicate safety net (multi-user archive): a brand-new id may refer to a
    # paper already in the vault under a different id — e.g. a team-mate's Slack
    # submission of a paper the owner already curates. team-toread replies "already
    # in the archive" at ingest time, but races/older notes can slip through, so
    # we also skip here by normalized DOI/title. Changed papers keep their id and
    # are never deduped.
    dup_index = state_mod.dedup_index(state)
    # Augment with the seeded corpus: notes whose state entry predates the
    # per-entry doi/title fields (the ~hundreds of papers a team fork is seeded
    # with) are only indexable from their frontmatter. Without this, a re-submit
    # of an already-archived paper is missed at launch — the common case.
    for k, v in state_mod.dedup_index_from_notes(Path(vault) / papers_dir).items():
        dup_index.setdefault(k, v)
    deduped = []
    rekeys: set[str] = set()
    for paper in new_papers:
        existing = state_mod.find_duplicate(dup_index, paper.doi, paper.title)
        # Its own note is not a duplicate: a paper whose state entry was reset
        # for a rebuild still has its Papers/<key>.md on disk, and the notes
        # index would otherwise skip it as a copy of itself forever.
        if existing and existing != paper.id:
            # A placeholder key re-minted once upstream fixed the metadata
            # (`noauthor_undated-yy` -> `Iannucci2026-my`) is the same record,
            # not a stray duplicate: hand it to supersede resolution so the
            # placeholder note becomes a stub and the real key gets the note.
            from . import supersede
            if (supersede.is_junk_key(existing)
                    and not supersede.is_junk_key(paper.bibtex_key)):
                print(f"  dedup: {paper.bibtex_key} re-keys {existing} "
                      f"— resolving as supersede")
                rekeys.add(paper.bibtex_key)
                deduped.append(paper)
                continue
            print(f"  dedup: {paper.bibtex_key} duplicates {existing} "
                  f"— skipping")
            continue
        deduped.append(paper)
    new_papers = deduped

    # Held suggestions get no summary, note or state entry this run, so they
    # come back as "new" on the next one. Held before supersede resolution so
    # no older note is merged into a paper that gets no note this run.
    new_papers, _held = _hold_pdfless_suggestions(
        cfg, drive, new_papers, summaries_dir
    )

    # Supersede resolution: a new id may be the *published version* of a working
    # paper already in the vault (or, less often, a preprint of one). Exact-match
    # dedup above cannot see either case — the DOI and the title both move
    # between the preprint and the version of record.
    (new_papers, supersedes_map, inherit_podcast, merged,
     inherit_announcement) = _resolve_supersedes(
        cfg, state, new_papers, claude, vault, papers_dir, summaries_dir
    )
    new_papers = drop_unresolved_rekeys(new_papers, rekeys, supersedes_map)
    print(f"update: {len(new_papers)} new, {len(changed_papers)} changed")

    summaries: dict[str, dict] = {}

    # New papers: summarize + assign to existing register topics. Reuse the
    # summary produced by the `summarize` stage when present, so the pipeline
    # never bills the per-paper Claude summary twice; fall back to summarizing
    # here so the daily `update` cron remains self-sufficient.
    for paper in new_papers:
        summary = summarizer.load_summary(summaries_dir, paper.bibtex_key)
        if summary is None:
            summary = _summarize(cfg, drive, paper, claude)
            summarizer.save_summary(summary, summaries_dir, paper.bibtex_key)
        summaries[paper.bibtex_key] = summary
        slugs = themes.assign_paper(
            paper, summary, register, claude, claude.assign_model
        )
        podcast = paper.id in episodes
        entry = {
            "note_path": f"{papers_dir}/{paper.bibtex_key}.md",
            "topics": slugs,
            "assign_fp": state_mod.assign_fingerprint(
                reg_fp, themes.summary_digest(summary), claude.assign_model
            ),
            # DOI + title persisted so dedup_index can catch a later id that
            # refers to the same paper.
            "doi": paper.doi or "",
            "title": paper.title,
            "pdf_source": summary["pdf_source"],
            "content_hash": state_mod.content_hash(paper.abstract, podcast),
            "podcast_linked": podcast,
            "slack_posted": False,
            # Queued for a #toread digest. Scope depends on config
            # (`slack.digest_scope`): "all" (fg default) queues every new
            # paper; "team" (mine) queues only team Slack submissions —
            # Paperpile-origin papers flow through both kastens' pipelines
            # and fg-zettelkasten already announces them, so the team kasten
            # posting them too would double-post in #toread.
            "slack_pending": digest_queued(paper, digest_scope),
            # Queued for the social-media announcement (`social-post`, run
            # after the Pages deploy). Entries without this key predate the
            # feature and are never announced.
            "social_pending": social_queued(paper),
            "last_processed": _now(),
        }
        # A team-mate's Slack submission: tag it `kind: team` and carry the
        # submitter through to the note frontmatter (published for attribution).
        if paper.is_team_submission:
            entry["kind"] = "team"
            entry["submitted_by"] = paper.submitted_by
        # This paper replaced a working-paper note, now a stub pointing here.
        if paper.bibtex_key in supersedes_map:
            entry["supersedes"] = supersedes_map[paper.bibtex_key]
        # Same record under a new upstream key: already announced, so carry
        # the ledger over instead of queueing a second #toread / social post.
        if paper.bibtex_key in inherit_announcement:
            prior = state["papers"].get(inherit_announcement[paper.bibtex_key]) or {}
            entry["slack_posted"] = True
            entry.pop("slack_pending", None)
            entry.pop("social_pending", None)
            if prior.get("social"):
                entry["social"] = dict(prior["social"])
        state["papers"][paper.id] = entry

    # Re-render the note for every new or changed paper. A changed paper is
    # marked processed only once its note is actually written — see
    # `mark_processed`.
    touched = new_papers + changed_papers
    new_set = {id(p) for p in new_papers}
    catalog = _paper_catalog(Path(vault) / papers_dir, papers)
    for paper in touched:
        entry = state["papers"][paper.id]
        if id(paper) not in new_set and link_podcast(
            entry, Path(vault) / papers_dir / f"{paper.bibtex_key}.md",
            paper.abstract, episodes.get(paper.id), entry.get("kind"),
        ):
            print(f"  podcast link updated: {paper.bibtex_key}")
            continue
        summary = summaries.get(paper.bibtex_key) or summarizer.load_summary(
            summaries_dir, paper.bibtex_key
        )
        if summary is None:
            print(f"  WARN: no summary for {paper.bibtex_key}, skipping note")
            continue
        related = _related_papers(state, paper.id, entry["topics"], catalog)
        # research-radio produces an episode per paper id, so a published
        # version normally has none while the working paper it replaced does.
        # Carry the episode across rather than dropping the Listen link.
        podcast_ep = episodes.get(paper.id)
        if podcast_ep is None and paper.bibtex_key in inherit_podcast:
            podcast_ep = {"audio_url": inherit_podcast[paper.bibtex_key]}
        note = note_builder.build_paper_note(
            paper, summary, entry["topics"], related,
            podcast_ep, claude, claude.note_model,
            kind=entry.get("kind"),
            supersedes=entry.get("supersedes"),
            source_text=_new_note_text(cfg, drive, paper, summary, new_set),
        )
        if entry.get("notices"):
            # A re-render must not drop the editorial-notice flag: state says
            # it is known, so check-retractions would not re-apply it.
            note = note_builder.apply_notices(note, entry["notices"])
        note_builder.write_note(vault, papers_dir, paper.bibtex_key, note)
        mark_processed(entry, paper.abstract, paper.id in episodes)

    # --- Slack digests ----------------------------------------------------
    # Post each queued paper's digest to #toread exactly once. Scope and
    # timing come from config:
    #   - digest_scope "all" (fg default): every new paper, held until its
    #     research-radio episode appears so the post carries the 🎧 Listen
    #     link, with `episode_wait_days` as the fallback deadline.
    #   - digest_scope "team" + episode_wait_days 0 (mine): only team Slack
    #     submissions, posted immediately — research-radio never sources the
    #     Slack-inbox folder, so a team paper never gets an episode and
    #     waiting would only delay every post.
    # `slack_pending` marks a paper as awaiting its digest (set when first
    # seen, cleared once posted); `slack_posted` keeps the post idempotent
    # across retries.
    #
    # Papers predating this flag are classified by their `slack_posted` key:
    # an entry that carries `slack_posted` was created by the Slack-era
    # `update` path, so a never-posted one (Weinbrand-style: digest failed,
    # `slack_posted: False`) is still owed a post and counts as pending; an
    # entry with no `slack_posted` key at all is pre-Slack bootstrap backlog
    # and must stay excluded so deploying this feature does not flood #toread.
    if post_to_slack:
        for paper in papers:
            entry = state["papers"].get(paper.id)
            if entry is None or entry.get("slack_posted"):
                continue
            # In "team" scope only team Slack submissions are announced —
            # see the queueing comment above. This also guards any backlog
            # queued under a wider scope, so flipping the config does not
            # flood #toread.
            if digest_scope == "team" and not paper.is_team_submission:
                continue
            # A classic is never announced — also when it was queued before
            # being moved into the Paperpile Classics folder.
            if paper.is_classic:
                continue
            # Hold for the research-radio episode (or the fallback deadline)
            # when an episode wait is configured.
            if (episode_wait_days > 0 and paper.id not in episodes
                    and not _slack_wait_expired(entry, episode_wait_days)):
                continue
            pending = entry.get("slack_pending")
            if pending is None:
                pending = "slack_posted" in entry  # Slack-era, never posted
            if not pending:
                continue
            summary = summaries.get(paper.bibtex_key) or summarizer.load_summary(
                summaries_dir, paper.bibtex_key
            )
            if summary is None:
                print(f"  slack: no summary for {paper.bibtex_key}, skipping")
                continue
            # A paper that superseded a working paper is announced as the
            # version of record, not as a fresh discovery.
            superseded_note = None
            if entry.get("supersedes"):
                prior = state["papers"].get(f"bibtex:{entry['supersedes']}") or {}
                superseded_note = {
                    "key": entry["supersedes"],
                    "venue": paper.journal or "",
                    "discovery_date": prior.get("discovery_date")
                    or paper.discovery_date or "",
                }
            try:
                ep = episodes.get(paper.id) or {}
                posted = slack_client.post_paper(
                    os.environ["SLACK_WEBHOOK_URL"], paper, summary,
                    entry["topics"], ep.get("audio_url"),
                    _note_url(cfg, paper.bibtex_key), ep.get("apple_url"),
                    superseded_note,
                )
            except Exception as exc:  # noqa: BLE001 - Slack must never break the build
                posted = False
                print(f"  slack: unexpected error for {paper.bibtex_key} ({exc})")
            if posted:
                entry["slack_posted"] = True
                entry.pop("slack_pending", None)
                # Persist immediately: if a later paper crashes the run before
                # the save_state at the end, this one must not be re-posted on
                # the next cron retry.
                state_mod.save_state(state, _abs(cfg["paths"]["state_file"]))
                print(f"  slack: posted {paper.bibtex_key} to #toread")
                time.sleep(0.5)  # incoming-webhook rate limit is ~1/s

    # --- Own publications -------------------------------------------------
    # The owner's own papers (inputs.own_publications_url), processed as a
    # second source: vault notes only, never a Slack digest (they are not a
    # reading list). Eligible papers are recent or well-cited; a per-run cap
    # keeps the first backfill from being a cost spike.
    own_cfg = cfg.get("own_publications", {})
    own_new, own_changed = [], []
    if own_cfg.get("enabled", True):
        try:
            own_papers = _fetch_own_publications(cfg)
        except Exception as exc:  # noqa: BLE001 - a second source must never break the run
            own_papers = []
            print(f"update: could not fetch own-publications feed ({exc})")

        min_year = own_cfg.get("min_year", 2020)
        min_citations = own_cfg.get("min_citations", 5)
        for paper in own_papers:
            if not feed_client.is_note_eligible(paper, min_year, min_citations):
                continue
            podcast = paper.id in episodes
            new_hash = state_mod.content_hash(paper.abstract, podcast)
            entry = state["papers"].get(paper.id)
            kind = classify_feed_paper(entry, new_hash)
            if kind == "new":
                own_new.append(paper)
            elif kind == "tombstoned":
                entry["podcast_linked"] = podcast
                entry["content_hash"] = new_hash
            elif kind == "changed":
                own_changed.append(paper)

        # Own publications had no duplicate check at all, which is how three
        # pairs of notes for one paper ended up in the vault: the same work
        # re-ingested under a second key after upstream author parsing changed.
        # They go through the same resolution as the toread feed.
        (own_new, own_supersedes, own_inherit, own_merged,
         _own_announced) = _resolve_supersedes(
            cfg, state, own_new, claude, vault, papers_dir, summaries_dir
        )
        supersedes_map.update(own_supersedes)
        inherit_podcast.update(own_inherit)
        merged.extend(own_merged)

        # Cap only new papers (each costs a Claude summary); changed papers are
        # cheap re-renders and are always processed. The feed is newest-first,
        # so deferred new papers are the older ones — picked up on later runs.
        max_per_run = own_cfg.get("max_per_run", 10)
        if len(own_new) > max_per_run:
            deferred = len(own_new) - max_per_run
            own_new = own_new[:max_per_run]
            print(f"update: own-papers backfill capped at {max_per_run} "
                  f"({deferred} deferred to later runs)")
    print(f"update: {len(own_new)} new, {len(own_changed)} changed own paper(s)")

    # New own papers: summarize (abstract-only unless a Drive PDF matches),
    # assign topics, create state. No Slack post — see comment above.
    for paper in own_new:
        summary = summarizer.load_summary(summaries_dir, paper.bibtex_key)
        if summary is None:
            summary = _summarize(cfg, drive, paper, claude)
            summarizer.save_summary(summary, summaries_dir, paper.bibtex_key)
        summaries[paper.bibtex_key] = summary
        slugs = themes.assign_paper(
            paper, summary, register, claude, claude.assign_model
        )
        podcast = paper.id in episodes
        state["papers"][paper.id] = {
            "note_path": f"{papers_dir}/{paper.bibtex_key}.md",
            "topics": slugs,
            "assign_fp": state_mod.assign_fingerprint(
                reg_fp, themes.summary_digest(summary), claude.assign_model
            ),
            "kind": "own",
            "doi": paper.doi or "",
            "title": paper.title,
            "pdf_source": summary["pdf_source"],
            "content_hash": state_mod.content_hash(paper.abstract, podcast),
            "podcast_linked": podcast,
            "last_processed": _now(),
        }
        if paper.bibtex_key in supersedes_map:
            state["papers"][paper.id]["supersedes"] = supersedes_map[paper.bibtex_key]

    # Re-render the note for every new or changed own paper (frontmatter
    # kind: own). As on the feed path, a changed own paper is marked processed
    # only once its note is written — see `mark_processed`.
    own_touched = own_new + own_changed
    own_new_set = {id(p) for p in own_new}
    catalog.update(
        (p.bibtex_key, note_builder.paper_metadata(p)) for p in own_touched
    )
    for paper in own_touched:
        entry = state["papers"][paper.id]
        if id(paper) not in own_new_set and link_podcast(
            entry, Path(vault) / papers_dir / f"{paper.bibtex_key}.md",
            paper.abstract, episodes.get(paper.id), "own",
        ):
            print(f"  podcast link updated: {paper.bibtex_key}")
            continue
        summary = summaries.get(paper.bibtex_key) or summarizer.load_summary(
            summaries_dir, paper.bibtex_key
        )
        if summary is None:
            print(f"  WARN: no summary for {paper.bibtex_key}, skipping note")
            continue
        related = _related_papers(state, paper.id, entry["topics"], catalog)
        podcast_ep = episodes.get(paper.id)
        if podcast_ep is None and paper.bibtex_key in inherit_podcast:
            podcast_ep = {"audio_url": inherit_podcast[paper.bibtex_key]}
        note = note_builder.build_paper_note(
            paper, summary, entry["topics"], related,
            podcast_ep, claude, claude.note_model, kind="own",
            supersedes=entry.get("supersedes"),
            source_text=_new_note_text(cfg, drive, paper, summary, own_new_set),
        )
        if entry.get("notices"):
            note = note_builder.apply_notices(note, entry["notices"])
        note_builder.write_note(vault, papers_dir, paper.bibtex_key, note)
        mark_processed(entry, paper.abstract, paper.id in episodes)

    relinked = refresh_podcast_links(state, Path(vault) / papers_dir, episodes)
    if relinked:
        print(f"  podcast links refreshed: {len(relinked)} note(s)")

    # Own papers are deliberately *not* counted toward papers_since_cluster:
    # the capped backfill would otherwise trigger reclusters mid-drain. They
    # still get an initial topic assignment above and are folded into the
    # structure on the weekly Monday recluster.
    state["papers_since_cluster"] = (
        state.get("papers_since_cluster", 0) + len(new_papers)
    )
    # A supersede empties the tombstoned paper's topics, so the registers must be
    # rebuilt even when no note was otherwise rendered this run.
    if touched or own_touched or merged:
        _regenerate_topic_notes(cfg, register, state)

    threshold = cfg["processing"]["recluster_threshold"]
    do_recluster = args.recluster or state["papers_since_cluster"] >= threshold
    state_mod.save_state(state, _abs(cfg["paths"]["state_file"]))
    _report_grounding_flags()

    if not touched and not own_touched and not do_recluster:
        print("update: nothing to do")
        return 0

    if do_recluster:
        _recluster(cfg, claude, drive, force=getattr(args, "full", False))

    sanitised = _sanitize_vault_links(cfg)
    print(
        f"  link sanitiser: {len(sanitised['repaired'])} repaired, "
        f"{len(sanitised['delinked'])} de-linked"
    )
    print("update: done")
    return 0


def _processed_papers(
    cfg: dict, state: dict, summaries_dir: str, label: str
) -> tuple[list, dict[str, dict], bool]:
    """Every feed paper already in state, plus its cached summary.

    Returns `(papers, summaries, complete)`. Own publications already in state
    ride along so they stay in the topic structure; `complete` is False when
    that feed could not be fetched, i.e. the paper list is missing members.
    """
    from . import summarizer

    papers = [
        p for p in _fetch_feed(cfg)
        if p.id in state["papers"]
    ]
    complete = True
    own_cfg = cfg.get("own_publications", {})
    if own_cfg.get("enabled", True):
        try:
            own = _fetch_own_publications(cfg)
            papers += [p for p in own if p.id in state["papers"]]
        except Exception as exc:  # noqa: BLE001 - never break the caller on a fetch error
            print(f"{label}: could not fetch own-publications feed ({exc})")
            complete = False
    summaries: dict[str, dict] = {}
    for paper in papers:
        s = summarizer.load_summary(summaries_dir, paper.bibtex_key)
        if s is not None:
            summaries[paper.bibtex_key] = s
    return papers, summaries, complete


def _recluster(cfg: dict, claude, drive, force: bool = False) -> None:
    """Full re-cluster: rebuild the register, re-assign every processed paper,
    regenerate Topics/ and Structures/. Paper note bodies are not re-summarised
    (cost) — only their frontmatter `topics:` is updated in place.

    With `processing.incremental_recluster` on, the register maintained by
    `refresh-topics` is reused (no second synthesis) and per-paper assignment,
    emergent clustering, and structure notes are skipped when their input
    fingerprints are unchanged. `force=True` (--full) re-bills everything."""
    from . import topics_client, summarizer, themes, state as state_mod

    incremental = cfg.get("processing", {}).get("incremental_recluster", False)
    print("recluster: rebuilding the register and re-clustering the archive")
    if incremental:
        # Reuse the register refresh-topics maintains — on Mondays it ran
        # minutes earlier in the same workflow, so synthesizing again here
        # would re-bill identical inputs. Includes carried emergent topics,
        # so papers can be filed directly into established emergent topics.
        register = topics_client.load_topics(_abs(cfg["paths"]["topics_file"]))
        if not register:
            register = _build_register(cfg, claude)
    else:
        register = _build_register(cfg, claude)
    state = state_mod.load_state(_abs(cfg["paths"]["state_file"]))
    summaries_dir = _abs(cfg["paths"]["summaries_dir"])

    papers, summaries, _ = _processed_papers(cfg, state, summaries_dir, "recluster")

    reg_fp = state_mod.register_fingerprint(register)
    unassigned = []
    assigned = skipped = 0
    for paper in papers:
        entry = state["papers"][paper.id]
        if state_mod.is_inactive(entry):
            # Tombstoned or retracted: out of every register for good. Without
            # this, recluster re-files a stub under the topics it had before.
            entry["topics"] = []
            continue
        summary = summaries.get(paper.bibtex_key)
        if summary is None:
            continue
        fp = state_mod.assign_fingerprint(
            reg_fp, themes.summary_digest(summary), claude.assign_model
        )
        if incremental and not force and entry.get("assign_fp") == fp:
            slugs = entry.get("topics", [])
            skipped += 1
        else:
            slugs = themes.assign_paper(
                paper, summary, register, claude, claude.assign_model
            )
            entry["topics"] = slugs
            entry["assign_fp"] = fp
            assigned += 1
        if not slugs:
            unassigned.append(paper)
    print(f"recluster: {assigned} assigned, {skipped} skipped (unchanged inputs)")

    emergent_fp = state_mod.emergent_fingerprint(
        reg_fp, [p.bibtex_key for p in unassigned], claude.reasoning_model
    )
    if incremental and not force and state.get("emergent_fp") == emergent_fp:
        # Same register + same unassigned set as last time — re-running the
        # clustering call would reproduce the same (non-)finding.
        print(f"recluster: emergent clustering skipped "
              f"({len(unassigned)} unassigned, inputs unchanged)")
        emergent = []
    else:
        emergent = themes.find_emergent(
            unassigned, summaries, claude, claude.reasoning_model,
            cfg["topics"]["emergent_min_papers"],
        )
        state["emergent_fp"] = emergent_fp
    for topic in emergent:
        register.append(
            {
                "slug": topic["slug"],
                "name": topic["name"],
                "description": topic["description"],
                "source_signals": [],
                "is_emergent": True,
            }
        )
        for key in topic["members"]:
            entry = state["papers"].get(f"bibtex:{key}")
            if entry is not None:
                entry["topics"].append(topic["slug"])

    if incremental:
        # The reused register carries emergent topics over; a reassignment can
        # empty one out — prune register entries no paper references any more.
        live = {s for e in state["papers"].values() for s in e.get("topics", [])}
        empty = [t["slug"] for t in register
                 if t.get("is_emergent") and t["slug"] not in live]
        if empty:
            register = [t for t in register if t["slug"] not in empty]
            print(f"recluster: pruned {len(empty)} empty emergent topic(s)")

    topics_client.save_topics(register, _abs(cfg["paths"]["topics_file"]))

    # Checkpoint: the assignment/emergent fingerprints just seeded are the
    # expensive part of this run — persist them now so a transient failure in
    # the structure-note pass below doesn't throw them away (a re-run would
    # otherwise re-bill every assignment call).
    state_mod.save_state(state, _abs(cfg["paths"]["state_file"]))

    # Update each paper note's frontmatter topics in place (no re-summary).
    vault = Path(_abs(cfg["vault"]["path"]))
    for paper in papers:
        entry = state["papers"][paper.id]
        _rewrite_note_topics(str(vault / entry["note_path"]), entry["topics"])

    _regenerate_topic_notes(cfg, register, state)
    papers_by_key = {p.bibtex_key: p for p in papers}
    _generate_structure_notes(
        cfg, register, state, papers_by_key, summaries, claude, force=force,
        batch=True,
    )

    state["last_full_cluster"] = _now()
    state["papers_since_cluster"] = 0
    state_mod.save_state(state, _abs(cfg["paths"]["state_file"]))
    print(f"recluster: {len(register)} topics, {len(emergent)} emergent")


def _mark_retracted(
    state: dict, vault: Path, key: str, notice: str, date: str, source: str
) -> list[str] | None:
    """Record one retraction in state and on its note; return the topics it left.

    The note keeps its summary under a retraction banner (wikilinks and the
    site URL keep resolving); the state entry gets a `retracted` marker, which
    `state.is_inactive` makes `update` and `recluster` honour for good. Returns
    None when the paper is not in state. Derived notes are the caller's job —
    see `_refresh_after_retraction` — so a batch rewrites them once.
    """
    from . import note_builder, state as state_mod

    entry = state["papers"].get(f"bibtex:{key}")
    if entry is None:
        return None
    notice = state_mod.normalize_doi(notice) or notice
    # A re-run finds `topics` already empty; the marker remembers what it left,
    # so a Structures pass a failed first run skipped can still be retried.
    affected = list(entry.get("topics")
                    or (entry.get("retracted") or {}).get("topics") or [])
    entry["retracted"] = {
        "notice_doi": notice,
        "date": date,
        "source": source,
        "recorded": _now(),
        "topics": affected,
    }
    entry["topics"] = []
    note = vault / entry["note_path"]
    note.write_text(
        note_builder.apply_retraction(note.read_text(encoding="utf-8"), notice, date),
        encoding="utf-8",
    )
    return affected


def _refresh_after_retraction(
    cfg: dict, state: dict, label: str, no_structures: bool, topics: set[str]
) -> int:
    """Rewrite the Topics registers (no LLM) and the Structures of `topics`,
    the ones the retracted paper(s) left — within those, only the stale ones,
    via their input fingerprints. Every other Structure waits for the recluster
    (convention: Structures regenerate on recluster). Safe to re-run."""
    from . import topics_client, state as state_mod

    register = topics_client.load_topics(_abs(cfg["paths"]["topics_file"]))
    _regenerate_topic_notes(cfg, register, state)
    if no_structures or not topics:
        return 0
    if not cfg.get("processing", {}).get("incremental_recluster", False):
        # Without fingerprints every Structure would be re-billed.
        print(f"{label}: structures left to the next recluster "
              "(incremental_recluster is off)")
        return 0

    papers, summaries, complete = _processed_papers(
        cfg, state, _abs(cfg["paths"]["summaries_dir"]), label
    )
    if not complete:
        # A partial member list would silently drop own papers from every
        # Structure it touched; the next recluster will pick this up instead.
        print(f"{label}: structures not regenerated (incomplete paper list)")
        return 1
    _generate_structure_notes(
        cfg, register, state, {p.bibtex_key: p for p in papers}, summaries,
        _claude(cfg), only=topics,
    )
    state_mod.save_state(state, _abs(cfg["paths"]["state_file"]))
    return 0


def cmd_retract(cfg: dict, args) -> int:
    """Mark one paper as retracted by hand and take it out of the live vault.

    For a retraction Crossref has not indexed yet; `check-retractions` finds
    the indexed ones on its own.
    """
    from . import state as state_mod

    state_file = _abs(cfg["paths"]["state_file"])
    state = state_mod.load_state(state_file)
    vault = Path(_abs(cfg["vault"]["path"]))
    affected = _mark_retracted(
        state, vault, args.bibtex_key, args.notice, args.date, "manual"
    )
    if affected is None:
        print(f"retract: {args.bibtex_key} is not in state")
        return 1
    state_mod.save_state(state, state_file)
    print(f"retract: {args.bibtex_key} marked retracted ({args.notice}); "
          f"leaves {', '.join(affected) or 'no topics'}")
    return _refresh_after_retraction(
        cfg, state, "retract", args.no_structures, set(affected)
    )


def cmd_check_retractions(cfg: dict, args) -> int:
    """Ask Crossref whether any live note has been retracted or flagged.

    Every active note with a DOI is checked each run — a few batched requests,
    no key. A retraction is applied exactly like `retract` (and announced in
    #toread when the paper was posted there); an expression of concern or a
    correction only flags the note, which stays in the registers. Reporting
    is the default; `--apply` writes.
    """
    from . import note_builder, retractions, slack_client, supersede, state as state_mod

    r_cfg = cfg.get("retractions", {})
    if not r_cfg.get("enabled", True):
        print("check-retractions: disabled in config")
        return 0
    mailto = (r_cfg.get("mailto")
              or cfg.get("supersede", {}).get("openalex", {}).get("mailto") or None)
    apply = bool(args.apply)

    state_file = _abs(cfg["paths"]["state_file"])
    state = state_mod.load_state(state_file)
    vault = Path(_abs(cfg["vault"]["path"]))
    records = supersede.load_vault_records(vault / cfg["vault"]["papers_dir"])
    by_doi = {
        state_mod.normalize_doi(r.doi): r
        for r in records.values()
        if r.doi and not r.inactive and r.paper_id in state["papers"]
    }
    print(f"check-retractions: asking Crossref about {len(by_doi)} DOI(s)")
    updates = retractions.fetch_updates(list(by_doi), mailto)

    retracted, flagged = [], []
    for doi, notices in sorted(updates.items()):
        record = by_doi.get(doi)
        if record is None:
            continue
        hit = retractions.retraction_of(notices)
        if hit:
            retracted.append((record, hit))
            continue
        flags = retractions.flags_of(notices)
        if not flags:
            continue
        entry = state["papers"][record.paper_id]
        # Re-flag a known notice too when its callouts are missing or out of
        # date (a note re-rendered by an older build, edited by hand, or still
        # in an older callout layout) — i.e. whenever applying would change it.
        note_text = (vault / entry["note_path"]).read_text(encoding="utf-8")
        if (flags != entry.get("notices")
                or note_builder.apply_notices(note_text, flags) != note_text):
            flagged.append((record, flags))

    for record, hit in retracted:
        print(f"  RETRACTED {record.key}: {hit['doi']} ({hit['date']}, {hit['source']})")
    for record, flags in flagged:
        kinds = ", ".join(retractions.LABELS.get(n["type"], n["type"]) for n in flags)
        print(f"  flagged   {record.key}: {kinds}")
    if not retracted and not flagged:
        print("check-retractions: nothing new")
        return 0
    if not apply:
        print("check-retractions: report only — re-run with --apply to write")
        return 0

    for record, flags in flagged:
        entry = state["papers"][record.paper_id]
        note = vault / entry["note_path"]
        note.write_text(
            note_builder.apply_notices(note.read_text(encoding="utf-8"), flags),
            encoding="utf-8",
        )
        entry["notices"] = flags

    slack_cfg = cfg.get("slack", {})
    webhook = os.environ.get("SLACK_WEBHOOK_URL")
    notify = (bool(slack_cfg.get("enabled")) and bool(webhook)
              and r_cfg.get("slack_notice", True))
    base = (slack_cfg.get("note_base_url") or "").rstrip("/")
    left: set[str] = set()
    for record, hit in retracted:
        entry = state["papers"][record.paper_id]
        left |= set(_mark_retracted(
            state, vault, record.key, hit["doi"], hit["date"],
            hit["source"] or "crossref",
        ) or [])
        # Only a paper the channel was told about needs un-telling.
        if notify and entry.get("slack_posted"):
            slack_client.post_retraction(
                webhook, record.key, record.title, record.doi, hit["doi"],
                hit["date"], f"{base}/{record.key}" if base else None,
            )
    state_mod.save_state(state, state_file)
    if not retracted:
        return 0
    return _refresh_after_retraction(
        cfg, state, "check-retractions", args.no_structures, left
    )


def cmd_recluster(cfg: dict, args) -> int:
    """Force a full re-cluster of the whole archive."""
    args.recluster = True
    return cmd_update(cfg, args)


def cmd_fix_links(cfg: dict, args) -> int:
    """Repair / de-link unresolved [[wikilinks]] across the vault."""
    result = _sanitize_vault_links(cfg, verbose=True)
    print(
        f"fix-links: {result['notes_changed']} note(s) updated — "
        f"{len(result['repaired'])} target(s) repaired, "
        f"{len(result['delinked'])} de-linked"
    )
    for old, new in sorted(result["repaired"].items()):
        print(f"  repaired:  {old} -> {new}")
    for target in result["delinked"]:
        print(f"  de-linked: {target}")
    return 0


def cmd_dedupe_vault(cfg: dict, args) -> int:
    """Find (and optionally merge) notes in the vault that are the same work.

    The one-off backfill for duplicates that predate the supersede logic. Unlike
    the live path this never re-summarizes or re-renders the winner: no new PDF
    is arriving, its note is already correct, and the merge is a tombstone plus
    one frontmatter line.
    """
    import json

    from . import supersede, topics_client, state as state_mod

    vault = _abs(cfg["vault"]["path"])
    papers_dir = cfg["vault"]["papers_dir"]
    papers_path = Path(vault) / papers_dir
    summaries_dir = _abs(cfg["paths"]["summaries_dir"])
    state = state_mod.load_state(_abs(cfg["paths"]["state_file"]))

    records = supersede.load_vault_records(papers_path, Path(summaries_dir))
    index = supersede.build_candidate_index(records)
    print(f"dedupe-vault: scanning {len(records)} notes")

    seen: set[tuple[str, str]] = set()
    pairs: list[tuple] = []
    for key, record in records.items():
        if record.inactive:
            continue
        for cand in supersede.find_candidates(record, records, index):
            pair = tuple(sorted((key, cand.key)))
            if pair in seen:
                continue
            seen.add(pair)
            winner, loser = supersede.direction(records[pair[0]], records[pair[1]])
            pairs.append((loser, winner, cand))

    if not pairs:
        print("dedupe-vault: no candidates")
        return 0

    limit = getattr(args, "limit", None)
    if limit and len(pairs) > limit:
        print(f"dedupe-vault: {len(pairs)} candidates, capped at {limit}")
        pairs = pairs[:limit]

    report = []
    for loser, winner, cand in pairs:
        print(f"  {loser.key} -> {winner.key}"
              f"  [{cand.rule} title={cand.title_score:.2f} "
              f"abstract={cand.abstract_score:.2f} auto={cand.auto}]")
        report.append({
            "loser": loser.key, "winner": winner.key, "rule": cand.rule,
            "title_score": round(cand.title_score, 3),
            "abstract_score": round(cand.abstract_score, 3),
            "auto": cand.auto,
        })

    if not getattr(args, "apply", False):
        out = Path(_abs("data/supersede_candidates.json"))
        out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(f"dedupe-vault: {len(report)} candidate(s) written to {out} "
              f"— re-run with --apply to merge")
        return 0

    claude = _claude(cfg)
    decisions = state.setdefault("supersede_decisions", {})
    applied = 0
    for loser, winner, cand in pairs:
        verdict = supersede.adjudicate(
            loser, winner, cand, claude, claude.reasoning_model, decisions
        )
        if not verdict.applies:
            print(f"  skip {loser.key} -> {winner.key} "
                  f"({verdict.confidence}) — {verdict.reason}")
            continue
        now = _now()
        supersede.write_tombstone(papers_path, loser.key, winner)
        supersede.mark_supersedes(papers_path, winner.key, loser.key)
        supersede.tombstone_state(
            state, loser.paper_id, winner.paper_id,
            f"{papers_dir}/{loser.key}.md", now,
        )
        records[loser.key] = supersede.dataclass_replace(
            records[loser.key], superseded_by=winner.key
        )
        moved = supersede.retarget_chain(
            papers_path, records, state, loser.key, winner.key, now
        )
        if moved:
            print(f"    retargeted {', '.join(moved)} -> {winner.key}")
        entry = state["papers"].setdefault(winner.paper_id, {})
        entry["supersedes"] = loser.key
        applied += 1
        print(f"  merged {loser.key} -> {winner.key} "
              f"({verdict.source}: {verdict.reason})")

    state_mod.save_state(state, _abs(cfg["paths"]["state_file"]))
    if applied:
        register = topics_client.load_topics(_abs(cfg["paths"]["topics_file"]))
        if register:
            _regenerate_topic_notes(cfg, register, state)
        _sanitize_vault_links(cfg)
        print(f"dedupe-vault: merged {applied} pair(s). Structure notes still "
              f"cite the tombstoned keys — run `recluster` to regenerate them.")
    return 0


def cmd_check_published(cfg: dict, args) -> int:
    """Ask OpenAlex whether any preprint note has since been published.

    Upgrades in place, keeping the note's bibtex key: there is no upstream feed
    record for the published version, and minting a key locally would collide
    with whatever `toread` assigns if the paper later arrives through the feed.
    """
    from . import openalex_client, supersede, state as state_mod

    sup_cfg = cfg.get("supersede", {}).get("openalex", {})
    if not sup_cfg.get("enabled", True):
        print("check-published: disabled in config")
        return 0

    vault = _abs(cfg["vault"]["path"])
    papers_dir = cfg["vault"]["papers_dir"]
    papers_path = Path(vault) / papers_dir
    summaries_dir = _abs(cfg["paths"]["summaries_dir"])
    state = state_mod.load_state(_abs(cfg["paths"]["state_file"]))

    records = supersede.load_vault_records(papers_path, Path(summaries_dir))
    # Scan preprints we have not already upgraded, oldest check first, so a
    # capped run rotates through the backlog instead of re-asking about the
    # same handful every time.
    pending = [
        r for r in records.values()
        if r.rank == supersede.RANK_PREPRINT and not r.inactive
        and not (state["papers"].get(r.paper_id) or {}).get("published_doi")
    ]
    pending.sort(
        key=lambda r: (state["papers"].get(r.paper_id) or {}).get("openalex_checked", "")
    )
    cap = int(sup_cfg.get("max_lookups_per_run", 15))
    batch = pending[:cap]
    print(f"check-published: {len(pending)} preprint note(s) unchecked, "
          f"looking up {len(batch)}")

    mailto = sup_cfg.get("mailto") or None
    apply = getattr(args, "apply", False)
    claude = _claude(cfg) if apply else None
    decisions = state.setdefault("supersede_decisions", {})
    found = 0
    for record in batch:
        entry = state["papers"].setdefault(record.paper_id, {})
        # Only an --apply run advances the rotation. A dry run stays read-only so
        # it can be repeated and always reports on the same batch; recording the
        # check there would make two consecutive dry runs show different papers.
        if apply:
            entry["openalex_checked"] = _now()
        work = openalex_client.find_published_version(record, mailto=mailto)
        if work is None:
            continue
        info = openalex_client.describe(work)
        found += 1
        print(f"  {record.key}: {record.doi or '(no doi)'} -> {info['doi']} "
              f"[{info['venue']} {info['year']}]")
        if not apply:
            continue
        # Same gate as the passive path: a title match plus a plausible venue is
        # not on its own enough to rewrite a note's identity.
        candidate = openalex_client.as_record(work)
        cand = supersede.Candidate(
            candidate.key, "openalex",
            supersede.title_sim(record.title, candidate.title), 0.0, True, False,
        )
        verdict = supersede.adjudicate(
            record, candidate, cand, claude, claude.reasoning_model, decisions
        )
        if not verdict.applies:
            print(f"    skipped ({verdict.confidence}) — {verdict.reason}")
            continue
        if supersede.apply_inplace_upgrade(
            papers_path, record.key, info["doi"], info["venue"], info["year"]
        ):
            entry["published_doi"] = info["doi"]
            entry["published_venue"] = info["venue"]
            print(f"    upgraded in place")

    if apply:
        state_mod.save_state(state, _abs(cfg["paths"]["state_file"]))
    elif found:
        print(f"check-published: {found} published version(s) found "
              f"— re-run with --apply to upgrade the notes")
    return 0


def cmd_suggest_classics(cfg: dict, args) -> int:
    """Report the works the vault cites most but does not hold.

    Read-only towards the vault: it refreshes the reference-list cache and writes
    a candidates report. Chosen works are added upstream through Paperpile, so
    `toread` mints their bibtex keys — nothing here creates a note.
    """
    import json

    from . import classics, openalex_client, supersede, state as state_mod

    c_cfg = cfg.get("classics", {})
    if not c_cfg.get("enabled", True):
        print("suggest-classics: disabled in config")
        return 0

    vault = _abs(cfg["vault"]["path"])
    papers_path = Path(vault) / cfg["vault"]["papers_dir"]
    citations_file = _abs(cfg["paths"].get("citations_file", "data/citations.json"))
    report_base = _abs(cfg["paths"].get("classics_report", "data/classics_candidates"))
    mailto = (c_cfg.get("mailto")
              or cfg.get("supersede", {}).get("openalex", {}).get("mailto") or None)

    records = {
        key: r for key, r in supersede.load_vault_records(papers_path).items()
        if not r.inactive
    }
    state = state_mod.load_state(_abs(cfg["paths"]["state_file"]))
    topics_by_key = {
        key: (state["papers"].get(r.paper_id) or {}).get("topics") or []
        for key, r in records.items()
    }

    now = classics.now_utc()
    cache = classics.load_citations(citations_file)
    if getattr(args, "refresh", False):
        cache["works"] = {}
    stale = classics.stale_keys(
        records, cache, now, int(c_cfg.get("recheck_after_days", 30))
    )
    # Drop notes that have left the vault, so the file tracks it exactly.
    gone = [k for k in cache["works"] if k not in records]
    for key in gone:
        del cache["works"][key]
    if stale:
        print(f"suggest-classics: fetching reference lists for {len(stale)} note(s)")
        fetched = openalex_client.references_by_doi(
            [records[k].doi for k in stale], mailto=mailto
        )
        classics.update_cache(cache, records, stale, fetched, now)
    if stale or gone:
        classics.save_citations(cache, citations_file)

    sources = {k for k in records if k in cache["works"]}
    ranked = classics.rank(cache, sources, topics_by_key)
    min_citing = int(getattr(args, "min_citing", None) or c_cfg.get("min_citing", 5))
    # The per-topic view needs works below the overall cut-off: a topic with few
    # indexed notes can only ever give its foundations a handful of citations.
    pool_min = min(min_citing, int(c_cfg.get("topic_min_citing", 3)))
    pool = [c for c in ranked if c["count"] >= pool_min]
    works = {
        wid: openalex_client.describe_candidate(work)
        for wid, work in openalex_client.works_by_id(
            [c["openalex_ids"][0] for c in pool], mailto=mailto
        ).items()
    }
    report = classics.build_report(
        pool, works, records, topics_by_key,
        exclude_types=set(c_cfg.get("exclude_types") or []),
        exclude_dois=set(c_cfg.get("exclude_dois") or []),
    )
    overall = [c for c in report if c["count"] >= min_citing]
    overall = overall[: int(c_cfg.get("max_candidates", 60))]
    topic_view = classics.by_topic(report, int(c_cfg.get("per_topic", 5)))

    entries = [cache["works"][k] for k in sources]
    stats = {
        "sources": len(sources),
        "in_openalex": sum(1 for e in entries if e.get("openalex_id")),
        "with_refs": sum(1 for e in entries if e.get("referenced_works")),
        "distinct_works": len(ranked),
    }
    generated = now.strftime("%Y-%m-%d")
    Path(report_base + ".md").write_text(
        classics.render_markdown(overall, topic_view, stats, generated), encoding="utf-8"
    )
    Path(report_base + ".json").write_text(
        json.dumps({"generated": generated, "stats": stats, "overall": overall,
                    "by_topic": {t: [c["openalex_ids"][0] for c in rows]
                                 for t, rows in topic_view.items()}},
                   indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(f"suggest-classics: {stats['with_refs']}/{stats['sources']} notes have a "
          f"reference list; {len(overall)} work(s) cited by >= {min_citing} notes")
    for cand in overall[:15]:
        book = " [book]" if cand["is_book"] else ""
        print(f"  {cand['count']:>3}  {classics.cite(cand)}. {cand['title'][:80]}{book}")
    print(f"suggest-classics: full report -> {Path(report_base + '.md').relative_to(ROOT)}")
    return 0


def cmd_export_site(cfg: dict, args) -> int:
    """Export the vault to quartz/content/ for the public Quartz website."""
    from . import site_export, topics_client, state as state_mod

    vault = cfg["vault"]
    vault_dir = Path(_abs(vault["path"]))
    subdirs = [vault["papers_dir"], vault["topics_dir"], vault["structures_dir"]]
    content_dir = ROOT / "quartz" / "content"

    topics = topics_client.load_topics(_abs(cfg["paths"]["topics_file"]))
    state = state_mod.load_state(_abs(cfg["paths"]["state_file"]))

    site_title = cfg.get("vault", {}).get("site_title", "Zettelkasten")
    skill = cfg.get("skill") or {}
    stats = site_export.export_site(vault_dir, content_dir, subdirs, topics,
                                    state, site_title=site_title,
                                    skill=skill if skill.get("homepage") else None)
    print(
        f"export-site: {stats['notes']} note(s) -> "
        f"{content_dir.relative_to(ROOT)} "
        f"({stats['stripped']} with dataview blocks stripped)"
    )
    return 0


def cmd_slack_test(cfg: dict, args) -> int:
    """Post one paper's digest to Slack — verify Block Kit rendering / re-post."""
    from . import (
        episodes_client, summarizer, slack_client,
        state as state_mod,
    )

    webhook = os.environ.get("SLACK_WEBHOOK_URL")
    if not webhook:
        print("slack-test: SLACK_WEBHOOK_URL is not set")
        return 1

    key = args.bibtex_key
    papers = _fetch_feed(cfg)
    paper = next((p for p in papers if p.bibtex_key == key), None)
    if paper is None:
        print(f"slack-test: no paper with bibtex key {key!r} in the feed")
        return 1

    summary = summarizer.load_summary(_abs(cfg["paths"]["summaries_dir"]), key)
    if summary is None:
        print(f"slack-test: no cached summary for {key} — run `update` first")
        return 1

    state = state_mod.load_state(_abs(cfg["paths"]["state_file"]))
    topics = state["papers"].get(paper.id, {}).get("topics", [])
    episodes = episodes_client.fetch_episodes(cfg["inputs"]["episodes_url"])

    ep = episodes.get(paper.id) or {}
    ok = slack_client.post_paper(
        webhook, paper, summary, topics, ep.get("audio_url"),
        _note_url(cfg, key), ep.get("apple_url"),
    )
    print(f"slack-test: {'posted' if ok else 'FAILED'} {key} to the webhook")
    return 0 if ok else 1


def _entry_age_days(entry: dict) -> float:
    """Days since the entry was last processed (0 when never recorded)."""
    ts = entry.get("last_processed")
    if not ts:
        return 0.0
    age = datetime.now(timezone.utc) - datetime.fromisoformat(ts)
    return age.total_seconds() / 86400


def social_queue(
    papers: list, state: dict, max_age_days: float, limit: int,
    key: str | None = None, dry_run: bool = False,
) -> list:
    """The `(paper, entry)` pairs `social-post` should announce this run.

    Split out of `cmd_social_post` so the eligibility rules are testable as
    themselves. A paper is announced when its entry carries `social_pending`
    (set by `update` when the paper was first seen — anything older is backlog
    and stays silent), it is still a live note, and it is recent: a paper that
    has waited longer than `max_age_days` (a token expired and nobody
    re-minted it) is dropped rather than announced late. Oldest first, capped
    at `limit` so a bulk import drips out instead of flooding the timelines.

    `key` selects one paper explicitly and bypasses the pending/age rules —
    the manual re-post path, like `slack-test`. A dry run skips papers whose
    preview was already delivered, so each is previewed once.
    """
    from .state import is_inactive

    queue = []
    for paper in papers:
        entry = state["papers"].get(paper.id)
        if entry is None or is_inactive(entry) or paper.is_classic:
            continue
        if key is not None:
            if paper.bibtex_key == key:
                queue.append((paper, entry))
            continue
        if not entry.get("social_pending"):
            continue
        if _entry_age_days(entry) > max_age_days:
            if not dry_run:
                entry.pop("social_pending", None)
                entry.pop("social_blurb", None)
                print(f"  social: {paper.bibtex_key} waited over "
                      f"{max_age_days:g} days — dropped from the queue")
            continue
        if dry_run and entry.get("social_previewed"):
            continue
        queue.append((paper, entry))
    queue.sort(key=lambda pe: pe[1].get("last_processed") or "")
    return queue[:limit]


def cmd_social_post(cfg: dict, args) -> int:
    """Announce newly-added notes on Mastodon, Threads, LinkedIn and Bluesky.

    Runs after the Pages deploy, as its own process: a post links to the note,
    so the note must be live first, and a failure here must never touch the
    vault build. Always exits 0 — a rejected token is reported to the ops
    channel, not turned into a failed run (which would page the auto-fixer for
    something only a human can re-mint).
    """
    from . import slack_client, social_client, summarizer, state as state_mod

    scfg = cfg.get("social") or {}
    if not scfg.get("enabled"):
        print("social-post: disabled in config")
        return 0
    dry_run = bool(getattr(args, "dry_run", False) or scfg.get("dry_run"))
    key = getattr(args, "key", None)

    # A real run posts to the platforms whose token is present. A dry run
    # previews every platform switched on in config, so the posts can be
    # judged before all the tokens exist — but the config-driven dry run still
    # wants at least one token, so a fork that inherits this config and holds
    # no secrets stays silent. An explicit --dry-run always previews.
    active = social_client.active_platforms(cfg)
    if getattr(args, "dry_run", False) or (dry_run and active):
        targets = social_client.enabled_platforms(cfg)
    else:
        targets = [] if dry_run else active
    if not targets:
        print("social-post: no platform is enabled with a token — nothing to do")
        return 0

    state_file = _abs(cfg["paths"]["state_file"])
    state = state_mod.load_state(state_file)

    ops_token = os.environ.get("SLACK_BOT_TOKEN")
    ops_channel = os.environ.get("OPS_SLACK_CHANNEL")

    def notify_ops(text: str) -> bool:
        if not (ops_token and ops_channel):
            return False
        return slack_client.post_ops(ops_token, ops_channel, text)

    def alert_once_a_day(alert_key: str, text: str) -> None:
        """One ops alert per subject per day — the job runs many times a day
        and an expired token would otherwise be reported on every one."""
        today = _now()[:10]
        alerts = state.setdefault("social_alerts", {})
        if alerts.get(alert_key) == today:
            return
        print(f"  social: {text}")
        if notify_ops(f":warning: {text}"):
            alerts[alert_key] = today
            state_mod.save_state(state, state_file)

    # Tokens that expire (Threads, LinkedIn: ~60 days) carry their expiry date
    # in a repo variable; warn a week ahead so re-minting is not a surprise.
    if not dry_run:
        for name in targets:
            expires = os.environ.get(social_client.PLATFORMS[name].expires_env or "")
            if not expires:
                continue
            try:
                left = (datetime.fromisoformat(expires[:10]).date()
                        - datetime.now(timezone.utc).date()).days
            except ValueError:
                continue
            if left <= 7:
                alert_once_a_day(
                    f"{name}-expiry",
                    f"The {name} access token for social posts expires in "
                    f"{max(left, 0)} day(s) ({expires[:10]}) — re-mint it and "
                    f"update the {social_client.PLATFORMS[name].token_env} secret.",
                )

    queue = social_queue(
        _fetch_feed(cfg), state,
        max_age_days=scfg.get("max_age_days", 14),
        limit=scfg.get("max_per_run", 3),
        key=key, dry_run=dry_run,
    )
    if not queue:
        if not dry_run:
            # Persist any queue entries that just aged out.
            state_mod.save_state(state, state_file)
        print("social-post: nothing to announce")
        return 0

    header = social_client.post_header(scfg.get("hashtag"), scfg.get("masthead"))
    note_label = str(scfg.get("note_label") or social_client.NOTE_LABEL)
    site_title = cfg.get("vault", {}).get("site_title") or ""
    summaries_dir = _abs(cfg["paths"]["summaries_dir"])
    mastodon_cfg = (scfg.get("platforms") or {}).get("mastodon") or {}
    instance = mastodon_cfg.get("instance") or "https://mastodon.social"
    bluesky_cfg = (scfg.get("platforms") or {}).get("bluesky") or {}
    limits = {}
    if "mastodon" in targets:
        limits["mastodon"] = social_client.mastodon_limit(instance)

    # Only a platform with room for it (LinkedIn) opens with a description;
    # without one in the targets there is nothing for Claude to write.
    describe = any(social_client.PLATFORMS[name].describe for name in targets)
    claude = None
    if describe:
        try:
            claude = _claude(cfg)
        except Exception as exc:  # noqa: BLE001 - there is a non-LLM fallback
            print(f"social-post: Claude unavailable ({exc}) — "
                  f"using summary abstracts")

    # Write every description before posting anything: the federated Claude
    # credential is minted once for this process and is short-lived, while the
    # posting loop below waits on the note going live and on Threads.
    descriptions: dict[str, str] = {}
    for paper, entry in queue:
        if not describe:
            continue
        cached = entry.get("social_blurb")
        if isinstance(cached, dict):      # ledger shape before 2026-10-01
            cached = cached.get("long")
        # A paper picked by hand (--key) is always described afresh.
        if cached and key is None:
            descriptions[paper.id] = cached
            continue
        summary = summarizer.load_summary(summaries_dir, paper.bibtex_key)
        if summary is None:
            print(f"  social: no summary for {paper.bibtex_key} — "
                  f"posting without a description")
            continue
        descriptions[paper.id] = social_client.social_description(
            paper, summary, claude, getattr(claude, "assign_model", ""),
            supersedes=bool(entry.get("supersedes")),
        )
        if not dry_run:
            # Kept on the entry so a retry, or a platform that comes online
            # later, announces the paper in the same words.
            entry["social_blurb"] = descriptions[paper.id]
    if not dry_run:
        state_mod.save_state(state, state_file)

    blocked: set[str] = set()   # platforms whose token was rejected this run
    for paper, entry in queue:
        blurb = descriptions.get(paper.id, "")
        note_url = _note_url(cfg, paper.bibtex_key)
        if not note_url:
            continue
        if not social_client.note_is_live(note_url):
            print(f"  social: {note_url} is not live yet — "
                  f"{paper.bibtex_key} waits for the next run")
            continue
        citation = social_client.apa_plain(paper)
        posted = dict(entry.get("social") or {})
        card_image = ""
        if not dry_run and "bluesky" in targets and "bluesky" not in posted:
            card_image = social_client.note_image(note_url)

        if dry_run:
            preview = [f"*Social post preview — {paper.bibtex_key}* (dry run, nothing published)"]
            for name in targets:
                texts = social_client.platform_texts(
                    name, blurb, citation, note_url, header, limits.get(name),
                    note_label,
                )
                platform = social_client.PLATFORMS[name]
                for i, text in enumerate(texts):
                    part = f" {i + 1}/{len(texts)}" if len(texts) > 1 else ""
                    preview.append(
                        f"*{name}{part}* ({platform.measure(text)} chars)\n"
                        f"```{platform.display(text)}```"
                    )
            text = "\n\n".join(preview)
            print(text)
            # Remember the preview only for a queued paper: one picked by
            # hand with --key is not waiting to be posted.
            if notify_ops(text) and entry.get("social_pending"):
                entry["social_previewed"] = True
                if blurb:
                    entry["social_blurb"] = blurb
                state_mod.save_state(state, state_file)
            continue

        for name in targets:
            if name in posted or name in blocked:
                continue
            platform = social_client.PLATFORMS[name]
            texts = social_client.platform_texts(
                name, blurb, citation, note_url, header, limits.get(name),
                note_label,
            )
            try:
                url = platform.post(
                    texts,
                    token=os.environ[platform.token_env],
                    instance=instance,
                    key=paper.bibtex_key,
                    note_url=note_url,
                    title=paper.title,
                    author=os.environ.get("LINKEDIN_PERSON_URN", ""),
                    user_id=os.environ.get("THREADS_USER_ID") or "me",
                    handle=bluesky_cfg.get("handle") or "",
                    service=bluesky_cfg.get("service")
                    or social_client.BLUESKY_SERVICE,
                    site=site_title,
                    # The picture of Bluesky's link card, which it cannot
                    # fetch for itself.
                    image=card_image,
                )
                record = {"url": url, "at": _now()}
            except social_client.SocialAuthError as exc:
                blocked.add(name)
                alert_once_a_day(
                    f"{name}-auth",
                    f"Social posts: {name} rejected its access token ({exc}). "
                    f"Re-mint it and update the {platform.token_env} secret; "
                    f"pending papers are posted on the next run after that.",
                )
                continue
            except social_client.SocialError as exc:
                print(f"  social: {name} failed for {paper.bibtex_key} ({exc})")
                if not exc.first_url:
                    continue
                # The first post of a thread is out; record it so the retry
                # does not publish it a second time.
                record = {"url": exc.first_url, "at": _now(), "incomplete": True}
            except Exception as exc:  # noqa: BLE001 - never break the run
                print(f"  social: unexpected {name} error for "
                      f"{paper.bibtex_key} ({exc})")
                continue
            posted[name] = record
            entry["social"] = posted
            # Persist immediately: a crash later in the run must not lead to
            # this post being published again on the next one.
            state_mod.save_state(state, state_file)
            print(f"  social: posted {paper.bibtex_key} to {name}: {record['url']}")

        if all(name in posted for name in targets):
            for flag in ("social_pending", "social_blurb", "social_previewed"):
                entry.pop(flag, None)
            state_mod.save_state(state, state_file)

    return 0


# --- CLI ------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fg-zettelkasten", description=__doc__)
    parser.add_argument("--config", default="config.yml", help="path to config.yml")
    sub = parser.add_subparsers(dest="command", required=True)

    p_bootstrap = sub.add_parser("bootstrap", help="process the whole archive (run once)")
    p_bootstrap.add_argument(
        "--limit", type=int, default=None, help="process only the first N papers"
    )

    sub.add_parser(
        "summarize", help="pipeline stage 1: summarize new papers, then stop"
    )

    p_resum = sub.add_parser(
        "resummarize",
        help="rebuild named papers' summaries and notes from their full PDF text",
    )
    p_resum.add_argument("keys", nargs="+", help="bibtex keys (without 'bibtex:')")

    p_update = sub.add_parser("update", help="incremental daily run")
    p_update.add_argument(
        "--recluster", action="store_true", help="also run a full re-cluster"
    )
    p_update.add_argument(
        "--full", action="store_true",
        help="with --recluster: ignore fingerprints and re-bill every call",
    )

    sub.add_parser("refresh-topics", help="rebuild the topic register from github.io")
    p_recluster = sub.add_parser("recluster", help="force a full re-cluster")
    p_recluster.add_argument(
        "--full", action="store_true",
        help="ignore fingerprints and re-bill every call",
    )
    sub.add_parser("fix-links", help="repair/de-link unresolved [[wikilinks]] in the vault")
    sub.add_parser("export-site", help="export the vault to quartz/content/ for the website")

    p_dedupe = sub.add_parser(
        "dedupe-vault",
        help="find (and optionally merge) notes that are the same work",
    )
    # Reporting is the default; --dry-run is accepted so the safe invocation can
    # be written out explicitly in scripts and docs.
    p_dedupe.add_argument(
        "--apply", action="store_true",
        help="merge the candidates instead of only reporting them",
    )
    p_dedupe.add_argument(
        "--dry-run", action="store_true", help="report only (the default)"
    )
    p_dedupe.add_argument(
        "--limit", type=int, default=None, help="consider only the first N candidates"
    )

    p_published = sub.add_parser(
        "check-published",
        help="ask OpenAlex whether any preprint note has since been published",
    )
    p_published.add_argument(
        "--apply", action="store_true",
        help="upgrade the notes instead of only reporting the findings",
    )
    p_published.add_argument(
        "--dry-run", action="store_true", help="report only (the default)"
    )

    p_classics = sub.add_parser(
        "suggest-classics",
        help="report the works the vault cites most but does not hold (no LLM)",
    )
    p_classics.add_argument(
        "--min-citing", type=int, default=None,
        help="overall cut-off: notes that must cite a work (default: config)",
    )
    p_classics.add_argument(
        "--refresh", action="store_true",
        help="refetch every reference list instead of only the missing ones",
    )

    p_retract = sub.add_parser(
        "retract", help="mark a paper as retracted and drop it from the live vault"
    )
    p_retract.add_argument("bibtex_key", help="bibtex key of the retracted paper")
    p_retract.add_argument("--notice", required=True, help="DOI of the retraction notice")
    p_retract.add_argument("--date", required=True, help="retraction date, YYYY-MM-DD")
    p_retract.add_argument(
        "--no-structures", action="store_true",
        help="rewrite the Topics registers only; leave Structures to the next recluster",
    )

    p_retractions = sub.add_parser(
        "check-retractions",
        help="ask Crossref whether any note was retracted or flagged",
    )
    p_retractions.add_argument(
        "--apply", action="store_true",
        help="retract / flag the notes instead of only reporting the findings",
    )
    p_retractions.add_argument(
        "--dry-run", action="store_true", help="report only (the default)"
    )
    p_retractions.add_argument(
        "--no-structures", action="store_true",
        help="rewrite the Topics registers only; leave Structures to the next recluster",
    )

    p_slack = sub.add_parser(
        "slack-test", help="post one paper's digest to the Slack webhook"
    )
    p_slack.add_argument("bibtex_key", help="bibtex key of a paper already processed")

    p_social = sub.add_parser(
        "social-post",
        help="announce newly-added notes on Mastodon, Threads, LinkedIn and Bluesky",
    )
    p_social.add_argument(
        "--dry-run", action="store_true",
        help="compose and print the posts without publishing anything",
    )
    p_social.add_argument(
        "--key", default=None,
        help="announce this one paper, whether or not it is queued",
    )
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)

    commands = {
        "bootstrap": cmd_bootstrap,
        "summarize": cmd_summarize,
        "resummarize": cmd_resummarize,
        "update": cmd_update,
        "retract": cmd_retract,
        "check-retractions": cmd_check_retractions,
        "refresh-topics": cmd_refresh_topics,
        "recluster": cmd_recluster,
        "dedupe-vault": cmd_dedupe_vault,
        "check-published": cmd_check_published,
        "suggest-classics": cmd_suggest_classics,
        "fix-links": cmd_fix_links,
        "export-site": cmd_export_site,
        "slack-test": cmd_slack_test,
        "social-post": cmd_social_post,
    }
    return commands[args.command](cfg, args) or 0


if __name__ == "__main__":
    sys.exit(main())
