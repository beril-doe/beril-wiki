---
type: "Research direction"
description: "Do truly dark genes (no annotation and no fitness phenotype) sit on recently acquired genetic material, or are they ordinary genes awaiting annotation?"
hypothesis: "Truly dark genes in Fitness Browser organisms fall in accessory gene clusters with narrow taxonomic spread and abnormal GC at higher rates than annotation-lag genes, even after controlling for gene length and for composition biases such as membrane proteins."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows the fitness gene table and the pangenome cluster and annotation tables. Linking them and computing mobile-element proximity still needs work."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.gene", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.bakta_annotations", "kbase.ke_pangenome.eggnog_mapper_annotations"]
findings: ["truly_dark_genes--24c01fa9", "truly_dark_genes--46dcd62a", "truly_dark_genes--682ae84a"]
conflicts: []
papers: ["29769716", "37821698", "39472795", "12952534", "34739369"]
builds_on: ["findings/truly_dark_genes--24c01fa9", "findings/truly_dark_genes--46dcd62a", "findings/truly_dark_genes--682ae84a"]
projects: ["truly_dark_genes"]
topics: ["functional-dark-matter-and-annotation-resolution"]
---
# Are truly dark genes recently acquired mobile-element-linked genes rather than annotation lag?

Do truly dark genes (no annotation and no fitness phenotype) sit on recently acquired genetic material, or are they ordinary genes awaiting annotation?

## Hypothesis

Truly dark genes in Fitness Browser organisms fall in accessory gene clusters with narrow taxonomic spread and abnormal GC at higher rates than annotation-lag genes, even after controlling for gene length and for composition biases such as membrane proteins.

## Why it matters

If dark genes are mostly new acquisitions, adding annotation effort to databases will not resolve them. They would call for mobile-element and evolutionary approaches instead.

## How to test it

Link Fitness Browser genes to pangenome gene clusters. Compare core, auxiliary and singleton class, GC deviation, genome-neighbourhood distance to mobile elements and number of species carrying the cluster. Compare truly dark genes with annotation-lag genes. Stratify by gene length and by predicted membrane proteins. Include Methanococcus separately, because it holds over half of truly dark genes.

## What would support or refute it

Support: the accessory and narrow-distribution enrichment persists after length and membrane controls and outside Methanococcus. Refute: the differences vanish after those controls, or truly dark genes match annotation-lag genes in conservation.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows the fitness gene table and the pangenome cluster and annotation tables. Linking them and computing mobile-element proximity still needs work.

## Builds on

- Finding: [[findings/truly_dark_genes--24c01fa9|Truly dark genes look like novel acquired biology, not annotation lag]] (Candidate novel)
- Finding: [[findings/truly_dark_genes--46dcd62a|Methanococcus strains account for over half of truly dark genes]] (Insufficient literature evidence)
- Finding: [[findings/truly_dark_genes--682ae84a|Truly dark genes are nearly invisible to cross-organism analysis]] (Insufficient literature evidence)

## Closest published work

- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 37821698](https://pubmed.ncbi.nlm.nih.gov/37821698/) Unraveling the functional dark matter through global metagenomics.
- [PMID 39472795](https://pubmed.ncbi.nlm.nih.gov/39472795/) Large-scale genomic analysis of Elizabethkingia anophelis.
- [PMID 12952534](https://pubmed.ncbi.nlm.nih.gov/12952534/) Evolution of mosaic operons by horizontal gene transfer and gene displacement in situ.
- [PMID 34739369](https://pubmed.ncbi.nlm.nih.gov/34739369/) Bakta: rapid and standardized annotation of bacterial genomes via alignment-free sequence identification.

PMID 29769716 and 37821698 describe dark genes and unannotated families, but they do not test the recent-acquisition explanation against annotation lag with controls.
