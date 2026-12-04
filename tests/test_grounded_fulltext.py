"""Page-anchored full text, the grounding check, and the grounded summary.

Focus: page markers survive every step (assembly, reference stripping, capping,
cache), a long paper keeps its conclusions, quotes are verified on the right
page despite PDF ligatures/hyphenation, a mostly-unverified summary is re-asked
once and flagged, and the anchored fields stay arrays of strings for
research-radio and the Slack digest.
"""
import json

from src import fulltext, grounding, summarizer
from src.feed_client import Paper
from src.main import _pdf_text_and_source
from src.note_builder import build_paper_note, render_summary_for_prompt

PAGES = [
    (1, "Introduction\nWe study   coordinated link sharing on Facebook."),
    (2, "Methods\nWe collected 1.2 million posts from public pages\nusing CrowdTangle."),
    (3, "Results\nCoordinated networks shared more problematic news than\ncontrol accounts."),
    (4, "Discussion\nOur ﬁndings suggest that platform interven-\ntions are needed."),
    (5, "References\nSmith, J. (2020). A paper. Journal.\nDoe, A. (2021). Another."),
]


# -- fulltext ---------------------------------------------------------------

def test_pages_are_marked_and_references_stripped():
    text = fulltext.prepare(PAGES, max_chars=100_000)

    assert text.startswith("[p. 1]\nIntroduction\nWe study coordinated link")
    assert "[p. 4]\nDiscussion" in text
    assert "Smith, J." not in text and "[p. 5]" not in text


def test_references_are_stripped_from_single_line_pages():
    # An extraction that flattens each page to one line (no heading line).
    pages = [(1, "Body " * 300), (2, "We conclude that X holds. References Smith, J. "
                                      "(2020). A paper. Doe, A. (2021). Another.")]
    text = fulltext.prepare(pages, max_chars=100_000)

    assert text.endswith("We conclude that X holds.")
    # A sentence merely mentioning references is not a cut.
    pages = [(1, "Body " * 300), (2, "see the references in the appendix for details")]
    assert "appendix" in fulltext.prepare(pages, max_chars=100_000)


def test_an_early_references_heading_is_not_a_cut():
    pages = [(1, "References\nthis is a contents page"), (2, "body " * 200)]
    text = fulltext.prepare(pages, max_chars=100_000)

    assert "body" in text and "contents page" in text


def test_cap_keeps_head_and_tail_with_a_page_marker():
    pages = [(n, f"page {n} " + "word " * 100) for n in range(1, 31)]
    text = fulltext.prepare(pages, max_chars=3000)

    assert len(text) < 3300
    assert text.startswith("[p. 1]")
    assert fulltext.OMITTED in text
    tail = text.split(fulltext.OMITTED)[1].lstrip()
    assert tail.startswith("[p. ")
    assert "page 30" in tail


def test_split_pages_round_trips():
    text = fulltext.prepare(PAGES, max_chars=100_000)
    pages = fulltext.split_pages(text)

    assert sorted(pages) == [1, 2, 3, 4]
    assert pages[2].startswith("Methods")
    assert fulltext.split_pages("no markers here") == {}


def test_cache_header_round_trip_and_legacy_cache_is_rejected():
    raw = fulltext.to_cache("[p. 1]\nbody", "paperpile")

    assert fulltext.from_cache(raw) == ("[p. 1]\nbody", "paperpile")
    assert fulltext.from_cache("old unmarked text cut at 80k") is None


# -- grounding --------------------------------------------------------------

TEXT = fulltext.prepare(PAGES, max_chars=100_000)


def _summary(anchors):
    return {"evidence": {"key_claims": anchors, "methods": [], "findings": []}}


def test_quote_on_cited_page_is_verified():
    s = _summary([{"page": 2, "quote": "collected 1.2 million posts from public pages"}])
    report = grounding.verify(s, TEXT)

    assert report["verified"] == 1 and report["ratio"] == 1.0
    assert s["evidence"]["key_claims"][0]["verified"] is True


def test_ligature_and_hyphenation_still_match():
    s = _summary([{"page": 4, "quote": "Our findings suggest that platform interventions are needed"}])

    assert grounding.verify(s, TEXT)["verified"] == 1


def test_quote_on_another_page_is_relocated():
    s = _summary([{"page": 1, "quote": "Coordinated networks shared more problematic news"}])
    report = grounding.verify(s, TEXT)

    assert report["relocated"] == 1
    assert s["evidence"]["key_claims"][0]["page"] == 3


def test_invented_quote_is_unverified_and_short_quotes_are_skipped():
    s = _summary([
        {"page": 3, "quote": "misinformation decreased by forty percent after the ban"},
        {"page": 3, "quote": "Results"},
        None,
    ])
    report = grounding.verify(s, TEXT)

    assert report["anchored"] == 1 and report["ratio"] == 0.0
    assert report["unverified"][0]["field"] == "key_claims"
    assert s["evidence"]["key_claims"][0]["verified"] is False


def test_a_small_edit_inside_a_quote_is_tolerated():
    # One word dropped from a 12-word span: most trigrams still match.
    s = _summary([{"page": 3, "quote": "Coordinated networks shared more problematic news than control accounts did"}])

    assert grounding.verify(s, TEXT)["verified"] == 1


# -- summarizer -------------------------------------------------------------

PAPER = Paper(id="bibtex:Test2026-ab", title="Coordinated sharing", authors=["A. Author"],
              abstract="An abstract.")


class _Claude:
    def __init__(self, replies):
        self.replies = list(replies)
        self.prompts = []
        self.systems = []

    def complete_json(self, *, model, system, prompt, max_tokens):
        self.prompts.append(prompt)
        self.systems.append(system)
        return self.replies.pop(0)


def _reply(quote):
    return {
        "abstract": "A study.",
        "key_claims": [{"text": "Networks share more bad news.", "page": 3, "quote": quote}],
        "methods": [{"text": "CrowdTangle posts.", "page": 2,
                     "quote": "collected 1.2 million posts from public pages"}],
        "findings": ["a plain-string finding"],
        "contributions": ["c"],
        "limitations": ["l"],
        "framing": "f",
    }


GOOD = "Coordinated networks shared more problematic news than"
BAD = "the ban reduced misinformation by forty percent overall"


def test_full_text_summary_is_anchored_and_fields_stay_strings():
    claude = _Claude([_reply(GOOD)])
    s = summarizer.summarize_paper(PAPER, TEXT, claude, "m", text_source="paperpile")

    assert s["key_claims"] == ["Networks share more bad news."]
    assert s["findings"] == ["a plain-string finding"]
    assert s["evidence"]["key_claims"][0] == {"page": 3, "verified": True}
    assert s["evidence"]["findings"] == [None]
    assert s["grounding"]["ratio"] == 1.0 and "flagged" not in s["grounding"]
    assert s["pdf_source"] == "drive" and s["text_source"] == "paperpile"
    assert "[p. 7]" in claude.systems[0]          # anchor instructions sent
    json.dumps(s)                                  # still serialisable


def test_unverified_summary_is_retried_once_then_flagged():
    claude = _Claude([_reply(BAD), _reply(BAD)])
    s = summarizer.summarize_paper(PAPER, TEXT, claude, "m")

    assert len(claude.prompts) == 2
    assert BAD in claude.prompts[1]                # failures quoted back
    assert s["grounding"]["flagged"] is True
    # Verbatim publisher text is never stored, not even the failed quotes.
    assert BAD not in json.dumps(s) and GOOD not in json.dumps(s)


def test_retry_that_fixes_the_quotes_is_kept():
    claude = _Claude([_reply(BAD), _reply(GOOD)])
    s = summarizer.summarize_paper(PAPER, TEXT, claude, "m")

    assert s["grounding"]["ratio"] == 1.0 and "flagged" not in s["grounding"]


def test_abstract_only_summary_has_no_anchors():
    claude = _Claude([{"abstract": "a", "key_claims": ["k"], "findings": [], "methods": [],
                       "contributions": [], "framing": "f"}])
    s = summarizer.summarize_paper(PAPER, None, claude, "m")

    assert s["pdf_source"] == "abstract_only"
    assert "evidence" not in s and "grounding" not in s
    assert "[p. 7]" not in claude.systems[0]


# -- note builder -----------------------------------------------------------

def test_only_verified_anchors_reach_the_note_prompt():
    summary = {
        "abstract": "A study.",
        "key_claims": ["verified claim", "unverified claim"],
        "pdf_source": "drive",
        "text_source": "paperpile",
        "evidence": {"key_claims": [
            {"page": 3, "quote": "q", "verified": True},
            {"page": 9, "quote": "q", "verified": False},
        ]},
        "grounding": {"ratio": 0.5},
    }
    rendered = render_summary_for_prompt(summary)

    assert "verified claim (p. 3)" in rendered
    assert "p. 9" not in rendered
    assert "grounding" not in rendered and "text_source" not in rendered


class _NoteClaude:
    def __init__(self):
        self.prompt = None

    def complete(self, *, model, system, prompt, max_tokens):
        self.prompt = prompt
        return "## Summary\nBody."


def test_new_note_prompt_carries_the_full_text():
    claude = _NoteClaude()
    build_paper_note(PAPER, {"abstract": "a", "pdf_source": "drive"}, [], [], None,
                     claude, "m", source_text=TEXT)
    assert "Full text of the paper, page-marked" in claude.prompt
    assert "[p. 2]" in claude.prompt

    build_paper_note(PAPER, {"abstract": "a", "pdf_source": "drive"}, [], [], None,
                     claude, "m")
    assert "Full text of the paper" not in claude.prompt


# -- cache ------------------------------------------------------------------

class _Source:
    def __init__(self):
        self.calls = 0

    def get_pdf_text_with_source(self, paper, max_chars=80000):
        self.calls += 1
        return TEXT, "paperpile"


def test_pdf_text_cache_keeps_the_source_and_refetches_legacy_files(tmp_path):
    cfg = {"paths": {"cache_dir": str(tmp_path)}, "claude": {}}
    (tmp_path / "Test2026-ab.txt").write_text("legacy unmarked text", encoding="utf-8")
    source = _Source()

    assert _pdf_text_and_source(cfg, source, PAPER) == (TEXT, "paperpile")
    assert _pdf_text_and_source(cfg, source, PAPER) == (TEXT, "paperpile")
    assert source.calls == 1                       # second read from the v2 cache


# -- review fixes (PR #119 follow-up) ----------------------------------------

def test_a_prose_mention_of_references_is_not_a_cut():
    pages = [(1, "body " * 800),
             (9, "In the conclusion, these references suggest, however, that "
                 "platforms matter. We conclude that X.")]
    text = fulltext.prepare(pages, max_chars=100_000)

    assert text.endswith("We conclude that X.")


def _doc(pages):
    return grounding.Document(fulltext.assemble_pages(pages))


def test_quote_wholly_on_the_next_page_is_relocated_not_verified():
    doc = _doc([(1, "alpha beta gamma delta"),
                (2, "we find that the effect of exposure is strong and robust")])

    assert doc.locate("we find that the effect of exposure is strong", 1) == ("relocated", 2)


def test_scattered_phrases_do_not_add_up_to_a_quote():
    doc = _doc([(1, "the effect of exposure"), (2, "we show the results"),
                (3, "no effect of the treatment")])

    assert doc.locate("we show the effect of the treatment", 2)[0] == "unverified"


def test_words_far_apart_on_one_page_are_not_a_match():
    doc = _doc([(1, "we show " + "filler " * 50 + "the effect of the treatment")])

    assert doc.locate("we show the effect of the treatment", 1)[0] == "unverified"


def test_quote_across_a_page_break_is_found_from_either_side():
    doc = _doc([(7, "one two three four five"), (8, "six seven eight nine ten")])

    assert doc.locate("four five six seven eight nine", 7) == ("verified", 7)
    assert doc.locate("four five six seven eight nine", 8) == ("relocated", 7)
    assert doc.locate("three four five six seven eight nine ten", 3) == ("relocated", 7)


def test_failed_retry_keeps_the_first_summary():
    class _Flaky(_Claude):
        def complete_json(self, **kw):
            if self.prompts:
                raise ValueError("no JSON found in response")
            return super().complete_json(**kw)

    claude = _Flaky([_reply(BAD)])
    s = summarizer.summarize_paper(PAPER, TEXT, claude, "m")

    assert s["key_claims"] == ["Networks share more bad news."]
    assert s["grounding"]["flagged"] is True


def test_full_text_summary_without_quotes_is_retried_and_flagged():
    plain = {"abstract": "a", "key_claims": ["k"], "methods": ["m"], "findings": ["f"],
             "contributions": [], "framing": "f"}
    claude = _Claude([plain, dict(plain)])
    s = summarizer.summarize_paper(PAPER, TEXT, claude, "m")

    assert len(claude.prompts) == 2
    assert "no page and verbatim quote" in claude.prompts[1]
    assert s["grounding"]["flagged"] is True


def test_new_note_text_only_for_a_new_full_text_paper(tmp_path):
    from src.main import _new_note_text

    cfg = {"paths": {"cache_dir": str(tmp_path)}, "claude": {}}
    source = _Source()
    new = {id(PAPER)}

    assert _new_note_text(cfg, source, PAPER, {"pdf_source": "drive"}, set()) is None
    assert _new_note_text(cfg, source, PAPER, {"pdf_source": "abstract_only"}, new) is None
    assert source.calls == 0
    assert _new_note_text(cfg, source, PAPER, {"pdf_source": "drive"}, new) == TEXT


def test_quote_matches_text_extracted_without_word_spaces():
    # pypdf on some journal PDFs (e.g. CCR) drops the spaces between words.
    text = ("[p. 1]\nCooRTweet\n\n[p. 2]\nInrecentyears,agrowingbodyofresearchhas"
            "focusedontheanalysisof\ncoordinatedcommunicationnetworksacross"
            "socialmediaplatforms.")
    summary = {
        "key_claims": ["Research on coordination grew."],
        "evidence": {"key_claims": [{
            "page": 2,
            "quote": "a growing body of research has focused on the analysis of "
                     "coordinated communication networks",
        }]},
    }
    report = grounding.verify(summary, text)
    assert report["verified"] == 1 and report["ratio"] == 1.0


def test_space_free_match_rejects_a_quote_not_in_the_glued_text():
    text = "[p. 1]\nInrecentyears,agrowingbodyofresearchhasfocusedontheanalysis."
    summary = {
        "key_claims": ["x"],
        "evidence": {"key_claims": [{
            "page": 1, "quote": "a shrinking body of research has ignored the analysis"}]},
    }
    assert grounding.verify(summary, text)["verified"] == 0
