---
title: "TikTok's Research API: Problems Without Explanations"
aliases: ["TikTok's Research API: Problems Without Explanations"]
authors: ["Carlos Entrena-Serrano", "Martin Degeling", "Salvatore Romano", "Raziye Buse Çetin"]
year: 2025
doi: 
bibtex_key: Entrena-Serrano2025-gw
topics: [platform-governance-and-data-access]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2506.09746v2
podcast_url: 
pdf_available: true
discovery_date: 2025-06-15T00:00:00Z
---

# TikTok's Research API: Problems Without Explanations

> Entrena-Serrano, C., Degeling, M., Romano, S., & Çetin, R. B. (2025). TikTok's Research API: Problems Without Explanations. *arXiv [cs.CY]*.
>
> [View paper](http://arxiv.org/abs/2506.09746v2)

## Summary

This report from AI Forensics empirically tests the completeness and consistency of TikTok's Research API, which the platform expanded across Europe in July 2023 in response to the EU Digital Services Act (DSA) and its Article 40 data-access provisions (PDF p. 4). Using data-donation and scraping experiments, the authors show that a substantial share of publicly available videos cannot be retrieved through the API — roughly one in eight posts in a large data-donation sample — with no informative error messages explaining the omissions (PDF p. 3). They conclude that the API is unreliable for independent research, particularly for data-donation-based algorithm audits and platform accountability work, and argue that data scraping should be recognized as a legitimate transparency tool while the European Commission enforces DSA Article 40 compliance (PDF p. 17).

## Key Contributions

- Provides empirical evidence quantifying the incompleteness and inconsistency of TikTok's DSA-mandated Research API across data-donation and scraping use cases.
- Identifies and categorizes specific classes of publicly available but non-retrievable content: TikTok company videos, excluded accounts, and advertisements (PDF p. 8).
- Introduces a public dashboard that monitors daily availability of selected high-view videos to provide ongoing transparency about API functionality (PDF p. 15).
- Argues for the legitimacy of data scraping as a transparency tool and for stronger European Commission enforcement of DSA Article 40 (PDF p. 17).

## Methods

The authors assess data quality using intrinsic criteria (accuracy, completeness, timeliness, consistency, validity) drawn from Daikeler et al. (2024) (PDF p. 5). **Experiment 1** began with roughly 260,000 TikTok URLs from donated data and made API requests to populate video metadata (PDF p. 6). When metadata could not be retrieved, they scraped TikTok to check whether posts were still publicly available (PDF p. 7). They also reverse-engineered the API by testing batch sizes — including requesting IDs individually to work around "corrupted" batches and the 1,000 daily call limit (PDF p. 8). **Experiment 2** collected the first 100 videos on the German For You Page daily for one week (May 14–20, 2025) and tested the availability of 10 videos per featured creator through the Research API (PDF p. 14). Finally, they built a public dashboard performing a daily availability check on 10 selected high-view videos that had been non-retrievable over the prior month (PDF p. 15).

## Findings

- From an initial sample of about 260,000 TikToks, metadata for 70,239 could not initially be retrieved (PDF p. 7).
- Of those 70,239 posts, about 36% were not public (deleted, private, or friends-only), while 62.7% were publicly available but not retrievable via the API (PDF p. 7).
- The API provided no informative error codes explaining why metadata could not be downloaded (PDF p. 7).
- Batches containing IDs for unavailable posts became "corrupted," causing still-public posts in the same batch to also go unreturned (PDF p. 8).
- 163 accounts had none of their listed videos retrievable; 73 of these could not be explained by the documented Canada restriction, including creators who were in fact Canadian despite differing listed regions (PDF p. 10).
- TikTok company videos (e.g., CEO Shou Zi Chew's 30M-view response to the US ban bill) were consistently unavailable (PDF p. 9).
- Advertisements, including those with faked usernames or promoted/restricted music, are publicly accessible but not returned by the research API (PDF p. 12).
- For the original 260k-video data donation, roughly 1 in 8 posts (12.46%) could not be analyzed (PDF p. 13).
- In the FYP scraping experiment, all 10 videos were retrievable for 69.3% of creators, while 1.5% had no videos available, including major profiles like @thesun and @barstoolsports (PDF p. 14).
- Dashboard monitoring over one month found the majority of the 10 tested videos consistently unavailable, with some functionality unavailable since December 2024 (PDF p. 16).

## Limitations

- The report draws no legal conclusions and is not intended to accuse the platform, but to test the API in a real-case scenario (PDF p. 4).
- Testing of the remaining posts was interrupted on May 16, 2025, to write the report and was still ongoing (PDF p. 8).
- For about 21% of non-retrievable videos, the authors could not determine why the API returned no information; a random check did not confirm minors as the sole reason (PDF p. 13).

## Connections

This paper is an empirical API audit within the broader debate over DSA-mandated platform data access, speaking directly to work defending scraping as a public-interest transparency tool and critiquing the reliability of official platform APIs, including [[Freelon2018-ao]], [[Davies2026-?]]. It complements other TikTok Research API audits and DSA Article 40 compliance studies such as [[Rieder2025-ju]], [[Rieder2026-pp]], and [[Votta2025-xz]], which likewise scrutinize the gap between platforms' transparency claims and the completeness of the data they actually disclose.
