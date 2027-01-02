# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project

fg-zettelkasten builds an Obsidian Zettelkasten from the `toread` paper feed.
It is the **most downstream** stage of a four-repo pipeline and consumes the
published artifacts of all three upstream repos: the `toread` feed, the
`research-radio` episodes, and topic signals from `fabiogiglietto.github.io`.
All repos join papers on the `bibtex:AuthorYear-xx` id.

Full DAG and orchestration model:
https://github.com/fabiogiglietto/toread/blob/main/PIPELINE.md

## Commands

```bash
source venv/bin/activate
pip install -r requirements.txt
python -m src.main refresh-topics      # rebuild the topic register from github.io
python -m src.main bootstrap [--limit N]
python -m src.main update [--recluster]
python -m src.main export-site         # export vault/ -> quartz/content/ for the website
python -m src.main dedupe-vault        # report notes that are the same work (--apply to merge)
python -m src.main check-published     # ask OpenAlex if a preprint note is now published
python -m src.main suggest-classics    # report the works the vault cites most but lacks (no LLM)
python -m src.main retract KEY --notice DOI --date YYYY-MM-DD  # mark a paper retracted
python -m src.main check-retractions   # ask Crossref for retractions / notices (--apply to write)
python -m src.main social-post [--dry-run] [--key KEY]  # announce new notes on Mastodon / Threads / LinkedIn / Bluesky
```

## Architecture

- `src/feed_client.py`     — fetch the toread feed + the own-publications feed -> `Paper` objects
- `src/episodes_client.py` — fetch research-radio episodes -> {id: audio_url}
- `src/topics_client.py`   — synthesize the topic register from github.io signals
- `src/drive_client.py`    — fetch + extract PDF text from Paperpile's Drive folder
                             (ported verbatim from research-radio)
- `src/claude_client.py`   — Anthropic SDK wrapper; Claude does all LLM work
- `src/summarizer.py`      — full PDF -> structured summary (shared artifact)
- `src/fulltext.py`        — page-marked (`[p. N]`) full text: references stripped,
                             capped head + tail; the v2 `data/.cache` format
- `src/grounding.py`       — deterministic check that a summary's quotes are on
                             the pages it cites (no LLM)
- `src/themes.py`          — topic-anchored assignment + emergent sub-themes
- `src/supersede.py`       — decide when two records are the same work; tombstone merge
- `src/openalex_client.py` — look up whether a preprint has since been published;
                             batched reference-list / metadata lookups
- `src/retractions.py`     — batched Crossref `updated-by` lookup: retractions,
                             expressions of concern, corrections
- `src/classics.py`        — rank the outside works the vault's papers cite most
- `src/note_builder.py`    — render Papers/, Topics/, Structures/ markdown
- `src/site_export.py`     — export the vault to `quartz/content/` for the website
- `src/slack_client.py`    — the #toread digest of each new paper; ops-channel messages
- `src/social_client.py`   — compose + publish the Mastodon / Threads / LinkedIn / Bluesky
                             announcement of a new note (the LinkedIn description
                             is the only LLM part)
- `src/state.py`           — data/state.json persistence

## Conventions

- LLM provider split: Claude for all comprehension/writing. Gemini stays only in
  research-radio for TTS — never add a non-Claude LLM here.
- Paper note filename = bibtex key (stable wikilinks); readable title in `aliases`.
- `vault/` and `data/` (state, topics, summaries) are committed. Extracted PDF
  full text is transient (`data/.cache/`, gitignored) — never commit it.
- Topic register notes are deterministic templating; structure/hub notes are
  LLM-written and regenerate only on bootstrap/recluster.
- Social posts (`social-post`, `social` config block): run after the Pages
  deploy, never inside `update` — the post links to the note, which must be
  live. Every post opens with the column's masthead (`social.hashtag` +
  `social.masthead`: `#toread`, then the auto-posted disclosure) and shows the
  note as its link card — which is why the note link precedes the DOI on
  Mastodon and is card-only on Bluesky. Queue and ledger live on the state
  entry (`social_pending`, `social`);
  an entry without `social_pending` is backlog and is never announced. A
  platform needs its config switch *and* its token secret, so the team fork
  (no secrets) stays silent. The command always exits 0: an expired token is
  an ops-channel alert, not a failed run. Never read, print or commit a token.
- Own publications (Fabio's own papers, from github.io's `own-publications.json`)
  are a second source in `update`: notes tagged `kind: own`, never posted to the
  `#toread` Slack digest, gated by the `own_publications` config block. A note
  is built only for a paper that has a green-OA PDF (`open_access_pdf_url`,
  resolved from ORA) *and* is recent or well-cited; the PDF is its summary
  source (`pdf_fetcher.py`). Backfill is capped per run.
- Working paper -> published version: a paper re-added in published form under a
  new bibtex key is merged into that key. The published note gets `supersedes:`;
  the working-paper note is replaced by a stub carrying `superseded_by:` and
  `topics: []` — the file stays so inbound `[[wikilinks]]` and the live site URL
  keep resolving, but it leaves the Topics registers. Direction is decided by
  publication status, never arrival order, so a preprint added *after* the
  journal version is itself tombstoned. A cheap prefilter (title / author-token /
  abstract-jaccard) proposes pairs; Claude decides, and only an unhedged yes is
  applied. Verdicts — including negatives — are cached in
  `state["supersede_decisions"]` so a rejected pair is never re-billed.
  `check-published` covers papers published without anyone re-adding them: those
  have no upstream bibtex key, so the note is upgraded *in place* (new DOI,
  `preprint_doi` kept, `published_venue` recorded) rather than replaced — never
  mint bibtex keys locally, `toread` owns that namespace.
- Retractions: `retract` keeps the note (summary under a `[!warning] Retracted`
  callout, `retracted:` / `retraction_notice:` in frontmatter, `topics: []`) and
  sets a `retracted` marker in state. `state.is_inactive` — tombstoned *or*
  retracted — is the one guard `update` and `recluster` honour, so neither
  re-renders the note nor re-files it into a register, and classics, dedupe,
  check-published and the site's "Latest papers" skip it too (`Record.inactive`).
  The zettel-paper skill's indexer drops retracted notes (and links into them);
  they appear only under `do_not_cite`. `check-retractions` finds retractions on
  its own: one batched Crossref query (Retraction Watch data included) over every
  active DOI, run with `--apply` before each `update` in `update-vault.yml`. A
  retraction is applied like `retract` and announced in #toread if the paper was
  posted there; an expression of concern or a correction only *flags* the note
  (`editorial_notices:`, a `[!caution]` callout for a concern and a `[!note]`
  one for a correction, `notices` in state) — it stays
  in the registers and in the skill, which must disclose it when citing.
- Classic papers: toread flags works filed in Paperpile's top-level **Classics**
  folder with `"_classic": true` (`Paper.is_classic`). They are ordinary papers
  (summary, note, topics, podcast, recluster count) except that they are never
  queued for the `#toread` digest (`digest_queued`), because they arrive in bulk.
  Paperpile syncs their PDFs to a separate Drive folder, `CLASSICS_DRIVE_FOLDER_ID`,
  which must be shared with the CI service account like the To Read folder.
- Classics: `suggest-classics` only *reports* candidates — the works most cited
  by the vault's own papers that the vault does not hold (overall and per topic;
  the overall ranking favours well-indexed fields, so read both). It never builds
  a note: a candidate has no bibtex key, so a chosen work is added through
  Paperpile and arrives via the feed. Each note's OpenAlex reference list is
  kept in `data/citations.json` (committed; fetched once, empty results re-asked
  after `classics.recheck_after_days`); the report itself is transient
  (`data/classics_candidates.{md,json}`, gitignored).
- Grounded full text: every PDF source (Paperpile API, Drive, OA URL) returns
  page-marked text via `fulltext.prepare` — references stripped *before* the
  `max_pdf_chars` cap, and a capped paper keeps its head and last quarter so the
  conclusions survive. `data/.cache` files open with a `<!-- fulltext v2
  source=… -->` header; one without it is re-fetched. A full-text summary's
  `key_claims`/`methods`/`findings` stay arrays of strings (research-radio and
  the Slack digest read them so); each item's page lives in the parallel
  `evidence` map. The summarizer also gives a verbatim quote per item, which
  `grounding.verify` looks up on that page (`grounding` report; a quote found
  on another page has its page fixed) and which is then dropped — publisher
  text is never committed. "Verified" means the quoted passage is in the text,
  not that the paraphrase is right. Below
  `grounding.min_ratio` the summary is re-asked once, then flagged to the ops
  channel — the note is still built. Every new summary goes through
  `main._summarize`. A *new* note is written from the full text as well as the
  summary; a re-render of an existing note uses the summary only. A new podcast
  episode is not a re-render: `main.link_podcast` edits the link in place, with
  no Claude call, and `main.refresh_podcast_links` adds the episode's Spotify and
  Apple pages on a later run, once it is published there. Notes cite
  verified pages as `(p. N)`: N is the page of the PDF file (the first page is
  1), not the journal pagination — the skill must not carry it into a
  scholarly citation unread.
  Existing summaries are never upgraded in place: `resummarize KEY…` rebuilds
  them.
- Note links: the note writer may link only papers sharing a topic, and gets each
  one's title, authors and year next to its key (`main._related_papers`,
  `note_builder.render_related`). Never cut that list back to bare keys: Claude
  then guesses from the key, or names a paper of the vault without linking it.
- Derived notes (Topics/, Structures/) are regenerated, never appended to.
- Recluster cost: `topics.refresh_every_days` keeps the topic register for four
  weeks (date in `data/topics.meta.json`), because a new one renames topics and
  makes every assignment and Structure stale; the reclusters in between redo
  only what changed. `processing.structure_batch` writes the recluster's
  Structures as one half-price Message Batch (`ClaudeClient.complete_batch`),
  waiting inside the run; whatever the batch does not deliver in time, or Claude
  declines, goes through the normal call. Both are off when unset.
  `claude.structure_model` picks the Structures' model (`reasoning_model` when
  unset); it is in their fingerprint, so changing it rewrites them all at the
  next recluster — merge such a change just before a register refresh.
- Inputs are fetched live from published URLs, never local sibling working copies.
- Run as a module: `python -m src.main`. `src/` modules use relative imports.
- Website: `quartz/` vendors Quartz v4 (Node 22+) to publish the vault to GitHub
  Pages. `export-site` regenerates `quartz/content/` from `vault/` — deterministic,
  no LLM, never modifies the vault. Generated dirs (`quartz/content/`,
  `quartz/public/`) are gitignored; the build + deploy run in `update-vault.yml`.
  `quartz/util/glob.ts` carries one vendored edit (`gitignore: false`) — re-apply
  it on Quartz upgrades.

## Style

- Python, standard library + the deps in `requirements.txt`. Keep it tidy.
- Match the existing module docstring + type-hint style when adding code.
