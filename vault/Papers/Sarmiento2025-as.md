---
title: "Unsupervised framing analysis for social media discourse in polarizing events"
aliases: ["Unsupervised framing analysis for social media discourse in polarizing events"]
authors: ["Hernan Sarmiento", "Ricardo Córdova", "Jorge Ortiz", "Felipe Bravo-Marquez", "Marcelo Santos", "Sebastián Valenzuela"]
year: 2025
doi: 10.1145/3711912
bibtex_key: Sarmiento2025-as
topics: [political-polarization-and-partisanship, computational-methods-for-social-media-research]
citation_count: 3
open_access: false
source_url: https://doi.org/10.1145/3711912
podcast_url: 
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Unsupervised framing analysis for social media discourse in polarizing events

> Sarmiento, H., Córdova, R., Ortiz, J., Bravo-Marquez, F., Santos, M., & Valenzuela, S. (2025). Unsupervised framing analysis for social media discourse in polarizing events. *ACM Transactions on the Web*, 3711912. https://doi.org/10.1145/3711912
>
> [View paper](https://doi.org/10.1145/3711912)

## Summary

This paper proposes an unsupervised, cross-platform methodology for identifying and characterizing *frames* in polarized online discourse, integrating community detection, topic modeling, and NLP. Drawing on communication-science conceptions of framing (notably Entman) and the Network-Activated Frames (NAF) approach — which treats framing as a community-driven, locally homogeneous process — the authors operationalize frames as multi-word expressions (collocations) that are salient within topic models across distinct user communities (PDF p. 3). The method is validated on the highly polarized 2021 Chilean presidential run-off between Gabriel Boric (left) and José Antonio Kast (right), using data from X and WhatsApp, which differ in whether community engagement is implicit or explicit. The central methodological payoff is two novel evaluation metrics — *homogeneity* and *relevancy* — designed to assess the semantic diversity and significance of candidate frames, and to overcome the limits of supervised, seed-dependent, single-platform approaches for rapidly evolving discourse (PDF p. 8).

## Key Contributions

- A generalizable unsupervised framework for identifying and characterizing frames across multiple platforms, combining machine learning, network analysis, and NLP.
- Two novel metrics — **homogeneity** (semantic diversity via word2vec cosine similarity) and **relevancy** (overlap with a manually labeled ground truth) — for rigorously evaluating frame candidates (PDF p. 3).
- Representation of frames as multi-word expressions / collocations rather than isolated words, grounded in the NAF framework (PDF p. 5).
- Two frame-identification algorithms: a probabilistic-based approach and a rank-based approach (PDF p. 13).
- An empirical case study across X and WhatsApp that accounts for platform-specific engagement types (implicit vs. explicit community membership).

## Methods

Users are partitioned into non-overlapping communities — implicitly via interaction-graph community detection on X, or explicitly via group membership on WhatsApp (PDF p. 11). Documents (single messages or a user's concatenated content) are modeled with three topic algorithms — HDP, LDA, and NMF — tuned over 2–50 topics to maximize coherence (PDF p. 15). Frames are then extracted either by inter-topic/inter-community probabilities (probabilistic-based) or by topic rankings (rank-based) (PDF p. 13). Homogeneity is computed from cosine similarity of frame-candidate vectors in a trained word2vec model; relevancy is computed against a manually labeled ground-truth set built by five annotators labeling the top 30 collocations of each topic model, yielding a Fleiss' kappa of 0.4879 (PDF p. 16-17). X data (6.2M messages) was collected via the platform API using candidate mentions and election hashtags, with communities derived from the retweet network using the Stochastic Block Model; WhatsApp data was gathered via a snowball approach from seed political groups (PDF p. 18-19).

## Findings

- On X, SBM identified two user clusters of 26,438 and 22,858 users; the WhatsApp dataset comprised 705,413 messages from 28,048 users across 492 groups, with pro-Boric groups outnumbering pro-Kast by roughly six to one (PDF p. 19-21).
- NMF achieved the best coherence scores on both platforms but tended to produce the worst homogeneity values — coherence alone is thus insufficient for topic-model selection (PDF p. 22, 36).
- For X, representing documents as single messages with HDP generally performed best; for WhatsApp, aggregating messages by user with HDP and the probabilistic-based approach maximized results (PDF p. 24, 26).
- On X, frames with the highest probabilities (e.g., *chile*, *boric*) also had the highest cross-community cosine similarity, while less probable frames (e.g., *presidente*) were more semantically divergent (PDF p. 27).
- Static word embeddings struggled to discriminate between different senses of candidate-name frames, producing unexpected sentiment polarities (PDF p. 31).
- WhatsApp content appeared more fragmented across communities than X, indicated by a much larger standard deviation in frame cosine similarity (0.234 vs. 0.085) (PDF p. 36).

## Limitations

- Frames are restricted to multi-word textual expressions, excluding images, audio, or video.
- Communities are assumed to be non-overlapping and non-hierarchical.
- The method is designed for polarized settings and may overlook frames highly salient in only one community.
- Ties in collocation rankings or probabilities are not resolved, causing potential ambiguity.
- Static word embeddings suffer from meaning conflation for polysemous words.
- The approach does not model how frames evolve over time within communities.

## Connections

This paper sits at the intersection of political-polarization research and computational methods for social-media analysis, advancing beyond echo-chamber and filter-bubble accounts (e.g. [[Flaxman2016-lm]], [[Del-Vicario2016-uj]], [[Bakshy2015-rn]]) toward a framing-based, community-driven account of polarization. Its reliance on retweet-network community detection to recover partisan clusters connects it methodologically to work on partisan structure and homophily in social networks such as [[Barbera2015-fw]] and [[Barbera2015-je]]. None of the other listed papers directly address unsupervised framing via topic-model collocations, so this contribution is largely methodologically distinct within the set.
