"""Validate the toread feed against its published JSON Schema.

The normative contract lives in the producer repo
(toread/schema/feed.schema.json); the vendored copy in schema/ is the
fallback so a raw.githubusercontent.com outage cannot block ingestion.
Validation is fail-fast: an invalid feed aborts the run *before* any vault
or state mutation, turning contract drift into a loud workflow failure
instead of silently malformed notes.

One schema serves both chains — team-only fields (`submitted_by`) are
optional in it — so the mine-zettelkasten fork inherits this unchanged.
The own-publications feed is *not* validated here (different producer).
"""
from __future__ import annotations

import json
import logging
import re
from pathlib import Path

import jsonschema
import requests

logger = logging.getLogger(__name__)

# Owner and repo of a feed served from GitHub (Contents API or raw CDN).
_GITHUB_FEED = re.compile(
    r"^https://(?:api\.github\.com/repos|raw\.githubusercontent\.com)/([^/]+/[^/]+)/"
)
VENDORED_SCHEMA = Path(__file__).resolve().parent.parent / "schema" / "feed.schema.json"


class FeedContractError(ValueError):
    """The fetched feed violates the published contract."""


def schema_url(feed_url: str) -> str:
    """Where the feed's producer publishes its schema, or "" when unknown."""
    match = _GITHUB_FEED.match(feed_url)
    if not match:
        return ""
    return (f"https://raw.githubusercontent.com/{match[1]}/main/"
            "schema/feed.schema.json")


def _load_schema(url: str = "", timeout: int = 10) -> dict:
    """Published schema first (always current), vendored copy as fallback."""
    if not url:
        return json.loads(VENDORED_SCHEMA.read_text(encoding="utf-8"))
    try:
        resp = requests.get(url, timeout=timeout)
        resp.raise_for_status()
        return resp.json()
    except Exception as exc:
        logger.warning(
            "Could not fetch published schema (%s); using vendored copy", exc
        )
        with open(VENDORED_SCHEMA) as f:
            return json.load(f)


def validate_toread_feed(
    feed_data: dict, feed_url: str = "", max_errors: int = 10
) -> None:
    """Raise FeedContractError if the feed violates the contract."""
    validator = jsonschema.Draft202012Validator(_load_schema(schema_url(feed_url)))
    errors = sorted(validator.iter_errors(feed_data), key=lambda e: e.json_path)
    if errors:
        details = "; ".join(
            f"{e.json_path}: {e.message}" for e in errors[:max_errors]
        )
        raise FeedContractError(
            f"toread feed violates the published contract "
            f"({len(errors)} error(s)): {details}"
        )
