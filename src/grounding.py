"""Deterministic faithfulness check: are a summary's quotes really in the paper?

The summarizer anchors each claim, method and finding to a page with a short
verbatim quote (`summary["evidence"]`). This module looks every quote up in the
page-marked full text — no LLM, no network — and records how many hold:

  verified    the quote is on the cited page (or starts there and runs on)
  relocated   the quote is in the paper but on another page; the page is fixed
  unverified  the quote is not in the paper: the claim is unsupported as given

Matching is on normalised word tokens (Unicode compatibility forms, so the
ligatures and accents of PDF extraction compare equal; case and punctuation
ignored), first exactly, then as a near match — the same words in the same
order within one short window — for the small edits a model makes when
quoting (a dropped word, a changed hyphenation). Some PDFs extract without
the spaces between words ("Inrecentyears,agrowingbody"); for those a quote
also matches when it occurs in the page with all spaces removed. Page markers
are never part of the text a quote is matched against.
"""
from __future__ import annotations

import math
import re
import unicodedata
from difflib import SequenceMatcher
from typing import Optional

from . import fulltext

ANCHORED_FIELDS = ("key_claims", "methods", "findings")
# Share of a quote's words that a near match must reproduce, in order, inside
# one window barely longer than the quote.
_FUZZY_MIN = 0.85
# Quotes shorter than this many words are too generic to verify either way.
_MIN_QUOTE_WORDS = 4
# A space-free match (text extracted without word spaces) needs at least this
# many letters, so that a short run of letters never matches by chance.
_MIN_SQUEEZED_CHARS = 24


def _tokens(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", unicodedata.normalize("NFKC", text))
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    # Re-join words that PDF extraction hyphenated across a line break.
    text = re.sub(r"(\w)-\s+(\w)", r"\1\2", text)
    return re.findall(r"\w+", text)


class _Page:
    """A page (or a run of pages) as normalised tokens, for quote lookups."""

    def __init__(self, tokens: list[str]):
        self.tokens = tokens
        self.joined = " " + " ".join(tokens) + " "
        self.squeezed = "".join(tokens)
        self._positions: Optional[dict[str, list[int]]] = None

    def _index(self) -> dict[str, list[int]]:
        if self._positions is None:
            self._positions = {}
            for i, token in enumerate(self.tokens):
                self._positions.setdefault(token, []).append(i)
        return self._positions

    def contains(self, quote: list[str]) -> bool:
        """Whether `quote` occurs here as one contiguous, ordered passage.

        Exact first; otherwise a near match inside a single window little
        longer than the quote, so a dropped or changed word is tolerated but
        words gathered from different places on the page never add up.
        """
        if " " + " ".join(quote) + " " in self.joined:
            return True
        squeezed = "".join(quote)
        if len(squeezed) >= _MIN_SQUEEZED_CHARS and squeezed in self.squeezed:
            return True
        n = len(quote)
        slack = max(2, n // 5)
        need = math.ceil(_FUZZY_MIN * n)
        max_inserted = max(1, n // 8)
        index = self._index()
        tried = set()
        # Anchor a window on any of the quote's first few words (the first
        # word itself may be the one the model changed).
        for j, word in enumerate(quote[:3]):
            for i in index.get(word, ()):
                start = max(0, i - j - slack)
                if start in tried:
                    continue
                tried.add(start)
                window = self.tokens[start:start + n + 2 * slack]
                blocks = [
                    b for b in SequenceMatcher(
                        None, window, quote, autojunk=False
                    ).get_matching_blocks() if b.size
                ]
                matched = sum(b.size for b in blocks)
                if matched < need:
                    continue
                # Page words the quote skips over: a near match may drop or
                # change a word, not splice text from around other words.
                inserted = (blocks[-1].a + blocks[-1].size - blocks[0].a) - matched
                if inserted <= max_inserted:
                    return True
        return False


class Document:
    """The page-marked full text, indexed for quote lookups."""

    def __init__(self, text: str):
        self.pages = {
            n: _Page(_tokens(t)) for n, t in fulltext.split_pages(text).items()
        }

    def _pair(self, first: int) -> Optional[_Page]:
        """Pages `first` and `first + 1` joined, without the page markers."""
        if first in self.pages and first + 1 in self.pages:
            return _Page(self.pages[first].tokens + self.pages[first + 1].tokens)
        return None

    def locate(self, quote: str, page: Optional[int]) -> tuple[str, Optional[int]]:
        """(status, page) of `quote`; status is verified/relocated/unverified/short.

        A quote that crosses a page break is cited to the page it starts on;
        one lying wholly on another page is `relocated` there, so a note never
        cites a page that does not hold the passage.
        """
        tokens = _tokens(quote or "")
        if len(tokens) < _MIN_QUOTE_WORDS:
            return "short", page
        if page in self.pages and self.pages[page].contains(tokens):
            return "verified", page
        for number, candidate in self.pages.items():
            if number != page and candidate.contains(tokens):
                return "relocated", number
        # Not on any single page: it may straddle a break. Prefer the breaks
        # touching the cited page.
        if page is not None:
            for first in (page, page - 1):
                pair = self._pair(first)
                if pair is not None and pair.contains(tokens):
                    return ("verified" if first == page else "relocated"), first
        for first in sorted(self.pages):
            pair = self._pair(first)
            if pair is not None and pair.contains(tokens):
                return "relocated", first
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
