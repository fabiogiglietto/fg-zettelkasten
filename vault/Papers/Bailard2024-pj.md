---
title: "“keep your heads held high boys!”: Examining the relationship between the Proud Boys’ online discourse and offline activities"
aliases: ["“keep your heads held high boys!”: Examining the relationship between the Proud Boys’ online discourse and offline activities"]
authors: ["CATIE SNOW BAILARD", "REBEKAH TROMBLE", "WEI ZHONG", "FEDERICO BIANCHI", "PEDRAM HOSSEINI", "DAVID BRONIATOWSKI"]
year: 2024
doi: 10.1017/s0003055423001478
bibtex_key: Bailard2024-pj
topics: [online-radicalization-and-extremism-on-platforms, computational-methods-for-social-media-research]
citation_count: 14
open_access: false
source_url: https://doi.org/10.1017/s0003055423001478
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bailard2024-pj.mp3
pdf_available: true
discovery_date: 2026-05-17T08:06:58.350298Z
---

# “keep your heads held high boys!”: Examining the relationship between the Proud Boys’ online discourse and offline activities

> BAILARD, C. S., TROMBLE, R., ZHONG, W., BIANCHI, F., HOSSEINI, P., & BRONIATOWSKI, D. (2024). “keep your heads held high boys!”: Examining the relationship between the Proud Boys’ online discourse and offline activities. *American Political Science Review*, *118*, 1–18. https://doi.org/10.1017/s0003055423001478
>
> [View paper](https://doi.org/10.1017/s0003055423001478)

## Summary

This paper asks whether the routine, everyday online talk of a far-right extremist group is systematically related to that group's offline violent and nonviolent behavior. Taking the Proud Boys as a case study, the authors ground their analysis in collective action framing theory — the idea that movement actors deploy diagnostic (problem/blame), prognostic (solution/call-to-action), and motivational (morale/solidarity) frames to mobilize members. They fine-tune a supervised machine-learning classifier to detect these frames at scale across more than half a million Telegram messages and merge the results with ACLED event data over a 31-month period. The central argument is that intensifying online grievance (diagnostic) framing predicts offline violence, while motivational framing is both responsive to and predictive of offline events, producing what they call an "online messaging–offline action cycle." To explain this cyclical dynamic, they argue collective action framing theory should be supplemented with social-psychological work on moralizing and moral convergence.

## Key Contributions

- Advances a theoretically grounded computational approach that treats online content as "a complex and rich discursive environment" rather than a set of discrete posts (PDF p. 1).
- Provides systematic, longitudinal empirical evidence linking specific types of extremist online speech to offline violent and nonviolent activity (PDF p. 2).
- Proposes a new "online messaging–offline action cycle" and an enhanced framework merging collective action framing with moralizing and moral convergence (PDF p. 14).
- Offers content-moderation implications: non-hateful, non-explicit framing messages can lay the groundwork for mobilization, while explicit calls-to-action (prognostic frames) were *not* predictive of offline activity (PDF p. 14).

## Methods

The authors fine-tuned a pretrained DeBERTa language model via supervised machine learning to classify three high-level collective action frames (diagnostic, prognostic, motivational) plus injustice and othering subframes (PDF p. 7). The training signal came from a gold-label set of 12,189 Telegram messages hand-annotated by five trained students against a detailed codebook, reaching averages of 0.82 Gwet's AC and 88% agreement (PDF p. 7); the final model achieved a macro-F1 of 0.80. Telegram data were gathered through the Telethon API using a snowball crawl from a seed of 10 Proud Boys channels, yielding 514,368 messages from 92 explicitly Proud Boys-affiliated channels between January 1, 2020 and July 26, 2022 (PDF p. 5). These were merged with 376 ACLED US Crisis Monitor events involving the Proud Boys and collapsed into seven-day periods (PDF p. 8). The time-series analysis used vector autoregressive models, Granger causality tests, and impulse response functions with standard lag-selection, stationarity, and autocorrelation diagnostics (PDF p. 8); a regional time-series cross-sectional first-difference model over 53 region-identifying channels served as a robustness check (PDF p. 11).

## Findings

- Diagnostic frames were the most prevalent (averaging 34% of weekly posts), followed by prognostic (12%) and motivational (9%) frames (PDF p. 9).
- Neither the proportion nor frequency of any frame predicted participation in impending nonviolent protests (PDF p. 9).
- Nonviolent protests strongly predicted an increase in the percentage of motivational-framed messages in subsequent weeks (PDF p. 9).
- Violent events were strongly predicted by increases in the percentage of diagnostic and motivational posts, and in the number of motivational posts, supporting Hypotheses 1 and 3 (PDF p. 9).
- Injustice and othering subframes also predicted violent events, at marginal significance (p ≤ 0.07 and p ≤ 0.09) (PDF p. 9).
- Prognostic frames (explicit calls-to-action) were not predictive of offline activity, contrary to the initial hypothesis (PDF p. 14).
- The regional robustness check confirmed that motivational messages predict violent events in the corresponding state, though diagnostic frames were nonsignificant at that level (PDF p. 12).
- A structural equation model indicated the effect of nonviolent protests on violent events is partially mediated (~8%) by the rise in motivational messaging, and IRFs suggest a roughly four-week timeline from nonviolent event to subsequent violent event (PDF p. 12).

## Limitations

- Granger causality tests and IRFs do not establish theoretical causality; "predict" here means temporal forecasting only (PDF p. 9).
- A valid geolocated spatial analysis was impossible because Telegram geolocation data are sparse, self-selected, and biased (PDF p. 10).
- The mediation results are tentative and subject to known caveats of mediation analysis — to be taken "with a grain of salt" (PDF p. 12).
- The inductively derived framework requires much further testing across other groups, platforms, and time frames (PDF p. 14).
- Generalizability to other platforms is constrained by differences in platform features, moderation policies, user base, and anonymity (PDF p. 15).

## Connections

This study sits within the computational study of online radicalization and far-right mobilization, where it is closely related to other work on extremist communication and offline consequences such as [[Marwick2025-vx]] and [[Askanius2026-de]]. Its methodological commitment to fine-tuned supervised classifiers for framing and discourse at scale connects it to broader computational social-media research in this register, including [[Gardam2025-er]] and [[Nenno2025-xa]]. Among the listed papers, however, none share its specific pairing of collective action framing theory with time-series linkage of online speech to real-world violent events, so the intellectual overlap is thematic rather than direct.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Bailard2024-pj.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-the-hidden-speech-that-predicts/id1866587707?i=1000768724100)
