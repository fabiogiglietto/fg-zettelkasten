---
title: "Platform polarization. Do alternative platforms drive discursive polarization?"
aliases: ["Platform polarization. Do alternative platforms drive discursive polarization?"]
authors: ["Kristensen, Jakob Bæk", "Kristensen, Jakob Bæk"]
year: 2025
doi: 
bibtex_key: Kristensen2025-ni
topics: [political-polarization-and-partisanship, computational-methods-and-tools]
citation_count: 0
open_access: false
source_url: https://scholar.google.com/scholar?q=Platform%20polarization.%20Do%20alternative%20platforms%20drive%20discursive%20polarization%3F
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Kristensen2025-ni.mp3
pdf_available: true
discovery_date: 2025-01-01T00:00:00Z
---

# Platform polarization. Do alternative platforms drive discursive polarization?

> Kristensen, J. B., & Kristensen, J. B. (2025). Platform polarization. Do alternative platforms drive discursive polarization?. *Comun. Politica*.
>
> [View paper](https://scholar.google.com/scholar?q=Platform%20polarization.%20Do%20alternative%20platforms%20drive%20discursive%20polarization%3F)

## Summary

This paper asks whether alternative platforms — those characterized by low content moderation and high anonymity — drive *discursive* polarization relative to mainstream platforms. Studying German political discourse between 2019 and 2022, Kristensen compares posts that share the *same URL* across mainstream (Facebook, Twitter/X, Reddit) and alternative (Telegram, Gab, Vkontakte, 4Chan) platforms, treating differences in how the same link is discussed as explicit instances of discursive polarization (p. 4). Using an LLM-assisted, strictly comparative classification scheme, it distinguishes three forms of polarization — ideological, affective, and factual belief — and finds that affective and especially factual belief polarization are predominantly driven by alternative platforms, with factual belief polarization surging during the COVID-19 pandemic (p. 2). The analysis further argues that alignment with problematic or hyper-partisan external sources, rather than dismissal of mainstream ones, is the stronger driver, and that platform-driven polarization is only weakly tied to user engagement.

## Key Contributions

- Directly compares discourse around the *same URL* across multiple alternative and mainstream platforms, advancing cross-platform polarization research.
- Introduces **factual belief polarization** as a distinct category alongside ideological and affective polarization within a discursive polarization framework.
- Demonstrates a novel, strictly comparative LLM-assisted classification method designed to reduce the bias of nominal or numerical rating scales (p. 10).
- Shows that polarization driven by alternative platforms can become *entrenched* after major events (e.g. the pandemic) rather than remaining stable or transient.
- Reveals that alignment with external problematic sources, not dismissal of mainstream sources, drives polarization.

## Methods

- Collected ~50 million posts across seven platforms from ~138,000 public accounts that had shared German alternative news, covering 2019–2022 (p. 9).
- Drew a systematic random sample of 20,000 URLs appearing on at least three platforms, yielding ~1.3 million posts for comparison (p. 9).
- Fine-tuned an OpenAI GPT-4o-mini model to perform strictly *comparative* classification of post pairs sharing the same URL, flagging ideological, affective, or factual belief polarization across ~2.5 million pairs; the comparative design draws on judgment research showing comparative evaluations are less biased than nominal or numerical scales (p. 10).
- Used a multilevel (mixed-effects) OLS regression with platform as the grouping variable, polarization outcomes as predictors, and source type as a control to test engagement effects (p. 12).
- Assessed reliability via machine–machine (Krippendorff's α = 0.91) and machine–human (α = 0.80) agreement (p. 13).

## Findings

- Affective (H2B) and factual belief (H2C) polarization were confirmed as driven by alternative platforms, while ideological polarization (H2A) was slightly higher on mainstream platforms (p. 14).
- Across all platforms, the most common outcome was *no* significant polarization (p. 15).
- Factual belief polarization on alternative platforms surged sharply from April 2020, coinciding with pandemic lockdowns, confirming H1 (p. 15).
- Problematic content drove factual belief polarization more strongly than mainstream news, so H3 (no variation across source types) was rejected (p. 18).
- Factual belief polarization from alternative platforms was only a weak predictor of user engagement (partially confirming H4); mainstream media links were the strongest engagement predictor (p. 18).
- Gab and Vkontakte were more associated with affective polarization; Telegram and Vkontakte with factual belief polarization; 4Chan drove the least (p. 15).

## Limitations

- LLM-assisted classification is inexact, and the lower machine–human agreement (α = 0.80), based on a small sample, casts doubt on generalizability (p. 21).
- Telegram dominates the overall results, limiting balanced platform representation (p. 21).
- Results should not be read as evidence that alternative platforms *causally* produce polarization (p. 21).

## Connections

This paper sits within the research on alternative and hyper-partisan media ecosystems and their relation to polarization, connecting to work like [[Heft2021-ky]] on alternative news infrastructures and [[Esau2025-tf]], whose notion of destructive polarization it explicitly builds on. Its cross-platform, same-URL comparative design speaks to studies of cross-platform information flows such as [[Freelon2024-sc]] and [[Bruns2025-fz]], while its LLM-assisted comparative classification method relates to the computational-methods strand represented by [[Balluff2026-if]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Kristensen2025-ni.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
