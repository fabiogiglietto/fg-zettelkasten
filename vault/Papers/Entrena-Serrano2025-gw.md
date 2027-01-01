---
title: "TikTok's Research API: Problems Without Explanations"
aliases: ["TikTok's Research API: Problems Without Explanations"]
authors: ["Carlos Entrena-Serrano", "Martin Degeling", "Salvatore Romano", "Raziye Buse Çetin"]
year: 2025
doi: 
bibtex_key: Entrena-Serrano2025-gw
topics: [platform-data-access, algorithmic-platform-governance]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2506.09746v2
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Entrena-Serrano2025-gw.mp3
pdf_available: true
discovery_date: 2025-06-15T00:00:00Z
---

# TikTok's Research API: Problems Without Explanations

> Entrena-Serrano, C., Degeling, M., Romano, S., & Çetin, R. B. (2025). TikTok's Research API: Problems Without Explanations. *arXiv [cs.CY]*.
>
> [View paper](http://arxiv.org/abs/2506.09746v2)

## Summary

This AI Forensics report empirically tests the completeness and consistency of TikTok's Research API, which the platform expanded in Europe in July 2023 to comply with the EU Digital Services Act (DSA). Through a combination of data-donation and scraping experiments, the authors demonstrate that a substantial share of publicly available videos — roughly one in eight — cannot be retrieved via the API, with no explanation offered in error messages (p. 3). Non-retrievable content includes TikTok's own company videos, advertisements, and entire excluded accounts (p. 8). The authors conclude that the API is unreliable for independent research and argue that data scraping should be recognized as a legitimate transparency tool and that the European Commission should enforce DSA Article 40 compliance. They assess the API against data-quality criteria (accuracy, completeness, timeliness, consistency, validity) drawn from Daikeler et al. (2024).

## Key Contributions

- Provides empirical evidence quantifying the incompleteness and inconsistency of TikTok's DSA-mandated Research API across data-donation and scraping use cases.
- Identifies and categorizes specific classes of publicly available but non-retrievable content: TikTok company videos, excluded accounts, and advertisements (p. 8).
- Introduces a public dashboard that monitors daily availability of selected videos for ongoing transparency about API functionality (p. 15).
- Argues for the legitimacy of data scraping as a transparency tool and for stronger European Commission enforcement of DSA Article 40.

## Methods

- **Experiment 1:** Started from a donated list of roughly 260,000 TikTok URLs and made API requests to populate video metadata (p. 6).
- The authors scraped TikTok to check whether non-retrievable posts were still publicly available on the platform (p. 7).
- They reverse-engineered the API by testing different batch sizes, including requesting IDs individually to work around corrupted batches and the 1,000 daily call limit (p. 8).
- **Experiment 2:** Collected the first 100 videos on the German For You Page daily for one week (May 14–20, 2025) and tested availability of 10 videos per featured creator on the Research API (p. 14).
- Built a public dashboard performing a daily check on 10 selected high-view videos that were not retrievable over the prior month (p. 15).

## Findings

- From an initial sample of about 260,000 TikToks, metadata for 70,239 could not initially be retrieved (p. 7).
- Of those 70,239 non-retrieved posts, about 36% were not public while 62.7% were publicly available but not retrievable via the API (p. 7).
- The API provided no informative error codes explaining why metadata could not be downloaded (p. 7).
- Batches containing IDs for unavailable posts became corrupted, causing still-public posts in the same batch to also not be returned (p. 8).
- 163 accounts had none of their listed videos retrievable; 73 of these could not be explained by a Canada restriction, including creators who were in fact Canadian despite differing listed regions (p. 10).
- Advertisements, including those with faked usernames or promoted/restricted music, are publicly accessible but not returned by the Research API (p. 12).
- For the original 260k-video donation, roughly 1 in 8 posts (12.46%) could not be analyzed (p. 13).
- In the FYP scraping experiment, all 10 videos were retrievable for 69.3% of creators, while 1.5% of creators had no videos available — including major profiles like @thesun and @barstoolsports (p. 14).
- Dashboard monitoring over one month found the majority of the 10 tested videos were consistently unavailable, with some functionality unavailable since December 2024 (p. 16).

## Limitations

- The report draws no legal conclusions and does not intend to make accusations against the platform; it tests the API in a real-case scenario.
- Testing of remaining posts was interrupted on May 16, 2025, to write the report and was still ongoing.
- For about 21% of videos, the authors could not determine why the API returned no information; a random check did not confirm minors as the sole reason.

## Connections

This report belongs to a growing body of work auditing DSA-mandated data-access infrastructures and defending scraping as a public-interest research method; it connects closely to platform-transparency and API-reliability critiques such as [[Rieder2025-ju]], [[Rieder2026-pp]], [[Ober2026-vd]], and Davin2026 — more precisely [[Bruns2025-fz]] and [[Freelon2018-ao]] on the politics of API access and the turn toward scraping. Its focus on TikTok specifically overlaps with trace-data work like [[Votta2025-xz]] and [[Pierri2026-ib]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Entrena-Serrano2025-gw.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-when-platforms-give-researchers/id1866587707?i=1000810442140)
