---
title: "Coordinated link sharing on Facebook"
aliases: ["Coordinated link sharing on Facebook"]
authors: ["Yunkang Yang", "Ramesh Paudel", "Jordan McShan", "Matthew Hindman", "H. Howie Huang", "David Broniatowski"]
year: 2025
doi: 10.1038/s41598-025-00233-w
bibtex_key: Yang2025-iv
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 7
open_access: false
source_url: https://doi.org/10.1038/s41598-025-00233-w
podcast_url: 
pdf_available: true
discovery_date: 2025-05-15T00:00:00Z
---

# Coordinated link sharing on Facebook

> Yang, Y., Paudel, R., McShan, J., Hindman, M., Huang, H. H., & Broniatowski, D. (2025). Coordinated link sharing on Facebook. *Scientific Reports*, *15*, 15684. https://doi.org/10.1038/s41598-025-00233-w
>
> [View paper](https://doi.org/10.1038/s41598-025-00233-w)

## Summary

This paper advances a statistical method for detecting coordinated link sharing on Facebook that moves beyond the fixed post-timing thresholds that dominate prior work. The authors argue that such thresholds are context-dependent and trivially evaded — malicious actors can simply slow their sharing or space it out — so coordination should instead be defined by both the *speed* (inter-arrival time) and the *frequency* of identical link shares between pages (PDF p. 1). By fitting mixtures of exponential and negative binomial distributions, they derive data-driven, recalibratable thresholds (27 seconds and 9 shares) that remain human-interpretable. Applying the method to 11.2 million link posts from 16,169 of the most popular US-politics-focused English-language Facebook pages (collected via CrowdTangle, January–April 2021), they find coordination is common — roughly 23% of pages were involved — with right-wing domains receiving nearly twice as many coordinated links as left-wing ones, and uncover both overt corporate networks and covert networks of seemingly independent pages (PDF p. 2).

## Key Contributions

- A statistically grounded, recalibratable method for distinguishing coordinated from organic link sharing using both timing and frequency distributions, rather than a single fixed time threshold.
- The first near-platform-wide estimate of coordinated link sharing among Facebook pages in the US political context, covering pages that produced >91% of engagement in the category (PDF p. 2).
- A demonstration via sensitivity analysis that previously used fixed thresholds (e.g., 10 seconds, 5 shares) would have missed substantial coordination, underscoring the need for context-specific calibration (PDF p. 2).
- Documentation of specific overt and covert coordination networks and evidence of right-wing partisan asymmetry in coordinated sharing (PDF p. 7).
- Practical guidance for replicating such studies after the shutdown of CrowdTangle and restriction of platform APIs (PDF p. 7).

## Methods

The authors collected 11.24 million link posts (of 18.4 million total posts) from 16,169 top English-language Facebook pages that referenced at least one of eight top US politicians, using a Python parser that queried the CrowdTangle API nightly between January 20 and April 29, 2021 (PDF p. 9). Drawing on research showing inter-arrival times are non-Poissonian and long-tailed, they fit a mixture of exponential distributions to the inter-arrival-time data using the Python EMM package, selecting models via Decomposed Normalized Maximum-likelihood Codelength (DNML), and fit a two-component mixture of negative binomial distributions to the frequency data using SciPy; each procedure was repeated five times and averaged (PDF p. 2–3). They built a daily co-sharing network where nodes are pages and an edge connects pages that shared at least one identical link within a one-day window (PDF p. 9). Validation was performed by a co-author who manually coded page pairs near the thresholds, looking for evidence of co-management or common ownership. Web domains were classified using Media Bias Fact Check and manual coding following Guess et al. (2021), with two coders achieving Krippendorff's Alpha of 0.959 (PDF p. 6).

## Findings

- The models yielded thresholds of 27 seconds inter-arrival time for fast sharing and 9 shares for repetitive sharing; the authors used 9 (rather than the model's crossover of 5) to minimize false positives (PDF p. 2–4).
- About 5.5% of links and 23% of pages were involved in coordinated sharing (PDF p. 4).
- Repetitive sharing dominated, involving 20.47% of pages with an average inter-arrival time of roughly two hours (~7,829 seconds), showing that slow repetitive sharing can evade timing-based detection (PDF p. 5).
- The three right-leaning categories together received over 54% of coordinated links to political news sites, versus only 28% for the three left-leaning categories (PDF p. 6).
- A large share of coordinated links went to non-political domains — 45.5% of links to the top 400 domains — spanning entertainment, sports, and music sites (PDF p. 6).
- The method surfaced overt corporate networks (Hearst, Gray TV, Epoch Media) and covert networks of seemingly independent pages likely controlled by one entity (Aurora Media, 100 Percent Fed Up, the Dorr brothers' gun-rights NGOs) (PDF p. 7).
- Manual validation showed strong co-management evidence in 87% of fast-sharing pairs and 93% of fast-and-repetitive pairs; repetitive-sharing pairs were more mixed, with 45% showing strong ownership evidence (PDF p. 9).

## Limitations

- The analysis only captured coordination within a one-day window; longer horizons were not examined because complexity grows roughly 49-fold for a 7-day window (PDF p. 8).
- It focused only on co-sharing of *identical* links, not content similarity such as similar links or images — a gap generative AI may make easier to exploit (PDF p. 8).
- The follower/following network was unavailable from CrowdTangle and thus could not be used as a detection feature (PDF p. 8).
- Findings are offered as an upper bound; some flagged sharing may be harmless, such as cross-promotion among pages owned by the same newspaper chain (PDF p. 7).

## Connections

This paper extends the smaller Facebook-focused strand of coordinated-inauthentic-behavior research, most directly engaging the near-simultaneous co-sharing tradition developed in work such as [[Giglietto2020-9d8acdd7]] and the broader program documented across [[Giglietto2022-b30e8b4e]], [[Giglietto2022-0e951ac5]], and [[Giglietto2023-fa71a001]]. Its argument that fixed timing thresholds are evadable and should be replaced by statistically derived, recalibratable criteria speaks to methodological debates on coordination detection also visible in [[Nizzoli2020-cf]], [[Luceri2025-tr]], and [[Keller2019-nk]]. The finding of right-wing partisan asymmetry in coordinated sharing connects it to studies of partisan information dynamics on social platforms, while its post-CrowdTangle data-access discussion resonates with ongoing concerns about platform-data availability in the field.
