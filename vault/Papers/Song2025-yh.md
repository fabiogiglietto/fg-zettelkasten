---
title: "The spread of pro- and anti-vaccine views by coordinated communities on facebook during COVID-19 pandemic"
aliases: ["The spread of pro- and anti-vaccine views by coordinated communities on facebook during COVID-19 pandemic"]
authors: ["Yunya Song", "Yin Zhang", "Sheng Zou", "Xian Yang", "Qintao Huang"]
year: 2025
doi: 10.1007/s42001-025-00401-y
bibtex_key: Song2025-yh
topics: [coordinated-inauthentic-behavior, health-misinformation-networks]
citation_count: 7
open_access: true
source_url: https://doi.org/10.1007/s42001-025-00401-y
podcast_url: 
pdf_available: true
discovery_date: 2025-11-15T00:00:00Z
---

# The spread of pro- and anti-vaccine views by coordinated communities on facebook during COVID-19 pandemic

> Song, Y., Zhang, Y., Zou, S., Yang, X., & Huang, Q. (2025). The spread of pro- and anti-vaccine views by coordinated communities on facebook during COVID-19 pandemic. *Journal of Computational Social Science*, *8*. https://doi.org/10.1007/s42001-025-00401-y
>
> [View paper](https://doi.org/10.1007/s42001-025-00401-y)

## Summary

This paper examines coordinated link sharing behavior (CLSB) among pro- and anti-vaccine communities on Facebook in the United Kingdom and the United States during the COVID-19 pandemic. Drawing on nearly 3.5 million public posts, the authors combine transfer-learning sentiment classification, network analysis, fact-checking, and structural topic modeling to compare how competing vaccine narratives were coordinated, how authentic their content was, and how discourse varied across the two countries. The central argument is that CLSB is an ideologically agnostic tactic: it can circulate both misinformation and credible public-health messaging depending on the actors and content involved (p. 16). The authors find that political culture and institutional structure shape both the substance and the digital form of vaccine discourse (p. 23).

## Key Contributions

- Provides a systematic cross-national comparison of CLSB across both pro- and anti-vaccine communities, an understudied combination.
- Challenges the prevailing view of CLSB as solely a vehicle for misinformation by showing it can also circulate verified public-health content (p. 16).
- Integrates network analysis, fact-checking validation, and structural topic modeling to connect coordination structures with discursive strategies.
- Demonstrates how political culture and institutional structure (UK safety-focus vs. US freedom-focus) shape the structure and rhetoric of online vaccine coordination.
- Offers implications for designing culturally responsive public-health communication strategies and for platform design.

## Methods

- Collected English-language public Facebook posts from the UK and US between January 2020 and October 2022 via CrowdTangle, using COVID-19 vaccine keyword/hashtag filtering, yielding 3,469,719 posts (p. 7).
- Classified posts into pro- or anti-vaccine stances using the CT-BERT transfer-learning model, trained on 5,000 manually annotated posts with inter-coder reliability of Cohen's kappa = 0.86 (p. 7).
- Detected CLSB with the R package CooRnet, which identifies entities sharing identical URLs within exceptionally short time intervals (p. 8).
- Assessed coordination with a six-metric framework plus network-level attributes (density, modularity, centrality) (p. 8).
- Coded content authenticity by manually verifying each unique URL with Google's Fact Check Explorer as Problematic, True, or Unknown (p. 8).
- Analyzed thematic content with Structural Topic Modeling, using publication date and country of origin as covariates and selecting 14-topic models for both communities (p. 15).

## Findings

- In the UK, anti-vaccine networks involved more entities, more components, higher average degree (21.88) and density (0.01), indicating decentralized but tightly connected coordination, while the US anti-vaccine network was the most fragmented and dispersed (p. 13).
- In the US, pro-vaccine communities were the most active coordinators (average 2.65 coordinated shares per entity) with the highest average degree (27.54), forming a cohesive institutional network (p. 13).
- Anti-vaccine networks shared far more problematic and unverifiable content: only 9.6% of UK-Anti URLs were verified true versus 45.6% for UK-Pro; 12% of US-Anti versus 40.4% of US-Pro were verified (p. 14).
- Anti-vaccine coordinated discourse was dominated by vaccine safety issues (59.1% of topics), followed by vaccine refusal (27.3%) and criticism of politicians and Big Pharma (13.5%) (p. 15).
- Pro-vaccine discourse centered on vaccine effectiveness and safety (38.5%), vaccination progress (34.2%), and vaccine efficacy evidence (27.2%), emphasizing data-driven messaging (p. 15).
- Cross-nationally, UK anti-vaccine discourse emphasized scientific skepticism about trials, while US discourse emphasized vaccination freedom and government overreach (p. 16).
- Pro-vaccine content differed by country: UK messaging emphasized centralized rollout and scientific leadership, while US messaging emphasized incentives, volunteerism, and grassroots efforts (p. 16).

## Limitations

- The dataset captures only public Facebook content in the UK and US, excluding other platforms (e.g., X/Twitter, Telegram) and non-Western contexts.
- The BERT-based supervised classifier may introduce classification noise due to limited training data size.
- Reliance on CrowdTangle, which emphasizes verified high-reach pages, may overlook coordination among smaller grassroots actors.
- Identifying CLSB by link-sharing within short time intervals may capture incidental rather than deliberate coordination.
- The study does not directly measure the effects of CLSB on public opinion and behavior.

## Connections

This paper builds directly on the CooRnet/CLSB detection lineage developed in [[Giglietto2020-9d8acdd7]] and [[Giglietto2019-0bd8b768]], applying that methodology to the health-misinformation domain. Its argument that coordination tactics are ideologically agnostic — serving both credible and problematic content — draws on the asymmetric-polarization framing of [[Benkler2018-lw]] and resonates with [[Allen2024-av]] on the actual distribution of misinformation exposure. On the health-misinformation side it sits alongside work on vaccine and COVID discourse networks such as [[Di-Marco2025-aa]], [[Mannocci2025-ig]], and [[Kristensen2025-ni]].
