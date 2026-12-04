"""A Slack suggestion is never summarized from its abstract.

toread accepts a Slack suggestion only with its PDF, so a missing PDF text
downstream is a configuration fault (Drive folder unset/unshared, filename
mismatch), not a paper without a PDF. With `slack.require_pdf_for_suggestions`
such a paper is held — no summary, retried next run — and ops is alerted.
"""

import json
from types import SimpleNamespace

import src.main as main
from src.feed_client import Paper, _item_to_paper


def _paper(key, slack=True):
    return Paper(id=f"bibtex:{key}", title=f"Title {key}",
                 is_slack_suggestion=slack,
                 slack_permalink="https://slack.example/p1" if slack else None)


class _Source:
    def __init__(self, texts):
        self.texts = texts

    def get_pdf_text(self, paper, max_chars=80000):
        return self.texts.get(paper.bibtex_key)


def _cfg(tmp_path, require=True):
    return {"slack": {"require_pdf_for_suggestions": require},
            "paths": {"cache_dir": str(tmp_path / "cache")},
            "claude": {"max_pdf_chars": 80000}}


def test_feed_item_with_slack_block_is_a_suggestion():
    item = {"id": "bibtex:Slack1-sl1", "title": "T",
            "_slack_suggestion": {"permalink": "https://slack.example/p"}}
    assert _item_to_paper(item).is_slack_suggestion
    assert not _item_to_paper({"id": "bibtex:A2026-xx", "title": "T"}).is_slack_suggestion


def test_suggestion_without_pdf_text_is_held_and_alerted(tmp_path, monkeypatch):
    alerts = []
    monkeypatch.setattr(main, "_alert_held_suggestions", lambda held: alerts.append(held))
    papers = [_paper("Slack1-sl1"), _paper("Slack2-sl2"), _paper("Plain2026-ab", slack=False)]
    source = _Source({"Slack2-sl2": "full text"})

    keep, held = main._hold_pdfless_suggestions(
        _cfg(tmp_path), source, papers, tmp_path / "summaries")

    assert [p.bibtex_key for p in held] == ["Slack1-sl1"]
    # A paper that is not a suggestion may still fall back to its abstract.
    assert [p.bibtex_key for p in keep] == ["Slack2-sl2", "Plain2026-ab"]
    assert alerts == [held]


def test_suggestion_with_existing_summary_is_not_held(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "_alert_held_suggestions", lambda held: None)
    summaries = tmp_path / "summaries"
    summaries.mkdir()
    (summaries / "Slack1-sl1.json").write_text('{"pdf_source": "drive"}')

    keep, held = main._hold_pdfless_suggestions(
        _cfg(tmp_path), _Source({}), [_paper("Slack1-sl1")], summaries)

    assert held == [] and len(keep) == 1


def test_flag_off_holds_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "_alert_held_suggestions",
                        lambda held: (_ for _ in ()).throw(AssertionError("alerted")))

    keep, held = main._hold_pdfless_suggestions(
        _cfg(tmp_path, require=False), None, [_paper("Slack1-sl1")], tmp_path)

    assert held == [] and len(keep) == 1


def test_no_pdf_source_at_all_holds_suggestion(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "_alert_held_suggestions", lambda held: None)

    keep, held = main._hold_pdfless_suggestions(
        _cfg(tmp_path), None, [_paper("Slack1-sl1")], tmp_path / "summaries")

    assert keep == [] and len(held) == 1


def test_alert_names_each_held_paper(monkeypatch):
    posted = []
    monkeypatch.setenv("SLACK_BOT_TOKEN", "xoxb-test")
    monkeypatch.setenv("OPS_SLACK_CHANNEL", "C123")
    monkeypatch.setattr("src.slack_client.post_ops",
                        lambda token, channel, text: posted.append((channel, text)) or True)

    main._alert_held_suggestions([_paper("Slack1-sl1")])

    assert posted and posted[0][0] == "C123"
    assert "`Slack1-sl1`" in posted[0][1] and "https://slack.example/p1" in posted[0][1]


def test_alert_without_credentials_does_not_raise(monkeypatch):
    monkeypatch.delenv("SLACK_BOT_TOKEN", raising=False)
    monkeypatch.delenv("OPS_SLACK_CHANNEL", raising=False)

    main._alert_held_suggestions([_paper("Slack1-sl1")])


# --- resummarize: the repair for papers summarized from the abstract ---------


def _setup_resummarize(tmp_path, monkeypatch, texts):
    state_file = tmp_path / "state.json"
    state = {"papers": {
        "bibtex:Slack1-sl1": {"topics": ["t1"], "pdf_source": "abstract_only"},
        "bibtex:Slack2-sl2": {"topics": [], "pdf_source": "abstract_only"},
    }, "last_full_cluster": None, "papers_since_cluster": 0}
    state_file.write_text(json.dumps(state))
    cfg = {
        "paths": {"state_file": str(state_file), "summaries_dir": str(tmp_path / "s"),
                  "cache_dir": str(tmp_path / "cache")},
        "claude": {"max_pdf_chars": 80000},
        "inputs": {"episodes_url": "x"},
        "vault": {"papers_dir": "Papers", "path": str(tmp_path / "vault")},
    }
    claude = SimpleNamespace(summary_model="m", note_model="n")
    monkeypatch.setattr(main, "_claude", lambda cfg: claude)
    monkeypatch.setattr(main, "_pdf_source", lambda cfg: _Source(texts))
    monkeypatch.setattr(main, "_fetch_feed",
                        lambda cfg: [_paper("Slack1-sl1"), _paper("Slack2-sl2")])
    monkeypatch.setattr("src.episodes_client.fetch_episodes", lambda url: {})
    monkeypatch.setattr("src.summarizer.summarize_paper",
                        lambda paper, text, c, m, **kw: {"pdf_source": "drive" if text else "abstract_only"})
    written = []
    monkeypatch.setattr("src.note_builder.build_paper_note", lambda *a, **k: "NOTE")
    monkeypatch.setattr("src.note_builder.write_note",
                        lambda vault, sub, key, note: written.append(key))
    monkeypatch.delenv("SLACK_BOT_TOKEN", raising=False)
    return cfg, state_file, written


def test_resummarize_rebuilds_from_full_text_only(tmp_path, monkeypatch):
    cfg, state_file, written = _setup_resummarize(
        tmp_path, monkeypatch, {"Slack1-sl1": "full text"})

    rc = main.cmd_resummarize(cfg, SimpleNamespace(keys=["Slack1-sl1", "Slack2-sl2", "Nope-x"]))

    assert rc == 0  # failures are reported, not exited on: the commit step must run
    papers = json.loads(state_file.read_text())["papers"]
    assert papers["bibtex:Slack1-sl1"]["pdf_source"] == "drive"
    assert papers["bibtex:Slack1-sl1"]["topics"] == ["t1"]
    # No PDF text: left exactly as it was, never re-summarized from the abstract.
    assert papers["bibtex:Slack2-sl2"]["pdf_source"] == "abstract_only"
    assert not (tmp_path / "s" / "Slack2-sl2.json").exists()
    assert written == ["Slack1-sl1"]
    assert (tmp_path / "s" / "Slack1-sl1.json").exists()


def test_resummarize_ignores_stale_cached_text(tmp_path, monkeypatch):
    cfg, state_file, _ = _setup_resummarize(tmp_path, monkeypatch, {})
    cache = tmp_path / "cache"
    cache.mkdir()
    (cache / "Slack1-sl1.txt").write_text("stale")

    main.cmd_resummarize(cfg, SimpleNamespace(keys=["Slack1-sl1"]))

    # The stale cache was dropped and the source had nothing: not rebuilt.
    assert json.loads(state_file.read_text())["papers"]["bibtex:Slack1-sl1"]["pdf_source"] == "abstract_only"


def test_resummarize_never_revives_a_tombstoned_paper(tmp_path, monkeypatch):
    cfg, state_file, written = _setup_resummarize(
        tmp_path, monkeypatch, {"Slack1-sl1": "full text"})
    state = json.loads(state_file.read_text())
    state["papers"]["bibtex:Slack1-sl1"]["superseded_by"] = "Real2026-ab"
    state_file.write_text(json.dumps(state))

    main.cmd_resummarize(cfg, SimpleNamespace(keys=["Slack1-sl1"]))

    assert written == []
    assert json.loads(state_file.read_text())["papers"]["bibtex:Slack1-sl1"]["pdf_source"] == "abstract_only"


def test_resummarize_keeps_the_superseded_papers_episode(tmp_path, monkeypatch):
    cfg, state_file, _ = _setup_resummarize(
        tmp_path, monkeypatch, {"Slack1-sl1": "full text"})
    state = json.loads(state_file.read_text())
    state["papers"]["bibtex:Slack1-sl1"]["supersedes"] = "Old2025-wp"
    state_file.write_text(json.dumps(state))
    episode = {"audio_url": "https://audio.example/Old2025-wp.mp3"}
    monkeypatch.setattr("src.episodes_client.fetch_episodes",
                        lambda url: {"bibtex:Old2025-wp": episode})
    seen = []
    monkeypatch.setattr("src.note_builder.build_paper_note",
                        lambda *a, **k: seen.append(a[4]) or "NOTE")

    main.cmd_resummarize(cfg, SimpleNamespace(keys=["Slack1-sl1"]))

    assert seen == [episode]
    assert json.loads(state_file.read_text())["papers"]["bibtex:Slack1-sl1"]["podcast_linked"] is True
