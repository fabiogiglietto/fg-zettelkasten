---
title: "Targeted digital voter suppression efforts likely decrease voter turnout"
aliases: ["Targeted digital voter suppression efforts likely decrease voter turnout"]
authors: ["Young Mie Kim", "Ross Dahlke", "Hyebin Song", "Richard James Heinrich"]
year: 2026
doi: 10.1073/pnas.2519944123
bibtex_key: Kim2026-wg
topics: [election-campaigns-and-political-communication, coordinated-inauthentic-behavior]
citation_count: 3
open_access: true
source_url: https://doi.org/10.1073/pnas.2519944123
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Kim2026-wg.mp3
pdf_available: true
discovery_date: 2026-02-02T06:36:34.699078Z
---

# Targeted digital voter suppression efforts likely decrease voter turnout

> Kim, Y. M., Dahlke, R., Song, H., & Heinrich, R. J. (2026). Targeted digital voter suppression efforts likely decrease voter turnout. *Proceedings of the National Academy of Sciences*, *123*, e2519944123. https://doi.org/10.1073/pnas.2519944123
>
> [View paper](https://doi.org/10.1073/pnas.2519944123)

## Summary

This paper offers the first systematic, individual-level empirical documentation of targeted digital voter suppression advertising during the 2016 US Presidential Election, including ads later attributed to Russia's Internet Research Agency (IRA). Using a custom real-time ad tracking browser tool (EScope) deployed to a sample resembling the US voting-age population, the authors directly measured individual exposure to voter suppression ads, linked that exposure to survey responses and verified voter turnout records, and analyzed both targeting patterns and turnout effects. They argue that digital voter suppression in 2016 exhibited systematic geo-racial targeting—concentrating on non-White voters in minority-majority counties of battleground states—and that exposure was associated with reduced turnout, with the sharpest declines among precisely the segments most heavily targeted. A central methodological claim is that average treatment effects can obscure the real-world impact of microtargeted campaigns, and that heterogeneous effects on targeted subpopulations are essential to understanding digital political advertising.

## Key Contributions

- Provides the first independent, individual-level empirical evidence on digital voter suppression targeting and its turnout effects, built without reliance on governments or platform companies.
- Introduces a methodological framework combining user-based real-time ad tracking, survey data, and verified turnout records to overcome platform data-access limits and self-report biases.
- Demonstrates the importance of heterogeneous treatment effects in microtargeted advertising research, challenging reliance on average treatment effects in digital media studies.
- Documents undisclosed campaigns—including foreign interference—exploiting microtargeting in the absence of disclosure requirements, with normative implications for election integrity.
- Offers publicly archived data and replication materials via ICPSR.

## Methods

- Deployed EScope, a user-based real-time ad tracking browser tool capturing ads and metadata as participants encounter them, over roughly six weeks before the November 8, 2016 election.
- Recruited ~13,500 consenting participants via GfK's KnowledgePanel to resemble the US voting-age population; 10,441 completed the baseline survey.
- Used dictionary-based identification of four voter suppression ad types (election boycott, deception, third-party candidate promotion, same-side candidate attack), validated by human coders (Krippendorff's α = 0.93), yielding 59,771 suppression ads.
- Linked individual ad exposure to survey responses, geographic context (minority-majority counties; battleground states with <5% margin), and verified turnout records matched via TargetSmart voter files using PII held by third parties.
- Estimated targeting patterns with Hierarchical Linear Models and turnout effects via entropy balancing on 35 covariates (ATE and HTE), with PU-learning to impute missing turnout labels.
- Ran robustness checks including exact matching, full matching with CBPS, alternative counterfactual groups, sensitivity analyses for unobserved confounders, false-shock tests, and placebo tests using 2012 turnout.

## Findings

- Non-White voters in minority counties of battleground states received significantly more suppression ads than counterparts, even after controlling for income, education, and party ID (HLM interaction b = 0.24, p = 0.04).
- Exposure to suppression ads was associated with a 1.86 percentage point lower turnout (67.75% vs 65.89%; Cohen's d = 0.059), translating to roughly 4.7 million fewer votes nationally.
- Among non-Whites in minority counties of battleground states, exposure was associated with 17.3% lower turnout (Cohen's d ≈ −0.515); the gap versus unexposed Whites in non-minority, non-battleground counties reached 14.2%.
- Non-suppression political ad exposure was associated with *increased* turnout, indicating suppression effects are distinct from generic political advertising effects.
- Results held across multiple counterfactual comparisons, sensitivity analyses for unobserved confounders, placebo tests on 2012 turnout, and alternative matching/identification techniques.

## Connections

This paper directly engages the literature on Russian IRA interference and its largely null average-effect findings, most notably [[Eady2023-xg]], arguing those nulls may reflect indirect exposure proxies and self-reported outcomes rather than the targeted, heterogeneous effects measured here. Its exposure-measurement and effects approach also connects to work on misinformation and political-ad exposure such as [[Guess2020-rr]] and [[Allcott2025-jb]], and to the coordinated-inauthentic-behavior research under this register that documents undisclosed influence operations.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Kim2026-wg.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-digital-voter-suppression-how-microtargeting/id1866587707?i=1000747664390)
