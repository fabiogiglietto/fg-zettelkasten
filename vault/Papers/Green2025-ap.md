---
title: "Curation bubbles"
aliases: ["Curation bubbles"]
authors: ["JON GREEN", "STEFAN MCCABE", "SARAH SHUGARS", "HANYU CHWE", "LUKE HORGAN", "SHUYANG CAO", "DAVID LAZER"]
year: 2025
doi: 10.1017/s0003055424000984
bibtex_key: Green2025-ap
topics: [social-media-platform-dynamics, political-polarization-and-partisanship]
citation_count: 23
open_access: false
source_url: https://doi.org/10.1017/s0003055424000984
podcast_url: 
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Curation bubbles

> GREEN, J., MCCABE, S., SHUGARS, S., CHWE, H., HORGAN, L., CAO, S., & LAZER, D. (2025). Curation bubbles. *American Political Science Review*, 1–19. https://doi.org/10.1017/s0003055424000984
>
> [View paper](https://doi.org/10.1017/s0003055424000984)

## Summary

This paper introduces the concept of "curation bubbles" to reconcile a tension in the study of online political communication: theoretical accounts warn of echo chambers and filter bubbles, while empirical work finds relatively low partisan segregation when news consumption is measured at the source (domain) level. The authors argue that social media is defined by *networked curation*, in which users select which accounts to follow and those accounts selectively share stories that promote their identities and interests. This process "unbundles" individual stories from their parent sources and re-bundles them into user-level streams, producing partisan curation bubbles—sets of users who share and consume content with consistent partisan appeal drawn from a variety of sources (PDF p. 1). The core measurement claim is that because most research estimates partisan slant at the domain level, it can mistake story-level heterogeneity for moderation: a moderate domain average can arise either from stories reaching balanced audiences or from different stories reaching divergent partisan audiences. Crucially, the authors frame the resulting politically homogeneous consumption as a feature of democratic participation rather than solely a threat to democracy (PDF p. 1).

## Key Contributions

- Introduces "curation bubbles" as a framework aligning the theory and measurement of political information consumption on social media (PDF p. 2).
- Demonstrates that source-level audience measures can systematically mischaracterize the partisan appeal of individual stories, especially for moderate-seeming sources (PDF p. 5).
- Provides cross-platform (Twitter and Facebook) and cross-behavior (sharing, viewing, clicking, reacting) validation of story-level partisan heterogeneity (PDF p. 6).
- Connects networked curation to the classic two-step flow of communication, while arguing it now operates with more structure and at vastly greater scale (PDF p. 2).
- Reframes polarized online information consumption as a product of democratic participation and the long-standing tradeoff between cross-cutting exposure and active engagement (PDF p. 16).

## Methods

- Analyzes a panel of over 1.6 million Twitter accounts matched to a commercial voter file (TargetSmart modeled party ID), examining URLs shared or retweeted in 2017–2018; after filtering to political content and sufficiently shared URLs, the analytic set is roughly 369,675 URLs from 718 domains (PDF p. 7).
- Analyzes Facebook sharing, clicking, reacting, and viewing via the Facebook Open Research & Transparency (FORT) URLs Shares dataset accessed through Social Science One, covering 2017–2021, focusing on high-engagement URLs to limit the effect of privacy-preserving Gaussian noise (PDF p. 6–7).
- Estimates a URL's partisanship as the average partisanship of interactions: modeled voter-file Democratic identification on Twitter (rescaled to −1 to 1) and five ideology categories (−2 to +2) on Facebook (PDF p. 7–8).
- Classifies political content with a convolutional neural network using GloVe embeddings, trained on New York Times, Wikipedia, and Facebook data, achieving 99% precision and 92% recall on held-out data (PDF p. 7).
- Has a team of graduate students and postdocs hand-code the partisan appeal of 1,000 Twitter stories (oversampling URLs whose URL-score diverges from the domain score) to validate story-level scores (PDF p. 8–9).
- Tests whether each URL's audience score is statistically and substantively distinguishable from its domain's average using an equivalence-style test that widens intervals by 0.1 (PDF p. 9).

## Findings

- Distributions of URL-level and domain-level audience scores differ significantly on both platforms (Kolmogorov–Smirnov tests), with URL-level scores showing more extremity—supporting productive curation (H1a) (PDF p. 10).
- Domain scores mischaracterize sharing profiles especially for users unlikely to be Democrats, who often share right-skewed stories from left-leaning sources (sharing to the right of 0.5 rises from 1.5% under domain scores to 7.3% under URL scores) (PDF p. 10).
- Story-level heterogeneity found in sharing (productive curation) carries through to viewing behavior (consumptive curation) on Facebook across clicks, reactions, and views, with public-facing behaviors more extreme than private ones (PDF p. 11).
- Hand-coded partisan appeal correlates strongly with URL-level audience scores (r = 0.75) and more weakly with domain-level scores (r = 0.55), confirming story-level scores reflect substantive appeal rather than mere source cues (PDF p. 11).
- Moderate domains have the highest proportion of constituent stories substantively distinct from the domain average, while extreme domains (e.g., Breitbart, Fox News, Daily Kos, HuffPost) have fewer such stories (PDF p. 13).
- The Wall Street Journal, with a centrist Twitter domain score of about −0.34, lacks a consistent moderate audience; its editorial pieces reach Republican-leaning audiences while its hard-news reporting reaches Democratic-leaning audiences (PDF p. 6).

## Limitations

- The authors cannot isolate the contribution of platform recommendation algorithms to their observed findings (PDF p. 5).
- The Twitter and Facebook datasets differ in structure and user base, requiring slightly different partisanship estimation approaches and limiting direct comparability (PDF p. 6).
- Facebook data are constrained by privacy-preserving Gaussian noise, so analysis focuses on high-engagement URLs and domains (PDF p. 7).
- The Twitter panel is somewhat more white and female than the broader Twitter user base, and the sample is left-leaning (platform-wide score of −0.39) (PDF p. 7, 10).
- Source-level aggregation may still be warranted outside social media, where consumption is not characterized by networked curation (PDF p. 16).

## Connections

This paper is a measurement-and-theory anchor for the echo-chamber/filter-bubble debate and connects directly to [[Bakshy2015-rn]], which it cites as one of the few prior works to construct partisan scores at the URL as well as the domain level and whose finding of cross-cutting exposure on Facebook it reinterprets through curation bubbles. Its emphasis on the political homogeneity of feed-based consumption and on partisan sharing as identity performance situates it alongside [[Osmundsen2021-et]], while its revisiting of selective-exposure and segregation findings relates to [[Flaxman2016-lm]], [[Guess2023-ai]], [[Guess2023-ur]], [[Gonzalez-Bailon2023-uy]], [[Bail2018-fk]], and [[Nyhan2023-gb]]. Within this topic cluster, work on platform curation and algorithmic gatekeeping such as [[Gillespie2022-jx]] offers a complementary lens on the architectural side of the curation process the authors largely bracket.
