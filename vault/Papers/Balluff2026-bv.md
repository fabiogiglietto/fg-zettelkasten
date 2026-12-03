---
title: "The Austrian political advertisement scandal: Patterns of “journalism for sale”"
aliases: ["The Austrian political advertisement scandal: Patterns of “journalism for sale”"]
authors: ["Paul Balluff", "Jakob-Moritz Eberl", "Sarina Joy Oberhänsli", "Jana Bernhard-Harrer", "Hajo G. Boomgaarden", "Andreas Fahr", "Martin Huber"]
year: 2026
doi: 10.1177/19401612241285672
bibtex_key: Balluff2026-bv
topics: [information-disorder, electoral-social-media-analysis]
citation_count: 9
open_access: false
source_url: https://doi.org/10.1177/19401612241285672
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Balluff2026-bv.mp3
pdf_available: true
discovery_date: 2026-01-27T10:52:07.596221Z
---

# The Austrian political advertisement scandal: Patterns of “journalism for sale”

> Balluff, P., Eberl, J., Oberhänsli, S. J., Bernhard-Harrer, J., Boomgaarden, H. G., Fahr, A., & Huber, M. (2026). The Austrian political advertisement scandal: Patterns of “journalism for sale”. *The International Journal of Press/Politics*, *31*, 91–117. https://doi.org/10.1177/19401612241285672
>
> [View paper](https://doi.org/10.1177/19401612241285672)

## Summary

This paper investigates Austria's "Inseratenaffäre," a political advertising scandal in which former Chancellor Sebastian Kurz and close associates allegedly colluded with the tabloid ÖE24 (Österreich) to obtain favorable news coverage in exchange for government advertising placements. Leaked chat messages from a Kurz associate, obtained by Austria's corruption prosecutor, provided a rare "informed suspicion" into mechanisms of media capture that normally stay secret (PDF p. 3, PDF p. 11). Using automated content analysis of 222,659 political news articles from seventeen Austrian outlets (2012–2021) and a difference-in-differences design, the authors detect reporting patterns consistent with the allegations: a substantial increase in Kurz's visibility in ÖE24 and more negative coverage of his competitors—but no increase in favorability toward Kurz himself. The study presents a largely case-agnostic method for detecting unusual reporting patterns associated with media capture while explicitly refraining from any legal or causal claim about wrongdoing (PDF p. 18).

## Key Contributions

- Introduces an innovative, largely case-agnostic method combining automated content analysis with difference-in-differences to detect unusual patterns in media reporting that may align with media capture.
- Provides rare empirical evidence of media capture mechanisms in an established Western democracy, leveraging leaked communications that reveal normally hidden corrupt arrangements (PDF p. 3).
- Advances theoretical and normative debates on media capture and media corruption as threats to journalistic integrity under rising financial and political pressure.
- Demonstrates a "paying positive to go negative" dynamic, where advertiser pressure manifests as increased visibility for the advertiser paired with negative coverage of competitors (PDF p. 17).

## Methods

- Collected political news articles from eleven print and six online Austrian outlets (2012–2021), totaling 222,659 articles mentioning the relevant politicians (PDF p. 9). Articles were accessed mainly via the Austrian Press Agency (APA) API and supplemented by web scraping; validated AUTNES Lucene-style Boolean search strings identified relevant content (PDF p. 8).
- Measured **actor visibility** at the paragraph level via Boolean search for mentions of relevant actors (PDF p. 9).
- Measured **actor favorability** via sentiment analysis using a fine-tuned German GottBERT model trained on AUTNES manual content analysis data (2017, 2019) with counterfactual data augmentation (swapping actor names to reduce bias); the classifier reached a weighted macro F1 of 0.77 (PDF p. 10).
- Applied a **difference-in-differences** approach under a common-trend assumption, treating ÖE24 as the treated outlet and estimating the average treatment effect on the treated (ATET) for both visibility and favorability (PDF p. 12).
- Used 2015 as the baseline year and ran placebo tests in the 2012–2015 pretreatment period to check the common-trend assumption (PDF p. 13); DiD was run for Kurz and for non-implicated politicians (Mitterlehner, the synthetic SPÖ leader, Strache).

## Findings

- ATET estimations for Kurz's visibility are highly statistically significant and substantial after 2016, with paragraphs mentioning Kurz nearly doubling (an effect of 1 ≈ 100% increase) (PDF p. 13).
- Visibility effects for Mitterlehner and the SPÖ leader were statistically insignificant and followed the common trend; Strache showed only isolated significant effects in election years, with smaller magnitudes than Kurz (PDF p. 13).
- ÖE24 did **not** report more favorably about Kurz, but reported significantly more negatively about all other candidates starting in 2016 (PDF p. 14).
- A synthetic DiD robustness check found an average visibility effect for Kurz of about 0.48 (~50%) relative to 2015, significant at the 1% level (PDF p. 16).
- Robustness checks found no consistent party-specific effects—only an overall rise in ÖE24 coverage—indicating the focus was on Kurz specifically; results held when the other tabloids (Kronen Zeitung, Heute) were added to the control group (PDF p. 15).

## Limitations

- Only the online version of ÖE24 was available, not its print counterpart (PDF p. 17).
- Sentiment scores are an imperfect proxy for favorability, and the method has room for improvement (PDF p. 17).
- Austria was selected as a "most likely case," raising questions about generalizability to other contexts (PDF p. 17).
- The authors do not claim to prove or disprove unethical or illegal activity and make no legal claims (PDF p. 18).
- Alternative content indicators, such as visibility of specific subtopics, could have been examined but were not (PDF p. 17).
- Insufficient data points for Mitterlehner after 2019 to be meaningfully included (PDF p. 21).

## Connections

This paper sits in the political-economy-of-media and media-bias tradition rather than the social-media disinformation literature that dominates its register topics, so its direct intellectual neighbors among the listed keys are limited. Its concern with how coordinated financial and political pressure distorts the information environment resonates loosely with work on information disorder and coordinated influence, but the paper's specific contribution—detecting media capture through quasi-experimental content analysis—stands largely apart from the other papers provided here.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Balluff2026-bv.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-journalism-for-sale-unpacking-an/id1866587707?i=1000746979127)
