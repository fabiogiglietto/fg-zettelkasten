# Vendored patches

This directory vendors **Quartz v4** (https://github.com/jackyzha0/quartz).
The files below carry local edits that upstream Quartz does not have.
**Re-apply every patch after any Quartz upgrade** (upgrading by copying a new
Quartz tree over this directory silently reverts them), then verify.

## 1. `quartz/util/glob.ts` — `gitignore: false` in the globby options

**What:** the `globby(...)` call in `glob()` passes `gitignore: false`
(upstream default is `true`).

**Why:** the site content lives in `quartz/content/`, which is `.gitignore`d
because it is regenerated from `vault/` by `python -m src.main export-site`.
With `gitignore: true` Quartz would skip the entire content tree and build an
empty site. `ignorePatterns` from `quartz.config.ts` still filters
independently.

**Re-apply:** in `quartz/util/glob.ts`, add `gitignore: false` (with its
explanatory comment — search this repo's git history for "vendored edit") to
the globby options.

**Verify:** `python -m src.main export-site && cd quartz && npx quartz build`
— the build must emit pages for the vault notes, not an empty `public/`.

## 2. `quartz/components/Masthead.tsx` — optional logo band (added files)

**What:** two files upstream does not have, `quartz/components/Masthead.tsx`
and `quartz/components/styles/masthead.scss`, plus the `Masthead` import and
export in `quartz/components/index.ts`. The component draws a full-width band
above every page with partner logos and a short label.

**Why:** the team fork (`mine-zettelkasten`) shows its logos there. The code
lives here so the fork differs only in configuration and branding. It is off
unless a layout lists it, and this repo's `quartz.layout.ts` does not, so
neither its markup nor its styles reach this site.

To use it, add `Component.Masthead({ logos, label })` to the layout's `header`
list. Logo files go in `quartz/static/`.

**Re-apply:** copy the two files back and restore the import and the export in
`index.ts`.

**Verify:** after a build here, `grep -rl 'class="masthead"' public` (run in
`quartz/`) finds nothing. In a site whose layout lists it, every page matches.

## 3. `quartz/components/scripts/explorer.inline.ts` — scroll only the sidebar

**What:** when a page opens without a saved sidebar position, the explorer
brings the current note into view by scrolling its own list
(`explorerUl.scrollTo`). Upstream calls `activeElement.scrollIntoView`.

**Why:** `scrollIntoView` scrolls every scrollable ancestor, the page included,
so a note could open already scrolled down, with whatever sits above the
sidebar out of view. This applies to every site, with or without the masthead.

**Re-apply:** in `setupExplorer`, replace the `scrollIntoView` call on the
active element with the offset calculation and `explorerUl.scrollTo` (search
this repo's git history for "vendored edit").

**Verify:** in a new tab, open a note far down the explorer list. The list
scrolls to the note and the page itself stays at the top.

---

Adding a new patch? Edit the file with a `// fg-zettelkasten: vendored edit`
comment at the change site and add a section here: what, why, how to
re-apply, how to verify.
