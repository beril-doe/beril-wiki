---
type: "Research direction"
description: "Why do MsbA-like and LptC-related transcripts rise in the rescued Caulobacter strain while the two Lpt proteins measured directly go down?"
hypothesis: "Transcript and protein levels are decoupled for the shared LptB ATPase transport components: Lpt proteins are lost post-transcriptionally while sphingolipid-transport proteins are stabilized once lipid A no longer competes for them."
approach: "experiment"
readiness: "needs new measurements"
readiness_basis: "The existing proteome is single-replicate with direction only, so replicated protein measurements are needed."
databases: []
tables: []
findings: ["caulobacter_fur_lipida_loss--45840595", "caulobacter_fur_lipida_loss--ec8cfed9"]
conflicts: []
papers: ["35649364", "20693330", "36480504"]
builds_on: ["findings/caulobacter_fur_lipida_loss--45840595", "findings/caulobacter_fur_lipida_loss--ec8cfed9"]
projects: ["caulobacter_fur_lipida_loss"]
topics: ["lanthanide-dependent-methylotrophy"]
---
# Does lipid A loss stabilize sphingolipid transport proteins while Lpt proteins fall despite higher transcripts?

Why do MsbA-like and LptC-related transcripts rise in the rescued Caulobacter strain while the two Lpt proteins measured directly go down?

## Hypothesis

Transcript and protein levels are decoupled for the shared LptB ATPase transport components: Lpt proteins are lost post-transcriptionally while sphingolipid-transport proteins are stabilized once lipid A no longer competes for them.

## Why it matters

It would show that the shared-component model works at the protein level, not the transcript level. It would also warn against inferring envelope transport capacity from RNA-seq in this system.

## How to test it

Replicate the outer membrane proteome with at least three replicates per strain in the rescued strain and controls. Add Western blots against tagged LptC2 and Pal, and a protein half-life chase for Lpt and sphingolipid-transport proteins.

## What would support or refute it

Support: replicated protein changes keep the opposite direction from transcripts, with longer half-lives for sphingolipid-transport proteins. Refute: replicated proteomes agree with the transcript direction, so the single-replicate discordance was noise.

## Data

Approach: experiment. Readiness: needs new measurements. The existing proteome is single-replicate with direction only, so replicated protein measurements are needed.

## Builds on

- Finding: [[findings/caulobacter_fur_lipida_loss--45840595|Lpt transcripts rise but measured Lpt proteins fall in rescued strain]] (Candidate novel)
- Finding: [[findings/caulobacter_fur_lipida_loss--ec8cfed9|Rescue appears flux-driven or post-transcriptional, not driven by sphingolipid biosynthesis induction]] (Candidate novel)

## Closest published work

- [PMID 35649364](https://pubmed.ncbi.nlm.nih.gov/35649364/) Caulobacter lipid A is conditionally dispensable in the absence of fur and in the presence of anionic sphingolipids.
- [PMID 20693330](https://pubmed.ncbi.nlm.nih.gov/20693330/) The caulobacter Tol-Pal complex is essential for outer membrane integrity and the positioning of a polar localization factor.
- [PMID 36480504](https://pubmed.ncbi.nlm.nih.gov/36480504/) The two-component system ChvGI maintains cell envelope homeostasis in Caulobacter crescentus.

35649364 and 20693330 describe lipid A dispensability and Tol-Pal in Caulobacter; neither compares Lpt transcript with Lpt protein.
