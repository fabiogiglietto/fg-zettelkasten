---
title: "Political science. Exposure to ideologically diverse news and opinion on Facebook"
aliases: ["Political science. Exposure to ideologically diverse news and opinion on Facebook"]
authors: ["Bakshy, Eytan", "Messing, Solomon", "Adamic, Lada A"]
year: 2015
doi: 
bibtex_key: Bakshy2015-rn
topics: [hybrid-media-news-engagement, political-polarization-partisan-media]
citation_count: 0
open_access: false
source_url: https://scholar.google.com/scholar?q=Political%20science.%20Exposure%20to%20ideologically%20diverse%20news%20and%20opinion%20on%20Facebook
podcast_url: 
pdf_available: true
discovery_date: 2015-06-15T00:00:00Z
---

# Political science. Exposure to ideologically diverse news and opinion on Facebook

> Bakshy, E., Messing, S., & Adamic, L. A. (2015). Political science. Exposure to ideologically diverse news and opinion on Facebook. *Science*, *348*, 1130–1132.
>
> [View paper](https://scholar.google.com/scholar?q=Political%20science.%20Exposure%20to%20ideologically%20diverse%20news%20and%20opinion%20on%20Facebook)

## Summary

This study offers the first large-scale, platform-internal measurement of how ideological exposure is shaped on Facebook. Drawing on a deidentified dataset of 10.1 million U.S. users who self-reported their ideological affiliation, the authors trace news content as it flows through three successive filters: the composition of a user's friend network, the News Feed ranking algorithm, and the individual's own click choices. Their central argument pushes back against strong "filter bubble" and "echo chamber" claims: friend networks, while partisan, contain substantial cross-cutting ties, and it is individuals' own clicking decisions — more than Facebook's algorithm — that most strongly suppress exposure to ideologically discordant content. At the same time, the paper documents meaningful and asymmetric ideological sorting, with liberals exposed to less cross-cutting content via their networks than conservatives.

## Key Contributions

- First large-scale, platform-internal decomposition of ideological exposure across three stages — friend network, algorithmic ranking, and individual choice — on Facebook.
- Introduces an "alignment" measure of content partisanship, defined by averaging the self-reported ideology of the users who shared each article, validated against known partisan outlets (e.g. FoxNews.com, HuffingtonPost.com).
- Empirically separates the contributions of network composition, algorithmic curation, and user selection to filter-bubble-like effects, finding that individual choice plays a larger role than the algorithm.
- Provides an empirical counterweight to strong echo-chamber claims while documenting liberal–conservative asymmetries.
- Releases replication code, classifiers, and aggregate statistics via the Harvard Dataverse.

## Methods

The authors constructed a deidentified dataset of 10.1 million active U.S. Facebook users with self-reported ideological affiliation over a six-month window (7 July 2014 – 7 January 2015). They collected roughly 7 million distinct shared URLs and classified them as "hard" content (politics, national, world news) versus "soft" content (entertainment, sports) using a support vector machine trained on unigram, bigram, and trigram text features. Analysis was restricted to about 226,000 hard-content URLs shared by at least 20 users with a declared affiliation, yielding approximately 3.8 billion potential exposures, 903 million News Feed exposures, and 59 million clicks. Each article received an alignment score (A) from the average ideology of its sharers. Exposure was decomposed into stages — a random baseline, potential exposure from the friend network, algorithmically ranked News Feed exposure, and clicked content — with risk ratios computed for cross-cutting versus ideologically consistent content, adjusting for News Feed position effects.

## Findings

- Facebook friend networks are ideologically homophilous but contain substantial cross-cutting ties: among friends who report affiliation, the median liberal has ~20% conservative friends and the median conservative ~18% liberal friends.
- Hard news shared on Facebook is substantially polarized, with top-shared links clearly aligned with liberal or conservative populations.
- Under random sharing, liberals would see ~45% cross-cutting content and conservatives ~40%; in practice, liberals' friends share 24% cross-cutting hard news and conservatives' friends share 35%.
- The News Feed ranking algorithm modestly reduces cross-cutting exposure relative to what friends share (risk ratios of ~5% for conservatives and ~8% for liberals).
- Individual click choices reduce cross-cutting consumption more strongly than the algorithm (17% for conservatives, 6% for liberals), even after controlling for News Feed position.
- Network composition is the single largest factor shaping the ideological mix of news encountered, and liberals are exposed to less cross-cutting content via their networks than conservatives — evidence of asymmetric sorting.
- Users click on only about 7% of the hard-content links available in their feeds, leaving considerable headroom for greater cross-ideological consumption.

## Connections

This paper is a foundational empirical touchstone for debates over echo chambers and algorithmic curation, closely related to work questioning strong filter-bubble narratives such as [[Gonzalez-Bailon2023-uy]], [[Nyhan2023-gb]], [[Guess2021-ym]], and [[Flaxman2016-lm]], and to accounts of selective exposure and homophily in [[Barbera2015-fw]] and [[Bail2018-fk]]. It also connects to studies of partisan media ecosystems ([[Benkler2018-lw]]) and to the broader literatures on affective polarization ([[Iyengar2019-jj]]) and the structure of online news sharing engaged across the register topics here.
