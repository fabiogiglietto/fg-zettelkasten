---
title: "The hype versus the reality of generative AI in elections: The case of the 2024 Indian elections"
aliases: ["The hype versus the reality of generative AI in elections: The case of the 2024 Indian elections"]
authors: ["Simon Chauchard", "Kiran Garimella"]
year: 2026
doi: 10.1177/19401612261494396
bibtex_key: Chauchard2026-mq
topics: [generative-ai-manipulation, misinformation-exposure-recalibration]
citation_count: 0
open_access: false
source_url: https://doi.org/10.1177/19401612261494396
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Chauchard2026-mq.mp3
pdf_available: true
discovery_date: 2026-12-01T11:18:27.142770Z
---

# The hype versus the reality of generative AI in elections: The case of the 2024 Indian elections

> Chauchard, S., & Garimella, K. (2026). The hype versus the reality of generative AI in elections: The case of the 2024 Indian elections. *The International Journal of Press/Politics*. https://doi.org/10.1177/19401612261494396
>
> [View paper](https://doi.org/10.1177/19401612261494396)

## Summary

This paper empirically dismantles the widely circulated prediction that generative AI would flood the 2024 Indian General Election with deepfakes. Drawing on a large-scale WhatsApp data donation in Uttar Pradesh, the authors show that AI-generated images constituted only around 1.1 percent of all images (a recall-corrected lower bound), and that this content was overwhelmingly benign rather than deceptive. Rather than fueling disinformation, generative AI was principally used for "phatic labor"—automating greetings, devotional iconography, and patriotic art. The authors argue that AI adoption was constrained by technological friction, economic incentives favoring cheaper and more persuasive "cheapfakes," and a demand-side skepticism toward glossy synthetic aesthetics. They position their intervention against the "enchanted determinism" discourse, warning that the hype itself carries democratic risk by enabling the liar's dividend and distracting from the more prevalent threat of shallow misinformation.

## Key Contributions

- First large-scale, privacy-preserving empirical measurement of generative AI prevalence in the world's largest democracy, grounding claims in observed ground truth rather than theoretical capability.
- Establishes a recall-bounded prevalence baseline against which future elections (e.g., 2025 German/Dutch campaigns) can be interpreted.
- Develops a functional taxonomy distinguishing phatic, social, political, and partisan AI content, foregrounding "phatic labor" as the dominant use case.
- Specifies the sociological, economic, and platform-level mechanisms (friction, cost, the authenticity paradox, distribution networks) that mediate AI adoption.
- Offers policy guidance redirecting attention from speculative deepfake threats toward persistent cheapfakes and shallow misinformation.

## Methods

The study used the WhatsApp Explorer tool for privacy-preserving data donation, with on-device anonymization (stripping identifiers and blurring faces). A stratified sample of 3,547 participants across nine districts of Uttar Pradesh yielded roughly 6,500 groups, 5.5 million messages, and 2.1 million images collected March–July 2024. A multi-stage cascading detection pipeline applied an open-weights Gemma 3 27B first-pass filter to a random 10 percent image sample, then GPT-4o verification, then expert human review of 3,158 flagged images. Stage-1 recall was validated via an external AI-vs-real benchmark and an in-corpus audit of discarded images, producing a recall-corrected estimate with Wilson confidence intervals. A four-dimension annotation framework captured AI confidence, production necessity, thematic/rhetorical content, and epistemic harm, with inter-annotator reliability reported. WhatsApp's "forwarded many times" metadata was used to compare virality of AI versus non-AI content.

## Findings

- Directly detected AI prevalence was 0.7 percent, rising to ~1.1 percent recall-corrected (95% Wilson interval 0.9–1.8 percent).
- Stage-1 recall varied sharply by generator (0.98 for Stable Diffusion XL down to 0.49 for FLUX.1), with the most photorealistic models hardest to detect.
- Content was dominated by phatic material (67 percent) and art/entertainment (23 percent); roughly a third of AI images were generic greetings or motivational quotes.
- Only 3.7 percent of AI content was explicitly political and 3.1 percent partisan; hate speech was ~1 percent and misinformation was rare.
- AI images were roughly twice as concentrated in religious and Hindutva/BJP groups as baseline group composition would predict.
- AI images were *less* likely than non-AI images to reach "forwarded many times" status, suggesting synthetic aesthetics dampen virality.
- Rare misinformation was "myth-making" (pseudoscientific health claims, idealized infrastructure) rather than novel fabrication; hate speech relied on established tropes like "Love Jihad."
- 84 percent of the small body of partisan AI content favored the ruling BJP, mirroring rather than disrupting existing power asymmetries.

## Connections

This paper's recall-corrected prevalence measurement and skeptical stance toward amplified fears of synthetic content complement broader reassessments of misinformation exposure as a minority phenomenon, such as [[Budak2024-ef]], [[Allen2024-av]], [[Guess2020-rr]], and [[Grinberg2019-ua]]. Its argument that cheap, human-made content outcompetes sophisticated fabrications resonates with work on the limited reach and persuasiveness of fake news in [[Allcott2017-yz]] and the virality dynamics studied in [[Vosoughi2018-at]]. Its focus on election dynamics on messaging platforms and partisan content distribution connects to the electoral social-media analyses in [[Goel2025-iq]] and [[Eady2025-vm]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Chauchard2026-mq.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-the-ai-election-apocalypse-that/id1866587707?i=1000805432584)
