---
title: "Beyond interaction patterns: Assessing claims of coordinated inter-state information operations on twitter/X"
aliases: ["Beyond interaction patterns: Assessing claims of coordinated inter-state information operations on twitter/X"]
authors: ["Valeria Pantè", "David Axelrod", "Alessandro Flammini", "Filippo Menczer", "Emilio Ferrara", "Luca Luceri"]
year: 2025
doi: 
bibtex_key: Pante2025-pq
topics: [coordinated-inauthentic-behavior, computational-methods-and-tools]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2502.17344v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Pante2025-pq.mp3
pdf_available: true
discovery_date: 2025-02-15T00:00:00Z
---

# Beyond interaction patterns: Assessing claims of coordinated inter-state information operations on twitter/X

> Pantè, V., Axelrod, D., Flammini, A., Menczer, F., Ferrara, E., & Luceri, L. (2025). Beyond interaction patterns: Assessing claims of coordinated inter-state information operations on twitter/X. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2502.17344v1)

## Summary

This paper is a replication study that scrutinizes claims of coordinated information operations (IOs) across different state actors on Twitter/X. Prior work by Wang et al. reported evidence of intentional inter-state coordination among thirteen states, inferred from aggregated user-interaction networks. The authors argue that such conclusions rest on interaction patterns alone, without state-of-the-art coordination detection or a control baseline of organic users (p. 2). Reanalyzing the problem with multiple behavioral traces, network-based detection models, and a control dataset, they find no statistical evidence of inter-state coordination, failing to replicate the earlier claims (p. 2).

## Key Contributions

- Introduces a control dataset of organic users active in the same timeframe and on similar topics, enabling authentic activity to be distinguished from genuinely coordinated effort in inter-state IO analysis.
- Applies state-of-the-art similarity- and interaction-based coordination detection models together with formal statistical testing (Mann-Whitney U) to evaluate inter-state coordination claims.
- Provides a replication attempt that directly challenges Wang et al.'s claims of inter-state coordination and finds no supporting evidence.
- Demonstrates methodologically why interaction patterns alone can be misleading absent a control baseline.

## Methods

The study draws on IO and control datasets spanning 26 influence campaigns from 16 countries, with the control data capturing organic users active in the same period on similar topics (p. 2). Similarity-based coordination is detected across five behavioral traces — co-retweet, co-URL, co-hashtag, fast retweet, and text similarity — by representing users with TF-IDF vectors and constructing cosine-similarity networks (p. 2). Interaction-based coordination is operationalized through a suspiciousness score on a weighted retweet/reply network that adjusts for user activity levels and opportunities to engage (p. 3). For each state pair, the authors use the Mann-Whitney U test to compare the similarity/suspiciousness distributions of IO users against control users (p. 3), evaluating all pairs across every trace in a total of 197 experiments with a Bonferroni-corrected significance threshold (p. 4).

## Findings

- At the aggregate state-state level, some pairs appear to have elevated edge weights — e.g., Egypt-UAE and Qatar, and Russia, China, and Iran in the similarity networks (p. 4).
- Once compared against control users, no state-state edge in any network is statistically significant, even after Bonferroni correction (p. 4).
- The Egypt-UAE and Qatar pair, which looked suspicious in aggregate, yielded p-values of 0.49 (retweet) and 0.44 (reply), far from significance (p. 4).
- The authors conclude there is no statistical evidence of inter-state coordination (p. 4).

## Limitations

- Control data was available only for a subset of documented information operations, limiting generalizability to unrepresented states.
- The hashtag-based heuristic for sampling control users may yield conversations that are either too broad or too narrow relative to the information operations being analyzed.

## Connections

This paper sits squarely within the methodological debate over detecting coordinated inauthentic behavior, sharing its similarity-network and control-baseline approach with work by the same research group, including [[Luceri2025-tr]], [[Minici2024-tf]], and [[Mannocci2025-ig]]. Its emphasis on robust coordination indicators and replicable baselines connects it to broader efforts to define and measure coordination such as [[Nizzoli2020-cf]], [[Keller2019-nk]], and [[Giglietto2020-9d8acdd7]], and to studies of state-sponsored operations like [[Freelon2018-ao]] and [[Starbird2019-qv]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Pante2025-pq.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
