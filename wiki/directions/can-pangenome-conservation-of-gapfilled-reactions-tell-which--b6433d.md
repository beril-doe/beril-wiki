---
type: "Research direction"
description: "Most Acinetobacter growth predictions depend on gapfilled reactions. Does how widely a gapfilled reaction's candidate enzymes are conserved across the pangenome predict whether the growth call is right?"
hypothesis: "Growth predictions whose gapfilled reactions have conserved candidate genes across the species are more often correct against measured growth than those relying on gapfilled reactions with no conserved candidates."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog did not show the Acinetobacter model prediction tables, so these may need to be regenerated; the pangenome and reaction tables are listed."
databases: ["kbase.ke_pangenome", "kbase.msd_biochemistry"]
tables: ["kbase.ke_pangenome.eggnog_mapper_annotations", "kbase.ke_pangenome.pangenome", "kbase.msd_biochemistry.reaction"]
findings: ["acinetobacter_adp1_explorer--2c5f48a7", "aromatic_catabolism_network--09feb273"]
conflicts: []
papers: ["18319726", "25374488", "32576650"]
builds_on: ["findings/acinetobacter_adp1_explorer--2c5f48a7", "findings/aromatic_catabolism_network--09feb273"]
projects: ["acinetobacter_adp1_explorer", "aromatic_catabolism_network"]
topics: ["metabolic-models-and-pathway-level-evidence"]
---
# Can pangenome conservation of gapfilled reactions tell which genome-scale growth predictions to trust?

Most Acinetobacter growth predictions depend on gapfilled reactions. Does how widely a gapfilled reaction's candidate enzymes are conserved across the pangenome predict whether the growth call is right?

## Hypothesis

Growth predictions whose gapfilled reactions have conserved candidate genes across the species are more often correct against measured growth than those relying on gapfilled reactions with no conserved candidates.

## Why it matters

A gapfill confidence score from existing pangenome data would let modelers flag unreliable predictions. It would also show where Complex I and cofactor steps, which a metabolic model misses on aromatic substrates, need curation.

## How to test it

For the 14 Acinetobacter genomes, list gapfilled reactions behind each growth prediction. Link each reaction to candidate genes through eggNOG EC and KEGG annotations and score conservation across the Acinetobacter pangenome. Compare prediction accuracy against ADP1 measured carbon-source growth, stratified by conservation score.

## What would support or refute it

Support: accuracy rises with conservation of the gapfilled reaction's candidate genes. Refutation: accuracy is flat across conservation strata, so gapfill dependence reflects model structure rather than annotation gaps.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog did not show the Acinetobacter model prediction tables, so these may need to be regenerated; the pangenome and reaction tables are listed.

## Builds on

- Finding: [[findings/acinetobacter_adp1_explorer--2c5f48a7|Most Acinetobacter growth predictions depend on gapfilled reactions]] (Insufficient literature evidence)
- Finding: [[findings/aromatic_catabolism_network--09feb273|Complex I dominates the support requirement for aromatic catabolism in ADP1]] (Insufficient literature evidence)

## Closest published work

- [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/) A complete collection of single-gene deletion mutants of Acinetobacter baylyi ADP1.
- [PMID 25374488](https://pubmed.ncbi.nlm.nih.gov/25374488/) Novel metabolic features in Acinetobacter baylyi ADP1 revealed by a multiomics approach.
- [PMID 32576650](https://pubmed.ncbi.nlm.nih.gov/32576650/) GapMind: Automated Annotation of Amino Acid Biosynthesis.

18319726 and 25374488 give ADP1 growth phenotypes and multiomics, but neither evaluates how gapfill reliability depends on pangenome conservation.
