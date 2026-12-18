---
title: "Coordinated inauthentic behavior on TikTok: Challenges and opportunities for detection in a video-first ecosystem"
aliases: ["Coordinated inauthentic behavior on TikTok: Challenges and opportunities for detection in a video-first ecosystem"]
authors: ["Luca Luceri", "Tanishq Vijay Salkar", "Ashwin Balasubramanian", "Gabriela Pinto", "Chenning Sun", "Emilio Ferrara"]
year: 2025
doi: 10.1609/icwsm.v20i1.42711
bibtex_key: Luceri2025-tr
topics: [coordinated-inauthentic-behavior, generative-ai-information-manipulation]
citation_count: 0
open_access: true
source_url: https://doi.org/10.1609/icwsm.v20i1.42711
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Luceri2025-tr.mp3
pdf_available: true
discovery_date: 2025-05-15T00:00:00Z
---

# Coordinated inauthentic behavior on TikTok: Challenges and opportunities for detection in a video-first ecosystem

> Luceri, L., Salkar, T. V., Balasubramanian, A., Pinto, G., Sun, C., & Ferrara, E. (2025). Coordinated inauthentic behavior on TikTok: Challenges and opportunities for detection in a video-first ecosystem. *Proceedings of the International AAAI Conference on Web and Social Media, 20(1), 1533-1550, 2026*. https://doi.org/10.1609/icwsm.v20i1.42711
>
> [View paper](https://doi.org/10.1609/icwsm.v20i1.42711)

## Summary

This paper presents the first large-scale computational framework for detecting coordinated inauthentic behavior (CIB) on TikTok, a video-first platform that has been largely absent from prior CIB research focused on text-centric platforms like Twitter/X, Facebook, and Telegram (p. 1). The authors adapt established network-based coordination detection methods to TikTok's multimodal ecosystem, which lacks explicit interaction graphs and relies on video and audio rather than text (p. 2). Analyzing roughly 1.35M videos related to the 2024 U.S. Presidential Election, they construct user similarity networks from behavioral traces, prune them to isolate likely coordinated clusters, and surface clear evidence of coordinated campaigns — including AI-generated voiceovers, audio deepfakes, and manufactured split-screen videos. They also find that several TikTok-native interaction features (Duet, Stitch, video replies) reflect organic rather than coordinated engagement.

## Key Contributions

- First empirical, large-scale computational framework for detecting CIB on TikTok (p. 1).
- Adapts and extends network-based CIB detection to TikTok's multimodal content and interaction structures, introducing novel audio and video similarity traces.
- Introduces TikTok-native coordination signatures: watermark reuse, synthetic voice patterns / audio deepfakes, and manufactured split-screen formats.
- Demonstrates the role of generative AI in modern coordination campaigns and argues for multimodal detection (p. 11).
- Highlights an enforcement gap between detection and platform moderation action (p. 2).
- Releases code to support reproducibility and future research on video-first influence operations.

## Methods

The study analyzes a subset of ~1.35M TikTok videos posted by 362K users between August 1 and October 31, 2024, drawn from a public election dataset collected via the TikTok Research API (p. 3). The framework proceeds in three stages: extracting behavioral traces, constructing a similarity network per trace, and pruning those networks to detect CIB clusters (p. 3). Traces examined include hashtag sequence, synchronized posting, co-domain, co-duet, co-stitch, co-reply, speech similarity, and video similarity. Bipartite user-entity graphs are weighted with TF-IDF and projected onto user space via cosine similarity to form user-user networks (p. 4). Speech is transcribed with OpenAI Whisper and embedded with a multilingual sentence-transformer, videos are embedded with the ViSiL model, and FAISS enables scalable nearest-neighbor search. Pruning uses eigenvector centrality thresholds and a combined edge-filtering plus node-pruning strategy to prioritize precision. Clusters were validated with a mixed-methods approach combining automated analysis and independent manual inspection by two annotators (p. 5). AI-generated voiceovers were detected via mel-spectrogram extraction and DBSCAN clustering (p. 6), and audio authenticity was assessed with the ECAPA-TDNN speaker model against verified recordings from the In the Wild dataset.

## Findings

- A fully connected cluster of 68 accounts shared identical hashtag sequences and a candidate-linked username prefix in August, posting under five minutes apart (p. 5).
- Over one-third of videos in the hashtag cluster used AI-generated voiceovers, yielding nine distinct synthetic voice clusters from spectrogram analysis.
- A September cluster used manufactured split-screen videos pairing political footage with unrelated visuals, apparently imitating Duets to evade duplication detection.
- The co-domain trace revealed clusters with candidate-linked usernames and URLs redirecting to the same landing page promoting a film, posting without hashtags in synchronized windows (p. 7).
- Synchronous posting analysis uncovered political news impersonation, merchandise marketing, stock-market impersonation, and Gaza donation campaigns (p. 7).
- Forensic audio analysis showed clear separation (Fisher's ratio ≈ 5.77) between verified and suspect audio, indicating substantial synthetic content (p. 9).
- Coordinated accounts in the video similarity network posted almost exclusively between 6pm and 8pm UTC with a sharp peak at zero-hour posting gaps, unlike organic users (p. 10).
- Duet, Stitch, co-reply, and comment-based signals did not yield compelling coordination evidence, reflecting organic engagement norms.
- Detection methods remained robust under simulated 5% and 10% data loss, recovering nearly all coordinated accounts (p. 10).
- Platform enforcement was limited, with only a small fraction of suspicious accounts suspended or removed (p. 2).

## Limitations

- Some behavioral signals yielded no inauthentic clusters; unclear whether this reflects method limits, lower prevalence, or dataset context.
- No single pruning or filtering strategy worked consistently across indicators, requiring trace-specific tuning.
- The conservative, precision-focused approach provides only a lower bound on CIB prevalence and may miss weaker or emerging signals.
- Clusters across indicators were not fully overlapping, and signal-fusion strategies remain future work.
- TikTok's Research API imposes rate limits, incomplete metadata returns, and inconsistent quota fulfillment.

## Connections

This paper extends the network-based coordination-detection paradigm developed on text-centric platforms to a video-first ecosystem, building directly on work such as [[Nizzoli2020-cf]] and [[Minici2024-tf]] and the broader CIB-detection literature exemplified by [[Giglietto2020-9d8acdd7]], [[Giglietto2022-0e951ac5]], and [[Graham2025-gp]]. Its focus on generative AI and audio/video deepfakes as coordination tools connects it to work on AI-driven information manipulation such as [[Gerard2025-br]] and [[Mannocci2025-ig]]. The platform-governance framing — the gap between detection and enforcement — relates it to [[Gillespie2022-jx]] and [[Starbird2019-qv]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Luceri2025-tr.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
