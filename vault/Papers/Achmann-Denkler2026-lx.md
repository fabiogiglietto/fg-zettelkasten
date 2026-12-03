---
title: "Seeing candidates at scale: Multimodal LLMs for Visual Political Communication on Instagram"
aliases: ["Seeing candidates at scale: Multimodal LLMs for Visual Political Communication on Instagram"]
authors: ["Michael Achmann-Denkler", "Mario Haim", "Christian Wolff"]
year: 2026
doi: 
bibtex_key: Achmann-Denkler2026-lx
topics: [electoral-social-media-analysis, llms-for-content-analysis]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2604.19489v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Achmann-Denkler2026-lx.mp3
pdf_available: true
discovery_date: 2026-04-30T07:40:12.891395Z
---

# Seeing candidates at scale: Multimodal LLMs for Visual Political Communication on Instagram

> Achmann-Denkler, M., Haim, M., & Wolff, C. (2026). Seeing candidates at scale: Multimodal LLMs for Visual Political Communication on Instagram. *arXiv [cs.CV]*.
>
> [View paper](http://arxiv.org/abs/2604.19489v1)

## Summary

This computational case study evaluates how well specialized computer vision models and an emerging multimodal LLM can automate the analysis of Visual Political Communication (VPC), using the concept of *concentrated visibility* — the disproportionate visual focus on a few party leaders — as its analytical lens (PDF p. 2). Drawing on Instagram stories and posts from the 2021 German federal election campaign, the authors benchmark a RetinaFace/FaceNet512 pipeline, the Google Cloud Vision API, and GPT-4o on two tasks: identifying front-runner politicians and counting people in images. GPT-4o clearly outperformed the specialized models, and the authors then apply it as a scalable measurement tool to examine how parties and candidates visually emphasize their front-runners across formats and account types. They argue that prompting multimodal LLMs offers an accessible, affordable, and accurate route to scaling visual content analysis in political communication research (PDF p. 1).

## Key Contributions

- Provides a replicable methodological framework comparing specialized computer vision models and a multimodal LLM for automated VPC analysis.
- Demonstrates that prompting GPT-4o delivers accessible, affordable (~$0.01 per request), and accurate measurement of concentrated visibility at scale (PDF p. 15).
- Delivers empirical insights into how party versus candidate accounts visually emphasize front-runners differently across Instagram stories and posts during the 2021 German election (PDF p. 12).
- Addresses a gap by analyzing ephemeral Instagram stories alongside permanent posts, a format that remains underexplored despite its widespread use (PDF p. 3).

## Methods

The authors collected 1,424 Instagram stories and 547 posts (957 images) from five parties and their front-runners between 12–25 September 2021, extracting the first frame of videos as static images (PDF p. 6). Front-runner presence was operationalized two ways: a RetinaFace detection plus FaceNet512 recognition pipeline (using a per-candidate database averaging ~15 target faces, with a party-grouped L2 distance threshold tuned to maximize macro F1) versus prompting GPT-4o (gpt-4o-2024-05-13, temperature 0, top_p 1, max_tokens 600) (PDF p. 7). Person counts were binned into four classes (0, 1, 2, 3+) and compared across RetinaFace, the Google Vision API, and GPT-4o. Human annotators labeled faces and person counts to build ground-truth datasets; models were evaluated with accuracy, precision, recall, F1, and Krippendorff's α, with each model added as an extra annotator to gauge its effect on coder agreement (PDF p. 9). Interrater agreement was sufficient for both face annotations (α = 0.86 stories, 0.94 posts) and count annotations (α = 0.81 stories, 0.91 posts) (PDF p. 9).

## Findings

- GPT-4o achieved a macro F1 of 0.89 for stories and 0.91 for posts in face recognition, substantially beating FaceNet512 (0.74 and 0.87) (PDF p. 9).
- GPT-4o reached higher Krippendorff's α agreement with human annotators (0.85 stories, 0.90 posts) than FaceNet512 (0.62 stories, 0.84 posts) across both formats (PDF p. 10).
- For person counting, GPT-4o scored a macro F1 of 0.86 for stories and 0.93 for posts, far above DeepFace and GCV, which tended to overcount by detecting background faces or faces on posters (PDF p. 10).
- Party and candidate accounts differ significantly in how they portray front-runners, both in stories (Cramér's V = 0.349) and posts (V = 0.262) (PDF p. 12).
- Candidate accounts feature front-runners alone far more often than party accounts; e.g., Söder appears alone in 56.0% of his own stories versus 13.7% of CSU account stories (PDF p. 13).
- The overall visual focus on front-runners differs significantly between stories and posts (χ² = 95.20, Cramér's V = 0.212), suggesting the two formats serve distinct communication roles (PDF p. 12).
- FaceNet512 performed worst for Annalena Baerbock, the only female candidate, possibly reflecting gender bias in the model and/or her distinct visual personalization style, compounded by frequent face masks (PDF p. 15).

## Limitations

- The analysis focused only on front-runner candidates, limiting generalizability to broader personalization efforts (PDF p. 15).
- GPT-4o is a proprietary, closed-source model, raising transparency and replicability concerns, including possible training-data contamination (PDF p. 13).
- Limited dataset diversity may have introduced biases, as seen in FaceNet's weaker performance for the only female candidate (PDF p. 16).
- The COVID-19 context, including frequent face masks, posed additional challenges for face recognition (PDF p. 16).
- The corpus is limited to roughly two weeks due to the ephemeral nature of stories and prospective data collection, and the visual corpus cannot be shared publicly due to copyright (PDF p. 16).

## Connections

This paper sits within the growing body of work using LLMs for scalable content analysis; it shares methodological terrain with other studies validating LLMs as coders against human ground truth, such as [[Le-Mens2025-qz]] on concept scaling and [[Ventura2025-sw]], and connects to the electoral-social-media analysis of candidate self-presentation on visual platforms. Its focus on visual political communication and personalization on Instagram makes it a relatively distinctive contribution among the listed topic papers, most of which concern textual or network-based electoral analysis rather than image-as-data methods.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Achmann-Denkler2026-lx.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-can-gpt-4o-see-politicians-like-we-do/id1866587707?i=1000764671260)
