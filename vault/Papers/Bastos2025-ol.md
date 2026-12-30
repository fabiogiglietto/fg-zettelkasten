---
title: "Visual Identities in Troll Farms: The Twitter Moderation Research Consortium"
aliases: ["Visual Identities in Troll Farms: The Twitter Moderation Research Consortium"]
authors: ["Marco Bastos"]
year: 2025
doi: 10.1177/20563051251323652
bibtex_key: Bastos2025-ol
topics: [deceptive-information-operations, coordinated-behaviour]
citation_count: 1
open_access: false
source_url: https://doi.org/10.1177/20563051251323652
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bastos2025-ol.mp3
pdf_available: true
discovery_date: 2026-12-04T07:27:04.865911Z
---

# Visual Identities in Troll Farms: The Twitter Moderation Research Consortium

> Bastos, M. (2025). Visual Identities in Troll Farms: The Twitter Moderation Research Consortium. *Social Media + Society*, *11*, 20563051251323652. https://doi.org/10.1177/20563051251323652
>
> [View paper](https://doi.org/10.1177/20563051251323652)

## Summary

This paper examines whether foreign influence operations can be identified from the *visual* self-presentation of fake Twitter profiles, rather than the numeric and textual signals typically used to detect bots and sockpuppets. Drawing on the Twitter Moderation Research Consortium (TMRC) — a database of 115,474 accounts, over 100 million tweets, and more than a terabyte of media removed from Twitter between 2017 and 2022 — Bastos trains custom machine-learning models to classify profile images by gender, race, age, camera angle, emotion, and sensuality. The central argument is that visual identities are predictive of influence operations: operations that replicate the Kremlin-linked Internet Research Agency (IRA) playbook lean heavily on sensual images of young women, while other campaigns deploy selfies, K-pop aesthetics, or nationalistic iconography tailored to specific cultural audiences (p. 4).

## Key Contributions

- Introduces an analytical framework for scalable detection of visual propaganda, bridging computer vision and propaganda studies through predefined visual concepts.
- Delivers a large-scale empirical analysis of the TMRC database, spanning 57 influence operations across the Global North and Global South.
- Demonstrates that visual attributes of profile images can outperform conventional numeric and textual metrics for identifying coordinated inauthentic accounts (p. 12).
- Documents how disinformation outfits tailor visual self-presentation — sensuality, selfies, K-pop aesthetics, nationalistic iconography — to specific target subcultures (p. 12).

## Methods

The study probes the subset of 40,407 profile-image-bearing accounts (from 115,474 total) using custom machine-learning models of visual attributes including age, gender, race, camera angle, composition, emotion, and sensuality (p. 2). The pipeline combines Google's Vision API, Teachable Machine (producing Keras models with transfer learning via MobileNet), and the DeepFace library (p. 6). Vision API likelihood ratings across six values were converted to a discrete numeric scale to estimate emotions and the incidence of adult and "racy" content (p. 6). Because sensuality is subjective, its classifier was trained on a culturally diverse image set using identifiers such as makeup, skin exposure, and emotion (p. 6). Two hypotheses are tested: whether visual parameters predict influence operations at the user level (H1), and whether visual identities predict campaign source and target at the aggregate level (H2) (p. 4). The theoretical framing draws on image-composition theory (power, sensuality, categorization) and social identity theory to interpret strategic self-presentation.

## Findings

- Google Vision API reached higher overall accuracy (0.87) than Teachable Machine (0.72), though Teachable Machine had higher recall (0.80) at the cost of lower precision (0.35) (p. 6).
- Shot framing is segmented by gender: women used more selfies (38%) and big close-ups (22%), men more mid-shots (28%) (p. 8).
- Sensual images of young women were significantly more likely in IRA operations targeting American audiences, Russian domestic propaganda, and Venezuelan audiences (p. 9).
- Over three-quarters of profiles targeting Iranian audiences consisted of illustrations and cartoons — often flags and icons overlaid with ideological text (p. 8).
- An Indonesian domestic operation (TMRC14_APAC_1) favored indoor long/mid-shot photos of unassuming males with K-pop aesthetics, resembling the IRA playbook (p. 11).
- The Vision API model accounted for over a quarter of variance when user-reported location was included, but under 10% without it; the Keras model accounted for nearly one-fifth of variance (p. 12).
- H1 was accepted; H2 (aggregate campaign-source prediction) was rejected as not significant (p = 0.136) (p. 12).
- At campaign level, sensuality correlated strongly with being female (r = 0.75) and with selfies (r = 0.80) (p. 12).

## Limitations

- Only 40,407 of 115,474 accounts contained downloadable profile images; 75,067 lacked usable profile photos.
- Teachable Machine is inherently opaque, with evaluation relying solely on model output.
- Off-the-shelf computer vision tools are optimized for Global North data, posing a cultural bias challenge for the Global South–heavy TMRC database.
- Camera angle classification was difficult due to the absence of consistent patterns distinguishing low, high, and neutral angles.
- H2's non-significance indicates aggregate visual data must be disaggregated to be predictive.
- The TMRC data has since been deleted following Twitter's acquisition by Elon Musk, limiting replication.

## Connections

This paper extends state-sponsored influence-operation research — epitomized by the IRA's 2016 campaign documented in [[Freelon2018-ao]] — into the comparatively understudied visual register, complementing text- and behavior-based detection of coordinated inauthenticity. Its reliance on platform-released takedown datasets and computational classification of fake accounts links it to broader work on coordinated inauthentic behavior detection such as [[Luceri2025-tr]] and [[Nizzoli2020-cf]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bastos2025-ol.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-the-face-of-the-fake-why-troll/id1866587707?i=1000806347058)
