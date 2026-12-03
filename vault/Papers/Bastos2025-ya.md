---
title: "So long twitter, and thanks for all the tweets"
aliases: ["So long twitter, and thanks for all the tweets"]
authors: ["Marco Bastos"]
year: 2026
doi: 10.4324/9781003359524-28
bibtex_key: Bastos2025-ya
topics: [platform-governance-and-data-access, platform-critique-anniversary-essays]
citation_count: 0
open_access: false
source_url: https://doi.org/10.4324/9781003359524-28
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bastos2025-ya.mp3
pdf_available: true
discovery_date: 2025-04-15T00:00:00Z
---

# So long twitter, and thanks for all the tweets

> Bastos, M. (2026). So long twitter, and thanks for all the tweets. *The Routledge Companion to Social Media and Politics*. https://doi.org/10.4324/9781003359524-28
>
> [View paper](https://doi.org/10.4324/9781003359524-28)

## Summary

This chapter is a historical retrospective of Twitter as a research platform before its rebranding to X in July 2023. Bastos argues that Twitter's generous, transparent data-access policies — more than its user base — made it exceptionally influential and over-represented in social-science research, to the point that an entire subfield became known as "Twitter studies" (PDF p. 2). The chapter catalogues the company's suite of APIs (REST, Search, Streaming, Academic, and Compliance) and its curated databases, chiefly the Twitter Moderation Research Consortium (TMRC), then assesses the "post-API era" following Elon Musk's 2022 acquisition. It concludes by weighing whether established research methods can transfer to alternatives like Bluesky and Mastodon, or be preserved through regulation such as the EU's Digital Services Act.

## Key Contributions

- Provides a comprehensive historical catalogue of Twitter's data-access infrastructure — REST, Search, Streaming, Academic, and Compliance APIs — and their research uses.
- Documents the Twitter Moderation Research Consortium (TMRC), tracing its evolution from the 2017–2018 Elections Integrity initiative and the influence operations it covered. (PDF p. 13)
- Reframes the data-access debate by proposing "post-research-API access age" as more precise than "Post API Age," since APIs remain central to the web. (PDF p. 17)
- Assesses the transferability of Twitter research methods to successor platforms and to regulatory regimes such as Article 40 of the EU Digital Services Act. (PDF p. 18)

## Methods

The chapter is a historical literature review and documentation of Twitter's data-access infrastructure prior to the X Corp acquisition (PDF p. 2). It systematically compares Twitter's public APIs by their temporal coverage, latency, and request limits (PDF p. 7), and documents the TMRC database's contents of flagged and removed accounts and influence operations (PDF p. 12).

## Findings

- The APIs carried differing constraints: REST capped users at their 3,200 most recent tweets, Search covered only ~7 days with an 18,000 request limit, and Streaming offered near-real-time data under volume caps. (PDF p. 7)
- The Streaming API's free "spritzer" tier returned 5% of the stream from 2006–2010 and 1% thereafter; higher tiers ("gardenhose"/"decahose" and "firehose") were sold via GNIP. (PDF p. 9)
- The Compliance API uniquely provided a rolling record of removed, blocked, suspended, or deleted content, indicating tweet deletion (decay) rates exceeding 15% of the public stream. (PDF p. 11)
- The final TMRC dataset comprised 115,474 unique accounts, millions of tweets, over a terabyte of media, and spanned 57 influence operations across many countries — including very large operations attributed to China (over 200,000 accounts targeting Hong Kong), Russia, Iran, and Venezuela. (PDF p. 13)
- Access to both the public APIs and the TMRC database was terminated after the ownership transition to Musk, with free API access ending in February 2023. (PDF p. 15)
- Musk's acquisition was associated with increased engagement with contentious posts and growing influence of political-right actors. (PDF p. 16)
- Alternatives differ in openness: Mastodon restricts data collection to single instances via ActivityPub, while Bluesky's AT Protocol offers a radically open, centrally indexed firehose that cannot yet be filtered by keyword. (PDF p. 18)

## Limitations

- Retrospective collection via the Academic API could only return data still present on the platform, excluding deleted users and tweets (orphaned data). (PDF p. 10)
- The REST API's rehydration process was slow and could not recover deleted posts or accounts, nor flag modified posts and metadata. (PDF p. 8)
- The Streaming API worked only proactively, could not retrieve past tweets, lacked Boolean operators, and limited queries to 400 keywords or 5,000 monitored accounts. (PDF p. 10)
- The ephemeral, dynamic nature of social-media data makes it difficult for two researchers to collect identical real-time datasets. (PDF p. 11)

## Connections

This chapter is a natural anchor for the platform-critique anniversary essays on this register, sharing Twitter's open-data legacy and the "post-API" turn as central concerns. It connects most directly to work on data access, scraping, and platform lockdown such as [[Freelon2018-ao]], [[Bruns2019-nr]], and [[McNally2025-dn]] (co-authored by Bastos on public-data regulation), and more broadly to platform-governance scholarship like [[van-Dijck2018-up]] and [[Gillespie2010-as]]; its assessment of Bluesky and Mastodon as successors links it to other post-X platform studies in this collection.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bastos2025-ya.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-so-long-twitter-and-thanks-for-all/id1866587707?i=1000743818635)
