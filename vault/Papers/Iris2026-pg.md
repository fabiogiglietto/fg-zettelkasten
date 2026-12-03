---
title: "Cross-national evidence of disproportionate media visibility for the Radical Right in the 2024 European elections"
aliases: ["Cross-national evidence of disproportionate media visibility for the Radical Right in the 2024 European elections"]
authors: ["Íris Damião", "João Franco", "Mariana Silva", "Paulo Almeida", "Pedro C. Magalhães", "Joana Gonçalves-Sá"]
year: 2026
doi: 
bibtex_key: Iris2026-pg
topics: [electoral-social-media-analysis, information-disorder]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2601.05826v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Iris2026-pg.mp3
pdf_available: true
discovery_date: 2026-01-15T00:00:00Z
---

# Cross-national evidence of disproportionate media visibility for the Radical Right in the 2024 European elections

> Damião, Í., Franco, J., Silva, M., Almeida, P., Magalhães, P. C., & Gonçalves-Sá, J. (2026). Cross-national evidence of disproportionate media visibility for the Radical Right in the 2024 European elections. *arXiv [cs.CY]*.
>
> [View paper](http://arxiv.org/abs/2601.05826v1)

## Summary

This paper provides a systematic cross-national comparison of how leading online news outlets distributed attention across political families during the 2024 European Parliament elections in five countries with distinct political and media-trust contexts: Austria, Germany, Ireland, Poland, and Portugal. Analysing close to 21,500 unique news items with a combination of LLM-based and human classification, the authors measured the share of mentions each political leaning received and compared it against 2019 election results, pre-election polls, and the 2024 outcomes. They find that the Radical Right received disproportionately high visibility relative to its past and expected electoral performance, a pattern that intensified toward election day and persisted across outlets regardless of audience size, publication frequency, or editorial orientation — suggesting a structural rather than outlet-specific asymmetry (PDF p. 1).

## Key Contributions

- First systematic cross-national comparison of media visibility across the full political spectrum during the 2024 European Parliament elections.
- A reproducible semi-automated pipeline combining LLM extraction, fuzzy matching, and human validation to map political entities from headlines and URLs across multiple languages.
- Empirical evidence of a structural rightward visibility bias spanning outlets of different audience sizes, publication frequencies, and editorial leanings.
- Links media salience measures to electoral results, polls, and projections to quantify over- and under-representation of party families (PDF p. 3).

## Methods

- Articles on the European elections were collected via the open-source Media Cloud platform for the two months before the vote (9 April to 9 June 2024, or 7 June for Ireland) (PDF p. 2).
- Outlets were pre-selected by online visibility using Semrush Traffic Analytics, taking the top 20 "Newspapers" per country and excluding social media and search engines; between 8 and 12 outlets per country yielded news (PDF p. 6).
- Election-related articles were identified using a combinatorial keyword heuristic of three term groups (EU-elections, voting, EU-politics), translated into each national language and reviewed by native speakers, with an exclusion mechanism to filter out concurrent Irish and Polish local elections (PDF p. 5).
- Political entities were extracted from headlines and URLs using ChatGPT-4o (run three times per country) plus fuzzy matching, followed by manual validation; the semi-automated pipeline reached ≈95% accuracy, with 94.2% of entities identified by both methods (PDF p. 8).
- National parties were mapped to 2019–2024 European Parliament groups and to five broad leanings (Radical Left, Mainstream Left, Greens, Mainstream Right, Radical Right), using Wikipedia, EP sources, and the 2024 Chapel Hill Expert Survey (PDF p. 9).
- Mention frequencies were compared against 2019 results, EUobserver pre-election polling, and official 2024 results, with deviations measured in standard deviations; outlets were also classified by dominant leaning, bias, Semrush popularity, and output volume (PDF p. 9).

## Findings

- 21,528 unique news items were extracted; roughly 50% contained direct political entity mentions in titles or URLs (PDF p. 10).
- Entities aligned with the Radical Right were mentioned in 31% of all articles extracted through Media Cloud (PDF p. 12).
- The Radical and Mainstream Right together received between 57% (Portugal) and 85% (Poland) of all mentions, while the Left and Radical Left never summed to more than 35% (PDF p. 12).
- The Radical Right received more attention than expected from all three comparison criteria in Austria, Germany, and Ireland (PDF p. 12).
- Poland was the exception: the Radical Right received fewer mentions than expected but still had the highest absolute number of mentions among the five countries (1,526) (PDF p. 12).
- After weighting by European Parliament seats, the Radical Right remained the most overrepresented group and the Mainstream Right the most underrepresented, followed by the Greens and the Radical Left (PDF p. 13).
- From 13 May onward the Radical Right became the most mentioned leaning in Austria, Germany, and Poland, while Mainstream Right mentions declined over time (PDF p. 14).
- Over 59% of outlets mentioned the Radical Right more than any other political family, independent of popularity or publication frequency; even centre-left outlets like The Guardian and Der Spiegel referenced it heavily (45% and 35% of mentions respectively) (PDF p. 15).

## Limitations

- The study did not assess tone (valence), framing, language use, or narrative context, so much of the coverage could be neutral or negative (PDF p. 15).
- It was not designed to establish a causal link between media salience and electoral outcomes and should not be read as evidence that visibility mechanically produces electoral success (PDF p. 15).
- Analysis focused only on titles and URLs rather than full article text, used as a proxy for high visibility and the non-subscribing reader's experience (PDF p. 12).
- In roughly 20% of leaning-related mentions no political party could be confidently identified, and these items were excluded (PDF p. 8).

## Connections

This paper sits within work on agenda-setting, media salience, and the electoral normalization of the radical right, and its methodological core — using LLMs plus human validation to classify political content at scale — connects it to other computational studies of political communication and media coverage of the far right, such as [[Van_Erkel2026-mk]], [[Perez-Curiel2026-ld]], and [[Suau_Martinez2026-lv]]. Its concern with how engagement-driven logics in hybrid media systems amplify extremist actors resonates with research on the digital news ecosystem and populist communication, including [[Hameleers2026-mc]] and [[Rohrbach2026-rc]]. The remaining papers in the provided list concern distinct topics (e.g., disinformation, fact-checking, coordinated inauthentic behaviour) with no direct intellectual link to this study's visibility-distribution argument.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Iris2026-pg.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-cross-national-evidence-of/id1866587707?i=1000744834590)
