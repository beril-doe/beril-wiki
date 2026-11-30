---
type: "Research direction"
description: "Does the absence of discrete modules in ADP1 deletion growth profiles reflect single-gene deletion design or ADP1's more interconnected metabolism?"
hypothesis: "Applying latent-factor decomposition to ADP1 profiles will recover condition-specific factors that clustering missed, and a comparable Fitness Browser organism with many carbon-source experiments will show similar continuity."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Fitness Browser tables are in the catalog; the ADP1 growth matrix table was not shown, and decomposition must be run."
databases: ["kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.specog"]
findings: ["adp1_deletion_phenotypes--a8d264c1", "adp1_triple_essentiality--1473af9a"]
conflicts: ["conflict--condition-specific-fitness-correlation-across-carbon-sources--ab65ba8f"]
papers: ["18319726", "25374488", "25968644", "38323821"]
builds_on: ["findings/adp1_deletion_phenotypes--a8d264c1", "findings/adp1_triple_essentiality--1473af9a", "conflicts/conflict--condition-specific-fitness-correlation-across-carbon-sources--ab65ba8f"]
projects: ["adp1_deletion_phenotypes", "adp1_triple_essentiality"]
topics: ["gene-fitness-landscapes-and-cofitness-modules"]
---
# Is the ADP1 growth-phenotype landscape continuous because deletions are single-gene rather than because of the organism?

Does the absence of discrete modules in ADP1 deletion growth profiles reflect single-gene deletion design or ADP1's more interconnected metabolism?

## Hypothesis

Applying latent-factor decomposition to ADP1 profiles will recover condition-specific factors that clustering missed, and a comparable Fitness Browser organism with many carbon-source experiments will show similar continuity.

## Why it matters

It would show whether discrete cofitness modules are a general feature of bacterial fitness data or depend on assay and organism, which affects how module methods are applied to deletion collections.

## How to test it

Run independent component analysis on the ADP1 growth matrix and compare with module structure from Fitness Browser organisms using the same silhouette measure and downsampled to 8 carbon-source conditions. Test whether recovered components align with carbon-source entry points into central metabolism.

## What would support or refute it

Support: latent factors found in ADP1 and downsampled Fitness Browser organisms also show weak discrete clusters. Refute: ICA yields coherent condition-specific factors in ADP1 while other organisms stay modular, pointing to ADP1 biology.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Fitness Browser tables are in the catalog; the ADP1 growth matrix table was not shown, and decomposition must be run.

## Builds on

- Finding: [[findings/adp1_deletion_phenotypes--a8d264c1|Clustering finds no discrete functional modules in ADP1 phenotypes]] (Candidate novel)
- Finding: [[findings/adp1_triple_essentiality--1473af9a|Continuous fitness predicts essentiality; essentiality fraction is worse than random]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--condition-specific-fitness-correlation-across-carbon-sources--ab65ba8f|Moderate Gene Overlap Versus Below-Independence Defect Rate Across Carbon Sources in ADP1]]

## Closest published work

- [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/) A complete collection of single-gene deletion mutants of Acinetobacter baylyi ADP1.
- [PMID 25374488](https://pubmed.ncbi.nlm.nih.gov/25374488/) Novel metabolic features in Acinetobacter baylyi ADP1 revealed by a multiomics approach.
- [PMID 25968644](https://pubmed.ncbi.nlm.nih.gov/25968644/) Rapid quantification of mutant fitness in diverse bacteria by sequencing randomly bar-coded transposons.
- [PMID 38323821](https://pubmed.ncbi.nlm.nih.gov/38323821/) Machine learning analysis of RB-TnSeq fitness data predicts functional gene modules in Pseudomonas putida KT2440.

18319726 and 25374488 build and phenotype the ADP1 collection, and 38323821 finds modules in P. putida, but none compares module structure across assay designs.
