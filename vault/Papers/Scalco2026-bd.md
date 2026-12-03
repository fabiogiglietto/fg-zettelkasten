---
title: "How to detect information voids using longitudinal data from social media and web searches"
aliases: ["How to detect information voids using longitudinal data from social media and web searches"]
authors: ["Irene Scalco", "Francesco Gesualdo", "Roy Cerqueti", "Matteo Cinelli"]
year: 2026
doi: 
bibtex_key: Scalco2026-bd
topics: [information-disorder, health-information-online]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2602.15476v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Scalco2026-bd.mp3
pdf_available: true
discovery_date: 2026-02-22T07:52:03.950374Z
---

# How to detect information voids using longitudinal data from social media and web searches

> Scalco, I., Gesualdo, F., Cerqueti, R., & Cinelli, M. (2026). How to detect information voids using longitudinal data from social media and web searches. *arXiv [cs.CY]*.
>
> [View paper](http://arxiv.org/abs/2602.15476v1)

## Summary

This paper proposes a quantitative, reproducible data-science pipeline for detecting and measuring "information voids"—periods when reliable content on a topic is scarce relative to public demand. Conceptualising the online information ecosystem as a market governed by information supply and demand, the authors compute an "information delta" (rescaled supply minus rescaled demand) and apply time-series anomaly detection to classify the ecosystem into five regimes ranging from void to overabundance (PDF p. 2). Applying the method to COVID-19 vaccine discourse across six European countries from January 2020 to April 2021, they show that information voids coincide with sensitive events, persist longer than periods of overabundance, and are associated with reduced circulation of high-quality content and increased prevalence of misinformation (PDF p. 1). The work positions its macroscopic, quantitative approach as complementary to prior user-centred and qualitative, expert-driven social-listening methods.

## Key Contributions

- A replicable quantitative data-science pipeline for detecting and quantifying information voids and overabundance from longitudinal social media and web-search data.
- A five-regime classification of the information ecosystem—Void, Lack, Balance, Abundance, Overabundance—grounded in supply–demand imbalance (PDF p. 6).
- Empirical evidence linking information voids to reduced high-quality content and increased misinformation prevalence, supporting a macroscopic mechanistic view of misinformation emergence (PDF p. 1).
- A quantitative layer that can be integrated into existing infodemic management and risk-communication frameworks to prioritise the timing of institutional communication (PDF p. 16).

## Methods

Information demand is proxied by Wikipedia page-views and Google Trends, while supply is proxied by Facebook and Twitter posts and online news articles from GDELT (PDF p. 2). Each time series is rescaled by its arithmetic mean to enable comparison across heterogeneous sources, after which the information delta is computed as rescaled supply minus rescaled demand (PDF p. 5). Anomalies in the delta series are detected by applying STL (Seasonal–Trend decomposition using Loess) and flagging outliers in the remainder component via the interquartile-range criterion (PDF p. 6, p. 18). The pipeline was first validated on synthetic Gaussian time series with randomly injected anomalies ranging from +1 to +15 standard deviations, repeated ten times per level (PDF p. 7). The case study covers six countries (Denmark, France, Germany, Italy, Spain, UK) and five vaccine brands, using keyword-based searches, with source credibility assessed by matching posted URL domains to NewsGuard credibility scores (0–100) (PDF p. 8, p. 14).

## Findings

- On synthetic data, the model reliably detects larger anomalies, achieving mean precision above 90% for anomaly levels above 6σ and F1 above 0.68 above 9σ (PDF p. 8).
- Sensitive events—the vaccine rollout, EMA Moderna authorisation, and AstraZeneca suspension—produced immediate imbalances between demand and supply (PDF p. 3).
- Negative anomalies (information voids) generally showed higher concentration and frequency than positive ones around vaccine-campaign onset (PDF p. 12).
- The longest information voids reached 29 consecutive days, while the longest overabundance periods were shorter (e.g., 26 days on Twitter), revealing an asymmetry in how slowly the ecosystem rebalances after demand spikes versus excess production (PDF p. 12).
- During information voids, highly credible content (NewsGuard score 100) dropped substantially (e.g., from 33.68% to 20.84% on Facebook) while misinformation content (score below 39) rose on both platforms (PDF p. 15).

## Limitations

- The dataset is not fully representative of the general public in terms of demographics, interests, and behaviours (PDF p. 16).
- Information was also disseminated through traditional media and alternative online platforms not captured by the chosen proxies (PDF p. 16).
- The study establishes an association but not a causal link between information voids and increases in misinformation (PDF p. 16).
- The online information ecosystem is only one avenue through which individuals access news and form opinions (PDF p. 16).

## Connections

This paper sits within the health-information and infodemic literature on how scarce reliable supply enables misinformation, offering a macroscopic, supply–demand counterpoint to the user-centred susceptibility work exemplified by [[Pennycook2021-jq]] and [[van-der-Linden2026-jt]]. Its claim that misinformation spreads faster and farther than reliable content connects to the virality dynamics documented in [[Vosoughi2018-at]], while its concern with aggregate harm and the scope of misinformation exposure engages the measurement debates in [[Budak2024-ef]] and [[Allen2024-av]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Scalco2026-bd.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-information-voids-where-misinformation/id1866587707?i=1000750869311)
