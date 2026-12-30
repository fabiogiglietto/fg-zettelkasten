---
title: "Connective action and digital repression during China’s COVID-19 protests: a computational analysis of multilingual coordinated activity on Twitter"
aliases: ["Connective action and digital repression during China’s COVID-19 protests: a computational analysis of multilingual coordinated activity on Twitter"]
authors: ["Aytalina Kulichkina", "Paul Balluff", "Nicola Righetti", "Annie Waldherr"]
year: 2026
doi: 10.1140/epjds/s13688-026-00637-2
bibtex_key: Kulichkina2026-zk
topics: [coordinated-behaviour, deceptive-information-operations]
citation_count: 3
open_access: false
source_url: https://doi.org/10.1140/epjds/s13688-026-00637-2
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Kulichkina2026-zk.mp3
pdf_available: true
discovery_date: 2026-03-14T09:23:35.278524Z
---

# Connective action and digital repression during China’s COVID-19 protests: a computational analysis of multilingual coordinated activity on Twitter

> Kulichkina, A., Balluff, P., Righetti, N., & Waldherr, A. (2026). Connective action and digital repression during China’s COVID-19 protests: a computational analysis of multilingual coordinated activity on Twitter. *EPJ Data Science*, *15*, 1–25. https://doi.org/10.1140/epjds/s13688-026-00637-2
>
> [View paper](https://doi.org/10.1140/epjds/s13688-026-00637-2)

## Summary

This paper studies coordinated communication on Twitter during the late-November 2022 COVID-19 protests in China, when citizens used VPNs to bypass domestic censorship and express dissent while opponents flooded the platform with counter-narratives. Using a co-retweet coordination detection algorithm and topic modeling across simplified Chinese, traditional Chinese, and English, the authors identified over 13,000 accounts engaged in hundreds of thousands of coordinated sharing instances. They classify coordinated content as either protest-supporting (leadership-critical, policy-critical, descriptive) or repression-supporting (government propaganda, distracting information, demoralizing content), grounded in Toepfl's theory of authoritarian publics and Earl et al.'s digital repression typology. Their central argument is that coordination is not inherently malicious: it served both protesters seeking amplification and actors seeking to suppress dissent, with protest amplification concentrated in simplified Chinese and repression efforts targeting English-speaking international audiences.

## Key Contributions

- Extends the digital repression typology by identifying **demoralizing content** as a distinct form of covert information channeling aimed at delegitimizing protests and deterring engagement (p. 17).
- Introduces a methodological framework combining coordinated behavior detection with topic modeling to separate protest- and repression-related content.
- Integrates the theory of authoritarian publics with the concept of digital repression to analyze protest-repression dynamics across multiple languages.
- Demonstrates that digital repression can transcend borders on global platforms, targeting international English-speaking audiences to reduce foreign support.

## Methods

The authors collected over 12 million protest-related tweets via Twitter API v2 and the `academictwitteR` package, applying 61 keyword terms across simplified Chinese, traditional Chinese, and English from November 25 to December 19 (p. 7). Coordination was operationalized as repetitive co-retweeting — tweets co-retweeted at least twice within 120 seconds — using the `CooRTweet` package with a minimum edge weight at the 99.5th percentile. A Computational Grounded Theory approach combined BERTopic topic modeling with iterative qualitative interpretation (p. 8): the model clustered 30,886 unique coordinated tweets into 161 topics, which two language-proficient authors independently tagged from representative and high-probability tweets. Topic categorization was validated on a 5% random sample, and community detection used the Louvain algorithm alongside dictionary-based language classification (p. 9).

## Findings

- Nine percent of tweets captured during the protests were retweets amplified by accounts engaged in coordinated behavior, with simplified Chinese the most coordinated language (p. 10).
- Policy-critical tweets formed the largest category, reflecting coordinated amplification of dissatisfaction with COVID-19 policies.
- Accounts posting demoralizing content and distracting information were significantly younger than those associated with other topic categories.
- A chi-square test confirmed demoralizing content was strongly overrepresented in English and underrepresented in Chinese, while descriptive content was overrepresented in simplified Chinese (p. 14).
- The ten largest communities accounted for roughly 85.4% of all co-retweets, each centered on one language and one goal — either supporting protests or promoting repression.
- Distracting information had the shortest retweet delays, while demoralizing content reactivated older material during protest peaks, differing from typical commercial spam dynamics.
- Under favorable crisis conditions, typically silent leadership-critical publics surfaced and amplified critical discourse.

## Limitations

- The sample lacks deleted tweets — particularly those removed in the first three days of protests — and may miss self-censored content.
- The analysis is limited to a single platform, representing only one segment of a fragmented communication ecology.
- Data collection relied on a comprehensive but not exhaustive keyword list, potentially excluding image- or video-heavy protest tweets.
- Operationalization focused only on co-retweeting, overlooking other coordination forms such as URL sharing, hashtag co-use, or coordinated replies.
- The study makes no definitive claims about who organized protest or repression, speaking to effects rather than attribution.
- The analysis works at the tweet- and retweet-level rather than through systematic account-level profiling of coordinated actors.

## Connections

This paper's reframing of coordination as a neutral mechanism — serving both dissenters and repressors rather than being inherently inauthentic — connects to broader methodological work on coordinated behavior detection such as [[Nizzoli2020-cf]], [[Keller2019-nk]], and [[Starbird2019-qv]]. Its use of co-retweet coordination detection and community analysis situates it alongside the Giglietto line of coordinated link-sharing research (e.g. [[Giglietto2020-9d8acdd7]], [[Giglietto2022-0e951ac5]]), while its focus on connective action in an authoritarian context links to [[Benkler2018-lw]] and platform-governance framings like [[Klinger2023-qu]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Kulichkina2026-zk.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-when-protesters-and-censors-both/id1866587707?i=1000808859489)
