---
title: "Estimating the ideology of political YouTube videos"
aliases: ["Estimating the ideology of political YouTube videos"]
authors: ["Angela Lai", "Megan Brown", "James Bisbee", "Richard Bonneau", "Joshua Aaron Tucker", "Jonathan Nagler"]
year: 2024
doi: 10.2139/ssrn.4088828
bibtex_key: Lai2024-to
topics: [computational-methods-and-tools, political-polarization-and-partisanship]
citation_count: 2
open_access: false
source_url: https://doi.org/10.2139/ssrn.4088828
podcast_url: https://github.com/fabiogiglietto/research-radio/releases/download/audio/Lai2024-to.mp3
pdf_available: true
discovery_date: 2024-02-15T00:00:00Z
---

# Estimating the ideology of political YouTube videos

> Lai, A., Brown, M., Bisbee, J., Bonneau, R., Tucker, J. A., & Nagler, J. (2024). Estimating the ideology of political YouTube videos. *SSRN Electronic Journal*, *32*, 1–16. https://doi.org/10.2139/ssrn.4088828
>
> [View paper](https://doi.org/10.2139/ssrn.4088828)

## Summary

This paper introduces a scalable method for estimating the ideology of individual political YouTube videos using cross-platform links from Reddit. Rather than attributing beliefs to a video, the authors define a video's ideology as the ideology of those with affinity for it, and recover that quantity by exploiting the ideological structure of political subreddits. They first apply correspondence analysis to a matrix of political Reddit posts linking to YouTube videos to place roughly 70,000 videos on a latent ideological dimension, then fine-tune a BERT language model on these estimates so the ideology of any political video can be predicted from its text metadata alone (p. 3). The resulting video-level, continuous scores are validated against domain knowledge, prior channel-level labels, and human coders, and are applied to survey respondents' YouTube watch histories to study media diets and engagement.

## Key Contributions

- A scalable, fast, low-supervision method for estimating ideology at the individual video level rather than the channel level, updateable as the ideological landscape shifts.
- A cross-platform design that uses Reddit community structure to automatically generate training labels for a text-based YouTube ideology estimator.
- Continuous video-level scores that reveal within-channel variation and distributional detail obscured by categorical human labels.
- Demonstrated applications to ideological homogeneity in media diets and the link between video extremism and engagement.
- A general methodology extensible to estimating the ideology of other forms of online media.

## Methods

The authors situate their approach within ideal point estimation, which rests on a "homophily assumption" that popular content in a political subreddit aligns with that subreddit's ideological leaning (p. 2). They build a subreddit–video matrix from Pushshift Reddit data and apply correspondence analysis — a dimensionality-reduction technique that Greenacre shows approximates Bayesian IRT ideal point estimation — to score both videos and subreddits on a latent dimension (p. 3). Political subreddits are identified from a hand-selected seed set of 424 drawn from prior work, expanded via Leiden community detection on a subreddit co-posting network, then filtered down to 819 subreddits by removing insufficiently political outliers visible in the correspondence analysis space (p. 4). Matrix entries are the logged post score ln(x+1) of a video in a subreddit, yielding a sparse matrix of 74,038 videos and 685 subreddits (p. 6). A BERT model is fine-tuned on concatenated video title, channel title, description, and tags, using the correspondence analysis scores as training labels (p. 6). Validation draws on prior channel-level labels (Hosseinmardi et al. majority-vote categories), structural topic modeling of transcripts, and human coders performing pairwise comparisons and seven-bin placements (p. 9). The model is then applied to the browsing histories of 3,337 YouGov survey respondents collected in 2020 (p. 12).

## Findings

- The text-based model closely recovers the correspondence analysis scores, with correlation 0.891 and R² ≈ 0.793 on the holdout test set (RMSE 0.42, MAE 0.295) (p. 7).
- Subreddit-level estimates match domain knowledge: general-interest subreddits (r/worldnews, r/news) sit near center, Sanders/Yang subreddits on the left, and r/the_donald and the further-right r/thenewright on the right (p. 7).
- Channel-level aggregates agree with prior human labels; the "Left" category is bimodal, separating mainstream news channels from more explicitly partisan ones, and right/far-right channels appear more similar to each other than their labels suggest (p. 8).
- Human coder agreement with the scores rises with the ideological distance between compared videos, exceeding 75% agreement for pairs with distance greater than one (p. 11).
- Average human seven-bin placements correlate with text-based scores at a Pearson correlation of 0.66 (p. 11).
- Watch histories show clear party-level ideological differences (median video ideology −0.36 for Democrats vs. 0.53 for Republicans) and much smaller within-user variance than the overall score distribution, consistent with a preference for ideologically congruent content (p. 13).
- Ideologically extreme videos are more likely than moderate ones to generate comments and likes/dislikes per view, though no clear association with view count emerges (p. 14).

## Limitations

- Identifying political subreddits requires human supervision and is tied to U.S. politics in the latter half of the 2010s, so may need updating for other contexts (p. 3).
- Community detection may include less-political or foreign-politics subreddits (p. 5).
- Transcripts are available for only a minority of videos, so the model relies on text metadata (p. 6).
- Human coders struggled to compare ideologically similar videos, and some videos extend to extremes beyond coders' familiarity (p. 11).
- The authors note that fully quantifying ideological homogeneity in users' YouTube diets would require further investigation (p. 13).

## Connections

This paper extends the ideal point estimation tradition — from legislators and donors to social media users and news domains — to individual pieces of video media, and its echo-chamber and engagement applications connect to broader debates about platform exposure and selective consumption, as studied in [[Bakshy2015-rn]] and [[Nyhan2023-gb]]. Its cross-platform, link-based measurement strategy and focus on YouTube's political information environment make it a methodological companion to work on online audience ideology such as [[Gonzalez-Bailon2023-uy]]. Among the social-media methods papers listed, it shares concerns with [[Brown2025-jk]] on scalable measurement of political content.

## Podcast

A [research-radio](https://fabiogiglietto.github.io/research-radio/) episode discusses this paper: 🎧 [MP3](https://github.com/fabiogiglietto/research-radio/releases/download/audio/Lai2024-to.mp3) · [Spotify](https://open.spotify.com/show/5V99ieB2ljNvcwPZ53EoPX)
