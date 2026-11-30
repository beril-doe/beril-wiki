---
type: "Dataset"
description: "Lakehouse genome collection keyed by CDM UUIDs with string-typed coordinates and billion-row junction tables."
sources: ["summaries/gene_function_ecological_agora__REPORT.md", "summaries/pitfalls.md"]
aliases: ["CDM genomes"]
---
# kbase_genomes

This page covers kbase_genomes, also called CDM genomes, a genome collection in the [[entities/kbase-data-lakehouse|KBase Data Lakehouse]] keyed by CDM UUIDs with string-typed coordinates and billion-row junction tables. [src: pitfalls]

## Key facts

### Identifiers

All primary keys are CDM UUIDs. The `name` table maps external gene IDs to CDM UUIDs. To map an external `gene_id`, such as a pangenome `gene_id`, to internal IDs, query `name.name = '<external_id>'` and read `name.entity_id`. [src: pitfalls] See [[concepts/join-key-validity-and-identifier-format-mismatches]] for related identifier problems.

There is no direct `genome_id` column. Genomes are identified by `contig_collection_id`, and you can cross-reference them through `name` or `gtdb_taxon_id`. [src: pitfalls]

### Types

Numeric columns (`length`, `start`, `end`, `gc_content` and the coordinates) are stored as STRING. Cast them before you compare them. [src: pitfalls]

### Size and query safety

Most junction tables have about 1 billion rows, so never query them without filters. The `feature` table, the `encoded_feature` table and the `*_x_*` junction tables are all about 1B rows. Filter on a key before you scan any of them. [src: pitfalls]

The `protein` table is deduplicated, with 253M unique sequences for about 1B features. Many features therefore share the same `protein_id`. [src: pitfalls]

### Use in gene-neighborhood work

The `feature`, `contig_x_feature` and `name` tables support the P4-D2 gene-neighborhood cross-walk. That cross-walk uses 1B feature records with start, end, strand and contig. It also uses a 1B-row name table that maps pangenome gene_id to feature_id. [src: gene_function_ecological_agora] For platform scale, see [[concepts/entity-class-depth-and-data-volume-of-a-biological-data-platform]]. See also [[summaries/gene_function_ecological_agora__REPORT]] and [[summaries/pitfalls]].
