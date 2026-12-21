---
title: "Language Disparities in Moderation Workforce Allocation by Social Media Platforms"
aliases: ["Language Disparities in Moderation Workforce Allocation by Social Media Platforms"]
authors: ["Manuel Tonneau", "Diyi Liu", "Ryan McGrady", "Kevin Zheng", "Ralph Schroeder", "Ethan Zuckerman", "Scott Hale"]
year: 2025
doi: 10.31235/osf.io/amfws
bibtex_key: Tonneau2025-bv
topics: [platform-governance-and-data-access, platform-critique-anniversary-essays]
citation_count: 0
open_access: false
source_url: https://doi.org/10.31235/osf.io/amfws
podcast_url: 
pdf_available: true
discovery_date: 2025-08-15T00:00:00Z
---

# Language Disparities in Moderation Workforce Allocation by Social Media Platforms

> Tonneau, M., Liu, D., McGrady, R., Zheng, K., Schroeder, R., Zuckerman, E., & Hale, S. (2025). Language Disparities in Moderation Workforce Allocation by Social Media Platforms. https://doi.org/10.31235/osf.io/amfws
>
> [View paper](https://doi.org/10.31235/osf.io/amfws)

## Summary

This paper presents the first comparative empirical analysis of how six major social media platforms — YouTube, Meta, TikTok, Twitter/X, Snapchat, and LinkedIn — allocate human content moderators across languages. Drawing on transparency data mandated by the EU's Digital Services Act (DSA), the authors document substantial cross-lingual disparities in both language coverage and moderator-to-content ratios. They find that millions of EU users on smaller platforms post in languages with no human oversight, and that even where moderators exist, languages predominantly spoken in the Global South — Spanish, Portuguese, and Arabic — receive proportionally fewer moderators than English. The paper argues that DSA transparency, while a pivotal advance, is currently insufficient for independent assessment, and calls for more meaningful, globally inclusive reporting requirements.

## Key Contributions

- First comparative empirical analysis of cross-lingual moderator workforce allocation across six major DSA-regulated platforms.
- A novel methodology combining DSA transparency disclosures with independently constructed, calibrated content-volume estimates to normalize moderator counts per language.
- Quantification of how many EU users are left without moderation in their national language on specific platforms.
- Empirical evidence extending and nuancing prior reports (e.g., the Haugen disclosures and Global Witness) about platform underinvestment in non-English moderation.
- Concrete policy recommendations: requiring platforms to report content volume per language, moderator workload capacity, and harmful-content prevalence, and to extend transparency obligations beyond the EU.

## Methods

The authors collected moderator counts per language from DSA-mandated transparency reports (Summer 2023 to Fall 2024) for the six platforms, averaging counts across reporting periods and treating non-reported EU languages as having zero moderators. To enable fair comparison, they normalized moderator counts by content volume per language using independent representative datasets: the TwitterDay dataset (375 million tweets from September 21, 2022) for Twitter/X and a random sample of 25,953 YouTube videos for YouTube. Language identification on tweet text and video titles/descriptions used fastText, with inference scores calibrated via isotonic regression against native-speaker annotations. Bootstrap resampling (1,000 samples) estimated expected post/video counts per language with confidence intervals. Twitter/X user self-reported locations were mapped to countries via the Google Geocoding API, and DSA-reported EU country-level user counts were used to estimate how many users lack moderators for their national language.

## Findings

- YouTube, Meta, and TikTok have moderators for nearly all EU official languages, while Twitter/X, LinkedIn, and Snapchat have multiple blind spots, especially in Southern, Eastern, and Northern Europe.
- Roughly 16 million EU-based Twitter/X users (14% of its EU base), 8 million LinkedIn users (16%), and 7 million Snapchat users (7%) have no moderators for their national language.
- In countries where they are official, languages subject to Twitter/X blind spots represent on average 31% of tweets during the sampled day.
- On Twitter/X, only Bulgarian and German have more moderators than English relative to content volume; Italian and Bulgarian have similar moderator counts despite Italian content being 78 times more prevalent.
- On Twitter/X, Portuguese receives 9%, Arabic 7%, and Spanish 7% of English's moderator-per-content allocation.
- On YouTube, most covered EU languages receive proportionally more moderators than English; only Spanish and Portuguese receive less, suggesting reduced investment in Latin American user bases.
- Across platforms, Global South languages average 55% of English's allocation on YouTube down to just 7.5% on Twitter/X.
- Some languages (e.g., Greek, Czech, Romanian) are supported in platform interfaces but lack dedicated moderation staff, while some languages with moderators (e.g., Tagalog) lack interface support.

## Limitations

- DSA transparency reporting is itself insufficient for full independent assessment because platforms do not release content-volume-per-language data, forcing the authors to rely on independently constructed estimates for normalization.

## Connections

This paper sits within the platform-governance and DSA-transparency research strand, which includes work probing the quality and usability of DSA-mandated disclosures and transparency databases such as the DSA Transparency Database. Related work in this register examining platform governance, content moderation, and data-access mechanisms includes [[Rieder2025-ju]], [[Rieder2026-pp]] and [[Votta2025-xz]]; its focus on linguistic and Global South inequities in moderation complements broader critiques of platform accountability in this topic cluster. The classic framing of moderation as constitutive platform work found in [[Gillespie2010-as]] and [[Gillespie2022-jx]] provides conceptual grounding for its argument about uneven user protection.
