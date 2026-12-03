---
title: "Connective action and digital repression during China’s COVID-19 protests: a computational analysis of multilingual coordinated activity on Twitter"
aliases: ["Connective action and digital repression during China’s COVID-19 protests: a computational analysis of multilingual coordinated activity on Twitter"]
authors: ["Aytalina Kulichkina", "Paul Balluff", "Nicola Righetti", "Annie Waldherr"]
year: 2026
doi: 10.1140/epjds/s13688-026-00637-2
bibtex_key: Kulichkina2026-zk
topics: [coordinated-inauthentic-behavior, computational-methods-for-social-media-research]
citation_count: 3
open_access: false
source_url: https://doi.org/10.1140/epjds/s13688-026-00637-2
podcast_url: 
pdf_available: true
discovery_date: 2026-03-14T09:23:35.278524Z
---

# Connective action and digital repression during China’s COVID-19 protests: a computational analysis of multilingual coordinated activity on Twitter

> Kulichkina, A., Balluff, P., Righetti, N., & Waldherr, A. (2026). Connective action and digital repression during China’s COVID-19 protests: a computational analysis of multilingual coordinated activity on Twitter. *EPJ Data Science*, 1–25. https://doi.org/10.1140/epjds/s13688-026-00637-2
>
> [View paper](https://doi.org/10.1140/epjds/s13688-026-00637-2)

## Summary

This paper studies coordinated communication on Twitter during the late-November 2022 COVID-19 protests in the People's Republic of China (the "white paper" movement), when citizens used VPNs to evade domestic censorship while opponents flooded the platform with counter-narratives. Combining a coordination-detection algorithm with multilingual topic modeling, the authors identify 13,557 accounts involved in 739,819 coordinated sharing instances and categorize what they amplified across simplified Chinese, traditional Chinese, and English (PDF p. 1). Drawing on Toepfl's theory of authoritarian publics and Earl et al.'s digital repression typology, they classify protest-supporting content as leadership-critical, policy-critical, or descriptive, and repression-supporting content as government propaganda, distracting information, or demoralizing content. Their central argument is that coordination is not inherently malicious — it serves both protesters seeking amplification and repressors seeking to suppress dissent — and that while protest amplification was most efficient in simplified Chinese, digital repression chiefly targeted global English-speaking audiences (PDF p. 2).

## Key Contributions

- Extends the digital repression typology by identifying **demoralizing content** as a distinct, new form of covert information channeling aimed at delegitimizing protests and deterring user engagement, operating alongside (not replacing) existing tactics (PDF p. 17).
- Introduces a methodological framework combining coordinated behavior detection with topic modeling to classify protest- and repression-related content across languages.
- Integrates the theory of authoritarian publics with the concept of digital repression to analyze online protest–repression dynamics.
- Demonstrates that digital repression can transcend borders on global platforms, targeting international English-speaking audiences to reduce foreign support (PDF p. 17).
- Disentangles coordination from the analytical lens of inauthentic behavior, treating it as a neutral amplification mechanism available to both sides (PDF p. 6).

## Methods

The authors collected over 12.4 million protest-related tweets using Twitter API v2 and the academictwitteR package, applying 61 keyword terms across the three languages from November 25 to December 19, 2022 (PDF p. 7). Coordination was operationalized as repetitive co-retweeting: tweets co-retweeted at least twice within a 120-second window, detected with the CooRTweet package using a minimum repetition of 2 and a minimum edge weight of 3 (99.5th percentile), with detection restricted to the active protest period (Nov 25–Dec 7) (PDF p. 8). A Computational Grounded Theory approach integrated BERTopic topic modeling (via a multilingual Sentence-BERT embedding model) with iterative qualitative interpretation; the model clustered 30,886 unique coordinated tweets into 161 topics, which two language-proficient authors independently tagged (PDF p. 8). Topic categorization was validated on a 5% random sample (weighted macro F1 = 0.81), communities were detected with the Louvain algorithm, and languages were distinguished via a dictionary-based classification separating simplified from traditional Chinese (PDF p. 9).

## Findings

- Nine percent of the tweets captured during the protests were retweets amplified by coordinated accounts, with simplified Chinese the most coordinated language, followed by English (PDF p. 10).
- Policy-critical tweets formed the largest category, reflecting coordinated efforts to amplify dissatisfaction with COVID-19 policies; leadership-critical tweets surged during the countrywide protests around November 26–28 (PDF p. 11).
- Accounts posting demoralizing content and distracting information were significantly younger than those associated with other topic categories (PDF p. 12).
- A chi-square test confirmed demoralizing content was strongly overrepresented in English and underrepresented in Chinese, while descriptive content was overrepresented in simplified Chinese (PDF p. 14).
- The ten largest communities accounted for about 85.4% of all co-retweets, each centered on a single language and a single goal — supporting protests or promoting repression (PDF p. 15).
- Distracting information had the shortest retweet delays (new content promoted instantly), while demoralizing content reactivated older material during protest peaks, a pattern that diverges from typical commercial spam dynamics and hints at strategic, demand-driven use (PDF p. 13).
- Government propaganda was the least frequent category and appeared primarily in simplified Chinese, suggesting an effort to shape opinion within the PRC (PDF p. 14).

## Limitations

- The sample lacks deleted tweets, particularly those removed during the first three days of protests, and may miss self-censored content (PDF p. 18).
- The analysis is limited to a single platform, representing only one segment of a fragmented communication ecology (PDF p. 18).
- Data collection relied on a comprehensive but not exhaustive keyword list, potentially excluding protest-related tweets, especially image- or video-heavy ones (PDF p. 18).
- The operationalization focused only on co-retweeting, potentially overlooking other coordination forms such as URL sharing, hashtag co-use, or coordinated replies (PDF p. 19).
- The study makes no definitive claims about the identities of entities organizing protest or repression, speaking to effects rather than attribution (PDF p. 19).
- The analysis focuses on tweet- and retweet-level coordination rather than systematic account-level profiling of coordinated actors (PDF p. 19).

## Connections

This paper exemplifies a growing line of work that treats coordinated behavior as analytically distinct from "coordinated inauthentic behavior," arguing that authentic activists and repressive actors alike exploit the same amplification mechanisms — a reframing shared by much of the computational-methods-for-social-media-research literature on coordination detection. Its use of co-retweet coordination detection and community structure connects to methodological strands running through [[Nizzoli2020-cf]], [[Luceri2025-tr]], and [[Giglietto2022-b30e8b4e]], while its focus on protest mobilization and state-linked information operations resonates with research on connective action and digital repression in authoritarian contexts.
