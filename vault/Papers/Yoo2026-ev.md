---
title: "The role of the term “fake news” in U.s. alternative media: Shaping political discourse and hyperpartisanship"
aliases: ["The role of the term “fake news” in U.s. alternative media: Shaping political discourse and hyperpartisanship"]
authors: ["Joseph J. Yoo", "Hannah Lee", "Soontae An"]
year: 2026
doi: 10.1177/10776990251410599
bibtex_key: Yoo2026-ev
topics: [information-disorder, political-polarization-and-partisanship]
citation_count: 0
open_access: false
source_url: https://doi.org/10.1177/10776990251410599
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Yoo2026-ev.mp3
pdf_available: true
discovery_date: 2026-02-11T06:01:18.849873Z
---

# The role of the term “fake news” in U.s. alternative media: Shaping political discourse and hyperpartisanship

> Yoo, J. J., Lee, H., & An, S. (2026). The role of the term “fake news” in U.s. alternative media: Shaping political discourse and hyperpartisanship. *Journalism & Mass Communication Quarterly*. https://doi.org/10.1177/10776990251410599
>
> [View paper](https://doi.org/10.1177/10776990251410599)

## Summary

This study examines how the term "fake news" is strategically invoked in two ideologically extreme U.S. alternative media outlets—Newsmax (right-leaning) and Occupy Democrats (left-leaning)—rather than treating fake news as an object of misinformation to be measured for its effects. Drawing on Hallin's (1986) three-sphere model and Egelhofer et al.'s (2020) typology of fake news as disinformation genre, empty buzzword, and weaponized label, the authors analyze a corpus of articles published between April 2015 and October 2023. They argue that "fake news" has evolved from a marker of misinformation into a rhetorical instrument of polarization that partisan media use to construct political reality and erode epistemic authority (PDF p. 2). Both outlets, despite opposing politics, deploy the term primarily to delegitimize opponents, redrawing the boundaries between consensus, legitimate controversy, and deviance (PDF p. 1).

## Key Contributions

- Shifts analytical focus from survey- and experiment-based studies of disinformation's effects toward the rhetorical deployment of the term "fake news" itself.
- Extends Egelhofer et al.'s (2020) framework—originally applied to Austrian mainstream journalism—to ideologically extreme U.S. alternative media, showing the term is used mainly as a weaponized delegitimizing label (PDF p. 22).
- Applies Hallin's three-sphere model to show how alternative media actively reshape, rather than merely reflect, the boundaries between legitimate controversy and deviance by labeling opposing perspectives as fake news (PDF p. 8).
- Demonstrates a mixed-methods design integrating content analysis with LDA topic modeling, linking micro-level rhetorical framing with macro-level thematic patterns (PDF p. 22).

## Methods

The study uses a theory-driven mixed-methods approach combining manual content analysis with LDA topic modeling (PDF p. 9). Articles were collected via a Python web crawler using HTTP requests and the BeautifulSoup library, retrieving pieces containing the term "fake news" from April 2015 to October 2023 (PDF p. 8). After deduplication and filtering, the final dataset comprised 2,536 Newsmax articles and 513 Occupy Democrats articles (PDF p. 9). Content analysis coded a 30% stratified random sample (759 Newsmax, 154 Occupy Democrats) with binary categories grounded in Egelhofer et al.'s typology; two graduate coders achieved Cohen's kappa values from .84 to .94 (PDF p. 10). LDA topic modeling was run separately per outlet in R using the topicmodels package, with the optimal topic number selected by lowest perplexity (k=11 for Newsmax, k=8 for Occupy Democrats) and topics consolidated into higher-order themes mapped onto Hallin's spheres (PDF p. 13).

## Findings

- The weaponized label appeared in 89.6% of Newsmax articles and 98.7% of Occupy Democrats articles, a statistically significant difference (PDF p. 15).
- The term functioned as an empty buzzword in nearly all articles (99.9% Newsmax, 100% Occupy Democrats), with no significant difference (PDF p. 15).
- Reports of disinformation spread by specific actors appeared significantly more often in Occupy Democrats (96.1%) than Newsmax (73.5%) (PDF p. 15).
- The term was more often mentioned incidentally than as a primary focus in both outlets (64.0% Newsmax, 70.8% Occupy Democrats) (PDF p. 15).
- Most LDA topics fell within the deviance sphere rather than the consensus understanding of fake news, indicating both outlets use the term as a partisan tool rather than factual classification (PDF p. 21).
- Newsmax targeted mainstream media institutions while Occupy Democrats redirected the label toward Trump and conservative figures, yet both positioned rivals within the deviance sphere (PDF p. 20).

## Limitations

- Focus on only two ideologically extreme outlets (due to limited API/archive access) limits generalizability; mainstream media were excluded because they rarely used the term explicitly (PDF p. 22).
- LDA has interpretability limits, including topic overlap, limited contextual sensitivity, and difficulty detecting sarcasm, irony, or negation, and cannot infer causality (PDF p. 23).
- The uneven corpus sizes (far smaller Occupy Democrats dataset) may make topic patterns appear more prominent, so frequencies should be read proportionally rather than absolutely (PDF p. 23).
- Year-by-year trends showed event-driven spikes rather than a steady semantic shift, so event-specific uses should be disentangled in future work (PDF p. 23).
- The study is exploratory and lays groundwork for future hypothesis-driven and experimental research (PDF p. 23).

## Connections

This paper sits squarely in the strand of work treating "fake news" as a weaponized discursive label rather than a content category, resonating with [[Farkas2026-lr]] on the politics of the fake-news concept and with analyses of hyperpartisan and right-wing alternative media ecosystems such as [[Frischlich2025-vn]] and [[Benkler2018-lw]]. Its concern with how partisan outlets delegitimize rivals and deepen affective division links it to broader polarization scholarship including [[Iyengar2019-jj]] and [[Osmundsen2021-et]], and its grounding in disinformation-disorder debates connects to foundational definitional work such as [[Lazer2018-mm]] and [[Allcott2017-yz]].

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Yoo2026-ev.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-weaponizing-fake-news-truth-lost/id1866587707?i=1000755756081)
