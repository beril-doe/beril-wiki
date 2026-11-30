---
type: "Research direction"
description: "Within species, does environmental similarity predict the content of particular functional categories (defense, mobile elements, unknown function) even when it barely predicts whole-genome gene content?"
hypothesis: "Environment explains more variation in defense (V) and mobile-element (L) gene content than in whole-genome gene content, after phylogeny is controlled. The whole-genome signal is weak because it dilutes these subsets."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows the needed tables, but per-category distance matrices and partial correlations for each species have to be computed."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.bakta_annotations", "kbase.ke_pangenome.alphaearth_embeddings_all_years", "kbase.ke_pangenome.phylogenetic_tree_distance_pairs", "kbase.ke_pangenome.genome"]
findings: ["ecotype_functional_differentiation--3b6894d0", "ecotype_functional_differentiation--7b08ff2a", "ecotype_analysis--9366534f", "ecotype_analysis--3c51caf0"]
conflicts: ["conflict--environmental-versus-phylogenetic-drivers-of-gene-content--1093d87e"]
papers: ["31611653", "37154706", "24451205", "37022232"]
builds_on: ["findings/ecotype_functional_differentiation--3b6894d0", "findings/ecotype_functional_differentiation--7b08ff2a", "findings/ecotype_analysis--9366534f", "findings/ecotype_analysis--3c51caf0", "conflicts/conflict--environmental-versus-phylogenetic-drivers-of-gene-content--1093d87e"]
projects: ["ecotype_analysis", "ecotype_functional_differentiation", "plant_microbiome_ecotypes"]
topics: ["ecotypes-and-environmental-gene-content-differentiation"]
---
# Does environment act on functional gene subsets such as defense and mobile elements rather than whole-genome gene content?

Within species, does environmental similarity predict the content of particular functional categories (defense, mobile elements, unknown function) even when it barely predicts whole-genome gene content?

## Hypothesis

Environment explains more variation in defense (V) and mobile-element (L) gene content than in whole-genome gene content, after phylogeny is controlled. The whole-genome signal is weak because it dilutes these subsets.

## Why it matters

Most species showed no environment effect on gene content. If the signal sits in a few categories, the weak whole-genome result does not mean environment is unimportant. It would also tell us where to look for adaptive genes.

## How to test it

For species in the ecotype analysis, rebuild pairwise gene-content distances separately for COG categories V, L, S and housekeeping categories, using gene-cluster presence tables and COG annotations. Rerun the partial correlation of each distance against AlphaEarth environmental distance, controlling for phylogenetic tree distance. Compare category-level effects with whole-genome effects across species.

## What would support or refute it

Support: V and L partial correlations with environment clearly exceed whole-genome values and housekeeping values in many species. Refute: category-level environment effects are as small as the whole-genome ones, or are absent once phylogeny is controlled.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows the needed tables, but per-category distance matrices and partial correlations for each species have to be computed.

## Builds on

- Finding: [[findings/ecotype_functional_differentiation--3b6894d0|Adaptive COG categories differentiate ecotypes with larger effect sizes than housekeeping categories]] (Candidate novel)
- Finding: [[findings/ecotype_functional_differentiation--7b08ff2a|Defense category V differentiates ecotypes in most species]] (Insufficient literature evidence)
- Finding: [[findings/ecotype_analysis--9366534f|Most species show no significant environment effect on gene content]] (Insufficient literature evidence)
- Finding: [[findings/ecotype_analysis--3c51caf0|Median environment partial correlation is very small across species]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--environmental-versus-phylogenetic-drivers-of-gene-content--1093d87e|Phylogeny Dominance Versus a Partly Rejected Phylogenetic Null in Gene-Content Drivers]]

## Closest published work

- [PMID 31611653](https://pubmed.ncbi.nlm.nih.gov/31611653/) Global ecotypes in the ubiquitous marine clade SAR86.
- [PMID 37154706](https://pubmed.ncbi.nlm.nih.gov/37154706/) Comparative Genomic Analyses of Lactococcus garvieae Isolated from Bovine Mastitis in China.
- [PMID 24451205](https://pubmed.ncbi.nlm.nih.gov/24451205/) Single-cell enabled comparative genomics of a deep ocean SAR11 bathytype.
- [PMID 37022232](https://pubmed.ncbi.nlm.nih.gov/37022232/) Quantifying Shared and Unique Gene Content across 17 Microbial Ecosystems.

Papers 31611653 and 24451205 describe ecotype-specific functional differences in single taxa. This direction asks across species whether environment effects are concentrated in defense and mobile gene subsets.
