---
type: "Research direction"
description: "When gene-content ecotypes are compared after controlling for core-genome phylogeny within species, do their functional differences persist?"
hypothesis: "In most species, ecotype differences in COG categories shrink sharply once core-genome tree structure is controlled. A minority of species keep a residual signal in defense and unknown-function categories."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Trees and gene-cluster tables appear in the catalog, but the clade-preserving permutation test must be run."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.phylogenetic_tree", "kbase.ke_pangenome.phylogenetic_tree_distance_pairs", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.bakta_annotations", "kbase.ke_pangenome.genome_ani"]
findings: ["ecotype_functional_differentiation--4eb80979", "gc_ecotype_ecology--3541499c", "ecotype_analysis--38d98bec"]
conflicts: ["conflict--environmental-versus-phylogenetic-drivers-of-gene-content--ce1800f0", "conflict--genome-gc-content-as-an-ecological-signal--783cf1e1"]
papers: ["31611653", "31615877", "33175127", "33423895"]
builds_on: ["findings/ecotype_functional_differentiation--4eb80979", "findings/gc_ecotype_ecology--3541499c", "findings/ecotype_analysis--38d98bec", "conflicts/conflict--environmental-versus-phylogenetic-drivers-of-gene-content--ce1800f0", "conflicts/conflict--genome-gc-content-as-an-ecological-signal--783cf1e1"]
projects: ["ecotype_analysis", "ecotype_functional_differentiation", "gc_ecotype_ecology"]
topics: ["ecotypes-and-environmental-gene-content-differentiation"]
---
# Are gene-content ecotypes adaptive, or demographic substructure that core-genome phylogeny would absorb?

When gene-content ecotypes are compared after controlling for core-genome phylogeny within species, do their functional differences persist?

## Hypothesis

In most species, ecotype differences in COG categories shrink sharply once core-genome tree structure is controlled. A minority of species keep a residual signal in defense and unknown-function categories.

## Why it matters

All 12 species tested showed non-random functional differentiation, but this may reflect lineage history rather than niche. Separating the two decides whether ecotype labels can be read as ecological adaptation.

## How to test it

For the 12 species of the functional differentiation analysis, use the phylogenetic tree table to compute within-species branch distances. Test COG-category differences between gene-content ecotype clusters with permutations that keep tree clades intact. Compare how large the differences are with and without this control, and compare with GC-based ecotypes in the same species.

## What would support or refute it

Support: most categories lose their differentiation under the clade-preserving null. Refute: defense, S and other adaptive categories keep differences close to the uncontrolled values in most species.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Trees and gene-cluster tables appear in the catalog, but the clade-preserving permutation test must be run.

## Builds on

- Finding: [[findings/ecotype_functional_differentiation--4eb80979|Every analysed species shows non-random functional differentiation between gene-content ecotypes]] (Extends retrieved work)
- Finding: [[findings/gc_ecotype_ecology--3541499c|Signal persists under continuous phylogenetic regression instead of ANI clusters]] (Insufficient literature evidence)
- Finding: [[findings/ecotype_analysis--38d98bec|Phylogeny dominates gene-content similarity in most species analyzed]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--environmental-versus-phylogenetic-drivers-of-gene-content--ce1800f0|Phylogeny-dominated result versus gene-content ecotypes that may be phylogenetic substructure]]
- Conflict: [[conflicts/conflict--genome-gc-content-as-an-ecological-signal--783cf1e1|Niche Differences in GC Effects Versus Uncontrolled Substructure in Gene-Content Ecotypes]]

## Closest published work

- [PMID 31611653](https://pubmed.ncbi.nlm.nih.gov/31611653/) Global ecotypes in the ubiquitous marine clade SAR86.
- [PMID 31615877](https://pubmed.ncbi.nlm.nih.gov/31615877/) Genomic Variations Underlying Speciation and Niche Specialization of Shewanella baltica.
- [PMID 33175127](https://pubmed.ncbi.nlm.nih.gov/33175127/) Divergence in environmental adaptation between terrestrial clades of the Bacillus cereus group.
- [PMID 33423895](https://pubmed.ncbi.nlm.nih.gov/33423895/) Mechanisms That Shape Microbial Pangenomes.

Papers 31611653 and 31615877 report functionally non-random ecotype or clade differences in single taxa without a tree-based null. This direction applies one across species.
