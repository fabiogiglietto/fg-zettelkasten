---
title: "A political cartography of news sharing: Capturing story, outlet and content level of news circulation on Twitter"
aliases: ["A political cartography of news sharing: Capturing story, outlet and content level of news circulation on Twitter"]
authors: ["Felix Gaisbauer", "Armin Pournaki", "Jakob Ohme"]
year: 2025
doi: 
bibtex_key: Gaisbauer2025-by
topics: [electoral-social-media-analysis, political-polarization-and-partisanship]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2505.08359v1
podcast_url: 
pdf_available: true
discovery_date: 2025-05-15T00:00:00Z
---

# A political cartography of news sharing: Capturing story, outlet and content level of news circulation on Twitter

> Gaisbauer, F., Pournaki, A., & Ohme, J. (2025). A political cartography of news sharing: Capturing story, outlet and content level of news circulation on Twitter. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2505.08359v1)

## Summary

This is a methodological paper that proposes a "political cartography of news sharing" — a reproducible pipeline for mapping how news circulates on Twitter across the story, outlet and content levels within a *multi-dimensional* political space. The authors argue that prevailing news-sharing research suffers from three recurring shortcomings: it relies on an overly simplified one-dimensional (left–right) measure of political leaning, it analyses only the outlet level, and it makes top-down, ex-ante distinctions between partisan/non-partisan or true/false news (PDF p. 1). To overcome these, they combine follower-network embeddings (interpreted via expert-survey data), large-scale link-sharing collection, and bottom-up topic modelling of article full texts. Using data from the German Twittersphere in March 2023, they offer a proof of concept showing that news diversifies along a second political dimension, that outlets are shared differently depending on topic, and that some outlets serve different content to different audiences — patterns invisible to simpler designs (PDF p. 1).

## Key Contributions

- Introduces a holistic pipeline mapping news sharing in a multi-dimensional political space at story, outlet and topic levels.
- Combines Correspondence Analysis network embeddings with CHES-based axis interpretation and multi-scale content/outlet analysis.
- Demonstrates a bottom-up, inductive classification of news content via topic models and hand-coded metatopics, rather than binary ex-ante categories.
- Provides empirical proof-of-concept findings from Germany that one-dimensional, outlet-only, or top-down designs would miss.
- Shares code for the Correspondence Analysis and space rotation openly.

## Methods

- A political space is inferred from the Twitter follower network of 433 German MPs using Correspondence Analysis, retaining only users following at least three MPs (1.2 million followers) on the assumption of ideological homophily (PDF p. 6).
- Axes are interpreted by rotating the embedding degree-wise and correlating dimensions with Chapel Hill Expert Survey (CHES) party positions; the first axis is the left–right scale, the second an "elite-/EU-skeptical/protectionist" (EESP) axis combining four highly correlated CHES issues (PDF p. 7). The authors drop the second Principal Component because it tracks MP follower counts/popularity rather than politics (PDF p. 8).
- Link-sharing data comprises ~500,000 unique tweets from March 2023 linking to one of 26 German outlets (legacy "Leitmedien" and alternative media), collected via the Twitter Research API; 60% of shares came from embeddable users (PDF p. 6, p. 9).
- Full article texts (~60,000 unique articles, ~75% of shares) were crawled with the `newspaper3k` library (PDF p. 9).
- A Structural Topic Model inferred 220 topics, which two authors hand-coded into 12 coarser metatopics using a codebook based on prior news-classification research (PDF p. 11).

## Findings

- The embedding shows a triangular structure in which the AfD and its followers are placed far from other parties along the EESP axis, while other parties transition gradually along the left–right axis (PDF p. 11).
- Outlets that look gradually different in one dimension are fundamentally separated in two: welt.de circulates across the EESP fault line, whereas sueddeutsche.de and faz.net are much more similar to each other (PDF p. 12).
- focus.de's individual articles are shared mostly on one side *or* the other of the EESP cleavage, whereas nachdenkseiten.de produces content shared by both left- and right-wing users simultaneously — a difference invisible at the outlet level (PDF p. 15).
- The same outlet is shared differently by topic: focus.de's environmental/climate coverage skews left, while welt.de's climate coverage is shared disproportionately by right-wing EESP users (PDF p. 15).
- Within the climate/environment metatopic, partisans focus on different aspects: extreme-weather stories are shared left of center, while climate institutions/research are shared by right-wing EESP users (PDF p. 17).

## Limitations

- The method is tailored primarily to Twitter/X data, where API access has become increasingly restricted (PDF p. 19).
- The study covers a single country (Germany), though it is applicable wherever CHES data exist (PDF p. 19).
- Only ~60% of sharing events could be embedded, because the embedding requires users to follow at least three MPs (PDF p. 19).
- Paywall policies vary across outlets, so full-text retrieval was uneven, which can skew topic-level analyses (PDF p. 9).
- The paper focuses on introducing the pipeline rather than providing a comprehensive analysis of systemic sharing patterns (PDF p. 2).

## Connections

This paper sits squarely in the computational tradition of inferring ideology from social-media follower networks and studying partisan news sharing, a lineage closely associated with [[Barbera2015-fw]], [[Barbera2015-je]], [[Bakshy2015-rn]], and [[Grinberg2019-ua]], and with the partisanship-as-motivation account of sharing in [[Osmundsen2021-et]]. Its central methodological pivot — moving from the outlet level to the individual-story level to reveal hidden segregation — directly extends [[Green2025-ap]], while its attention to cross-platform audience and exposure mapping resonates with [[Gonzalez-Bailon2023-uy]] and [[Gonzalez-Bailon2024-rq]]. Within the shared topic set, work on European and fragmented information environments such as [[Heft2021-ky]] and [[Eady2023-xg]] offers the most relevant comparative backdrop.
