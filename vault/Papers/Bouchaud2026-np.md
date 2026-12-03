---
title: "Community Notes undermoderate polarizing content by design creating risks in electoral processes"
aliases: ["Community Notes undermoderate polarizing content by design creating risks in electoral processes"]
authors: ["Paul Bouchaud", "Pedro Ramaciotti"]
year: 2026
doi: 10.1126/sciadv.aee6932
bibtex_key: Bouchaud2026-np
topics: [platform-governance-and-data-access, political-polarization-and-partisanship]
citation_count: 0
open_access: false
source_url: https://doi.org/10.1126/sciadv.aee6932
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bouchaud2026-np.mp3
pdf_available: true
discovery_date: 2026-07-02T05:28:59.837913Z
---

# Community Notes undermoderate polarizing content by design creating risks in electoral processes

> Bouchaud, P., & Ramaciotti, P. (2026). Community Notes undermoderate polarizing content by design creating risks in electoral processes. *Science Advances*, *12*. https://doi.org/10.1126/sciadv.aee6932
>
> [View paper](https://doi.org/10.1126/sciadv.aee6932)

## Summary

This paper offers the first global, comparative audit of X's Community Notes crowd-sourced moderation system, analyzing all 1.9 million notes and 135 million ratings disclosed through March 2025 against multidimensional ideological scaling in 13 countries. The authors replicate X's matrix-factorization model, which positions notes and raters on a latent ideological axis and surfaces only notes that attract cross-partisan agreement. They demonstrate that this latent axis reliably captures each country's main polarizing dimension — and argue that precisely because the system requires cross-ideological consensus to display a note, it systematically *undermoderates* the most polarizing content regardless of its factuality. The authors show this is especially acute around elections, where notes are resolved far less often, posing structural risks to electoral integrity. (PDF p. 1)

## Key Contributions

- Provides the first empirical, global comparative test of the key hypothesis underlying Community Notes' design — that a single learned latent axis captures ideological alignment — across 13 countries beyond the US (PDF p. 6).
- Shows the learned latent axis aligns with both Left-Right and, with cross-country variation, Anti-Elite dimensions of national politics (PDF p. 5).
- Identifies a structural asymmetry whereby politically salient and electoral content is systematically undermoderated by design, regardless of factuality (PDF p. 6).
- Offers a timely characterization as YouTube, TikTok, and Meta adopt similar crowd-sourced systems — the latter explicitly reusing X's open-source algorithm (PDF p. 6).

## Methods

The authors used X's publicly disclosed dataset: 1.88 million notes receiving 135.17 million ratings from 1.15 million contributors as of 1 March 2025, retaining notes with at least five ratings and contributors who rated at least 10 notes (PDF p. 2). They replicated X's regularized matrix factorization to infer global, rater, and note biases plus latent ideologies for notes and raters; their inferred note biases predict Helpful Status with an AUC of 0.92 (PDF p. 2). To interpret the latent axis, they applied follower-network ideological scaling calibrated with the Global Party Survey, positioning accounts on Left-Right and Anti-Elite dimensions (PDF p. 2). Topics were classified by translating posts to English and applying a general taxonomy model plus the Manifestoberta model trained on the Manifesto Corpus (PDF p. 7). Analysis focused on 13 geographically diverse countries, each with at least a thousand X accounts carrying inferred political positions (PDF p. 2).

## Findings

- Only about 12% of notes arguing a post is misleading reach Helpful Status; 85.22% lack sufficient diverse ratings for a conclusive status, and 2.81% reach Not Helpful Status (PDF p. 3).
- Election-related notes reached Helpful Status less often than overall notes across all four elections studied — e.g., 6.9% vs 14.7% (US), 8.2% vs 10.9% (UK), 12.8% vs 16.8% (France), 8.6% vs 11.9% (Germany) (PDF p. 4).
- In the US, note latent ideology closely tracks Left-Right leaning: 95.0% of notes on Republican members' posts have negative latent ideology and 94.6% on Democratic members' posts are positive (PDF p. 4).
- The latent axis learned by X aligns with each country's most structuring political direction, averaging an AUC of 0.808 across 13 countries (0.850 in Poland to 0.729 in Israel) (PDF p. 5).
- Notes citing expert fact-checking sources attained Helpful Status at rates about 21 percentage points above average, yet appeared in only 3.5% of proposed notes; news outlets dominated sourcing (at least 25.9%) (PDF pp. 3–4).
- Usage is highly unequal: 1% of eligible contributors authored 31.2% of all proposed notes (PDF p. 2).

## Limitations

- The analysis relies on a single data snapshot up to 1 March 2025 and disregards fine-grained temporal dynamics (PDF p. 6).
- Country segmentation uses a heuristic based on MP-following and national language rather than platform metadata (PDF p. 6).
- Post analysis is restricted to non-deleted content, introducing bias since Helpful-Status posts are more likely to be removed by authors (PDF p. 6).
- Contributors are self-selected, and the platform provides no demographic or political information to characterize them (PDF p. 6).

## Connections

This work is part of a broader stream of empirical scrutiny of Community Notes and crowd-sourced moderation; it relates closely to [[Allen2025-ot]] and [[Murtfeldt2025-wu]], which examine partisanship and the mechanics of Community Notes, and to [[Bak-Coleman2025-pm]] on the limits of the system. Its argument about consensus-based moderation leaving polarizing electoral content unaddressed speaks directly to platform-governance debates engaged by [[Rieder2025-ju]] and [[Rieder2026-pp]], while its multidimensional ideological scaling connects to companion work by the same author in [[Bouchaud2026-lr]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bouchaud2026-np.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-when-crowdsourced-fact-checking/id1866587707?i=1000775756455)
