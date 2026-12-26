"""What `ClaudeClient.complete` sends per model, and which replies it refuses."""

from contextlib import nullcontext
from types import SimpleNamespace

import pytest

pytest.importorskip("anthropic")

from src.claude_client import ClaudeClient  # noqa: E402


def _client(monkeypatch, stop_reason="end_turn", effort=None):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    client = ClaudeClient("s", "r", effort=effort)
    sent = {}
    message = SimpleNamespace(
        stop_reason=stop_reason,
        stop_details=SimpleNamespace(category="bio"),
        content=[SimpleNamespace(type="thinking", thinking=""),
                 SimpleNamespace(type="text", text="answer")],
    )

    def stream(**kwargs):
        sent.update(kwargs)
        return nullcontext(SimpleNamespace(get_final_message=lambda: message))

    client._client = SimpleNamespace(
        beta=SimpleNamespace(messages=SimpleNamespace(stream=stream)))
    return client, sent


def _ask(client, model):
    return client.complete(model=model, system="s", prompt="p")


def test_effort_and_fallback_follow_the_model(monkeypatch):
    client, sent = _client(monkeypatch, effort={"claude-opus-5-6": "medium",
                                                "claude-haiku-5-5": "low"})
    assert _ask(client, "claude-opus-5-6") == "answer"
    assert sent["output_config"] == {"effort": "medium"}
    assert sent["fallbacks"] == "default" and sent["betas"]

    sent.clear()
    _ask(client, "claude-haiku-5-5")
    assert sent["output_config"] == {"effort": "low"}
    assert "fallbacks" not in sent and "betas" not in sent


def test_an_older_model_is_sent_neither(monkeypatch):
    """A fork that syncs this code before changing its models must not break."""
    client, sent = _client(monkeypatch)
    _ask(client, "claude-haiku-4-5")
    assert not {"output_config", "fallbacks", "betas"} & set(sent)


@pytest.mark.parametrize("stop_reason", ["refusal", "max_tokens"])
def test_a_declined_or_cut_off_reply_is_never_returned(monkeypatch, stop_reason):
    client, _ = _client(monkeypatch, stop_reason)
    with pytest.raises(RuntimeError):
        _ask(client, "claude-opus-5-6")
