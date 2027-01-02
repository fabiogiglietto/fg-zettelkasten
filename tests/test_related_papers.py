"""The note writer sees each linkable paper's title, authors and year."""

import json
from types import SimpleNamespace

from src import main
from src.feed_client import Paper
from src.note_builder import build_paper_note, render_related

NOTE = '''---
title: "Towards platform observability"
authors: ["Bernhard Rieder", "Jeanette Hofmann"]
year: 2020
bibtex_key: Rieder2020-sl35
topics: [t1]
---

# Towards platform observability
'''
LINE = ("- Rieder2020-sl35: Towards platform observability "
        "(Bernhard Rieder, Jeanette Hofmann, 2020)")


def _paper(key, title="A paper", authors=("Ann Lee",), **kw):
    return Paper(id=f"bibtex:{key}", title=title, authors=list(authors),
                 date_published="2024-05-01", **kw)


def _papers_dir(tmp_path):
    path = tmp_path / "vault" / "Papers"
    path.mkdir(parents=True)
    (path / "Rieder2020-sl35.md").write_text(NOTE, encoding="utf-8")
    return path


def test_related_papers_take_metadata_from_notes_and_feed(tmp_path):
    state = {"papers": {
        "bibtex:Leerssen2024-dr": {"topics": ["t1"]},
        "bibtex:Rieder2020-sl35": {"topics": ["t1", "t2"]},  # no title in state
        "bibtex:New2024-ab": {"topics": ["t1"]},             # note not written yet
        "bibtex:Gone2019-zz": {"topics": ["t1"]},            # no note, not in feed
        "bibtex:Other2021-cd": {"topics": ["t3"]},
    }}
    catalog = main._paper_catalog(
        _papers_dir(tmp_path), [_paper("New2024-ab", "New work")])

    related = main._related_papers(
        state, "bibtex:Leerssen2024-dr", ["t1"], catalog)

    assert render_related(related).split("\n") == [
        LINE, "- New2024-ab: New work (Ann Lee, 2024)", "- Gone2019-zz",
    ]


def test_feed_metadata_wins_over_the_note(tmp_path):
    catalog = main._paper_catalog(
        _papers_dir(tmp_path), [_paper("Rieder2020-sl35", "Corrected title")])

    assert catalog["Rieder2020-sl35"]["title"] == "Corrected title"


def test_long_author_lists_and_missing_fields():
    assert render_related([
        {"key": "A2020-aa", "title": "Many\n hands", "authors": list("WXYZ"), "year": 2020},
        {"key": "B2020-bb", "title": "No authors", "authors": [], "year": ""},
    ]) == "- A2020-aa: Many hands (W, X, Y et al., 2020)\n- B2020-bb: No authors"


class _Claude:
    summary_model = reasoning_model = assign_model = note_model = "m"

    def __init__(self):
        self.prompts = []

    def complete(self, *, model, system, prompt, max_tokens):
        self.prompts.append(prompt)
        return "## Summary\n\nBody."


def test_note_prompt_lists_the_related_papers():
    claude = _Claude()
    build_paper_note(_paper("X2024-aa"), {}, [], [], None, claude, "m")
    assert "topics:\n(none)\n" in claude.prompts[0]


def test_update_gives_a_new_note_the_listed_papers(tmp_path, monkeypatch):
    """End to end through `update`, for a feed paper and an own paper."""
    _papers_dir(tmp_path)
    (tmp_path / "state.json").write_text(json.dumps({
        "papers": {"bibtex:Rieder2020-sl35": {"topics": ["t1"]}},
        "last_full_cluster": None, "papers_since_cluster": 0,
    }))
    (tmp_path / "topics.json").write_text(json.dumps(
        [{"slug": "t1", "name": "T", "description": "d"}]))
    cfg = {
        "paths": {"state_file": str(tmp_path / "state.json"),
                  "topics_file": str(tmp_path / "topics.json"),
                  "summaries_dir": str(tmp_path / "s"),
                  "cache_dir": str(tmp_path / "c")},
        "inputs": {"episodes_url": "x"},
        "vault": {"path": str(tmp_path / "vault"), "papers_dir": "Papers",
                  "topics_dir": "Topics", "structures_dir": "Structures"},
        "supersede": {"enabled": False},
        "processing": {"recluster_threshold": 25},
    }
    claude = _Claude()
    monkeypatch.setattr(main, "_claude", lambda cfg: claude)
    monkeypatch.setattr(main, "_pdf_source", lambda cfg: None)
    monkeypatch.setattr(main, "_fetch_feed", lambda cfg: [
        _paper("Leerssen2024-dr", "Outside the black box", ["Paddy Leerssen"])])
    monkeypatch.setattr(main, "_fetch_own_publications", lambda cfg: [
        _paper("Own2024-aa", "An own paper", is_own=True)])
    monkeypatch.setattr("src.feed_client.is_note_eligible", lambda *a: True)
    monkeypatch.setattr("src.episodes_client.fetch_episodes", lambda url: {})
    monkeypatch.setattr(main, "_summarize", lambda *a: {"pdf_source": "abstract_only"})
    monkeypatch.setattr("src.themes.assign_paper", lambda *a: ["t1"])

    assert main.cmd_update(cfg, SimpleNamespace(recluster=False)) == 0

    feed_prompt, own_prompt = claude.prompts
    assert LINE in feed_prompt
    assert "- Leerssen2024-dr" not in feed_prompt  # never offered itself
    assert LINE in own_prompt
    assert "- Leerssen2024-dr: Outside the black box (Paddy Leerssen, 2024)" in own_prompt
