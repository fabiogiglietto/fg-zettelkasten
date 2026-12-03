---
title: "Beyond time delays: How web scraping distorts measures of online news consumption"
aliases: ["Beyond time delays: How web scraping distorts measures of online news consumption"]
authors: ["Roberto Ulloa", "Frank Mangold", "Felix Schmidt", "Judith Gilsbach", "Sebastian Stier"]
year: 2024
doi: 
bibtex_key: Ulloa2024-jm
topics: [computational-methods-for-social-media-research, social-media-platform-dynamics]
citation_count: 0
open_access: true
source_url: http://arxiv.org/abs/2412.00479v1
podcast_url: 
pdf_available: true
discovery_date: 2024-11-15T00:00:00Z
---

# Beyond time delays: How web scraping distorts measures of online news consumption

> Ulloa, R., Mangold, F., Schmidt, F., Gilsbach, J., & Stier, S. (2024). Beyond time delays: How web scraping distorts measures of online news consumption. *arXiv [cs.CY]*.
>
> [View paper](http://arxiv.org/abs/2412.00479v1)

## Summary

This methodological study quantifies how web scraping distorts content-based measures of online news consumption. The authors distinguish **in-situ** collection (content captured directly in the user's browser environment via an extension) from **ex-situ** collection (content scraped from the same URLs on a researcher's server), and use the former as a high-fidelity benchmark against which to measure the error introduced by the latter. Drawing on web-tracking data from German panelists, they show that a large share of actually-viewed news content cannot be recovered through static scraping, and—contrary to the field's focus on temporal decay—that the *collection environment itself* (above all paywalls and login pages) is the dominant source of distortion, dwarfing the effect of time delays (PDF p. 1). Crucially, these errors are systematic and non-uniform across news categories, threatening the validity of content-based measurement in existing literature (PDF p. 3).

## Key Contributions

- Conceptualizes and empirically quantifies the biases web scraping introduces into web-tracking research on news-content exposure, moving beyond prior time-delay-focused work such as Dahlke et al. (2023).
- Establishes the ex-situ collection environment—not time delay—as the dominant source of distortion, providing lower-bound estimates (~33.8% for low-intensity, ~46.6% for intensive scraping) (PDF p. 1, p. 20).
- Demonstrates that scraping errors are systematic and non-uniform across domain-, URL-, and content-based news categorizations (PDF p. 16).
- Identifies pages requiring user interaction (paywalls, logins) as the primary mechanism of distortion and proposes concrete bias-mitigation and error-correction strategies (PDF p. 19).
- Provides a methodological benchmark using in-situ data to evaluate ex-situ scraping, laying groundwork for future error-correction frameworks (PDF p. 2).

## Methods

Participants (recruited via GESIS panel, Meta ads, and the ALLBUS survey) installed a desktop Chrome/Firefox/Edge browser extension that captured the domain, full URL, HTML content, and timestamps of every visit in-situ, serving as the benchmark (PDF p. 7). Each visited URL was randomly assigned to one of two Python scraping libraries—**trafilatura** or **requests**—to collect content ex-situ from a dedicated server, with randomization used to avoid duplicate traffic and server blocking (PDF p. 8). A post-hoc experiment re-scraped the last 30 days of wave 2 at delays of 30, 60, and 90 days, computed exactly from each visit's timestamp (PDF p. 9). News articles were identified via URL-structure heuristics (SEO leaf-page patterns plus keyword filters) and validated against a manually annotated stratified sample (F1 ≈ .937) (PDF p. 10). News was categorized three ways: by domain type (Stier et al. 2020), by URL-path keywords, and by an ML classifier trained on party press releases (Erfort et al. 2023) (PDF p. 11). Discrepancy was operationalized as the **normalized Levenshtein distance** across cleaned text, raw text, and full HTML, with linear regression, ANOVA, estimated marginal means (Tukey HSD), Pearson correlations, and chi-square tests used for analysis (PDF p. 12). Across two waves, 34,108 visits to news articles from 412 participants were analyzed (PDF p. 8).

## Findings

- All three content representations showed substantial non-zero discrepancies, rising from cleaned text (M = 40.1%) to raw text (M = 49.9%) to HTML (M = 71.8%) (PDF p. 13).
- Discrepancies differed significantly between recruitment waves (wave 1 M = 33.8% < wave 2 M = 45.4%), attributed partly to cumulative scraping pressure and carry-over effects (PDF p. 14).
- Delaying scraping increased discrepancy, but the effect was concentrated in the first 30 days and non-linear: 0/30/60/90-day means were 46.6%, 52.1%, 52.9%, 53.1%, a total of 6.5 percentage points over 90 days, of which 5.5 points occurred in the first 30 days (PDF p. 15).
- Discrepancies were non-uniformly distributed across domain-, URL-, and content-based categorizations; legacy press and tabloids were more affected, while commercial broadcasters and hyperpartisan outlets (with ad- or agenda-driven open access) were least affected (PDF p. 16, p. 20).
- The trafilatura scraper was blocked by a major domain (spiegel.de) between waves, illustrating a concrete mechanism by which scraping deteriorates as requests accumulate (PDF p. 14).
- Inspection of the most misclassified articles revealed that 84% were pages requiring user interaction (73% paywalls/logins), inflating commercial and technical categories through vocabulary like "subscription," "username," and "password" (PDF p. 19).
- The only successful de-biasing strategy was removing the biased Domestic Commerce, Technology, and Non-thematic categories, which aligned the in-situ and ex-situ distributions; raising classifier thresholds or dropping problematic domains did not work (PDF p. 19).

## Limitations

- The sample is restricted to Germany, so the specific distributions are not generalizable to other news environments (PDF p. 22).
- The sample is non-representative, desktop-only, and ran concurrently with an incentive experiment that may have shaped activity patterns (PDF p. 22).
- URL-path classification depends on variable internal categorization by news outlets, affecting reliability (PDF p. 23).
- The ML classifier was trained on political party press releases, which do not perfectly match the topical range of news articles (PDF p. 23).
- Scraping relied on only two libraries and was static, unable to capture dynamically loaded content—though the authors argue this is appropriate for mostly-static news articles (PDF p. 23).

## Connections

This paper sits within the computational communication literature on web-tracking and behavioral data as alternatives to survey self-reports of media exposure, extending prior scraping-error work (notably Dahlke et al. 2023 and Scharkow & Bachl 2017) by isolating the collection environment rather than time delay as the dominant bias. Its central concern—how data-access and platform-side restrictions distort measurement of online information consumption—resonates with critical treatments of platform data access and research infrastructure such as [[Freelon2018-ao]] and [[Davis2024-... ]] is not in scope; of the provided keys the measurement/validity line connects to work on online news exposure and selective-exposure measurement like [[Guess2023-ur]] and [[Gonzalez-Bailon2023-uy]]. None of the other listed topic papers engage directly with the in-situ versus ex-situ scraping distinction, so the methodological contribution here is largely distinct.
