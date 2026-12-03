---
title: "Representativeness and response validity across nine opt-in online samples"
aliases: ["Representativeness and response validity across nine opt-in online samples"]
authors: ["Michael Nicholas Stagnaro", "James Druckman", "Adam J. Berinsky", "Antonio Alonso Arechar", "Robb Willer", "David Gertler Rand"]
year: 2025
doi: 10.31234/osf.io/h9j2d_v2
bibtex_key: Stagnaro2025-pz
topics: [survey-methodology-validity, computational-methods-for-social-media-research]
citation_count: 5
open_access: false
source_url: https://doi.org/10.31234/osf.io/h9j2d_v2
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Stagnaro2025-pz.mp3
pdf_available: true
discovery_date: 2026-03-19T18:07:58.545277Z
---

# Representativeness and response validity across nine opt-in online samples

> Stagnaro, M. N., Druckman, J., Berinsky, A. J., Arechar, A. A., Willer, R., & Rand, D. G. (2025). Representativeness and response validity across nine opt-in online samples. *PsyArXiv*. https://doi.org/10.31234/osf.io/h9j2d_v2
>
> [View paper](https://doi.org/10.31234/osf.io/h9j2d_v2)

## Summary

This paper empirically compares nine opt-in, non-probability online data sources (total N = 13,053), collected between June 2022 and November 2023, to inform researchers conducting experiments and correlational studies. Rather than treating opt-in samples as a homogeneous category, the authors show that they vary substantially on three dimensions — response validity (attentiveness, effort, honesty, speeding, attrition), representativeness (demographics, attitudes, and experimental treatment effects), and professionalism (survey experience and device modality). A central finding is a trade-off: samples using demographic quotas tend to be more representative across multiple indicators but exhibit lower response validity, a pattern partly explained by higher mobile phone usage. The paper frames itself as serving Baker et al.'s "modelers" — researchers studying relationships between variables, often experimentally — rather than "describers" who estimate population parameters (PDF p. 2). The authors conclude with concrete, purpose-dependent guidance for choosing samples and recommend routinely adding two easy front-end attention checks.

## Key Contributions

- Provides a nine-sample empirical comparison extending beyond attention and demographics to include attitude representativeness and reproduction of experimental treatment effects (PDF p. 2).
- Documents a negative relationship between response validity and representativeness across opt-in samples and attributes part of it to mobile phone usage (PDF p. 22).
- Shows that two trivial front-end attention checks substantially improve response validity without harming representativeness, and offers practical, budget-aware selection guidelines (PDF p. 23).
- Demonstrates that post-stratification weights can recover experimental main effects but not heterogeneous treatment effects in less-representative samples (PDF p. 18).

## Methods

All participants across the nine samples completed an identical survey containing demographics, attitude/belief/cognitive measures, two canonical experiments, and platform-experience items, with seven attention checks and an effort task embedded; no one was excluded a priori, enabling post hoc filtering analyses (PDF p. 4). Response validity was operationalized as the average of seven attention checks, an effort task, an honesty item, a speeding indicator (under 10 minutes), and an attrition indicator (PDF p. 4). Representativeness was benchmarked against the 2020 ANES online probability (weighted) sample by summing absolute percentage-point deviations across response categories and averaging across items, for both demographics and attitudes (PDF p. 5). The two experiments were a "helping the poor" versus "welfare" spending-frame study and a risky-choice (gains/losses) framing study, used to test treatment-effect replication and heterogeneity (PDF p. 5). Samples were chosen for familiarity to the author group and to span variation in quotas, panel maintenance, and platform oversight, using standard platform settings and compensation (PDF p. 3).

## Findings

- Response validity clustered into three tiers: high (both Connect, both Prolific, CRSTAL), middle (Forthright, CR Toolkit), and low (Lucid and Open M-turk) (PDF p. 6).
- Filtering on two trivial front-end captcha-style attention checks significantly raised overall response validity (mean ~.77 to ~.82) without changing the rank ordering (PDF p. 6).
- The two samples with the most quotas (Forthright, Lucid) were the most demographically representative, followed by fewer-quota samples; Open M-turk was notably poor (PDF p. 9).
- Attention filtering produced little change in average representativeness except at extreme levels, suggesting deviations reflect atypical respondents rather than inattentiveness; Lucid was the most sensitive (PDF p. 11).
- Heterogeneous treatment effects (by partisanship, age, race) in the welfare-framing experiment appeared mainly in the more representative samples, while the risky-choice experiment showed no clear moderation pattern, hinting that social/political content depends more on representativeness than cognitive content (PDF p. 16).
- More representative samples had much higher mobile phone usage (~70% for Lucid and Forthright) and lower response validity, with mobile use negatively associated with validity overall (PDF p. 20).
- Weighting improved consistency on main effects (even recovering Open M-turk's) but did not recover heterogeneous effects in less-representative samples (PDF p. 18).
- Open Mechanical Turk performed worst on all dimensions, and the authors advise against its use entirely (PDF p. 24).

## Limitations

- Representativeness could only be assessed on observable, measured variables, leaving unmeasured confounders unaddressed (PDF p. 5).
- The study was exploratory and not pre-registered (PDF p. 24).
- Platform pricing and sample characteristics are time-dependent, so cost and representativeness comparisons should be generalized only cautiously (PDF p. 21).
- Null compensation effects may be specific to the authors' survey design, which was not highly cognitively taxing (PDF p. 22).
- Whether lower validity stems definitively from mobile phone use remains uncertain, with existing evidence mixed (PDF p. 20).

## Connections

This paper sits in the survey-methodology-validity strand concerned with data quality and the fitness-for-purpose of online samples. Among the papers listed under its topics, none address opt-in survey panel validity or representativeness directly — the computational-methods-for-social-media-research cluster largely concerns platform data, bot detection, and coordinated behavior rather than survey panel quality — so there are no strong intellectual connections to the provided keys to link here.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Stagnaro2025-pz.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-online-samples-are-your-participants/id1866587707?i=1000756199554)
