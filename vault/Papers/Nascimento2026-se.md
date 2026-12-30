---
title: "Coordinated behavior on far-right WhatsApp groups"
aliases: ["Coordinated behavior on far-right WhatsApp groups"]
authors: ["Nascimento, Fernanda", "Monteiro, Jose Maria", "Machado, Javam"]
year: 2026
doi: 
bibtex_key: Nascimento2026-se
topics: [coordinated-behaviour, electoral-integrity]
citation_count: 0
open_access: false
source_url: https://scholar.google.com/scholar?q=Coordinated%20behavior%20on%20far-right%20WhatsApp%20groups
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Nascimento2026-se.mp3
pdf_available: true
discovery_date: 2026-12-01T11:18:27.142792Z
---

# Coordinated behavior on far-right WhatsApp groups

> Nascimento, F., Monteiro, J. M., & Machado, J. (2026). Coordinated behavior on far-right WhatsApp groups. *JIDM*, *17*, 322–339.
>
> [View paper](https://scholar.google.com/scholar?q=Coordinated%20behavior%20on%20far-right%20WhatsApp%20groups)

## Summary

This study examines coordinated behavior within public WhatsApp groups tied to the Brazilian far-right during the 2022 general elections, comparing a pre-election window (August–October 2022) with a post-election one (November 2022–February 2023). Because WhatsApp lacks explicit interaction graphs like retweets or follows, the authors adapt a Rapid Spread Network paradigm: coordination is operationalized as highly similar messages (cosine similarity ≥ 0.70) posted by distinct users within a 60-second window, then modeled as weighted user coordination networks. Across more than 536,000 messages from 568 groups, the central finding is that far-right coordination does not dissipate after the electoral event but instead reorganizes into a more persistent and structurally concentrated form.

## Key Contributions

- An operational, reproducible, platform-aligned pipeline for detecting coordination on WhatsApp — a platform without explicit interaction graphs — using TF–IDF cosine similarity plus a 60-second sliding window.
- A comparative characterization of coordination networks across pre- and post-election periods, documenting structural intensification rather than dissipation.
- A method for separating a broad layer of episodic coordination from a persistent hard core, via weight thresholds and k-shell decomposition.
- Empirical evidence on an understudied platform within the CIB literature, enriched with semantic, misinformation, and geospatial characterization.

## Methods

Two anonymized datasets (PRE2022, POS2022) were built through the BATMAN platform, monitoring public groups discovered via shared invitation links matched against a far-right lexical dictionary (LGPD-compliant hashing). The four-stage pipeline covers: (1) text preprocessing and TF–IDF vectorization with cosine similarity; (2) coordination detection via a sliding time window (τsim = 0.70, τtime = 60s), with binary-search temporal indexing reducing cost from O(n²) to roughly O(n·k); (3) complex-network modeling of undirected weighted user graphs (edge weight = coordinated message pairs, minimum-weight filters w ≥ 2/5/10/20); and (4) semantic characterization. Network analysis used k-shell core–periphery decomposition, Louvain community detection, and strength/betweenness/eigenvector centralities. Parameters were validated with CCDFs of inter-message intervals and similarity PDFs, plus sensitivity tests from 30s–120s. Semantic layers combined BERTopic (UMAP + HDBSCAN), TextBlob sentiment, BATMAN misinformation scores, and geospatial inference from area codes and coordinates.

## Findings

- The post-election network was larger (237 vs. 170 users; 176 vs. 129 edges) and markedly more intense (average edge weight 11.82 vs. 5.59; 23.3% vs. 13.2% of edges with w ≥ 5), though both remained sparse and fragmented.
- The strict coordination core expanded from 2.35% to 10.97% of users; among users active in both periods, the strict-core share rose from 8.3% to 19.4%.
- Communities were highly modular (Q = 0.779 pre, Q = 0.745 post), with a dual dynamic: proliferation of dyads (66.7% → 72.2%) alongside consolidation of larger teams post-election (top-3 sizes 30/29/7 vs. 13/13/12).
- Strength and eigenvector centrality correlated strongly (~0.9) but eigenvector and betweenness near zero, indicating a division of labor between an internal amplifying core and bridge actors.
- Geospatial inference suggested a strategic reorientation of the core from a multi-regional, São Paulo-centered distribution to a marked concentration in Paraíba post-election.
- Post-election communities circulated amplification calls, electoral-contestation narratives, and references to institutional/military intervention; overall weighted misinformation dipped slightly (0.349 → 0.313) but remained heterogeneous, with high-toxicity radicalized niches.

## Connections

This paper extends trace-to-graph coordinated inauthentic behavior detection — most developed on Twitter/X — into the understudied, interaction-opaque WhatsApp environment, complementing network-based CIB methodology seen in [[Nizzoli2020-cf]], [[Starbird2019-qv]], and the Giglietto et al. line on coordinated link sharing ([[Giglietto2020-9d8acdd7]], [[Giglietto2022-0e951ac5]], [[Giglietto2023-fa71a001]]). Its focus on persistent post-electoral far-right coordination and radicalized niches connects it to work on online extremism and messaging-platform political communication such as [[Bosch2024-hj]], while its combination of structural detection with semantic characterization echoes methodological concerns in [[Kansaon2025-id]] and [[Luceri2025-tr]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Nascimento2026-se.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-inside-the-far-right-whatsapp/id1866587707?i=1000805041889)
