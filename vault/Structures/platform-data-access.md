---
type: structure
slug: platform-data-access
topic: "Platform Data Access"
---

# Platform Data Access

## The argument in brief

Access conditions are part of the measurement apparatus. Who may collect what, through which interface and under whose terms determines which phenomena become observable and how distorted they are when observed. The papers filed here move from mourning lost APIs, to testing what replaced them, to asking whether a legal right of access can deliver knowledge that is both valid and independent.

## From openness to permission

The starting point is Facebook's 2018 API closure. [[Freelon2018-ao]] drew a methodological lesson: platform-specific API skills are fragile, so researchers should learn to scrape and weigh the legal and ethical risks. [[Bruns2019-nr]] drew a political one: the "APIcalypse" used privacy to frustrate critical scholarship, and partnerships such as Social Science One were no adequate substitute. Later histories largely bear out the precarity while complicating any simple story of decline. [[Freelon2024-sc]] periodizes the shifting access regimes, and [[Giglietto2026-855a54cb]] shows progress that is non-linear and easily reversed by a change of owner or strategy. [[Bastos2026-qs]] reconstructs what made Twitter exceptional, and argues that we have entered a post-*research*-API age, since APIs themselves still run the social web.

The loss now shows up in publication counts. [[Murtfeldt2025-wu]] finds Twitter-based studies falling 13% in 2024. [[Yang2026-tq]] finds social media research across leading social science journals plateauing and declining, and reads restrictions as the likely cause. It also shows how far convenience had shaped the field, with Twitter/X heavily over-represented relative to its public use. Old access did not produce a neutral picture either.

## The instruments bend what they measure

The strongest empirical thread audits the data itself. [[Allen2021-ai]] shows that the 100-public-share threshold in Meta's URL Shares dataset, more than its differential-privacy noise, inflates news consumption about twofold and fake news about fourfold against a representative web panel. [[Giglietto2022-b30e8b4e]] finds the same threshold causing a second problem: strikingly similar trends across 46 countries, most plausibly produced by changes in Feed ranking that altered which URLs crossed the line. One paper concerns levels and the other trajectories, and together they imply that neither can be taken at face value.

Official APIs have comparable faults. [[Rieder2025-ju]] finds YouTube's search endpoint "forgetful by design", with retrievability decaying sharply after publication and identical queries returning different sets. [[Entrena-Serrano2025-gw]] finds that TikTok's Research API fails to return about one in eight donated videos, without informative explanation. [[Schulte2026-df]] shows how caps and algorithmically filtered results constrain a two-platform election study. These findings matter for audits such as [[Jurg2025-ur]], which combines browser scraping with an API sample to examine YouTube's handling of authoritative and removed content, and itself concludes that available access is insufficient. Metrics are also choices: [[Rogers2026-zz]] argues that Meta's preference for reach over engagement makes the success of right-wing borderline content harder to see.

Leaving the API does not remove measurement error. [[Ulloa2024-jm]] shows that at least a third of news content people saw cannot be recovered by static scraping afterwards, chiefly because of paywalls and logins, and that the errors vary by news category. This study concerns news sites, not platform interfaces, but it qualifies the hope that scraping offers a ground truth. It remains a necessary *check*: comparison with scraped or donated data is how several API failures were found.

## Workarounds and what they reveal

[[Cullen2026-cb]] gives this practice a theory. CrowdTangle users optimized, extended and verified its data, exercising real but reactive agency that also entrenched the API as the centre of their methods. [[Yang2025-iv]] illustrates what that infrastructure made possible, detecting coordinated link sharing through timing and repetition across millions of CrowdTangle posts.

Other work builds around permission. [[Inacio-da-Silva2026-zf]] used a volunteer browser extension to find political ads missing from Meta's Ad Library. [[Zheng2026-bi]] draws random samples of YouTube and TikTok to supply the denominators that search-based collection cannot. [[Allen2025-ot]] highlights browser-based reranking as a way to run feed experiments without platform cooperation. [[Rodriguez_Farres2025-sg]] exploits Bluesky's openness for real-time detection of coordinated reposting, using the invitation-only period as an organic baseline, an assumption on which its inferences depend. [[Schulte2026-df]] argues that such efforts should become shared, documented infrastructure instead of one-off pipelines.

## A legal right, and the struggle over its meaning

The Digital Services Act changes the terms. [[Ohme2026-nv]] presents Article 40 as the first legal right to research access, with distinct routes for public and non-public data. [[Philipp2026-tl]] calls this a regulated access age for election research while noting that platforms retain substantial control. [[de-Vreese2026-zx]] reads resistance as evidence that regulation is finally biting and urges persistence. [[Pierri2026-ib]] is more guarded, stressing delay, legal asymmetry, a funding trap and the unresolved status of large language models.

Two papers locate the contest in definitions. [[Annabell2026-ev]] shows that "data" is left undefined, allowing platforms to narrow it to predefined, quantified datasets. [[Peters2026-mo]] shows that data quality was nearly absent from official drafts until academics and NGOs pushed it partly into the Delegated Regulation, while Meta turned the argument around, claiming poor quality made access futile. A right to access is therefore not yet a right to fit-for-purpose evidence.

The delivery environment matters too. [[Bruns2026-pn]] argues that clean rooms privilege coders and quantitative designs, hinder qualitative and cross-platform work, and impede longitudinal study. [[Giglietto2025-1765bb4f]] offers a partial counterpoint: using the Meta Content Library, it detects a large, undisclosed-in-compliance-reports reduction in Italian politicians' reach, starting well before Meta's announced global rollout. The two are compatible. A constrained instrument can support consequential findings while ruling out many others. [[Giglietto2025-ed60bc90]] surveys this tool landscape, though the summary available here rests only on its title and metadata.

## Independence

Access also shapes who asks the questions. [[Bak-Coleman2025-pm]] sets out how control of data and funding lets industry steer evidence, and [[Bak-Coleman2026-mk]] quantifies it: about half of high-profile social media papers have disclosable ties, mostly undisclosed, with tied work skewed toward user behaviour and away from platform dynamics. [[Heiss2026-qv]] argues that preregistration cannot neutralize influence over data and framing. [[Matias2026-xi]] calls for a new deal built on public funding, mandated access and criteria for judging partnerships.

The Meta 2020 election studies are the test case. [[Munger2025-cz]] adds a different objection: even well-crafted collaborations yield estimates that age faster than they can be replicated, so platforms should be regulated proactively. [[Allen2025-ot]] is more optimistic about experiments, provided they can be run independently and repeatedly. Independence solves the conflict of interest, but not by itself the problem of temporal validity.

## What remains out of view

Access is unequal. [[Lukito2026-nb]] names the barriers of price, proficiency and permission, and finds that tools for studying what people consume are far scarcer than tools for studying what is posted. [[Falkenberg2026-ka]] shows why this matters for polarization research, where US-centred evidence travels poorly. [[Tonneau2025-bv]] uses DSA transparency data to expose uneven moderation staffing across languages, and also shows that missing content volumes limit independent assessment.

Finally, [[Bechmann2026-dr]] argues that even full Article 40 access cannot reveal motivations, offline consequences or infrastructural power, and that narrow causal-effect designs miss collective dynamics. [[Matias2025-px]], writing about AI evaluation, suggests a complementary remedy: affected publics can improve what is measured and how it is interpreted.

The open question running through this topic is therefore larger than whether researchers get data. It is whether they can **verify** what they get, **choose** what to ask, and **state** what their instruments cannot see. Empirical work filed elsewhere in the Zettelkasten should be read with those three conditions in mind.
