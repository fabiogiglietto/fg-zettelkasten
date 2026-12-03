---
title: "The cost of reach: Testing the role of ad delivery algorithms in online political campaigns"
aliases: ["The cost of reach: Testing the role of ad delivery algorithms in online political campaigns"]
authors: ["Fabio Votta", "Tom Dobber", "Benjamin Guinaudeau", "Natali Helberger", "Claes de Vreese"]
year: 2025
doi: 10.1080/10584609.2024.2439317
bibtex_key: Votta2025-xz
topics: [platform-governance-and-data-access, social-media-platform-dynamics]
citation_count: 5
open_access: false
source_url: https://doi.org/10.1080/10584609.2024.2439317
podcast_url: 
pdf_available: true
discovery_date: 2025-05-15T00:00:00Z
---

# The cost of reach: Testing the role of ad delivery algorithms in online political campaigns

> Votta, F., Dobber, T., Guinaudeau, B., Helberger, N., & de Vreese, C. (2025). The cost of reach: Testing the role of ad delivery algorithms in online political campaigns. *Political Communication*, *42*, 476–508. https://doi.org/10.1080/10584609.2024.2439317
>
> [View paper](https://doi.org/10.1080/10584609.2024.2439317)

## Summary

This paper audits Meta's ad delivery algorithm to show that pricing and reach of political ads are shaped by automated platform processes that operate beyond advertisers' explicit targeting choices. Working in collaboration with three major Dutch political parties — the VVD (center-right liberals), GroenLinks (Greens), and PvdA (social democrats) — the authors ran 135 identical get-out-to-vote ads across nine mutually exclusive audiences during the 2022 Dutch municipal elections, holding ad content, budget, timing and settings constant so that any differences in price and reach could be attributed to the advertiser account and target audience (PDF p. 2). They find systematic, unequal pricing and reach between parties and across demographic groups that do not consistently track vote share, issue ownership, or voter demographics, raising normative concerns about a level electoral playing field and equal citizen access to political information (PDF p. 2). The paper situates these findings within the "fourth phase of political campaigning" and the emerging EU regulatory debate on political advertising.

## Key Contributions

- Theorizes and empirically takes seriously the role of **ad delivery algorithms** within political microtargeting, showing they introduce unequal treatment not explained by targeting intentions or relevance alone (PDF p. 27).
- Presents the first study to use **real, verified political party advertising accounts** — rather than researcher accounts — to audit Meta's ad delivery algorithm during a nationwide, multi-party European election, improving external validity (PDF p. 3, p. 27).
- Documents concrete pricing and reach inequities between parties and across demographic groups, directly informing policy debates on fairness and price transparency in political advertising (DSA, draft EU Regulation on Political Advertising) (PDF p. 27).

## Methods

The authors conducted a pre-registered algorithm audit study, defined following Bandy (2021) as an empirical investigation of a public algorithmic system for problematic behavior (PDF p. 12). Each of the three parties ran 45 ad campaigns from their official Facebook and Instagram accounts, for 135 ads total, targeting nine audiences (four mutually exclusive pairs plus a no-targeting condition), all using the same "Elke Stem Telt" get-out-to-vote text and images and the "Reach" objective optimizing for unique users (PDF p. 13). Each ad ran simultaneously for seven days (Feb 1–8, 2022), at €2 per ad per day, to hold time and competitive pressure constant (PDF p. 13). To avoid Meta's internal boosting distorting comparisons, each party ran one campaign with individual ad sets each containing a single ad (PDF p. 13). Analysis used linear regression and contrast analyses with cost per 1000 users and total reach as outcomes and target audience, party account, and engagement as predictors (PDF p. 19). Ad delivery bias was computed by subtracting the Meta demographic distribution at delivery (from the Marketing API) from the distribution the ads actually delivered to, by age, gender, and region (PDF p. 23). The study deviated from its pre-registration in response to peer-review concerns (PDF p. 15).

## Findings

- The social democratic **PvdA consistently paid the least and reached the most**, paying 9.24% to 10.74% less per 1000 users than GroenLinks and the VVD despite a small (5.7%) vote share (PDF p. 17).
- **No support for H1**: the party with the plurality of votes (VVD) actually paid the most to reach 1000 users, contrary to the expectation that larger parties would pay less (PDF p. 20).
- **Issue ownership (H2) received only mixed support**: GroenLinks reached environmental audiences more cheaply than the VVD, but the VVD did not pay less to reach economic audiences (PDF p. 25).
- **No support for H3**: GroenLinks had no advantage reaching higher-educated audiences despite having the highest share of college-educated voters (PDF p. 22).
- **Lower-educated audiences were the most expensive and least reached** for every party, costing roughly 5–7 cents more per 1000 users (PDF p. 22).
- **Women were ~6 cents more expensive** to reach than men, and 18–24 year-olds were the most expensive age group (19–24 cents more per 1000 users), patterns echoed in the ad delivery bias measure (PDF p. 24).
- **Not targeting any audience** consistently produced the cheapest price and greatest reach, suggesting the algorithm finds cheap audiences on its own when left unconstrained (PDF p. 18).

## Limitations

- Within-party audience comparisons are confounded by **competitive spillovers** (differing supply and demand for audiences), so differences cannot be fully attributed to the ad delivery algorithm; these analyses are treated as exploratory (PDF p. 26).
- Chosen interest-based targeting criteria may not align with how Meta implicitly measures relevance, and Meta is known to make mistakes assigning interest audiences (PDF p. 25).
- Only **three parties** were studied (n=3), limiting the ability to explain between-account pricing differences such as account history or tiered payment plans (PDF p. 26).
- Parties ran additional ads during the study period, introducing unavoidable **internal competition** as a confounding factor (PDF p. 26).
- The study **deviated from its pre-registration** — restructured hypotheses, exploratory within-party analyses, and dropped delivery-share and relevance variables — due to methodological issues identified in peer review (PDF p. 15).

## Connections

This paper extends the US-focused algorithm-audit tradition (notably Ali et al. and Lambrecht & Tucker on competitive spillovers) into a proportional multi-party European context, and sits within broader work on platform power over political communication such as [[Gillespie2010-as]] and [[van-Dijck2018-up]] on platforms as curators of public discourse. Its focus on how recommendation and delivery systems shape exposure connects to the algorithmic-feed experiments of [[Guess2023-ai]], [[Guess2023-ur]], and [[Gonzalez-Bailon2023-uy]], and to [[Bakshy2015-rn]] on algorithmic versus individual filtering, while its normative framing around fair data access and platform transparency relates to platform-governance work including [[Gillespie2022-jx]].
