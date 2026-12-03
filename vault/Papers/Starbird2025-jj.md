---
title: "What is going on? An evidence-frame framework for analyzing online rumors about election integrity"
aliases: ["What is going on? An evidence-frame framework for analyzing online rumors about election integrity"]
authors: ["Kate Starbird", "Stephen Prochaska", "Ben Yamron"]
year: 2025
doi: 10.1145/3757522
bibtex_key: Starbird2025-jj
topics: [information-disorder, electoral-social-media-analysis]
citation_count: 8
open_access: false
source_url: https://doi.org/10.1145/3757522
podcast_url: 
pdf_available: true
discovery_date: 2025-10-15T00:00:00Z
---

# What is going on? An evidence-frame framework for analyzing online rumors about election integrity

> Starbird, K., Prochaska, S., & Yamron, B. (2025). What is going on? An evidence-frame framework for analyzing online rumors about election integrity. *Proceedings of the ACM on Human-Computer Interaction*, *9*, 1–37. https://doi.org/10.1145/3757522
>
> [View paper](https://doi.org/10.1145/3757522)

## Summary

This paper investigates how online rumors about election integrity formed during the 2022 U.S. midterm election, focusing on Twitter conversations around voting-machine problems in Maricopa County, Arizona (PDF p. 1). The authors adapt Klein's data-frame theory of collective sensemaking, operationalizing online rumoring as a two-way interaction between **evidence sharing** and **framing**. Their central argument is that misleading election rumors were overwhelmingly built from *real* evidence reinterpreted through distorted political frames rather than from explicitly false claims — locating the crux of the misinformation problem in the interactions between evidence and frames, not merely in "bad facts" (PDF p. 1). The case is especially apt: Maricopa, a swing-state county with a history of real voting issues (SharpieGate in 2020) and false fraud conspiracies, saw genuine Election-Day printer/tabulator failures that catalyzed multiple rumors (PDF p. 5).

## Key Contributions

- **Theoretical:** Reconceptualizes online rumoring and misinformation as emerging through interactions between evidence and frames rather than as simply false facts.
- **Methodological:** Adapts Klein's data-frame theory to online rumoring and develops a coding scheme analyzing evidence and framing in quoted tweets and their comments.
- Demonstrates how a tweet's latent or implied frame — visible to its in-group audience but not necessarily to outsiders — can be inferred from the framing actions in its comments.
- **Empirical:** Illuminates the collaborative dynamics that generate "rigged election" rumors during a live electoral event.
- Offers an alternative way to operationalize misinformation that captures cases missed by approaches focused on explicitly false claims or links to low-quality websites (PDF p. 27).

## Methods

The authors used a grounded, interpretative, mixed-method approach to Twitter data collected in real time via the then-public Streaming API (PDF p. 5). From a ~1T-tweet election dataset, they scoped a focused subset of 1.8M tweets posted November 8–9, 2022, related to Arizona voting issues, locations, and remedies (PDF p. 5). Work proceeded across five stages: exploratory analysis, coding scheme development, sampling, closed coding, and analysis (PDF p. 5). The coding scheme had four components — relevance, evidence, interpretations, and framing — applied separately to quoted tweets and their comments (PDF p. 6). Three researchers independently coded 479 tweets across ten samples drawn at three engagement levels (top 20, random top 100, random top 500) plus top and random comments and a fully random sample of 60, using majority-rule and consensus arbitration with Krippendorff's Alpha for inter-rater reliability (PDF pp. 9–10).

## Findings

- About 70% of coded tweets related to election administration, underscoring the prominence of election integrity in the conversation (PDF p. 18).
- Asserted evidence was far more common in highly quoted tweets (82%) than in the random sample (45%), suggesting evidence was a valuable commodity for rumor-spreaders (PDF p. 18).
- The prevailing meta-frame was **poor election integrity**, present in 78% of coded tweets, with election fraud the most common specific frame (PDF p. 20).
- The three widely shared "poll worker" video tweets (from conservative activists Bowyer, Kirk, and Johnson) contained real evidence and mostly no false claims, yet their comments repeatedly added poor-election-integrity framing (PDF pp. 14–15).
- Of 359 comment tweets, 233 took a framing action toward the tweet they quoted — adding, echoing, escalating, or countering frames (PDF p. 21).
- Implied frames in evidence-only quoted tweets became visible through comments, which often added or escalated the poor election integrity frame — a "call and response" dynamic observed from influencers on both sides (PDF pp. 22–23).
- Aggregate framing actions correlated with engagement ratios: quoted tweets whose comments added or countered frames had significantly lower retweet-to-comment ratios than those whose comments supported or escalated frames (PDF pp. 23–24).

## Limitations

- Relies on a single case study, so findings — especially the quantitative patterns — may not generalize to other rumors or rumor types (PDF p. 27).
- Coded data are not representative of all tweets in the broader dataset and focus on quoted tweets and comments rather than retweets and replies (PDF p. 27).
- Unstable Twitter APIs at the time of collection meant the tweet data were incomplete (PDF p. 27).
- The work reflects an era of open Twitter data collection that no longer exists, making follow-up research challenging (PDF p. 27).
- Inter-rater reliability was below the reliable range for whether a tweet had a frame (0.661) and for the specific frame (0.585), requiring layered arbitration (PDF p. 10).

## Connections

This paper is a core node in information-disorder and electoral-social-media research that reconceptualizes misinformation as collaborative sensemaking rather than discrete false claims; it connects most directly to [[Prochaska2025-ef]] and [[Prochaska2026-pr]] (sharing an author and research program) and to work on networked framing, rumor amplification, and participatory disinformation such as [[Marwick2025-ov]], [[Marwick2026-qd]], and [[Starbird2019-qv]]. Its argument that real evidence is weaponized through distorted frames speaks to debates on how to operationalize misinformation — a contrast with link-to-low-quality-site approaches represented by [[Allcott2017-yz]], [[Guess2021-ym]], and [[Grinberg2019-ua]] — and to the broader study of election-integrity rumors in [[Wack2026-bt]].
