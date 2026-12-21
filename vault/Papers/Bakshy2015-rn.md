---
title: "Political science. Exposure to ideologically diverse news and opinion on Facebook"
aliases: ["Political science. Exposure to ideologically diverse news and opinion on Facebook"]
authors: ["Eytan Bakshy", "Solomon Messing", "Lada A. Adamic"]
year: 2015
doi: 10.1126/science.aaa1160
bibtex_key: Bakshy2015-rn
topics: [political-polarization-and-partisanship, algorithmic-curation-and-platform-policy]
citation_count: 2448
open_access: false
source_url: https://doi.org/10.1126/science.aaa1160
podcast_url: 
pdf_available: true
discovery_date: 2015-06-15T00:00:00Z
---

# Political science. Exposure to ideologically diverse news and opinion on Facebook

> Bakshy, E., Messing, S., & Adamic, L. A. (2015). Political science. Exposure to ideologically diverse news and opinion on Facebook. *Science*, *348*, 1130–1132. https://doi.org/10.1126/science.aaa1160
>
> [View paper](https://doi.org/10.1126/science.aaa1160)

## Summary

This landmark study offers the first large-scale, platform-internal measurement of how ideologically diverse news flows to users on Facebook. Analyzing 10.1 million U.S. users who self-reported an ideological affiliation over six months, the authors trace political content through three sequential stages: the composition of a user's friend network, the algorithmic ranking of the News Feed, and the individual's own decisions about what to click. The headline argument is a corrective to strong "filter bubble" and "echo chamber" narratives: while friend networks are partisan, they contain substantial cross-cutting ties, and it is individuals' own clicking choices — more than Facebook's ranking algorithm — that suppress exposure to ideologically discordant content. The paper nonetheless documents meaningful, asymmetric ideological sorting, with liberals encountering less cross-cutting content via their networks than conservatives do.

## Key Contributions

- First large-scale, platform-internal measurement of ideological exposure decomposed across friend network, algorithmic ranking, and individual-choice stages on Facebook.
- Introduces an "alignment" (A) measure of content partisanship derived from the average self-reported ideology of a link's sharers, validated against known partisan outlets such as FoxNews.com and HuffingtonPost.com.
- Empirically separates the roles of network composition, algorithmic curation, and user selection, concluding that individual choice contributes more to cross-cutting suppression than the algorithm.
- Provides an empirical counterweight to strong echo-chamber claims while documenting liberal/conservative asymmetries.
- Releases replication code, classifiers, and aggregate statistics via the Harvard Dataverse.

## Methods

The authors built a deidentified dataset of 10.1 million active U.S. Facebook users who self-reported ideology, covering 7 July 2014 – 7 January 2015. They collected roughly 7 million distinct shared URLs and classified them as "hard" (politics, national, world news) versus "soft" (entertainment, sports) using a support vector machine trained on unigram, bigram, and trigram text features. Analysis was restricted to about 226,000 hard-content URLs shared by at least 20 users with a declared affiliation, yielding roughly 3.8 billion potential exposures, 903 million News Feed exposures, and 59 million clicks. Exposure was decomposed into stages — a random baseline, the potential set available from the friend network, the algorithmically ranked News Feed, and clicked content — and risk ratios for cross-cutting versus ideologically consistent content were computed, adjusting for position effects within the feed.

## Findings

- Hard news shared on Facebook is substantially polarized, with top-shared links clearly aligned to liberal or conservative populations.
- Friend networks are homophilous but not sealed: the median liberal has ~20% conservative friends and the median conservative ~18% liberal friends (among friends reporting affiliation).
- Under random sharing, liberals would see ~45% cross-cutting content and conservatives ~40%; in practice, liberals' friends share 24% cross-cutting hard news and conservatives' friends share 35%.
- Algorithmic ranking modestly reduces cross-cutting exposure relative to what friends share — a 5% reduction for conservatives and 8% for liberals.
- Individual click behavior reduces cross-cutting consumption more strongly — a 17% reduction for conservatives and 6% for liberals — even after controlling for News Feed position.
- The composition of a user's friend network is the single largest factor shaping the ideological mix of news encountered.
- Users click on only about 7% of available hard-content links, leaving considerable headroom for greater cross-ideological consumption.

## Connections

This paper is a touchstone in the empirical debate over algorithmic curation and echo chambers, and it anchors a lineage of large-scale platform studies of exposure, including [[Gonzalez-Bailon2023-uy]], [[Guess2021-ym]], and [[Nyhan2023-gb]]. It connects to work on partisan selective exposure and ideological asymmetry such as [[Barbera2015-fw]], [[Barbera2015-je]], [[Osmundsen2021-et]], and [[Iyengar2019-jj]], as well as [[Messing2014-jc]] on social endorsement and news selection. It also informs structural accounts of polarized media systems like [[Benkler2018-lw]] and [[Del-Vicario2016-uj]].
