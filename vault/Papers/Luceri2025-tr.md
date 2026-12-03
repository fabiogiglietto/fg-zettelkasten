---
title: "Coordinated inauthentic behavior on TikTok: Challenges and opportunities for detection in a video-first ecosystem"
aliases: ["Coordinated inauthentic behavior on TikTok: Challenges and opportunities for detection in a video-first ecosystem"]
authors: ["Luca Luceri", "Tanishq Vijay Salkar", "Ashwin Balasubramanian", "Gabriela Pinto", "Chenning Sun", "Emilio Ferrara"]
year: 2025
doi: 10.1609/icwsm.v20i1.42711
bibtex_key: Luceri2025-tr
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 0
open_access: true
source_url: https://doi.org/10.1609/icwsm.v20i1.42711
podcast_url: 
pdf_available: true
discovery_date: 2025-05-15T00:00:00Z
---

# Coordinated inauthentic behavior on TikTok: Challenges and opportunities for detection in a video-first ecosystem

> Luceri, L., Salkar, T. V., Balasubramanian, A., Pinto, G., Sun, C., & Ferrara, E. (2025). Coordinated inauthentic behavior on TikTok: Challenges and opportunities for detection in a video-first ecosystem. *Proceedings of the International AAAI Conference on Web and Social Media, 20(1), 1533-1550, 2026*. https://doi.org/10.1609/icwsm.v20i1.42711
>
> [View paper](https://doi.org/10.1609/icwsm.v20i1.42711)

## Summary

This paper presents the first large-scale computational framework for detecting coordinated inauthentic behavior (CIB) on TikTok, a video-first platform that prior CIB research — centered on text-dominant platforms like Twitter/X, Facebook, and Telegram — has left largely unexamined (PDF p. 1). The authors adapt established network-based coordination detection paradigms to TikTok's multimodal content and distinct interaction mechanics, which lack explicit interaction graphs and rely on video and audio rather than text (PDF p. 2). Analyzing roughly 1.35M election-related videos, they construct user similarity networks from behavioral traces, prune them to isolate dense coordinated clusters, and surface campaign-style amplification, semi-automated content replication, AI-generated voiceovers, and manufactured split-screen formats — while finding that TikTok-native features such as Duet, Stitch, and video replies mostly reflect organic engagement.

## Key Contributions

- First empirical, large-scale computational framework for detecting CIB on TikTok, extending network-based detection to a video-first platform.
- Adapts established Twitter/X methods to TikTok's multimodal structure, adding novel audio (speech) and video similarity traces (PDF p. 4).
- Introduces TikTok-native coordination signatures: watermark reuse, synthetic voice patterns and audio deepfakes, and manufactured split-screen formats (PDF p. 2).
- Documents the emerging role of generative AI in coordination campaigns and argues for multimodal detection (PDF p. 11).
- Highlights an enforcement gap: only a small fraction of suspicious accounts were suspended or removed (PDF p. 2).
- Releases code to support reproducibility and future research on video-first influence operations (PDF p. 1).

## Methods

The study analyzes a subset of ~1.35M TikTok videos posted by 362K unique users between August 1 and October 31, 2024, drawn from a public 2024 U.S. Presidential Election dataset collected via the TikTok Research API, with comments retrieved for ~92% of videos via a third-party crawler (PDF p. 3). The pipeline has three stages: extract behavioral traces, build a similarity network per trace, and prune networks to detect CIB clusters (PDF p. 3). Traces include hashtag sequence, synchronized posting, co-domain, co-duet, co-stitch, co-reply, speech similarity, and video similarity. For most traces, bipartite user–entity graphs are weighted with TF-IDF and projected onto user space using cosine similarity (PDF p. 4). Speech is transcribed with OpenAI Whisper and embedded with a multilingual sentence-transformer; videos are embedded with the ViSiL model, and FAISS enables scalable nearest-neighbor search (PDF p. 4). Pruning uses eigenvector-centrality thresholds (node pruning) and a stricter combined edge-filtering plus node-pruning strategy to prioritize precision (PDF p. 5). Clusters were validated by combining automated analysis with independent manual inspection by two annotators (PDF p. 5). AI-generated voiceovers were identified via mel-spectrogram extraction and DBSCAN clustering (PDF p. 6), and audio authenticity was assessed with the ECAPA-TDNN speaker model against verified recordings from the In the Wild dataset (PDF p. 9).

## Findings

- A fully connected August cluster of 68 accounts shared identical hashtag sequences and a candidate-linked username prefix, posting under five minutes apart with an identical "Team CandidateX" watermark (PDF p. 5, PDF p. 6).
- Over one-third of videos in that hashtag cluster used AI-generated voiceovers, with nine distinct synthetic voice clusters emerging from spectrogram analysis (PDF p. 6).
- A September hashtag cluster used manufactured split-screen videos pairing political debate footage with unrelated visuals (e.g., chocolate-making) to imitate Duets and evade duplication detection; 21 of 68 accounts had auto-generated "user" + numeric usernames (PDF p. 6, PDF p. 7).
- The co-domain trace revealed clusters of candidate-linked usernames posting URLs that redirected to the same landing page promoting a film, with no hashtags and synchronized posting windows (PDF p. 7).
- Synchronous-posting analysis surfaced distinct clusters: political news impersonation, merchandise marketing, stock-market impersonation, and Gaza donation campaigns (PDF p. 7, PDF p. 8).
- Forensic audio analysis showed clear separation (Fisher's ratio ≈ 5.77) between verified and suspect audio, indicating a substantial portion of suspect clips were artificially synthesized (PDF p. 9).
- Coordinated accounts in the video similarity network posted almost exclusively between 6pm and 8pm UTC with a sharp peak at zero-hour posting gaps, unlike organic users (PDF p. 10).
- Low NMI scores across the four coordination networks confirm that even within a single campaign, distinct account subgroups use minimally overlapping tactics (PDF p. 9, PDF p. 10).
- Duet, Stitch, co-reply, and comment-based co-domain and textual similarity signals yielded no compelling coordination evidence, reflecting organic engagement norms (PDF p. 10).
- Detection methods remained robust under simulated 5% and 10% data loss, recovering nearly all coordinated accounts (PDF p. 10).

## Limitations

- Some behavioral signals did not yield CIB-indicative clusters; it is unclear whether this reflects method limitations, lower prevalence, or dataset-specific context (PDF p. 11).
- No single pruning or filtering strategy was consistently effective across all indicators, requiring trace-specific tuning (PDF p. 11).
- The conservative, precision-focused approach provides only a lower bound on CIB prevalence and may miss weaker or emerging signals (PDF p. 11).
- Clusters across indicators were not fully overlapping, and fusion strategies integrating multiple signals remain future work (PDF p. 11).
- TikTok's Research API imposes structural constraints: rate limits, incomplete metadata returns, and inconsistent quota fulfillment (PDF p. 10).

## Connections

This paper extends the network-based, similarity-graph coordination detection tradition to a new platform, making it closely related to other work in the [[coordinated-inauthentic-behavior]] register, including multi-platform and account-level coordination studies such as [[Minici2024-tf]], [[Nizzoli2020-cf]], [[Mannocci2025-ig]], and [[Mannocci2026-kc]]. Its focus on generative-AI voiceovers and audio deepfakes connects to broader discussions of synthetic media in influence operations (e.g., [[Ferrara2026-io]]), while its methodological adaptation to a video-first ecosystem complements computational social-media research on CIB conceptualization and detection such as [[Giglietto2020-9d8acdd7]] and [[Freelon2018-ao]].
