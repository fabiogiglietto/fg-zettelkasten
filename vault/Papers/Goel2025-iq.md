---
title: "Using co-sharing to identify use of mainstream news for promoting potentially misleading narratives"
aliases: ["Using co-sharing to identify use of mainstream news for promoting potentially misleading narratives"]
authors: ["Pranav Goel", "Jon Green", "David Lazer", "Philip S. Resnik"]
year: 2025
doi: 10.1038/s41562-025-02223-4
bibtex_key: Goel2025-iq
topics: [information-disorder, misinformation-exposure-recalibration]
citation_count: 2
open_access: false
source_url: https://doi.org/10.1038/s41562-025-02223-4
podcast_url: 
pdf_available: true
discovery_date: 2025-06-15T00:00:00Z
---

# Using co-sharing to identify use of mainstream news for promoting potentially misleading narratives

> Goel, P., Green, J., Lazer, D., & Resnik, P. S. (2025). Using co-sharing to identify use of mainstream news for promoting potentially misleading narratives. *Nature Human Behaviour*, 1–18. https://doi.org/10.1038/s41562-025-02223-4
>
> [View paper](https://doi.org/10.1038/s41562-025-02223-4)

## Summary

This paper challenges the dominant source-level paradigm in misinformation research, which classifies whole domains as reliable or unreliable and thereby misses a potentially larger problem: users repurposing factually true articles from mainstream outlets to advance misleading narratives (PDF p. 1). The authors argue that information does not exist independently of its social function — groups of users share true pieces of reporting to support broader claims that may be "less true than the sum of their parts" (PDF p. 3). Using Twitter/X data from May 2018 to November 2021 matched to a U.S. voter file, they identify mainstream articles disproportionately co-shared with "fake" news and extract the narratives present in misinformation content. They find that misinformation-linked narratives occur significantly more often in co-shared mainstream articles than in non-co-shared articles from the same outlets, consistent with strategic repurposing of credible reporting (PDF p. 2). A motivating example is a Washington Post article headlined "Vaccinated people now make up a majority of covid deaths" — strictly true, but readily reusable to support the false narrative that vaccines are ineffective (PDF p. 4).

## Key Contributions

- Introduces a scalable, generalizable co-sharing-based method to identify mainstream articles used in misinformation that domain-level classification would miss (PDF p. 5).
- Systematizes conceptual frameworks emphasizing users' own roles in advancing false and misleading claims, drawing on ideas such as "deep stories" and collective sensemaking (PDF p. 27).
- Demonstrates implications for responsible journalism, encouraging vetting of framing and headlines for repurposing risk (PDF p. 27).
- Provides a processed dataset, codebase, and extracted narrative libraries to enable replication and future research (PDF p. 47).

## Methods

- A panel of over 1.6 million U.S. Twitter users was matched to voter registration records via a commercial voter file (TargetSmart); after retaining English article-sharing tweets from May 2018–November 2021 and keeping URLs shared by at least 20 users, the dataset comprised ~420,000 URLs from ~2,400 domains shared by ~450,000 users (PDF p. 9).
- A weighted co-sharing graph was built between fake-news and reliable URLs, with a graph-pruning algorithm scoring each edge by co-sharing likelihood against a null model that controls for individual article popularity; mainstream articles in the top 1% of scores form the co-shared group and those never in the top 5% form the control group (PDF p. 10).
- Fake-news outlets were classified using the NewsGuard "regularly publishing false content" criterion, chosen for precision (PDF p. 7).
- Narratives were extracted using the open-source `relatio` package, producing entity-action structures at low- and high-dimensional granularity (PDF p. 10).
- Three libraries of potentially misleading narratives were built — all fake-news narratives, recurring (top 1%) fake-news narratives, and narratives from ~24k fact-checked false claims drawn from combined public datasets (PDF p. 11).
- Hypotheses were tested with one-sided Wilcoxon signed-rank tests comparing narrative presence in co-shared versus control articles, repeated across outlet subsets (all reliable, trustworthy, liberal) and both narrative granularities (PDF p. 12).

## Findings

- Across all reliable, trustworthy, and liberal outlet subsets and narrative libraries, potentially misleading narratives occur at significantly higher rates in co-shared articles (PDF p. 13).
- On average a co-shared mainstream article contains 0.94 potentially misleading narratives versus 0.58 for control articles; by ratio, 2.2% versus 1.3% of all narratives are misinformation-linked (PDF p. 13).
- Even controlling for audience partisanship, co-shared articles have about 1.24 times the odds of containing potentially misleading narratives — the effect is not fully attributable to partisan curation (PDF p. 14).
- Co-shared mainstream articles reach more than twice the audience of fake-news articles, with about 121 sharers on average versus 58 for fake news (PDF p. 26).
- Two case studies (vaccine and voter-fraud misinformation) group co-shared articles by their susceptibility to repurposing, including clickbait or incongruent headlines, older articles reintroduced in new contexts, reports of individual fraud cases used as "proof" of widespread fraud, and quoted claims left unrebutted (PDF p. 16, PDF p. 20).
- A manual annotation of 100 tweets found only 3 cases of "share-to-criticize" behavior, suggesting it did not drive the results (PDF p. 30).

## Limitations

- The analysis examines only the content of shared articles, not the text users wrote when sharing them (PDF p. 29).
- The approach considers only external links shared on Twitter, not claims circulating without references or links (PDF p. 30).
- The narrative extraction tool works at the sentence level, which can miss cross-sentence negations or context (PDF p. 33).
- The study uses one particular NewsGuard criterion to classify fake-news outlets and does not quantify the actual amount of misinformation in mainstream articles (PDF p. 32).
- The specific values of narrative presence depend on the keyword-based extraction method and are not intended as precise quantification (PDF p. 32).

## Connections

This paper's critique of source-level domain ratings and its emphasis on how audiences repurpose credible content connects to work on the reach and consumption of fake news, including [[Grinberg2019-ua]] and [[Guess2019-ym]], whose findings about the small share of fake-news exposure the authors directly reinvoke to argue that source-level measures understate the problem. Its framing around the networked, user-driven character of misinformation and collective sensemaking resonates with [[Allen2024-av]] and [[Vosoughi2018-at]] on how information spreads and misleads, and with the "deep stories" and agenda-interaction literature represented by [[Benkler2018-lw]]. Methodologically, the co-sharing graph-pruning and shared-audience network approach builds on the same tradition as [[Gonzalez-Bailon2024-rq]] and [[Budak2024-ef]] in using behavioral traces to characterize the news ecosystem.
