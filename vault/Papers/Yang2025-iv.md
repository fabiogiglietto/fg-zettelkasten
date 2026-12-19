---
title: "Coordinated link sharing on Facebook"
aliases: ["Coordinated link sharing on Facebook"]
authors: ["Yunkang Yang", "Ramesh Paudel", "Jordan McShan", "Matthew Hindman", "H. Howie Huang", "David Broniatowski"]
year: 2025
doi: 10.1038/s41598-025-00233-w
bibtex_key: Yang2025-iv
topics: [coordinated-inauthentic-behavior, computational-methods-digital-trace-research]
citation_count: 8
open_access: false
source_url: https://doi.org/10.1038/s41598-025-00233-w
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Yang2025-iv.mp3
pdf_available: true
discovery_date: 2025-05-15T00:00:00Z
---

# Coordinated link sharing on Facebook

> Yang, Y., Paudel, R., McShan, J., Hindman, M., Huang, H. H., & Broniatowski, D. (2025). Coordinated link sharing on Facebook. *Scientific Reports*, *15*, 15684. https://doi.org/10.1038/s41598-025-00233-w
>
> [View paper](https://doi.org/10.1038/s41598-025-00233-w)

## Summary

This paper introduces a statistical method for detecting coordinated link sharing on Facebook that moves beyond fixed post-timing thresholds. Rather than assuming a single universal cutoff (e.g., 10 seconds), the authors model both the *speed* (inter-arrival time) and *frequency* of identical link shares between pages, fitting mixture distributions to derive data-driven, human-interpretable thresholds (27 seconds and 9 shares) (p. 2). Applying the method to 11.2 million link posts from 16,169 popular US-politics Facebook pages collected from CrowdTangle between January and April 2021, they find roughly 23% of pages engaged in coordinated sharing, with right-wing domains receiving nearly twice as many coordinated links as left-wing ones (p. 7). The work argues that fixed thresholds are easily evaded by actors who slow their sharing, and that coordination is far more common among top political pages than a "marketplace of ideas" framing would suggest (p. 7).

## Key Contributions

- A statistically grounded, recalibratable method for distinguishing coordinated from organic link sharing using both timing and frequency distributions.
- The first near-platform-wide estimate of coordinated link sharing among US-political Facebook pages.
- A demonstration that previously used fixed thresholds (e.g., 10 seconds, 5 shares) would miss substantial coordination, underscoring the need for context-specific calibration.
- Documentation of specific overt and covert coordination networks, plus evidence of a right-wing partisan asymmetry in coordinated sharing (p. 7).
- Practical guidance for researchers facing data-access challenges after the shutdown of CrowdTangle and restrictions on platform APIs.

## Methods

- Collected 11.24 million link posts from 16,169 top English-language Facebook pages referencing one of eight top US politicians, via the CrowdTangle API (January–April 2021) (p. 2).
- Fit a mixture of exponential distributions to inter-arrival time data using the Python EMM package, selecting the best model via Decomposed Normalized Maximum-likelihood Codelength (DNML) (p. 2).
- Fit a two-component mixture of negative binomial distributions to frequency data using SciPy, repeated five times, to set the repetitive-sharing threshold (p. 3).
- Built a daily co-sharing network where nodes are pages and edges connect pages sharing at least one identical link, running a nightly CrowdTangle parser (p. 9).
- Classified web domains using Media Bias Fact Check and manual coding following Guess et al. (2021), with two coders distinguishing political from non-political sites at high reliability (p. 6).
- Validated by manually coding page pairs near the thresholds for evidence of co-management or common ownership (p. 9).

## Findings

- The models yielded thresholds of **27 seconds** inter-arrival time (fast sharing) and **9 shares** (repetitive sharing) (p. 2).
- About 5.5% of links and 23% of pages were involved in coordinated sharing (p. 4).
- Repetitive sharing dominated, involving 20.47% of pages with an average inter-arrival time of roughly two hours — showing slow sharing can evade timing-based detection (p. 5).
- Right-leaning political domains received over 54% of coordinated links to political news sites, versus only 28% for left-leaning categories (p. 6).
- A substantial share of coordinated links went to non-political domains, accounting for 45.5% of links to top domains (p. 6).
- The method revealed both overt corporate networks (Hearst, Gray TV, Epoch Media) and covert networks of seemingly independent pages under common control (Aurora Media, 100 Percent Fed Up, the Dorr brothers) (p. 7).
- Manual validation confirmed high rates of co-management evidence: 87% of fast-sharing pairs and 93% of fast-and-repetitive pairs showed strong evidence of common ownership (p. 9).

## Limitations

- The analysis captured coordination only within a one-day window; longer horizons were not examined due to exponentially growing computational cost.
- It focused on co-sharing of *identical* links, not on content similarity (similar links or images), which generative AI may make easier to exploit.
- The follower/following network was unavailable from CrowdTangle and thus not used as a detection feature.
- Results are offered as an upper bound on plausible coordinated sharing and may include harmless sharing, such as cross-promotion among pages owned by the same newspaper chain.

## Connections

This work sits within the Facebook-focused strand of coordinated-inauthentic-behavior research built on co-sharing networks, extending the methodological program associated with CrowdTangle-based detection (see [[Giglietto2020-9d8acdd7]], [[Giglietto2022-b30e8b4e]], [[Giglietto2024-cbeb3f70]], and [[Giglietto2026-9b6a992d]]). Its emphasis on principled, recalibratable thresholds rather than fixed cutoffs speaks to broader debates over defining and validating coordination detection ([[Nizzoli2020-cf]], [[Luceri2025-tr]]), and its documentation of partisan asymmetry connects to work on the political ecology of online manipulation ([[Freelon2024-sc]], [[Freelon2018-ao]]).

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Yang2025-iv.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
