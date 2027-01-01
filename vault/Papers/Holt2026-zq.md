---
title: "What Facebook users flag as false news: A mixed-methods investigation of user-reported links"
aliases: ["What Facebook users flag as false news: A mixed-methods investigation of user-reported links"]
authors: ["Anton Elias Holt"]
year: 2026
doi: 10.1080/21670811.2026.2703607
bibtex_key: Holt2026-zq
topics: [information-disorder, algorithmic-platform-governance]
citation_count: 0
open_access: false
source_url: https://doi.org/10.1080/21670811.2026.2703607
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Holt2026-zq.mp3
pdf_available: true
discovery_date: 2026-08-20T12:21:52.011920Z
---

# What Facebook users flag as false news: A mixed-methods investigation of user-reported links

> Holt, A. E. (2026). What Facebook users flag as false news: A mixed-methods investigation of user-reported links. *Digital Journalism*, 1–19. https://doi.org/10.1080/21670811.2026.2703607
>
> [View paper](https://doi.org/10.1080/21670811.2026.2703607)

## Summary

This article asks what kinds of links Facebook users have historically reported as "False News". The question gained urgency with Meta's January 2025 decision to end third-party professional fact-checking in the US in favour of Community Notes and greater reliance on user reports. Using the Meta-created URL Shares dataset, Holt compares user-reported links with links fact-checked as false and with a matched control sample. Users mostly report links that discuss or contextualize polarized political topics, not links that are outright false. Holt argues that reports therefore often register disagreement or strategic flagging, making them an unreliable substitute for professional fact-checking.

## Key Contributions

- Provides a URL-level empirical analysis of what users actually report as false, in a literature that has been largely theoretical, experimental or qualitative.
- Offers evidence directly relevant to the debate over Meta's 2025 moderation changes.
- Uses user reports as a platform-intrinsic signal of "problematic" content. The dataset's reporting data had previously been used only to validate simulated models.
- Extends the evidence beyond the US with a Brazil case, and adds a controlled mainstream-media comparison through the BBC.
- Extends research on demographic engagement patterns, especially age effects, to user-reported content.

## Methods

- **Data:** The URL Shares dataset covers URLs shared publicly on Facebook more than 100 times between January 2017 and November 2022. Because the data are differentially private, noisy cells were filtered to keep only those with statistically certain real interactions (alpha < 0.001).
- **Samples:**
  - *Reported:* 110,224 URLs reported as False News, with a conservative threshold of 20+ real reports implemented through a 44-report query cutoff.
  - *Misinformation:* 28,271 URLs fact-checked as false.
  - *Control:* 200,000 URLs neither reported nor fact-checked, matched by top-share country.
- **Text analysis:** Multilingual texts were machine-translated into English with NLLB-200-3B. Word frequencies and Rank Difference Scores identified common and characteristic terms, complemented by close reading and thematic grouping.
- **Case studies:** One covers links top-shared in Brazil in October 2018, the last month of the election Bolsonaro won and a setting with few fact-checking resources. The other covers BBC News links, representing a high-trust mainstream source.
- **Interaction patterns:** Views, clicks, shares, comments and reactions were summed by age group, normalized per view and visualized as heatmaps.

## Findings

- **Reports and fact-checks capture different content.** The two samples shared 3,446 URLs, equal to 12.2% of the Misinformation sample and 3.1% of the Reported sample.
- **Reporting offers scale but weak precision.** In the Brazil case, reported URLs outnumbered fact-checked false URLs 71:1 (1,568 vs. 22).
- **Brazilian reports centred on the election.** Of the reported links, 994 mentioned Bolsonaro and 462 Haddad. Other themes included electoral processes, corruption and fraud allegations, and WhatsApp smear campaigns.
- **Opposing claims were both flagged.** Reported links included some claiming the contested "gay kit" was real and others saying it was false, which points to politically motivated flagging.
- **Trusted news is not exempt.** The 239 reported BBC links focused more narrowly on politically charged topics such as Trump, Covid-19, vaccines and Kashmir. They were also more negative and sensational than the 301 more diverse, neutral and "evergreen" control links.
- **Engagement differs by age.** Older users engaged more heavily with reported URLs, including through angry reactions and shares without clicks. The two youngest groups clicked control links more than reported ones.
- **Crowd wisdom does not transfer straightforwardly.** Holt attributes the gap between laboratory results and real-world reporting partly to simple aggregation, varied user motivations and coordinated reporting.

## Connections

The paper treats flagging as a "narrow statement of objection", drawing on Gillespie's work. This places it alongside broader scholarship on platform politics and moderation, including [[Gillespie2010-as]] and [[Gillespie2022-jx]]. Its age-related engagement patterns also invite comparison with [[Guess2019-ym]] on who shares fake news on Facebook, while its concern with crowd-based moderation connects to [[Renault2025-uh]] on Community Notes.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Holt2026-zq.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-what-users-actually-flag-as-fake/id1866587707?i=1000785199545)
