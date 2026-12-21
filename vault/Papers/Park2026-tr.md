---
title: "\"Sticking their heads out above the parapets\": Lived Experiences of Legal Risks in Research"
aliases: ["\"Sticking their heads out above the parapets\": Lived Experiences of Legal Risks in Research"]
authors: ["Sunoo Park", "Daniel Thomas"]
year: 2026
doi: 
bibtex_key: Park2026-tr
topics: [platform-governance-and-data-access]
citation_count: 1
open_access: true
source_url: https://www.usenix.org/conference/usenixsecurity26/presentation/park
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Park2026-tr.mp3
pdf_available: true
discovery_date: 2026-08-31T14:32:08.002710Z
---

# "Sticking their heads out above the parapets": Lived Experiences of Legal Risks in Research

> Park, S., & Thomas, D. (2026). "Sticking their heads out above the parapets": Lived Experiences of Legal Risks in Research. *USENIX Security Symposium*.
>
> [View paper](https://www.usenix.org/conference/usenixsecurity26/presentation/park)

## Summary

This paper presents the first qualitative, systematic study of how researchers actually experience legal risk arising from overbroad computer crime, intellectual property, and related laws — chiefly the US Computer Fraud and Abuse Act (CFAA), the UK Computer Misuse Act (CMA), and the DMCA. Drawing on interviews with 44 people (36 researchers discussing 130 projects/incidents, plus 8 supporting professionals such as lawyers), the authors argue that these laws fail to distinguish malicious hacking from good-faith public-interest research, producing serious legal risk and measurable chilling effects. The work moves the community's understanding beyond anecdote and "professional folklore" toward empirical evidence intended to ground law and policy reform, while synthesising actionable strategies for researchers navigating legal uncertainty.

## Key Contributions

- The first qualitative, systematic empirical study of researchers' lived experiences with legal risk, replacing anecdote with structured documentation.
- A big-picture view of the legal risk landscape across UK and US computer science research, including trends over time and across subfields.
- Names and characterises "stockpiling" of undisclosed vulnerabilities as a systemic consequence of legal risk with downstream security implications.
- Synthesises actionable advice and three broad unilaterally actionable recommendations: think through risks early; consider stakeholder incentives and public communication; and build a support network of trusted colleagues and lawyers.
- Documents the role and value of legal representation — personal versus institutional — and the heavy, unsustainable reliance on pro bono support.
- Supplies empirical grounding for reform of computer crime, IP, and related laws.

## Methods

Qualitative study using reflexive thematic analysis (following Mason and Saldaña), with coding in NVivo. The authors conducted semi-structured interviews (30–120 minutes, ~75 min average, ~54 hours total) between November 2024 and February 2026, by video/audio call or in person. Two participant groups were recruited via public documents, professional networks, snowball sampling, and community outreach: 36 researchers with US/UK research-related legal risk experience (spanning academia, industry, independent, and government work, discussing 130 projects/incidents) and 8 supporting professionals who had each helped at least 20 researchers. Project attributes (position, timing, research area, jurisdiction, type of legal risk, threats, representation) were systematically documented and corroborated via privately shared emails and threat documents. Strong confidentiality mitigations were used — IRB and institutional approval in the US and UK, verbal consent, deletion of consent forms, end-to-end encrypted communication, and anonymised, participant-approved quotes. The study did not reach saturation; the authors stopped to keep findings timely and explicitly disclaim representativeness and quantitative generalisability.

## Findings

- Projects spanned over a dozen research types; vulnerability research has the longest history of legal risk, while social computing surged since 2020 — four times as many projects and twice as many legal threats as the next largest category.
- Twenty-three participants described legal risk as ubiquitous, unavoidable, or very common in their fields, and researchers commonly framed their work as a public service despite the risks.
- About 30% of projects involved actual legal threats; most did not escalate to prosecution or litigation, and some rested on legally tenuous grounds.
- Emotional impacts were pronounced: fear, worry, frustration, and stress were the most common feelings (90 expressions); some reported all-consuming anxiety, weight loss, and sleeplessness. A few found civil risk exciting, but none found criminal risk exciting.
- Chilling effects included abandoning or not publishing projects and avoiding whole research areas; "stockpiling" of undisclosed vulnerabilities occurred at significant scale, with three researchers approached with "life-changing money" to buy their stockpiles and silence.
- Severe consequences occurred: job loss and blacklisting, criminal convictions (later overturned), months of incarceration, and a collaborator likely unable to return to their home country.
- Researchers retained their own lawyer in only 30 of 130 projects; most who did so paid nothing, predominantly through pro bono counsel (17 of 30), raising sustainability concerns.
- Industry lawyers and employers were generally experienced as protective, whereas academic/university institutional support varied widely and was more often negative than positive — institutional lawyers serve the institution, not the researcher.
- Jurisdictional differences were smaller than expected: UK researchers often navigate US law; only 15% of UK-based projects involved a threat versus 40% of US-based ones. Most threats were US civil threats, and the UK CMA's lack of a civil cause of action reduces private-party risk.
- The second Trump administration and politically motivated, "McCarthy-esque" threats (including Congressional investigations) made social computing research risk more unpredictable, highlighting the fragility of relying on norms rather than laws.
- Conference ethics review was widely criticised as immature and sometimes making unnecessary or unethical demands, whereas institutional IRB/Ethics Committee review was seen as generally reasonable.
- Terms of Service violations were a recurring and often necessary feature of essential research, especially in social computing; bug bounty and vulnerability disclosure programmes can impose restrictive NDAs, and requesting payment can appear as extortion.

## Limitations

- The study did not reach saturation; data collection was stopped to keep findings timely.
- The authors explicitly disclaim representativeness and quantitative generalisability.
- Reliance on self-reported, interview-based accounts (corroborated where documents were available) rather than exhaustive case records.

## Connections

This paper sits at the intersection of platform governance and researcher data access, where Terms of Service violations and legal exposure directly constrain empirical work on platforms. It speaks closely to work documenting the obstacles and risks of social-media and platform research, including Davies2026-ns-style concerns, [[Freelon2018-ao]] on computational research blocked by platform terms, and discussions of data-access regimes such as [[Rieder2026-pp]], [[Rieder2025-ju]], and [[Murtfeldt2025-wu]]; it also complements platform-power framings like [[Gillespie2010-as]] and [[van-Dijck2018-up]]. Its focus on legal risk as a chilling force on public-interest research is a distinct, largely empirical contribution within this broader literature.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Park2026-tr.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/fgs-research-radio-when-researchers-stick-their-heads/id1866587707?i=1000786994188)
