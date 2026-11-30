---
type: "Research direction"
description: "Why does the fraction of complete-but-fitness-neutral pathways rise with pangenome openness while pathway conservation does not separate them from active pathways?"
hypothesis: "Latent pathways in open-pangenome species are carried by accessory gene clusters, whereas latent pathways in closed pangenomes are in the core genome, so openness acts through gene turnover rather than overall conservation."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Gene cluster and pathway tables are in the catalog; linking fitness classes to clusters needs new computation."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.pangenome", "kbase.ke_pangenome.gapmind_pathways", "kescience.fitnessbrowser.organism"]
findings: ["metabolic_capability_dependency--3bcc11af", "metabolic_capability_dependency--b6cd74ee", "metabolic_capability_dependency--2a8a609f"]
conflicts: ["conflict--conservation-of-amino-acid-biosynthesis-pathways-across-bacteria--564c8702"]
papers: ["24910088", "35575545", "40568968", "31639358"]
builds_on: ["findings/metabolic_capability_dependency--3bcc11af", "findings/metabolic_capability_dependency--b6cd74ee", "findings/metabolic_capability_dependency--2a8a609f", "conflicts/conflict--conservation-of-amino-acid-biosynthesis-pathways-across-bacteria--564c8702"]
projects: ["essential_metabolome", "metabolic_capability_dependency", "pathway_capability_dependency"]
topics: ["metabolic-traits-auxotrophy-and-community-dependence"]
---
# Are complete but dispensable pathways more common in open pangenomes because accessory genes buffer loss?

Why does the fraction of complete-but-fitness-neutral pathways rise with pangenome openness while pathway conservation does not separate them from active pathways?

## Hypothesis

Latent pathways in open-pangenome species are carried by accessory gene clusters, whereas latent pathways in closed pangenomes are in the core genome, so openness acts through gene turnover rather than overall conservation.

## Why it matters

It would show whether latent metabolic capacity is a product of gene flow, and so a reservoir for rapid auxotrophy or recovery.

## How to test it

For the Fitness Browser organisms, classify latent and active pathway genes as core, auxiliary or singleton using gene cluster tables, and compare by pangenome openness across the 22 clades. Extend to untested species using GapMind completeness.

## What would support or refute it

Support: latent pathway genes are enriched in the accessory fraction only in open pangenomes. Refute: they are equally core in open and closed pangenomes, so the correlation reflects something else such as sampling.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Gene cluster and pathway tables are in the catalog; linking fitness classes to clusters needs new computation.

## Builds on

- Finding: [[findings/metabolic_capability_dependency--3bcc11af|Latent pathway fraction rises with pangenome openness across species clades]] (Candidate novel)
- Finding: [[findings/metabolic_capability_dependency--b6cd74ee|Pathway conservation does not separate latent from active pathways]] (Candidate novel)
- Finding: [[findings/metabolic_capability_dependency--2a8a609f|Roughly one in six complete pathways is fitness-neutral]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--conservation-of-amino-acid-biosynthesis-pathways-across-bacteria--564c8702|Near-Universal Amino Acid Biosynthesis Versus Heterogeneity Across Wider Samples]]

## Closest published work

- [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/) Less is more: selective advantages can explain the prevalent loss of biosynthetic genes in bacteria.
- [PMID 35575545](https://pubmed.ncbi.nlm.nih.gov/35575545/) Complex Ecotype Dynamics Evolve in Response to Fluctuating Resources.
- [PMID 40568968](https://pubmed.ncbi.nlm.nih.gov/40568968/) Microbial cross-feeding stabilized by segregation of a dependent mutant from its independent ancestor.
- [PMID 31639358](https://pubmed.ncbi.nlm.nih.gov/31639358/) The Ecology and Evolution of Pangenomes.

Paper 24910088 explains biosynthetic gene loss and 31639358 reviews pangenome ecology; neither relates latent pathway fraction to pangenome openness.
