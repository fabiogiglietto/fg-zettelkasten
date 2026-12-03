---
title: "Multi-Modal Framing Analysis of News"
aliases: ["Multi-Modal Framing Analysis of News"]
authors: ["Arnav Arora", "Srishti Yadav", "Maria Antoniak", "Serge Belongie", "Isabelle Augenstein"]
year: 2025
doi: 
bibtex_key: Arora2025-tx
topics: [digital-media-and-political-communication-theory, computational-methods-for-social-media-research]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2503.20960v3
podcast_url: 
pdf_available: true
discovery_date: 2025-03-15T00:00:00Z
---

# Multi-Modal Framing Analysis of News

> Arora, A., Yadav, S., Antoniak, M., Belongie, S., & Augenstein, I. (2025). Multi-Modal Framing Analysis of News. *arXiv [cs.CL]*.
>
> [View paper](http://arxiv.org/abs/2503.20960v3)

## Summary

This paper introduces a method for conducting multi-modal, multi-label framing analysis of news at scale using open-weight large language and vision-language models. Grounded in framing theory—primarily Entman's definition and De Vreese's distinction between generic and issue-specific frames—the authors argue that prior computational framing work is impoverished by its exclusive focus on text and single-label prediction, which overlooks the editorial information carried by accompanying photographs (PDF p. 1). They extract frames separately from article text and images and compare how framing differs across modalities, topics, and political leanings, demonstrating that visual and textual frames diverge in meaningful ways. The authors release a dataset of roughly 500k U.S. news articles annotated with generic and issue-specific frames for both text and images.

## Key Contributions

- The first computational study of multimodal framing in news using LLMs and VLMs (PDF p. 2).
- A large-scale dataset of about 500k U.S.-based news articles, automatically labeled with generic and issue-specific frames for both text and images, validated by human annotation (PDF p. 2).
- A multi-label (rather than multi-class) framing approach that is closer to the setup qualitative scholars use (PDF p. 4).
- Both corpus-level analysis and a fine-grained immigration case study showing framing differences across modalities, topics, and political leanings.

## Methods

The authors crawled about 500k U.S. news articles with images from 28 agencies spanning the political spectrum (rated via AllSides) over a 12-month period (May 2023–April 2024), using the newsplease library and Common Crawl archives (PDF p. 3). They used Mistral-7B for text annotations and the multi-modal Pixtral-12B for image annotations, running high-throughput inference with vLLM to process the full dataset in a few days (PDF p. 4). Generic framing drew on the 15 frames of the Media Frames Corpus in a multi-label setting (PDF p. 4). Prompts were iteratively engineered using Entman and Gamson definitions and benchmarked on a validation set, correcting biases such as Pixtral's tendency to associate professional attire with the economic frame (PDF p. 4). Text extraction was evaluated against the MFC benchmark (top 3 most frequent annotator frames as labels), while image frames had no existing benchmark, so two authors manually annotated 600 images, measuring agreement with Krippendorff's alpha and mean Jaccard Index (PDF pp. 4–5). A "Fightin' Words" lexical analysis identified bigrams most associated with image versus text frames (PDF p. 6).

## Findings

- On the MFC benchmark, 95.7% of articles had at least one overlapping frame between model and human labels, with a micro-averaged F1 of 0.5 (precision 0.42, recall 0.62) (PDF p. 4).
- Image inter-annotator agreement was Krippendorff's alpha 0.393 and mean Jaccard Index 0.614; model predictions matched at least one human frame 84.2% of the time (PDF p. 5).
- Texts express more frames than images, averaging 3.6 predicted frames per text versus 1.3 per image (PDF p. 5).
- Economic and policy frames appear more frequently in text, while capacity & resources and culture are more prevalent in images (PDF p. 5).
- A PMI matrix shows frequent text–image alignment (a visible diagonal) but many intuitive deviations, e.g., quality-of-life images accompanying economically framed text (PDF p. 6).
- For immigration, text favors crime, external regulation, and economic framing, while images use capacity & resources and public opinion framing (PDF p. 7).
- Right-leaning publishers emphasize security & defense in immigration coverage and frame immigrants as an economic burden or national security threat, while left and center emphasize humanitarian crisis (PDF p. 8).
- Bigrams associated with image frames tend to be concrete and single-meaning compared to text frames (PDF p. 7).

## Limitations

- The method assumes both text and image contribute meaningfully to framing, but one modality may dominate; evaluating modality dominance when signals conflict remains an open problem (PDF p. 8).
- It assumes equal salience across all predicted frames within an article; salience-ordering experiments produced noisy outputs with no suitable evaluation dataset (PDF p. 8).
- Interpretability of automated predictions is limited and does not fully replicate qualitative human analysis (PDF p. 8).
- Generalizability to other media contexts or platforms needs further investigation, and static models cannot track dynamic news (PDF p. 8).
- Models are sensitive to prompting, over-rely on surface-level visual features, and may encode societal biases (PDF pp. 8–9).

## Connections

This paper sits at the intersection of framing theory and computational social science, building directly on Entman's and De Vreese's conceptions of framing and the Media Frames Corpus tradition. It is methodologically kin to other work applying large language models to classify political and social-media content at scale, such as [[Le-Mens2025-qz]] on using LLMs to measure concepts in text; its concern with media bias and partisan narrative construction also connects to the broader literature on polarization and selective exposure represented by [[Iyengar2019-jj]].
