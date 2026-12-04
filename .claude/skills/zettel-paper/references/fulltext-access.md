# Full-text access: Paperpile MCP, then Google Drive

The notes and `data/summaries/<id>.json` are the kasten's *prior reading* —
deliberately condensed. The **full text** of most papers lives in the kasten
owner's **Paperpile** library, and as a PDF in one of the kasten's **Google
Drive** folders (the same sources the pipeline extracts from). This file is how
the skill reaches the primary source when a draft needs more than the summary
carries.

Two routes, in this order:

1. **Paperpile MCP** (preferred) — when the session has Paperpile's MCP tools
   (`search_library`, `get_text_content`, …; Claude Code: the Paperpile plugin,
   logged in with `claude mcp login paperpile`). It finds the paper by its
   **bibtex key**, which *is* the Paperpile citekey — no filename matching —
   and returns the text **page by page**, so a quote can be cited to a page.
   It reads the library of whoever is logged in, so it works for the kasten's
   owner (or anyone the papers are shared with in Paperpile).
2. **Google Drive** — the claude.ai Google Drive MCP connector
   (`mcp__claude_ai_Google_Drive__*`), which reads the Drive of whoever is
   signed in to it. Use it when the Paperpile tools are absent, or the paper is
   not in the Paperpile library (e.g. a Slack-inbox suggestion).

There is **no** local script, credential, or pip install for either path, and
each exists only where its connector does. Where neither does, say so and stay
on the summaries.

## Start from the anchors the kasten already verified

Notes built since December 2026 cite pages inline as **(p. N)**, and their
summaries carry `evidence` — a `page` per claim, method and finding — with
`verified: true` where the pipeline found the supporting verbatim passage on
that page (`grounding` in the summary reports how many held). For a claim
paraphrased from a verified anchor you can point to the page without
fetching anything; to *quote* it, read the page first (the quote is not stored).
`N` is the page of the **PDF file** (the first page is 1), **not the published
page number** — an article printed as pp. 1234–1250 has its third page at
(p. 3). Never put a note's N into a scholarly citation as it stands: read the
printed page number off that PDF page, or cite without a page.

## Paperpile route

1. `search_library` with the note's `bibtex_key` as the query. The search is
   full-text, so other papers can match: keep only the reference whose
   **citekey equals the bibtex key exactly**. No exact match → the paper is not
   in this library; use the Drive route.
2. `get_text_content` on that reference's primary PDF, for the pages you need
   (a note's (p. N) anchor, or the page a `search_library` full-text hit
   reports with its offsets). Each call returns a limited text budget; ask for
   a page range rather than the whole paper.
3. To find a passage, `search_library` full-text hits give the file, page and
   character offsets — read around them with `get_text_content`.
4. **Read-only.** Never call `highlight_text`, `update_references` or
   `save_to_library` — they change the owner's library — unless the user
   explicitly asks for that change.
5. Only the first 100 pages of a PDF are available, and the text is plain (no
   tables or figure layout): when a figure or table value matters, say it was
   read from extracted text.

## Drive route

## When to use it

**When the user asks**, for a *named, load-bearing* paper — e.g. "pull the full
text of Thiele2025-ol," "check what the paper actually reports," "I need an
exact quote/figure/method detail from X." With the Paperpile route available,
also check any **verbatim quote or specific figure** the draft attributes to a
paper that no verified anchor already covers — a page lookup is cheap, and an
unchecked quote is the likeliest fabrication. Otherwise it is never a default
step: note summaries remain the substrate for every draft. Don't fetch full
text in bulk or "to be safe."

## The Drive folders

The PDFs are split across the folders below; search all of them. The list is
generated from `skill.fulltext_folders` in the kasten's `config.yml`. **If you
are running from inside a checkout of the kasten** (e.g. Claude Code opened on
the repo), that file's list is the authoritative one — read it and use its ids
instead of the ones below.

<!-- fulltext-folders:start -->
| folder | id | filenames |
|---|---|---|
| Paperpile To Read | `1gluNDqRQkyqxa_WIASaaoNEItrDlETkn` | Paperpile (`Author [et al.] Year - Title.pdf`) |
| Paperpile Classics | `1lIoUsLp3UXS8V0k1LC5yCPFor5Ql00Ro` | Paperpile (`Author [et al.] Year - Title.pdf`) |
<!-- fulltext-folders:end -->

- **Paperpile filenames:** `[FirstAuthor] [Year] - [Title].pdf`, or for multiple
  authors `[FirstAuthor] et al. [Year] - [Title].pdf`.
  Examples: `Matias 2025 - How public involvement can improve the science of AI.pdf`,
  `Pierri et al. 2025 - Research opportunities and challenges.pdf`.
- **Slack-inbox filenames** (papers a team member suggested in Slack): the
  bibtex key comes first, `[bibtex_key] - [FirstAuthor] [Year] - [Title].pdf`,
  e.g. `Smith2026-sl3k - Smith et al. 2026 - A study of X.pdf`. Match these on the
  key, which is exact.
- **Prerequisite:** each folder must be shared with the Google account the
  claude.ai Drive connector is signed in to (a team member: ask the kasten's
  owner). If a folder-scoped search returns *nothing* (or `get_file_metadata`
  on the folder id says "not found"), that's an **access** problem — the folder
  isn't shared with the connected account — not a sign the paper is missing.
  Say so rather than concluding the PDF doesn't exist.

## Find the PDF

You already have the note's `bibtex_key`, `title`, `authors`, and `year` (in
`index.json` and the note frontmatter). Build one
`mcp__claude_ai_Google_Drive__search_files` query scoped to the folders. Match
either the bibtex key (Slack-inbox files) or the first author's **surname** plus
one or two **distinctive title words** (Paperpile files) — not the whole title,
since filenames truncate and vary:

```
(parentId = '<folder id>' or parentId = '<folder id>' or …)
  and mimeType = 'application/pdf'
  and (title contains '<bibtex_key>'
       or (title contains '<first-author surname>'
           and title contains '<distinctive title word>'))
```

If the title search misses (unusual punctuation, abbreviated title), retry with
a different title word, or fall back to `fullText contains '<distinctive phrase>'`
within the same folders.

## Disambiguate (don't read the wrong PDF)

This mirrors `src/drive_client.py::find_pdf`, applied by judgment rather than a
score:

1. Prefer the candidate whose **filename title clearly matches** the note title.
2. Confirm the **author surname** and the **year** appear in the filename.
3. An author with several papers in the folder (e.g. `Giglietto`,
   `Bak-Coleman`) will return multiple hits — the year plus a title word should
   isolate the right one.
4. If several candidates survive, or none clearly matches, **report the
   ambiguity and ask** — never guess a PDF. Reading the wrong paper is worse than
   falling back to the summary.

## Read it

Once you have the file id, use
`mcp__claude_ai_Google_Drive__read_file_content(fileId)` — it supports
`application/pdf` and returns a natural-language text representation, so no
download/parse step is needed. For very large PDFs the returned text may be
**truncated** (per the tool's own caveat); if a needed section is missing, say so
rather than assuming the paper omits it.

## Integrity (extends SKILL.md Step 4)

- Full text is a **primary source** — you may quote it and cite exact figures.
  Quote precisely and sparingly; attribute to the paper, not the note.
- Still build the **reference** from the note's frontmatter
  (`authors`/`year`/`doi`) — neither the Paperpile record nor the Drive
  filename is a citation.
- In the **provenance map**, mark which claims were *verified against full text*
  (Paperpile page, verified anchor, or Drive) versus those resting on the
  summary. This is the whole point: it tells the user
  exactly which sentences have been checked against the source.
- If no connector is available (e.g. a headless/cron run) or no PDF matches,
  **say so and fall back to the summary** — degrade, never fabricate.
