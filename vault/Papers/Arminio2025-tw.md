---
title: "Leveraging VLLMs for visual clustering: Image-to-text mapping shows increased semantic capabilities and interpretability"
aliases: ["Leveraging VLLMs for visual clustering: Image-to-text mapping shows increased semantic capabilities and interpretability"]
authors: ["Luigi Arminio", "Matteo Magnani", "Matías Piqueras", "Luca Rossi", "Alexandra Segerberg"]
year: 2025
doi: 10.1177/08944393251376703
bibtex_key: Arminio2025-tw
topics: [computational-methods-and-tools, climate-and-misinformation-message-interventions]
citation_count: 12
open_access: true
source_url: https://doi.org/10.1177/08944393251376703
podcast_url: 
pdf_available: true
discovery_date: 2025-09-15T00:00:00Z
---

# Leveraging VLLMs for visual clustering: Image-to-text mapping shows increased semantic capabilities and interpretability

> Arminio, L., Magnani, M., Piqueras, M., Rossi, L., & Segerberg, A. (2025). Leveraging VLLMs for visual clustering: Image-to-text mapping shows increased semantic capabilities and interpretability. *Social Science Computer Review*. https://doi.org/10.1177/08944393251376703
>
> [View paper](https://doi.org/10.1177/08944393251376703)

## Summary

This paper asks whether Vision-and-Large-Language-Models (VLLMs) can improve semantic image clustering for computational social science by converting images into connotative textual descriptions that are then embedded and clustered. The authors reframe "semantic" clustering explicitly as *connotative* clustering—grouping images by socially and culturally embedded meaning rather than by depicted objects—drawing on Barthes' denotation/connotation distinction. Using 11,873 climate-change-related Instagram images, they compare a VLLM-to-text pipeline (GPT-4-turbo, with LLaVA as an open alternative) against a CNN-based baseline (VGG16). The central finding is that the VLLM pipeline substantially improves connotative cluster quality and yields highly interpretable clusters via TF-IDF keyword summaries, at only a small cost to denotative coherence.

## Key Contributions

- Reframes semantic clustering for social science as **connotative clustering**, grounded in Barthesian semiotic theory rather than object recognition.
- Proposes and evaluates a **VLLM-to-text-to-embedding-to-clustering pipeline** as a drop-in alternative to CNN feature extraction, enabling direct comparison.
- Introduces an adaptation of the Grimmer & King cluster quality measure that **separately quantifies denotative and connotative validity** using human-annotated image pairs.
- Provides empirical evidence that VLLM pipelines deliver both higher connotative quality and improved interpretability.
- Demonstrates the approach on a publicly available climate-communication dataset, enabling comparison with prior benchmarks.
- Identifies trade-offs, biases, and future directions for VLLM-based visual analysis.

## Methods

The dataset comprises 11,873 climate-change-related Instagram images previously used for clustering benchmarks. The VLLM pipeline generates one-paragraph connotative descriptions (GPT-4-turbo, replicated with LLaVA-1.5-7b-hf), embeds the text with BERT (all-MiniLM-L6-v2), reduces dimensions, and clusters; the baseline uses VGG16 feature extraction. Both pipelines use UMAP and PCA for dimensionality reduction and HDBSCAN (minimum cluster sizes 50, 100, 200, with outliers allowed). Cluster quality is assessed via an adaptation of Grimmer & King (2011) that splits similarity into denotative and connotative dimensions; 500 image pairs were rated by expert coders on a 3-point scale over two consensus rounds (Krippendorff's α improving from .55/.56 to .81/.71). Interpretability was evaluated by having three coders match 160 random image sets to TF-IDF cluster descriptions (average Cohen's Kappa .74). Robustness checks with alternative embeddings, CNNs, and prompts are reported in the appendix.

## Findings

- VLLM-based clustering achieves substantially higher connotative quality across all tested minimum cluster sizes.
- CNN-based clustering achieves marginally higher denotative quality, reflecting the expected trade-off.
- Larger minimum cluster sizes increase variance and can degrade VLLM connotative quality by merging connotatively distinct but visually similar images.
- Qualitatively, the VLLM pipeline groups wind turbines and solar panels together (renewable energy), whereas the CNN pipeline groups visually similar Earth imagery despite semantic heterogeneity.
- Open-source LLaVA replicates the VLLM advantage but at lower absolute scores; it was weaker at reading text and missed symbolic cues (e.g., a runic eco-fascist symbol GPT-4 identified).
- Interpretability matching reached precision and recall of .83 (chance ~.03), rising to .87 after merging semantically adjacent clusters.
- 18 of 32 clusters achieved perfect precision and 19 perfect recall, with errors concentrated on overlapping cluster pairs (e.g., nature/water, protest/youth-activism).

## Limitations

- A denotative coherence cost accompanies the connotative gains—the pipelines trade off, not strictly improve.
- Larger minimum cluster sizes raise variance and can harm connotative quality.
- The open-source model (LLaVA) performs the same trend at notably lower absolute quality and misses text and symbolic cues, limiting fully open reproduction.
- Residual confusion persists among semantically overlapping clusters.

## Connections

This paper sits within the LLM-augmented methods and computational-methods strands that use large generative models as measurement and annotation instruments, resonating with work on LLM-based classification and semantic representation such as [[Le-Mens2025-qz]]. Its focus on visual social-media content and cultural meaning connects to computational visual-communication efforts like [[Manovich2026-ih]] and [[Achmann-Denkler2026-lx]], while its emphasis on validating model-generated categories against human coders parallels broader concerns about measurement validity in LLM-augmented research.
