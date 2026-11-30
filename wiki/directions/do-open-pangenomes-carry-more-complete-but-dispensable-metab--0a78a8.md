---
type: "Research direction"
description: "Why does the share of complete yet dispensable (latent) metabolic pathways rise with pangenome openness across species clades, when pathway conservation does not separate latent from active pathways?"
hypothesis: "Latent pathways are held in species with open pangenomes because those species meet variable nutrient environments, so latent share should still track openness after controlling for genome size and phylogeny, and should be carried by the accessory rather than the core genome."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows the GapMind, pangenome and Fitness Browser tables; the covariate model and core/accessory split must still be run."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kbase.ke_pangenome.gapmind_pathways", "kbase.ke_pangenome.pangenome", "kbase.ke_pangenome.gtdb_species_clade", "kescience.fitnessbrowser.organism"]
findings: ["metabolic_capability_dependency--3bcc11af", "metabolic_capability_dependency--b6cd74ee"]
conflicts: []
papers: ["24910088", "40568968", "35575545", "32576650", "31639358"]
builds_on: ["findings/metabolic_capability_dependency--3bcc11af", "findings/metabolic_capability_dependency--b6cd74ee"]
projects: ["metabolic_capability_dependency"]
topics: ["metabolic-models-and-pathway-level-evidence"]
---
# Do open pangenomes carry more complete-but-dispensable metabolic pathways than closed ones?

Why does the share of complete yet dispensable (latent) metabolic pathways rise with pangenome openness across species clades, when pathway conservation does not separate latent from active pathways?

## Hypothesis

Latent pathways are held in species with open pangenomes because those species meet variable nutrient environments, so latent share should still track openness after controlling for genome size and phylogeny, and should be carried by the accessory rather than the core genome.

## Why it matters

It would show that dispensable-in-the-lab pathways are a reservoir for environmental flexibility. That would change how fitness-based dependency calls are read as evidence of unneeded metabolism.

## How to test it

Re-derive latent versus active classification for Fitness Browser organisms using GapMind pathway calls. Join to species-clade pangenome openness. Fit a phylogeny-aware model with genome size and number of fitness conditions as covariates. Then split each latent pathway's genes into core versus accessory using pangenome gene-cluster tables.

## What would support or refute it

Support: the positive trend persists after controls and latent-pathway genes sit more often in the accessory genome. Refutation: the trend vanishes when genome size or tested-condition count is included, or latent genes are as core as active ones.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows the GapMind, pangenome and Fitness Browser tables; the covariate model and core/accessory split must still be run.

## Builds on

- Finding: [[findings/metabolic_capability_dependency--3bcc11af|Latent pathway fraction rises with pangenome openness across species clades]] (Candidate novel)
- Finding: [[findings/metabolic_capability_dependency--b6cd74ee|Pathway conservation does not separate latent from active pathways]] (Candidate novel)

## Closest published work

- [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/) Less is more: selective advantages can explain the prevalent loss of biosynthetic genes in bacteria.
- [PMID 40568968](https://pubmed.ncbi.nlm.nih.gov/40568968/) Microbial cross-feeding stabilized by segregation of a dependent mutant from its independent ancestor.
- [PMID 35575545](https://pubmed.ncbi.nlm.nih.gov/35575545/) Complex Ecotype Dynamics Evolve in Response to Fluctuating Resources.
- [PMID 32576650](https://pubmed.ncbi.nlm.nih.gov/32576650/) GapMind: Automated Annotation of Amino Acid Biosynthesis.
- [PMID 31639358](https://pubmed.ncbi.nlm.nih.gov/31639358/) The Ecology and Evolution of Pangenomes.

24910088 explains biosynthetic gene loss by selective advantage and 40568968 covers gene-loss cross-feeding, but neither relates latent pathway share to pangenome openness.
