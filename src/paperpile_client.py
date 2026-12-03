"""Paperpile API PDF source: a paper's full text, looked up by its citekey.

The feed's join key is the Paperpile citekey (`bibtex:<citekey>`), so the
Paperpile API can hand back a paper's PDF text without the filename matching
that `drive_client` relies on. The text is Paperpile's own stored extraction.

Three calls per paper:
  1. GET /references?q=<citekey>   -> the reference whose citekey is an exact match
  2. GET /files?reference=<id>     -> its primary PDF
  3. GET /files/<id>/text_content  -> page texts, resumed until the paper ends

The pages become one `[p. N]`-marked string (`fulltext.prepare`).

Never raises: any failure returns None, and the caller falls back to Drive.
Papers not in Paperpile (e.g. Slack suggestions) simply return None.
"""
from __future__ import annotations

import time
from typing import Optional

import requests

from . import fulltext
from .feed_client import Paper

API_BASE = "https://api.paperpile.com/v1"
# Largest text budget a single text_content call accepts.
_MAX_BYTES_PER_CALL = 100_000
_MAX_RATE_LIMIT_WAITS = 3
# Text fetched per paper before stripping references and capping: the whole
# paper in practice (Paperpile serves only the first 100 pages anyway), so the
# cap can keep the conclusions instead of whatever came first.
_FETCH_CHARS = 1_500_000
_TIMEOUT = 60


class PaperpileClient:
    """Read-only client for the Paperpile REST API (beta)."""

    def __init__(self, api_key: str, base_url: str = API_BASE, session=None):
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        self.session.headers["Authorization"] = f"Bearer {api_key}"

    # -- HTTP -------------------------------------------------------------

    def _get(self, path: str, **params) -> Optional[dict]:
        """GET a JSON resource; None on any error. Waits out 429s."""
        url = f"{self.base_url}{path}"
        for _ in range(_MAX_RATE_LIMIT_WAITS + 1):
            try:
                resp = self.session.get(url, params=params, timeout=_TIMEOUT)
            except requests.RequestException as exc:
                print(f"  paperpile: request failed for {path} ({exc})")
                return None
            if resp.status_code == 429:
                wait = _retry_after(resp)
                print(f"  paperpile: rate limited, waiting {wait}s")
                time.sleep(wait)
                continue
            if resp.status_code == 404:
                return None
            if resp.status_code >= 400:
                print(f"  paperpile: HTTP {resp.status_code} for {path}")
                return None
            try:
                return resp.json()
            except ValueError:
                print(f"  paperpile: non-JSON response for {path}")
                return None
        print(f"  paperpile: still rate limited after {_MAX_RATE_LIMIT_WAITS} waits")
        return None

    # -- lookups ----------------------------------------------------------

    def find_reference_id(self, citekey: str) -> Optional[str]:
        """The id of the reference whose citekey is exactly `citekey`.

        The search is full-text, so it can also return papers that merely
        mention the key; only an exact citekey match counts.
        """
        data = self._get("/references", q=citekey, limit=10)
        for ref in (data or {}).get("data", []):
            if ref.get("citekey") == citekey:
                return ref.get("id")
        return None

    def find_primary_pdf_id(self, reference_id: str) -> Optional[str]:
        """The file id of the reference's primary PDF, if it has one."""
        data = self._get("/files", reference=reference_id)
        for f in (data or {}).get("data", []):
            if f.get("primary") and f.get("content_type") == "application/pdf":
                return f.get("id")
        return None

    def text_content(self, file_id: str, max_chars: int) -> list[tuple[int, str]]:
        """The PDF's stored text as (page, text) pairs, up to about `max_chars`.

        text_content caps each call at 100 kB; when a page is cut short, the
        next call resumes from that page's returned `end` offset and the two
        pieces are joined back into one page.
        """
        pages: dict[int, str] = {}
        total = 0
        params = {"max_bytes": _MAX_BYTES_PER_CALL}
        while total < max_chars:
            data = self._get(f"/files/{file_id}/text_content", **params)
            if not data:
                break
            content = data.get("content") or []
            if not content:
                break
            # Stop at the first page the budget cut short: anything after it
            # in this response is incomplete too, and is fetched on resume.
            last = content[-1]
            for entry in content:
                text = entry.get("text") or ""
                page = int(entry.get("page", 0))
                if text:
                    pages[page] = pages.get(page, "") + text
                    total += len(text)
                if entry.get("truncated"):
                    last = entry
                    break
            last_page = int(last.get("page", 0))
            total_pages = int(data.get("total_pages") or 0)
            if last.get("truncated"):
                # Resume inside the page that ran out of budget.
                params = {
                    "page_start": last_page,
                    "page_end": max(total_pages, last_page),
                    "start": int(last.get("end", 0)),
                    "max_bytes": _MAX_BYTES_PER_CALL,
                }
            elif last_page < total_pages:
                params = {
                    "page_start": last_page + 1,
                    "page_end": total_pages,
                    "max_bytes": _MAX_BYTES_PER_CALL,
                }
            else:
                break
        return sorted(pages.items())

    # -- the DriveClient-compatible entry point ---------------------------

    def get_pdf_text(self, paper: Paper, max_chars: int = 80000) -> Optional[str]:
        """Page-marked full text of `paper`'s primary PDF in Paperpile, or None.

        The whole paper is fetched (up to `_FETCH_CHARS`), then the reference
        list is stripped and the length capped head-and-tail by `fulltext`.
        """
        try:
            citekey = paper.bibtex_key
            if not citekey:
                return None
            ref_id = self.find_reference_id(citekey)
            if not ref_id:
                return None
            file_id = self.find_primary_pdf_id(ref_id)
            if not file_id:
                return None
            pages = self.text_content(file_id, max(max_chars, _FETCH_CHARS))
        except Exception as exc:  # noqa: BLE001 - optional source, never fatal
            print(f"  paperpile: unexpected error for {paper.id} ({exc})")
            return None
        if not pages:
            return None
        return fulltext.prepare(pages, max_chars)


class ChainedPdfSource:
    """Try each PDF-text source in order; the first non-empty text wins.

    Exposes the same `get_pdf_text` as `DriveClient`, so `_pdf_text` and its
    callers need not know how many sources there are.
    """

    def __init__(self, sources: list[tuple[str, object]]):
        self.sources = sources

    def get_pdf_text(self, paper: Paper, max_chars: int = 80000) -> Optional[str]:
        return self.get_pdf_text_with_source(paper, max_chars)[0]

    def get_pdf_text_with_source(
        self, paper: Paper, max_chars: int = 80000
    ) -> tuple[Optional[str], Optional[str]]:
        """(text, name of the source that served it), or (None, None)."""
        for name, source in self.sources:
            text = source.get_pdf_text(paper, max_chars=max_chars)
            if text:
                print(f"  pdf text from {name}: {paper.bibtex_key}")
                return text, name
        return None, None


def _retry_after(resp) -> int:
    try:
        return max(1, min(int(resp.headers.get("Retry-After", "10")), 120))
    except ValueError:
        return 10
