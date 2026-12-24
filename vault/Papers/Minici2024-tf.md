---
title: "IOHunter: Graph foundation model to uncover online information operations"
aliases: ["IOHunter: Graph foundation model to uncover online information operations"]
authors: ["Marco Minici", "Luca Luceri", "Francesco Fabbri", "Emilio Ferrara"]
year: 2024
doi: 
bibtex_key: Minici2024-tf
topics: [coordinated-inauthentic-behavior, computational-methods-and-tools]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2412.14663v2
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Minici2024-tf.mp3
pdf_available: true
discovery_date: 2024-12-15T00:00:00Z
---

# IOHunter: Graph foundation model to uncover online information operations

> Minici, M., Luceri, L., Fabbri, F., & Ferrara, E. (2024). IOHunter: Graph foundation model to uncover online information operations. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2412.14663v2)

## Summary

IOHunter is a Graph Foundation Model (GFM) for detecting the users who orchestrate online information operations (IOs), termed *IO drivers*, on social media. The approach fuses frozen Language Model embeddings of user-generated text with Graph Neural Network message-passing over user similarity networks, combining the two modalities through a cross-attention mechanism (p. 1). Evaluated on six Twitter IO datasets associated with the UAE, Cuba, Russia, Venezuela, Iran, and China, the model reports state-of-the-art performance across supervised, data-scarce, and cross-IO generalization settings (p. 1). The paper situates itself at the junction of network-based detection of state-sponsored IOs and the emerging GFM literature, arguing that pairing LMs with GNNs overcomes the generalization limits of prior node2vec and content-only approaches, particularly for cross-country, cross-language detection.

## Key Contributions

- Proposes **IOHunter**, an architecture that fuses GNN message-passing with LM-derived text embeddings via cross-attention for IO driver detection.
- Demonstrates state-of-the-art IO detection across six country datasets in supervised, data-scarce, and cross-IO regimes, with gains up to +20% Macro-F1 over the prior state of the art (p. 1).
- Introduces a Graph Foundation Model framework for IO detection that generalizes across geopolitical contexts via massive pretraining and minimal-data fine-tuning, while keeping LM weights frozen (p. 2).
- Releases public code and datasets for reproducibility.

## Methods

The task is framed as binary node classification on an undirected similarity network, optimizing a multi-modal projection and a probabilistic classifier with Binary Cross-Entropy loss (p. 2). Five similarity networks — co-URL, co-hashtag, text similarity, co-retweet, and fast-retweet — are constructed from behavioral traces and merged into a single Fused Similarity Network (p. 3). Textual content is embedded with a frozen Sentence Transformer (SBert), averaged per user, while structural context is encoded as bucketed degree one-hot vectors; the two signals are merged through a cross-attention mechanism and fully-connected layers before being passed to a GNN (GCN or Sage) with a logit head (p. 3). Experiments use the six Twitter datasets with a 60-20-20 random split, Macro-F1 as the metric, and results averaged over five seeds (p. 5). A leave-one-out cross-country strategy pretrains on five countries and tests on the held-out one, optionally fine-tuning on just 0.1% of the test country's data (p. 6).

## Findings

- IOHunter consistently beats the node2vec+RF baseline across all six datasets, with an average Macro-F1 gain of 9.25% and improvements from +1.8% (UAE) to +20% (Iran) (p. 5).
- The cross-attention fusion outperforms simple multi-modal concatenation on all six datasets and yields more stable results (p. 5).
- Under data scarcity, IOHunter remains superior at every sparsification level, reaching around 80% Macro-F1 with only 0.1% of training data on UAE, Cuba, and Venezuela (p. 6).
- The pretrain-only strategy surpasses the 0.1%-trained supervised baseline on four of six datasets, and fine-tuning on 0.1% adds over 10% average Macro-F1 (p. 6).
- Ablation confirms the full model outperforms variants lacking the graph, text, or cross-attention components, with text via cross-attention contributing roughly 9% over graph-only (p. 7).

## Limitations

- With extremely sparse training data (e.g., 0.1%), results vary substantially across random seeds.
- Simple multi-modal concatenation offers limited advantage over a graph-only unimodal classifier, reflecting the known difficulty of training multi-modal classifiers that beat the best unimodal alternative.

## Connections

This paper advances the computational detection of coordinated inauthentic behavior through similarity- and coordination-network signals, connecting to work on coordination-based detection such as [[Luceri2025-tr]] and [[Nizzoli2020-cf]], and to broader efforts to characterize IO campaigns like [[Gerard2025-br]]. Its machine-learning framing of state-sponsored IO detection complements content- and account-feature classifiers such as [[Yang2023-cg]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Minici2024-tf.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
