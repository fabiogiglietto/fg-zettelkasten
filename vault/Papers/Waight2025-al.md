---
title: "Quantifying narrative similarity across languages"
aliases: ["Quantifying narrative similarity across languages"]
authors: ["Hannah Waight", "Solomon Messing", "Anton Shirikov", "Margaret E. Roberts", "Jonathan Nagler", "Jason Greenfield", "Megan A. Brown", "Kevin Aslett", "Joshua A. Tucker"]
year: 2025
doi: 10.1177/00491241251340080
bibtex_key: Waight2025-al
topics: [llms-for-content-analysis, computational-methods-for-social-media-research]
citation_count: 2
open_access: false
source_url: https://doi.org/10.1177/00491241251340080
podcast_url: 
pdf_available: true
discovery_date: 2025-06-15T00:00:00Z
---

# Quantifying narrative similarity across languages

> Waight, H., Messing, S., Shirikov, A., Roberts, M. E., Nagler, J., Greenfield, J., Brown, M. A., Aslett, K., & Tucker, J. A. (2025). Quantifying narrative similarity across languages. *Sociological Methods & Research*. https://doi.org/10.1177/00491241251340080
>
> [View paper](https://doi.org/10.1177/00491241251340080)

## Summary

This methodological paper introduces **"narrative similarity"** — defined at the document level as the extent to which two texts make the same specific claims about the same specific underlying events — and proposes an LLM-based pipeline to measure it at scale, including across languages (PDF p. 5). The authors argue that dominant approaches to measuring informational similarity are conceptually mismatched to this estimand: exact text reuse requires verbatim copying and misses paraphrase, idea extraction, and cross-lingual reuse (yielding false negatives), while topic and semantic models are overly general and conflate shared themes with shared claims (yielding false positives) (PDF p. 3). Their three-stage estimator uses an LLM to distill documents to core claims and subjects, SBERT to generate candidate pairs, and an LLM again to annotate whether pairs share subjects and claims. They validate out-of-sample with precision, recall, and F1, and apply the method to the diffusion of Russian state-media claims about a Ukrainian "bioweapons" program into U.S. news during the early 2022 invasion.

## Key Contributions

- Introduces and operationalizes **narrative similarity** as same-claim-about-same-event at the document level, distinguishing it from text reuse, topic similarity, and relational-motif approaches (PDF p. 5).
- Proposes a scalable three-stage **LLM-SBERT pipeline**: (1) concept-guided chain-of-thought distillation of each document into claims and subjects, (2) SBERT bi-encoder → cross-encoder candidate generation, and (3) pairwise LLM annotation of shared subjects and claims (PDF p. 7).
- Develops a **cost-efficient out-of-sample validation strategy** that reframes an unsupervised clustering problem as a rare-event supervised task, including a human-in-the-loop recall estimator that ranks candidate pairs by semantic similarity and codes them under a stopping rule (PDF p. 8, PDF p. 22).
- Demonstrates the approach empirically on **Russian "biolabs" disinformation** diffusing into U.S. media (PDF p. 27).
- Documents the **limitations of exact-text-reuse and topic-modeling** estimators for diffusion research.

## Methods

The authors assembled a multilingual corpus of **692,560 news articles from 45 websites** (4 Russian state media, 18 mainstream U.S., 11 low-quality U.S., and 12 Ukrainian sources) spanning January 1 – April 30, 2022 (PDF p. 9). They filtered to a case-study subset of **3,491 articles** containing bioweapons- and Ukraine-related keywords (PDF p. 12). GPT4o summarized each article in 7–10 English sentences and extracted lists of claims (descriptive, normative, causal, classificatory) and subjects (people, places, objects, events) (PDF p. 13). To avoid the ~6 million pairwise comparisons (which would have cost ~$23,148 via API), a two-stage SBERT bi-encoder then cross-encoder pipeline reduced candidates to **64,677 pairs** (discarding 98.9% of possible pairs) at a GPT4o annotation cost of ~$250 (PDF p. 16, PDF p. 17). They also fine-tuned a version of the estimator using **622 purposively sampled pairs** (161 positive, 451 negative) drawn from decision boundaries (PDF p. 19). Validation used human-coded gold-standard recall sets (ranked semantic similarity with a stopping rule; a 47-pair holdout set) and precision sets coded by three research assistants with majority vote (PDF p. 22). Alternative estimators compared were exact 5-gram text-reuse cosine similarity, structural topic model (30 topics) clustering, standalone SBERT cross-encoder, and the Relatio semantic-role-labeling approach (PDF p. 19).

## Findings

- **Exact text reuse** (0.2 5-gram cosine similarity) recovered almost none of the known positive cases — only **3 of 47** holdout pairs (6.4% recall) — despite 52.7% precision (PDF p. 24, PDF p. 25).
- The **zero-shot SBERT-LLM** estimator achieved the highest recall, recovering **31 of 47** holdout pairs (66%) (PDF p. 25).
- **Fine-tuning** raised precision from 37% to ~79% while only slightly lowering recall, giving the fine-tuned model the highest overall **F1 of 65.96**, outperforming all alternatives (PDF p. 26, Table 1).
- Topic-model clustering (27.7% recall holdout) and Relatio (34% recall holdout) both performed poorly on precision (~10%) (PDF p. 25, PDF p. 26).
- In the application, **14.1% of low-quality U.S. articles (52 of 369) versus 5.4% of mainstream articles (37 of 683)** shared narratives with Russian state media (PDF p. 29).
- The exact-text ngram estimator found **zero** cases of popular U.S. sites sharing text with Russian state media, whereas SBERT-LLM found roughly 10% narrative overlap — showing low-recall methods miss entire classes of the phenomenon (PDF p. 31).

## Limitations

- Narrative similarity is a byproduct but not proof of **diffusion**; the method cannot establish causal direction of influence (PDF p. 8, PDF p. 34).
- The method may match **factual coverage of newsworthy real-world events** rather than propaganda, so pairing with source/topic data and close reading is advised (PDF p. 9).
- The fine-tuned model may be **overfit** to the Ukraine war / bioweapons case and would require new training examples for other applications (PDF p. 35).
- **Closed-weight LLMs** like GPT4o pose cost and open-science challenges; costs may become prohibitive at hundreds of thousands or millions of articles (PDF p. 36).
- Classification errors can bias downstream estimates, requiring **debiasing** from the surrogacy literature; debiasing variance estimates for network-correlated data is an unsolved problem (PDF p. 36).
- Findings about poor topic-model and relational performance should not be over-generalized, since not all variants (e.g., LLM-based topic models) were tested (PDF p. 36).
- **Metadata**, especially publication dates, may be error-prone, hampering identification of where narratives emerged first (PDF p. 37).

## Connections

This paper contributes an LLM-based computational method for cross-lingual content analysis and sits at the intersection of the register topics on LLMs for content analysis and computational methods for social-media research. Its concern with state propaganda and narrative laundering connects it to work on influence operations and coordinated information flows such as [[Luceri2025-tr]] and [[Minici2024-tf]]; its use of LLMs for scalable text classification and annotation relates to broader methodological efforts in this space including [[Le-Mens2025-qz]] and [[Bastos2025-ol]]. None of the listed papers appears to address narrative similarity as an estimand in the specific document-level sense developed here.
