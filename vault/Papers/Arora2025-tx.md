---
title: "Multi-Modal Framing Analysis of News"
aliases: ["Multi-Modal Framing Analysis of News"]
authors: ["Arnav Arora", "Srishti Yadav", "Maria Antoniak", "Serge Belongie", "Isabelle Augenstein"]
year: 2025
doi: 
bibtex_key: Arora2025-tx
topics: [computational-methods-and-tools, information-disorder-and-misinformation]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2503.20960v3
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Arora2025-tx.mp3
pdf_available: true
discovery_date: 2025-03-15T00:00:00Z
---

# Multi-Modal Framing Analysis of News

> Arora, A., Yadav, S., Antoniak, M., Belongie, S., & Augenstein, I. (2025). Multi-Modal Framing Analysis of News. *arXiv [cs.CL]*.
>
> [View paper](http://arxiv.org/abs/2503.20960v3)

## Summary

This paper introduces a method for large-scale, multi-modal, multi-label framing analysis of news, applying large language models (LLMs) and vision-language models (VLMs) to analyze both the text and the accompanying images of news articles. Grounded in framing theory, the authors argue that editorial framing is conveyed through images as well as text, and that computational work ignoring images discards valuable signal (p. 1). They release a dataset of roughly 500k U.S. news articles annotated for generic and issue-specific frames in both modalities, and show that textual and visual framing differ in meaningful, systematic ways across modalities, topics, and political leanings (p. 8).

## Key Contributions

- The first computational study of multimodal framing in news using LLMs and VLMs (p. 2).
- A large-scale dataset of ~500k U.S. news articles labeled with generic and issue-specific frames for both text and images, validated against human annotation.
- A multi-label (rather than single-label/multi-class) framing approach that moves closer to qualitative framing scholarship (p. 4).
- Corpus-level and fine-grained analyses — including an immigration case study — revealing framing differences across modalities, topics, and political leanings.

## Methods

The authors crawled ~500k U.S. news articles with images from 28 agencies across the political spectrum over a 12-month period, using the newsplease library and Common Crawl (p. 3). Text was annotated with Mistral-7B and images with the multi-modal Pixtral-12B, served via vLLM for high-throughput inference (p. 4). Generic framing drew on the 15 frames of the Media Frames Corpus (MFC), applied in a multi-label rather than single-label setting (p. 4). Prompts were iteratively engineered from Entman and Gamson definitions and benchmarked on a validation set, correcting biases such as Pixtral associating professional attire with economic framing (p. 4). Text extraction was evaluated against the MFC benchmark (using the top-3 most frequent annotator frames as gold labels), and 600 images were manually annotated by two authors, with agreement assessed via Krippendorff's alpha and mean Jaccard Index (pp. 4–5). A "Fightin' Words" lexical analysis identified bigrams most associated with image versus text frames (p. 6).

## Findings

- On the MFC benchmark, 95.7% of articles shared at least one frame between model and human labels, with a micro-averaged F1 of 0.5 (p. 4).
- Image annotation agreement was Krippendorff's alpha 0.393 and mean Jaccard Index 0.614; model predictions matched at least one human frame 84.2% of the time (p. 5).
- Text expresses more frames than images on average — 3.6 predicted frames per text versus 1.3 per image (p. 5).
- Economic and policy frames appear more often in text, while capacity & resources and culture frames are more prevalent in images (p. 5).
- Text and image frames often align (a diagonal in the PMI matrix) but with many intuitive deviations (p. 6).
- For immigration, text emphasizes crime, external regulation, and economic framing, while images emphasize capacity & resources and public opinion framing (p. 7).
- Right-leaning publishers emphasize security & defense and frame immigrants as an economic burden or national security threat, while left- and center-leaning outlets emphasize humanitarian crisis (p. 8).
- Bigrams associated with image frames tend to be more concrete and single-meaning than those tied to text frames (p. 7).

## Limitations

- The method assumes both modalities contribute meaningfully, but one may dominate; evaluating modality dominance remains an open problem.
- It assumes equal salience across predicted frames; salience-ordering experiments were noisy with no suitable evaluation dataset.
- Interpretability of automated predictions is limited and does not fully replicate qualitative human analysis.
- Generalizability to other media contexts or platforms is unverified, and models are static while news is dynamic.
- Models are sensitive to prompting, over-rely on surface-level visual features, and may encode societal biases.

## Connections

This paper sits at the intersection of computational methods and misinformation/information-disorder research, extending LLM- and VLM-based content analysis to the understudied visual dimension of news framing. Its focus on how partisan outlets frame contested issues like immigration connects it to broader work on media polarization and misinformation in the news ecosystem, though none of the listed papers share its specific multi-modal framing methodology.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Arora2025-tx.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
