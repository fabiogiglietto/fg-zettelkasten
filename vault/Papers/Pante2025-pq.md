---
title: "Beyond interaction patterns: Assessing claims of coordinated inter-state information operations on twitter/X"
aliases: ["Beyond interaction patterns: Assessing claims of coordinated inter-state information operations on twitter/X"]
authors: ["Valeria Pantè", "David Axelrod", "Alessandro Flammini", "Filippo Menczer", "Emilio Ferrara", "Luca Luceri"]
year: 2025
doi: 
bibtex_key: Pante2025-pq
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2502.17344v1
podcast_url: 
pdf_available: true
discovery_date: 2025-02-15T00:00:00Z
---

# Beyond interaction patterns: Assessing claims of coordinated inter-state information operations on twitter/X

> Pantè, V., Axelrod, D., Flammini, A., Menczer, F., Ferrara, E., & Luceri, L. (2025). Beyond interaction patterns: Assessing claims of coordinated inter-state information operations on twitter/X. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2502.17344v1)

## Summary

This short paper is a direct replication challenge to prior claims that different state actors coordinate their information operations (IOs) on Twitter/X. Wang et al. had reported "intentional, strategic interaction amongst thirteen different states" based on aggregated state-state interaction networks, but relied only on user interaction patterns without state-of-the-art coordination indicators or a control baseline (PDF p. 2). The authors reanalyze multiple behavioral traces using network-based detection models and, crucially, add a control dataset of organic users active over the same timeframe and topics. They find no statistical evidence of inter-state coordination, failing to replicate the earlier findings and arguing that interaction patterns alone, absent control baselines, are insufficient to establish online coordination.

## Key Contributions

- Introduces a control dataset of organic users to distinguish authentic activity from genuine coordination in inter-state IO analysis.
- Applies state-of-the-art similarity- and interaction-based coordination detection models together with Mann-Whitney U statistical testing.
- Provides a replication attempt that challenges Wang et al.'s claims of inter-state coordination and finds no supporting evidence.
- Demonstrates methodologically why aggregate interaction patterns can be misleading without a control baseline.

## Methods

The authors use IO and control datasets covering 26 influence campaigns from 16 countries, where control data captures organic users active in the same timeframe on similar topics (PDF p. 2). They detect similarity-based coordination across five behavioral traces — co-retweet, co-URL, co-hashtag, fast retweet, and text similarity — representing users with TF-IDF vectors and building cosine-similarity networks (PDF p. 2). Fast retweets are restricted to retweets within 10 seconds of a post, and text similarity uses preprocessed unigram vectors (PDF p. 2). For interaction-based coordination, they define a suspiciousness score on a weighted retweet/reply network that accounts for a user's activity level and the opportunities (original posts) the other state offers for engagement (PDF p. 3). They then apply the Mann-Whitney U test to compare IO versus control distributions for each state pair, testing whether the IO distribution is significantly larger (PDF p. 3). This yields 197 experiments across state pairs and traces, with a Bonferroni-corrected significance threshold (PDF p. 4).

## Findings

- At the aggregate state-state level, some pairs show elevated edge weights — e.g., Egypt-UAE and Qatar, and Iran-Cuba for interactions, and Russia, China, and Iran in similarity networks (PDF p. 4).
- No state-state edge in any network is statistically significant, even after Bonferroni correction (PDF p. 4).
- The Egypt-UAE and Qatar pair, which looked suspicious in aggregate, yielded p-values of 0.49 (retweet) and 0.44 (reply), far from significance (PDF p. 4).
- The authors conclude there is no statistical evidence of inter-state coordination (PDF p. 4).

## Limitations

- Control data was available only for a subset of documented information operations, limiting generalizability to unrepresented states (PDF p. 4).
- The hashtag-based heuristic for sampling control users may yield conversations that are either too broad or too narrow relative to the information operations (PDF p. 4).

## Connections

This paper is a methodological corrective within the coordinated inauthentic behavior detection literature, building directly on the network-based similarity-coordination models that underpin [[Nizzoli2020-cf]] and related work. Its emphasis on control datasets and statistical baselines connects to other critical and replication-minded assessments of coordination claims such as [[Luceri2025-tr]] and [[Mannocci2025-ig]]. The broader debate over how to validly infer coordination from platform IO archives also links to [[Keller2019-nk]] and [[Freelon2018-ao]].
