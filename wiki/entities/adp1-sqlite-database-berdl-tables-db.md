---
type: "Dataset"
description: "A 15-table SQLite database integrating genome, annotation, metabolic model, phenotype and proteomics data for ADP1 and 13 related genomes."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/respiratory_chain_wiring__REPORT.md"]
aliases: ["ADP1 database", "berdl_tables.db"]
---
# ADP1 SQLite database (berdl_tables.db)

The ADP1 SQLite database (`berdl_tables.db`) integrates genome, annotation, metabolic model, phenotype and proteomics data for ADP1 and 13 related genomes. [src: acinetobacter_adp1_explorer] Several ADP1 projects use specified tables from it. [src: adp1_deletion_phenotypes, aromatic_catabolism_network, respiratory_chain_wiring]

## Key facts

- The database contains 15 tables with 461,522 total rows and 135 MB of data for ADP1 and 13 related genomes. [src: acinetobacter_adp1_explorer] A second report describes the file as 136 MB and not stored in git. [src: adp1_triple_essentiality]
- The 15 tables are interconnected through 27 relationship pairs, which are shared columns. [src: acinetobacter_adp1_explorer]
- The core data flow runs from `genome` to `genome_features` (annotations, essentiality, proteomics, growth), then to `pan_genome_features` (pangenome context), `genome_reactions` (metabolic model), `gene_phenotypes` (phenotype associations) and `growth_phenotypes_detailed` (FBA predictions). FBA is flux balance analysis. [src: acinetobacter_adp1_explorer]
- The database integrates ADP1 genome features with experimental phenotype data, FBA predictions and pangenome annotations from the [[entities/kbase-data-lakehouse|KBase Data Lakehouse]]. [src: adp1_triple_essentiality]
- The `gene_phenotypes` table has 239,584 rows. [src: adp1_triple_essentiality]

## The genome_features table

The central `genome_features` table has 5,852 genes and 51 annotation columns spanning six data modalities. [src: acinetobacter_adp1_explorer, adp1_triple_essentiality] Coverage differs by modality:

| Modality | Coverage |
|---|---|
| TnSeq (transposon sequencing) essentiality | 58% [src: acinetobacter_adp1_explorer] |
| Pangenome classification | 54% [src: acinetobacter_adp1_explorer] |
| Proteomics across 7 strains | 41% [src: acinetobacter_adp1_explorer] |
| Mutant growth fitness on 8 carbon sources | 39% [src: acinetobacter_adp1_explorer] |
| FBA metabolic flux | 15% [src: acinetobacter_adp1_explorer] |
| Functional annotations via COG (clusters of orthologous groups), KO (KEGG ortholog), Pfam and UniRef | 34-55% [src: acinetobacter_adp1_explorer] |

No single gene has data across all six modalities. Pairwise overlaps are substantial, particularly between essentiality, pangenome and proteomics. [src: acinetobacter_adp1_explorer] See [[concepts/annotation-source-disagreement-and-coverage]] for how annotation sources compare.

## Data types the database contributes

The report states that the database brings several data types not available elsewhere in the KBase Data Lakehouse. [src: acinetobacter_adp1_explorer]

- Mutant growth fitness on 8 carbon sources. ADP1 is absent from the Fitness Browser, so this is the only source of condition-specific fitness data for the organism in the lakehouse. [src: acinetobacter_adp1_explorer]
- Proteomics across 7 engineered strains, with quantitative protein abundances for wild-type and aromatic amino acid pathway mutants. [src: acinetobacter_adp1_explorer]
- TnSeq-based essentiality calls on both minimal and LB media. [src: acinetobacter_adp1_explorer]

The database also supplies FBA predictions with gapfilling metadata, which enable model-experiment concordance analysis. [src: acinetobacter_adp1_explorer] See [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]].

## Use in projects

- The explorer project used all 15 tables, covering the ADP1 genome, annotations, metabolic model, phenotypes and proteomics. [src: acinetobacter_adp1_explorer] See [[summaries/acinetobacter_adp1_explorer__REPORT]].
- The deletion-phenotype project used `genome_features` for growth ratios, TnSeq essentiality and functional annotations of 5,852 ADP1 genes. [src: adp1_deletion_phenotypes] See [[summaries/adp1_deletion_phenotypes__REPORT]].
- The aromatic catabolism project used `genome_features`, `gene_phenotypes` and `gene_reaction_data` for growth ratios, FBA predictions across 230 conditions and gene-reaction mappings. [src: aromatic_catabolism_network] See [[summaries/aromatic_catabolism_network__REPORT]].
- The respiratory chain project used the same three tables plus `genome_reactions`, for growth ratios, FBA predictions and reaction stoichiometry. [src: respiratory_chain_wiring] See [[summaries/respiratory_chain_wiring__REPORT]].
- The triple-essentiality project used the shared copy at `user_data/berdl_tables.db`. [src: adp1_triple_essentiality] See [[summaries/adp1_triple_essentiality__REPORT]].
