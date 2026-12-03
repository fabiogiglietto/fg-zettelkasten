---
title: "Multimodal coordinated online behavior: Trade-offs and strategies"
aliases: ["Multimodal coordinated online behavior: Trade-offs and strategies"]
authors: ["Lorenzo Mannocci", "Stefano Cresci", "Matteo Magnani", "Anna Monreale", "Maurizio Tesconi"]
year: 2025
doi: 
bibtex_key: Mannocci2025-ig
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2507.12108v3
podcast_url: 
pdf_available: true
discovery_date: 2025-07-15T00:00:00Z
---

# Multimodal coordinated online behavior: Trade-offs and strategies

> Mannocci, L., Cresci, S., Magnani, M., Monreale, A., & Tesconi, M. (2025). Multimodal coordinated online behavior: Trade-offs and strategies. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2507.12108v3)

## Summary

This paper tackles a practical question at the heart of coordinated-behavior detection: when users coordinate through multiple kinds of co-actions — retweets, replies, mentions, hashtags, URL sharing — how should those modalities be combined into a single detection pipeline? The authors argue that coordination is inherently multimodal (PDF p. 2) and that most existing network-science work either analyzes a single co-action, treats modalities independently, or flattens a multiplex network into one layer, losing the interplay between co-action types. They formalize five operationalizations spanning a spectrum of integration and selectivity, and show empirically on a 2019 UK General Election Twitter dataset that modalities carry complementary rather than redundant information, and that multiplex community detection preserves more coordination structure than the widely used flattening strategy (PDF p. 17).

## Key Contributions

- First comparative analysis of ways to operationalize detecting multimodal coordinated behavior, including a method that fully leverages a multiplex coordination network via community detection spanning layers. (PDF p. 4)
- Characterization of a core trade-off: higher multimodal integration enriches the analysis but restricts detection to only the most tightly coordinated actors. (PDF p. 3)
- Analysis of overlap and divergence across individual modalities, showing each can contribute unique or redundant insight. (PDF p. 4)
- Evidence questioning the prevalent union-flattening strategy and advocating for more expressive multiplex methods. (PDF p. 17)

## Methods

The authors formalize five operationalizations ordered by degree of multimodality: monomodal (MONO), independent layers (INDI), union flattening (UNFL), multiplex community detection (MULTI), and intersection flattening (INTFL) (PDF p. 7). They build a multiplex coordination network with five layers — co-retweet, co-reply, co-mention, co-hashtag, and co-URL — representing each user as a TF-IDF-weighted activity vector and computing edge weights via cosine similarity (PDF p. 10). Networks are constructed over 6-hour windows with a 5-hour shift (1-hour overlap), yielding roughly 147 time-window networks that are merged by averaging and summing edge weights (PDF p. 10). Community detection uses Louvain on single-layer and flattened networks and Generalized Louvain on the multiplex network, with resolution γ=1 and coupling ω=0.1 held fixed for fair comparison (PDF p. 11). Approaches are compared through an overlap matrix with harmonic-mean overlap, the Hungarian algorithm for matching, and lost/common/gained labeling, with node centrality distributions compared via the Brunner-Munzel test (PDF p. 8). The analysis uses the Nizzoli et al. 2019 UK General Election Twitter dataset (12 Nov–12 Dec 2019) (PDF p. 9).

## Findings

- Co-retweet and co-mention layers are highly similar, detecting fully overlapping communities and reaching the maximum NMI of 0.38, while co-reply is the most distinct layer. (PDF p. 13)
- Co-retweet shares no communities with co-reply and only one with co-URL, but four with co-hashtag, indicating substantial cross-modal divergence. (PDF p. 14)
- Even where the same communities are detected across modalities, their structural characteristics can differ — notably the URL layer, whose only shared community has low cosine similarity (0.537) with RTW communities. (PDF p. 15)
- Intersection flattening is the strictest operationalization, retaining only edges present in all layers, producing the fewest nodes and communities but very high mean edge weight. (PDF p. 12)
- More communities are lost switching to union flattening than to multiplex detection, despite MULTI being more restrictive — a key limitation of flattening. (PDF p. 17)
- Union flattening tends to discard highly central nodes, while multiplex detection retains the most central and influential nodes found by monomodal approaches. (PDF p. 20)

## Limitations

- The analysis rests on a single dataset, so generalizability is uncertain and conclusions may be case-specific. (PDF p. 21)
- Only five common co-actions are considered, and some operationalizations (e.g., multilayer clique percolation, ABACUS) are left out. (PDF p. 21)
- The coupling parameter ω of Generalized Louvain is fixed rather than systematically explored, to enable fair comparison. (PDF p. 21)
- Temporal dynamics of coordinated behavior are not integrated, identified as future work. (PDF p. 21)

## Connections

This paper sits squarely within the network-science tradition of coordination detection via co-action networks and community discovery, extending it toward multiplex (multilayer) methods. It builds directly on the standard conceptual model for coordinated-behavior detection and uses the same 2019 UK election dataset employed in related coordination work; its methodological lineage and reuse of the multiplex framing connect it most closely to the authors' own related work [[Mannocci2026-kc]] and to the Giglietto group's extensive body of coordinated-sharing studies (e.g., [[Giglietto2024-cbeb3f70]], [[Giglietto2020-9d8acdd7]]). Within this topic cluster it shares concerns about operationalizing coordination detection with works such as [[Luceri2025-tr]], [[Nizzoli2020-cf]], and [[Minici2024-tf]].
