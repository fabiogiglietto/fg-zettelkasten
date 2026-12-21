---
title: "What Facebook users flag as false news: A mixed-methods investigation of user-reported links"
aliases: ["What Facebook users flag as false news: A mixed-methods investigation of user-reported links"]
authors: ["Anton Elias Holt"]
year: 2026
doi: 10.1080/21670811.2026.2703607
bibtex_key: Holt2026-zq
topics: [misinformation-exposure-recalibration, platform-governance-and-data-access]
citation_count: 0
open_access: true
source_url: https://doi.org/10.1080/21670811.2026.2703607
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Holt2026-zq.mp3
pdf_available: true
discovery_date: 2026-08-20T12:21:52.011920Z
---

# What Facebook users flag as false news: A mixed-methods investigation of user-reported links

> Holt, A. E. (2026). What Facebook users flag as false news: A mixed-methods investigation of user-reported links. *Digital Journalism*, 1–19. https://doi.org/10.1080/21670811.2026.2703607
>
> [View paper](https://doi.org/10.1080/21670811.2026.2703607)

## Summary

This paper empirically examines what Facebook users actually report as "False News," motivated by Meta's January 2025 decision to abandon third-party professional fact-checking in the US in favour of Community Notes and user reporting. Using the Meta-created URL Shares dataset, the author compares three samples — user-reported links, links fact-checked as false, and a matched control sample — to assess whether user reports function as a reliable misinformation signal. The central argument is that users predominantly report polarized political content they *disagree* with, rather than content that is genuinely false, undermining the assumption that user-report-driven moderation can substitute for professional fact-checking.

## Key Contributions

- Delivers an empirical, URL-level content analysis of what users report as false, where prior work was largely theoretical, experimental, or qualitative.
- Directly engages Meta's 2025 pivot toward user reports and Community Notes with relevant evidence.
- Pioneers using platform-intrinsic user-report data in the URL Shares dataset as a signal of "problematic" content (previously used only to validate simulated models).
- Provides non-US-centric evidence via a Brazilian election case and a controlled mainstream-media (BBC) comparison.
- Extends demographic engagement research (notably age effects) to user-reported content specifically.

## Methods

A mixed-methods design on the Meta URL Shares dataset (public URLs shared 100+ times, Jan 2017–Nov 2022). Differentially-private noisy cells were filtered to retain only statistically certain interactions (alpha < 0.001). Three samples were built: a Reported Sample (110,224 URLs, 20+ real reports), a Misinformation Sample (28,271 fact-checked-false URLs), and a Control Sample (200,000 matched non-reported, non-fact-checked URLs). Multilingual link text was translated via Meta's NLLB-200-3B within the FORT environment. Analysis combined frequency statistics, Rank Difference Scores to surface characteristic vocabulary, qualitative close reading, and interaction-pattern heatmaps by age group. Two critical case studies anchored the analysis: Brazil during the final month of the 2018 Bolsonaro election (a low-fact-checking-resource context) and the BBC.com/news domain (a high-trust source).

## Findings

- In the 2018 Brazil case, user-reported URLs outnumbered fact-checked-false URLs 71:1 (1,568 vs. 22), showing scale but weak precision.
- Reported Brazil links overwhelmingly concerned the two candidates, electoral processes, corruption/fraud allegations, WhatsApp smear campaigns, and the contested "gay kit" story — often contextualizing rather than asserting falsehoods.
- Contradictory reported links existed on the same contested topic, indicating politically motivated flagging.
- BBC reported links (239) had a narrower, more political, negative, and sensational focus (Trump, Covid-19, vaccines, Kashmir) than the diverse, neutral control links (301).
- Reported and fact-checked-false samples overlapped only modestly (12.2% of Misinformation, 3.1% of Reported), so reports are not merely a subset of fact-checked content.
- Older users engaged more heavily with reported URLs (more likes, comments, shares-without-clicks, angry reactions); the youngest users clicked control links more.
- Elevated angry reactions and shares-without-clicks signal that reported content is more partisan and contested.

## Connections

This paper advances the critique that crowd-sourced flagging reflects political objection rather than factual falsity, resonating with work scrutinizing Community Notes and crowd-based moderation such as [[Allen2025-ot]] and [[Renault2025-uh]]. Its focus on the empirical realities of the URL Shares dataset connects to platform-data-access research like [[Gonzalez-Bailon2024-rq]] and [[Freelon2018-ao]], while its findings on partisan sharing and misinformation engagement speak to [[Mosleh2024-op]] and [[Budak2024-ef]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Holt2026-zq.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-what-users-actually-flag-as-fake/id1866587707?i=1000785199545)
