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
podcast_url: 
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Scaling open-ended survey responses using LLM-paired comparisons

> DiGiuseppe, M., & Flynn, M. E. (2025). Scaling open-ended survey responses using LLM-paired comparisons. *SocArXiv*. https://doi.org/10.31235/osf.io/39ajg_v2
>
> [View paper](https://doi.org/10.31235/osf.io/39ajg_v2)

## Summary

This methods paper (forthcoming at *Public Opinion Quarterly*) proposes using large language models to scale open-ended survey responses on a continuous latent dimension. Rather than asking an LLM to place each response on a numeric scale, the authors prompt LLMs to make zero-shot pairwise comparisons between pairs of responses — judging which "wins" or declaring a tie — and then fit a Bayesian Bradley-Terry (BT) model to recover a latent score for each respondent (PDF p. 4). They argue this approach reduces anchoring bias, incorporates measurement uncertainty, enables finer discrimination, and is more flexible than one-shot numeric ratings or MLE-based BT fitting. The method is demonstrated on an open-ended question about how interest rates rise and fall in the US economy, using six LLMs of varying sizes and validated against near-expert human raters (PDF p. 2).

## Key Contributions

- Introduces and validates a zero-shot LLM pairwise-comparison framework combined with a Bayesian Bradley-Terry model to scale open-ended survey responses on a continuous latent dimension (PDF p. 4).
- Extends prior LLM pairwise-comparison work (e.g. Wu et al. on tweet sentiment) from sentiment analysis to open-ended survey responses, using zero-shot prompting validated against a close-to-expert benchmark (PDF p. 5).
- Shows how BT models can be estimated as multimembership mixed-effects logistic models in standard software (Stan/brms) without customized BT packages, with reproducible R code (PDF p. 12).
- Demonstrates how to propagate latent-variable uncertainty into downstream analyses by sampling from the posterior distribution (PDF p. 10).

## Methods

- Survey data came from a Prolific quota sample (N=1,400, age/gender/partisanship quotas) collected 6 August 2024, asking respondents to explain in 2–3 sentences how interest rates go up or down (PDF p. 12).
- Each response was randomly paired with 20 others without replacement, yielding roughly 28,000 comparisons across about 1,400 responses (PDF p. 13).
- Six LLMs of varying sizes (GPT-4o, GPT-4o mini, Llama 3.1 405B, Gemma 3 27B, Gemma 3 4B, Llama 3.1 8B) were prompted zero-shot to pick the more knowledgeable of two statements or declare a tie (PDF p. 12).
- A Bayesian Bradley-Terry model was fitted as a multimembership mixed-effects logistic regression in Stan/brms, with varying intercepts per respondent; ties were resolved by randomly assigning wins (PDF p. 15).
- A human benchmark was built by recontacting 20 top-rated respondents to perform 300 pairwise comparisons, then comparing LLM judgments via F1 scores (PDF p. 14).
- AI-generated responses were detected via a hidden HTML instruction asking respondents to mention Alan Greenspan (PDF p. 26).

## Findings

- LLMs produced relatively few ties and high transitivity scores (roughly 95.95 to 99.06), indicating consistent judgments (PDF p. 13).
- The large frontier models and the mid-sized Gemma 3 27B exceeded an F1 score of 0.8 against human raters, while smaller models lagged (PDF p. 17).
- BT estimates aligned with closed-ended measures: respondents with more accurate self-reported and factual knowledge of the Federal Reserve scored higher (PDF p. 18).
- Correlations among BT estimates across LLMs all exceeded 0.87, and exceeded 0.95 for the two largest models (PDF p. 19).
- Zero-shot 0–10 ratings were less consistent across models than BT estimates (e.g., 0.85 vs. 0.95 between the two largest models), and several models used only a fraction of the scale (PDF p. 22).
- In a downstream regression predicting support for central bank independence, BT coefficients were about 75% the size of rating coefficients and had wider confidence intervals reflecting incorporated uncertainty (PDF p. 24).
- The hidden-instruction test found 5 of 20 top respondents had used AI to answer the open-ended question (PDF p. 26).

## Limitations

- Researchers must be able to phrase a question that reveals the latent dimension; some concepts are better probed by discrete factual questions (PDF p. 25).
- Some concepts are harder to identify than others — an additional "uncertainty" illustration showed less cross-LLM agreement, though still more consistent than numerical ratings (PDF p. 25).
- Accuracy and stability of LLM evaluations depend on the integrity of the model and training data, which may not be stable over time (PDF p. 26).
- The study uses a non-probability Prolific quota (convenience) sample, limiting generalizability, and covers only one (or two) domains (PDF p. 29).
- Respondents may use LLMs to complete open-ended questions, threatening data authenticity; the authors detected and removed such cases (PDF p. 26).
- Participation/response rates from Prolific were not provided (PDF p. 29).

## Connections

This paper sits in the LLM-annotation and text-as-data literature and speaks directly to concerns about validity and consistency of LLM-based measurement, making it most naturally paired with work on survey-methodology validity and LLM-augmented research methods. Among the listed topic papers, none is clearly and specifically about LLM pairwise-comparison scaling or Bayesian Bradley-Terry estimation, so the intellectual overlap is at the general level of using LLMs to annotate or scale social-science data rather than a direct methodological lineage.
