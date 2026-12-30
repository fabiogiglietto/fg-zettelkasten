---
title: "So Long Twitter, and Thanks for All the Tweets"
aliases: ["So Long Twitter, and Thanks for All the Tweets"]
authors: ["Marco Bastos"]
year: 2026
doi: 10.4324/9781003359524-28
bibtex_key: Bastos2026-qs
supersedes: Bastos2025-ya
topics: [platform-data-access, platform-critique-anniversary-essays]
citation_count: 0
open_access: false
source_url: https://doi.org/10.4324/9781003359524-28
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bastos2026-qs.mp3
pdf_available: true
discovery_date: 2026-12-04T07:27:04.866064Z
---

# So Long Twitter, and Thanks for All the Tweets

> Bastos, M. (2026). So Long Twitter, and Thanks for All the Tweets. *The Routledge Companion to Social Media and Politics*. https://doi.org/10.4324/9781003359524-28
>
> [View paper](https://doi.org/10.4324/9781003359524-28)

## Summary

This chapter is a historical retrospective on Twitter as a research infrastructure before its rebranding as X in July 2023. Bastos argues that it was the relative ease of Twitter's data access, more than its user base, that made the platform exceptionally influential in and over-represented within social science and political communication research — scholarship so prevalent it became known as "Twitter studies" (p. 2). The chapter catalogues the suite of APIs (REST, Search, Streaming, Academic, and Compliance) and curated databases (notably the Twitter Moderation Research Consortium) that made Twitter uniquely open, documents how Elon Musk's acquisition and the February 2023 API lockdown ended this era, and assesses whether "Twitter research" methods transfer to what others have called the "post-API age." Bastos reframes that notion as a "post-research-API access age" and ends by looking to Bluesky and the EU's Digital Services Act as possible routes back to transparent, scalable access.

## Key Contributions

- Consolidated historical account of Twitter's full suite of research-relevant APIs (REST, Search, Streaming, Academic, Compliance) and their technical limitations.
- Documentation of the Twitter Moderation Research Consortium (TMRC) and its evolution from the Elections Integrity initiative into an irreplaceable database for content-moderation and disinformation research (p. 13).
- Reframing of the "Post API Age" as a "post-research-API access age," clarifying that APIs remain central to the social web even as researcher access has narrowed (p. 17).
- Assessment of the transferability of Twitter research methods to alternatives (Mastodon, Bluesky) and to emerging regulatory frameworks such as the DSA.

## Methods

The chapter is a historical and conceptual review, confined to the period before the X Corp acquisition, of Twitter's data-access offerings and the scholarship built upon them (p. 2). It surveys and compares the technical characteristics of each API — temporal coverage, latency, and request limits (p. 7) — and documents curated databases, including the Compliance API and the TMRC and their characteristics (p. 12).

## Findings

- The initial 2006 Developer API provided near-unlimited access for whitelisted users, limited mainly by latency during data-intensive tasks (p. 6).
- The REST API capped access at a user's 3,200 most recent tweets, and the Search API was limited to roughly the past 7 days with incomplete indexing and a stringent request limit (p. 7).
- The Streaming API returned matching tweets only if they stayed under 1% (spritzer), 10% (gardenhose), or 100% (firehose) of the public stream, and worked only proactively (p. 6).
- The Academic API via Twitter API v2 enabled access to the full historical tweet archive — a long-standing challenge for researchers (p. 10).
- The Compliance API uniquely recorded content removals and indicated that tweet deletion (decay) exceeded 15% of the entire public stream (p. 11).
- The TMRC's final dataset included 115,474 unique accounts, millions of tweets, and over a terabyte of removed media tied to 57 influence operations (p. 13).
- In February 2023, Twitter ceased free access to APIs v2 and v1.1 and introduced paid tiers that rendered many prior use cases financially prohibitive (p. 15).
- Musk's acquisition was associated with increased engagement with contentious content and the rising influence of the political right (p. 16).
- Bluesky's AT Protocol offers a radically open firehose reminiscent of early Twitter, though it currently cannot be filtered by keyword, hashtag, or username (p. 18).
- Article 40 of the EU's Digital Services Act mandates that vetted researchers be able to request data from very large platforms, potentially establishing a right to API-like access (p. 18).

## Limitations

- Retrospective and rehydration-based collection could not retrieve deleted posts, suspended accounts, or modified posts and metadata, producing orphaned data.
- The Streaming API worked only proactively, subjected high-volume queries to sampling, and limited monitoring to 400 keywords or 5,000 accounts without Boolean operators.
- The Compliance API was never a public API and was only briefly made available to researchers during the COVID-19 pandemic.
- Alternative methods such as web scraping cannot replace APIs in scalability, metadata richness, or reproducibility.

## Connections

This paper is a cornerstone of the platform-critique and data-access literature it shares a register with, directly engaging Freelon's "post-API age" framing [[Freelon2018-ao]] and Bruns's work on the social media data lockdown [[Bruns2019-nr]]. Its account of the TMRC and content-moderation data speaks to work on alternative and emerging platforms such as Bluesky and Mastodon migration — see [[Bruns2026-yv]], [[Tornberg2026-im]], and [[Rauchfleisch2026-fa]] — while its advocacy for DSA Article 40 oversight links it to studies of vetted-researcher access and platform governance such as [[Rieder2025-ju]] and [[Lukito2026-nb]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bastos2026-qs.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-how-twitters-api-shaped-a-decade/id1866587707?i=1000805887188)
