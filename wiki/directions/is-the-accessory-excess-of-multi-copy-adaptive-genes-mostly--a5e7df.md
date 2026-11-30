---
type: "Research direction"
description: "Adaptive functional categories are multi-copy more often than housekeeping ones, and the effect persists within accessory clusters. Does that excess come from insertion-sequence and transposase clusters, or does it persist after they are removed?"
hypothesis: "Most of the accessory multi-copy excess in the replication/recombination category comes from insertion-sequence and transposase clusters. The excess in defense, cell-envelope and transcription categories persists after those clusters are removed."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Cluster and domain tables are in the catalog, but per-genome multi-copy rates must be recomputed with domain-based flags."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.interproscan_domains", "kbase.ke_pangenome.genome", "kbase.ke_pangenome.gtdb_species_clade"]
findings: ["gene_copy_number_variation--f45c10db", "gene_copy_number_variation--da7adcbb", "gene_copy_number_variation--e491e2b6", "gene_copy_number_variation--bea2e593"]
conflicts: ["conflict--paralog-expansion-and-gene-copy-number-constraint--2752a5a1"]
papers: ["19002141"]
builds_on: ["findings/gene_copy_number_variation--f45c10db", "findings/gene_copy_number_variation--da7adcbb", "findings/gene_copy_number_variation--e491e2b6", "findings/gene_copy_number_variation--bea2e593", "conflicts/conflict--paralog-expansion-and-gene-copy-number-constraint--2752a5a1"]
projects: ["ecotype_functional_differentiation", "gene_copy_number_variation"]
topics: ["pangenome-structure-and-genome-evolution"]
---
# Is the accessory excess of multi-copy adaptive genes mostly transposition rather than adaptive paralogy?

Adaptive functional categories are multi-copy more often than housekeeping ones, and the effect persists within accessory clusters. Does that excess come from insertion-sequence and transposase clusters, or does it persist after they are removed?

## Hypothesis

Most of the accessory multi-copy excess in the replication/recombination category comes from insertion-sequence and transposase clusters. The excess in defense, cell-envelope and transcription categories persists after those clusters are removed.

## Why it matters

It would separate transposition-driven copy-number change from paralog expansion under selection. That decides whether the dosage-balance reading of copy-number constraint applies to adaptive genes.

## How to test it

In the 24 species spanning 5 phyla used for the copy-number analysis, flag clusters carrying transposase, integrase or IS-family domains. Recompute the carrier-weighted multi-copy rate by category, stratified by core versus accessory status, with and without flagged clusters. Compare the adaptive-to-housekeeping ratios in each stratum.

## What would support or refute it

Support: the replication/recombination category loses most of its accessory excess when flagged clusters are removed, while other adaptive categories keep a clear excess over housekeeping. Refute: the excess is unchanged after removal, or it vanishes in every adaptive category. Per-genome copy counts were not shown in the catalog and would need to be rebuilt.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Cluster and domain tables are in the catalog, but per-genome multi-copy rates must be recomputed with domain-based flags.

## Builds on

- Finding: [[findings/gene_copy_number_variation--f45c10db|Within accessory clusters the adaptive enrichment re-emerges]] (Insufficient literature evidence)
- Finding: [[findings/gene_copy_number_variation--da7adcbb|Adaptive accessory clusters carry most copy-number variation compared with adaptive core clusters]] (Insufficient literature evidence)
- Finding: [[findings/gene_copy_number_variation--e491e2b6|Adaptive COG categories are multi-copy more often than housekeeping categories]] (Insufficient literature evidence)
- Finding: [[findings/gene_copy_number_variation--bea2e593|Species-level class effect shrinks sharply once restricted to core clusters]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--paralog-expansion-and-gene-copy-number-constraint--2752a5a1|Housekeeping versus adaptive gene categories: a modest contrast or a sharp divide?]]

## Closest published work

- [PMID 19002141](https://pubmed.ncbi.nlm.nih.gov/19002141/) The evolution of animal chemosensory receptor gene repertoires: roles of chance and necessity.

PMID 19002141 treats gene-repertoire evolution in animal chemosensory families; it does not address bacterial multi-copy rates by functional class or the role of mobile elements.
