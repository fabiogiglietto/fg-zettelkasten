---
title: "Untangling the furball: A practice mapping approach to the analysis of multimodal interactions in social networks"
aliases: ["Untangling the furball: A practice mapping approach to the analysis of multimodal interactions in social networks"]
authors: ["Axel Bruns", "Kateryna Kasianenko", "Vish Padinjaredath Suresh", "Ehsan Dehghan", "Laura Vodden"]
year: 2025
doi: 10.1177/20563051251331748
bibtex_key: Bruns2025-fz
topics: [computational-methods-for-social-media-research, computational-network-structure-analysis]
citation_count: 7
open_access: false
source_url: https://doi.org/10.1177/20563051251331748
podcast_url: 
pdf_available: true
discovery_date: 2025-04-15T00:00:00Z
---

# Untangling the furball: A practice mapping approach to the analysis of multimodal interactions in social networks

> Bruns, A., Kasianenko, K., Suresh, V. P., Dehghan, E., & Vodden, L. (2025). Untangling the furball: A practice mapping approach to the analysis of multimodal interactions in social networks. *Social Media + Society*, *11*, 20563051251331748. https://doi.org/10.1177/20563051251331748
>
> [View paper](https://doi.org/10.1177/20563051251331748)

## Summary

This article introduces **practice mapping**, an analytical framework for social media data that moves beyond conventional social network analysis and its tendency to collapse complex, multimodal, directional interactions into an uninterpretable "furball" graph. Rather than mapping connections directly between accounts, practice mapping treats the sum of each account's actions and interactions as a *practice vector*, computes pairwise similarities between these vectors (typically via cosine similarity), and analyses the resulting undirected similarity network to reveal clusters of accounts that share common communicative practices (PDF p. 3). The authors ground the approach in practice theory (Schatzki, Couldry, Bourdieu) and the concept of communities of practice (Lave & Wenger), positioning it as a scalable, mixed-methods bridge between qualitative practice research and large-scale computational network analysis (PDF p. 15). They demonstrate it on Twitter data from the Australian "Robodebt" debate, where a conventional network produced only a furball but practice mapping revealed four distinct, temporally differentiated clusters.

## Key Contributions

- Introduces practice mapping as a framework that overcomes conventional network analysis's loss of multimodality, directionality, and binary cluster membership (PDF p. 2–3).
- Treats interaction and activity data as input to an intermediary vector embedding stage rather than as a direct network representation (PDF p. 5).
- Provides a concrete workflow — vector construction, normalization, cosine similarity computation, filtering, and network analysis — including sample Google BigQuery SQL in an appendix (PDF p. 8).
- Shows how account-level attributes (hashtags, URLs, images, topics, profile data, external information) can be combined into weighted multi-feature practice vectors (PDF p. 13).
- Generalizes the method beyond Twitter to Mastodon, Reddit, and Facebook, and to collective spaces such as pages, groups, and subreddits (PDF p. 14).
- Bridges practice theory with computational analysis, enabling identification and interpretation of communities of practice at scale (PDF p. 15).

## Methods

Each account's actions and interactions are represented as multi-dimensional practice vectors, treating each combination of account and interaction type as a unique dimension (PDF p. 6). Pairwise similarity between vectors is computed using cosine similarity, which measures the angle between vectors and is robust to differences in vector length (PDF p. 6). Vectors are normalized by dividing each dimension by its sum to remove the influence of differing activity volumes (PDF p. 7). Low-activity accounts are filtered out and a minimum cosine-similarity threshold is applied — the authors suggest the cosine of 45° (~0.707) as a principled midpoint cutoff, though they used 0.6 in the demonstration (PDF p. 7–8). The approach was applied to a Twitter dataset of #robodebt retweets and @mentions (late 2016 to mid-2023), including only accounts with at least 100 combined interactions, visualized with Force Atlas 2 and clustered with the Louvain algorithm in Gephi. Weighted degree within each cluster identifies archetypal (most representative) accounts, and the E-I Index (Krackhardt & Stern) assesses whether clusters constitute genuine communities with internal mutual awareness (PDF p. 11).

## Findings

- The conventional network visualization of #robodebt produced an amorphous furball because there were no distinct internal structures in the interaction data (PDF p. 8).
- Practice mapping of the same data revealed considerably more defined clusters than the conventional interaction map (PDF p. 8).
- Four practice clusters emerged, distinct not only in interaction practices but also in when they were prominent over the six-year period (PDF p. 9–10).
- Cluster A (early activists) showed a strong inward communicative focus, with E-I Index values near −0.5, suggesting a genuine online community (PDF p. 11).
- Later clusters (C and D) were progressively more outward-focussed, scoring E-I Index values near or above +0.5 (PDF p. 11).
- The most central accounts in a cluster are the most representative of its practices, not necessarily the most prominent or influential participants; influential targets emerge only at the interpretation stage (PDF p. 10).

## Limitations

- Determining whether practice clusters are genuine communities (with shared beliefs and self-identification) typically requires further data such as interviews or ethnographic work (PDF p. 11).
- The Robodebt demonstration relies solely on @mention and retweet data without other attributes and is presented as preliminary rather than complete (PDF p. 10).
- Combining incoming and outgoing interaction practices into a single vector may water down clear distinctions if the practices do not overlap (PDF p. 13).
- There is no universal solution for selecting activity thresholds or similarity cutoff values; these depend on the dataset (PDF p. 7).
- Pairwise comparison is computationally demanding, growing at roughly n²/2, though filtering, sparse matrices, or dimensionality reduction can mitigate this (PDF p. 7).
- The furball-to-structure transformation in the Robodebt case is acknowledged as an extreme, if not uncommon, case (PDF p. 8).

## Connections

This paper is a methodological contribution to [[computational-network-structure-analysis]] and distinguishes practice mapping from interaction-centric approaches such as node2vec, issue mapping, and controversy mapping. Its interest in detecting coordinated behaviour — it suggests applying CooRNet or the Coordination Network Toolkit to practice clusters — connects it to the broader coordinated-link-sharing and influence-operations literature represented by [[Giglietto2020-...]] style work, including [[Giglietto2022-b30e8b4e]], [[Giglietto2023-fa71a001]], and [[Giglietto2024-cbeb3f70]]. As an author-driven reconception of network analysis, it also sits alongside other methodological work by the same group, such as [[Bruns2026-pn]] and [[Bruns2019-nr]].
