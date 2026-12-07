---
title: "Quantifying the impact of misinformation and vaccine-skeptical content on Facebook"
aliases: ["Quantifying the impact of misinformation and vaccine-skeptical content on Facebook"]
authors: ["Jennifer Nancy Lee Allen", "Duncan J. Watts", "David Gertler Rand"]
year: 2024
doi: 10.1126/science.adk3451
bibtex_key: Allen2024-av
topics: [misinformation-exposure-recalibration, health-misinformation-networks]
citation_count: 264
open_access: true
source_url: https://doi.org/10.1126/science.adk3451
podcast_url: 
pdf_available: true
discovery_date: 2026-09-26T08:39:39.445514Z
---

# Quantifying the impact of misinformation and vaccine-skeptical content on Facebook

> Allen, J. N. L., Watts, D. J., & Rand, D. G. (2024). Quantifying the impact of misinformation and vaccine-skeptical content on Facebook. *Science*, *384*, eadk3451. https://doi.org/10.1126/science.adk3451
>
> [View paper](https://doi.org/10.1126/science.adk3451)

## Summary

This paper confronts the "infodemic" narrative that viral falsehoods drove COVID-19 vaccine refusal by decomposing the societal impact of online content into two necessary conditions: **exposure** (people must see it) and **persuasive influence** (it must change behavior when seen). Combining randomized survey experiments, crowdsourcing, and machine learning, the authors estimate the causal effect of more than 13,000 vaccine-related URLs on the vaccination intentions of roughly 233 million US Facebook users during the early 2021 rollout. Their central, counterintuitive finding is that although fact-check-flagged misinformation was more persuasive per view, its tiny reach meant that *unflagged but vaccine-skeptical content* — much of it factually accurate yet misleading, from mainstream outlets — had an estimated 46-fold greater aggregate impact on vaccine hesitancy. The result reframes the misinformation debate away from veracity and toward the much larger "gray area" of content that veracity-based moderation systematically misses.

## Key Contributions

- Introduces a scalable **exposure × persuasive-influence** framework for estimating the real-world societal impact of online content.
- Provides one of the first *causal, ecosystem-scale* estimates of misinformation's impact rather than relying on correlational proxies.
- Demonstrates a crowd-plus-machine-learning pipeline that generalizes experimental treatment effects to thousands of real-world URLs using minimal platform data.
- Reframes the misinformation debate to emphasize factually accurate but misleading content from credible mainstream sources.
- Offers continuously-applicable policy tools for identifying high-impact harmful content that veracity-focused interventions ignore.

## Methods

Two randomized online survey experiments on Lucid (total N = 18,725) measured the causal effect of 130 vaccine-related headlines/posts on a pre-post vaccination-intentions index — study 1 using 40 fact-checker-debunked items, study 2 using 90 highly shared, quality- and topic-balanced articles including both true and false content. Crowd raters labeled each headline on five dimensions (surprising, plausible, partisan lean, familiar, and harmful-vs-helpful to health), and random-effects meta-regressions linked these features to treatment effects. To scale up, the authors used Facebook's Social Science One URL Shares dataset to measure actual views for 13,206 vaccine-related URLs, built a crowdsourced aggregate persuasiveness score (177 raters), and trained a COVID-Twitter-BERT model to predict it for all URLs; predicted scores passed through the meta-regression yielded per-URL treatment effects. Societal impact was computed as the product of per-URL effect and view count, with bootstrap confidence intervals.

## Findings

- A single exposure to vaccine misinformation reduced vaccination intentions by **1.5 percentage points** on average (bottom-decile items ~3 pp; top-decile ~0).
- Only the **harmful-to-health** dimension consistently predicted negative effect (~−0.69 pp per point); veracity was non-significant once harm-to-health was controlled.
- Flagged misinformation received only **8.7 million views — 0.3%** of the 2.7 billion vaccine-related URL views; low-credibility domains accounted for 5.1%.
- A single unflagged *Chicago Tribune* article was seen by ~54.9 million people (>20% of US Facebook users); its story cluster drew over six times the views of all flagged misinformation combined.
- The crowdsourced score predicted observed effects well (adjusted r = 0.75); the BERT model reached 97% AUC on a hesitancy-inducing binary task.
- Vaccine-skeptical unflagged content lowered intentions by an estimated **−2.28 pp per user versus −0.05 pp** for flagged misinformation — a **46-fold difference**; 98% of hesitancy-inducing views were unflagged.
- Low-credibility domains drove only 9.3% of the total estimated decrease; mainstream outlets (New York Post, Fox News, local news) drove the largest impact.
- Aggregate effect ≈ 2.3 pp lower intentions per user, corresponding to roughly **3 million fewer vaccinated Americans**.

## Connections

This work extends the authors' prior bottom-up accounting of misinformation's limited reach relative to the broader information diet [[Allen2020-nj]] and their demonstration that crowds can scale fact-checking-style judgments [[Allen2021-ai]], here repurposing the crowd-plus-ML approach to persuasive impact rather than veracity. It sits alongside exposure-focused work showing that false content concentrates among small audiences [[Grinberg2019-ua]] and that "fake news" was a modest slice of consumption [[Guess2020-rr]], while its reframing toward misleading-but-true content complements inattention-based accounts of sharing [[Pennycook2021-jq]] and correlational claims that misinformation exposure tracks real outcomes [[Tsfati2020-uo]]; it contrasts sharply with diffusion studies attributing outsized spread to falsehood per se [[Vosoughi2018-at]].
