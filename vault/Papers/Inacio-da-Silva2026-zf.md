---
title: "Identifying potentially irregular electoral ads in Facebook during the Brazilian elections"
aliases: ["Identifying potentially irregular electoral ads in Facebook during the Brazilian elections"]
authors: ["Marcio Inacio da Silva", "Lucas de Oliveira", "Pedro Olmo Vaz de Melo", "Oana Goga", "Fabrício Benevenuto"]
year: 2026
doi: 10.1145/3796545
bibtex_key: Inacio-da-Silva2026-zf
topics: [electoral-social-media-analysis, platform-governance-and-data-access]
citation_count: 0
open_access: false
source_url: https://doi.org/10.1145/3796545
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Inacio-da-Silva2026-zf.mp3
pdf_available: true
discovery_date: 2026-02-16T20:52:21.543650Z
---

# Identifying potentially irregular electoral ads in Facebook during the Brazilian elections

> da Silva, M. I., de Oliveira, L., de Melo, P. O. V., Goga, O., & Benevenuto, F. (2026). Identifying potentially irregular electoral ads in Facebook during the Brazilian elections. *ACM Transactions on the Web*. https://doi.org/10.1145/3796545
>
> [View paper](https://doi.org/10.1145/3796545)

## Summary

This paper reports the design and real-world deployment of an independent auditing system, *Facebook Ad Monitor*, built to monitor political advertising on Facebook during Brazil's 2018 national elections and the 2020 local pre-election period. Motivated by the abuse of Meta's targeted advertising during the 2016 US election and by the insufficiency of Meta's voluntary self-declaration system, the authors argue that dishonest advertisers can evade scrutiny simply by not declaring ads as political (PDF p. 3). They operationalise a data-driven definition of "political" — ads similar to those self-declared in Meta's Ad Library — and demonstrate that machine learning classifiers can surface political ads missing from the Ad Library, as well as potentially illegal early electoral advertising in 2020, which Brazilian law forbids (PDF p. 22). The paper positions independent, volunteer-driven auditing as a feasible complement to weak platform self-regulation and under-enforced electoral law (PDF p. 5).

## Key Contributions

- Design and real-world deployment of an independent auditing system (Facebook Ad Monitor), a Chrome/Firefox browser extension forked from AdAnalyst's AdCollector and adapted for Portuguese (PDF p. 8).
- A publicly released gold-standard labeled dataset of political and non-political Facebook ads, plus open-source code.
- An in-depth comparative evaluation of nine machine learning approaches for political ad detection, with the CNN performing strongly (PDF p. 13).
- Empirical evidence that many political ads escape Meta's Ad Library (PDF p. 15) and that potential early electoral advertising occurred in the 2020 pre-election period (PDF p. 22).
- A demonstration that models trained on self-declared sponsored ads can detect undeclared political content in unsponsored page and group posts (PDF p. 19).

## Methods

The authors forked AdAnalyst's AdCollector into a Chrome/Firefox extension that scrapes ads tagged "Sponsored"/"Patrocinado" from volunteers' Facebook feeds, adding Portuguese support (PDF p. 8). Over 2,000 volunteers installed it, of whom 715 were active, yielding 239k unique ads from 40k advertisers between 14 March and 28 October 2018 (PDF p. 10). To train and test classifiers they built a gold-standard set of 20,000 ads — 10,000 self-declared political ads from Meta's Ad Library and 10,000 from AdCollector labeled by three independent annotators who reached near-perfect agreement (Cohen's κ 0.88–0.93) (PDF p. 13). Nine supervised classifiers (Naive Bayes, Random Forest, SVM, Gradient Boosting, Logistic Regression, RNN, LSTM, HAN, and a CNN) were evaluated with 10-fold cross-validation; the CNN used pre-trained 300-dimension Word2Vec C-BoW embeddings, dropout, convolutional filters of sizes 3/4/5 with ReLU, global max-pooling, and a sigmoid output (PDF p. 13). For the 2020 analysis, public posts from pages and groups were collected via the CrowdTangle API and filtered for election-related terms with regular expressions (PDF p. 11).

## Findings

- The CNN achieved 97% accuracy and 97% AUC on the near-balanced dataset and an 89% true positive rate at a 1% false positive rate (PDF p. 4).
- Applying the CNN at a 0.97 threshold to 38,110 electoral-period ads classified 1,133 (about 2.9%) as political, posted by 739 advertisers (PDF p. 15).
- Only 34 of the 1,133 detected political ads had a matching version in the FbAdLibrary2018 dataset, showing most were absent from the Ad Library (PDF p. 17).
- Some advertisers included the required Brazilian disclaimer and tax ID (CPF/CNPJ) in their ad text yet still did not declare the ad as political to Meta, thereby evading Ad Library scrutiny (PDF p. 15).
- In 2020 the model classified 414,874 group posts and 924,589 page posts as political content (PDF p. 19).
- The 2020 analysis surfaced substantial coordinated sharing, with far-right groups more numerous and highly engaged than far-left ones in Brazil (PDF p. 22).

## Limitations

- The volunteer dataset is biased toward young, male, and highly educated users relative to the general Facebook population (PDF p. 11).
- Detailed geographic information (states/cities) about users could not be collected, limiting regional analysis (PDF p. 11).
- Results refer exclusively to the Brazilian scenario, and models were tested only on Portuguese-language ads (PDF p. 25).
- Only a small sample of ads actually running on the platform could be collected, so coverage is incomplete (PDF p. 25).
- Meta's Ad Library is unstable, making it impossible to know exactly how many political ads were missed (PDF p. 10).
- Widespread deployment could prompt campaigns to adopt adversarial strategies exploiting the false-negative rate (PDF p. 25).
- Only regulatory bodies can officially classify content as early electoral propaganda; the authors identify only potentially irregular content (PDF p. 19).

## Connections

This work sits within the strand of electoral-advertising and ad-transparency research that treats platform self-regulation as insufficient and builds independent auditing infrastructure; it resonates with volunteer- and tool-based ad-collection and platform-transparency efforts such as [[Votta2025-xz]] and with broader concerns over researcher data access in [[Rieder2025-ju]] and [[Freelon2018-ao]]. Its focus on coordinated inauthentic sharing across Brazilian groups and pages connects to coordinated-behavior detection work like [[Giglietto2020-9d8acdd7]] and to the Brazilian electoral-misinformation context studied in [[Kansaon2025-id]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Inacio-da-Silva2026-zf.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-facebook-ads-spotting-election-interference/id1866587707?i=1000750088383)
