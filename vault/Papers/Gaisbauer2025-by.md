---
title: "A political cartography of news sharing: Capturing story, outlet and content level of news circulation on Twitter"
aliases: ["A political cartography of news sharing: Capturing story, outlet and content level of news circulation on Twitter"]
authors: ["Felix Gaisbauer", "Armin Pournaki", "Jakob Ohme"]
year: 2025
doi: 
bibtex_key: Gaisbauer2025-by
topics: [election-campaigns-and-political-communication, computational-network-structure-analysis]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2505.08359v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Gaisbauer2025-by.mp3
pdf_available: true
discovery_date: 2025-05-15T00:00:00Z
---

# A political cartography of news sharing: Capturing story, outlet and content level of news circulation on Twitter

> Gaisbauer, F., Pournaki, A., & Ohme, J. (2025). A political cartography of news sharing: Capturing story, outlet and content level of news circulation on Twitter. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2505.08359v1)

## Summary

This methodological paper proposes a research pipeline for mapping political news sharing on Twitter that improves on prevailing designs along three axes: it embeds sharing in a multi-dimensional political space rather than a single left-right axis, it analyzes both the outlet and the individual story level, and it classifies news content through a bottom-up inductive procedure rather than ex-ante partisan/non-partisan labels (p. 1). Using data from the German Twittersphere in March 2023, the authors demonstrate as a proof of concept that these richer choices surface patterns invisible to simpler studies — news diversification along a second political dimension, topic-dependent sharing of outlets, and outlets that serve different content to different audiences. The broader argument is that news circulation cannot be captured by any single feature and requires a methodological perspective that incorporates the whole information environment (p. 20).

## Key Contributions

- A holistic pipeline that maps news sharing in a multi-dimensional political space simultaneously at the story, outlet, and topic levels.
- Combines Correspondence Analysis network embeddings with CHES-based axis interpretation and multi-scale content/outlet analysis.
- Demonstrates an inductive, bottom-up content classification via topic models aggregated into metatopics, replacing ex-ante binary categories.
- Supplies empirical proof-of-concept findings from Germany that one-dimensional, outlet-only, or top-down designs would miss.
- Shares code for the Correspondence Analysis and space rotation openly.

## Methods

- A political space is inferred from the Twitter follower network of 433 German MPs via Correspondence Analysis, restricted to the ~1.2 million users following at least three MPs.
- Axes are interpreted by rotating the embedding and correlating dimensions with party positions from the Chapel Hill Expert Survey (CHES) (p. 7).
- Link-sharing data comprises roughly 500,000 unique March 2023 tweets containing links to one of 26 German news outlets, collected via the Twitter Research API (p. 6).
- Full article texts (~60,000 unique articles, about 75% of shares) were crawled with the newspaper3k library (p. 9).
- A Structural Topic Model inferred 220 topics, which two authors hand-coded into 12 coarser metatopics using a codebook grounded in prior news classification research (p. 11).

## Findings

- The embedding shows a triangular structure in which the AfD and its followers sit far from other parties along a second (elite-/EU-skeptical/protectionist) dimension (p. 11).
- Outlets that appear only gradually different in one dimension are fundamentally separated in two: welt.de circulates across the EESP fault line, whereas sueddeutsche.de and faz.net are more similar (p. 12).
- At the story level, focus.de's articles are shared mostly on one side or the other of the EESP cleavage, while nachdenkseiten.de produces content shared by both left- and right-wing users simultaneously (p. 15).
- The same outlet is shared differently by topic: focus.de's environmental coverage skews left, while welt.de's climate coverage is shared disproportionately by right-wing EESP users (p. 15).
- Within the climate/environment metatopic, partisans emphasize different aspects — extreme weather is shared left of center, while climate institutions/research are shared by right-wing EESP users (p. 17).

## Limitations

- The method is tailored primarily to Twitter/X data, and API access has grown increasingly difficult.
- Coverage is limited to a single country (Germany), though it is applicable wherever CHES data exist.
- Only about 60% of sharing events could be embedded, since the embedding requires users to follow at least three MPs.
- Varying paywall policies made full-text retrieval uneven, which can skew topic-level analyses.
- The paper introduces the pipeline rather than offering a comprehensive analysis of systemic sharing patterns.

## Connections

This paper contributes a methodological scaffold to the computational study of how news circulates on platforms, complementing work on partisan exposure and sharing dynamics such as [[Gonzalez-Bailon2024-rq]], [[Bakshy2015-rn]], and [[Gonzalez-Bailon2023-uy]]. Its inductive, multi-level treatment of news content and outlets resonates with other hybrid-media and news-engagement studies in the register, including [[Ohme2026-nv]] and [[Humprecht2020-gd]]. Its use of follower-network embeddings to estimate ideology connects to the broader ideal-point-from-social-media tradition exemplified by [[Barbera2015-fw]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Gaisbauer2025-by.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
