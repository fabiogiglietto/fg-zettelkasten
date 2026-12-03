---
title: "Visual identities in troll farms: The Twitter Moderation Research Consortium"
aliases: ["Visual identities in troll farms: The Twitter Moderation Research Consortium"]
authors: ["Marco Bastos"]
year: 2025
doi: 10.1177/20563051251323652
bibtex_key: Bastos2025-ol
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 1
open_access: false
source_url: https://doi.org/10.1177/20563051251323652
podcast_url: 
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Visual identities in troll farms: The Twitter Moderation Research Consortium

> Bastos, M. (2025). Visual identities in troll farms: The Twitter Moderation Research Consortium. *Social Media + Society*, *11*, 20563051251323652. https://doi.org/10.1177/20563051251323652
>
> [View paper](https://doi.org/10.1177/20563051251323652)

## Summary

This paper probes the Twitter Moderation Research Consortium (TMRC) — a now-deleted database of network propaganda and influence operations containing 115,474 unique accounts, over 100 million tweets, and more than a terabyte of media removed from Twitter between 2017 and 2022 — to ask whether foreign influence operations can be identified from the *visual* presentation of fake user profiles. Bastos trains custom machine-learning classifiers on profile images, coding attributes such as age, gender, race, camera angle, composition, emotion, and sensuality. The central argument is that visual identities are predictive of influence operations: campaigns are segmented into visually distinct cohorts tailored to target subcultures, and sensuality (especially images of young women) is a hallmark of operations replicating the Kremlin-linked IRA playbook. The paper bridges computer vision and propaganda studies through a framework of predefined visual concepts drawn from theories of image composition (power, sensuality, categorization) and social identity theory.

## Key Contributions

- Introduces an analytical framework for scalable detection of visual propaganda, bridging computer vision and propaganda studies through predefined visual concepts measured with customized algorithms (PDF p. 2).
- Provides a large-scale empirical analysis of the TMRC database, spanning 57 influence operations across the Global North and Global South (PDF p. 4).
- Demonstrates that visual attributes of profile images can outperform conventional numeric and textual metrics for identifying coordinated inauthentic accounts (PDF p. 12).
- Documents how disinformation outfits tailor visual self-presentation — sensuality, selfies, K-pop aesthetics, nationalistic iconography — to specific cultural target audiences (PDF p. 12).

## Methods

The study analyses the 40,407 profile-image-bearing accounts (of 115,474 total) using three tools: Google's Vision API, Google's Teachable Machine (producing Keras models via transfer learning with MobileNet), and the DeepFace library (PDF p. 2, p. 6). Vision API likelihood ratings across its six values ("unknown" to "very likely") were converted to a discrete numeric scale (NA, –10, –5, 0, 5, 10) to estimate emotions and the incidence of adult/sensual content via its "adult" and "racy" parameters (PDF p. 6). Because sensuality is culturally subjective, the sensuality classifier was trained on a culturally diverse image set using identifiers such as makeup, skin exposure, and emotion (PDF p. 6). Selfies, close-ups, long shots, and amateur versus professional photos were distinguished by compositional cues such as arm's-length framing and lighting. The paper tests two hypotheses: H1 (user-level) — that visual parameters predict influence operations — and H2 (campaign-level) — that visual identities predict campaign source and target (PDF p. 4).

## Findings

- Google Vision API achieved higher overall accuracy (0.87) than Teachable Machine (0.72); Teachable Machine had higher recall (0.80) but much lower precision (0.35 vs 0.65) (PDF p. 6).
- Shot frames are segmented by gender: women use more selfies (38%) and big close-ups (22%), while men favor mid-shots (28%) (PDF p. 8).
- Over three-quarters (77%) of profiles targeting Iranian audiences (TMRC14_MENA_2) consisted of illustrations and cartoons, often flags and icons overlaid with ideological text (PDF p. 8).
- Sensual images of young women were significantly more likely in IRA operations targeting American audiences, Russian domestic propaganda, and operations targeting Venezuelan audiences (PDF p. 9).
- An Indonesian domestic operation (TMRC14_APAC_1) favored indoor long/mid-shot photos of unassuming males with K-pop aesthetics, closely resembling the IRA playbook despite a different target population (PDF p. 11).
- The Vision API model accounted for over a quarter of variance when user-reported location was included, but under 10% without it; the Keras model accounted for nearly one-fifth of variance (PDF p. 12).
- Visual information outperformed numeric/textual metrics typically used to detect bots and sockpuppets (adjusted R² = 0.2421 vs 0.1963, p < 0.0001) (PDF p. 12).
- H1 was accepted; H2 (campaign-level source prediction) was rejected as not significant (p = 0.136), indicating aggregate visual data must be disaggregated (PDF p. 12).
- At campaign level, sensuality correlated strongly with being female (r = 0.75) and with selfies (r = 0.80) (PDF p. 12).

## Limitations

- Only 40,407 of 115,474 accounts contained downloadable profile images; 75,067 lacked usable profile photos (PDF p. 4).
- Teachable Machine suffers from inherent opacity, with performance evaluation relying solely on model output (PDF p. 6).
- Off-the-shelf computer vision tools are optimized for Global North data, posing a cultural-bias challenge for the Global South–heavy TMRC database (PDF p. 4).
- Camera-angle classification was difficult owing to the absence of consistent patterns distinguishing low, high, and neutral angles (PDF p. 6).
- H2 was not significant at the 5% level, implying aggregate visual data must be disaggregated to yield insights (PDF p. 12).
- The TMRC data has since been deleted following Twitter's acquisition by Elon Musk, limiting replication (PDF p. 12).

## Connections

This paper sits at the intersection of coordinated-inauthentic-behavior research and computational methods for social media, using platform moderation disclosures as its empirical base. Its focus on state-backed influence operations and the IRA playbook connects it to broader work on troll-farm and information-operation detection such as [[Luceri2025-tr]] and [[Freelon2018-ao]], while its methodological emphasis on profile-image classification and non-textual detection signals complements account-based inauthenticity detection approaches like [[Nizzoli2020-cf]]. Among the topic set, no other listed paper directly addresses the visual (computer-vision) analysis of propaganda profile images, making this a comparatively distinctive contribution.
