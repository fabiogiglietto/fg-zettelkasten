"""Paperpile API PDF source.

Focus: the lookup must hit the exact citekey (the search is full-text, so
other papers can match), text_content must be resumed when it truncates, and
every failure must return None so the Drive fallback still runs. The text
comes back page-marked (`[p. N]`), a resumed page joined back into one page.
"""

from src.feed_client import Paper
from src.main import _pdf_source
from src.paperpile_client import ChainedPdfSource, PaperpileClient


class _Resp:
    def __init__(self, status=200, payload=None, headers=None):
        self.status_code = status
        self._payload = payload
        self.headers = headers or {}

    def json(self):
        return self._payload


class _Session:
    """Canned responses keyed by path; records every call."""

    def __init__(self, routes):
        self.routes = routes
        self.headers = {}
        self.calls = []

    def get(self, url, params=None, timeout=None):
        path = url.split("/v1", 1)[1]
        self.calls.append((path, dict(params or {})))
        handler = self.routes.get(path)
        if handler is None:
            return _Resp(404, {})
        return handler(params or {}) if callable(handler) else handler


def _client(routes):
    session = _Session(routes)
    return PaperpileClient("test-key", session=session), session


PAPER = Paper(id="bibtex:Lompe2026-vm", title="The link has died")

SEARCH = _Resp(200, {"data": [
    {"id": "ref-other", "citekey": "Smith2025-ab"},   # merely mentions the key
    {"id": "ref-1", "citekey": "Lompe2026-vm"},
]})
FILES = _Resp(200, {"data": [
    {"id": "supp", "primary": False, "content_type": "application/pdf"},
    {"id": "pdf-1", "primary": True, "content_type": "application/pdf"},
]})


def _page(page, text, truncated=False, end=None):
    return {"range_index": 0, "page": page, "start": 0,
            "end": end if end is not None else len(text),
            "page_bytes": len(text), "text": text, "truncated": truncated}


def test_text_found_by_exact_citekey():
    client, session = _client({
        "/references": SEARCH,
        "/files": FILES,
        "/files/pdf-1/text_content": _Resp(200, {
            "file_id": "pdf-1", "total_pages": 2,
            "content": [_page(1, "First  page."), _page(2, "Second page.")],
        }),
    })

    assert client.get_pdf_text(PAPER) == "[p. 1]\nFirst page.\n\n[p. 2]\nSecond page."
    assert session.calls[1] == ("/files", {"reference": "ref-1"})
    assert session.headers["Authorization"] == "Bearer test-key"


def test_no_exact_citekey_match_returns_none():
    client, session = _client({
        "/references": _Resp(200, {"data": [{"id": "x", "citekey": "Lompe2026-vmx"}]}),
    })

    assert client.get_pdf_text(PAPER) is None
    assert [c[0] for c in session.calls] == ["/references"]


def test_reference_without_primary_pdf_returns_none():
    client, _ = _client({
        "/references": SEARCH,
        "/files": _Resp(200, {"data": [
            {"id": "supp", "primary": False, "content_type": "application/pdf"},
        ]}),
    })

    assert client.get_pdf_text(PAPER) is None


def test_truncated_page_is_resumed_from_its_end_offset():
    def text_content(params):
        if "start" not in params:
            return _Resp(200, {"file_id": "pdf-1", "total_pages": 2, "content": [
                _page(1, "AAAA"), _page(2, "BB", truncated=True, end=2),
            ]})
        assert params["page_start"] == 2 and params["start"] == 2
        return _Resp(200, {"file_id": "pdf-1", "total_pages": 2,
                           "content": [_page(2, "CC")]})

    client, _ = _client({"/references": SEARCH, "/files": FILES,
                         "/files/pdf-1/text_content": text_content})

    # The resumed piece continues page 2 at a byte offset: no separator.
    assert client.get_pdf_text(PAPER) == "[p. 1]\nAAAA\n\n[p. 2]\nBBCC"


def test_resume_starts_at_first_truncated_page_not_last_entry():
    def text_content(params):
        if "start" not in params:
            return _Resp(200, {"file_id": "pdf-1", "total_pages": 3, "content": [
                _page(1, "AA", truncated=True, end=2),
                _page(2, "", truncated=True, end=0),
                _page(3, "", truncated=True, end=0),
            ]})
        assert params["page_start"] == 1 and params["start"] == 2
        return _Resp(200, {"file_id": "pdf-1", "total_pages": 3, "content": [
            _page(1, "aa"), _page(2, "BB"), _page(3, "CC"),
        ]})

    client, _ = _client({"/references": SEARCH, "/files": FILES,
                         "/files/pdf-1/text_content": text_content})

    assert client.get_pdf_text(PAPER) == "[p. 1]\nAAaa\n\n[p. 2]\nBB\n\n[p. 3]\nCC"


def test_long_text_keeps_head_and_tail():
    pages = [_page(n, f"page {n} " + "x" * 300) for n in range(1, 21)]
    client, _ = _client({
        "/references": SEARCH, "/files": FILES,
        "/files/pdf-1/text_content": _Resp(200, {
            "file_id": "pdf-1", "total_pages": 20, "content": pages,
        }),
    })

    text = client.get_pdf_text(PAPER, max_chars=2000)
    assert len(text) < 2200
    assert text.startswith("[p. 1]\npage 1")
    assert "[p. 20]\npage 20" in text          # the conclusion survives
    assert "middle of the paper omitted" in text


def test_rate_limit_is_waited_out(monkeypatch):
    monkeypatch.setattr("src.paperpile_client.time.sleep", lambda s: None)
    responses = iter([_Resp(429, {}, {"Retry-After": "1"}), SEARCH])
    client, _ = _client({
        "/references": lambda p: next(responses),
        "/files": FILES,
        "/files/pdf-1/text_content": _Resp(200, {
            "file_id": "pdf-1", "total_pages": 1, "content": [_page(1, "ok")],
        }),
    })

    assert client.get_pdf_text(PAPER) == "[p. 1]\nok"


def test_http_error_returns_none():
    client, _ = _client({"/references": _Resp(500, {})})

    assert client.get_pdf_text(PAPER) is None


class _Fixed:
    def __init__(self, text):
        self.text = text
        self.called = False

    def get_pdf_text(self, paper, max_chars=80000):
        self.called = True
        return self.text


def test_chain_falls_back_to_drive_when_paperpile_has_nothing():
    paperpile, drive = _Fixed(None), _Fixed("from drive")
    chain = ChainedPdfSource([("paperpile", paperpile), ("drive", drive)])

    assert chain.get_pdf_text(PAPER) == "from drive"
    assert paperpile.called and drive.called


def test_chain_reports_which_source_served():
    chain = ChainedPdfSource([("paperpile", _Fixed(None)), ("drive", _Fixed("d"))])

    assert chain.get_pdf_text_with_source(PAPER) == ("d", "drive")
    assert ChainedPdfSource([("drive", _Fixed(None))]).get_pdf_text_with_source(
        PAPER) == (None, None)


def test_chain_stops_at_first_text():
    paperpile, drive = _Fixed("from paperpile"), _Fixed("from drive")
    chain = ChainedPdfSource([("paperpile", paperpile), ("drive", drive)])

    assert chain.get_pdf_text(PAPER) == "from paperpile"
    assert not drive.called


def test_pdf_source_needs_both_flag_and_key(monkeypatch):
    monkeypatch.delenv("GOOGLE_APPLICATION_CREDENTIALS", raising=False)
    monkeypatch.delenv("GOOGLE_DRIVE_FOLDER_ID", raising=False)

    monkeypatch.setenv("PAPERPILE_API_KEY", "k")
    assert _pdf_source({"paperpile": {"enabled": False}}) is None
    assert _pdf_source({}) is None

    source = _pdf_source({"paperpile": {"enabled": True}})
    assert [name for name, _ in source.sources] == ["paperpile"]

    monkeypatch.delenv("PAPERPILE_API_KEY")
    assert _pdf_source({"paperpile": {"enabled": True}}) is None
