---
type: "Research direction"
description: "In Acinetobacter baylyi ADP1, why do transposon-based and clean-deletion essentiality calls disagree, and is partial gene function after insertion the reason?"
hypothesis: "In ADP1, genes that are essential by deletion but dispensable by transposon sequencing tolerate insertions in the 3' end or in non-catalytic regions, and CRISPRi knockdown of them gives graded growth defects rather than lethality."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "The catalog did not show ADP1 insertion-position tables, and CRISPRi knockdowns would need new strains; only pangenome status comes from catalog tables."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.gtdb_species_clade"]
findings: ["adp1_triple_essentiality--3264ac68", "adp1_triple_essentiality--3c22d152", "adp1_triple_essentiality--1473af9a", "acinetobacter_adp1_explorer--6f19fce6"]
conflicts: []
papers: ["18319726", "25374488", "25968644", "36097170"]
builds_on: ["findings/adp1_triple_essentiality--3264ac68", "findings/adp1_triple_essentiality--3c22d152", "findings/adp1_triple_essentiality--1473af9a", "findings/acinetobacter_adp1_explorer--6f19fce6"]
projects: ["acinetobacter_adp1_explorer", "adp1_triple_essentiality"]
topics: ["gene-essentiality-and-perturbation-assay-validity"]
---
# Does transposon disruption measure partial-function tolerance rather than lethality for ADP1 genes?

In Acinetobacter baylyi ADP1, why do transposon-based and clean-deletion essentiality calls disagree, and is partial gene function after insertion the reason?

## Hypothesis

In ADP1, genes that are essential by deletion but dispensable by transposon sequencing tolerate insertions in the 3' end or in non-catalytic regions, and CRISPRi knockdown of them gives graded growth defects rather than lethality.

## Why it matters

If it holds, ADP1 transposon essentiality lists would be read as fitness-cost lists rather than lethality lists. Whether this holds in other bacteria would then be a separate, testable question, since the disagreement was seen only in ADP1.

## How to test it

Map insertion positions within the 211 knockout-essential, TnSeq-dispensable ADP1 genes and the 293 TnSeq-essential, knockout-dispensable genes. Compare insertion position, gene length and GC content with the discordance class, and check pangenome core status from the A. baylyi pangenome tables. Then knock down a sample of the 211 genes by CRISPRi and measure graded growth. Also compare the five tested thresholds with condition-matched TnSeq subsets.

## What would support or refute it

Support: discordant genes show insertions clustered at gene ends and knockdowns give partial defects. Refute: insertions fall throughout the genes and knockdowns are lethal or neutral, which would point to coverage artefacts or condition differences instead.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. The catalog did not show ADP1 insertion-position tables, and CRISPRi knockdowns would need new strains; only pangenome status comes from catalog tables.

## Builds on

- Finding: [[findings/adp1_triple_essentiality--3264ac68|RB-TnSeq systematically disagrees with knockout essentiality in ADP1]] (Insufficient literature evidence)
- Finding: [[findings/adp1_triple_essentiality--3c22d152|No RB-TnSeq threshold rescues agreement with knockouts]] (Insufficient literature evidence)
- Finding: [[findings/adp1_triple_essentiality--1473af9a|Continuous fitness predicts essentiality; essentiality fraction is worse than random]] (Insufficient literature evidence)
- Finding: [[findings/acinetobacter_adp1_explorer--6f19fce6|FBA and TnSeq essentiality calls agree for most ADP1 genes]] (Insufficient literature evidence)

## Closest published work

- [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/) A complete collection of single-gene deletion mutants of Acinetobacter baylyi ADP1.
- [PMID 25374488](https://pubmed.ncbi.nlm.nih.gov/25374488/) Novel metabolic features in Acinetobacter baylyi ADP1 revealed by a multiomics approach.
- [PMID 25968644](https://pubmed.ncbi.nlm.nih.gov/25968644/) Rapid quantification of mutant fitness in diverse bacteria by sequencing randomly bar-coded transposons.
- [PMID 36097170](https://pubmed.ncbi.nlm.nih.gov/36097170/) A bacterial pan-genome makes gene essentiality strain-dependent and evolvable.

PMID 18319726 built the ADP1 deletion collection and 25968644 described RB-TnSeq, but neither compares the two methods gene by gene or tests partial-function tolerance.
