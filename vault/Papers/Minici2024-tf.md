---
title: "IOHunter: Graph foundation model to uncover online information operations"
aliases: ["IOHunter: Graph foundation model to uncover online information operations"]
authors: ["Marco Minici", "Luca Luceri", "Francesco Fabbri", "Emilio Ferrara"]
year: 2024
doi: 
bibtex_key: Minici2024-tf
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2412.14663v2
podcast_url: 
pdf_available: true
discovery_date: 2024-12-15T00:00:00Z
---

# IOHunter: Graph foundation model to uncover online information operations

> Minici, M., Luceri, L., Fabbri, F., & Ferrara, E. (2024). IOHunter: Graph foundation model to uncover online information operations. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2412.14663v2)

## Summary

IOHunter is a Graph Foundation Model (GFM) for detecting *IO drivers* — the users who orchestrate state-sponsored online information operations (IOs). The core argument is that neither network-structure nor textual-content signals alone suffice to identify coordinated actors reliably across diverse campaigns; instead, the two modalities must be fused. IOHunter combines frozen Language Model (SBert) embeddings of user content with Graph Neural Network message-passing over user similarity networks, blending them via a cross-attention mechanism before classification (PDF p. 1). Evaluated on six Twitter IO datasets from UAE, Cuba, Russia, Venezuela, Iran, and China, it achieves state-of-the-art results across supervised, data-scarce, and cross-IO generalization regimes, improving Macro-F1 by up to +20% over prior methods (PDF p. 1).

## Key Contributions

- Proposes IOHunter, an architecture that fuses GNN message-passing with LM-derived text embeddings via cross-attention for IO driver detection (PDF p. 1).
- Demonstrates state-of-the-art IO detection across six country datasets in supervised, data-scarce, and cross-IO regimes.
- Frames IO detection as a Graph Foundation Model problem, showing that massive pretraining with frozen LM weights plus minimal fine-tuning generalizes across geopolitical contexts (PDF p. 2).
- Releases public code and datasets for reproducibility (PDF p. 1).

## Methods

The task is framed as binary node classification on an undirected similarity network, optimizing a multi-modal projection and a probabilistic classifier via Binary Cross-Entropy loss (PDF p. 2). Five similarity networks — co-URL, co-hashtag, text similarity, co-retweet, and fast-retweet (retweets under 10 seconds) — are built from behavioral traces using TF-IDF-weighted bipartite user–entity graphs, then merged into a single Fused Similarity Network (PDF p. 3). Textual content embeddings are extracted with a frozen Sentence Transformer (SBert), averaged per user, while structural context is encoded as bucketed degree one-hot vectors (PDF p. 3). Content and contextual embeddings are merged through a cross-attention module and fully-connected layers, then fed to a GNN (GCN or Sage) with a logit head (PDF p. 3). Experiments use six Twitter datasets from Seckin et al. (2024), a 60-20-20 random split, Macro-F1 as the metric, and results averaged over five seeds (PDF p. 5). Cross-IO generalization uses a leave-one-out strategy: pretrain on five countries, test on the held-out one, optionally fine-tuning on 0.1% of the test country's data (PDF p. 6).

## Findings

- IOHunter consistently outperforms node2vec+RF across all six datasets, with an average Macro-F1 gain of 9.25% and gains ranging from +1.8% (UAE) to +20% (Iran) (PDF p. 5).
- The cross-attention mechanism outperforms simple multi-modal concatenation on all six datasets and yields more stable, less seed-sensitive results (PDF p. 5).
- Under data scarcity, IOHunter remains superior at every sparsification level, reaching roughly 80% Macro-F1 with only 0.1% of training data on UAE, Cuba, and Venezuela; the gap over node2vec+RF widens as data shrinks (PDF p. 6).
- The pretrain-only strategy surpasses the 0.1%-trained supervised baseline on four of six datasets, and fine-tuning on 0.1% yields over 10% average Macro-F1 improvement (PDF p. 6).
- The ablation shows the full IOHunter outperforms versions lacking the graph, text, or cross-attention components, with text added via cross-attention contributing roughly 9% over the graph-only model (PDF p. 7).

## Limitations

- With extremely sparse training data (e.g., 0.1%), results show significant variability across random seeds (PDF p. 6).
- Simple multi-modal concatenation offers limited advantage over a graph-only unimodal classifier, reflecting the known difficulty of training multi-modal classifiers that beat the best unimodal alternative (PDF p. 7).

## Connections

This work extends the similarity-network and node2vec-based approach to coordinated behavior detection by replacing shallow embeddings with a GNN+LM foundation model, situating it alongside other network-based coordination detection research such as [[Nizzoli2020-cf]] and [[Mannocci2025-ig]]. Its focus on uncovering IO drivers across geopolitical contexts connects it to broader work on information operations and coordinated inauthentic behavior, including [[Luceri2025-tr]] and [[Ferrara2026-io]].
