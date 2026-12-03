---
title: "Real time detection of coordinated bots on Bluesky"
aliases: ["Real time detection of coordinated bots on Bluesky"]
authors: ["Pol Rodríguez Farrés", "Athina Masali", "Jesus Cerquides"]
year: 2025
doi: 10.3233/faia250576
bibtex_key: Rodriguez_Farres2025-sg
topics: [coordinated-inauthentic-behavior, information-disorder]
citation_count: 0
open_access: false
source_url: https://doi.org/10.3233/faia250576
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Rodriguez_Farres2025-sg.mp3
pdf_available: true
discovery_date: 2025-09-15T00:00:00Z
---

# Real time detection of coordinated bots on Bluesky

> Farrés, P. R., Masali, A., & Cerquides, J. (2025). Real time detection of coordinated bots on Bluesky. *Frontiers in Artificial Intelligence and Applications*, 57–68. https://doi.org/10.3233/faia250576
>
> [View paper](https://doi.org/10.3233/faia250576)

## Summary

The paper proposes a probabilistic framework for detecting coordinated bot activity on Bluesky in real time, focusing on groups of users that repost the same content within short time windows. The authors argue that synchronous reposting is a distinguishing signal of inauthentic coordination, and they build an empirical baseline of organic human reposting from Bluesky's invitation-only period (pre-February 2024), which they assume was largely free of automated accounts (PDF p. 1). A two-component normal mixture model, implemented in Stan, infers the posterior probability that a group is coordinated, and this inference engine is paired with a live streaming pipeline that flags synchronized reposting triads. The key innovation is a label-free, graph-free detection approach suited to a decentralized platform that currently lacks coordination-detection infrastructure and verified bot datasets (PDF p. 2, PDF p. 4).

## Key Contributions

- A probabilistic coordination-detection model tailored to Bluesky's structural and behavioral constraints that requires neither predefined labels nor social graphs.
- Use of Bluesky's invitation-only early-phase data to construct a clean organic human reposting baseline (PDF p. 1).
- A real-time streaming detection pipeline prototype that identifies synchronized reposting groups and scores them with the Stan mixture model (PDF p. 8).
- Application of Bayesian/probabilistic modeling to an emerging platform without existing coordination-detection tooling (PDF p. 4).

## Methods

The authors collected repost delays from popular Bluesky posts (approximately 500 reposts each) prior to February 2024, using an anonymized dataset and matching posts by content and timestamps (PDF p. 4). Because the Bluesky API does not expose repost timestamps directly, they retrieved lists of reposting users and inspected their feeds to recover timestamps — a rate-limit-heavy process that constrained the dataset size (PDF p. 5). For each post, repost delays were treated as normally distributed, with the means and standard deviations across posts each fitted to a log-normal distribution to serve as priors for the non-coordinated model (PDF p. 5). The coordinated model is a modification that shrinks the standard-deviation prior (log-normal with μ=6, σ=1) to concentrate reposts near the mean within a 20-minute window (PDF p. 5). The two-component mixture is implemented in Stan using `log_mix` to marginalize over coordination status, with a Beta(1,1) prior on the mixing proportion π (PDF p. 8). The live pipeline captures user DID, post URI, and timestamp, flags groups of three users reposting the same four posts within a rolling 20-minute window, and additionally examines the last 100 actions of candidate users for further shared reposts (PDF p. 8).

## Findings

- For a coordinated triad detected within a 20-minute window plus additional common reposts, the posterior distribution of π concentrated near 1, indicating strong likelihood of coordination (PDF p. 10).
- For three random users reposting the same content at dispersed times, the posterior π centered near 0, indicating non-coordination (PDF p. 10).
- For an ambiguous low-data case with 2.5-hour delays between reposts, the posterior π was mixed but skewed toward lower values, suggesting non-coordination is more probable (PDF p. 10).
- A detected coordinated group of three users was found to share at least 30 common reposts when their recent actions were examined (PDF p. 9).

## Limitations

- The baseline is built on a limited number of posts due to Bluesky API rate limits and restricted access to historical repost timestamps.
- User behavior may have changed after the platform opened to the public, so the assumption of behavioral continuity across cohorts remains untested (PDF p. 4).
- The framework currently detects only triads and does not differentiate among Sybil strategy subtypes.
- Geolocation-based extensions are not currently possible because Bluesky does not expose retrievable geolocation metadata (PDF p. 11).

## Connections

This work extends the coordinated-inauthentic-behavior detection literature by moving from retweet/repost-graph clustering toward purely temporal, probabilistic modeling, and it is one of a growing set of studies targeting Bluesky specifically — compare the Bluesky-focused analyses in [[Bollenbacher2026-vz]] and [[Balluff2026-bv]]. Its network-free, timing-based coordination detection relates to broader coordinated-behavior detection methodology such as [[Luceri2025-tr]] and [[Minici2024-tf]], and to the synchrony-based tradition exemplified by the co-sharing frameworks of [[Giglietto2020-9d8acdd7]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Rodriguez_Farres2025-sg.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-real-time-detection-of/id1866587707?i=1000743818662)
