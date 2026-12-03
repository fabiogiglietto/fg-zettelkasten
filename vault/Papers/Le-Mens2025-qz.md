---
title: "Positioning political texts with large language models by asking and averaging"
aliases: ["Positioning political texts with large language models by asking and averaging"]
authors: ["Gaël Le Mens", "Aina Gallego"]
year: 2025
doi: 10.1017/pan.2024.29
bibtex_key: Le-Mens2025-qz
topics: [llms-for-content-analysis, digital-media-and-political-communication-theory]
citation_count: 41
open_access: false
source_url: https://doi.org/10.1017/pan.2024.29
podcast_url: 
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Positioning political texts with large language models by asking and averaging

> Mens, G. L., & Gallego, A. (2025). Positioning political texts with large language models by asking and averaging. *Political Analysis*, 1–9. https://doi.org/10.1017/pan.2024.29
>
> [View paper](https://doi.org/10.1017/pan.2024.29)

## Summary

This methods letter proposes an "ask and average" approach for positioning political texts in ideological and policy spaces using instruction-tuned large language models such as GPT-4, Llama 3, MiXtral, and Aya. Rather than classifying texts into discrete categories (annotation), the authors treat text *scaling* — producing continuous position estimates — as the core task: they prompt an LLM to score where a tweet or sentence stands on a focal dimension (e.g., 0–100 left-to-right), then average scores to position longer texts or political actors (PDF p. 1). Across four validation tasks, estimates from the best LLMs correlate above .90 with benchmarks built from expert coding, crowdsourcing, or roll-call votes, often matching or beating supervised classifiers trained on large research corpora. The authors frame the method as fast, cheap, reproducible with open models, and applicable to multilingual settings, while cautioning that case-by-case empirical validation remains essential.

## Key Contributions

- Introduces a direct-query "ask and average" method for scaling political texts, extending Le Mens et al.'s typicality-scoring approach to position estimation.
- Validates it across four tasks: US Congress tweets, 117th-Congress senators, UK party manifestos (economic and social dimensions), and EU Parliament speeches in 10 languages.
- Positions the *texts* produced by actors rather than actors by name, making the method applicable even to actors the LLM knows little about (PDF p. 2).
- Distinguishes the approach from prior LLM scaling that used GPT-3 as a probabilistic classifier (Ornstein et al.) or pairwise comparisons (Wu et al.), finding direct asking performs better (PDF p. 2).
- Shows open LLMs (MiXtral 8X22B, Llama 3) can match closed models for English scaling, supporting reproducibility and data protection, and supplies a public replication package on Code Ocean and Dataverse.

## Methods

The authors submitted a user-message prompt instructing the LLM to return a numeric position score for each tweet or sentence (e.g., 0–100 left-to-right, or "NA" for non-political text), with temperature set to 0 and a 20-token cap for determinism, speed, and cost control (PDF p. 3). Longer documents were scored sentence-by-sentence and averaged, mimicking the Benoit et al. human-coder procedure (PDF p. 3). They compared the most recent and largest open and closed LLMs available at the end of May 2024. Benchmarks included: 899 tweets by US Congress members rated by 597 Prolific crowdworkers — chosen because they post-date GPT-4's training cut-off (PDF p. 3); senators of the 117th Congress positioned from random samples of 100 tweets each against Nokken–Poole DW-NOMINATE scores; 18 British party manifestos against Benoit et al.'s expert and crowd coding; and 36 EU Parliament speeches in 10 languages on an anti- to pro-subsidy scale against averaged crowdsourced estimates (PDF p. 4). Supervised baselines included fine-tuned BERT, fine-tuned GloVe embeddings, and a naive Bayes/TF-IDF classifier.

## Findings

- Correlations between the best LLMs' tweet estimates and crowdsourcing are very high and capture both between-party and within-party differences (PDF p. 4).
- No supervised classifier matched the best LLMs, especially for within-party differences (PDF p. 5).
- Senator estimates from averaged tweet scores correlate highly with roll-call DW-NOMINATE scores, overall and within party, and also with campaign-funding (CF) scores, though less so within party (PDF p. 5).
- Manifesto estimates from the best LLMs are very highly correlated with expert coding, comparable to crowdworker estimates, even without describing the policy dimension (PDF p. 5).
- For multilingual EU speeches, GPT-4o (and to a lesser extent GPT-4 Turbo, MiXtral 8X22B, Llama 3 70B, Aya 23 35B) correlate highly with the benchmark, overall and split by vote (PDF p. 6).
- LLM querying is dramatically cheaper than human coding: about $1.5 versus £1,626 for the 900 tweets (PDF p. 8).
- LLM tweet estimates are about as accurate as the average of four or more independent human coders (PDF p. 7).

## Limitations

- Validity of estimates is bounded by the information contained in the submitted texts; results may differ from expert-survey-based measures because the inputs differ (PDF p. 8).
- Some LLMs perform better in certain languages than others, which can bias downstream econometric analyses (PDF p. 8).
- Single-prompt positioning of long documents (manifestos) yields lower performance than sentence-by-sentence averaging (PDF p. 8).
- LLMs can generate biased and unreliable results in some settings, so case-by-case empirical validation remains essential (PDF p. 8).

## Connections

Within this register, the paper sits alongside other work validating LLMs as measurement instruments for content analysis; [[Tornberg2026-lc]] is cited here as evidence that LLMs can match human coders on annotation tasks, and this paper extends that line from discrete annotation to continuous scaling. It is broadly relevant to validation-focused LLM content-analysis studies such as [[Balluff2026-if]] and [[Dierickx2026-tw]], which share the concern that LLM outputs require careful benchmarking before use.
