---
type: "Research direction"
description: "Why is a family essential in some bacteria and not others?"
hypothesis: "Families that are essential in only some organisms are non-essential where a paralog or complete alternative pathway exists, and the 15 families essential everywhere lack such backups."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Ortholog and annotation tables appear in the catalog; paralog counting and resampling need computing."
databases: ["kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.ortholog", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.organism", "kescience.fitnessbrowser.seedannotation", "kescience.fitnessbrowser.keggmember"]
findings: ["essential_genome--eee309a6", "essential_genome--41618301", "essential_genome--9aedbc94"]
conflicts: []
papers: ["36097170", "29769716", "20949199", "25848053"]
builds_on: ["findings/essential_genome--eee309a6", "findings/essential_genome--41618301", "findings/essential_genome--9aedbc94"]
projects: ["essential_genome"]
topics: ["gene-essentiality-and-perturbation-assay-validity"]
---
# Do paralogs or alternative pathways explain variably essential gene families?

Why is a family essential in some bacteria and not others?

## Hypothesis

Families that are essential in only some organisms are non-essential where a paralog or complete alternative pathway exists, and the 15 families essential everywhere lack such backups.

## Why it matters

It would separate true conditional essentiality from redundancy, and show which universal essentials hold up when more organisms are sampled.

## How to test it

Using Fitness Browser orthologs, take the variably essential families and compare essential and non-essential organisms for paralog count and alternative-pathway completeness from annotations. Resample organism subsets to see how the universal-essential count changes. Rerun with an orthology method independent of best-hit pairs.

## What would support or refute it

Support: paralog count or pathway completeness separates essential from non-essential organisms, and universal families lack backups. Refute: no difference, which would point to condition effects or ortholog merging.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Ortholog and annotation tables appear in the catalog; paralog counting and resampling need computing.

## Builds on

- Finding: [[findings/essential_genome--eee309a6|Most essential families are variably essential rather than universal]] (Extends retrieved work)
- Finding: [[findings/essential_genome--41618301|A handful of gene families are essential in every organism tested]] (Insufficient literature evidence)
- Finding: [[findings/essential_genome--9aedbc94|A small fraction of ortholog families is universally essential across bacteria]] (Insufficient literature evidence)

## Closest published work

- [PMID 36097170](https://pubmed.ncbi.nlm.nih.gov/36097170/) A bacterial pan-genome makes gene essentiality strain-dependent and evolvable.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 20949199](https://pubmed.ncbi.nlm.nih.gov/20949199/) Predicting conserved essential genes in bacteria: in silico identification of putative drug targets.
- [PMID 25848053](https://pubmed.ncbi.nlm.nih.gov/25848053/) General and condition-specific essential functions of Pseudomonas aeruginosa.

PMID 36097170 shows essentiality varies between strains of one species, but not why families vary across many bacteria.
