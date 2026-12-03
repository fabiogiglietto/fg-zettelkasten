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

This computational case study evaluates whether specialized computer vision models or a multimodal large language model better support Visual Political Communication (VPC) analysis on Instagram. Using the 2021 German federal election campaign as its testbed, the authors compare an open-source face pipeline (RetinaFace + FaceNet512), Google Cloud Vision, and GPT-4o on two tasks: recognizing front-runner candidates and counting people in images. GPT-4o outperformed all other models, and the paper then applies it as a case study to operationalize "concentrated visibility"—the strategic visual emphasis on front-runner candidates (a sub-dimension of personalization from van Aelst et al. 2012)—across party and candidate accounts and across ephemeral stories versus permanent posts (PDF p. 1).

## Key Contributions

- Provides a replicable framework comparing specialized computer vision models and multimodal LLMs for VPC analysis (PDF p. 1).
- Demonstrates that GPT-4o enables scalable, low-cost automated visual content analysis at roughly $0.01 per request with minimal technical preparation (PDF p. 15).
- Fills a gap on ephemeral Instagram stories by analyzing both stories and posts during the 2021 German election (PDF p. 3).
- Computationally operationalizes "concentrated visibility" through face recognition and automated person counting (PDF p. 6).
- Makes annotations, model outputs, prompts, and evaluation notebooks openly available (though the visual corpus cannot be shared due to copyright) (PDF p. 16).

## Methods

The authors collected 1,424 Instagram stories and 547 posts from five parties and five front-runner candidates between Sept. 12–25, 2021, extracting the first frame of each video as a static image (PDF p. 6). Face recognition compared a RetinaFace detection + FaceNet512 verification pipeline (Euclidean L2 distance with an F1-maximizing cut-off threshold—0.950 for stories, 0.941 for posts) against GPT-4o prompting; images were grouped by party so each was compared only to the same party's front-runner to reduce false positives (PDF p. 7). Person counting compared RetinaFace bounding boxes, Google Cloud Vision "Person"-labeled boxes, and GPT-4o, binning counts into 0, 1, 2, and 3+ (PDF p. 7). GPT-4o was queried with gpt-4o-2024-05-13 at temperature=0, top_p=1, max_tokens=600, using iteratively refined prompts; asking about a specific named front-runner rather than requesting identification helped avoid triggering the model's safety refusal (PDF p. 7). Ground truth came from human annotation: 13 coders labeled faces across all images, and five annotators coded person counts for 30% of front-runner images, with agreement measured via Krippendorff's alpha (stories α = 0.86 faces, 0.81 counts; posts α = 0.94 faces, 0.91 counts) (PDF p. 8–9). Models were evaluated with scikit-learn metrics and added as an extra annotator to recompute Krippendorff's alpha.

## Findings

- GPT-4o reached a macro F1 of 0.89 for face recognition in stories and 0.91 in posts, well above FaceNet512's 0.74 and 0.87 (PDF p. 10).
- For person counting, GPT-4o reached macro F1 of 0.86 for stories and 0.93 for posts, far above DeepFace (0.48, 0.53) and GCV (0.58, 0.44) (PDF p. 10).
- FaceNet512 performed worst for Annalena Baerbock, the only female candidate, with a recall of just 0.50 in stories versus 0.90 for GPT-4o (PDF p. 9).
- Deep learning models tended to overcount by detecting faces in backgrounds or on posters, whereas GPT-4o focused on the main subjects (PDF p. 10).
- GPT-4o occasionally refused to identify individuals even in high-quality portraits, returning variations of "I cannot identify individuals in images" due to safety alignment (PDF p. 10).
- Candidate accounts featured front-runners far more prominently than party accounts; e.g., Markus Söder appeared alone in 56.0% of his own stories versus 13.7% of CSU party stories (PDF p. 13).
- A significant overall difference in front-runner portrayal existed between stories and posts, with the CSU showing the strongest association (Cramér's V = 0.53 in stories, 0.697 in posts) (PDF p. 13).

## Limitations

- The analysis focused only on front-runner candidates, limiting generalizability across all candidates and genders (PDF p. 15).
- GPT-4o is proprietary and closed-source, raising transparency, replicability, and possible training-data contamination concerns (PDF p. 13).
- Limited dataset diversity may have introduced biases, as seen in FaceNet's weaker performance for the only female candidate (PDF p. 16).
- The COVID-19 context, including frequent face masks, posed challenges for face recognition (PDF p. 16).
- The corpus is limited to a two-week window due to the ephemeral nature of stories and prospective data collection (PDF p. 16).
- The visual corpus cannot be shared publicly due to copyright (PDF p. 16).
- A bias affects the zero-person class because RetinaFace detected faces in merchandise or screenshots that human annotators counted as zero people (PDF p. 10).

## Connections

This paper sits within the broader turn toward using LLMs for content analysis, and its validation-heavy approach—treating the model as an additional annotator and benchmarking against human agreement—shares concerns with other work on LLM-based coding such as [[Le-Mens2025-qz]] and [[Balluff2026-bv]]. Its focus on candidate self-presentation and personalization on visual social media connects to the electoral social media analysis strand, including [[Larsson2026-ro]], [[Larsson2026-nl]], and [[Larsson2026-ga]]. It is distinctive in extending automated analysis to the visual layer and to ephemeral Instagram stories, a format largely absent from the mostly text- and network-focused papers in these topics.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Achmann-Denkler2026-lx.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-can-gpt-4o-see-politicians-like-we-do/id1866587707?i=1000764671260)
