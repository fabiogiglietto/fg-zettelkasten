---
title: "The diffusion and reach of (mis)information on Facebook during the U.s. 2020 election"
aliases: ["The diffusion and reach of (mis)information on Facebook during the U.s. 2020 election"]
authors: ["Sandra González-Bailón", "David Lazer", "Pablo Barberá", "William Godel", "Hunt Allcott", "Taylor Brown", "Adriana Crespo-Tenorio", "Deen Freelon", "Matthew Gentzkow", "Andrew Guess", "Shanto Iyengar", "Young Kim", "Neil Malhotra", "Devra Moehler", "Brendan Nyhan", "Jennifer Pan", "Carlos Rivera", "Jaime Settle", "Emily Thorson", "Rebekah Tromble", "Arjun Wilkins", "Magdalena Wojcieszak", "Chad Kiewiet de Jonge", "Annie Franco", "Winter Mason", "Natalie Stroud", "Joshua Tucker"]
year: 2024
doi: 10.15195/v11.a41
bibtex_key: Gonzalez-Bailon2024-rq
topics: [information-disorder, electoral-social-media-analysis]
citation_count: 16
open_access: false
source_url: https://doi.org/10.15195/v11.a41
podcast_url: 
pdf_available: true
discovery_date: 2024-12-15T00:00:00Z
---

# The diffusion and reach of (mis)information on Facebook during the U.s. 2020 election

> González-Bailón, S., Lazer, D., Barberá, P., Godel, W., Allcott, H., Brown, T., Crespo-Tenorio, A., Freelon, D., Gentzkow, M., Guess, A., Iyengar, S., Kim, Y., Malhotra, N., Moehler, D., Nyhan, B., Pan, J., Rivera, C., Settle, J., Thorson, E., Tromble, R., Wilkins, A., Wojcieszak, M., de Jonge, C. K., Franco, A., Mason, W., Stroud, N., & Tucker, J. (2024). The diffusion and reach of (mis)information on Facebook during the U.s. 2020 election. *Sociological Science*, *11*, 1124–1146. https://doi.org/10.15195/v11.a41
>
> [View paper](https://doi.org/10.15195/v11.a41)

## Summary

This paper offers an unusually comprehensive, platform-internal view of how (mis)information diffused on Facebook during the U.S. 2020 presidential election period (July 1, 2020 to February 1, 2021). Drawing on the diffusion trees of roughly 1.02 billion re-shared posts by U.S.-based adults, the authors — a Meta/academic collaboration — reconstruct the structure and reach of information spread and distinguish fact-checker-labeled misinformation from non-misinformation. Their central argument is that how misinformation spreads is not an intrinsic property of the content but a product of platform affordances and shifting content moderation regimes. They find misinformation spread more slowly, through narrow and deep peer-to-peer re-sharing chains sustained by a tiny minority of users, whereas non-misinformation spread mainly through one-to-many broadcasting via Pages. Crucially, periods of aggressive "break the glass" moderation coincided with sharp drops in the spread and reach of misinformation (PDF p. 1).

## Key Contributions

- First analysis to measure both diffusion structure *and* actual exposure (views) for the full set of posts — text, URLs, images, and videos — on a major platform, rather than inferring diffusion from retweet-to-root matching as in prior Twitter work (PDF p. 4).
- Shows empirically that misinformation and non-misinformation follow distinct diffusion mechanisms tied to platform affordances rather than intrinsic content properties.
- Documents how shifting moderation regimes, including ad hoc "break the glass" measures, coincided with measurable changes in misinformation spread and reach during the election (PDF p. 1).
- Identifies an enforcement gap: because the "repeat offender" policy targeted Pages and Groups rather than users, a committed minority sustained peer-to-peer misinformation spread (PDF p. 1).
- Challenges prior Twitter-based findings (notably Vosoughi et al. 2018) by showing Facebook misinformation spread *more slowly* and received fewer views, though still reaching millions (PDF p. 18).

## Methods

The authors reconstructed diffusion as network trees, where an edge is created when a user clicks the re-share button on a prior post, and characterized trees by size, breadth, depth, and a structural virality index (PDF p. 7). The full dataset covered ~1.02 billion posts re-shared at least once; for privacy, tree-level data were only available for posts shared ≥100 times — the "large trees" subset of 12.1 million posts (1.2 percent), which accounted for 54.5 percent of all views (PDF p. 7). Misinformation was identified using third-party fact-checker ratings of "false" content, yielding ~114,000 misinformation trees (PDF p. 10). An alternative "untrustworthy source" operationalization approximated Meta's repeat-offender policy. Analysis used CCDFs, OLS regressions with daily fixed effects, size-matched comparisons, and Kolmogorov–Smirnov tests across four moderation intervention periods, defined via a publicly reconstructed timeline of Facebook's "break the glass" measures with cut points at October 9, December 10, and January 1 (PDF pp. 11, 15).

## Findings

- Virality was rare: most diffusion chains activated few users close to the source, with most trees having breadth under 100 and depth under 5 (PDF p. 11).
- Large trees declined substantially over the window — about 30 percent overall, 70 percent for political trees, and 90 percent for misinformation trees between July and December (PDF p. 11).
- Most misinformation was posted by users, not Pages or Groups: users initiated 89 percent of the ~114,000 "false"-rated trees, but only ~16,000 of these also received the "untrustworthy" label (PDF pp. 10–11).
- Even after matching on tree size, misinformation trees were on average deeper and more structurally viral, and grew more slowly than non-misinformation — contrary to prior claims (PDF p. 14).
- Page-posted content reached larger audiences: 24.4 percent of Page posts reached 100K views versus 8.2 percent of user trees, though rare user trees could outmatch Pages in the upper tail (PDF p. 15).
- Views of large misinformation trees declined to near zero by the week before the election, spiked the day after the election, and surged again as "break the glass" measures were rolled back in December (PDF p. 17).
- Roughly 1 percent of users generated most misinformation re-shares and views, giving a committed minority disproportionate influence; larger misinformation trees were generated by older, more conservative users (PDF pp. 14, 17).

## Limitations

- No access to the underlying social network, so spreaders cannot be located within it and Page/Group audience overlap cannot be analyzed.
- Only fact-checker-labeled misinformation could be identified, so prevalence is underestimated and findings may not generalize to unlabeled content or other periods.
- Content moderation and "break the glass" details could only be gathered from the public domain, limiting granularity.
- Diffusion trees capture re-sharing accurately but may misrepresent true causal pathways of influence.
- Observed patterns are an aggregate of following distributions, posting activity, algorithmic ranking, and moderation that cannot be causally disentangled; the analysis is descriptive, not causal.
- Findings reflect a particular moment in Facebook's evolution and may not be robust across platforms and time.

## Connections

This paper is a cornerstone empirical study of misinformation diffusion and belongs with the broader supersharer and exposure literature it builds on, including [[Grinberg2019-ua]], [[Guess2019-ym]], and [[Vosoughi2018-at]], whose Twitter-based virality findings it directly challenges; its structural-virality framing also draws on [[Allcott2017-yz]] and [[Lazer2018-mm]]. Within these topics it connects to other large-platform election and moderation studies such as [[Eady2023-xg]], [[Allcott2025-jb]], and [[Guess2020-rr]], and complements platform-governance and content-moderation work like [[Bak-Coleman2025-pm]] and [[Starbird2025-jj]].
