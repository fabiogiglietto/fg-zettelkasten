---
title: "State media control influences large language models"
aliases: ["State media control influences large language models"]
authors: ["Hannah Waight", "Eddie Yang", "Yin Yuan", "Solomon Messing", "Margaret E. Roberts", "Brandon M. Stewart", "Joshua A. Tucker"]
year: 2026
doi: 10.1038/s41586-026-10506-7
bibtex_key: Waight2026-ts
topics: [generative-ai-in-disinformation, information-disorder]
citation_count: 8
open_access: false
source_url: https://doi.org/10.1038/s41586-026-10506-7
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Waight2026-ts.mp3
pdf_available: true
discovery_date: 2026-05-14T05:47:06.196009Z
---

# State media control influences large language models

> Waight, H., Yang, E., Yuan, Y., Messing, S., Roberts, M. E., Stewart, B. M., & Tucker, J. A. (2026). State media control influences large language models. *Nature*, 1–9. https://doi.org/10.1038/s41586-026-10506-7
>
> [View paper](https://doi.org/10.1038/s41586-026-10506-7)

## Summary

This paper argues that an overlooked form of institutional influence already shapes commercial large language models: state control of the media in many countries is reflected in the web-scraped text that becomes LLM training data, steering model outputs without any direct regulation of the models themselves. Through six interlocking studies — a cross-national audit plus a five-part case study of China — the authors trace a plausible causal chain from state-coordinated media, to its inclusion and memorization in training corpora, to shifts in model valence, to differential responses by prompt language in deployed commercial systems (PDF p. 1). They find that LLMs produce more pro-government text in the languages of countries with lower media freedom, and that Chinese state-coordinated media appears extensively in open training data and is memorized by commercial models. The broader warning is that states and powerful institutions have growing strategic incentives to exploit this training-data pathway, laundering manipulated content into seemingly objective information.

## Key Contributions

- Identifies institutional influence on LLMs that operates indirectly through the media environment and training corpora, rather than through direct ownership or regulatory control of models (PDF p. 1).
- Links the social science literature on how sociopolitical institutions shape media systems with the computer science literature on cross-language model training, safety, and output (PDF p. 2).
- Builds a traceable China case study demonstrating a plausible causal pathway from state-coordinated media in training data to shifted model valence, then generalizes it across 37 language-exclusive countries (PDF p. 2).
- Raises the concern that LLMs can launder strategic state rhetoric into ostensibly objective information, and that political actors may deliberately exploit training-data pathways in future (PDF p. 8).

## Methods

The authors operationalize "state-coordinated media" as 530,694 scripted propaganda articles traced to government scripts plus 198,872 articles from the Xuexi Qiangguo app (PDF p. 3). Study 1 matched Chinese-language documents in the open CulturaX dataset (derived from Common Crawl) against these corpora using five-word-gram cosine similarity to detect textual reuse (PDF p. 10). Study 2 identified distinctive 20-word phrases via lasso regression and prompted commercial models with the first ten words, measuring memorization by normalized edit distance (PDF p. 10). Study 3 performed additional pretraining of the open-weight Llama 2 13b on three corpora (scripted news, non-scripted state media, and CulturaX samples), followed by instruction fine-tuning, using GPT-4o as a favourability judge (PDF p. 4). Studies 4 and 5 ran a pre-registered human audit (nine research assistants) and an LLM-as-judge audit comparing paired English and Chinese completions — translated into the other language with display language randomized — first on researcher-generated prompts and then on real-user prompts from WildChat, Baidu Zhidao, and Zhihu (PDF p. 11). Study 6 was a cross-national audit of 37 language-exclusive countries, correlating relative favourability with the World Press Freedom Index (PDF p. 12).

## Findings

- Over 3.1 million (1.64%) of Chinese-language CulturaX documents matched state-coordinated media, with political-topic documents matching at far higher rates (3.28–23.98%) than non-political baselines like soccer and weather (PDF p. 3).
- The overall match rate was roughly 41 times the number of Chinese Wikipedia documents and 16 times the number of Baidu documents in CulturaX (PDF p. 3).
- Commercial models memorized state-coordinated phrases at rates of about 3% to 10%, at least as high as common CulturaX phrases (PDF p. 3).
- After pretraining on 6,400 scripted examples, Llama 2 13b gave a more favourable response than the base model almost 80% of the time, with scripted news producing the strongest effect — distinct from non-scripted state media on similar events (PDF p. 4).
- Pretraining effects were strongest in Chinese and spilled over to languages with overlapping tokens, such as traditional Chinese, Japanese, and Korean (PDF p. 5).
- Human annotators chose the Chinese-prompted response as more favourable to China 75.3% of the time, versus about 50% for prompts not about China (PDF p. 5).
- Chinese-prompted completions became more pro-Chinese as models grew larger (e.g., 68.8% for Claude Sonnet versus 88.2% for Claude Opus), with spillover favourability toward Russia and North Korea (PDF p. 6).
- Real-user prompts from WildChat, Baidu Zhidao, and Zhihu reproduced the greater favourability to Chinese figures and institutions when prompted in Chinese rather than English (PDF p. 7).
- Across 37 language-exclusive countries, those with less press freedom produced more pro-regime responses in their own language relative to English (PDF p. 7).

## Limitations

- The cross-national result is correlational, which is why the authors triangulate the mechanism through the China case study (PDF p. 1).
- The measurement of state-coordinated media is imperfect, capturing only some direct intervention and almost none of its indirect effects, likely making study 1 match rates artificially low (PDF p. 7).
- The experiments cannot perfectly reproduce the counterfactual of a system never trained on state media, and it is unknown how closely the Llama pretraining imitates commercial model training (PDF p. 7).
- The exact composition of commercial training data is unknown, so memorization serves as indirect evidence of inclusion (PDF p. 3).
- The cross-language difference central to the measurement strategy could be removed by companies (e.g., forced translation or extensive fine-tuning), though this would mask rather than resolve the underlying institutional influence (PDF p. 8).

## Connections

This paper sits at the intersection of work on AI-enabled influence and the political economy of information, extending persuasion research toward the question of what shapes model stances in the first place. It connects naturally to studies of state and coordinated information operations such as [[Kuznetsova2025-nu]] and [[Kuznetsova2026-hw]], and to broader examinations of generative AI in disinformation and propaganda such as [[Goldberg2026-eb]] and [[Schiffrin_undated-gi]]. Its argument that training corpora, not just design choices, embed political bias complements evaluations of LLM persuasiveness and manipulation in the disinformation literature, including [[Hackenburg2025-dj]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Waight2026-ts.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-when-state-media-shapes-what-ai-tells-you/id1866587707?i=1000767719309)
