"""Deterministic faithfulness check: are a summary's quotes really in the paper?

The summarizer anchors each claim, method and finding to a page with a short
verbatim quote (`summary["evidence"]`). This module looks every quote up in the
page-marked full text — no LLM, no network — and records how many hold:

  verified    the quote is on the cited page (or straddles its edge)
  relocated   the quote is in the paper but on another page; the page is fixed
  unverified  the quote is not in the paper: the claim is unsupported as given

Matching is on normalised word tokens (Unicode compatibility forms, so the
ligatures and accents of PDF extraction compare equal; case and punctuation
ignored), first exactly, then by word-trigram overlap for the small edits a
model makes when quoting (a dropped word, a changed hyphenation).
"""
from __future__ import annotations

import re
import unicodedata
from typing import Optional

from . import fulltext

ANCHORED_FIELDS = ("key_claims", "methods", "findings")
# Share of a quote's word trigrams that must occur in the page for a fuzzy hit.
_FUZZY_MIN = 0.8
# Quotes shorter than this many words are too generic to verify either way.
_MIN_QUOTE_WORDS = 4


def _tokens(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", unicodedata.normalize("NFKC", text))
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    # Re-join words that PDF extraction hyphenated across a line break.
    text = re.sub(r"(\w)-\s+(\w)", r"\1\2", text)
    return re.findall(r"\w+", text)


def _trigrams(tokens: list[str]) -> set[tuple[str, ...]]:
    return {tuple(tokens[i:i + 3]) for i in range(len(tokens) - 2)}


class _Page:
    def __init__(self, text: str):
        self.tokens = _tokens(text)
        self.joined = " " + " ".join(self.tokens) + " "
        self.trigrams = _trigrams(self.tokens)

    def contains(self, quote_tokens: list[str]) -> bool:
        if " " + " ".join(quote_tokens) + " " in self.joined:
            return True
        grams = _trigrams(quote_tokens)
        if not grams:
            return False
        return len(grams & self.trigrams) / len(grams) >= _FUZZY_MIN


class Document:
    """The page-marked full text, indexed for quote lookups."""

    def __init__(self, text: str):
        self.pages = {n: _Page(t) for n, t in fulltext.split_pages(text).items()}
        self.whole = _Page(text)

    def locate(self, quote: str, page: Optional[int]) -> tuple[str, Optional[int]]:
        """(status, page) of `quote`; status is verified/relocated/unverified/short."""
        tokens = _tokens(quote or "")
        if len(tokens) < _MIN_QUOTE_WORDS:
            return "short", page
        if page in self.pages:
            # A quote may run onto the next page: check the pair joined.
            pair = " ".join(
                " ".join(self.pages[n].tokens) for n in (page, page + 1)
                if n in self.pages
            )
            if self.pages[page].contains(tokens) or _Page(pair).contains(tokens):
                return "verified", page
        for number, candidate in self.pages.items():
            if candidate.contains(tokens):
                return "relocated", number
        if self.whole.contains(tokens):
            # Straddles a page break we could not attribute; keep the page given.
            return "verified", page
        return "unverified", page


def verify(summary: dict, text: str) -> dict:
    """Check `summary["evidence"]` against `text`; fix relocated pages in place.

    Returns the grounding report also stored as `summary["grounding"]`:
    {"anchored", "verified", "relocated", "unverified": [{field, index, quote}],
     "ratio"}. `ratio` is (verified + relocated) / anchored, or None when the
    summary carries no checkable quote.
    """
    doc = Document(text)
    report = {"anchored": 0, "verified": 0, "relocated": 0, "unverified": []}
    for field in ANCHORED_FIELDS:
        for index, anchor in enumerate((summary.get("evidence") or {}).get(field) or []):
            if not anchor or not anchor.get("quote"):
                continue
            status, page = doc.locate(anchor["quote"], anchor.get("page"))
            if status == "short":
                continue
            report["anchored"] += 1
            if status == "unverified":
                report["unverified"].append(
                    {"field": field, "index": index, "quote": anchor["quote"]}
                )
                anchor["verified"] = False
                continue
            report[status] += 1
            anchor["page"] = page
            anchor["verified"] = True
    anchored = report["anchored"]
    report["ratio"] = (
        round((report["verified"] + report["relocated"]) / anchored, 3)
        if anchored else None
    )
    summary["grounding"] = report
    return report
