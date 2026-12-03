---
title: "LLMs can infer political alignment from online conversations"
aliases: ["LLMs can infer political alignment from online conversations"]
authors: ["Byunghwee Lee", "Sangyeon Kim", "Filippo Menczer", "Yong-Yeol Ahn", "Haewoon Kwak", "Jisun An"]
year: 2026
doi: 
bibtex_key: Lee2026-je
topics: [llms-for-content-analysis, political-polarization-and-partisanship]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2603.11253v2
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Lee2026-je.mp3
pdf_available: true
discovery_date: 2026-03-14T13:25:43.225280Z
---

# LLMs can infer political alignment from online conversations

> Lee, B., Kim, S., Menczer, F., Ahn, Y., Kwak, H., & An, J. (2026). LLMs can infer political alignment from online conversations. *arXiv [cs.SI]*.
>
> [View paper](http://arxiv.org/abs/2603.11253v2)

## Summary

This paper tests whether large language models can infer a person's hidden political alignment from their online discourse — including conversations that are not explicitly political. Using self-identified Republican and Democratic debaters on Debate.org (DDO) and partisan-community-labeled Reddit users, the authors show that GPT-4o and Llama-3.1-8B reliably classify Republican vs. Democratic alignment, outperforming traditional supervised classifiers and doing so without any task-specific training (PDF p. 1). Accuracy rises when text-level predictions are aggregated to the user level using model confidence, and when the source text comes from topics semantically or socially adjacent to politics. The authors frame this within the literature on inferring sensitive traits from digital traces, arguing that LLMs natively encode socio-cultural correlates — a capability with real research value but serious privacy risks, notably political micro-targeting (PDF p. 2).

## Key Contributions

- Demonstrates that LLMs can detect political alignment even in general-domain, non-political discourse without task-specific training data (PDF p. 1).
- Introduces and compares confidence-based user-level aggregation methods — confidence-weighted and maximum-confidence averaging — that substantially improve inference (PDF p. 7).
- Shows that cross-category variation in inference performance is explainable by semantic and social proximity to political discourse (PDF p. 11).
- Provides a word-level confidence analysis identifying which lexical cues, including politicized cultural references, drive accurate inference (PDF p. 13).
- Benchmarks LLMs against conventional supervised classifiers across two platforms, with robustness checks for user activity and stricter general-topic filtering (PDF p. 31).
- Highlights privacy and societal risks (e.g., political micro-targeting) of native LLM inference capabilities (PDF p. 16).

## Methods

The authors analyzed 22,265 arguments across 18,602 DDO debates from 3,511 self-identified partisan debaters (1,776 Republican, 1,735 Democrat), using the 23 pre-defined debate categories, with "Politics" treated as political and all others as general (PDF p. 4). On Reddit, they labeled users by positive-feedback activity in r/Conservative and r/democrats, sampled 1,000 users per subreddit, and retrieved up to 100 recent comments each across all subreddits, concatenating comments per subreddit into single texts; GPT-4o then classified each subreddit into the same 23 categories from its description (PDF p. 4). Community-based Reddit labels were validated by five annotators (mean accuracy 0.85, majority-vote 0.92, Fleiss κ = 0.576) (PDF p. 4). Two LLMs — proprietary GPT-4o and open-source Llama-3.1-8B — were prompted to output an inferred party and an integer confidence score from 1 to 5 (PDF p. 5). Three user-level aggregation strategies were compared: majority vote, confidence-weighted average, and maximum-confidence average (PDF p. 7). Semantic proximity to "Politics" was measured via Sentence-BERT cosine similarity and social proximity via user Jaccard similarity and NPMI (PDF p. 12), and LLMs were benchmarked against Naive Bayes, Logistic Regression, SVM, Random Forest, and XGBoost with TF-IDF and S-BERT features under 5-fold cross-validation (PDF p. 31).

## Findings

- At the text level, GPT-4o and Llama-3.1-8B achieved F1 scores of 0.647 and 0.619 on DDO, and 0.624 and 0.534 on Reddit — all above the 0.5 chance level (PDF p. 5).
- Text-level F1 increases monotonically with model confidence, from around 0.5 in the lowest-confidence group to above 0.8 in the highest (PDF p. 5).
- Maximum-confidence aggregation achieved the highest user-level performance in 10 of 12 model–dataset–text-type settings (PDF p. 7).
- On Reddit general texts, GPT-4o reached F1 = 0.799 with maximum-confidence aggregation, a 0.193 gain over its text-level F1 of 0.606, while using only ~30% of a user's texts (PDF p. 8).
- GPT-4o consistently outperformed supervised baselines (best text-level F1: 0.612 on DDO, 0.579 on Reddit), with gains most pronounced at the user level; Llama-3.1-8B matched or exceeded the best traditional models (PDF p. 8).
- "Politics" yielded the highest accuracy, but general categories like Religion, Economics, Science, Society, and Health also enabled strong inference (e.g., DDO Religion F1 = 0.742) (PDF p. 10).
- Category-level performance correlated strongly between the two LLMs (r = 0.758 DDO, r = 0.837 Reddit) and across datasets for a given model (r = 0.673 for GPT-4o), suggesting stable discourse-level properties rather than model or platform artifacts (PDF p. 10).
- Semantic proximity to political discourse predicted performance (e.g., DDO title embedding similarity r = 0.617, p = 0.002), as did user overlap with "Politics" (DDO Jaccard r = 0.631, NPMI r = 0.467) (PDF pp. 12–13).
- High-confidence words included both overt political terms and politicized cultural references like Tesla, boomer, and Taylor Swift; inference was not driven simply by partisan frequency imbalance, since balanced-usage words like "abortion" and "minimum wage" also carried strong signal (PDF p. 15).

## Limitations

- Data come from DDO and Reddit, with strong self-selection — only users willing to reveal or signal alignment are captured — so results may not generalize to broader populations (PDF p. 16).
- Inferences may reflect undisclosed inductive biases in LLM training corpora, making it hard to disentangle sources of predictive signal (PDF p. 17).
- Findings may depend on the specific models chosen (GPT-4o and Llama-3.1-8B); other architectures could differ (PDF p. 17).
- Analyses are limited to English-language and U.S. political contexts, constraining cross-cultural generality (PDF p. 17).

## Connections

This paper sits at the intersection of LLM-based content analysis and partisanship measurement, extending work on inferring sensitive traits from digital traces into the LLM era. It relates to validation-focused studies of LLM annotation reliability such as [[Kristensen2025-ni]] and to LLM-in-the-loop political discourse pipelines like [[Marino2024-2fbc690f]] and [[Marino2026-he]], both of which the paper engages. Its concern with affective and ideological polarization connects it to work on partisan sorting and online political behavior such as [[Iyengar2019-jj]] and [[Osmundsen2021-et]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Lee2026-je.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-ai-knows-your-politics-are-online/id1866587707?i=1000755386486)
