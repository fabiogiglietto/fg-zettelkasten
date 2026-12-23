---
title: "Unsupervised framing analysis for social media discourse in polarizing events"
aliases: ["Unsupervised framing analysis for social media discourse in polarizing events"]
authors: ["Hernan Sarmiento", "Ricardo Córdova", "Jorge Ortiz", "Felipe Bravo-Marquez", "Marcelo Santos", "Sebastián Valenzuela"]
year: 2025
doi: 10.1145/3711912
bibtex_key: Sarmiento2025-as
topics: [computational-methods-and-tools, political-polarization-and-partisanship]
citation_count: 3
open_access: false
source_url: https://doi.org/10.1145/3711912
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Sarmiento2025-as.mp3
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Unsupervised framing analysis for social media discourse in polarizing events

> Sarmiento, H., Córdova, R., Ortiz, J., Bravo-Marquez, F., Santos, M., & Valenzuela, S. (2025). Unsupervised framing analysis for social media discourse in polarizing events. *ACM Transactions on the Web*, *19*, 1–42. https://doi.org/10.1145/3711912
>
> [View paper](https://doi.org/10.1145/3711912)

## Summary

This paper proposes an unsupervised methodology for identifying and characterizing frames in polarized online discourse, combining topic modeling, network community detection, and natural language processing. Grounded in the Network-Activated Frames perspective—which treats framing as a community-driven, locally homogeneous process—the authors operationalize frames as multi-word expressions (collocations) that are salient within topic models across distinct user communities (p. 3). Rather than relying on coherence alone, they introduce two evaluation metrics, homogeneity and relevancy, to assess the quality of candidate frames. The approach is validated on the 2021 Chilean presidential run-off election using data from X and WhatsApp, two platforms that differ in whether community membership is implicit or explicit, illustrating platform-specific polarization dynamics.

## Key Contributions

- A generalizable unsupervised methodology for identifying and characterizing frames across multiple social media platforms by integrating machine learning, network analysis, and NLP.
- Two novel evaluation metrics—homogeneity and relevancy—for rigorously assessing the semantic diversity and significance of frame candidates (p. 3).
- A representation of frames as multi-word collocations rather than isolated words, grounded in the Network-Activated Frames framework.
- An empirical case study on the 2021 Chilean presidential election spanning X and WhatsApp.
- Explicit accounting for platform-specific engagement types (implicit interaction-based versus explicit group membership).

## Methods

Users are assigned to non-overlapping communities, either implicitly via interaction-graph community detection or explicitly via group membership (p. 11). On X, communities were derived from the retweet network using a Stochastic Block Model (p. 19). Three topic modeling algorithms—HDP, LDA, and NMF—were tuned over 2 to 50 topics to maximize coherence, with documents represented either as single messages or as concatenated user content (p. 15). A multi-word expression qualifies as a frame candidate if it is salient in at least one topic across communities (p. 3), and two identification strategies are defined: a probabilistic-based approach using inter-topic and inter-community probabilities, and a rank-based approach using topic rankings (p. 13). Homogeneity is computed via cosine similarity of frame-candidate vectors in a trained word2vec model, while relevancy is measured against a manually labeled ground-truth collection (p. 16). That collection was built from five annotators labeling the top 30 collocations of each topic model, yielding a Fleiss' kappa of 0.4879 (p. 17). The X corpus comprised 6.2 million messages collected via the platform API, and WhatsApp data were gathered through a snowball approach from seed political groups (p. 18).

## Findings

- On X, the SBM algorithm identified two separate user clusters of 26,438 and 22,858 users.
- The WhatsApp dataset comprised 705,413 messages from 28,048 unique users across 492 groups, with pro-Boric groups outnumbering pro-Kast.
- NMF achieved the best coherence scores on both platforms but tended to produce the worst homogeneity values, showing that coherence alone is insufficient for model selection (p. 22, p. 36).
- For X, representing documents as single messages with HDP generally performed best for frame identification (p. 24).
- For WhatsApp, aggregating messages by user with HDP and the probabilistic-based approach maximized results (p. 26).
- On X, frames with the highest probabilities also had the highest cross-community cosine similarity, while less probable frames were more semantically divergent (p. 27).
- Static word embeddings struggled to discriminate between different meanings of candidate-name frames, producing unexpected sentiment polarities (p. 31).
- WhatsApp content appeared more fragmented across communities than X, indicated by a much larger standard deviation in frame cosine similarity (p. 36).

## Limitations

- Frames are restricted to multi-word textual expressions, excluding images, audio, or video.
- Communities are assumed to be non-overlapping and non-hierarchical.
- The method is designed for polarized settings and may overlook frames salient in only one community.
- Ties in collocation rankings or probabilities are left unresolved, creating potential ambiguity.
- Static word embeddings suffer from meaning conflation when frames contain polysemous words.
- The approach does not model how frames evolve over time within communities.

## Connections

This paper sits within the computational-methods strand of polarization research, advancing beyond echo-chamber and filter-bubble accounts of divided discourse that are central to much of the literature on cross-platform and partisan communication. Its focus on WhatsApp alongside X connects it to other work examining closed-messaging and multi-platform dynamics, though none of the listed papers directly share its unsupervised framing-analysis methodology, so the intellectual link is primarily thematic rather than methodological.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Sarmiento2025-as.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
