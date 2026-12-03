---
title: "Integrating topic modeling and LLM prompt engineering into a human-driven approach to analyze interview transcripts"
aliases: ["Integrating topic modeling and LLM prompt engineering into a human-driven approach to analyze interview transcripts"]
authors: ["Teresa M. Ober", "Karyssa A. Courey", "Michael Flor"]
year: 2026
doi: 10.5281/zenodo.18733520
bibtex_key: Ober2026-vd
topics: [llm-augmented-research-methods, llms-for-content-analysis]
citation_count: 1
open_access: true
source_url: https://doi.org/10.5281/zenodo.18733520
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Ober2026-vd.mp3
pdf_available: true
discovery_date: 2026-02-27T06:09:00.657393Z
---

# Integrating topic modeling and LLM prompt engineering into a human-driven approach to analyze interview transcripts

> Ober, T. M., Courey, K. A., & Flor, M. (2026). Integrating topic modeling and LLM prompt engineering into a human-driven approach to analyze interview transcripts. *Journal of Educational Data Mining*, *18*, 156–179. https://doi.org/10.5281/zenodo.18733520
>
> [View paper](https://doi.org/10.5281/zenodo.18733520)

## Summary

This paper presents and demonstrates a hybrid, human-in-the-loop methodological framework for analyzing qualitative interview data at scale while preserving interpretability. The framework integrates grounded human coding, unsupervised topic modeling (semantic clustering), and LLM prompt engineering, with human judgment positioned as the theoretical anchor throughout (PDF p. 7). The authors apply it to six focus-group interviews with 13 U.S. middle and high school teachers discussing how they conceptualize and assess communication and digital literacy skills within competency-based education (CBE). Rather than evaluating the approach against alternative methods, the paper illustrates how the tools can be systematically combined to support construct alignment, thematic stability, and methodological transparency without losing the contextual richness of qualitative inquiry. It engages directly with debates about the opacity of LLMs, arguing that computational tools should augment rather than replace human interpretive expertise (PDF p. 18).

## Key Contributions

- Demonstrates a replicable, human-in-the-loop framework integrating grounded human coding, probabilistic topic modeling, and LLM-assisted labeling while maintaining thematic stability and construct alignment.
- Illustrates how computational tools can support systematic codebook refinement from a preliminary (Version 1) to a more structured and actionable version (Version 2) (PDF p. 13).
- Provides substantive insights into how educators conceptualize and assess communication and digital literacy within CBE, with implications for assessment design, professional development, and policy.
- Contributes to emerging best practices for transparent, reproducible integration of AI tools in qualitative educational research.

## Methods

Data came from six semi-structured focus-group interviews conducted via Zoom in 2023–2024 with 13 middle and high school teachers across the U.S., focusing on communication and digital literacy skills (PDF p. 8). Transcripts were cleaned, facilitator turns removed, tagged by skill and discussion topic, and segmented into individual sentences as the unit of analysis (PDF p. 8). The analytic pipeline proceeded in stages:

- Preliminary human coding using grounded theory to generate high-level thematic codes and an initial codebook (PDF p. 9).
- Semantic embedding with SentenceBERT, followed by clustering with Affinity Propagation — chosen because it does not require pre-specifying the number of clusters — producing specific first-level clusters and higher-level superclusters (H-clusters); sentences below a 0.5 cosine similarity to their nearest neighbor were excluded as outliers (PDF p. 9).
- LLM-assisted topic labeling using structured prompts (adapted from Barany et al., 2024) fed to two GPT-4-based models, ChatGPT-4o and Copilot, selected for accessibility and to test consistency within the model family (PDF p. 11).
- Mapping human-derived themes onto data-derived clusters via additional LLM prompts to refine the codebook from Version 1 to Version 2 (PDF p. 12).

## Findings

- Clustering produced 78 first-level clusters and 32 superclusters for communication, and 79 and 32 respectively for digital literacy (PDF p. 9).
- After review, non-meaningful H-clusters (e.g., filler acknowledgements like "Okay," "Right, exactly") were dropped, leaving 14 meaningful H-clusters for communication and 16 for digital literacy (PDF p. 10).
- The two GPT-4-based models showed strong semantic alignment, with average cosine similarities above 0.82 for labels and descriptions, though identical labels occurred only 33.3% of the time for communication and 43.8% for digital literacy (PDF p. 12).
- No clear instances of LLM hallucination were observed; labels were grounded in the underlying sentence examples and bestwords (PDF p. 12).
- Teachers framed communication as inherently multimodal and digital literacy as a fluid, evolving skill, consistently prioritizing both as essential competencies (PDF p. 14).
- Teachers raised concerns about the feasibility and validity of assessing these competencies, including capturing interpersonal nuance, tone, and digital ethics in standardized formats (PDF p. 14).
- The analysis surfaced disciplinary variation, with STEM teachers emphasizing technical precision while humanities teachers prioritized audience adaptation (PDF p. 16).

## Limitations

- Topic modeling outputs are sensitive to parameter tuning and struggle with short or ambiguous text segments, and LLM labels may reflect anchoring biases or model-specific artifacts (PDF p. 16).
- Using two closely related LLMs (ChatGPT-4o and Copilot) may limit the diversity of interpretive perspectives (PDF p. 16).
- The human-in-the-loop design mitigates but does not eliminate hallucination or subjectivity risks, as it relies on researcher judgment (PDF p. 16).
- The sample was limited to 13 teachers, predominantly from the Northeast U.S. (54%) and female (69%), limiting generalizability (PDF p. 16).
- The study lacks comparative conditions (human-only or AI-only coding), so claims of improvement over alternatives remain conceptual rather than empirically validated (PDF p. 16).

## Connections

This paper sits within the broader strand of LLM-augmented research methods that treat language models as collaborators subject to human oversight rather than autonomous coders; its framing resonates with work pairing LLMs and human validation for content analysis and codebook development, such as [[Tan2024-vl]] and [[DiGiuseppe2025-es]]. Its concern with the reliability and consistency of LLM-generated labels connects to evaluations of LLM agreement and robustness in coding tasks like [[DeVerna2025-dl]] and [[Le-Mens2025-qz]]. Unlike studies that pursue fully automated classification at scale, this work deliberately centers human interpretive authority in a qualitative, educational context.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Ober2026-vd.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-ai-human-insight-analyzing-interviews/id1866587707?i=1000751869925)
