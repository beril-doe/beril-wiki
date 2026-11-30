---
type: "Research direction"
description: "Why do dark genes with strong fitness phenotypes show up less in stress conditions than annotation-lag genes do?"
hypothesis: "Truly dark genes mostly act in niche-specific or regulatory roles, not in general stress response, so their strong phenotypes are enriched in other conditions. Polar effects on neighbouring genes do not explain this."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Fitness tables appear in the catalog, but the catalog does not show the strong-phenotype or operon tables needed, so computation is required."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.specog", "kbase.ke_pangenome.gene_cluster"]
findings: ["truly_dark_genes--48796df1", "functional_dark_matter--96020d65", "functional_dark_matter--b28eec02"]
conflicts: []
papers: ["29769716", "22125499", "25968644", "27474723"]
builds_on: ["findings/truly_dark_genes--48796df1", "findings/functional_dark_matter--96020d65", "findings/functional_dark_matter--b28eec02"]
projects: ["functional_dark_matter", "truly_dark_genes"]
topics: ["functional-dark-matter-and-annotation-resolution"]
---
# Why are truly dark genes less often stress-responsive than annotation-lag genes?

Why do dark genes with strong fitness phenotypes show up less in stress conditions than annotation-lag genes do?

## Hypothesis

Truly dark genes mostly act in niche-specific or regulatory roles, not in general stress response, so their strong phenotypes are enriched in other conditions. Polar effects on neighbouring genes do not explain this.

## Why it matters

It would tell experimenters which conditions to screen for dark genes, rather than defaulting to stress panels. It would also check whether the null for stress genes being more accessory points to a real biological pattern.

## How to test it

Using Fitness Browser experiments, classify conditions by class and compare strong-phenotype dark genes with annotation-lag genes. Exclude genes in operons whose neighbours show matching phenotypes to remove polar effects. Then compare conservation in pangenome clusters by condition class.

## What would support or refute it

Support: the depletion in stress holds after polar-effect exclusion and phenotypes concentrate in a distinct condition class. Refute: the depletion disappears once operon neighbours are excluded.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Fitness tables appear in the catalog, but the catalog does not show the strong-phenotype or operon tables needed, so computation is required.

## Builds on

- Finding: [[findings/truly_dark_genes--48796df1|Truly dark genes are depleted, not enriched, in stress conditions]] (Candidate novel)
- Finding: [[findings/functional_dark_matter--96020d65|Stress dark genes are not more accessory than carbon/nitrogen genes]] (Candidate novel)
- Finding: [[findings/functional_dark_matter--b28eec02|Dark genes show cross-organism concordance indistinguishable from annotated genes]] (Candidate novel)

## Closest published work

- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 22125499](https://pubmed.ncbi.nlm.nih.gov/22125499/) Evidence-based annotation of gene function in Shewanella oneidensis MR-1 using genome-wide fitness profiling across 121 conditions.
- [PMID 25968644](https://pubmed.ncbi.nlm.nih.gov/25968644/) Rapid quantification of mutant fitness in diverse bacteria by sequencing randomly bar-coded transposons.
- [PMID 27474723](https://pubmed.ncbi.nlm.nih.gov/27474723/) Novel Metal Cation Resistance Systems from Mutant Fitness Analysis of Denitrifying Pseudomonas stutzeri.

PMID 29769716 reports phenotypes for poorly annotated genes but does not compare dark genes with annotation-lag genes by condition class.
