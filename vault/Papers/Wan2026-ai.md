---
title: "How does political efficacy condition clicks on politics? Understanding information-selection behavior in algorithmic feeds over time"
aliases: ["How does political efficacy condition clicks on politics? Understanding information-selection behavior in algorithmic feeds over time"]
authors: ["Jin Wan", "Theo Araujo", "Natali Helberger", "Claes de Vreese"]
year: 2026
doi: 10.1093/jcmc/zmag022
bibtex_key: Wan2026-ai
topics: [social-media-platform-dynamics, political-polarization-and-partisanship]
citation_count: 0
open_access: false
source_url: https://doi.org/10.1093/jcmc/zmag022
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Wan2026-ai.mp3
pdf_available: true
discovery_date: 2026-09-27T11:03:29.004881Z
---

# How does political efficacy condition clicks on politics? Understanding information-selection behavior in algorithmic feeds over time

> Wan, J., Araujo, T., Helberger, N., & de Vreese, C. (2026). How does political efficacy condition clicks on politics? Understanding information-selection behavior in algorithmic feeds over time. *Journal of Computer-Mediated Communication*, *31*. https://doi.org/10.1093/jcmc/zmag022
>
> [View paper](https://doi.org/10.1093/jcmc/zmag022)

## Summary

This paper asks how political efficacy conditions the way individuals select political information inside a fully algorithmically curated feed, Google Discover, and how that behavior evolves over time. Combining survey data from the representative Dutch LISS panel with donated Discover usage histories from 186 users, the authors track three dimensions of information-selection behavior: the proportion of political content clicked, exposure diversity (via sources), and the proportion of negative political content. Framed by the curated flows framework and political efficacy theory, the study repositions debates about algorithmic feeds away from studying algorithms in isolation and toward users' agency and individual-level variation. The central finding is that internally efficacious users are relatively resilient — maintaining stable political consumption and consuming from increasingly diverse sources — while a growing digital divide in exposure diversity opens between more and less efficacious users. External efficacy explained no longitudinal changes. (PDF p. 1)

## Key Contributions

- One of the first longitudinal analyses of information-selection behavior in a fully algorithmically curated feed (Google Discover), using real click-level log data with high ecological validity, complementing prior experimental, simulation, and auditing studies. (PDF p. 2)
- Brings together theories of political efficacy and curated flows to explain individual-level variation in algorithmic environments. (PDF p. 2)
- Identifies *for whom* recommender systems may be more or less politically consequential, centering users' agency rather than the algorithm alone. (PDF p. 2)
- Documents a growing digital divide in exposure diversity between more and less politically efficacious users, with implications for platform regulation and policy. (PDF p. 10)

## Methods

The study combined survey data from the Dutch LISS panel with donated Google Discover usage histories (data donation via the PORT interface), fielded in December 2024 and pre-registered on OSF. (PDF p. 5) After excluding DDPs containing only redirect links or unlinkable survey data, 186 unique data packages remained; Discover usage ranged from 1 to 2,544 days (median 398, mean 509). (PDF p. 5) The authors collected 70,821 clicked URLs, scraped titles with Selenium, and identified political content using an automatic classifier (Wojcieszak et al.) plus manual screening, yielding 8.7% (6,148) political titles across 304 websites. (PDF p. 6) Exposure diversity was operationalized via Shannon's entropy H, capturing both the number of sources and the distribution of clicks across them. (PDF p. 6) Sentiment of political titles was classified with a fine-tuned zero-shot GPT-4.1 model, validated against 500 manually coded titles (Krippendorff's α = 0.73 for human coding; the model reached ~70.9% accuracy). (PDF p. 6) Analyses used two-part models (logistic plus beta regression) for the heavily zero-inflated proportion data, and beta/linear mixed-effects models with random intercepts and slopes for weekly longitudinal data, controlling for age, sex, education, political interest, and (for diversity) political ideology. (PDF p. 7)

## Findings

- Users with higher internal efficacy were significantly more likely to click on political content, while users with higher external efficacy were significantly *less* likely to do so. (PDF p. 7)
- Among the 120 users who had clicked at least once on politics, the proportion of political content did not significantly differ by internal or external efficacy. (PDF p. 7)
- The weekly proportion of political content decreased significantly over time, but this change was not conditioned by political efficacy. (PDF p. 7)
- The decrease in proportion was not driven by fewer political clicks — the absolute number of weekly political clicks did not significantly decline — implying it reflects increased consumption of nonpolitical content. (PDF p. 8)
- Users with higher internal efficacy had higher overall exposure diversity; more right-leaning users also had higher exposure diversity. (PDF p. 8)
- Internally efficacious users experienced significantly greater increases in exposure diversity over time (positive time × internal efficacy interaction), widening the gap with less efficacious users. (PDF p. 8)
- The proportion of negative political content showed no significant differences by efficacy and no significant change over time, despite being predominantly negative (M = 0.59). (PDF p. 8)

## Limitations

- Participants could delete digital traces before sharing; 8.06% of the sample (15 of 186) did so, and Discover-specific deletions could not be isolated from other Google activity. (PDF p. 10)
- DDPs contain only clicked content, not recommended-but-unclicked content, so the study cannot directly compare users' agency against algorithmic influence or media offering. (PDF p. 10)
- Diversity was operationalized as a single dimension (sources), as current recommenders struggle to detect deeper dimensions like frames and viewpoints. (PDF p. 10)
- The sample was less female, older, and more highly educated than the Dutch population (controlled for in analyses). (PDF p. 5)

## Connections

This paper contributes to the ongoing debate over whether algorithmic feeds narrow or diversify citizens' information diets, aligning with large-scale platform studies such as [[Guess2023-ai]], [[Guess2023-ur]], [[Gonzalez-Bailon2023-uy]], [[Nyhan2023-gb]], and [[Bakshy2015-rn]] that similarly interrogate exposure diversity and algorithmic curation, though it shifts emphasis toward user-level heterogeneity and agency. Its concern with the political-informational affordances of recommender platforms connects it to [[Bucher2017-qh]] on how users perceive and act within algorithmic systems. Its documentation of a widening gap tied to efficacy resonates with broader work on partisan and participatory divides such as [[Iyengar2019-jj]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Wan2026-ai.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-why-different-people-click-differently/id1866587707?i=1000795980910)
