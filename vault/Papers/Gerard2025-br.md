---
title: "Bridging the narrative divide: Cross-platform discourse networks in fragmented ecosystems"
aliases: ["Bridging the narrative divide: Cross-platform discourse networks in fragmented ecosystems"]
authors: ["Patrick Gerard", "Hans W. A. Hanley", "Luca Luceri", "Emilio Ferrara"]
year: 2025
doi: 10.1609/icwsm.v20i1.42670
bibtex_key: Gerard2025-br
topics: [coordinated-inauthentic-behavior, computational-network-structure-analysis]
citation_count: 0
open_access: true
source_url: https://doi.org/10.1609/icwsm.v20i1.42670
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Gerard2025-br.mp3
pdf_available: true
discovery_date: 2025-05-15T00:00:00Z
---

# Bridging the narrative divide: Cross-platform discourse networks in fragmented ecosystems

> Gerard, P., Hanley, H. W. A., Luceri, L., & Ferrara, E. (2025). Bridging the narrative divide: Cross-platform discourse networks in fragmented ecosystems. *Proceedings of the International AAAI Conference on Web and Social Media, 20(1), 851-873, 2026*. https://doi.org/10.1609/icwsm.v20i1.42670
>
> [View paper](https://doi.org/10.1609/icwsm.v20i1.42670)

## Summary

This paper introduces CANE (Cluster Affiliation Network Embedding), a platform-agnostic framework for reconstructing user-user social graphs from shared participation in latent discourse narratives rather than platform-specific interaction signals such as reposts, mentions, or follower ties (PDF p. 1). Motivated by the post-API fragmentation of political discourse across ideologically distinct platforms, the authors model users as distributions over latent narratives, linking them through shared participation in semantic clusters of ideas (PDF p. 1). Applied to Truth Social and X during the 2024 U.S. Presidential election, the framework reveals that narrative migration between the platforms was structured, directional, and driven by a tiny set of "bridge users" — just 0.33% of users and 2.14% of posts — who served as the first cross-platform carriers for nearly 70% of migrating narratives (PDF p. 2). The authors frame these bridge users through classic network theories of weak ties, boundary spanners, and brokerage.

## Key Contributions

- A content-driven, platform-agnostic, unsupervised framework (static **CANE** and temporal **t-CANE**) for constructing discourse networks robust to missing behavioral metadata (PDF p. 3).
- A new benchmark task for **cross-platform engagement prediction** that tests whether graph structure captures behavioral alignment across ecosystems (PDF p. 6).
- Empirical evidence that cross-platform narrative diffusion during the 2024 U.S. election is structured, directional, and driven by a small set of structurally embedded bridge users (PDF p. 2).
- A connection between the empirical bridge-user findings and sociological theories of weak ties, boundary spanners, and brokerage (PDF p. 9).

## Methods

CANE embeds posts with MPNet into 768-dimensional vectors, clusters them into latent narratives using DP-Means (chosen for linear-time efficiency and a single interpretable distance threshold λ), and connects users via TF-IDF-weighted cluster-affiliation cosine similarity, with FAISS-HNSW for scalable nearest-neighbor edge construction (PDF p. 3–4). The temporal extension t-CANE applies a Hawkes-process-inspired memory update rule (parameters α, β) that reinforces repeated alignment across timesteps while decaying lapsed connections (PDF p. 4). The framework is evaluated on three tasks — information operation detection, ideological stance prediction, and the new cross-platform engagement prediction benchmark — holding the downstream model fixed to isolate graph quality (PDF p. 4). IO detection uses labeled China and Iran state-backed campaigns with node2vec embeddings and a random forest classifier (PDF p. 5). Narrative migration between Truth Social and X is characterized using DP-Means clustering of multilingual MPNet embeddings, Transfer Entropy for directional flow with permutation tests, Louvain community detection, and Shannon entropy to identify high-overlap bridge zones (PDF p. 7).

## Findings

- t-CANE achieved the highest IO detection performance, reaching 0.90 Macro-F1 and 0.94 AUC on the Iran dataset, with strong results on the China dataset (PDF p. 5).
- The method reaches near-optimal performance (95% of peak AUC) with just 5–10% of training data, while semantic-similarity baselines plateau at lower performance (PDF p. 5).
- On cross-platform engagement prediction, t-CANE reached 0.35 Macro-F1 and 0.94 AUC, more than tripling the best baseline's accuracy (PDF p. 6).
- 1,552 narratives exhibited simple migration and 238 showed statistically significant directional migration between platforms (PDF p. 7).
- Truth Social, despite accounting for only ~1.7% of post volume across migrating narratives, served as origin for 18.9% of them — over eleven times more likely than chance — functioning as an incubator and upstream source (PDF p. 7).
- Truth Social-seeded narratives contained significantly more fear-laden language than X-originating ones, with a +0.22 log-odds ratio and 22.5% relative increase (PDF p. 7).
- A single high-entropy bridge community (entropy 0.72) of 2,864 users served as first cross-platform carriers for 68% of simple and 69% of significant migrating narratives (PDF p. 8).
- Bridge users' activity metrics sat near the global median, indicating their influence stems from structural position, not volume or popularity (PDF p. 8).
- Narratives with early bridge-user participation received significantly more engagement, with large effect sizes for likes (0.60) and reposts (0.46), robust even among low-virality narratives (PDF p. 8).
- The discourse method identified 67.7% of cross-platform narrative introductions using only 0.33% of users, over 21× more efficient than the best baseline Fused Graph (PDF p. 21).

## Limitations

- Analysis is limited to two platforms (X and Truth Social) and does not capture the full broader information ecosystem (PDF p. 9).
- Semantic clustering may miss subtle variations or near-synonymous discursive drift (PDF p. 9).
- Observational data cannot definitively establish intentional coordination among bridge users (PDF p. 9).
- The temporal extension is slightly less computationally efficient than the k-NN Embedding Graph baseline (PDF p. 14).

## Connections

This work sits squarely in the cross-platform coordinated-behavior and information-operations literature alongside [[Minici2024-tf]], which this paper repeatedly cites on coordinated cross-platform operations in the 2024 U.S. election, and [[Nizzoli2020-cf]] on coordinated behavior detection. It extends the tradition of structural and semantic network analysis for IO detection represented by [[Luceri2025-tr]] and [[Starbird2019-qv]], and its discourse-centered, platform-agnostic graph construction speaks directly to computational network-structure analyses such as [[Keller2019-nk]]. Other papers in these topic lists do not appear to share a direct intellectual lineage with this framework.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Gerard2025-br.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-bridging-the-narrative-divide/id1866587707?i=1000743818440)
