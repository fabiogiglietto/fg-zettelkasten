---
title: "Detecting coordinated inauthentic behavior via behavioral language modeling of narrative-structural co-evolution"
aliases: ["Detecting coordinated inauthentic behavior via behavioral language modeling of narrative-structural co-evolution"]
authors: ["Yuanyuan Zeng", "Dan Shao", "Yang Xu"]
year: 2026
doi: 10.1109/tcss.2026.3758239
bibtex_key: Zeng2026-mw
topics: [coordinated-inauthentic-behavior, computational-methods-and-tools]
citation_count: 0
open_access: false
source_url: https://doi.org/10.1109/tcss.2026.3758239
podcast_url: 
pdf_available: false
discovery_date: 2026-12-22T12:15:36.230605Z
---

# Detecting coordinated inauthentic behavior via behavioral language modeling of narrative-structural co-evolution

> Zeng, Y., Shao, D., & Xu, Y. (2026). Detecting coordinated inauthentic behavior via behavioral language modeling of narrative-structural co-evolution. *IEEE Transactions on Computational Social Systems*, *PP*, 1–15. https://doi.org/10.1109/tcss.2026.3758239
>
> [View paper](https://doi.org/10.1109/tcss.2026.3758239)

## Summary

This paper introduces **TempGT-LLM** (Temporal Graph-Text LLM), a behavioral language modeling framework for detecting coordinated inauthentic behavior (CIB) on social platforms. Its central argument is that coordinated campaigns betray themselves through an *unnatural, systematic misalignment* between how their narratives evolve and how their underlying network structures evolve over time. By treating this narrative-structural co-evolution as a temporal-dynamics-aware discriminative signal, the framework aims to overcome two chronic obstacles in CIB detection: the ability of coordinated actors to evade conventional detectors through diverse adversarial tactics, and the scarcity of reliable ground-truth labels for supervised training.

## Key Contributions

- Introduces the TempGT-LLM framework, which fuses temporal graph and text representations within a behavioral language modeling approach for CIB detection.
- Frames campaign-specific narrative-structural co-evolution misalignment as a usable, temporal-dynamics-aware discriminative feature distinguishing coordinated from authentic behavior.
- Positions the approach as a response to the label scarcity and adversarial evasion limitations that constrain conventional supervised CIB detectors.

## Methods

- Proposes TempGT-LLM, a Temporal Graph-Text LLM behavioral language modeling framework bridging temporal graph modeling, narrative/text analysis, and large language models.
- Models narrative-structural co-evolution over time, using the degree of misalignment between narrative and network dynamics as the core discriminative feature.
- Adopts a positive-guided approach to detection (the available summary truncates the abstract before the full methodological detail is disclosed).

## Findings

- No empirical findings are reported in the available summary; the contribution is framed at the level of the proposed framework and its underlying discriminative signal.

## Limitations

- Supervised detection methods are constrained by the scarcity of ground-truth labels for CIB — a motivating problem the authors aim to address rather than one they claim to fully resolve.
- Conventional detectors are readily evaded by diverse adversarial tactics, which the proposed signal is intended to counter.

## Connections

This work sits within the active literature on computational CIB detection, which has heavily emphasized network-based coordination signals such as the similarity and synchrony approaches in [[Nizzoli2020-cf]], [[Luceri2025-tr]], and the coordinated link-sharing line of work ([[Giglietto2020-9d8acdd7]], [[Giglietto2022-0e951ac5]]). Its fusion of narrative/text dynamics with temporal graph structure connects to LLM-based and text-aware detection efforts such as [[Gerard2025-br]] and [[Minici2024-tf]], while its focus on the temporal co-evolution of narratives echoes narrative- and framing-oriented studies of coordinated campaigns like [[Starbird2019-qv]].
