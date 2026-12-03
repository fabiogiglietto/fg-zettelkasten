---
title: "Detecting coordinated activities through temporal, multiplex, and collaborative analysis"
aliases: ["Detecting coordinated activities through temporal, multiplex, and collaborative analysis"]
authors: ["Letizia Iannucci", "Elisa Muratore", "Antonis Matakos", "Mikko Kivelä"]
year: 2025
doi: 
bibtex_key: Iannucci2025-eg
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2512.19677v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Iannucci2025-eg.mp3
pdf_available: true
discovery_date: 2025-12-15T00:00:00Z
---

# Detecting coordinated activities through temporal, multiplex, and collaborative analysis

> Iannucci, L., Muratore, E., Matakos, A., & Kivelä, M. (2025). Detecting coordinated activities through temporal, multiplex, and collaborative analysis. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2512.19677v1)

## Summary

This paper proposes a framework for detecting coordinated inauthentic behavior that jointly models the temporal dynamics and the multiple interaction modalities of online coordination. The core argument is that influence campaigns are collaborative work whose members do not stand out when analyzed in isolation, but betray themselves through group-level consistency across time and across action types. The authors combine a multiplex network representation — one layer per action type (hashtags, mentions, retweets, URLs) — with a time-aware extension of Newman's node-normalized collaboration model that weights co-actions by an exponential decay temporal kernel. Validated on synthetic simulations and benchmarked against state-of-the-art methods on 26 labeled information-operation datasets, the time-aware multiplex model best isolates coordinating groups without requiring prior knowledge of which modality or time scale carries the signal (PDF p. 1).

## Key Contributions

- A time-aware collaboration model extending Newman's node-normalized model with an exponential decay temporal kernel, so that the weight of a co-action reflects both frequency and temporal proximity (PDF p. 4).
- A multiplex representation that keeps each coordination modality as a separate layer, each with its own temporal decay parameter β_a, rather than aggregating signals into a single network (PDF p. 6).
- A custom weighted precision (WP) metric that assigns zero to singleton clusters and rewards large, precise clusters, aligning evaluation with the practical goal of guiding an analyst to genuinely coordinated groups (PDF p. 6).
- Extensive benchmarking against numerous unsupervised methods on 26 labeled datasets, with public code.

## Methods

- Coordination is encoded as a user-to-user multiplex network where each action type (hashtag, mention, retweet, URL) forms a layer; edge weights sum, over shared content and over time differences, an exponentially decayed node-normalized term e^(−β_a Δt)/(n_k − 1) (PDF p. 5).
- Time differences are computed as the lag between a user's action and the first subsequent matching action by another user, taken symmetrically from both users' perspectives (PDF p. 4).
- The decay parameter β_a for each layer is selected by sweeping β values (0 to 10, step 0.01) and choosing the one that maximizes the modularity of the resulting layer-specific Leiden partition (PDF p. 5, p. 12).
- Clusters of coordinating accounts are extracted with the Leiden algorithm optimizing multislice weighted modularity (PDF p. 6).
- Evaluation uses three synthetic simulations of distinct temporal patterns (synchronous bursts, alternating bursts, alternating active/silent accounts) and benchmarking against co-hashtag-sequence, co-retweet, Ratcliff-Obershelp text similarity, synchronized-action (Magelinski/Ng–Carley), AMDN-HAGE, and BLOC methods (PDF p. 7).
- Performance is measured with F1*, precision*, recall*, homogeneity, NMI, and the custom weighted precision (PDF p. 6).

## Findings

- On synthetic data the time-aware model scored a perfect 1.00 on F1*, homogeneity, and weighted precision, except for the monoplex version of Simulation 3, where alternating users split into two clusters — an issue resolved once multiple layers are combined (PDF p. 7).
- Single-modality methods show high variability and fail when the relevant modality is inactive; co-retweet methods, for example, failed to detect coordination in Iran campaigns (PDF p. 7).
- The multiplex model achieves high precision and homogeneity while also excelling on weighted precision, unlike methods that reach high precision only by finding trivial singleton clusters (PDF p. 8).
- The time-aware multiplex model with four layers ranks best under weighted precision (average rank 3.12) and second-best overall across all metrics on the 26 datasets (PDF p. 9).
- It achieves NMI scores comparable to the best monoplex approaches without needing prior knowledge of which modality carries the coordination signal, making it suited to early detection (PDF p. 9, p. 10).

## Limitations

- Extracted clusters carry no content characterization, so a human analyst is still needed to distinguish malicious coordination from benign or grassroots coordination (PDF p. 10).
- Reliance on modularity-based community detection brings known shortcomings, including resolution-parameter and inter-layer coupling choices and the risk of spurious communities in sparse networks (PDF p. 10).
- Modularity methods always partition all nodes, so even genuine accounts with low or chance coordination are assigned to some community (PDF p. 10).
- The model depends on an optimal β_a, currently chosen by modularity maximization rather than learned from data; future work could learn β_a or use a non-constant, time-varying rate (PDF p. 10).
- Dataset availability biases evaluation: datasets often focus on one modality or over-represent one platform, skewing results toward observable signals such as retweets (PDF p. 10).

## Connections

This paper builds directly on the latent-coordination-network and multimodal/multiplex detection tradition, and is most closely related to work by the same authors ([[Iannucci2026-my]]) and to the multimodal coordinated-behavior analyses of [[Mannocci2025-ig]] and [[Mannocci2026-kc]]. It positions itself against single-modality and fixed-time-window approaches that recur across the coordinated-inauthentic-behavior literature, including the link-sharing and coordinated-behavior frameworks studied in [[Giglietto2020-9d8acdd7]] and [[Nizzoli2020-cf]], and shares the "information operations as collaborative work" framing associated with Starbird and colleagues ([[Starbird2019-qv]]). Its graph-based, unsupervised stance contrasts with the graph-foundation-model direction represented by [[Luceri2025-tr]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Iannucci2025-eg.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-detecting-coordinated-activities/id1866587707?i=1000743818634)
