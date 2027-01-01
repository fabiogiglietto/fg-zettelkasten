"""Thin wrapper around the Anthropic SDK.

Centralises model selection, prompt caching of stable prefixes, and JSON
response parsing so the rest of the project never touches the SDK directly.
Claude does *all* LLM work in this project (see CLAUDE.md).
"""
from __future__ import annotations

import json
import os
import re
import time
from typing import Optional


def credential_source() -> Optional[str]:
    """Which credential the Anthropic SDK will resolve, or None if it finds none.

    Deliberately not a bare `ANTHROPIC_API_KEY` check. In CI the credentials
    come from Workload Identity Federation: the workflow writes a short-lived
    GitHub OIDC token to a file and the SDK exchanges it for an access token.
    There is no API key at all on that path, so gating on one would silently
    disable every Claude call in production while still working locally.

    Federation needs the whole quartet; a partial set is a misconfiguration,
    not a usable credential.
    """
    if os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN"):
        return "api-key"
    federated = (
        os.environ.get("ANTHROPIC_FEDERATION_RULE_ID")
        and os.environ.get("ANTHROPIC_ORGANIZATION_ID")
        and os.environ.get("ANTHROPIC_SERVICE_ACCOUNT_ID")
        and (
            os.environ.get("ANTHROPIC_IDENTITY_TOKEN_FILE")
            or os.environ.get("ANTHROPIC_IDENTITY_TOKEN")
        )
    )
    return "federation" if federated else None


def _extract_json(text: str):
    """Parse a JSON value out of a model response.

    Tolerates a ```json fenced block or leading/trailing prose around the
    JSON payload — Claude is asked for bare JSON but this keeps parsing robust.
    """
    fenced = re.search(r"```(?:json)?\s*(.+?)\s*```", text, re.DOTALL)
    candidate = fenced.group(1) if fenced else text
    candidate = candidate.strip()
    try:
        return json.loads(candidate)
    except json.JSONDecodeError:
        pass
    # Fall back to the first complete JSON value in the response, ignoring any
    # trailing prose the model appended after it (raw_decode stops at the end
    # of the first value rather than guessing a closing brace by rfind).
    start = min(
        (i for i in (candidate.find("{"), candidate.find("[")) if i != -1),
        default=-1,
    )
    if start != -1:
        try:
            value, _ = json.JSONDecoder().raw_decode(candidate, start)
            return value
        except json.JSONDecodeError:
            pass
    raise ValueError(f"no JSON found in response: {text[:200]!r}")


def json_list(value) -> list:
    """Normalize a `complete_json` reply that is expected to be a JSON array.

    Claude is asked for a bare array but sometimes wraps it in an object
    (`{"topics": [...]}`); unwrap the first list value so one off-shape reply
    cannot abort a whole run. Anything else normalizes to an empty list, which
    every caller already treats as "the model proposed nothing".
    """
    if isinstance(value, list):
        return value
    if isinstance(value, dict):
        return next((v for v in value.values() if isinstance(v, list)), [])
    return []


def json_obj(value) -> dict:
    """Normalize a `complete_json` reply that is expected to be a JSON object.

    The mirror of `json_list`: unwraps a single-object array. Callers that
    persist the result must still reject an empty dict rather than cache it.
    """
    if isinstance(value, dict):
        return value
    if isinstance(value, list):
        return next((v for v in value if isinstance(v, dict)), {})
    return {}


# Models whose safety classifiers can decline a request and that support the
# server-side fallback: the API re-runs a declined request on the model Anthropic
# recommends, so a false positive on one paper does not stop the whole run.
# Haiku has no such fallback, and older models do not need it.
_FALLBACK_MODELS = frozenset({
    "claude-opus-5-5", "claude-opus-5-6",
    "claude-sonnet-5-5", "claude-sonnet-5-6",
})
_FALLBACK_BETA = "server-side-fallback-2026-07-01"

# Message batches (`complete_batch`): how often to ask for the status, how many
# failed status calls in a row mean "give up", and how long a cancelled batch
# may take to wind down before its results are abandoned.
_BATCH_POLL_SECONDS = 60
_BATCH_MAX_POLL_ERRORS = 5
_BATCH_CANCEL_SECONDS = 600


def _response_text(model: str, response, max_tokens: int) -> str:
    """The reply's text; raises when it was declined or cut off."""
    if response.stop_reason == "refusal":
        details = getattr(response, "stop_details", None)
        category = getattr(details, "category", None) or "no category given"
        raise RuntimeError(f"{model} declined the request ({category})")
    if response.stop_reason == "max_tokens":
        raise RuntimeError(
            f"{model} response cut off at max_tokens={max_tokens}"
        )
    return "".join(
        block.text for block in response.content if block.type == "text"
    )


class ClaudeClient:
    def __init__(
        self,
        summary_model: str,
        reasoning_model: str,
        api_key: Optional[str] = None,
        assign_model: Optional[str] = None,
        note_model: Optional[str] = None,
        effort: Optional[dict[str, str]] = None,
        structure_model: Optional[str] = None,
    ):
        import anthropic  # lazy import: keep the package importable pre-`pip install`

        self.summary_model = summary_model
        self.reasoning_model = reasoning_model
        # Topic assignment is classification-grade work; a config without
        # `assign_model` keeps the pre-tiering behavior (reasoning_model).
        self.assign_model = assign_model or reasoning_model
        # Paper-note bodies (the Connections paragraph lives there) get their
        # own knob so they can run on a stronger model than the other prose.
        self.note_model = note_model or reasoning_model
        # Structure notes likewise. The id is part of their fingerprint, so a
        # new value makes the next recluster rewrite all of them.
        self.structure_model = structure_model or reasoning_model
        # {model id: effort level}; a model not listed is sent no effort.
        self.effort = dict(effort or {})
        # An explicit api_key still wins (tests, callers that inject one), but
        # the default path constructs zero-arg so the SDK can resolve either an
        # API key or a federated identity token. Passing api_key= unconditionally
        # would pin tier 1 of the credential chain and defeat federation.
        if api_key:
            self._client = anthropic.Anthropic(api_key=api_key)
        else:
            if credential_source() is None:
                raise RuntimeError(
                    "No Anthropic credentials: set ANTHROPIC_API_KEY, or set "
                    "ANTHROPIC_FEDERATION_RULE_ID / _ORGANIZATION_ID / "
                    "_SERVICE_ACCOUNT_ID / _IDENTITY_TOKEN_FILE for federation"
                )
            self._client = anthropic.Anthropic()

    def complete(
        self,
        *,
        model: str,
        system: str,
        prompt: str,
        max_tokens: int = 16000,
    ) -> str:
        """Single-turn completion returning the text response.

        `max_tokens` covers the model's thinking as well as its answer, so it
        needs headroom well beyond the expected reply. A declined or cut-off
        response raises: callers persist what they get (summaries, notes), and
        a partial one must never be saved as if it were complete.
        """
        # No prompt-cache breakpoint on the system prompt: every per-stage
        # system prompt here is 170-425 tokens, below the cache minimum
        # (512 tokens on the current models), so a `cache_control` marker
        # would silently never cache. The volatile per-paper content (PDF text,
        # summary) is unique per call and uncacheable too. Add a breakpoint back
        # only if a system prompt ever grows past the model's minimum.
        params = self._params(model, system, prompt, max_tokens)
        options: dict = {}
        if model in _FALLBACK_MODELS:
            options["fallbacks"] = "default"
            options["betas"] = [_FALLBACK_BETA]

        # Streamed because the SDK refuses a non-streaming request whose
        # max_tokens could take longer than its HTTP timeout.
        with self._client.beta.messages.stream(**params, **options) as stream:
            response = stream.get_final_message()
        return _response_text(model, response, max_tokens)

    def _params(self, model: str, system: str, prompt: str, max_tokens: int) -> dict:
        """The request fields a normal call and a batch entry share."""
        params: dict = {
            "model": model,
            "max_tokens": max_tokens,
            "system": [{"type": "text", "text": system}],
            "messages": [{"role": "user", "content": prompt}],
        }
        if model in self.effort:
            params["output_config"] = {"effort": self.effort[model]}
        return params

    def complete_batch(
        self, requests: dict[str, dict], max_wait_minutes: float
    ) -> dict[str, str]:
        """Run several `complete` calls as one Message Batch, at half the price.

        `requests` maps a caller's key to `complete`'s keyword arguments (all
        four). Blocks until the batch ends; after `max_wait_minutes` it cancels
        what is left and keeps what finished. Returns {key: text} for the
        usable replies only and never raises on an API failure: a missing key —
        declined, cut off, errored, unfinished, or the batch never started — is
        the caller's to redo with `complete`, which also has the
        declined-request fallback that batches reject.
        """
        # Batch ids allow only [A-Za-z0-9_-]{1,64}; keys are the caller's.
        keys = {f"r{i}": key for i, key in enumerate(requests)}
        batches = self._client.messages.batches
        try:
            batch = batches.create(requests=[
                {"custom_id": cid, "params": self._params(**requests[key])}
                for cid, key in keys.items()
            ])
        except Exception as exc:  # noqa: BLE001 - the caller has a fallback
            print(f"  batch: could not be sent ({exc})", flush=True)
            return {}
        print(f"  batch: {batch.id} sent with {len(keys)} request(s)", flush=True)

        if not self._batch_ended(batch.id, max_wait_minutes * 60):
            print(f"  batch: {batch.id} not finished — cancelling the rest",
                  flush=True)
            try:
                batches.cancel(batch.id)
            except Exception as exc:  # noqa: BLE001 - it may just have ended
                print(f"  batch: cancel failed ({exc})", flush=True)
            if not self._batch_ended(batch.id, _BATCH_CANCEL_SECONDS):
                print(f"  batch: {batch.id} abandoned", flush=True)
                return {}

        done: dict[str, str] = {}
        try:
            for entry in batches.results(batch.id):
                key = keys[entry.custom_id]
                if entry.result.type != "succeeded":
                    error = getattr(entry.result, "error", "")
                    print(f"  batch: {key} {entry.result.type} {error}".rstrip(),
                          flush=True)
                    continue
                try:
                    text = _response_text(
                        requests[key]["model"], entry.result.message,
                        requests[key]["max_tokens"],
                    )
                except RuntimeError as exc:
                    print(f"  batch: {key}: {exc}", flush=True)
                    continue
                if text.strip():
                    done[key] = text
        except Exception as exc:  # noqa: BLE001 - keep what was read so far
            print(f"  batch: results could not be read in full ({exc})", flush=True)
        print(f"  batch: {len(done)} of {len(keys)} usable", flush=True)
        return done

    def _batch_ended(self, batch_id: str, wait_seconds: float) -> bool:
        """Poll until the batch ends; False on timeout or repeated errors."""
        deadline = time.monotonic() + wait_seconds
        errors = 0
        while True:
            try:
                status = self._client.messages.batches.retrieve(
                    batch_id).processing_status
                if status == "ended":
                    return True
                errors = 0
            except Exception as exc:  # noqa: BLE001 - one blip must not lose the batch
                errors += 1
                print(f"  batch: status check failed ({exc})", flush=True)
                if errors >= _BATCH_MAX_POLL_ERRORS:
                    return False
            left = deadline - time.monotonic()
            if left <= 0:
                return False
            time.sleep(min(_BATCH_POLL_SECONDS, left))

    def complete_json(self, **kwargs):
        """`complete` followed by a tolerant JSON parse of the response."""
        return _extract_json(self.complete(**kwargs))
