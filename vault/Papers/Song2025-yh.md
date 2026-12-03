---
title: "The spread of pro- and anti-vaccine views by coordinated communities on facebook during COVID-19 pandemic"
aliases: ["The spread of pro- and anti-vaccine views by coordinated communities on facebook during COVID-19 pandemic"]
authors: ["Yunya Song", "Yin Zhang", "Sheng Zou", "Xian Yang", "Qintao Huang"]
year: 2025
doi: 10.1007/s42001-025-00401-y
bibtex_key: Song2025-yh
topics: [coordinated-inauthentic-behavior, health-information-online]
citation_count: 4
open_access: false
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

This study analyzes coordinated link sharing behavior (CLSB) among pro- and anti-vaccine communities on Facebook in the United Kingdom and United States during the COVID-19 pandemic. Drawing on 3,469,719 public Facebook posts, the authors combine transfer-learning stance classification, CooRnet network analysis, fact-checking, and structural topic modeling to compare how competing vaccine narratives were coordinated, how authentic their content was, and how discourse varied cross-nationally (PDF p. 1). Its central argument is that CLSB is an ideologically agnostic tool: while anti-vaccine communities used it to spread problematic and unverifiable content through manipulative strategies, pro-vaccine communities used it to circulate verified, institutionally grounded public-health messaging (PDF p. 16). The paper situates this within debates over asymmetric polarization and the structural drivers of (mis)information across differing political-cultural contexts.

## Key Contributions

- Systematic cross-national comparison of CLSB across *both* pro- and anti-vaccine communities, an understudied combination.
- Challenges the prevailing framing of CLSB as solely a vehicle for misinformation by showing it can also circulate verified public-health content (PDF p. 16).
- Integrates network analysis, fact-checking validation, and structural topic modeling to connect coordination structures with discursive strategies (PDF p. 22).
- Demonstrates how political culture and institutional structure shape both the substance and digital form of vaccine coordination — UK safety-focus vs. US freedom-focus (PDF p. 23).
- Offers implications for culturally responsive public-health communication and platform design.

## Methods

The authors collected English-language public Facebook posts from the UK and US between January 2020 and October 2022 via CrowdTangle, using COVID-19 vaccine keyword and hashtag filtering, yielding 3,469,719 posts (PDF p. 7). Posts were classified as pro- or anti-vaccine using the CT-BERT transfer-learning model, built on 5,000 manually annotated posts with inter-coder reliability of Cohen's κ = 0.86 (PDF p. 7). CLSB was detected with the R package CooRnet, which flags entities sharing identical URLs within exceptionally short time intervals (PDF p. 8). A six-metric framework plus network-level attributes (density, modularity, centrality) assessed the scale and structure of coordination networks (PDF p. 8). Content authenticity was assessed by manually verifying each unique URL with Google's Fact Check Explorer, coding each as Problematic, True, or Unknown (inter-coder agreement 94.6%) (PDF p. 8, PDF p. 14). Thematic content was analyzed with Structural Topic Modeling using publication date and country as covariates, selecting 14-topic models for both communities (PDF p. 15).

## Findings

- In the UK, anti-vaccine networks involved more entities and components with the highest average degree (21.88) and density (0.01), indicating decentralized but tightly connected coordination; the US anti-vaccine network was the most fragmented (lowest density 0.003, largest diameter 16) (PDF p. 13).
- In the US, pro-vaccine communities were the most active coordinators (2.65 coordinated shares per entity) with the highest average degree (27.54), forming a cohesive institutional network (PDF p. 13).
- Anti-vaccine networks shared far more problematic and unverifiable content: only 9.6% of UK-Anti URLs were verified true versus 45.6% in UK-Pro; 12% of US-Anti versus 40.4% of US-Pro were verified, with the "Unknown" category dominating anti-vaccine networks (80% UK, 74% US) (PDF p. 14).
- Anti-vaccine coordinated discourse was dominated by vaccine safety issues (59.1%), followed by vaccine refusal (27.3%) and criticism of politicians and Big Pharma (13.5%) (PDF p. 15).
- Pro-vaccine discourse centered on vaccine effectiveness and safety (38.5%), vaccination progress (34.2%), and vaccine efficacy evidence (27.2%), emphasizing data-driven messaging (PDF p. 15).
- Cross-nationally, UK anti-vaccine discourse emphasized scientific skepticism about trials (shaped by Oxford/AstraZeneca scrutiny), while US discourse emphasized vaccination freedom and government overreach (PDF p. 16).
- Pro-vaccine content also diverged: UK messaging emphasized centralized rollout and scientific leadership, while US messaging emphasized incentives, volunteerism, and grassroots efforts (PDF p. 16).

## Limitations

- The dataset captures only public Facebook content in the UK and US, excluding other platforms (e.g., X/Twitter, Telegram) and non-Western contexts (PDF p. 22).
- The BERT-based supervised classifier may introduce classification noise due to limited training data size (PDF p. 22).
- Reliance on CrowdTangle, which emphasizes verified high-reach pages, may overlook coordination among smaller grassroots actors (PDF p. 22).
- Identifying CLSB by link-sharing within short time intervals may capture incidental rather than deliberate coordination (PDF p. 22).
- The study does not directly measure the effects of CLSB on public opinion and behavior (PDF p. 22).

## Connections

This paper builds directly on the CooRnet line of coordinated link sharing research developed in [[Giglietto2020-9d8acdd7]], [[Giglietto2022-0e951ac5]] and [[Giglietto2023-fa71a001]], extending that detection framework to vaccine discourse. Its argument that coordination is ideologically agnostic and that authentic actors also coordinate resonates with [[Nizzoli2020-cf]] and broader coordinated-behavior work such as [[Starbird2019-qv]] and [[Keller2019-nk]]. Within the health-information thread it connects to studies of vaccine and COVID-19 misinformation online, including [[Di-Marco2025-aa]] and [[Di_Marco2026-xu]].
