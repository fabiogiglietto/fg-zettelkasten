"""A new podcast episode edits the note's link in place, without a Claude call."""

from types import SimpleNamespace

from src import state as state_mod
from src.main import classify_feed_paper, link_podcast, refresh_podcast_links
from src.note_builder import apply_podcast, build_paper_note

EPISODE = {
    "audio_url": "https://github.com/o/show/releases/download/audio/A2026-ab.mp3",
    "spotify_url": "https://open.spotify.com/episode/x",
    "apple_url": None,
}
PAPER = SimpleNamespace(
    id="bibtex:A2026-ab", bibtex_key="A2026-ab", title="A: study", authors=["Ann Lee"],
    date_published="2026-01-01", doi="10.1/x", url="https://e.org", journal="J",
    volume=None, pages=None, abstract="abs", academic={}, discovery_date="2026-01-02",
)


class _Claude:
    def complete(self, **kwargs):
        return "## Summary\n\nWritten from the full text (p. 3).\n\n## Connections\n\nNone."


def _note(podcast, kind=None):
    return build_paper_note(PAPER, {"pdf_source": "drive"}, ["t"], [], podcast,
                            _Claude(), "m", kind=kind)


def _entry(podcast=False, abstract="abs"):
    return {"podcast_linked": podcast,
            "content_hash": state_mod.content_hash(abstract, podcast)}


def test_in_place_link_matches_a_full_render():
    for kind in (None, "own"):
        assert apply_podcast(_note(None, kind), EPISODE, kind) == _note(EPISODE, kind)
        assert apply_podcast(_note(EPISODE, kind), EPISODE, kind) == _note(EPISODE, kind)


def test_withdrawn_episode_removes_the_link():
    text = apply_podcast(_note(EPISODE), None)

    assert "## Podcast" not in text and EPISODE["audio_url"] not in text
    assert "Written from the full text (p. 3)." in text


def test_link_podcast_settles_the_paper(tmp_path):
    path = tmp_path / "A2026-ab.md"
    path.write_text(_note(None), encoding="utf-8")
    entry = _entry()

    assert link_podcast(entry, path, "abs", EPISODE, None)
    assert path.read_text(encoding="utf-8") == _note(EPISODE)
    assert entry["podcast_linked"] is True
    assert classify_feed_paper(entry, state_mod.content_hash("abs", True)) == "unchanged"


def test_changed_abstract_or_missing_note_still_gets_a_full_render(tmp_path):
    path = tmp_path / "A2026-ab.md"
    entry = _entry()
    before = dict(entry)

    assert not link_podcast(entry, path, "abs", EPISODE, None)      # no note yet
    path.write_text(_note(None), encoding="utf-8")
    assert not link_podcast(entry, path, "new abstract", EPISODE, None)
    assert entry == before
    assert path.read_text(encoding="utf-8") == _note(None)


def test_refresh_adds_platform_links_found_after_the_note_was_linked(tmp_path):
    later = {**EPISODE, "apple_url": "https://podcasts.apple.com/e?i=1"}
    state = {"papers": {
        "bibtex:A2026-ab": {"podcast_linked": True},
        "bibtex:Winner2026-cd": {},                      # inherited the episode
        "bibtex:Gone2026-ef": {"retracted": True},
        "bibtex:Unlinked2026-gh": {},
        "bibtex:NoNote2026-ij": {},
    }}
    notes = {"A2026-ab": _note(EPISODE), "Winner2026-cd": _note(EPISODE),
             "Gone2026-ef": _note(EPISODE), "Unlinked2026-gh": _note(None)}
    for key, text in notes.items():
        (tmp_path / f"{key}.md").write_text(text, encoding="utf-8")
    episodes = {"bibtex:A2026-ab": later}

    assert refresh_podcast_links(state, tmp_path, episodes) == ["A2026-ab", "Winner2026-cd"]
    assert (tmp_path / "A2026-ab.md").read_text(encoding="utf-8") == _note(later)
    for key in ("Gone2026-ef", "Unlinked2026-gh"):
        assert (tmp_path / f"{key}.md").read_text(encoding="utf-8") == notes[key]
    assert refresh_podcast_links(state, tmp_path, episodes) == []
