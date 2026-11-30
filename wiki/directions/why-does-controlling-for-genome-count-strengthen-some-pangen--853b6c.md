---
type: "Research direction"
description: "What determines whether adjusting for genome count suppresses an association with pangenome openness or removes an artifact?"
hypothesis: "Adjusting for genome count strengthens associations whose predictor is measured per species independent of depth (such as pathway variability), and shrinks those whose predictor is a depth-sensitive fraction of rare clusters (such as CAZyme density with cloud fraction)."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Pangenome tables are in the catalog, but subsampled pangenome openness must be recomputed."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.pangenome", "kbase.ke_pangenome.gtdb_species_clade", "kbase.ke_pangenome.gtdb_metadata"]
findings: ["pathway_capability_dependency--342cfb41", "metabolic_capability_dependency--3bcc11af"]
conflicts: ["conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--97db0322"]
papers: ["16172379", "37567624", "32975504"]
builds_on: ["findings/pathway_capability_dependency--342cfb41", "findings/metabolic_capability_dependency--3bcc11af", "conflicts/conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--97db0322"]
projects: ["cazyme_pangenome_ecology", "metabolic_capability_dependency", "pathway_capability_dependency"]
topics: ["sampling-coverage-and-statistical-confounding"]
---
# Why does controlling for genome count strengthen some pangenome associations and shrink others?

What determines whether adjusting for genome count suppresses an association with pangenome openness or removes an artifact?

## Hypothesis

Adjusting for genome count strengthens associations whose predictor is measured per species independent of depth (such as pathway variability), and shrinks those whose predictor is a depth-sensitive fraction of rare clusters (such as CAZyme density with cloud fraction).

## Why it matters

It would give a rule for when a genome-count correction can be trusted. That affects many gene-content and pangenome claims.

## How to test it

For the same set of species in the pangenome tables, compute openness, pathway variability and a rare-cluster-based predictor. Repeat raw, partial and downsampled analyses at fixed genome counts (for example 20, 50, 100 genomes per species). Compare how each predictor's association changes with depth.

## What would support or refute it

Support: depth-sensitive predictors lose their association under fixed-depth subsampling while depth-independent ones keep or gain strength. Refute: both predictor types change the same way, so the divergence comes from other differences between the two projects.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Pangenome tables are in the catalog, but subsampled pangenome openness must be recomputed.

## Builds on

- Finding: [[findings/pathway_capability_dependency--342cfb41|Pathway variability strongly predicts pangenome openness across bacterial species]] (Candidate novel)
- Finding: [[findings/metabolic_capability_dependency--3bcc11af|Latent pathway fraction rises with pangenome openness across species clades]] (Candidate novel)
- Conflict: [[conflicts/conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--97db0322|Genome-count correction: does it shrink or strengthen the pangenome openness association?]]

## Closest published work

- [PMID 16172379](https://pubmed.ncbi.nlm.nih.gov/16172379/) Genome analysis of multiple pathogenic isolates of Streptococcus agalactiae: implications for the microbial "pan-genome".
- [PMID 37567624](https://pubmed.ncbi.nlm.nih.gov/37567624/) Pangenome analysis reveals the genetic basis for taxonomic classification of the Lactobacillaceae family.
- [PMID 32975504](https://pubmed.ncbi.nlm.nih.gov/32975504/) Phylogenetic and genomic analysis reveals high genomic openness and genetic diversity of Clostridium perfringens.

16172379 and 37567624 describe open pangenomes, but do not test how genome-count control behaves across predictor types.
