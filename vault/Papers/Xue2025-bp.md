---
title: "Facts or Feelings? Leveraging Emotionality as a Fact-Checking Strategy on Social Media in the United States"
aliases: ["Facts or Feelings? Leveraging Emotionality as a Fact-Checking Strategy on Social Media in the United States"]
authors: ["Haoning Xue", "Jingwen Zhang", "Xinzhi Zhang"]
year: 2025
doi: 10.1177/20563051251318172
bibtex_key: Xue2025-bp
topics: [information-disorder, news-engagement-media-system]
citation_count: 4
open_access: false
source_url: https://doi.org/10.1177/20563051251318172
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Xue2025-bp.mp3
pdf_available: true
discovery_date: 2026-12-04T07:27:04.865860Z
---

# Facts or Feelings? Leveraging Emotionality as a Fact-Checking Strategy on Social Media in the United States

> Xue, H., Zhang, J., & Zhang, X. (2025). Facts or Feelings? Leveraging Emotionality as a Fact-Checking Strategy on Social Media in the United States. *Social Media + Society*, *11*, 20563051251318172. https://doi.org/10.1177/20563051251318172
>
> [View paper](https://doi.org/10.1177/20563051251318172)

## Summary

This paper investigates the use of emotional language — "emotionality" — in fact-checking posts on social media and its consequences for public engagement and public sentiment toward fact-checked targets. Analyzing 49,270 fact-checking posts and 525,604 comments from 10 U.S. IFCN-verified fact-checking organizations on Facebook between 2017 and 2022, the authors document an "emotional turn" in fact-checking language and probe its downstream effects. Their central tension is that emotionality boosts visibility but may undermine the core epistemic goal of fact-checking: while emotional posts draw more engagement, they are negatively associated with public sentiment toward fact-checked targets — even when the checked claims are verified as true. The authors frame this as a spillover effect that risks compromising fact-checking effectiveness in pursuit of reach (p. 1).

## Key Contributions

- Assembles what the authors describe as the most comprehensive fact-checking dataset to date, combining posts and comments across five years and 10 organizations.
- Introduces entity-targeted sentiment analysis to assess public sentiment toward specific fact-checked targets rather than overall comment sentiment.
- Documents an "emotional turn" and a negativity bias in fact-checking language, extending journalism theory into the fact-checking context (p. 2).
- Reveals an unintended spillover effect whereby emotionality lowers sentiment even toward truthful claims, with implications for fact-checking practice and policy.

## Methods

Fact-checking posts were collected from CrowdTangle for 10 U.S. IFCN-verified organizations on Facebook, filtered by URL keywords to identify fact-checking content over October 2017 to October 2022 (p. 4). Up to the top 25 most relevant comments per post were scraped using Facepager, yielding 525,604 comments (p. 6). Emotionality was operationalized as sentiment magnitude computed via the Google Cloud Natural Language API, measured from 0 to positive infinity regardless of valence. Fact-checking labels and topic hashtags were scraped with Beautiful Soup and hand-annotated by two trained research assistants with acceptable intercoder reliability (p. 6). Public sentiment toward fact-checked targets was measured via entity-targeted sentiment analysis, defining targets as entities appearing in both posts and their comments (p. 7). Negative binomial regression modeled engagement, while linear regressions tested sentiment and emotionality–veracity relations, controlling for post length, posting time, and follower count (p. 8).

## Findings

- Emotionality in fact-checking posts rose approximately 13.5% over the study period, with spikes around elections and the COVID-19 outbreak (p. 8).
- Editorial fact-checkers used higher emotionality than independent fact-checkers (p. 9).
- Emotionality was positively associated with overall engagement and with nearly all nine individual engagement metrics (p. 9).
- Emotionality was negatively associated with public sentiment toward fact-checked targets across models (p. 9).
- Fact-checked false information carried more emotionality than true, mixture, or unknown information, reflecting a negativity bias (p. 2, p. 9).
- The negative sentiment association held for both true and false fact-checked information, while emotionality was positively associated with sentiment only for unknown information (p. 9).

## Limitations

- Public engagement is operationalized only through Facebook reception-oriented metrics, omitting production-oriented engagement.
- Entity-targeted sentiment scores do not fully capture attitudinal nuance or contextual meaning in comments.
- The data distribution is imbalanced, with findings predominantly influenced by independent organizations such as Snopes.com and by skewed veracity label counts.
- The study is observational and correlational, not causal; experiments are needed to establish causal effects.

## Connections

This study sits within the fact-checking and message-intervention literature, complementing work on how corrections and emotional framing shape audience response such as [[Cazzamatta2026-lo]] and [[Sbaraini-Fontes2026-cw]]. Its emphasis on affective language and the spread of emotionally charged content links to research on sharing dynamics and engagement, including [[Vosoughi2018-at]] and [[Osmundsen2021-et]], while its concern with the limits of correction effectiveness connects to debunking and inoculation scholarship like [[Pennycook2021-jq]] and [[van-der-Linden2026-jt]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Xue2025-bp.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-when-fact-checkers-lean-into-feelings/id1866587707?i=1000806623550)
