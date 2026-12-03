---
title: "Online Discourse is Falsely Polarized by Self-Selection"
aliases: ["Online Discourse is Falsely Polarized by Self-Selection"]
authors: ["Will Schulz", "Claire Elizabeth Robertson", "Hallgeir Sjåstad", "Ashwini Ashokkumar", "Lisa Oswald", "JungHwan Yang", "Simon Munzert", "Jay Joseph Van Bavel", "Andrew Markus Guess"]
year: 2026
doi: 10.31234/osf.io/7z69m_v1
bibtex_key: Schulz2026-ts
topics: [misinformation-exposure-recalibration, political-polarization-and-partisanship]
citation_count: 0
open_access: false
source_url: https://doi.org/10.31234/osf.io/7z69m_v1
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Schulz2026-ts.mp3
pdf_available: true
discovery_date: 2026-08-25T06:24:33.066623Z
---

# Online Discourse is Falsely Polarized by Self-Selection

> Schulz, W., Robertson, C. E., Sjåstad, H., Ashokkumar, A., Oswald, L., Yang, J., Munzert, S., Bavel, J. J. V., & Guess, A. M. (2026). Online Discourse is Falsely Polarized by Self-Selection. https://doi.org/10.31234/osf.io/7z69m_v1
>
> [View paper](https://doi.org/10.31234/osf.io/7z69m_v1)

## Summary

This paper quantifies "false polarization" on social media — the impression that political opinions are more extreme and polarized than they actually are — and argues that this distortion arises chiefly from users' own selective posting rather than from platform algorithms. Combining linked survey and Twitter trace data (1.66 million tweets), three randomized experiments, and a 40-country survey (total N ≈ 49,000), the authors show that ideological extremists post far more than moderates, and that extreme attitudes are posted disproportionately even within individuals. They estimate that extreme opinions are overrepresented online by roughly 6–22% relative to their true prevalence in-sample, a distortion the authors benchmark as comparable in magnitude to documented partisan "perception gaps." The framing pushes back on early optimism that online platforms would democratize and civilize public discourse, reframing observed polarization as largely a supply-side artifact of self-selected expression. (PDF p. 2)

## Key Contributions

- Provides what the authors call the first quantitative estimates of the magnitude of false polarization produced by issue-level self-selection in online posting. (PDF p. 4)
- Triangulates the phenomenon across behavioral trace data, controlled experiments, and a global survey, spanning multiple validity types and populations. (PDF p. 4)
- Demonstrates global generalizability by replicating the extremity–posting link in all 40 countries studied, extending the finding beyond American politics. (PDF p. 14)
- Benchmarks the observed supply-side "visibility gap" against More in Common's independently documented partisan "perception gap" to establish substantive significance. (PDF p. 16)
- Positions selective posting — rather than platform algorithms — as a major driver of apparent online polarization, and calls for interventions toward more representative discourse. (PDF p. 2)

## Methods

The three studies share a near-identical core specification: regressing posting on linear and quadratic ideology terms, with the quadratic coefficient (β₂) capturing extremity-driven posting (PDF p. 5). **Study 1** linked a 7-wave YouGov panel to the Twitter trace data of 371 consenting users, classifying 1.66 million tweets for relevance to 19 survey issues using the CoPE policy-steerable small language model, then estimating doubly-robust regressions via Design-based Supervised Learning (DSL), which corrects machine-label error against a probability-sampled hand-labeled gold standard (PDF p. 5, p. 30). Tweet toxicity was scored with Google Jigsaw's Perspective API (PDF p. 10). **Study 2** ran three Prolific experiments (N = 1,107): respondents reported issue positions and posting intentions, wrote opinions they would and would not post, and fresh raters judged the resulting texts for hostility and willingness to converse (PDF p. 6, p. 32). **Study 3** surveyed 47,719 people across 40 countries, measuring self-placed left-right ideology and self-reported political posting frequency, re-running the quadratic specification per country (PDF p. 36).

## Findings

- A user's predicted issue-tweeting share was about 3.1× higher at full ideological extremity than at the ideological center, pooling across issues; per-issue folds among the most-posted issues ranged from 1.1× to 13.0×. (PDF p. 9)
- The most posted-about issues showed the most intense distortion. (PDF p. 10)
- Ideologically extreme users authored more toxic tweets, and this held after adjusting for political interest. (PDF p. 10, p. 53)
- In Study 2, moving from center to full extremity added about +26 percentage points to posting intention (a 2.5× relative increase) across all six issues. (PDF p. 13)
- Opinions users were most willing to post were perceived by independent readers as more hostile (β = 0.06) and less inviting of conversation (β = −0.04). (PDF p. 14)
- In Study 3 a significant extremity–posting association appeared in all 40 countries (a roughly 2.0× relative increase from center to extreme), surviving adjustment for political interest in 37 of 40. (PDF p. 14)
- The pooled DSL cross-issue model confirmed a positive, significant quadratic extremity effect even within users (Issue + User FE: +0.0047, p = 0.001). (PDF p. 98)
- The supply-side visibility gap from selective posting was generally consistent in direction and magnitude with More in Common's documented partisan perception gap. (PDF p. 18)

## Limitations

- The Study 1 Twitter sample is high quality but not nationally representative — skewing older, White, left-leaning and politically interested — so it cannot assess the aggregate representativeness of online discourse. (PDF p. 27)
- Study 1 DSL estimates are provisional, pending additional labeling rounds to improve statistical power. (PDF p. 31)
- Study 2 found weaker evidence of a visibility gap among Republicans, likely due to few strongly conservative Republicans in the sample. (PDF p. 18)
- The left-right ideology scale takes different practical meanings across countries, and highly educated participants were oversampled while African countries were underrepresented. (PDF p. 16, p. 36)
- The authors cannot say exactly how much of the public's perceived online polarization is attributable solely to self-selection. (PDF p. 20)
- The per-issue DSL one-sided test is anti-conservative (type-I inflation, mean α = 0.14), so non-significance — especially for low-prevalence issues — should be read as inconclusive rather than as evidence of absence. (PDF p. 100)

## Connections

This paper's reframing of online polarization as a self-selection artifact rather than an algorithmic one speaks directly to work on who speaks and who stays silent online, including [[Oswald2025-km]] on participation in online political discussion. Its core measurement innovation — combining a steerable small language model (CoPE) with doubly-robust DSL over survey-linked trace data — connects it methodologically to the broader literature on exposure and digital-trace measurement typified by [[Bakshy2015-rn]] and [[Guess2020-rr]]. Within the affective-polarization and misperception strand represented by [[Iyengar2019-jj]], it extends the "perception gap" logic to a documented supply-side visibility gap, while [[Tornberg2025-ir]] offers a complementary descriptive account of the persistence of extremist overposting across platform shifts.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Schulz2026-ts.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-the-silence-between-the-posts/id1866587707?i=1000796487052)
