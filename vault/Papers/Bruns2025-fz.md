---
title: "Untangling the furball: A practice mapping approach to the analysis of multimodal interactions in social networks"
aliases: ["Untangling the furball: A practice mapping approach to the analysis of multimodal interactions in social networks"]
authors: ["Axel Bruns", "Kateryna Kasianenko", "Vish Padinjaredath Suresh", "Ehsan Dehghan", "Laura Vodden"]
year: 2025
doi: 10.1177/20563051251331748
bibtex_key: Bruns2025-fz
topics: [computational-network-structure-analysis, computational-methods-digital-trace-research]
citation_count: 8
open_access: false
source_url: https://doi.org/10.1177/20563051251331748
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bruns2025-fz.mp3
pdf_available: true
discovery_date: 2025-04-15T00:00:00Z
---

# Untangling the furball: A practice mapping approach to the analysis of multimodal interactions in social networks

> Bruns, A., Kasianenko, K., Suresh, V. P., Dehghan, E., & Vodden, L. (2025). Untangling the furball: A practice mapping approach to the analysis of multimodal interactions in social networks. *Social Media + Society*, *11*, 20563051251331748. https://doi.org/10.1177/20563051251331748
>
> [View paper](https://doi.org/10.1177/20563051251331748)

## Summary

This paper introduces **practice mapping**, an analytical framework for social media data that moves beyond conventional social network analysis and its tendency to produce uninterpretable "furball" graphs. Rather than directly mapping connections between accounts, the approach treats each account's sum of actions and interactions as a *practice vector*, computes pairwise similarities (typically via cosine similarity), and analyzes the resulting undirected similarity network to reveal clusters of accounts that behave similarly (p. 3). The authors ground the method in practice theory and the concept of communities of practice, reconceiving network analysis as the mapping of communicative practices rather than direct links. They demonstrate it on Twitter data from the Australian "Robodebt" debate, where conventional analysis yielded an amorphous furball but practice mapping revealed four distinct, temporally differentiated clusters.

## Key Contributions

- Introduces practice mapping as a novel framework that overcomes limitations of conventional network analysis, including loss of multimodality, directionality, and binary cluster membership.
- Provides a concrete workflow — vector construction, normalization, cosine similarity, filtering, and network analysis — including sample BigQuery SQL in an appendix.
- Shows how account-level attributes (hashtags, URLs, images, topics, profile data) can be combined into multi-feature practice vectors with optional weighting.
- Demonstrates that the approach generalizes beyond Twitter to Mastodon, Reddit, and Facebook, and to collective spaces such as pages, groups, and subreddits.
- Bridges practice theory from sociology and media studies with large-scale computational network analysis, enabling identification of communities of practice at scale.

## Methods

Each account's actions and interactions are represented as multi-dimensional practice vectors, where each combination of account and interaction type is a unique dimension (p. 6). Pairwise similarity is computed using cosine similarity, which measures the angle between vectors and is robust to differences in vector length (p. 6). Vectors are normalized by dividing each dimension by its sum, removing the influence of differing activity volumes across accounts (p. 7). Low-activity accounts are filtered out and a minimum similarity threshold (e.g. cosine of 45°, ≈0.707) is applied before analyzing the similarity network (p. 7). The method was applied to a #robodebt dataset of retweets and @mentions from late 2016 to mid-2023, including only accounts with at least 100 combined interactions, visualized with Force Atlas 2 and clustered with the Louvain algorithm in Gephi. Weighted degree within each cluster identifies archetypal accounts, and the E-I Index assesses whether clusters constitute genuine communities (p. 11).

## Findings

- Conventional network visualization of the #robodebt data produced an amorphous furball, lacking distinct internal structures (p. 8).
- The practice map of the same data revealed considerably more defined clusters than the conventional interaction map (p. 8).
- Four practice clusters emerged that were distinct both in interaction practices and in *when* they were prominent across the six-year period (p. 10).
- Cluster A (early activists) showed a strong inward communicative focus, with E-I Index values near −0.5, suggesting a genuine online community (p. 11).
- Later clusters (C and D) were progressively more outward-focussed, scoring E-I Index values near or above +0.5 (p. 11).
- The most central accounts in a cluster are the most *representative* of its practices, not necessarily the most prominent or influential participants (p. 10).

## Limitations

- Determining whether practice clusters are genuine communities (shared beliefs, self-identification) typically requires further data such as interviews or ethnographic work.
- The Robodebt demonstration uses only @mention and retweet data, without other available attributes, and is presented as preliminary.
- Combining incoming and outgoing practices into a single vector may dilute distinctions when practices do not overlap.
- There is no universal rule for selecting activity thresholds or similarity cutoffs; these depend on the dataset.
- Pairwise comparison is computationally demanding (roughly n²/2), though mitigable via filtering, sparse matrices, or dimensionality reduction.
- The dramatic furball-to-structure transformation in the Robodebt case is acknowledged as an extreme, if not uncommon, example.

## Connections

This paper advances the methodological toolkit for mapping online interaction structures, sitting alongside other computational approaches to community and structure detection such as [[Dehghan2026-sy]] and [[Bruns2026-pn]]. Its critique of embedding-based and interaction-network methods positions it in dialogue with work on polarization and community structure like [[Barbera2015-je]] and [[Del-Vicario2016-uj]], while its practice-vector framing offers an alternative to the node2vec-style and issue-mapping approaches it explicitly distinguishes itself from.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bruns2025-fz.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
