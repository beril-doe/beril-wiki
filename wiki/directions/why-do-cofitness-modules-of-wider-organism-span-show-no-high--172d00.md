---
type: "Research direction"
description: "Does conservation belong to individual genes rather than to cofitness modules, or does a high baseline core rate hide a gradient in module family breadth?"
hypothesis: "Once core genes are removed, or the baseline is otherwise controlled, module family breadth will still not predict the share of conserved genes, so conservation is a gene-level property."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Gene cluster core flags and Fitness Browser gene and ortholog tables are in the catalog, but the module assignments and mapping to pangenome clusters must be rebuilt."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kbase.ke_pangenome.gene_cluster", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.ortholog"]
findings: ["module_conservation--3c784bf6", "module_conservation--ef29c9c3", "conservation_fitness_synthesis--1c0f0c49", "module_conservation--ba3f89b5"]
conflicts: ["conflict--conservation-of-cofitness-modules-across-genomes-and-organisms--0160b907"]
papers: ["29545622", "25483351", "29769716", "28321969"]
builds_on: ["findings/module_conservation--3c784bf6", "findings/module_conservation--ef29c9c3", "findings/conservation_fitness_synthesis--1c0f0c49", "findings/module_conservation--ba3f89b5", "conflicts/conflict--conservation-of-cofitness-modules-across-genomes-and-organisms--0160b907"]
projects: ["conservation_fitness_synthesis", "module_conservation"]
topics: ["gene-fitness-landscapes-and-cofitness-modules"]
---
# Why do cofitness modules of wider organism span show no higher core fraction?

Does conservation belong to individual genes rather than to cofitness modules, or does a high baseline core rate hide a gradient in module family breadth?

## Hypothesis

Once core genes are removed, or the baseline is otherwise controlled, module family breadth will still not predict the share of conserved genes, so conservation is a gene-level property.

## Why it matters

If true, module membership adds no information on conservation beyond the gene, and module-based inference of function need not rely on conserved status. If a hidden gradient appears, module breadth becomes a usable predictor.

## How to test it

Using the pangenome core and accessory labels for Fitness Browser organisms' genes, compute for each module family a conservation measure that avoids the ceiling, such as the fraction of genes in clusters present in nearly all genomes versus those in the broader core, or the fraction in non-core clusters. Regress it on family breadth with gene length and essentiality as covariates, and compare with random gene sets of equal size.

## What would support or refute it

Support: no relation between breadth and the ceiling-free measure, and module genes behave like random genes with matching properties. Refute: a clear gradient appears after the baseline is handled.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Gene cluster core flags and Fitness Browser gene and ortholog tables are in the catalog, but the module assignments and mapping to pangenome clusters must be rebuilt.

## Builds on

- Finding: [[findings/module_conservation--3c784bf6|Conservation appears to be a gene property, not module scope]] (Candidate novel)
- Finding: [[findings/module_conservation--ef29c9c3|Family breadth does not predict core fraction]] (Candidate novel)
- Finding: [[findings/conservation_fitness_synthesis--1c0f0c49|Module family breadth does not predict conservation]] (Candidate novel)
- Finding: [[findings/module_conservation--ba3f89b5|Fitness modules are enriched in core genes]] (Candidate novel)
- Conflict: [[conflicts/conflict--conservation-of-cofitness-modules-across-genomes-and-organisms--0160b907|Module Family Breadth and Core Fraction: Ceiling Effect or Gene-Level Conservation?]]

## Closest published work

- [PMID 29545622](https://pubmed.ncbi.nlm.nih.gov/29545622/) A comprehensive evaluation of module detection methods for gene expression data.
- [PMID 25483351](https://pubmed.ncbi.nlm.nih.gov/25483351/) Ten years of pan-genome analyses.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 28321969](https://pubmed.ncbi.nlm.nih.gov/28321969/) The pangenome of the genus Clostridium.

29545622 benchmarks module detection and 25483351 reviews pan-genomes, but neither tests whether module breadth predicts conservation once the high baseline is controlled.
