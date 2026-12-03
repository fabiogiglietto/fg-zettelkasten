---
title: "Recommender system in X inadvertently profiles ideological positions of users"
aliases: ["Recommender system in X inadvertently profiles ideological positions of users"]
authors: ["Paul Bouchaud", "Pedro Ramaciotti"]
year: 2026
doi: 
bibtex_key: Bouchaud2026-lr
topics: [platform-governance-and-data-access, social-media-platform-dynamics]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2602.02624v2
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bouchaud2026-lr.mp3
pdf_available: true
discovery_date: 2026-03-18T06:36:45.219988Z
---

# Recommender system in X inadvertently profiles ideological positions of users

> Bouchaud, P., & Ramaciotti, P. (2026). Recommender system in X inadvertently profiles ideological positions of users. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2602.02624v2)

## Summary

This paper asks whether a deployed, large-scale social media recommender covertly learns and uses the political orientation of ordinary users. Using a year-long data donation program on X (formerly Twitter) in France, the authors collected over 2.5 million "Who to Follow" (WTF) friend recommendations shown to 682 compliant volunteers, then reconstructed an approximation of X's 256-dimensional embedding space from publicly documented architecture (a TransE-based Heterogeneous Information Network embedding) (PDF p. 1, p. 10). Applying Canonical Correlation Analysis (CCA) to the inferred embedding, they find a spatial direction that orders users almost exactly by their Left–Right ideological position (Pearson ρ = 0.887), a correlation not explained by age, gender, or other socio-demographic attributes (PDF p. 1, p. 5). They argue this amounts to inadvertent political profiling that blurs the legal line between active and passive profiling under data-privacy regimes, and they propose and test a constrained recommendation method that strips linearly-encoded ideology while preserving relevance (PDF p. 8).

## Key Contributions

- First quantifiable empirical measurement of inadvertent political profiling by a real-world recommender serving hundreds of millions of users, at the level of individual regular users rather than only content (PDF p. 8).
- A validated method to reconstruct an approximation of X's recommender embedding space from public architecture knowledge and donated recommendation traces (PDF p. 3, p. 10).
- A concrete real-world instance supporting the linear representation hypothesis in a deployed large-scale AI system (PDF p. 8).
- A constrained ("protected") recommendation method that iteratively removes linearly-encoded ideological information as a potential privacy-compliance tool preserving relevance (PDF p. 6, p. 8).
- An articulation of legal implications for data-privacy regulation (GDPR, LGPD, PIPA, nFADP, DSA) that blurs active vs. passive profiling (PDF p. 9).

## Methods

A browser plug-in installed by volunteers in France unobtrusively relayed WTF recommendations; between January 2023 and May 2024 the authors collected 2,549,008 recommendations seen by 682 fully compliant volunteers, retaining accounts recommended to two or more volunteers to form a study population E of 26,509 users, with follower networks, profiles and posts gathered via X's API (PDF p. 3, p. 10). User positions in a 256-dimensional embedding were inferred by casting X's documented TransE/HIN design as a constrained optimization problem, minimizing a convex combination of WTF and Follow losses (weight α tuned to 62.6% on a 10% holdout) solved via gradient descent, with negative edges sampled from non-recommended second-order friends at a 3:1 ratio (PDF p. 10, p. 11, p. 12). Political positions came from an existing dataset scaling X users on Left–Right and anti-elite dimensions via ideology scaling of follower networks calibrated with Chapel Hill Expert Survey data; age and gender were inferred with the M3 model and topical interests with the cardiffnlp tweet-topic classifier on users' last 200 posts (PDF p. 4, p. 13, p. 14). CCA identified embedding directions maximally correlated with each attribute, with significance assessed by permutation tests (PDF p. 5, p. 15).

## Findings

- The CCA direction for Left–Right leaning achieved Pearson ρ = 0.887, the highest of all attributes, followed by anti-elite rhetoric (0.863) and interest in news (0.848) (PDF p. 5).
- The inferred embedding predicted held-out WTF recommendations with AUC-ROC 0.700, far above three below-chance baselines (0.467, 0.425, 0.423), with Precision@1 = 0.725 and Precision@3 = 0.691 against pools of 100 random non-recommended second-order friends (PDF p. 3).
- Attribute directions are largely orthogonal; only age and interest in news show statistically significant cosine-similarity alignment (PDF p. 5, p. 6).
- Left–Right leaning in the embedding does not strongly correlate with machine representations of age (ρ = 0.172) or gender (ρ = −0.275) (PDF p. 6).
- The direction correctly orders followers of ideologically distinct French parties: La France Insoumise (Left) left, Renaissance (center) middle, Rassemblement National (Right) right, all p < 0.0001 (PDF p. 5).
- Removing linearly-encoded ideology increased ideological diversity of recommendations (Cohen's d = 0.477) while preserving topic distributions (cosine similarity 0.948) and interest in news (PDF p. 8).

## Limitations

- Exposure data came exclusively from browser feeds, not X's mobile app, potentially missing some recommendations; robustness experiments suggest limited effects (PDF p. 8).
- Embedding reconstruction is largely informed by follower-network structure and does not incorporate all input signals (e.g., likes and shares) X's recommender uses (PDF p. 8).
- Post-ranking heuristics in X's pipeline (diversification, moderation, content balancing) could not be included (PDF p. 8).
- Volunteers were self-selected and skewed toward Left-leaning males over 35, though robustness checks assessed demographic skew (PDF p. 13).
- The analysis considers only linear encoding of attributes; more complex nonlinear geometries might be more explicative (PDF p. 6).

## Connections

This paper sits at the intersection of platform-governance/data-access research and work on recommender-system influence, complementing studies of algorithmic exposure and feed effects such as [[Bakshy2015-rn]], [[Guess2023-ai]], and [[Guess2023-ur]] by shifting focus from recommended items' diversity to how the system internally represents users' politics. It shares infrastructural and methodological ground with other data-donation and platform-reconstruction efforts by the same lead author, notably [[Bouchaud2026-np]]. Its concerns with algorithmic profiling and platform opacity also connect to critical accounts of recommender logics and platform power such as [[Bucher2017-qh]] and [[van-Dijck2018-up]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bouchaud2026-lr.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-xs-political-algorithm-profiling/id1866587707?i=1000755979538)
