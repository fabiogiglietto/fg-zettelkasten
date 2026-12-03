---
title: "They want to pretend not to understand: The Limits of Current LLMs in Interpreting Implicit Content of Political Discourse"
aliases: ["They want to pretend not to understand: The Limits of Current LLMs in Interpreting Implicit Content of Political Discourse"]
authors: ["Walter Paci", "Alessandro Panunzi", "Sandro Pezzelle"]
year: 2025
doi: 
bibtex_key: Paci2025-ag
topics: [llms-for-content-analysis, political-polarization-and-partisanship]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2506.06775v1
podcast_url: 
pdf_available: true
discovery_date: 2025-06-15T00:00:00Z
---

# They want to pretend not to understand: The Limits of Current LLMs in Interpreting Implicit Content of Political Discourse

> Paci, W., Panunzi, A., & Pezzelle, S. (2025). They want to pretend not to understand: The Limits of Current LLMs in Interpreting Implicit Content of Political Discourse. *arXiv [cs.CL]*.
>
> [View paper](http://arxiv.org/abs/2506.06775v1)

## Summary

This paper asks whether current LLMs can interpret and explain *manipulative implicit content*—specifically implicatures and presuppositions—in naturalistic Italian political discourse. Drawing on Gricean pragmatics and presupposition theory, the authors use the IMPAQTS corpus of annotated Italian political speeches for the first time in NLP to build IMPAQTS-PID, a dataset of ~32K implicit passages paired with expert explanations and empirically validated linguistic context. Testing four multilingual LLMs through a multiple-choice task and an open-ended generation task, they find that all models struggle substantially, concluding that current LLMs lack the pragmatic capabilities needed to interpret highly implicit, context-dependent political language (PDF p. 1). The study positions itself against prior pragmatics work that relied on artificially constructed stimuli, arguing for evaluation on ecological, semi-spontaneous discourse (PDF p. 2).

## Key Contributions

- First use of the large IMPAQTS corpus of annotated Italian political speeches in NLP research (PDF p. 2).
- Release of IMPAQTS-PID, a dataset of 31,822 implicit passages (14,932 implicatures and 16,890 presuppositions) with expert explanations and validated left-hand context (PDF p. 4).
- A new challenging task formulation: explaining the meaning of manipulative implicit content in naturalistic political discourse (PDF p. 2).
- Empirical demonstration via both multiple-choice and open-ended tasks that current LLMs struggle with pragmatic interpretation of political discourse (PDF p. 2).
- Identification of promising directions, including Chain-of-Thought prompting and embedding external speaker/affiliation and historical knowledge (PDF p. 9).

## Methods

- The authors built IMPAQTS-PID from the IMPAQTS corpus of Italian parliamentary and rally speeches, keeping implicatures and presuppositions (excluding topicalization, which depends on prosody, and vagueness, due to its looser definition) and attaching the four preceding sentences as context (PDF p. 4).
- A human validation study with 9 expert linguist annotators across three LimeSurvey surveys determined how much left-hand context is needed; four preceding sentences sufficed for the vast majority of samples (PDF p. 4, PDF p. 12).
- They tested four multilingual models suited to Italian: GPT4o-mini (proprietary), Aya Expanse 8B, LLAMA3.1 8B, and LLAMA3.2 3B (PDF p. 4).
- The **multiple-choice generation (MCG)** task presents four candidate explanations with distractors drawn from the same topic class (via topic modeling), evaluated by accuracy against a 25% chance level, a BLEU-4 n-gram baseline (64%), and an estimated ceiling (91%) (PDF p. 4, PDF p. 5).
- The **open-ended generation (OEG)** task queries models under zero-shot, few-shot, and Chain-of-Thought prompting, evaluated by expert linguists on a 5-point scale (totally correct, correct among options, partially correct, totally wrong, answer not given) (PDF p. 5).

## Findings

- In the MCG task all models performed above chance; GPT4o-mini reached 70% accuracy versus 43% for LLAMA3.2 3B (PDF p. 6).
- Only GPT4o-mini consistently surpassed the n-gram similarity baseline (64%); the other models fell below it (PDF p. 6).
- Even the best model fell more than 20 points short of the estimated ceiling of 91%, so overall performance was deemed largely unsatisfactory (PDF p. 7).
- Distractor difficulty mattered: all models scored higher on easy-negatives than hard-negatives, with GPT4o-mini dropping from 73% to 65% (PDF p. 7).
- In OEG, GPT4o-mini produced totally correct answers in only 21% (zero-shot) to 27% (CoT) of cases, and was totally wrong or refused in about a third of cases (PDF p. 8).
- There was no systematic difference in performance between implicatures and presuppositions (PDF p. 8).
- CoT prompting reduced totally wrong answers from 39% to 33% and raised totally correct answers, while few-shot gave no significant improvement (PDF p. 8).
- Both LLAMA models showed a positional bias toward the last option and refused to answer on politically sensitive topics due to refusal tuning (PDF p. 17–18).

## Limitations

- Evaluation relies on manual annotation of a relatively small subset by a small group of experts, which may not fully capture the complexity of model outputs (PDF p. 9).
- LLM interpretations remain influenced by pre-training biases and post-training fine-tuning, as shown by the positional bias and refusal patterns in the LLAMA models (PDF p. 10).
- The study does not assess model robustness across different political contexts or adaptation to real-time discourse shifts (PDF p. 10).
- Topicalization and vagueness were excluded—the former for its reliance on prosody, the latter for its broader definition (PDF p. 4).

## Connections

This paper sits at the intersection of computational pragmatics and political-discourse NLP, and is methodologically distinct from most work in these topic areas, which applies LLMs as *annotators or classifiers* of political content rather than probing their pragmatic competence. Its use of LLMs to interpret and label Italian political discourse connects it most directly to [[Marino2024-2fbc690f]] and [[Marino2026-he]], which develop LLM-in-the-loop pipelines for annotating Italian election-related political content; the present work complements that line by exposing where such models' pragmatic understanding breaks down.
