---
type: structure
slug: generative-ai-manipulation
topic: "Generative AI and Manipulation"
---

# Generative AI and Manipulation

## The argument in brief

These papers put pressure on a simple story in which generative AI produces convincing fakes, people believe them, and elections turn. Controlled experiments show that AI can persuade, often with mostly accurate information. Field studies find AI-made content that is often mundane, visibly synthetic or aimed at something other than belief. The threat literature therefore looks increasingly to scale, coordination and the knowledge infrastructure itself. Countermeasures lag because no single object, whether fake, label or account, contains the whole problem.

## Persuasion works, and information is its engine

The experimental core starts with [[Costello2024-bg]]: short, tailored, evidence-based dialogues durably reduced conspiracy beliefs, including among committed believers. [[Kotz2026-lk]] extends this to climate, vaccination and inequality, with the largest movement among sceptics. [[Lin2025-xp]] carries it into electoral choice, where removing facts and evidence sharply weakened the effect and removing personalisation did not.

[[Hackenburg2025-dj]] supplies the mechanism and the warning. Information density drives persuasion, post-training and prompting matter more than scale or personalisation, and the levers that raise persuasiveness can lower accuracy. [[Hackenburg2026-ud]] shows that AI out-persuades debaters and canvassers, and that the advantage over coached debaters disappears when AI is held to human writing speed and message length. The decisive asymmetry appears to be throughput more than psychological cunning.

The papers do not show that persuasion requires falsehood. Costello's audited claims were overwhelmingly accurate, and Lin found that inaccuracy bought no extra persuasive power. Yet Lin also found more inaccurate claims from models advocating right-leaning candidates, and Hackenburg's optimised configurations sacrificed accuracy. The same capability can correct or mislead, depending on who sets its goal and how it is tuned.

That makes perceived goals and messengers important. [[DiGiuseppe2026-pu]] finds that telling users a model is biased against their party weakens its corrective effect and provokes more argument. [[Rauchfleisch2026-fa]] finds that an AI-identity label does essentially nothing, while disclosing persuasive intent roughly halves the effect. Persuasion measured with a seemingly neutral assistant may overstate what an openly interested one can achieve. It may also understate the risk from a covert one.

## From capability to the field: the missing deluge

[[Chauchard2026-mq]] is the sharpest check on forecasts. In Indian WhatsApp groups, AI images were about 1% of the total (a lower bound), mostly greetings, devotional imagery and patriotic art, and they travelled less far than other images. [[Beacken2026-zb]] likewise finds that political elites fit generative AI into existing propaganda repertoires, with cheapfakes and bots still attractive and local conditions deciding uptake. [[Hameleers2026-mc]] finds no general advantage for visual or AI-generated disinformation over text. Its clearest visual effect came from real video placed in a false context.

[[Perez-Curiel2026-ld]] partly agrees: AI content was only 2.8% of far-right parties' posts and reinforced familiar narratives about migration and leadership. It did, however, attract more engagement than other posts. This need not contradict Chauchard, since the platforms, actors and measures differ, and neither comparison isolates the effect of AI itself. Together they suggest that distribution and political organisation still matter at least as much as cheap production.

Reception is also social. [[Wack2026-bt]] shows that comments beneath a Kenyan deepfake change its political effect, and that partisanship conditions who accepts correction. [[Choi2026-bz]] finds that the difficulty of authenticating one item can lower confidence and, within the same modality, reduce belief in and sharing of later fake news. Whether this is healthy caution or a step towards indiscriminate doubt depends on what happens to belief in true news.

## Beyond deception: slop, attention and ideology

A second line argues that asking "was anyone fooled?" misses much of the action. [[Topinka2026-hb]] describes slopaganda as obviously fake but affectively real, a lure that works even through mockery or outrage. [[Crichton2026-kn]] shows commercial models removing explicit markers of hate while keeping its ideological cues legible to sympathisers, so safety filtering can launder content without neutralising it.

[[Tang2026-gu]] shows the production side in China, where creators test disposable videos against platform incentives and keep what earns. [[Giglietto2026-9b6a992d]] finds coordinated gambling networks using synthetic imagery to intensify established appeals, alongside an enormous rise in posting after ChatGPT's launch. The timing alone cannot attribute that rise to generative AI, and the reported volume statistics merit checking against the original before reuse. [[So2026-up]] gives this strand a general frame: the central loss is of reliable signals linking a text's or image's polish to effort, expertise and credibility. AI content need not be false to cause that loss.

## Swarms and the infrastructure of knowledge

[[Schroeder2026-im]] argues that agentic swarms could manufacture consensus, infiltrate communities and contaminate future training data. [[Orlando2025-ul]] offers simulated support: agents told only who their teammates were coordinated almost as strongly as agents that deliberated together. [[Luceri2025-tr]] detects real coordination on TikTok, including synthetic voices, but does not demonstrate autonomous swarms. [[Kunst2026-ka]] records experts expecting erosion of trust and of the information environment to be more likely than decisive vote swings. These are forecasts, and they should not be read as observations.

Influence can also sit upstream of any campaign. [[Waight2026-ts]] traces pro-government tendencies in model outputs to state-coordinated media in training data. [[Triedman2025-uy]] shows Grokipedia rewriting Wikipedia with more reliance on unreliable and blacklisted sources, especially on contested subjects. [[Dierickx2026-tw]] argues that generated claims are "emergent facts" that require external verification, and [[Emilio2026-ik]] widens the concern to synthetic realities in which content, identity and interaction are fabricated together, so that all digital evidence becomes easier to dismiss.

## Countermeasures and constructive uses

The remedies act at different points. Fact-checks reduced credibility across formats in Hameleers, and intent disclosure worked in Rauchfleisch. Both depend on someone being able to identify the falsehood or the hidden purpose, which covert operators will resist. So is sceptical that detection can carry the load. [[Schiffrin_undated-gi]], writing on financial fraud, moves responsibility from victims to platforms and banks. Schroeder favours provenance, monitoring and attacks on manipulation markets. Kunst's panel rated no countermeasure as both effective and feasible, mainly because of politics and incentives.

[[Goldberg2026-eb]] keeps the constructive possibility open: language models might support deliberation, bridge divides and help community moderators. The persuasion experiments make corrective dialogue plausible, but changing someone's belief is not the same as deliberating with them. Schroeder also doubts that "good swarms" can reliably offset malicious ones.

## Open questions, and what to teach

The largest gap lies between forced or recruited conversation and voluntary exposure in ordinary feeds. We need to know who enters persuasive dialogues, whether effects survive competing messages, and whether simulated coordination moves real communities. For teaching, the useful shift is from "can you spot the fake?" to four questions: who is trying to do what, how does it reach people, how do others frame it, and what sources shaped the system that answers?
