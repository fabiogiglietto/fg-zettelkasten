---
title: "Positioning political texts with large language models by asking and averaging"
aliases: ["Positioning political texts with large language models by asking and averaging"]
authors: ["Gaël Le Mens", "Aina Gallego"]
year: 2025
doi: 10.1017/pan.2024.29
bibtex_key: Le-Mens2025-qz
topics: [llm-augmented-research-methods, election-campaigns-and-political-communication]
citation_count: 44
open_access: false
source_url: https://doi.org/10.1017/pan.2024.29
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Le-Mens2025-qz.mp3
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Positioning political texts with large language models by asking and averaging

> Mens, G. L., & Gallego, A. (2025). Positioning political texts with large language models by asking and averaging. *Political Analysis*, 1–9. https://doi.org/10.1017/pan.2024.29
>
> [View paper](https://doi.org/10.1017/pan.2024.29)

## Summary

This paper introduces a simple, general-purpose method for positioning political texts along ideological and policy dimensions using instruction-tuned large language models. The core idea — "ask and average" — is to prompt an LLM for a numeric position score (for example, 0–100 on a left-to-right scale) for each tweet or sentence, then average those scores to locate political actors or longer documents in a latent space (p. 3). Rather than positioning politicians by name, the method scores the *texts* actors produce, making it applicable even to actors the model knows little about (p. 2). Across four scaling tasks, the best LLMs produce estimates correlating above .90 with benchmarks drawn from expert coding, crowdsourcing, or roll-call votes, frequently outperforming supervised classifiers while being far cheaper, faster, and reproducible with open models (p. 1). The authors nonetheless stress that case-by-case empirical validation remains essential.

## Key Contributions

- Introduces an "ask and average" method for scaling political texts in ideological and policy spaces with instruction-tuned LLMs.
- Validates the approach across four distinct tasks: congressional tweets, senators, British party manifestos, and multilingual EU Parliament speeches.
- Shows that open LLMs (MiXtral, Llama 3) can match closed models for English scaling, supporting reproducibility and data protection.
- Provides direct comparisons of cost, speed, and accuracy against supervised classifiers and human coding.
- Supplies a public replication package on Code Ocean and Dataverse.
- Distinguishes its direct-asking approach from earlier LLM scaling that used GPT-3 as a probabilistic classifier, finding direct asking performs better (p. 2).

## Methods

The authors submitted a user-message prompt instructing the LLM to return a numeric position score for each tweet or sentence, with temperature set to 0 for replicability (p. 3). For longer documents they scored each sentence and averaged the scores, mimicking the human-coder procedure of Benoit et al. (p. 3). They compared several recent large LLMs — closed and open — available at the end of May 2024. Benchmarks and test sets were:

- 900 tweets by US Congress members rated by 597 Prolific crowdworkers, chosen to fall outside GPT-4's training data (p. 3).
- Senators of the 117th Congress positioned from random samples of 100 tweets each, benchmarked against Nokken–Poole DW-NOMINATE scores.
- 18 British party manifestos positioned on economic and social policy dimensions against Benoit et al.'s expert and crowd coding.
- 36 EU Parliament speeches in 10 languages positioned on an anti- to pro-subsidy dimension against crowdsourced estimates (p. 4).

As baselines they used probabilistic text classifiers including fine-tuned BERT, GloVe embeddings, and a naive Bayes/TF-IDF classifier.

## Findings

- Correlations between the best LLMs' tweet estimates and crowdsourcing are very high, capturing both between-party and within-party differences (p. 4).
- No supervised classifier matched the best LLMs, especially for within-party differences (p. 5).
- Averaged tweet scores yield senator estimates highly correlated with roll-call-based DW-NOMINATE scores, overall and within party (p. 5).
- Manifesto estimates from the best LLMs correlate very highly with expert coding — comparable to crowdworker estimates — even without describing the policy dimension.
- For multilingual EU speeches, GPT-4o and some other top models show high correlation with the benchmark, overall and split by vote.
- LLM querying is dramatically cheaper than human coding: about $1.5 versus £1,626 for the 900 tweets (p. 8).
- LLM tweet estimates are about as accurate as the average of four or more independent human coders.

## Limitations

- The validity of estimates is bounded by the information contained in the submitted texts.
- Some LLMs perform better in certain languages, which can bias downstream econometric analyses.
- Single-prompt positioning of long documents performs worse than sentence-by-sentence averaging.
- LLMs can generate biased and unreliable results in some settings, so case-by-case empirical validation remains essential.
- Estimates may diverge from expert-survey-based measures because the inputs differ.

## Connections

This paper is a methodological anchor for LLM-based measurement of political content, directly relevant to work validating LLMs against human coders such as [[Votta2025-xz]] and to studies of LLM reliability and bias in political classification like [[Alizadeh2026-es]]. Its focus on scaling party and candidate positions from text connects to campaign-communication research in the register, though most topic-adjacent papers address different measurement targets.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Le-Mens2025-qz.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
