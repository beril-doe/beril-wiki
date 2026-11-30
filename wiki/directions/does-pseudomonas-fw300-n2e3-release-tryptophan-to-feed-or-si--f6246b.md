---
type: "Research direction"
description: "FW300-N2E3 produces tryptophan and grows on it, while its species cannot catabolize it. Is this overflow a cross-feeding or signaling output, and which pathway steps control it?"
hypothesis: "Tryptophan release is driven by biosynthetic flux, not catabolic genes, and it supports growth of a tryptophan auxotroph in co-culture."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "Gene-to-step mapping uses catalog tables, but the auxotroph co-culture and supernatant measurements are new."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser", "kescience.webofmicrobes"]
tables: ["kescience.webofmicrobes.observation", "kescience.webofmicrobes.compound", "kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kbase.ke_pangenome.gapmind_pathways"]
findings: ["fw300_metabolic_consistency--79d58869", "fw300_metabolic_consistency--a0dac276", "fw300_metabolic_consistency--cd02f79c"]
conflicts: []
papers: ["30208844", "38323821", "32576650"]
builds_on: ["findings/fw300_metabolic_consistency--79d58869", "findings/fw300_metabolic_consistency--a0dac276", "findings/fw300_metabolic_consistency--cd02f79c"]
projects: ["fw300_metabolic_consistency"]
topics: ["metabolic-models-and-pathway-level-evidence"]
---
# Does Pseudomonas FW300-N2E3 release tryptophan to feed or signal to neighbors?

FW300-N2E3 produces tryptophan and grows on it, while its species cannot catabolize it. Is this overflow a cross-feeding or signaling output, and which pathway steps control it?

## Hypothesis

Tryptophan release is driven by biosynthetic flux, not catabolic genes, and it supports growth of a tryptophan auxotroph in co-culture.

## Why it matters

It would show that exometabolite profiles can reveal ecological roles that genome-based pathway calls label as inconsistent. It would also separate housekeeping fitness signal from substrate-specific signal in exometabolomics.

## How to test it

Map FW300-N2E3 fitness genes onto GapMind tryptophan pathway steps (the deferred step) and separate housekeeping amino-acid genes from substrate-specific ones. Then grow a tryptophan auxotroph on FW300-N2E3 spent medium and in co-culture, and measure tryptophan in supernatant.

## What would support or refute it

Support: tryptophan synthesis genes, not catabolic genes, set secretion; the auxotroph grows on spent medium in proportion to tryptophan present. Refutation: secretion stays when synthesis genes are mapped as housekeeping only, or the auxotroph does not grow.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. Gene-to-step mapping uses catalog tables, but the auxotroph co-culture and supernatant measurements are new.

## Builds on

- Finding: [[findings/fw300_metabolic_consistency--79d58869|Tryptophan is a robust production-versus-utilization discordance]] (Candidate novel)
- Finding: [[findings/fw300_metabolic_consistency--a0dac276|Tryptophan overflow may serve cross-feeding or signaling]] (Candidate novel)
- Finding: [[findings/fw300_metabolic_consistency--cd02f79c|Top fitness genes reflect housekeeping amino acid biosynthesis, not substrate-specific catabolism]] (Candidate novel)

## Closest published work

- [PMID 30208844](https://pubmed.ncbi.nlm.nih.gov/30208844/) Web of microbes (WoM): a curated microbial exometabolomics database for linking chemistry and microbes.
- [PMID 38323821](https://pubmed.ncbi.nlm.nih.gov/38323821/) Machine learning analysis of RB-TnSeq fitness data predicts functional gene modules in Pseudomonas putida KT2440.
- [PMID 32576650](https://pubmed.ncbi.nlm.nih.gov/32576650/) GapMind: Automated Annotation of Amino Acid Biosynthesis.

30208844 describes the exometabolomics database but not tryptophan overflow in this strain; this direction adds pathway-step mapping and a cross-feeding test.
