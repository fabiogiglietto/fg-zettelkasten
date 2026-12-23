"""The code must not carry one kasten's identity.

What identifies this deployment belongs in config.yml or in the repo's Actions
secrets and variables. (scripts/build_skill_bundle.py names the source skill it
retargets, so it is exempt.)
"""

import re
from pathlib import Path

import pytest

from src.feed_contract import schema_url
from src.main import load_config
from src.note_builder import render_podcast_block

ROOT = Path(__file__).resolve().parents[1]
CODE = sorted(
    p for d in ("src", "scripts", ".github") for p in (ROOT / d).rglob("*")
    if p.suffix in {".py", ".yml", ".sh"} and p.name != "build_skill_bundle.py"
)
OWNER = re.compile(r"fabiogiglietto|\bFabio's\b")
EMAIL = re.compile(r"[\w.+\[\]-]+@[\w-]+(?:\.[\w-]+)+")
ALLOWED_EMAIL = re.compile(
    r"@(example\.(com|org)|users\.noreply\.github\.com|v?\d[\d.]*)$")


def personal_emails(text):
    return [e for e in EMAIL.findall(text) if not ALLOWED_EMAIL.search(e)]


@pytest.mark.parametrize("path", CODE, ids=lambda p: str(p.relative_to(ROOT)))
def test_code_names_no_deployment(path):
    text = path.read_text(encoding="utf-8")
    assert not OWNER.findall(text)
    assert not personal_emails(text)


def test_contact_email_comes_from_the_environment(monkeypatch):
    monkeypatch.delenv("GITHUB_REPOSITORY", raising=False)
    monkeypatch.setenv("CONTACT_EMAIL", "me@example.com")
    assert load_config()["supersede"]["openalex"]["mailto"]


def write_config(tmp_path, text):
    path = tmp_path / "config.yml"
    path.write_text(text, encoding="utf-8")
    return str(path)


def test_a_configured_contact_wins(monkeypatch, tmp_path):
    monkeypatch.delenv("GITHUB_REPOSITORY", raising=False)
    monkeypatch.setenv("CONTACT_EMAIL", "env@example.com")
    cfg = load_config(write_config(
        tmp_path, "supersede: {openalex: {mailto: file@example.com}}"))
    assert cfg["supersede"]["openalex"]["mailto"] == "file@example.com"


def test_an_unedited_copy_stops(monkeypatch, tmp_path):
    path = write_config(tmp_path, "skill: {repo: Owner/kasten}")
    monkeypatch.setenv("GITHUB_REPOSITORY", "someone/else")
    with pytest.raises(SystemExit, match="config.yml describes Owner/kasten"):
        load_config(path)
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/kasten")
    assert load_config(path)


@pytest.mark.parametrize("feed, expected", [
    ("https://api.github.com/repos/o/feed/contents/output/feed.json",
     "https://raw.githubusercontent.com/o/feed/main/schema/feed.schema.json"),
    ("https://raw.githubusercontent.com/o/feed/main/output/feed.json",
     "https://raw.githubusercontent.com/o/feed/main/schema/feed.schema.json"),
    ("https://example.org/feed.json", ""),
])
def test_schema_is_the_producers_own(feed, expected):
    assert schema_url(feed) == expected


def test_podcast_block_credits_the_show_behind_the_audio():
    release = "https://github.com/Owner/my-show/releases/download/audio/x.mp3"
    assert ("A [my-show](https://owner.github.io/my-show/) episode"
            in render_podcast_block({"audio_url": release}))
    assert ("A podcast episode"
            in render_podcast_block({"audio_url": "https://example.org/x.mp3"}))
