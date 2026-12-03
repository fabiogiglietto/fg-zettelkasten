---
title: "Optimal and heuristic strategies for evaluating the influence of coordinated behavior in information cascades and retweet networks"
aliases: ["Optimal and heuristic strategies for evaluating the influence of coordinated behavior in information cascades and retweet networks"]
authors: ["Niccolò Di Marco", "Matteo Cinelli", "Shinichi Nakano", "Andrea Frosini"]
year: 2026
doi: 
bibtex_key: Di_Marco2026-xu
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2609.24398v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Di_Marco2026-xu.mp3
pdf_available: true
discovery_date: 2026-09-27T15:41:52.990035Z
---

# Optimal and heuristic strategies for evaluating the influence of coordinated behavior in information cascades and retweet networks

> Marco, N. D., Cinelli, M., Nakano, S., & Frosini, A. (2026). Optimal and heuristic strategies for evaluating the influence of coordinated behavior in information cascades and retweet networks. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2609.24398v1)

## Summary

This paper tackles an under-studied question in the literature on Coordinated Inauthentic Behavior (CIB): once coordinated accounts have been detected, how much do they actually influence information diffusion? (PDF p. 2) The authors argue that research has concentrated on detection while neglecting impact, and they propose two complementary post-hoc evaluation frameworks. The first treats a diffusion cascade as a directed tree and formulates a Constrained Influence Maximization Problem (CIMP), solved optimally by a polynomial-time dynamic programming algorithm that yields an upper bound on achievable influence. The second, motivated by the scarcity of true cascade data, estimates influence directly on retweet networks using the independent cascade model, benchmarking the observed positions of coordinated accounts against k-shell and random baselines. Applied to 2019 UK General Election Twitter/X data and to a set of verified state-backed information operations, the frameworks find limited CIB influence in the UK cascades but substantial, country-heterogeneous influence across state-backed campaigns — and the two frameworks agree when cascades are reconstructed from the retweet networks (PDF p. 1).

## Key Contributions

- A polynomial-time **O(nk²)** dynamic programming algorithm that computes the optimal placement of *k* coordinated nodes on a directed tree, giving an upper bound on attainable influence (PDF p. 7).
- A network-based simulation framework using the independent cascade model to estimate coordinated-account influence directly from retweet networks, benchmarked against k-shell and random seed selection (PDF p. 6).
- An empirical bridge showing that cascade-based and network-based perspectives yield consistent results, implying the observed effects are structural rather than methodological artifacts (PDF p. 1).
- Evidence of geographic heterogeneity in how coordinated accounts are positioned and how much diffusion potential they hold across state-backed campaigns (PDF p. 13).
- Practical, retrospective tools that platforms with full diffusion data could use to assess campaign impact, complementing detection methods (PDF p. 16).

## Methods

The cascade framework defines the influence of a configuration as the total number of non-coordinated nodes directly reached by coordinated ones, and poses CIMP as finding a *k*-node labeling that maximizes this quantity on a directed tree (PDF p. 6). An optimal-substructure property (Property 1) justifies a dynamic program that stores maximal-influence vectors S₀ and S₁ per node (PDF p. 8). To avoid exponential dependence on node degree, trees are transformed into equivalent binary trees, giving O(nk²) runtime (PDF p. 10). For retweet networks, spreading is modeled with the independent cascade model under a uniform infection probability (p = 0.3 in the reported results), with coordinated accounts as seeds compared against k-shell and random baselines over 20 Monte Carlo runs (PDF p. 13). Two datasets are used: heuristically reconstructed cascades from the 2019 UK election corpus (≈49,331 cascades, with coordinated accounts labeled via a detection pipeline), and retweet networks built from platform-released state-backed information operations, filtered with the disparity filter at α = 0.05 and reduced to the largest weak component with ≥100 nodes and at least one coordinated account (PDF p. 4–5).

## Findings

- In UK election cascades, coordinated accounts achieve roughly **10%** of the optimal attainable influence; ρ decreases and stabilizes around 10⁻¹ as cascade size and coordinated-account count grow (PDF p. 12).
- The optimal algorithm's values cluster near the diagonal with the earlier greedy heuristic, confirming agreement, but it is generally more time-efficient (PDF p. 12).
- On retweet networks, coordinated accounts often perform comparably to or better than the k-shell heuristic — notably in most Iran-related networks and in Ecuador — while random selection is consistently lowest (PDF p. 13).
- Marked geographic heterogeneity: Iran, Ecuador, and Cuba campaigns show higher influence ratios *R*, whereas Russia, China, and Thailand show lower ones (PDF p. 13).
- *R* is only weakly and non-significantly correlated with the number of coordinated accounts (r = 0.14, p = 0.61), suggesting network position matters more than account count (PDF p. 13).
- Cascades reconstructed from retweet networks mostly achieve high ρ near optimal, and the networks with the highest ρ are also those with the largest *R* scores, showing coherence between the two frameworks (PDF p. 15).

## Limitations

- Cascades are reconstructed via heuristics because true diffusion paths are generally unavailable from public social media data, and detailed cascade data remain scarce (PDF p. 16).
- Empirical evaluation is restricted to Twitter/X and may not generalize to platforms with different interaction and coordination mechanisms (PDF p. 16).
- The framework is inherently post-hoc and cannot assess campaign impact in real time (PDF p. 16).
- Labels differ in nature: UK accounts reflect detected coordinated *behavior* (not verified inauthenticity), while the IO datasets are platform-released state-backed accounts (PDF p. 16).
- The independent cascade model abstracts away temporal ordering, repeated exposures, platform ranking, content heterogeneity, and user susceptibility, so results estimate structural diffusion *potential* rather than actual spreading (PDF p. 16).

## Connections

This paper builds directly on the coordinated-behavior detection pipeline and reconstructed cascades underpinning the 2019 UK election work, connecting it closely to [[Giglietto2020-9d8acdd7]] and to the authors' own prior formulation of the influence problem in [[Di-Marco2025-aa]]. It uses the verified state-backed information-operations dataset central to studies such as [[Luceri2025-tr]] and [[Minici2024-tf]], shifting the shared research agenda from detecting coordination toward quantifying its downstream diffusion impact. Its concern with whether coordinated and inauthentic accounts measurably move information also engages the broader debate on the real-world effects of influence operations addressed in work like [[Bak-Coleman2026-mk]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Di_Marco2026-xu.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-detection-isnt-impact-measuring/id1866587707?i=1000792582610)
