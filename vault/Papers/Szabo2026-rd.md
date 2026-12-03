---
title: "Conversational Inoculation to enhance resistance to misinformation"
aliases: ["Conversational Inoculation to enhance resistance to misinformation"]
authors: ["Dániel Szabó", "Chi-Lan Yang", "Aku Visuri", "Jonas Oppenlaender", "Bharathi Sekar", "Koji Yatani", "Simo Hosio"]
year: 2026
doi: 10.1145/3772318.379095
bibtex_key: Szabo2026-rd
topics: [climate-and-misinformation-message-interventions, llms-for-content-analysis]
citation_count: 0
open_access: true
source_url: https://doi.org/10.1145/3772318.379095
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Szabo2026-rd.mp3
pdf_available: true
discovery_date: 2026-02-08T18:59:43.466543Z
---

# Conversational Inoculation to enhance resistance to misinformation

> Szabó, D., Yang, C., Visuri, A., Oppenlaender, J., Sekar, B., Yatani, K., & Hosio, S. (2026). Conversational Inoculation to enhance resistance to misinformation. *arXiv [cs.HC]*. https://doi.org/10.1145/3772318.379095
>
> [View paper](https://doi.org/10.1145/3772318.379095)

## Summary

This CHI '26 paper introduces **Conversational Inoculation**, a method for building resistance to misinformation through structured, real-time dialogue with an LLM-powered chatbot, extending Cognitive Inoculation Theory (CIT) from social psychology into HCI. The authors argue that traditional inoculation methods (reading, writing) do not adapt to an individual's pre-existing attitudes or in-process reactions, whereas an LLM agent can (PDF p. 2). They built **MindFort**, a web-based system whose chatbot "Forty" acts as a proactive debate partner, and compared it against reading and writing conditions in a within-subjects experiment. The core finding is nuanced: the chatbot did not beat reading or writing in raw post-attack certainty change, but when controlling for each participant's baseline susceptibility it outperformed both — establishing Conversational Inoculation as a viable, engaging alternative rather than a strictly superior one (PDF p. 3).

## Key Contributions

- Introduces and defines **Conversational Inoculation** as a paradigm where resistance to persuasion is built through structured interactive dialogue with chatbots (PDF p. 2).
- Provides **MindFort**, an openly available Flask-based web system implementing conversational, reading, and writing inoculation conditions.
- Delivers empirical evidence that Conversational Inoculation is a valid alternative that outperforms reading and writing when controlling for baseline susceptibility (PDF p. 8).
- Identifies four process-oriented factors — **adaptability, independence, trust, and friction** — through combined qualitative and linguistic analysis (PDF p. 11).
- Positions Conversational Inoculation as a scalable, promising HCI research direction for combating misinformation.

## Methods

MindFort's chatbot ran on `gpt-4o-2024-11-20` with temperature set to 1, its system prompt engineered around an "inoculator" persona using a flipped-interaction design so the bot leads the conversation (PDF p. 4, p. 6). Each **Lesson** targeted one topic through a five-stage inoculation structure: a pre-treatment certainty score, the treatment (Chatbot, Reading, Writing, or a skipped Control), a mid-lesson certainty score, a strong five-paragraph counterattitudinal misinformation attack, and a post-attack certainty score plus IMI questionnaire (PDF p. 5). Certainty was measured three times on a 15-point scale identical to McGuire's (PDF p. 5). The within-subjects online experiment recruited 65 participants from Prolific (61 after attention-check exclusions), each paid £12, with conditions assigned in a counterbalanced Latin Square order (PDF p. 6–7). Four topics were used: Exercise and Mental Health, Binge Drinking, Dental Hygiene, and Protecting Nature. Intrinsic motivation was measured with the Intrinsic Motivation Inventory across four subscales, and chatbot conversations were analysed with LIWC-22 and conventional (deductive) content analysis (PDF p. 6).

## Findings

- The Chatbot condition showed significantly less post-attack certainty change than Control (p = .001, r = −.33), indicating greater resistance, but no significant difference from Reading or Writing (PDF p. 8).
- When controlling for individual baseline susceptibility ("Inoculation Effectiveness"), the Chatbot condition significantly outperformed both Reading (p = .004) and Writing (p = .033) (PDF p. 8).
- Conversational Inoculation *increased* participants' certainty during treatment (+0.24), while the Writing condition *decreased* it (−0.34) (PDF p. 8).
- Inoculation effectiveness varied across topics: Exercise/Mental Health and Binge Drinking showed greater certainty decline than Dental Hygiene and Protecting Nature (PDF p. 8).
- No significant IMI differences were found between conditions, indicating all treatments were perceived as roughly equally engaging and valuable (PDF p. 9).
- Qualitatively, the chatbot fostered independent thinking by withholding authoritative answers and prompting self-directed inquiry, and built trust through partnership rather than authority (PDF p. 10–11).
- **Interactional friction** — technical glitches or user disengagement (e.g. a user replying only "ok") — was the primary inhibitor of the inoculation process (PDF p. 11).
- LIWC analysis found achievement-oriented language correlated strongly with inoculation effectiveness only for the Binge Drinking topic (ρ = 0.92, p = .008) (PDF p. 12).
- Compared to the LMSYS-Chat-1M reference corpus, study conversations were less analytic, more authentic, more cognitively complex, and more health-related (PDF p. 12).

## Limitations

- No long interval was introduced between the inoculation treatment and the persuasive attack, though longer intervals typically improve outcomes (PDF p. 14).
- The study covered only health, wellbeing, and nature topics, limiting generalizability to other domains (PDF p. 14).
- The small sample size prevented robust topic-specific analysis (PDF p. 15).
- A passive Control condition was used, so refutation-content effects cannot be strictly isolated from general chatbot-engagement effects (PDF p. 15).
- The strict Bonferroni correction over many LIWC variables increased the risk of missing real linguistic effects (Type II errors) (PDF p. 15).

## Connections

This paper sits squarely within the prebunking/inoculation lineage against misinformation and most directly extends the research program of [[van-der-Linden2026-jt]], whose gamified "Bad News" inoculation work it builds on while arguing for a more open-ended conversational approach. It also connects to the broader literature on LLM-based interventions that persuade or de-persuade through dialogue, such as [[Costello2024-bg]] on chatbot conversations reducing conspiracy beliefs, and to message-based climate/health misinformation interventions like [[Spampatti2026-kx]]. Its use of LIWC for characterizing conversational content links methodologically to the content-analysis strand represented by [[Le-Mens2025-qz]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Szabo2026-rd.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-chatbots-vs-fake-news-inoculating/id1866587707?i=1000748800904)
