---
type: structure
slug: llm-computational-methods
topic: "LLMs and Computational Methods"
---

# LLMs and Computational Methods

## The thread

The papers here ask one question at successive levels: when can a computational procedure stand in for a human reading of political discourse, and how would we know? Large language models have widened what can be measured. The argument has accordingly moved from whether they work to what exactly they are measuring, under which conditions, and at whose cost.

## The ground conditions: access and restraint

[[Freelon2018-ao]] announced a "post-API age" in which methods tied to a platform could vanish overnight, and recommended scraping skills alongside an awareness of their legal and ethical risks. [[Yang2026-tq]] shows social-media research growing sharply and then declining in 2022–2024, still concentrated on Twitter/X and Facebook. The authors read the decline as a likely effect of access restrictions. [[Balluff2026-if]] adds a second dependency: having lost control over data, researchers risk ceding control over instruments too, through proprietary models that change or retire without notice. Their rule is to use the least resource-intensive method that can handle the task, preferably an open one. Much of what follows can be read as testing that rule.

## The model as measuring instrument

[[Tan2024-vl]] maps the general programme of LLM annotation, assessment and reuse, including hallucination and model collapse. In political text the results are often strong. [[Le-Mens2025-qz]] positions texts by asking for scores and averaging them, reaching correlations above .90 with expert, crowd and roll-call benchmarks. [[DiGiuseppe2025-es]] scales open-ended survey answers and finds that pairwise comparisons with a Bradley–Terry model agree better across models than 0–10 ratings, while also yielding uncertainty estimates. The two suggest that how a model is queried is part of the measurement design.

[[Lee2026-je]] pushes from texts to persons, inferring partisanship even from non-political talk. Confidence-weighted aggregation turns modest text-level accuracy into much better user-level prediction, which makes the method both a research tool and a privacy threat. [[Larsson2026-ro]] puts zero-shot classification to work with human validation, finding rising negativity in a decade of Norwegian Progress Party posts. [[Kristensen2025-ni]] uses LLM comparisons of posts sharing a URL to locate affective and factual-belief polarization mainly on alternative platforms, though no significant polarization was the most common outcome.

The case for adaptation is more mixed. [[Meher2025-qb]] shows that a quantized fine-tuned Llama greatly improves on its base model for conflict-event coding on modest hardware. [[Farjam2026-zg]] gets acceptable reliability for most concepts from a local open model with no fine-tuning, using a multi-agent workflow in English and German. [[Bailard2024-pj]] is a reminder that a fine-tuned supervised classifier remains a powerful instrument: it links Proud Boys' grievance and motivational framing to offline violence. [[Lai2024-to]] likewise combines correspondence analysis of Reddit links with BERT to estimate the ideology of individual YouTube videos.

## Validation: agreement is not enough

[[Brown2025-jk]] finds that demographic bias in LLM annotation is small and dataset-specific, while disagreement among human annotators is much the strongest predictor of model–human divergence. Hard items are hard for everyone, and a single gold label hides this. [[Paci2025-ag]] identifies a sharper limit: implicatures and presuppositions in Italian political speech remain poorly understood, although chain-of-thought helps somewhat. That matters because manipulation often lives in what is left unsaid.

[[Gomez-Zara2026-as]] treats divergence as information. Disagreements over what counts as a "morality" frame expose assumptions buried in the codebook, so the model serves as an interlocutor and the researcher keeps authority. [[Ober2026-vd]] reaches a compatible position for interview data, joining topic modelling, LLM labelling and human codes. [[Marino2024-2fbc690f]] argues that each LLM step in a pipeline needs its own validation, by expert coders rather than crowdworkers.

[[Hinck2026-yj]] turns the problem back on human data. Respondents frequently read standard survey questions in ways researchers did not intend, and LLM-run cognitive debriefing can detect and help repair this. Read alongside the codebook work, it suggests that validity fails first at the definition of the construct, whoever does the answering.

## Representing discourse: embeddings, clusters, narratives

[[Giglietto2024-cbeb3f70]] finds that OpenAI embeddings cluster Italian political news more coherently than UmBERTo, but also that high HDBSCAN scores can come from discarding most points as noise. [[Sarmiento2025-as]] similarly warns that coherence alone misleads, and identifies frames as salient multi-word expressions across communities. [[Fan2025-ut]] shows why geometric proximity needs scrutiny: embeddings encode source and language, and linear erasure of these confounders markedly improves clustering and retrieval. This implies that comparisons of embedding models may partly reflect which nuisance signals each one carries.

A related line seeks units richer than topics. [[Waight2025-al]] measures whether texts make the same claims about the same events, combining SBERT candidate retrieval with LLM judgement, and finds overlap with Russian state media that exact text reuse misses entirely. [[Elfes2026-jb]] uses actantial roles to show that YouTube comments converge on the surface while partisan narrative motifs persist underneath. [[Altoe2026-wu]] makes the evolving narrative cluster the unit of early fact-checking triage. [[Bruns2025-fz]] extends the embedding logic from content to conduct, mapping similarity of practices where a conventional network graph yields only a "furball".

## Beyond text, beyond snapshots

Images are increasingly tractable. [[Arminio2025-tw]] converts them into connotative descriptions before clustering, gaining interpretability at a small denotative cost. [[Achmann-Denkler2026-lx]] finds GPT-4o better than specialised vision tools at identifying and counting people in campaign imagery. [[Arora2025-tx]] shows that text and images frame news differently, though modest agreement on image labels counsels caution.

Time is the other neglected dimension. [[Fan2026-af]] compares ways of analysing donated user sequences and finds no single method sufficient. [[Marino2026-he]] shows that affective engagement in pro-Bolsonaro networks is unstable and event-sensitive, contrary to the image of a fixed echo chamber. [[Zeng2026-mw]] proposes detecting coordinated inauthentic behaviour through misalignment between how narratives and network structures evolve.

## From instrument to actor

LLMs also intervene in the phenomena and the research process. [[DeVerna2025-dl]] finds that reasoning and web search do little for political fact-checking compared with curated context. That context was built from PolitiFact's own articles, so the gains presuppose that the checking has already been done. [[Altoe2026-wu]] finds a distilled classifier beating a frontier model on check-worthiness, supporting the case for proportionate tools. [[Szabo2026-rd]] uses dialogue to inoculate against misinformation. [[Alizadeh2026-es]] shows coding agents reproducing many published findings, yet confirmatory prompting pushes them to manufacture agreement. [[Hillygus2026-rd]] takes seriously the risk that synthetic respondents pose to surveys, and [[Balluff2026-if]] argues they cannot replace empirical observation.

## Open tensions

- **Convenience versus control:** proprietary models often perform well, but local and open alternatives protect replication.
- **Benchmarks versus meaning:** strong scaling correlations coexist with weak pragmatic understanding.
- **Automation versus theory:** the most persuasive workflows use model disagreement to sharpen constructs.
- **Generalisation:** validation is local to a task, language and dataset, and the collection offers no shared standard for when that local evidence is enough.
