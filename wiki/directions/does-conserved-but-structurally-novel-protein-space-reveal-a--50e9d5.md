---
type: "Research direction"
description: "Within core genes, which proteins have shallow alignments and mostly lack annotation, and what do they have in common?"
hypothesis: "Core proteins with very shallow alignments and no annotation concentrate in specific lineages and in genes with fitness phenotypes. This shows that the annotation gap in conserved genes is a lineage-sampling problem, not a property of the proteins."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The depth, cluster and annotation tables appear in the catalog. Mapping to UniProt accessions and fitness genes needs computation."
databases: ["kbase.ke_pangenome", "kescience.alphafold", "kescience.fitnessbrowser"]
tables: ["kescience.alphafold.alphafold_msa_depths", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.bakta_annotations", "kbase.ke_pangenome.gtdb_species_clade", "kescience.fitnessbrowser.gene"]
findings: ["alphafold_msa_annotation--0d54bd05", "alphafold_msa_annotation--164a1689", "alphafold_msa_annotation--3d2c7388", "alphafold_msa_annotation--929173c9"]
conflicts: []
papers: ["34599769", "34791371", "41273079", "41911251", "43018145"]
builds_on: ["findings/alphafold_msa_annotation--0d54bd05", "findings/alphafold_msa_annotation--164a1689", "findings/alphafold_msa_annotation--3d2c7388", "findings/alphafold_msa_annotation--929173c9"]
projects: ["alphafold_msa_annotation"]
topics: ["functional-dark-matter-and-annotation-resolution"]
---
# Does conserved-but-structurally-novel protein space reveal annotation gaps beyond alignment depth?

Within core genes, which proteins have shallow alignments and mostly lack annotation, and what do they have in common?

## Hypothesis

Core proteins with very shallow alignments and no annotation concentrate in specific lineages and in genes with fitness phenotypes. This shows that the annotation gap in conserved genes is a lineage-sampling problem, not a property of the proteins.

## Why it matters

It would show where new reference genomes and experiments would resolve the most conserved unknown proteins.

## How to test it

Take AlphaFold alignment depths for core gene clusters. Define the shallow-depth, hypothetical subset, then map it to GTDB taxonomy and to Fitness Browser genes through orthology or sequence match. Compare phenotype rates with deeper-alignment core genes. Stratify by core, auxiliary and singleton class.

## What would support or refute it

Support: the subset clusters in a few lineages and carries measurable fitness phenotypes at rates similar to annotated core genes. Refute: it is spread evenly across lineages, or it lacks phenotypes.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The depth, cluster and annotation tables appear in the catalog. Mapping to UniProt accessions and fitness genes needs computation.

## Builds on

- Finding: [[findings/alphafold_msa_annotation--0d54bd05|Core genes' lower hypothetical rate coexists with a structurally novel subset]] (Candidate novel)
- Finding: [[findings/alphafold_msa_annotation--164a1689|Core genes have much deeper MSAs than accessory genes]] (Candidate novel)
- Finding: [[findings/alphafold_msa_annotation--3d2c7388|Paradox subset differs sharply from core genes overall in hypothetical rate]] (Insufficient literature evidence)
- Finding: [[findings/alphafold_msa_annotation--929173c9|Structurally novel conserved core proteins are mostly hypothetical]] (Insufficient literature evidence)

## Closest published work

- [PMID 34599769](https://pubmed.ncbi.nlm.nih.gov/34599769/) Applying and improving AlphaFold at CASP14.
- [PMID 34791371](https://pubmed.ncbi.nlm.nih.gov/34791371/) AlphaFold Protein Structure Database: massively expanding the structural coverage of protein-sequence space with high-accuracy models.
- [PMID 41273079](https://pubmed.ncbi.nlm.nih.gov/41273079/) AlphaFold Protein Structure Database 2025: a redesigned interface and updated structural coverage.
- [PMID 41911251](https://pubmed.ncbi.nlm.nih.gov/41911251/) ECOD: Classification of domains in AFDB Swiss-Prot structure predictions.
- [PMID 43018145](https://pubmed.ncbi.nlm.nih.gov/43018145/) AlphaFold-based structural analysis of the Treponema pallidum proteome provides a clearer prediction of the organism's biological and pathogenic attributes.

PMID 34791371 and 41273079 describe the structure database. They do not cross alignment depth with pangenome class and annotation state.
