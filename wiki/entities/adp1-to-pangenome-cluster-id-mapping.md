---
type: "Method"
description: "A bridge joining ADP1 pangenome cluster IDs to Lakehouse gene clusters through member gene IDs."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md"]
aliases: ["cluster_id_mapping"]
---
# ADP1 to pangenome cluster ID mapping

The ADP1 to pangenome cluster ID mapping (also known as cluster_id_mapping) is a bridge that joins ADP1 pangenome cluster identifiers (IDs) to gene clusters in the [[entities/kbase-data-lakehouse|KBase Data Lakehouse]] through member gene IDs. It was built in the [[summaries/acinetobacter_adp1_explorer__REPORT|acinetobacter_adp1_explorer]] project, and the report states it is 100% complete. [src: acinetobacter_adp1_explorer]

## Key facts

- **Why a bridge was needed:** ADP1 uses mmseqs2-style cluster IDs (`NHSXFYEX_mmseqsCluster_NNNN`). The Lakehouse uses centroid gene IDs (`NC_005966.1_1024`). The two naming conventions have 0% direct string match. [src: acinetobacter_adp1_explorer] See [[concepts/join-key-validity-and-identifier-format-mismatches]] for the general problem.
- **How the bridge works:** Lakehouse cluster IDs map to member gene IDs in the `gene_genecluster_junction` table. Those gene IDs match the `feature_id` column in the ADP1 `pan_genome_features` table, which carries the ADP1-style `cluster_id`. [src: acinetobacter_adp1_explorer]
- **Result:** All 4,891 Lakehouse clusters mapped to 4,081 unique ADP1 clusters. Gene-level match was 100% across 43,754 genes. [src: acinetobacter_adp1_explorer]
- **Output file:** `data/cluster_id_mapping.csv` holds 4,891 rows. [src: acinetobacter_adp1_explorer, adp1_triple_essentiality] The notebook `03_cluster_id_mapping.ipynb` builds it. [src: acinetobacter_adp1_explorer]
- **Use:** The table lets any Lakehouse pangenome annotation, including eggNOG and functional predictions, be joined to ADP1 genes. [src: acinetobacter_adp1_explorer]

## Related use

The ADP1 deletion-phenotype analysis uses [[entities/kbase-ke-pangenome]] for pangenome cluster IDs and core/accessory status. It cross-references them through the `pangenome_cluster_id` column in `genome_features`. [src: adp1_deletion_phenotypes] See also [[summaries/adp1_deletion_phenotypes__REPORT]] and [[summaries/adp1_triple_essentiality__REPORT]].

## Caveats

The mapping goes through 3 tables. It is 100% complete, but the indirection could cause edge cases for clusters that split or merge between the two pangenome analyses. [src: acinetobacter_adp1_explorer]
