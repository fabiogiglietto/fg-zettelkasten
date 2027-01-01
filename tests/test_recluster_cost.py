"""The two Monday savings: structure notes in one Message Batch
(`processing.structure_batch`) and a register that is kept for four weeks
(`topics.refresh_every_days`)."""

import argparse
import json
import threading
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from types import SimpleNamespace

import pytest

from src import claude_client, main, topics_client


# --- ClaudeClient.complete_batch ---------------------------------------------

def _message(text="body", stop_reason="end_turn"):
    return {"id": "msg_1", "type": "message", "role": "assistant", "model": "m",
            "content": [{"type": "text", "text": text}], "stop_reason": stop_reason,
            "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}


class _Api:
    """A local stand-in for the batches endpoints, driven by the real SDK."""

    def __init__(self, results, polls_until_done=1, create_status=200):
        self.results, self.polls_left = results, polls_until_done
        self.create_status = create_status
        self.sent, self.cancelled = None, False
        api = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def _reply(self, body, status=200):
                data = body if isinstance(body, bytes) else json.dumps(body).encode()
                self.send_response(status)
                self.send_header("content-type", "application/json")
                self.send_header("content-length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_POST(self):
                body = self.rfile.read(int(self.headers.get("content-length") or 0))
                if self.path.endswith("/cancel"):
                    api.cancelled = True
                elif api.create_status != 200:
                    return self._reply({"type": "error", "error": {
                        "type": "invalid_request_error", "message": "no"}},
                        api.create_status)
                else:
                    api.sent = json.loads(body)
                self._reply(api.batch(False))

            def do_GET(self):
                if self.path.endswith("/results"):
                    return self._reply(b"".join(
                        json.dumps({"custom_id": cid, "result": r}).encode() + b"\n"
                        for cid, r in api.results.items()))
                api.polls_left -= 1
                self._reply(api.batch(api.cancelled or api.polls_left <= 0))

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def batch(self, ended):
        now = "2026-12-28T05:00:00Z"
        return {"id": "msgbatch_1", "type": "message_batch", "created_at": now,
                "expires_at": now, "ended_at": now if ended else None,
                "archived_at": None, "cancel_initiated_at": None,
                "processing_status": "ended" if ended else "in_progress",
                "request_counts": {"processing": 0, "succeeded": 0, "errored": 0,
                                   "canceled": 0, "expired": 0},
                "results_url": f"{self.url}/v1/messages/batches/msgbatch_1/results"
                               if ended else None}


@pytest.fixture
def batch_api(monkeypatch):
    pytest.importorskip("anthropic")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    monkeypatch.setattr(claude_client, "_BATCH_POLL_SECONDS", 0.01)
    started = []

    def start(*args, **kwargs):
        api = _Api(*args, **kwargs)
        started.append(api)
        monkeypatch.setenv("ANTHROPIC_BASE_URL", api.url)
        return api, claude_client.ClaudeClient(
            "s", "claude-sonnet-5-6", effort={"claude-sonnet-5-6": "medium"})

    yield start
    for api in started:
        api.server.shutdown()
        api.server.server_close()


def _requests(*keys):
    return {k: {"model": "claude-sonnet-5-6", "system": "sys", "prompt": k,
                "max_tokens": 32000} for k in keys}


def test_batch_returns_only_the_usable_replies(batch_api):
    api, client = batch_api({
        "r3": {"type": "expired"},
        "r1": {"type": "succeeded", "message": _message("", "refusal")},
        "r2": {"type": "errored", "error": {"type": "error", "error": {
            "type": "api_error", "message": "boom"}}},
        "r4": {"type": "succeeded", "message": _message("cut", "max_tokens")},
        "r0": {"type": "succeeded", "message": _message("body of a")},
    }, polls_until_done=3)
    done = client.complete_batch(_requests("a", "b", "c", "d", "e"), 1)
    assert done == {"a": "body of a"}
    assert not api.cancelled

    first = api.sent["requests"][0]
    assert first["custom_id"] == "r0"
    # `fallbacks` and `stream` are rejected inside a batch.
    assert first["params"] == {
        "model": "claude-sonnet-5-6", "max_tokens": 32000,
        "system": [{"type": "text", "text": "sys"}],
        "messages": [{"role": "user", "content": "a"}],
        "output_config": {"effort": "medium"},
    }


def test_a_late_batch_is_cancelled_and_its_finished_part_kept(batch_api):
    api, client = batch_api({
        "r0": {"type": "succeeded", "message": _message("body of a")},
        "r1": {"type": "canceled"},
    }, polls_until_done=10**6)
    assert client.complete_batch(_requests("a", "b"), 0.001) == {"a": "body of a"}
    assert api.cancelled


def test_a_batch_that_cannot_be_sent_yields_nothing(batch_api):
    _, client = batch_api({}, create_status=400)
    assert client.complete_batch(_requests("a"), 1) == {}


def test_status_checks_survive_a_blip_but_not_an_outage(batch_api, monkeypatch):
    _, client = batch_api({})
    calls = []

    def flaky(batch_id):
        calls.append(batch_id)
        if len(calls) < 3:
            raise RuntimeError("blip")
        return SimpleNamespace(processing_status="ended")

    client._client = SimpleNamespace(messages=SimpleNamespace(
        batches=SimpleNamespace(retrieve=flaky)))
    assert client._batch_ended("b", 60)

    def down(batch_id):
        calls.append(batch_id)
        raise RuntimeError("down")

    calls.clear()
    client._client.messages.batches.retrieve = down
    assert not client._batch_ended("b", 60)
    assert len(calls) == claude_client._BATCH_MAX_POLL_ERRORS


# --- structure notes ---------------------------------------------------------

class _FakeClaude:
    reasoning_model = "reasoning"

    def __init__(self, delivered=(), structure_model="structure"):
        self.structure_model = structure_model
        self.delivered, self.batched, self.called = delivered, [], []
        self.models = set()

    def complete_batch(self, requests, max_wait_minutes):
        self.batched.append((sorted(requests), max_wait_minutes))
        self.models |= {r["model"] for r in requests.values()}
        return {k: f"batch {k}\n" for k in self.delivered}

    def complete(self, *, prompt, model, **kwargs):
        self.models.add(model)
        slug = prompt.splitlines()[0].removeprefix("Topic: ").lower()
        self.called.append(slug)
        return f"call {slug}\n"


def _structures(tmp_path, claude, batch_cfg, **kwargs):
    register = [{"slug": s, "name": s.upper(), "description": ""} for s in "ab"]
    state = kwargs.pop("state", None) or {"papers": {
        "bibtex:P1": {"topics": ["a"]}, "bibtex:P2": {"topics": ["b"]}}}
    papers = {k: SimpleNamespace(bibtex_key=k, title=k) for k in ("P1", "P2")}
    cfg = {"vault": {"path": str(tmp_path), "structures_dir": "Structures"},
           "processing": {"incremental_recluster": True, **batch_cfg}}
    main._generate_structure_notes(cfg, register, state, papers, {}, claude, **kwargs)
    return state


ON = {"structure_batch": {"enabled": True, "max_wait_minutes": 90}}


def test_notes_the_batch_misses_are_written_with_normal_calls(tmp_path):
    claude = _FakeClaude(delivered=["a"])
    state = _structures(tmp_path, claude, ON, batch=True)
    assert claude.batched == [(["a", "b"], 90)]
    assert claude.called == ["b"]
    note = (tmp_path / "Structures" / "a.md").read_text()
    assert note.startswith("---\ntype: structure\nslug: a\n")
    assert note.endswith("---\n\n# A\n\nbatch a\n")
    assert (tmp_path / "Structures" / "b.md").read_text().endswith("\n\ncall b\n")

    # Unchanged inputs: the next recluster sends nothing at all.
    again = _FakeClaude()
    _structures(tmp_path, again, ON, batch=True, state=state)
    assert not again.batched and not again.called


def test_structure_notes_use_their_own_model_on_both_paths(tmp_path):
    claude = _FakeClaude(delivered=["a"])  # "b" falls back to a normal call
    state = _structures(tmp_path, claude, ON, batch=True)
    assert claude.batched and claude.called == ["b"]
    assert claude.models == {"structure"}

    # Another structure model makes every note stale; that is what has to be
    # timed against the four-weekly register refresh.
    other = _FakeClaude(structure_model="other")
    _structures(tmp_path, other, ON, batch=True, state=state)
    assert other.batched == [(["a", "b"], 90)]


@pytest.mark.parametrize("batch_cfg, batch", [({}, True), (ON, False)])
def test_no_batch_unless_configured_and_asked_for(tmp_path, batch_cfg, batch):
    claude = _FakeClaude()
    _structures(tmp_path, claude, batch_cfg, batch=batch)
    assert not claude.batched
    assert claude.called == ["a", "b"]


# --- refresh-topics ----------------------------------------------------------

def _refresh(tmp_path, monkeypatch, age, every):
    """Run refresh-topics with changed signals; return the synthesis count."""
    topics_file = tmp_path / "topics.json"
    topics_file.write_text(json.dumps([{"slug": "old", "name": "Old"}]))
    meta = tmp_path / "topics.meta.json"
    if age is not None:
        day = datetime.now(timezone.utc).date() - timedelta(days=age)
        meta.write_text(json.dumps({"synthesized_on": day.isoformat()}))
    calls = []
    monkeypatch.setattr(topics_client, "fetch_signals", lambda *a: {"x": "changed"})
    monkeypatch.setattr(topics_client, "synthesize_register", lambda *a: (
        calls.append(1) or [{"slug": "new", "name": "New", "is_emergent": False}]))
    monkeypatch.setattr(main, "_claude", lambda cfg: None)
    monkeypatch.setattr(main, "_regenerate_topic_notes", lambda *a: None)
    cfg = {"paths": {"topics_file": str(topics_file),
                     "state_file": str(tmp_path / "state.json")},
           "inputs": {"github_io_base": "", "github_io_signals": []},
           "topics": {"skip_unchanged_signals": True, **every}}
    assert main.cmd_refresh_topics(cfg, argparse.Namespace()) == 0
    slug = json.loads(topics_file.read_text())[0]["slug"]
    assert slug == ("new" if calls else "old")
    if calls:
        assert topics_client.days_since_synthesis(str(topics_file)) == 0
    return len(calls)


@pytest.mark.parametrize("age, every, expected", [
    (21, {"refresh_every_days": 28}, 0),
    (28, {"refresh_every_days": 28}, 1),
    (None, {"refresh_every_days": 28}, 1),   # no date recorded yet
    (7, {}, 1),                              # unset: every run, as before
])
def test_register_is_kept_until_it_is_old_enough(
    tmp_path, monkeypatch, age, every, expected
):
    assert _refresh(tmp_path, monkeypatch, age, every) == expected
