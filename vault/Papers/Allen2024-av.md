---
title: "Quantifying the impact of misinformation and vaccine-skeptical content on Facebook"
aliases: ["Quantifying the impact of misinformation and vaccine-skeptical content on Facebook"]
authors: ["Jennifer Allen", "Duncan J. Watts", "David G. Rand"]
year: 2024
doi: 10.1126/science.adk3451
bibtex_key: Allen2024-av
topics: [misinformation-exposure-recalibration, health-disinformation]
citation_count: 149
open_access: false
source_url: https://doi.org/10.1126/science.adk3451
podcast_url: 
pdf_available: true
discovery_date: 2026-09-26T08:39:39.445514Z
---

# Quantifying the impact of misinformation and vaccine-skeptical content on Facebook

> Allen, J., Watts, D. J., & Rand, D. G. (2024). Quantifying the impact of misinformation and vaccine-skeptical content on Facebook. *Science*, *384*, eadk3451. https://doi.org/10.1126/science.adk3451
>
> [View paper](https://doi.org/10.1126/science.adk3451)

## Summary

This paper asks whether COVID-19 vaccine misinformation on Facebook had both the reach and the persuasive force needed to meaningfully depress US vaccination. The authors treat impact as the product of exposure and persuasive influence. They combine survey experiments, crowdsourcing and machine learning to estimate the effect of 13,206 vaccine-related URLs on the vaccination intentions of roughly 233 million US Facebook users. Content flagged by fact-checkers was more persuasive per view, but few people saw it. Unflagged "vaccine-skeptical" content, often factually accurate but misleading and frequently from mainstream outlets, had an estimated 46-fold larger negative effect. The paper thus challenges the "infodemic" assumption that viral falsehoods were the main online driver of vaccine refusal, and argues that veracity alone is a poor guide to harm.

## Key Contributions

- **A framework for societal impact:** content matters in aggregate only if people see it *and* it changes what they intend or do.
- **Causal estimates at platform scale:** experimental treatment effects are combined with Facebook view data, rather than inferring harm from correlations or proxies such as sharing.
- **A scalable crowd-plus-machine-learning pipeline:** effects measured on 130 items are generalized to thousands of real-world URLs using minimal platform data.
- **A reframing of the problem:** attention shifts from outright falsehoods to "gray-area" content that is accurate but misleading, including content from credible sources.
- **A policy-relevant tool:** the approach could continuously identify high-impact content that veracity-based moderation misses, and could extend to other outcomes and platforms.

## Methods

- **Survey experiments:** two randomized studies on Lucid (study 1: N = 8,603; study 2: N = 10,122) measured how 130 vaccine-related items changed a pre-post index of COVID-19 vaccination intentions.
    - Study 1 tested 40 items debunked by fact-checkers.
    - Study 2 tested 90 highly shared Facebook articles, both true and false, balanced by quality and topic.
- **Explaining persuasion:** crowd raters scored items on surprise, plausibility, partisan lean, familiarity, and harmfulness versus helpfulness to health. Random-effects meta-regressions related these features to treatment effects.
- **Measuring exposure:** Facebook's Social Science One URL Shares dataset supplied views for 13,206 vaccine-related URLs publicly shared more than 100 times in January–March 2021, during the initial US vaccine rollout.
- **Scaling up:** 177 crowd raters predicted items' persuasive effects, producing a "crowdsourced aggregate score." A COVID-Twitter-BERT model learned to predict this score for every URL, and the meta-regression converted predictions into estimated treatment effects.
- **Estimating impact:** each URL's predicted effect was multiplied by its views and normalized per US Facebook user, with parametric bootstrap confidence intervals and robustness checks.

## Findings

**Persuasive influence**

- A single exposure to vaccine misinformation lowered vaccination intentions by 1.5 percentage points (pp) on average (P = 0.00004). Effects ranged from a reduction of about 3 pp in the bottom decile of items to about zero in the top decile.
- Perceived harm to health was the only dimension that consistently predicted a negative effect, at about −0.69 pp per 1-point increase. Veracity was not significant once this was controlled.
- The crowdsourced score tracked observed treatment effects well (sampling-error-adjusted correlation 0.75; pseudo-R² = 0.34). The BERT model reached 97% AUC and 91% accuracy on a binary task identifying hesitancy-inducing content.

**Exposure**

- Flagged misinformation drew 8.7 million views, just 0.3% of the 2.7 billion views of vaccine-related URLs. Low-credibility domains accounted for 5.1%.
- One unflagged *Chicago Tribune* article, about a healthy doctor who died two weeks after vaccination, was seen by about 54.9 million people, over 20% of US Facebook users. Its story cluster drew more than six times the views of all flagged misinformation combined.

**Combined impact**

| | Flagged misinformation | Unflagged content |
|---|---|---|
| Median predicted effect per URL | −1.36 pp | −0.30 pp |
| Estimated impact per US Facebook user | −0.05 pp | −2.28 pp (vaccine-skeptical content) |

- Weighting by views reverses the per-item picture, and 98% of views of hesitancy-inducing content went to unflagged URLs.
- Low-credibility domains contributed only 9.3% of the total estimated decrease. Mainstream sources such as the *New York Post*, Fox News and local news drove the largest negative impact.
- The aggregate effect corresponds to roughly 3 million fewer vaccinated Americans. This figure is a model-based extrapolation that assumes effects on behavior are 60% the size of effects on intentions.
- Fact-check labels and domain downranking therefore target only a small fraction of the content that plausibly caused harm.

## Connections

The low reach of flagged content fits with work on the limited scale and concentration of fake news exposure, including [[Allen2020-nj]], [[Grinberg2019-ua]], [[Guess2019-ym]] and [[Guess2020-rr]], and with the broader reassessment of misinformation harms in [[Budak2024-ef]]. This paper complicates any purely reassuring reading of that literature by showing that substantial harm may come from misleading content outside the "fake news" category. Its use of crowd judgments also has a methodological relative in [[Allen2021-ai]], though here crowds predict persuasive effects rather than assess accuracy.
