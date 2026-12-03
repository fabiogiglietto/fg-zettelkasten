---
title: "A systematic review of social science studies analyzing social media data, 2010-2024"
aliases: ["A systematic review of social science studies analyzing social media data, 2010-2024"]
authors: ["Kai-Cheng Yang", "Pranav Goel", "Meredith L. Pruden", "Qunfang Wu", "Colby Eagan", "David Lazer", "Deen Freelon"]
year: 2026
doi: 10.31235/osf.io/yexp6_v1
bibtex_key: Yang2026-tq
topics: [platform-governance-and-data-access, computational-methods-for-social-media-research]
citation_count: 1
open_access: false
source_url: https://doi.org/10.31235/osf.io/yexp6_v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Yang2026-tq.mp3
pdf_available: true
discovery_date: 2026-05-09T17:26:23.924172Z
---

# A systematic review of social science studies analyzing social media data, 2010-2024

> Yang, K., Goel, P., Pruden, M. L., Wu, Q., Eagan, C., Lazer, D., & Freelon, D. (2026). A systematic review of social science studies analyzing social media data, 2010-2024. https://doi.org/10.31235/osf.io/yexp6_v1
>
> [View paper](https://doi.org/10.31235/osf.io/yexp6_v1)

## Summary

This paper is a large-scale systematic review of how social scientists have used social media data in empirical research between 2010 and 2024. Drawing on 859,105 publications across 59 top-ranked journals in Communication, Economics, Political Science, Psychology, Sociology and leading interdisciplinary venues, the authors quantify how prevalent social media data use is, which platforms dominate, how usage has shifted over time, and which topics have most benefited. They argue that social media research in the social sciences — long dominated by Twitter/X and Facebook — grew sharply through the 2010s but has plateaued and begun to decline in 2022–2024, a downturn they read as an early signal of the contracting "post-API age" of platform data access. The paper situates its empirical findings against a timeline of platform restrictions (Twitter/X ending free API access, Reddit shutting down Pushshift, Meta retiring CrowdTangle) and warns that the empirical study of real-time sociopolitical phenomena is on the cusp of significant change.

## Key Contributions

- A comprehensive, multi-platform, multi-disciplinary review of empirical social media data use, moving beyond prior Twitter-only and database-reliant studies (PDF p. 3).
- A demonstration that human-in-the-loop LLM annotation can reliably extract structured information from non-standardized publications across disciplines (PDF p. 17).
- Empirical evidence linking platform data-access restrictions to a recent decline in social media research, informing debate over the "post-API age" (PDF p. 13).
- A shared annotation codebook, LLM prompts, and public codebase to support future large-scale meta-analyses (PDF p. 17).

## Methods

The authors examined 2010–2024 scholarship in 59 journals across five social science disciplines plus interdisciplinary journals, focusing on eight major platforms (later seven after excluding Pinterest) (PDF p. 1). They searched journal websites for platform-name mentions, yielding 27,951 matched papers from 859,105 total publications (PDF p. 19). They sampled up to 100 matched papers per journal for 2010–2023 and augmented with 2024 data using a median ratio of 13.58%, producing a final analytical sample of 5,218 papers (PDF p. 21). A two-step human-in-the-loop LLM annotation first identified empirical papers and then social media data usage; o4-mini was selected for its highest accuracy (100% on empirical identification) (PDF p. 22). Population-level counts were estimated by scaling sampled annotations using the ratio of matched to sampled papers per journal-year (PDF p. 23). Research topics were derived from author-supplied Scopus keywords, building a co-occurrence network and applying ensemble Louvain community detection (PDF p. 24).

## Findings

- About 0.78% of all papers in the target journals use social media data for empirical research, rising to 3.15% when excluding interdisciplinary journals, with large cross-disciplinary variation (PDF p. 4).
- Communication journals show the highest usage at 12.86%, followed by Political Science at 5.11%, while Economics (<0.7%) and interdisciplinary journals (<0.3%) are very low (PDF p. 6).
- Twitter/X was used in 50.86% of empirical social media papers and Facebook in 36.28%, making them consistently the top two sources across all disciplines (PDF p. 6).
- Most platforms are under-represented relative to public usage; only Twitter/X is over-represented (21% of Americans use it, yet 50.86% of papers use its data) (PDF p. 7).
- Over 82% of target papers rely on a single platform, showing multi-platform research is rare (PDF p. 7).
- The combined social science time series grew by 235.65% from 2010 to 2024 but plateaued and declined in recent years, especially for Twitter/X and Facebook (PDF p. 8).
- Twitter/X usage shows two spikes (2015–2016 and 2021–2022), likely corresponding to the 2016 and 2020 U.S. elections and the COVID-19 pandemic (PDF p. 9).
- YouTube, Instagram and especially TikTok have shown rising adoption recently, suggesting a shift toward alternative platforms (PDF p. 14).
- COVID-19 is the most frequently studied topic across disciplines, with Economics most concentrated (over 60%) and Communication most evenly distributed (PDF p. 11).
- Web of Science under-reports relevant papers, often capturing less than half of those found via journal website searches (PDF p. 18).

## Limitations

- Coverage is limited to English-language articles and journals, likely producing a Western bias that limits generalizability (PDF p. 15).
- Non-research papers (letters, editorials, book reviews) could not be automatically excluded, inflating total publication counts and making prevalence estimates a conservative lower bound (PDF p. 15).
- The analysis focuses only on empirical research, overlooking essays, letters, and commentaries, and excludes disciplines like Computer Science and health sciences (PDF p. 15).
- Searches relied on main text only and on potentially inconsistent journal-website search functionality, and author keywords may not fully capture research foci (PDF p. 15).
- Pinterest was excluded due to very low inter-rater reliability (0.196) and its rarity in the data (PDF p. 22).

## Connections

This review is a meta-scientific companion to work documenting the "post-API age" and shrinking platform data access, connecting closely to [[Murtfeldt2025-wu]] on the research impact of losing the Twitter/X API and to [[Freelon2024-sc]] and [[Freelon2018-ao]], whose "post-API age" framing it directly extends. Its concern with platform-mediated data access and researcher data infrastructures ties it to platform-governance debates such as those in [[Gillespie2010-as]], [[van-Dijck2018-up]], and [[Bruns2019-nr]], while its methodological reliance on human-in-the-loop LLM annotation aligns with computational-methods work like [[Tornberg2026-lc]]. The findings on data-donation and digital-trace alternatives resonate with [[Ohme2026-nv]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Yang2026-tq.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-the-post-api-age-what-we-lose-when/id1866587707?i=1000769319467)
