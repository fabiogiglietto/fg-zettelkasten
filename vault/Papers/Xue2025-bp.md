---
title: "Facts or feelings? Leveraging emotionality as a fact-checking strategy on social media in the United States"
aliases: ["Facts or feelings? Leveraging emotionality as a fact-checking strategy on social media in the United States"]
authors: ["Haoning Xue", "Jingwen Zhang", "Xinzhi Zhang"]
year: 2025
doi: 10.1177/20563051251318172
bibtex_key: Xue2025-bp
topics: [information-disorder, climate-and-misinformation-message-interventions]
citation_count: 3
open_access: false
source_url: https://doi.org/10.1177/20563051251318172
podcast_url: 
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Facts or feelings? Leveraging emotionality as a fact-checking strategy on social media in the United States

> Xue, H., Zhang, J., & Zhang, X. (2025). Facts or feelings? Leveraging emotionality as a fact-checking strategy on social media in the United States. *Social Media + Society*, *11*, 20563051251318172. https://doi.org/10.1177/20563051251318172
>
> [View paper](https://doi.org/10.1177/20563051251318172)

## Summary

This observational study asks whether fact-checking organizations' growing use of emotional language ("emotionality") helps or hurts their mission. Analyzing 49,270 fact-checking posts and 525,604 comments from 10 U.S. IFCN-verified organizations on Facebook (October 2017–October 2022), the authors show that emotionality reliably boosts public engagement but is negatively associated with public sentiment toward fact-checked targets — including targets whose claims were verified as *true*. The paper frames this as a tension between engagement-driven emotionality and journalistic objectivity, arguing that a strategy that increases visibility may simultaneously undermine fact-checking effectiveness through a spillover effect. (PDF p. 1)

## Key Contributions

- Assembles what the authors describe as the most comprehensive fact-checking dataset to date, combining both posts and their comments across five years and 10 organizations. (PDF p. 11)
- Introduces entity-targeted sentiment analysis to precisely measure public sentiment toward specific fact-checked targets rather than overall post sentiment. (PDF p. 7)
- Documents an "emotional turn" and a negativity bias in fact-checking language, extending journalism theory into the fact-checking context. (PDF p. 11)
- Reveals an unintended spillover effect: emotionality lowers public sentiment even toward truthful claims, with practical and policy implications. (PDF p. 12)

## Methods

Posts were collected via CrowdTangle for 10 IFCN-verified U.S. organizations (five editorial, e.g., Reuters, Washington Post; five independent, e.g., Snopes, PolitiFact) and filtered to fact-checking content using URL keywords (PDF p. 4). Comments were scraped with Facepager, retrieving up to the top 25 most relevant comments per post (PDF p. 6). Emotionality was operationalized as sentiment magnitude (0 to positive infinity, valence-independent) from the Google Cloud Natural Language API, and public sentiment toward targets via entity-targeted sentiment analysis, where targets are entities appearing in both a post and its comments (PDF p. 7). Fact-checking labels and topic hashtags were scraped with Beautiful Soup and annotated for veracity (false/mixture/true/unknown) and topic by two trained coders with acceptable intercoder reliability (PDF p. 6). The authors modeled engagement with negative binomial regression and sentiment and emotionality–veracity relations with linear regression, controlling for post length, posting time, and follower count (PDF p. 8).

## Findings

- Emotionality in fact-checking posts rose roughly 13.5% over the study period, with spikes around the 2018 midterms, the 2020 presidential election, and the late-2021 COVID-19 Omicron outbreak. (PDF p. 8)
- Editorial fact-checkers used higher emotionality (M = 0.64) than independent fact-checkers (M = 0.52) — an unexpected reversal of the assumption that editorial outlets uphold stricter objectivity. (PDF p. 9)
- Emotionality was positively associated with overall engagement and with nearly all nine individual Facebook engagement metrics; sharing showed one of the strongest associations. (PDF p. 9)
- Emotionality was negatively associated with public sentiment toward fact-checked targets across adjusted and unadjusted models. (PDF p. 9)
- Fact-checked false information carried more emotionality (M = 0.55) than true (M = 0.40), mixture, or unknown information, supporting a negativity-bias hypothesis. (PDF p. 9)
- The negative sentiment association held for both true and false fact-checked information; emotionality was positively associated with sentiment only for unknown information, indicating a spillover effect onto truthful claims. (PDF p. 9)

## Limitations

- Engagement is operationalized only through reception-oriented Facebook metrics, omitting production-oriented engagement such as citizen fact-checking. (PDF p. 13)
- Entity-targeted sentiment scores do not capture the full attitudinal space or contextual meaning of comments. (PDF p. 13)
- The data distribution is imbalanced, with findings predominantly driven by independent organizations such as Snopes.com and by skewed veracity-label counts. (PDF p. 13)
- The study is observational and correlational; experiments are needed to establish causal effects. (PDF p. 13)

## Connections

This paper sits within the fact-checking and information-disorder literature on how corrections are communicated and received; it connects to work on the production and economics of fact-checking organizations such as [[Mahl2026-hc]], which it cites regarding independent fact-checkers' funding constraints. Its focus on emotionality, engagement, and virality complements broader studies of misinformation correction and intervention design, while its negativity-bias and spillover findings resonate with concerns about trust and backfire in corrective messaging.
