---
title: "The political effects of X’s feed algorithm"
aliases: ["The political effects of X’s feed algorithm"]
authors: ["Germain Gauthier", "Roland Hodler", "Philine Widmer", "Ekaterina Zhuravskaya"]
year: 2026
doi: 10.1038/s41586-026-10098-2
bibtex_key: Gauthier2026-iq
topics: [social-media-platform-dynamics, electoral-social-media-analysis]
citation_count: 33
open_access: false
source_url: https://doi.org/10.1038/s41586-026-10098-2
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Gauthier2026-iq.mp3
pdf_available: true
discovery_date: 2026-02-19T06:33:46.898860Z
---

# The political effects of X’s feed algorithm

> Gauthier, G., Hodler, R., Widmer, P., & Zhuravskaya, E. (2026). The political effects of X’s feed algorithm. *Nature*, 1–8. https://doi.org/10.1038/s41586-026-10098-2
>
> [View paper](https://doi.org/10.1038/s41586-026-10098-2)

## Summary

This paper reports a pre-registered, independent field experiment conducted on Elon Musk's platform X during July–September 2023, in which about 4,965 active US-based X users were randomly assigned to either an algorithmic ("For you") or chronological ("Following") feed for roughly seven weeks. The study exploits X's user-facing choice of feed setting to run two experiments at once: switching the algorithm *on* for users who were previously on the chronological feed, and switching it *off* for users previously on the algorithmic feed. The central finding is an asymmetry: moving from a chronological to an algorithmic feed increased engagement and shifted political attitudes in a conservative direction on policy priorities, views of the criminal investigations into Donald Trump, and the war in Ukraine — while switching the algorithm off produced no comparable reversal (PDF p. 1). The authors argue that initial algorithmic exposure has persistent effects because it leads users to follow conservative activist accounts that they keep following even after the algorithm is turned off, which helps explain why earlier Meta-partnered studies found no political effects from deactivating the algorithm. Neither direction of switching affected affective polarization or self-reported partisanship.

## Key Contributions

- Provides the first independent experimental evidence that X's feed algorithm causally shifts political attitudes toward more conservative positions on policies and current political news (PDF p. 1).
- Resolves the puzzle of prior null findings by showing that initial algorithmic exposure has persistent effects via changes in which accounts users follow, so that deactivation shows no effect even though content changes (PDF p. 7).
- Deploys a two-sided design that simultaneously estimates the effects of switching the algorithm on and off, conducted without platform cooperation by exploiting X's user-selectable feed setting (PDF p. 2).
- Documents what X's algorithm promotes and demotes, linking content exposure to downstream following behaviour and attitudes (PDF p. 1).

## Methods

A pre-registered (AEARCTR-0011464) randomized field experiment recruited active US-based X users through YouGov, screening for self-reported use "at least several times a month" and compensating participants to stay on their randomly assigned feed for about seven weeks; the main completer sample was 4,965 (PDF p. 2). All pre-treatment characteristics were balanced except a slight imbalance in initial feed setting (77% vs 75% algorithmic), which is controlled for throughout (PDF p. 2). A custom Google Chrome extension captured the first 100 posts seen under each feed, enabling content analysis and observed compliance measurement (observed compliance 89.15%; self-reported 85.38%) (PDF p. 2). Feed content and followed accounts were annotated by political leaning and type using a Llama 3-based classifier validated against human annotators and an alternative ML classifier (PDF p. 9). Intention-to-treat effects were estimated with regressions controlling for initial feed setting, using both unconditional specifications and generalized random forests for covariate adjustment; LATE (instrumenting actual feed use with assignment) and Lee bounds for attrition were also estimated (PDF pp. 9–10).

## Findings

- Users switched to the algorithmic feed were 4.7 percentage points more likely to prioritize Republican policy issues and 5.5 points more likely to view the Trump investigations as unacceptable (PDF p. 3).
- Switching to the algorithmic feed increased pro-Kremlin attitudes on the Ukraine war by 0.12 s.d. and raised a combined index of attitudes on policies and current news by about 0.12 s.d. (PDF p. 4).
- Effects on partisanship and affective polarization were precisely estimated nulls for both switching directions (PDF p. 4).
- In the algorithmic feed, conservative posts were about 2.9 percentage points (19.9%) more likely to appear and news-organization posts 15.5 percentage points (58.1%) less likely, while posts by political activists and entertainment accounts were promoted (PDF p. 5).
- Switching the algorithm on increased the likelihood of following conservative accounts and (especially) conservative political activist accounts, whereas switching it off did not change following behaviour — the proposed source of the asymmetry (PDF pp. 5, 7).
- The political effects were driven by Republicans and Independents, with Democrats largely unaffected (PDF p. 4).

## Limitations

- The effects are specific to platform X and the particular time period, and depend on the platform owner's preferences (PDF p. 8).
- Because the study focuses on active X users, effect sizes may not generalize to irregular or inactive users with lower treatment intensity (PDF p. 8).
- Platforms can modify their algorithms at any time, including during the study, without researchers' knowledge (PDF p. 8).
- Independence from the platform meant reliance on self-reported compliance for most of the sample and a smaller sample that constrained finer heterogeneity tests (PDF p. 8).
- Unobserved differences (e.g. personality traits) between users who initially chose different feed settings cannot be ruled out as contributing to the asymmetry (PDF p. 5).

## Connections

This paper directly engages the puzzle raised by the Meta-partnered 2020 election studies, including the large chronological-feed experiment and the asymmetric-segregation work of Guess, Nyhan, Gonzalez-Bailon and colleagues — most closely related here to [[Gonzalez-Bailon2024-rq]] on asymmetric ideological exposure on Facebook — by arguing that initial algorithmic exposure has persistent effects even when deactivation shows none. It also connects to foundational work on algorithmic exposure and ideological diversity in feeds such as [[Bakshy2015-rn]]. Within these topics its focus on X's algorithmic amplification of partisan content and account-following as a mechanism of political influence is a distinctive, platform-independent complement to the broader social-media-platform-dynamics literature.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Gauthier2026-iq.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-x-algorithm-how-feeds-shift-political/id1866587707?i=1000750452305)
