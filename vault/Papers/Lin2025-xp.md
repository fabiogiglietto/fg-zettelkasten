---
title: "Persuading voters using human–artificial intelligence dialogues"
aliases: ["Persuading voters using human–artificial intelligence dialogues"]
authors: ["Hause Lin", "Gabriela Czarnek", "Benjamin Lewis", "Joshua P. White", "Adam J. Berinsky", "Thomas Costello", "Gordon Pennycook", "David G. Rand"]
year: 2025
doi: 10.1038/s41586-025-09771-9
bibtex_key: Lin2025-xp
topics: [electoral-social-media-analysis, generative-ai-in-disinformation]
citation_count: 48
open_access: false
source_url: https://doi.org/10.1038/s41586-025-09771-9
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Lin2025-xp.mp3
pdf_available: true
discovery_date: 2025-12-15T00:00:00Z
---

# Persuading voters using human–artificial intelligence dialogues

> Lin, H., Czarnek, G., Lewis, B., White, J. P., Berinsky, A. J., Costello, T., Pennycook, G., & Rand, D. G. (2025). Persuading voters using human–artificial intelligence dialogues. *Nature*, 1–8. https://doi.org/10.1038/s41586-025-09771-9
>
> [View paper](https://doi.org/10.1038/s41586-025-09771-9)

## Summary

This paper reports a set of pre-registered experiments testing whether real-time dialogues with frontier large language models can shift voter attitudes and voting intentions. Across the 2024 US presidential election, the 2025 Canadian federal election, the 2025 Polish presidential election, and a 2024 Massachusetts ballot measure legalizing psychedelics, participants were randomized to converse with an AI chatbot advocating for one of the top two candidates (or a ballot position). The authors find significant persuasion effects on candidate preference, voting likelihood and vote choice—effects larger than those typically observed from traditional political video advertisements (PDF p. 1). Mechanistically, the AI persuaded mainly by politely presenting relevant facts and evidence rather than by deploying sophisticated psychological manipulation, a result the authors argue is inconsistent with theories of politically motivated reasoning. They also document a political asymmetry: AI models advocating for right-leaning candidates made more inaccurate claims than those advocating for left-leaning candidates (PDF p. 1).

## Key Contributions

- Pre-registered experimental evidence that human–AI dialogues can shift voter attitudes and voting intentions across three countries and distinct electoral systems (PDF p. 6).
- Demonstrates that AI persuasion operates primarily through facts and evidence (a "central route"), challenging theories of politically motivated reasoning (PDF p. 6).
- Documents a cross-national asymmetry in which pro-right-leaning AI generates more inaccurate claims, mirroring broader information-environment patterns (PDF p. 6).
- Uses experimental manipulations (no-facts, non-personalized, non-specific) to isolate mechanisms, showing facts/evidence matter but personalization does not appear necessary (PDF p. 4).
- Benchmarks AI persuasion effect sizes against prior large-scale studies of traditional advertisements and static persuasive text (PDF p. 6).

## Methods

In the US experiment, 2,306 citizens recruited from Prolific and CloudResearch Connect had a three-round conversation with an AI advocating for Harris or Trump, with pre- and post-treatment measures of candidate preference and voting likelihood, in a 2 (policy vs. personal characteristic focus) × 2 (pro-Harris vs. pro-Trump) design; effects were estimated via linear regression controlling for pre-treatment attitude, with Storey–Tibshirani false-discovery-rate adjustment (PDF p. 1, PDF p. 9). A follow-up survey re-contacted participants after a mean of 41 days to assess persistence (PDF p. 2). A Massachusetts experiment recruited 501 residents, whose assignment (pro, anti, or a cats-vs-dogs control) depended on initial support for the psychedelics measure (PDF p. 3). The Canadian and Polish experiments manipulated AI strategy (baseline, no-facts, plus non-personalized and non-specific in Poland) and varied the underlying model (GPT-4.1, DeepSeek-V3-0324, Llama-4-Maverick) (PDF p. 4). Strategy use was quantified by having two LLMs independently rate 27 strategies on a three-level scale, with lasso regression selecting predictors of attitude change (PDF p. 4). Claim accuracy was assessed by fact-checking all 8,134 AI statements with Perplexity AI, validated against professional fact-checkers and politically balanced laypeople (PDF p. 5).

## Findings

- A significant main effect of persuasion condition on candidate preference in the US, with policy-focused conversations more effective than personality-focused ones (PDF p. 2).
- Both treatments were more effective on out-party participants than in-party participants, indicating genuine persuasion of initial opponents (PDF p. 3).
- Slightly more than a third of the immediate change in candidate preference persisted at follow-up more than a month later (PDF p. 3).
- In Massachusetts, the pro-psychedelics AI significantly increased support among strong opponents and the anti-psychedelics AI significantly decreased support among strong supporters (PDF p. 3).
- Canadian and Polish baseline persuasion effects were almost three times larger than the US effect; removing facts cut the effect by more than half (by 78% in Poland) (PDF p. 4).
- Non-personalized and non-specific conditions in Poland did not differ significantly from baseline, with Bayes factors strongly favouring the null (PDF p. 4).
- The AI relied heavily on evidence/facts and politeness, and rarely used manipulative strategies such as storytelling, stimulating anger, or social influence (PDF p. 4).
- Claim accuracy was not retained as a predictor of persuasiveness, indicating no measured gains from misleading claims (PDF p. 4).
- The pro-Trump AI made substantially more inaccurate statements than the pro-Harris AI, replicated across 12 models and across the Canadian and Polish experiments (PDF p. 5).
- No significant difference in persuasiveness across the different AI models used (PDF p. 5).

## Limitations

- Getting voters—especially opposition supporters, who responded most—to voluntarily engage with an AI chatbot is a major obstacle to real-world deployment (PDF p. 8).
- In the US presidential context, effect magnitudes were not much larger than traditional advertisements, and opt-in survey panelists may show larger effects than the general public (PDF p. 8).
- Debriefing participants before the election meant only self-report measures could be examined, not actual voting behaviour (PDF p. 7).
- It remains unclear whether dishonest persuasion is more effective, as no association between accuracy and persuasiveness was found; future work should manipulate accuracy directly (PDF p. 7).
- Many analyses—including persuasion strategy, heterogeneity, and accuracy comparisons—were post hoc rather than pre-registered (PDF p. 3).

## Connections

This paper sits at the intersection of generative-AI persuasion research and the political-misinformation literature. It directly extends the "levers of political persuasion with conversational AI" line of work and the conspiracy-debunking dialogue studies; among papers here, it connects most closely to [[Hackenburg2025-dj]], [[Hackenburg2026-ud]] and [[Costello2024-bg]] on AI-driven attitude change, and its documented left–right asymmetry in inaccurate claims resonates with platform-level findings on asymmetric exposure and misinformation such as [[Gonzalez-Bailon2024-rq]]. Broader AI-in-disinformation concerns connect it to work like [[DeVerna2025-dl]] and [[Goldberg2026-eb]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Lin2025-xp.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-persuading-voters-using-human-artificial/id1866587707?i=1000743818522)
