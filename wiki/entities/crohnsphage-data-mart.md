---
type: "Dataset"
description: "UC Davis / Arkin IBD and phage integrated data mart with documented lineage, schema, missing-data codes and mixed legacy/modern taxon naming."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pitfalls.md"]
aliases: ["CrohnsPhage", "CrohnsPhage integrated mart", "UC Davis CrohnsPhage mart"]
---
# CrohnsPhage data mart

The CrohnsPhage data mart is the UC Davis / Arkin integrated data mart for IBD and phage work. It ships with documented lineage, schema and missing-data codes. [src: discoveries] Its taxon names mix legacy and modern forms, which caused a concrete analysis failure. [src: ibd_phage_targeting, pitfalls]

## Key facts

- The mart ships with `lineage.yaml` (extract-transform-load provenance, changelog and known gaps), `schema_overview.yaml` (table inventory by category) and per-table YAML dictionaries. The dictionaries list columns, dtypes, null counts, unique counts and sample values. [src: discoveries]
- A `ref_missing_data_codes` table holds sentinel codes such as `PENDING_DAVE_LAB`, `PENDING_KUEHL` and `PENDING_HMP2_RAW`. They separate real NULLs from known-pending data. [src: discoveries]
- The discoveries digest says this documentation pattern makes large local marts agent-readable without live queries. [src: discoveries]
- The ibd_phage_targeting project used the local mart (v10, schema v2.4). It drew on `dim_samples`, `dim_participants`, `fact_taxon_abundance`, `fact_clinical_longitudinal`, `ref_taxonomy_crosswalk` and `crohns_patient_demographics.xlsx`. These supplied sample and participant metadata, MetaPhlAn3 and Kaiju taxonomy, severity markers and UC Davis demographics. [src: ibd_phage_targeting]
- One analysis (NB09a) used precomputed HMP2 metabolomics from the mart, with no raw-FASTQ reprocessing. [src: ibd_phage_targeting]
- Within the ecotype-assigned sample scope (8,489 samples in total), 45 sub-studies have at least 10 healthy-control (HC) samples. [src: pitfalls] Five sub-studies have at least 10 Crohn's disease (CD) samples. [src: pitfalls] No sub-study has at least 10 of both. [src: pitfalls] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

## Mixed legacy and modern taxon naming

`fact_taxon_abundance` holds three divergent name formats across cohorts: CMD_IBD short names, CMD_HEALTHY full MetaPhlAn3 lineage, and KUEHL_WGS Kaiju. [src: ibd_phage_targeting] The same database exports in different formats, for example `Faecalibacterium prausnitzii` against a full lineage ending in `s__Faecalibacterium_prausnitzii`. [src: pitfalls]

GTDB r214+ genus renames add a second split. CMD_IBD uses the modern names and CMD_HEALTHY uses legacy names. For example, `Bacteroides vulgatus` (CMD_HEALTHY) and `Phocaeicola vulgatus` (CMD_IBD) share one NCBI taxid but are treated as separate species. [src: pitfalls]

A naive pivot then splits one species into zero-overlap rows. [src: ibd_phage_targeting] It gives log₂FC ≈ 28 (≈ 2.68 × 10⁸ fold) for every renamed species, because one cohort's mean abundance collapses to pseudocount. [src: pitfalls]

The shipped `ref_taxonomy_crosswalk` does not fully fix this. It lists *B. vulgatus* and *P. vulgatus* as separate rows with different `canonical_name` values. Legacy `Bacteroides_X` rows have `ncbi_taxid = NaN` (not a number), so a join through taxid leaves them orphaned. [src: pitfalls]

The project's `data/species_synonymy.tsv` maps 2,417 aliases to 1,848 canonical species. It is grounded in crosswalk NCBI taxid matching, supplemented with GTDB r214+ genus renames. [src: ibd_phage_targeting] The ibd_phage_targeting project treats pre-computed `ref_*` tables as starting points that need verification, not as ground truth. [src: discoveries] More on this problem is in [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]].

## Caveats

The strict species × BGC interaction-term test in H3c (BGC = biosynthetic gene cluster) stayed untested. It needs species-stratified per-sample BGC abundance, which the current pre-computed mart slice lacks. [src: ibd_phage_targeting]

## Related pages

See [[summaries/ibd_phage_targeting__REPORT]], [[summaries/pitfalls]] and [[summaries/discoveries]].
