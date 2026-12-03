---
title: "Best practices for source-based research on misinformation and news trustworthiness using NewsGuard"
aliases: ["Best practices for source-based research on misinformation and news trustworthiness using NewsGuard"]
authors: ["Jula Lühring", "Hannah Metzler", "Ruggero Lazzaroni", "Apeksha Shetty", "Jana Lasser"]
year: 2025
doi: 10.51685/jqd.2025.003
bibtex_key: Luhring2025-od
topics: [information-disorder, computational-methods-for-social-media-research]
citation_count: 7
open_access: false
source_url: https://doi.org/10.51685/jqd.2025.003
podcast_url: 
pdf_available: true
discovery_date: 2025-01-15T00:00:00Z
---

# Best practices for source-based research on misinformation and news trustworthiness using NewsGuard

> Lühring, J., Metzler, H., Lazzaroni, R., Shetty, A., & Lasser, J. (2025). Best practices for source-based research on misinformation and news trustworthiness using NewsGuard. *Journal of Quantitative Description: Digital Media*, *5*. https://doi.org/10.51685/jqd.2025.003
>
> [View paper](https://doi.org/10.51685/jqd.2025.003)

## Summary

This paper is a methodological audit of NewsGuard, a widely licensed database of source-level news trustworthiness ratings compiled by professional journalists and editors who score domains from 0 to 100 against nine journalistic quality criteria. The authors examine how the database has evolved since its 2019 launch, focusing on the temporal stability of ratings, cross-country completeness, and the usefulness of NewsGuard's political-orientation and topic labels. Their central practical argument is that the continuous NewsGuard score is relatively stable and reliable for well-established countries, but that collapsing it into a binary trustworthy/untrustworthy label at the 60-point cutoff can substantially distort research conclusions. They situate the work within the broader methodological debate over source-based versus content-based measures of misinformation and use media systems theory to interpret cross-national differences.

## Key Contributions

- Provides a comprehensive empirical characterization of NewsGuard's content, temporal stability, and cross-country completeness over roughly five years (PDF p. 2).
- Offers concrete best-practice recommendations for source-based research, including a strong caution against binary trustworthiness labels (PDF p. 19).
- Demonstrates via reproduction of prior work how the choice of database version affects downstream results (PDF p. 16).
- Documents the usefulness of NewsGuard's political-orientation and topic labels as contextual assets beyond trustworthiness (PDF p. 2).
- Helps researchers weigh the costs of licensing NewsGuard against the strengths and limitations of source-based methods (PDF p. 6).

## Methods

The authors sampled database snapshots from the first hour of the 15th of each month over 2019–2024, noting that beginning-of-month snapshots showed irregular dips likely caused by errors (PDF p. 9). They reproduced analyses from Lasser et al. (2022) on news-sharing by US, UK, and German politicians using different database versions to gauge how results vary with the instrument (PDF p. 16). They developed two quantitative stability criteria—based on month-to-month changes in average trustworthiness and in source count within six-month intervals—to date when each country reached stable coverage (PDF p. 23). Coverage was cross-checked against domains shared on social media and against other expert lists, including GOND for Germany and Lin et al.'s (2023) comparison for the US (PDF p. 24). They also manually annotated the political orientation of all German-speaking sources ever covered and compared these to NewsGuard and MediaBiasFactCheck labels (PDF p. 28).

## Findings

- NewsGuard grew from 2,375 to 12,288 entries over five years, adding about 137 domains per month while rarely removing sources (8,906 added vs. 685 removed) (PDF p. 9).
- NewsGuard is not a blacklist: close to 60% of rated sources score above 60 (PDF p. 10).
- Ratings are effectively checked about annually; when an entry is updated, the score changes in only roughly 20% of cases, so individual ratings are quite stable (PDF p. 13).
- The decline in average trustworthiness (from 71.8 in 2019 to 63.6 in 2024) is driven by adding untrustworthy sources—notably over 1,000 largely US sources in September 2020—rather than by existing sources degrading (PDF p. 13).
- For continuous US scores, database versions from 2020–2024 barely change conclusions, whereas binary labels produce large shifts driven by a few major sites (e.g., breitbart.com, thefederalist.com, msnbc.com, and later foxnews.com) crossing the 60-point threshold (PDF p. 18).
- US sources fail journalistic criteria most often, with 56.4% failing to gather and present information responsibly and 30% failing the heavily weighted false-content criterion (PDF p. 22).
- Coverage of the US, Italy, France, Germany, and Canada has been stable since 2022; the UK never fully stabilizes due to volatile source counts, though its trustworthiness averages are stable after early 2022 (PDF p. 23).
- Political-orientation labels exist for only 33.4% of sources, concentrated in the US; right-leaning sources average much lower trustworthiness (26.4) than left-leaning ones (60.6) (PDF p. 25).
- Manual validation of German sources showed 83% agreement with NewsGuard labels, with disagreements mostly where annotators judged sources neutral (PDF p. 28).
- Topic labels are near-comprehensive (only 2.9% lack them); 79% of untrustworthy sources publish political news and many cover local and health topics, so fringe conspiracy content is a small share of what untrustworthy sources produce (PDF p. 30).

## Limitations

- Scarcity of comparable datasets limits analysis, especially outside the US, UK, and Germany (PDF p. 35).
- Absence of data on non-Western countries, including the Global South, is a substantial gap (PDF p. 35).
- The authors can evaluate only internal and temporal stability, not potential selection biases or global reliability and validity (PDF p. 35).
- Findings are specific to online misinformation, since NewsGuard selects sources using web-traffic data and may not reflect offline or cross-platform consumption (PDF p. 36).
- The skewed distribution of political-orientation labels prevents inferring whether country and political differences reflect real media landscapes or sampling strategies (PDF p. 30).

## Connections

This paper is a methodological anchor for the many studies that operationalize misinformation through source-level trustworthiness lists; its caution against binary labels and its documentation of NewsGuard's stability bear directly on work relying on such instruments, including [[Humprecht2025-ml]] and [[Cazzamatta2026-lo]] on comparative news reliability and fact-checking. Its engagement with asymmetric right-wing susceptibility and alternative counter-publics connects to [[Frischlich2025-vn]] and to debates over whether misinformation effects are overstated represented by [[Bak-Coleman2025-pm]] and [[Budak2024-ef]]. Within computational-methods discussions of measurement choices, it complements work probing how source and platform sampling shape conclusions, such as [[Gonzalez-Bailon2024-rq]].
