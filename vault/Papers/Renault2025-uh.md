---
title: "Republicans are flagged more often than Democrats for sharing misinformation on X’s Community Notes"
aliases: ["Republicans are flagged more often than Democrats for sharing misinformation on X’s Community Notes"]
authors: ["Renault, Thomas", "Mosleh, Mohsen", "Rand, David G"]
year: 2025
doi: 
bibtex_key: Renault2025-uh
topics: [misinformation-exposure-recalibration, platform-governance-and-data-access]
citation_count: 0
open_access: false
source_url: https://scholar.google.com/scholar?q=Republicans%20are%20flagged%20more%20often%20than%20Democrats%20for%20sharing%20misinformation%20on%20X%E2%80%99s%20Community%20Notes
podcast_url: 
pdf_available: true
discovery_date: 2025-06-15T00:00:00Z
---

# Republicans are flagged more often than Democrats for sharing misinformation on X’s Community Notes

> Renault, T., Mosleh, M., & Rand, D. G. (2025). Republicans are flagged more often than Democrats for sharing misinformation on X’s Community Notes. *Proc. Natl. Acad. Sci. U. S. A.*, *122*.
>
> [View paper](https://scholar.google.com/scholar?q=Republicans%20are%20flagged%20more%20often%20than%20Democrats%20for%20sharing%20misinformation%20on%20X%E2%80%99s%20Community%20Notes)

## Summary

This brief report uses X's Community Notes program as a natural test of whether partisan asymmetries in misinformation sharing persist when content is judged by a crowdsourced bridging algorithm rather than by professional fact-checkers. Analyzing 218,382 Community Notes written between January 2023 and June 2024, the authors find that among notes rated "helpful," posts by Republicans are flagged as misleading roughly 2.3 times more often than posts by Democrats. Because the bridging algorithm requires cross-partisan agreement before a note is shown, the authors argue this asymmetry cannot be blamed on liberal bias among fact-checkers, on Republican overrepresentation on the platform, or on a partisan imbalance among note contributors. The upshot: replacing professional fact-checking with community-based systems — as Musk and Zuckerberg have justified by invoking anti-conservative bias — will not eliminate the differential sanctioning of Republican users.

## Key Contributions

- Shows that the partisan asymmetry in misinformation sharing holds under a crowdsourced, bridging-algorithm evaluation system, not just under professional fact-checking.
- Directly rebuts the policy claim that fact-checking is biased against Republicans by demonstrating the asymmetry persists once fact-checkers are removed from the loop.
- Extends prior work that relied on domain-level quality scores or URL-containing posts by evaluating specific claims at the tweet level.
- Introduces a method for inferring user partisanship that combines two follower-based measures with an LLM-based classifier as a tiebreaker.
- Documents topical variation in the asymmetry, with Health-related misinformation showing the largest Republican skew.
- Releases code and a dehydrated tweet dataset for replication.

## Methods

The authors analyzed the full open-source Community Notes dataset, restricting to English-language notes on English tweets from January 2023 to June 2024, yielding 218,382 notes covering 162,228 tweets from 39,140 unique users. User partisanship was inferred by triangulating three methods — Mosleh & Rand's (2022) follower-based partisan score, Barberá's (2015) Bayesian ideal-point estimation, and GPT-4o mini classification of users' 500 most recent tweets — including a user only when at least two methods agreed. The Community Notes bridging algorithm's "helpful" status served as the proxy for whether a flagged tweet was genuinely misleading. A logistic regression predicted helpful status from poster partisanship, controlling for verified status, follower count, tweet volume, and tweet topic (classified via Chuai et al. 2024 into Politics, Science, Health, Economy, Other). As a base-rate check, the authors used X's Pro API to sample 474,394 random English tweets containing the word "the" to estimate the partisan composition of X users.

## Findings

- 60.05% of proposed Community Notes targeted Republican posts versus 39.95% for Democratic posts.
- Notes on Republican tweets reached "helpful" status more often (10.41%) than those on Democratic tweets (6.78%); being Republican increased the odds of a note being rated helpful by 63.49% in the regression.
- Among the 19,569 helpful notes, 69.79% targeted Republican posts and 30.21% targeted Democratic posts — a 2.3:1 ratio.
- The asymmetry is robust to using either follower-based method alone (1.7x with Mosleh & Rand; 2.1x with Barberá).
- Republican overrepresentation in flagged misinformation is largest for Health (81.9%), followed by Politics (73.3%), Science (68.8%), Other (66.9%), and Economy (63.7%).
- In a random sample of tweets, Democrats still post more than Republicans — though the Republican share has grown since Musk's acquisition — ruling out a base-rate explanation.

## Connections

This paper builds directly on [[Mosleh2024-op]], which documents partisan asymmetries in misinformation sharing and account suspensions, and extends that line to a crowdsourced bridging-algorithm setting. It speaks to work evaluating Community Notes as a governance mechanism, including [[Allen2025-ot]], [[Murtfeldt2025-wu]], and [[Bouchaud2026-lr]], and relates to broader debates over the quality and politics of misinformation measurement in [[Gonzalez-Bailon2024-rq]] and [[Budak2024-ef]].
