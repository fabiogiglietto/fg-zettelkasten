---
title: "Large Language Models for data annotation and synthesis: A survey"
aliases: ["Large Language Models for data annotation and synthesis: A survey"]
authors: ["Zhen Tan", "Dawei Li", "Song Wang", "Alimohammad Beigi", "Bohan Jiang", "Amrita Bhattacharjee", "Mansooreh Karami", "Jundong Li", "Lu Cheng", "Huan Liu"]
year: 2024
doi: 
bibtex_key: Tan2024-vl
topics: [llms-for-content-analysis, computational-methods-for-social-media-research]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2402.13446v3
podcast_url: 
pdf_available: true
discovery_date: 2024-02-15T00:00:00Z
---

# Large Language Models for data annotation and synthesis: A survey

> Tan, Z., Li, D., Wang, S., Beigi, A., Jiang, B., Bhattacharjee, A., Karami, M., Li, J., Cheng, L., & Liu, H. (2024). Large Language Models for data annotation and synthesis: A survey. *arXiv [cs.CL]*.
>
> [View paper](http://arxiv.org/abs/2402.13446v3)

## Summary

This survey organizes the fast-growing literature on using Large Language Models (LLMs) such as GPT-4, Gemini, and LLaMA-2 to automate the labor-intensive and costly task of data annotation and synthesis for machine learning and NLP (PDF p. 1). The authors argue that annotation — long dependent on human expertise and extensive manual effort — is a crucial but underexplored application area for LLMs, and they explicitly distinguish their work from prior LLM surveys that focus on architecture, training methodologies, evaluation protocols, or end tasks like translation and code generation (PDF p. 2). The paper frames the field around three core aspects: generating annotations with LLMs, assessing the quality of those annotations, and utilizing them to train downstream models, closing with a discussion of ethical and technical challenges.

## Key Contributions

- A novel taxonomy of LLM-based data annotation spanning generation, assessment, and utilization, including an in-depth breakdown of the data types LLMs can annotate (PDF p. 1).
- A comprehensive review of learning strategies for models that consume LLM-generated annotations, across supervised fine-tuning, alignment tuning, and inference time (PDF p. 1).
- A detailed discussion of primary challenges and limitations, including ethical dilemmas, bias, hallucination, and efficiency (PDF p. 1).
- Compiled benchmark datasets and extensive tables of representative papers with data type, backbone model, annotation cost, venue, and code/data links, plus a publicly released paper list (PDF p. 1, PDF p. 25).
- A review of LLM-assisted annotation tools and software such as LangChain, Stack AI, UBIAI, and Prodigy (PDF p. 23).

## Methods

The survey builds a conceptual framework around two core models: an annotator model *A* that maps input data to annotations, and a task learner *L* that learns from the annotated data (PDF p. 2). Advanced LLMs like GPT-4 and LLaMA serve as annotators, while the learner can be another large model or a smaller one such as BERT. From this frame the authors construct a taxonomy of annotation generation by data type — instruction & response, label, rationale, pairwise feedback, textual feedback, and other domain-specific data (PDF p. 3). They categorize filtering and selection methods into rule-based, external-source-based, and LLMs-driven approaches (PDF p. 7), and review utilization methods across supervised fine-tuning, alignment tuning (reward modeling and policy training), and inference (in-context learning and reasoning) (PDF p. 2). Representative papers are compiled into tables detailing backbone, annotation cost, venue, and resource links (PDF p. 25).

## Findings

- Instruction diversity is crucial for effective LLM learning; methods include mixing samples, seed-based iterative augmentation, persona-based generation (e.g., Persona Hub), and self-synthesis approaches like Magpie (PDF p. 2).
- LLM-as-a-judge is a common method for automatically evaluating the quality of synthetic data and annotations (PDF p. 6).
- Self-improvement and self-evolution approaches let an LLM act as both annotator and learnable model, iteratively fine-tuning on its own self-annotated data (PDF p. 7).
- Synthetic data is widely adopted in alignment, for both reward modeling and policy training, including direct application of DPO on synthetic pairwise feedback (PDF p. 8).
- Hallucinations in LLM outputs undermine annotation reliability and can proliferate misinformation, requiring automated and manual validation mechanisms (PDF p. 9).
- Model collapse — gradual performance decline when LLMs train on other LLMs' outputs — is a growing concern, but accumulating real and machine-generated data rather than replacing real data can help preserve diversity and avoid it (PDF p. 9).

## Limitations

- The survey focuses on pure language models and does not extensively cover multimodal LLMs such as LLaVA (PDF p. 2).
- LLMs can display sampling bias, producing hallucinated data that harms annotation reliability for discriminative tasks (PDF p. 10).
- Inherent biases in training data can be perpetuated and amplified by LLMs, raising ethical concerns and propagating social biases (PDF p. 10).
- Usefulness depends on large, high-quality datasets that are labor-intensive to curate, posing a scalability challenge (PDF p. 10).
- Successful use requires sophisticated prompt engineering and fine-tuning, a barrier to entry, with risks of overfitting and limited generalization (PDF p. 10).
- Training and deploying state-of-the-art LLMs demands substantial computational resources not accessible to all researchers (PDF p. 10).

## Connections

This survey is a methodological anchor for work applying LLMs to automated labeling, closely tied to studies that benchmark or operationalize LLM annotation against human coders in content-analysis settings, such as [[Le-Mens2025-qz]] on LLM text classification and [[Fan2025-ut]]. Its concerns with LLM bias, reliability, and validation also connect to broader efforts using LLMs or synthetic agents in computational social media research like [[Gomez-Zara2026-as]]. Most of the other papers under these topics address substantive social-media phenomena rather than annotation methodology, so the intellectual overlap there is thinner.
