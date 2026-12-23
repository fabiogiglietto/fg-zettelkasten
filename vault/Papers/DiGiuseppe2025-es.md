---
title: "Scaling open-ended survey responses using LLM-paired comparisons"
aliases: ["Scaling open-ended survey responses using LLM-paired comparisons"]
authors: ["Matthew DiGiuseppe", "Michael E Flynn"]
year: 2025
doi: 10.31235/osf.io/39ajg_v2
bibtex_key: DiGiuseppe2025-es
topics: [llm-augmented-research-methods, survey-methodology-validity]
citation_count: 1
open_access: false
source_url: https://doi.org/10.31235/osf.io/39ajg_v2
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/DiGiuseppe2025-es.mp3
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Scaling open-ended survey responses using LLM-paired comparisons

> DiGiuseppe, M., & Flynn, M. E. (2025). Scaling open-ended survey responses using LLM-paired comparisons. *SocArXiv*. https://doi.org/10.31235/osf.io/39ajg_v2
>
> [View paper](https://doi.org/10.31235/osf.io/39ajg_v2)

## Summary

This paper proposes a method for placing open-ended survey responses on a continuous latent dimension by having large language models (LLMs) make zero-shot *pairwise comparisons* between pairs of responses, then fitting a Bayesian Bradley-Terry (BT) model to recover a latent score for each respondent. The authors argue that forcing LLMs into binary orderings — rather than asking them for absolute numeric ratings — reduces anchoring bias, washes out unobserved biases that do not alter rank order, captures measurement uncertainty, and produces estimates that are more consistent across models of varying size (p. 2). They demonstrate the approach on an open-ended question about how interest rates are determined in the US economy, comparing six LLMs and validating against near-expert human raters.

## Key Contributions

- Introduces and validates a zero-shot LLM pairwise-comparison (PWC) framework combined with a Bayesian Bradley-Terry model to scale open-ended responses on a continuous latent dimension (p. 4).
- Extends prior LLM pairwise-comparison work from sentiment analysis to open-ended survey responses, using zero-shot prompting validated against a near-expert benchmark (p. 5).
- Shows that BT models can be fit as multimembership mixed-effects logistic regressions in standard software (Stan/brms) without customized BT packages, and provides reproducible R code (p. 12).
- Demonstrates how to propagate latent-variable uncertainty into downstream analyses by sampling from the posterior distribution (p. 10).

## Methods

The survey data came from a Prolific quota sample (N≈1,400), collected 6 August 2024 with quotas on age, gender, and partisanship, asking an open-ended question about how interest rates rise or fall (p. 12). Each response was randomly paired with 20 others without replacement, producing roughly 28,000 comparisons across about 1,400 responses (p. 13). Six LLMs of varying sizes — GPT-4o, GPT-4o mini, Llama 3.1 405B, Gemma 3 27B, Gemma 3 4B, and Llama 3.1 8B — were prompted zero-shot to pick which of two statements was more knowledgeable or to declare a tie (p. 12). A Bayesian Bradley-Terry model was fit as a multimembership mixed-effects logistic regression with varying intercepts per respondent using Stan and brms (p. 15). A human benchmark was built by recontacting 20 top-rated respondents to perform 300 pairwise comparisons, compared to LLM judgments via F1 scores. A hidden HTML instruction asking respondents to mention Alan Greenspan was used to detect AI-generated answers (p. 26).

## Findings

- The LLMs produced relatively few ties and high transitivity scores (roughly 95.95 to 99.06), indicating internally consistent judgments.
- The frontier models and mid-sized Gemma 3 27B exceeded an F1 of 0.8 against human raters, while smaller models lagged (p. 17).
- BT estimates aligned with closed-ended measures: respondents with more accurate self-reported and factual Federal Reserve knowledge scored higher.
- Correlations among BT estimates across LLMs all exceeded 0.87, and exceeded 0.95 for the two largest models (p. 19).
- Zero-shot 0–10 ratings were less consistent across models than BT estimates (e.g., 0.85 vs. 0.95 between the two largest models), and several models used only a fraction of the scale (p. 22).
- In a downstream regression predicting support for central bank independence, BT coefficients were about 75% the size of rating-based coefficients and had wider confidence intervals, reflecting incorporated uncertainty (p. 24).
- The hidden-instruction test found 5 of 20 top respondents had used AI to answer the open-ended question (p. 26).

## Limitations

- Researchers must be able to phrase a question that reveals the latent dimension; some concepts are better probed by discrete factual questions.
- Some concepts are harder to identify than others — an additional "uncertainty" illustration showed less cross-LLM agreement, though still more consistent than numerical ratings.
- The accuracy and stability of LLM evaluations depend on model and training-data integrity, which may shift over time.
- The study uses a non-probability Prolific quota sample, limiting generalizability, and covers only one (or two) domains.
- Respondents may use LLMs to answer open-ended questions, threatening data authenticity; the authors detected and removed such cases.
- Prolific participation/response rates were not reported.

## Connections

This paper sits within the LLM-as-annotator and text-as-data literature on validating model judgments against human coders, which is central to [[Le-Mens2025-qz]] and [[Tan2024-vl]], while contributing a survey-methodology application that connects to work on measurement validity in [[Hillygus2026-rd]]. Its use of pairwise comparison and Bayesian scaling to recover a latent respondent trait distinguishes it from the more common single-rating annotation designs elsewhere in these topics.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/DiGiuseppe2025-es.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
