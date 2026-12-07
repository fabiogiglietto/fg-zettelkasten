---
title: "Political Astroturfing on Twitter: How to Coordinate a Disinformation Campaign"
aliases: ["Political Astroturfing on Twitter: How to Coordinate a Disinformation Campaign"]
authors: ["Franziska Keller", "David Schoch", "Sebastian Stier", "JungHwan Yang"]
year: 2019
doi: 10.31235/osf.io/a5gk6
bibtex_key: Keller2019-nk
topics: [coordinated-inauthentic-behavior, electoral-integrity-comparative-politics]
citation_count: 7
open_access: false
source_url: https://doi.org/10.31235/osf.io/a5gk6
podcast_url: 
pdf_available: true
discovery_date: 2026-09-26T08:39:39.445419Z
---

# Political Astroturfing on Twitter: How to Coordinate a Disinformation Campaign

> Keller, F., Schoch, D., Stier, S., & Yang, J. (2019). Political Astroturfing on Twitter: How to Coordinate a Disinformation Campaign. *Political Communication*, 1–25. https://doi.org/10.31235/osf.io/a5gk6
>
> [View paper](https://doi.org/10.31235/osf.io/a5gk6)

## Summary

This paper studies *political astroturfing* — centrally coordinated disinformation campaigns whose participants pose as ordinary, independent citizens — using the 2012 South Korean presidential election as a rare case with offline ground truth. Court proceedings against the National Intelligence Service (NIS) exposed 1,008 Twitter accounts (716 unique) run by state agents to boost conservative candidate Geun-hye Park. The authors argue that astroturfing is best understood not through individual "bot-like" characteristics but through *traces of coordination*, which are structurally unavoidable because any coordinated campaign faces principal-agent problems. They develop a relational detection method grounded in this theory, surface hundreds of additional suspect accounts, and show that despite considerable professional resources the campaign had only modest measurable impact on Twitter discourse.

## Key Contributions

- Empirical characterization of one of the earliest confirmed state-run online disinformation campaigns, using offline ground-truth data linking specific accounts to their instigators.
- A theoretically grounded, relational detection method based on coordination patterns (retweet, co-tweet, and co-retweet networks) rather than bot heuristics.
- Reframes disinformation research from bot detection toward group-level coordination, and broadens "disinformation" to include deception about the *coordinated origin* of otherwise-truthful content.
- Measures campaign influence with multiple metrics instead of anecdote, demonstrating limited impact even under favorable conditions.
- Flags a policy/data-access problem: platform deletion of implicated accounts obstructs ex post disinformation research.

## Methods

The study combines a case study of the NIS operation with a principal-agent theoretical framework from economics and political science. Ground truth comes from court-published account names; Twitter data comes from the SMAD research group's 10% Gardenhose archive (June–December 2012), with 75 million Korean-language tweets and ~195,000 tweets from 702 of the known NIS accounts. The authors build three message-coordination networks — retweet, co-tweet (identical non-retweet message within one minute), and co-retweet — and analyze temporal activity and account-creation patterns. Detection proceeds iteratively via thresholds (e.g. 50% NIS-retweet) and network components, followed by manual inspection. Validation uses account status, activity patterns, and content analysis (keyword correlations, most-retweeted accounts) against random-user, political-keyword, and opinion-leader baselines; impact is assessed via followers, @-mentions, and retweets received.

## Findings

- NIS accounts tweeted mostly during office hours and weekdays, slumped on weekends, and ceased abruptly after exposure on December 11, 2012 — the inverse of organic user rhythms.
- Coordination was pervasive: 48% of NIS tweets were retweets, ~45,000 identical non-retweets were co-tweeted (over half within the same second), and only 17% of retweets were unique, with co-retweeting used by nearly every agent (725 accounts).
- Network structure reflected a division of labor across specific agents, with much traffic circulating inside the campaign's own network.
- The detection method surfaced 834 additional suspect accounts sharing NIS temporal, creation-time, and content signatures.
- Validation was strong: under 10% of suspects remained active (vs. 40% of a random sample), and up to 96% of known NIS accounts were suspended or deactivated.
- NIS and suspect accounts were markedly more political, fixated on hardline North Korea keywords (τ≈0.61–0.66), negatively correlated with regular users and opinion leaders, and amplified right-wing pundits while ignoring popular liberal accounts.
- Despite mutually inflated follower counts (~1,800 vs. the 431 regular-user mean), NIS accounts received fewer @-mentions than ordinary users and a negligible share of all retweets — ~40% of which came from within the campaign.
- No evidence the campaign boosted sympathetic outside accounts or shifted the broader agenda, indicating limited overall impact.

## Connections

This is a foundational empirical study of coordinated inauthentic behavior that reorients detection from bot heuristics toward coordination traces, a move extended by subsequent work on coordinated-sharing and network-based detection such as [[Giglietto2020-9d8acdd7]], [[Nizzoli2020-cf]], and [[Luceri2025-tr]]. Its principal-agent framing of state troll operations and emphasis on behavioral traces connects to analyses of the Russian IRA and comparative troll campaigns like [[Freelon2020-yp]] and [[Kuznetsova2025-nu]]. Its skeptical conclusion that even well-resourced disinformation has limited measurable reach resonates with broader reassessments of misinformation impact such as [[Budak2024-ef]] and [[Allen2020-nj]].
