"""Page-anchored full text: the one shape every PDF-text source returns.

Each source (Paperpile API, Drive folder, open-access URL) extracts text page by
page; `prepare` turns those pages into a single string in which every page
starts with a `[p. N]` marker, strips the reference list, and caps the length
by keeping the head *and* the tail, so a long paper keeps its conclusions.

The page markers are what make the summary checkable: the summarizer anchors
each claim to a page, and `grounding` verifies the quoted span on that page.
"""
from __future__ import annotations

import re
from typing import Iterable, Optional

# First line of a cache file written in this format; `_pdf_text` re-fetches a
# cached text that lacks it (the pre-v2 cache had no page markers and was cut
# at 80k characters).
_CACHE_HEADER_RE = re.compile(r"^<!-- fulltext v2 source=(\S*) -->$")

_PAGE_RE = re.compile(r"^\[p\. (\d+)\]$", re.MULTILINE)
_REFS_RE = re.compile(
    r"^[ \t]*(?:\d{1,2}\.?[ \t]*|[IVX]{1,4}\.[ \t]*)?"
    r"(references|bibliography|works cited|literature cited|reference list|"
    r"references and notes|cited literature)[ \t]*:?[ \t]*$",
    re.IGNORECASE | re.MULTILINE,
)
# The same heading inside a line, for extractions that flatten a page to one
# line: it counts only when the bibliography visibly starts after it — an
# "Author, I." entry, a "[1]" or a "1." item.
_REFS_INLINE_RE = re.compile(
    # Case-sensitive throughout: a heading is capitalised ("References" or
    # "REFERENCES"), and the lookahead must see a real "Surname, I." entry —
    # not the word "references" in a sentence followed by any "word, word".
    r"(?:(?<=\s)|^)(References|REFERENCES|Bibliography|BIBLIOGRAPHY|"
    r"Works Cited|WORKS CITED|Literature Cited|LITERATURE CITED)"
    r"[ :]+(?=[A-Z][\w'’\-]+,\s*(?:[A-Z]\.|[A-Z][a-z]+)|\[1\]|1\.\s)"
)
# A references heading counts only in the last part of the text: an earlier
# match is a table of contents or a sentence fragment, not the bibliography.
_REFS_MIN_POSITION = 0.6
# Share of a capped text kept from the end (discussion, conclusions).
_TAIL_SHARE = 0.25
OMITTED = "[... middle of the paper omitted for length ...]"


def page_marker(n: int) -> str:
    return f"[p. {n}]"


def _clean_page(text: str) -> str:
    """Normalise whitespace inside a page, keeping its line structure."""
    text = text.replace("\r", "\n")
    text = re.sub(r"[ \t\f\v ]+", " ", text)
    text = re.sub(r" ?\n ?", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def assemble_pages(pages: Iterable[tuple[int, str]]) -> str:
    """Join (page number, text) pairs into one `[p. N]`-marked string."""
    parts = []
    for number, text in pages:
        cleaned = _clean_page(text or "")
        if cleaned:
            parts.append(f"{page_marker(number)}\n{cleaned}")
    return "\n\n".join(parts)


def strip_references(text: str) -> str:
    """Drop the reference list: everything from the last References heading.

    Only a heading in the last 40% of the text counts. When none is found the
    text is returned unchanged — keeping a bibliography is harmless, cutting a
    paper's body is not.
    """
    cut = None
    for pattern in (_REFS_RE, _REFS_INLINE_RE):
        for match in pattern.finditer(text):
            if match.start() >= _REFS_MIN_POSITION * len(text):
                cut = match.start()
        if cut is not None:
            break
    if cut is None:
        return text
    # Drop the page marker left dangling when the list starts a page.
    return re.sub(r"\n*\[p\. \d+\]\s*$", "", text[:cut].rstrip())


def cap(text: str, max_chars: int) -> tuple[str, bool]:
    """At most about `max_chars` characters: the head and the last quarter.

    Returns (text, capped). Cuts fall on paragraph breaks where possible, so a
    page marker is never split.
    """
    if len(text) <= max_chars:
        return text, False
    tail_len = int(max_chars * _TAIL_SHARE)
    head_len = max_chars - tail_len
    head = text[:head_len]
    head = head[: head.rfind("\n\n")] if "\n\n" in head[head_len // 2:] else head
    tail = text[-tail_len:]
    if "\n\n" in tail[: tail_len // 2]:
        tail = tail[tail.find("\n\n") + 2:]
    # Keep the reader oriented: the tail opens with the page it falls on.
    if not tail.startswith("[p. "):
        page = last_page_before(text, len(text) - len(tail))
        if page is not None:
            tail = f"{page_marker(page)}\n{tail}"
    return f"{head.rstrip()}\n\n{OMITTED}\n\n{tail.lstrip()}", True


def last_page_before(text: str, pos: int) -> Optional[int]:
    """The number of the page marker that precedes position `pos`, if any."""
    page = None
    for match in _PAGE_RE.finditer(text, 0, pos):
        page = int(match.group(1))
    return page


def prepare(pages: Iterable[tuple[int, str]], max_chars: int) -> Optional[str]:
    """Pages -> marked, reference-free, capped text; None when nothing is left."""
    assembled = assemble_pages(pages)
    text = strip_references(assembled)
    if not text:
        return None
    stripped = len(text) < len(assembled)
    text, capped = cap(text, max_chars)
    print(f"  fulltext: {len(assembled)} chars, references "
          f"{'stripped' if stripped else 'not found'} -> {len(text)} chars"
          f"{' (capped: head + tail kept)' if capped else ''}")
    return text


def split_pages(text: str) -> dict[int, str]:
    """{page number: text} of a `[p. N]`-marked string; {} when unmarked."""
    pages: dict[int, str] = {}
    matches = list(_PAGE_RE.finditer(text))
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        number = int(match.group(1))
        pages[number] = (pages.get(number, "") + " " + text[match.end():end]).strip()
    return pages


def is_marked(text: Optional[str]) -> bool:
    """Whether `text` carries page markers (new-format extraction)."""
    return bool(text) and _PAGE_RE.search(text) is not None


def to_cache(text: str, source: Optional[str]) -> str:
    """The cache-file form of `text`: a v2 header line naming its source."""
    return f"<!-- fulltext v2 source={source or ''} -->\n{text}"


def from_cache(raw: str) -> Optional[tuple[str, Optional[str]]]:
    """(text, source) from a cache file; None if it predates the v2 format."""
    header, _, text = raw.partition("\n")
    match = _CACHE_HEADER_RE.match(header)
    if not match:
        return None
    return text, match.group(1) or None
