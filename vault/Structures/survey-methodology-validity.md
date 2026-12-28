---
type: structure
slug: survey-methodology-validity
topic: "Survey Data Quality, Comprehension, and Recruitment"
---

# Survey Data Quality, Comprehension, and Recruitment

## The argument in brief

A survey estimate depends on a chain of links: the right people are reached, they answer attentively and in their own voice, they read the question as the researcher meant it, and their answers can be turned into a measure that tracks something real. The papers here each test or strain a different link. Read together, they suggest that data quality is not a single property. Improving one link does not secure the others, and can sometimes work against them.

## Who answers, and how well

[[Stagnaro2025-pz]] gives the clearest statement of the trade-off. Across nine opt-in sources, samples built with demographic quotas look more representative, including on non-demographic measures, but show lower response validity, partly because their respondents more often use mobile phones. Two easy attention checks early in a study raise validity without much cost to representativeness. Filtering leaves representativeness largely unchanged, which suggests that a sample's deviations reflect who is in it more than how carefully they answer. The choice of source therefore depends on the inferential goal. Post-stratification weights can recover experimental main effects from less representative samples, but not reliably the heterogeneous effects.

[[Iannelli2018-ebd918b7]] approaches recruitment from the other end, asking whether Facebook ads can find a niche population that panels may miss, here Italians sympathetic to conspiracy theories. On efficiency the answer is encouraging: 1,069 valid respondents at €0.46 each, with Pixel tracking and URL parameters helping to measure conversion and exclude duplicates and shared links. On effectiveness it is much weaker. Conspiracy belief did not differ significantly from a general-population web survey, and the larger share endorsing no theory at all (68% versus 53%) is hard to interpret given the transformation needed to compare the two. A cheap, well-controlled recruitment pipeline does not show that platform "interest" labels identify the attitudes a researcher is after.

Both papers separate the mechanics of obtaining responses from the question of whom those responses represent. Their settings differ (US opt-in vendors and Italian ad targeting), so the results should not be pooled into a single ranking of recruitment methods.

## Whether the question means what we think

[[Hinck2026-yj]] moves the problem from the respondent pool to the instrument. Its automated cognitive debriefing shows that familiar items on military confidence, democracy and party identification carry several readings, that the mix of readings can differ by group (men and women on the military item), and that rewording can shift substantive results considerably. Only 4 of 99 respondents read the party identification item as the psychological attachment originally intended.

This qualifies what screening can accomplish. The attention checks in [[Stagnaro2025-pz]] address whether people are reading; they do not establish that attentive readers share the researcher's interpretation. A highly "valid" and representative sample could still be answering a different question. One might also ask whether comprehension or comparability contributed to the inconclusive benchmark in [[Iannelli2018-ebd918b7]], though that study does not test this.

## Checking answers against something else

Two papers look for external leverage on what responses capture. [[Malhotra2026-vl]] links a panel survey to behavioural data on Facebook and finds that self-reports of unfriending carry real but imperfect information. Of those reporting that they had unfriended someone, 62% had done so, and reports of cross-cutting unfriending were less accurate (54%). This offers some reassurance against the view that such reports are purely expressive, while cautioning against treating them as behavioural records.

[[DiGiuseppe2025-es]] tackles open-ended answers, which preserve more of what respondents mean but are hard to scale. Having language models compare pairs of responses, then fitting a Bayesian Bradley-Terry model, yields scores that agree more across models than 0–10 ratings do, carry uncertainty estimates, and line up with human judgments and closed-ended knowledge measures. It complements [[Hinck2026-yj]]: one uses language models to probe how questions are understood, the other to measure what answers express.

## AI on both sides of the instrument

The same technology that offers these tools also threatens the data. [[Hillygus2026-rd]] argues that generative AI touches every stage of survey research and treats synthetic respondents as a genuine risk, while noting the field's record of adapting to new technology. [[DiGiuseppe2025-es]] supplies a small concrete warning: a hidden-instruction test found that 5 of 20 top respondents had used AI to answer. Open-ended sophistication can therefore no longer be assumed to be the respondent's own, and attention checks of the ordinary kind were not designed to establish authorship.

[[Gottfried2026-ww]] is mainly a substantive report on American use of and attitudes toward AI, not a methods study. It matters here as context: about half of US adults report using chatbots, so the tools that could assist responses are widely available. That figure does not tell us how often survey takers use them for that purpose. The report's broad attitude items about "AI" would also be natural candidates for the kind of interpretation testing that [[Hinck2026-yj]] proposes.

## Open questions

- Do the sample sources that score well on attention also show closer alignment between intended and actual interpretations?
- Do mobile use, quotas and recruitment channel change comprehension, or only response validity and composition?
- How well does automated debriefing or LLM scaling hold up when some respondents are themselves using AI?
- Can platform-recruited samples be validated against linked behaviour, joining the recruitment logic of [[Iannelli2018-ebd918b7]] to the verification logic of [[Malhotra2026-vl]]?
