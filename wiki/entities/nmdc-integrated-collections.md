---
type: "Dataset"
description: "National Microbiome Data Collaborative biosample registry and integrated multi-omics, embeddings and ontology tables (nmdc_metadata, nmdc_arkin)."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/nmdc_context_audit__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
aliases: ["NMDC", "NMDC Arkin", "covstats_taxonomy_rollup", "nmdc_arkin", "nmdc_metadata", "nmdc_results"]
---
# NMDC integrated collections

NMDC integrated collections are the National Microbiome Data Collaborative tables in the KBase Data Lakehouse. The inventory lists 16,640 NMDC biosamples. The `nmdc_arkin` collection supplies integrated multi-omics, ML embeddings, ontology and reactions. [src: berdl_data_atlas] The page draws on the platform inventory, an ENIGMA genus atlas that uses these tables, a soil metabolic analysis, and several other projects that used the tables for validation, plus a context audit and a pitfalls digest. [src: berdl_data_atlas, enigma_carbon_census_1, discoveries, nmdc_context_audit]

## Key facts

The [[entities/kbase-data-lakehouse|KBase Data Lakehouse]] `nmdc_metadata` table `biosample_set` is the NMDC biosample registry. The `nmdc_arkin` collection provides these tables: `kraken_gold`, `gottcha_gold`, `metatranscriptomics_gold`, `nom_gold`, `embeddings_v1`, `trait_features`, `rhea_reactions`, `go_terms` and `ec_terms`. The `nmdc` tenant has the broadest coverage, spanning 11 topics with entropy 2.61. [src: berdl_data_atlas]

Reported volumes:
- 75,119,498 metatranscriptomic abundance rows (NMDC GOLD). [src: berdl_data_atlas] A second statement gives 75M such rows. [src: berdl_data_atlas]
- 29,023,980 kraken taxonomic profile rows. [src: berdl_data_atlas]
- 482,669 gottcha taxonomic profile rows. [src: berdl_data_atlas]
- 9,928,244 NOM mass spec assignments. [src: berdl_data_atlas]
- 48,196 GO (Gene Ontology) terms in the NMDC integrated collection. [src: berdl_data_atlas]
- 8,813 EC (Enzyme Commission) terms in the NMDC integrated collection. [src: berdl_data_atlas]

For environmental abundance and multi-omics, the report recommends `nmdc_arkin`. Join taxa on `ncbi_taxon_id` and biogeochemistry on `sample_id`. The report says UC4 (`nmdc` to `protect`) and UC5 (`nmdc` to `refdata`) both depend on this multi-omics layer. [src: berdl_data_atlas]

## Provenance, scale and currency (context audit)

The context audit classifies `nmdc.metadata` and `nmdc.results` as genuine NMDC resources produced by the NMDC program (DOE-BER). NMDC is the National Microbiome Data Collaborative, and its LinkML-based data model defines the `*_set` schema in `nmdc.metadata`. By contrast, it classifies `kbase.nmdc_arkin` as an other-group derivation from LBNL Arkin Lab. The Arkin derivative adds embeddings and traits that do not exist upstream. [src: nmdc_context_audit]

- The genuine NMDC biosample universe in `nmdc.metadata.biosample_set` has 16,640 samples. The co-hosted NCBI mirror has 51.7M, a ~3,000× difference not signaled by their names. [src: nmdc_context_audit]
- `kbase.nmdc_arkin` was last committed on 2026-05-27 (freshness ~6 weeks). [src: nmdc_context_audit]
- `nmdc.metadata`, `nmdc.results` and `nmdc.ref_data` were last committed on 2026-05-20 (~7 weeks). [src: nmdc_context_audit]
- The `berdl_data_atlas` project tags Rhea/GO reference ontologies under `nmdc_arkin` as "NMDC integrated," which blurs provenance. [src: nmdc_context_audit]
- Row counts on all NMDC tables, including `nmdc.results.annotation_kegg_orthology` with 1.83B rows, return instantly through Iceberg metadata with `SELECT COUNT(*)`. [src: nmdc_context_audit]

The audit drew on these tables:
- `nmdc_metadata`: `biosample_set`, `study_set`, `data_generation_set`, `workflow_execution_set`, `functional_annotation_agg`. [src: nmdc_context_audit]
- `nmdc_results`: `annotation_kegg_orthology`, `annotation_statistics`, `gtdbtk_bacterial_summary`, `checkm_statistics`. [src: nmdc_context_audit]
- `kbase_nmdc_arkin`: `taxonomy_dim`, `metabolomics_gold`, `embeddings_v1`, `omics_files_table`, `study_table`. [src: nmdc_context_audit]

## Table and key pitfalls

### Identifiers and joins
In `nmdc_arkin`, `metabolomics_gold`, `kraken_gold`, `centrifuge_gold` and `gottcha_gold` use `file_id` and `file_name` as primary identifiers, not `sample_id`. Queries with `sample_id` raise `AnalysisException: UNRESOLVED_COLUMN` and stop notebook execution. The recommended join key is `file_id` for classifier and metabolomics tables. [src: pitfalls]

Direct `file_id` joins between the classifier tables (`centrifuge_gold`, `kraken_gold`, `gottcha_gold`) and `metabolomics_gold` always return zero rows, because the two sets of tables use non-overlapping `file_id` prefixes. Classifier files use `nmdc:dobj-11-*` (metagenomics workflow outputs). Metabolomics files use `nmdc:dobj-12-*` (metabolomics workflow outputs). They are different workflow outputs for the same biosample and are linkable only through the biosample `sample_id`, such as `nmdc:bsm-11-*`. The bridge is `omics_files_table` (385,562 rows, confirmed). It has `file_id`, `sample_id`, `study_id`, `workflow_type` and `file_type` columns. Notebook NB02 of `nmdc_community_metabolic_ecology` systematically scans `nmdc_arkin` for tables with both `file_id` and `sample_id`. [src: pitfalls]

The `taxonomy_features` table has no `sample_id` or `file_id` column. Its columns are numeric NCBI taxon IDs such as 7, 11, 33 and 34. Selecting `sample_id` from it fails immediately. The report describes it as a pivoted matrix whose rows are likely samples and whose columns are taxon abundances. For tidy joins, use `kraken_gold`, `centrifuge_gold` or `gottcha_gold`, which have `file_id`, `rank`, `name`/`label` and `abundance` columns. [src: pitfalls]

The `metabolomics_gold` table has `kegg` (string KEGG compound ID), `chebi` (double ChEBI ID), `name` (string compound name), `inchi`, `inchikey` and `smiles`. Column names with spaces, such as `Molecular Formula` and `Area`, need backtick quoting. The `annotation_terms_unified` table is a gene-annotation lookup (COG/EC/GO/KEGG terms) and cannot serve as a metabolite compound lookup. [src: pitfalls]

Native `nmdc.results` tables are keyed by `data_object_id` / `workflow_run_id`. They connect to biosamples and studies through `nmdc.metadata.biosample_to_workflow_run` and then `biosample_set_associated_studies`, which links 99%+ of classified runs. NMDC pools biosamples in 1,067/2,759 ReadbasedAnalysis runs, so biosample-level joins inflate n through pseudoreplication. The report recommends `workflow_run_id`-level analysis. [src: euk_in_prok_correlates]

### abiotic_features and other tables
The `abiotic_features` table uses `sample_id` as its primary key. Most of its numeric columns carry a `_has_numeric_value` suffix, for example `annotations_tot_org_carb_has_numeric_value`. The pH column is `annotations_ph`, with no suffix, whereas temperature and depth do use the suffix. Using a bare name without the required suffix raises `UNRESOLVED_COLUMN`. `annotations_water_content` does not exist. The report recommends `annotations_diss_org_carb_has_numeric_value` and `annotations_conduc_has_numeric_value` instead. [src: pitfalls]

The pitfalls digest states two typing facts that disagree. One says the columns are already `double`, so `CAST` is unnecessary but harmless. Another says the numeric measurement columns, including `annotations_ammonium_has_numeric_value`, `annotations_ph` and `annotations_temp_has_numeric_value`, are STRING and need casting before numeric comparison. [src: pitfalls] Casting is safe under either statement.

The table stores `0.0` rather than `NULL` for unmeasured variables, and the report recommends replacing zeros with NaN (not a number) before analysis. [src: pitfalls] The schema includes:
- `sample_id`, `annotations_ph`, and temperature, depth, maximum-depth and minimum-depth numeric fields. [src: pitfalls]
- Total organic carbon, total nitrogen content, dissolved organic carbon, conductance, dissolved oxygen, ammonium, total phosphorus, soluble reactive phosphorus and carbon-nitrogen ratio fields. [src: pitfalls]
- Chlorophyll, calcium, magnesium, potassium, manganese and sample-size fields. [src: pitfalls]

The `trait_features` table exposes ~90 functional groups as individual `functional_group:*` columns rather than rows, so long-form conversion needs `stack(...)`, not `GROUP BY`. Embedding dimensions vary: `embeddings_v1` is 256-dim, while abiotic, biochemical, taxonomy and trait embeddings differ, so do not assume a fixed dimensionality. [src: pitfalls]

## Use by other projects

Several projects used these collections in different roles.
- The eukaryotes-in-prokaryotes project analyzed native `nmdc.results` GOTTCHA2 classifications from 2,759 NMDC ReadbasedAnalysis runs across 9 studies. [src: euk_in_prok_correlates] It used `nmdc_results` (`gottcha2_classification_report`, `kraken2_classification_report`, `centrifuge_output_report_file`) for per-run read-based taxonomy and eukaryotic fraction. [src: euk_in_prok_correlates] It used `nmdc_metadata` (`biosample_set`, `biosample_to_workflow_run`, `biosample_set_associated_studies`, `data_generation_set*`, `instrument_set`) for predictors and study linkage. [src: euk_in_prok_correlates] It used `kbase_nmdc_arkin` (`gottcha_gold`, `kraken_gold`, `centrifuge_gold`, `omics_files_table`) for the initial classifier snapshot and feasibility scan. [src: euk_in_prok_correlates] NMDC does not populate DNA-extraction kit, size fractionation/filtration, host-depletion method or library-prep fields, so wet-lab factors could not be tested. [src: euk_in_prok_correlates]
- The functional dark matter report used `nmdc_arkin` `taxonomy_features`, `abiotic_features`, `taxonomy_dim` and `trait_features` for independent environmental validation, through a genus-level taxonomy bridge and trait-condition concordance analysis. [src: functional_dark_matter] A two-tier bridge (`gtdb_metadata` ncbi_taxid plus `taxonomy_dim` fallback) mapped 5 of 6 carrier genera to 47 NMDC taxon columns across 6,365 metagenomic samples. [src: functional_dark_matter] All 4 testable pre-registered predictions were confirmed. [src: functional_dark_matter] The report calls these independent because the NMDC metagenomic samples are entirely separate from the pangenome-based carrier analysis. [src: functional_dark_matter] It did not use NMDC proteomics (346K observations) or metabolomics (3.1M observations). [src: functional_dark_matter]
- The gene-function ecological agora audit found NMDC species-taxid overlap covers 9.4% (1,791 species) of 18,989 species, as supplementary sample-level data. [src: gene_function_ecological_agora] The `taxonomy_features` table provides P4-D1 NMDC sample-level taxa enrichment at that coverage. [src: gene_function_ecological_agora]
- The NEON MAG project found that the `nmdc_arkin` _gold tables return zero NEON rows. [src: neon_mag_functional_discovery] It used `nmdc_metadata` tables for study, biosample, MAG, workflow and per-workflow KO/COG/Pfam data. [src: neon_mag_functional_discovery] It excluded the `_gold` tables by design for zero NEON coverage, along with external NEON portal data. [src: neon_mag_functional_discovery]
- The PHB (polyhydroxybutyrate) granule project used `nmdc_arkin` tables for metagenomic cross-validation of PHB inference from taxonomic composition and abiotic correlations. [src: phb_granule_ecology] A two-tier mapping (`gtdb_metadata` NCBI taxid to GTDB genus bridge for 2,336 columns; direct genus matching via `taxonomy_dim` for 678 more) mapped 3,014/3,492 (86.3%) NMDC taxon columns. [src: phb_granule_ecology] Scores for 6,365 samples were abundance-weighted sums of genus-level phaC prevalence, with a median 87.2% of abundance matched to pangenome genera. [src: phb_granule_ecology] Scores correlated with depth at Spearman rho = -0.119, p = 1.14 x 10^-21. [src: phb_granule_ecology] NMDC studies are biased toward terrestrial/soil environments, underrepresenting the full environmental gradient. [src: phb_granule_ecology] The report proposes using `study_table` ecosystem columns and `env_triads_flattened` ENVO terms for richer labels. [src: phb_granule_ecology]
- The prophage ecology report used `taxonomy_features`, `taxonomy_dim`, `abiotic_features` and `study_table` for metagenomic cross-validation of prophage burden. [src: prophage_ecology] It applied genus-level pangenome-derived prophage burden scores to 6,365 NMDC metagenomic samples through two-tier taxonomy mapping (GTDB metadata bridge plus `taxonomy_dim` genus matching). [src: prophage_ecology] With 87.2% median matching coverage, it found 57 significant module-abiotic correlations (FDR < 0.05). [src: prophage_ecology]
- The plant microbiome ecotypes report used `taxonomy_features` and `study_table` for community ecology co-occurrence data. [src: plant_microbiome_ecotypes] Its NMDC taxonomy bridge matched 260 of 322 genera (80.7%) to GTDB [src: plant_microbiome_ecotypes] and lost 62 genera (19.3%). [src: plant_microbiome_ecotypes] All 69 genera in 348 soil/rhizosphere samples had GapMind data across 80 pathways. [src: plant_microbiome_ecotypes] A PGP (plant growth promoting)–pathogen exclusion C-score analysis was not feasible, because the co-occurrence data held only 0 PGP-dominant and 2 pathogen-dominant genera, with the other 67 dual-nature. [src: plant_microbiome_ecotypes] A Phase 2b re-test on refined cohorts found 0 PGP-dominant, 3 pathogen-dominant and 66 dual-or-mixed of 69 NMDC co-occurring genera. [src: plant_microbiome_ecotypes]
- The snipe defense system report used NMDC metagenome annotations. [src: snipe_defense_system] Its NMDC ecosystem breakdown was limited because only 2 samples matched the API (application programming interface) query format, and the report suggests interactive MCP tool queries would improve coverage. [src: snipe_defense_system] The output `nmdc_duf4041_ecosystems.csv` holds NMDC ecosystem category counts. [src: snipe_defense_system]

## Genus atlas use (ENIGMA carbon census)

The census used `covstats_taxonomy_rollup`, `sample_file_lookup` and `biosample_set` for terrestrial and freshwater genus abundance and ENVO/GOLD environmental labels. ENVO is the Environment Ontology. It placed implicated utilizer genera across terrestrial and freshwater NMDC environments, with Planet Microbe as a marine contrast. [src: enigma_carbon_census_1] See [[entities/planet-microbe]].

### Scale and labels
- The atlas has 3825 taxonomy-bearing metagenomes. The denominator is the set of covstats files with taxonomy. [src: enigma_carbon_census_1]
- It detects 83/86 implicated genera in 1719 metagenomes. [src: enigma_carbon_census_1]
- It is 99% sample-labeled through two independent ontologies, the ENVO MIxS triad and the GOLD ecosystem path. [src: enigma_carbon_census_1]
- Environment labels come from `nmdc_metadata.biosample_set`, joined to covstats `sample_id` through `kbase.nmdc_arkin.sample_file_lookup`. [src: enigma_carbon_census_1]
- This join gives 99% coverage, against about 13% for `study_table` GOLD alone. [src: enigma_carbon_census_1]
- The macro-environment distribution is soil 2260, freshwater 723, periphyton 472, plant 119 and sediment 42. [src: enigma_carbon_census_1]

### Abundance results
The report calls label-free outlier discovery its most defensible signal. Top genus-by-sample relative-abundance spikes are Nocardioides 0.43 in periphyton epipsammon, Hydrogenophaga 0.28 in periphyton epiphyton and Mycobacterium 0.22 in soil. Outliers peak in periphyton (34 genera) and soil (32). [src: enigma_carbon_census_1]

The soil-versus-freshwater contrast is labeled exploratory by the report. Soil-enriched genera include Mycobacterium (log2 +5.09) and Terriglobus (log2 +5.29). Nitrobacter is soil-enriched at log2 +4.79. Afipia, Streptomyces, Nocardioides and Mesorhizobium are also soil-enriched. Freshwater-enriched genera are aquatic Betaproteobacteria: Cellvibrio has log2 −2.19, and Curvibacter, Rhodoferax, Comamonas and Acidovorax are also freshwater-enriched. The periphyton class (freshwater epilithon/epipsammon/epiphyton biofilms) is a strong reservoir for Rhizobacter, Variovorax, Polaromonas, Methylibium, Sphingomonas and Hydrogenophaga at ~96–97% prevalence and mean relative abundance ~0.005–0.009. [src: enigma_carbon_census_1]

### Pitfalls
- NMDC covstats and Planet Microbe `taxonomy.name` are species-level. Genus-level abundance needs species-to-genus aggregation first. [src: enigma_carbon_census_1]
- Filtering on bare genus names matches only near-zero genus-rank reference rows. This bug first gave 0/68 marine genera. [src: enigma_carbon_census_1]
- The denominator is 3825 taxonomy-bearing covstats files, not the ~6700 `sample_file_lookup` rows. Using the lookup count deflates relative abundances by ~1.75×. [src: enigma_carbon_census_1]

## Community metabolic ecology on NMDC soils

The analysis correlated community-weighted [[entities/gapmind|GapMind]] amino acid biosynthesis completeness with ambient amino acid metabolomics across 131 NMDC soil samples, using Spearman correlation. The results lean toward the Black Queen Hypothesis (BQH), but only two pathways reach significance. [src: discoveries] See [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]].

Inputs came from `nmdc_arkin`: `centrifuge_gold`, `omics_files_table`, `study_table` and `abiotic_features`. `metabolomics_gold` supplied per-sample LC-MS metabolomics, 3.1M records across 48 studies. [src: nmdc_community_metabolic_ecology] Sample counts were:

| Dataset | Samples |
|---|---|
| Community pathway matrix (80 GapMind pathways: 18 aa, 62 carbon) | 220 [src: nmdc_community_metabolic_ecology] |
| Metabolomics overlap (at least one metabolomics file) | 175 [src: nmdc_community_metabolic_ecology] |
| H1 analysis matrix (aa pathway completeness and metabolomics) | 131 [src: nmdc_community_metabolic_ecology] |
| Analysis-ready merged matrix (pathway, metabolomics, abiotic) | 174 [src: nmdc_community_metabolic_ecology] |

The 220-sample cohort had 126 Soil, 33 Freshwater and 61 with unrecorded ecosystem type. `data/nmdc_sample_inventory.csv` has ~220 rows of taxonomy and metabolomics coverage per study. `data/nmdc_classifier_comparison.csv` has 3 rows summarizing kraken, centrifuge and gottcha classifiers. [src: nmdc_community_metabolic_ecology]

- 11/13 tested amino acid pathways trend in the BQH-predicted negative direction (binomial sign test p = 0.011). [src: discoveries]
- Two pathways reach FDR (false discovery rate) significance at BH-corrected q < 0.05. These are leucine (r = −0.390, q = 0.022, n = 62) [src: discoveries] and arginine (r = −0.297, q = 0.049, n = 80). [src: discoveries]
- Methionine has the largest effect (r = −0.496), but is underpowered and not significant (n = 18, q = 0.117). [src: discoveries]
- Tyrosine is a non-significant outlier against the BQH (r = +0.42). The report suggests this likely reflects alternative production through phenylalanine hydroxylation. [src: discoveries]
- The leucine signal is robust to soil-only stratification (q = 0.022 unchanged) and to study-level blocking. [src: discoveries]
- The report describes this as the first demonstration, using public multi-omics data, that community-weighted pangenome completeness correlates with measured metabolite pools at landscape scale. [src: discoveries]

### Ecosystem structure and confounding
The report identifies carbon substrate availability, not amino acid biosynthesis capacity, as the main driver of ecosystem differences. [src: discoveries] See [[concepts/ecosystem-differentiation-of-community-metabolic-potential]].
- In a PCA (principal component analysis) of the 220-sample × 80-pathway completeness matrix, PC1 (principal component 1) explains 49.4% of variance. It nearly separates Soil from Freshwater (Mann-Whitney p < 0.0001; median PC1 Soil = +3.86, Freshwater = −6.28). [src: discoveries]
- PC1 loadings are dominated by carbon utilization pathways (glucuronate, fumarate, succinate, cellobiose, galactose), not amino acid pathways. [src: discoveries]
- Amino acid pathways load more on PC2 (16.6%), which separates sub-clusters within Soil. [src: discoveries]
- 17/18 amino acid pathways differ across ecosystem types (q < 0.05, Kruskal-Wallis), but the report names carbon substrate availability as the primary driver. [src: discoveries]
- The report warns that carbon substrate range will confound amino acid pathway analyses unless controlled. It recommends PC1-residualized or ecosystem-stratified BQH tests. [src: discoveries]

### Study composition
In the 131-sample dataset, 95% of samples (125/131) come from one NMDC study, nmdc:sty-11-r2h77870. The other 6 come from a second study, nmdc:sty-11-547rwq94. [src: discoveries, nmdc_community_metabolic_ecology] Cross-study LC-MS (liquid chromatography-mass spectrometry) protocol heterogeneity is therefore effectively absent as a confounder. The leucine signal is internally consistent within one analytical protocol. The report recommends counting study-level sample representation before treating aggregate NMDC metabolomics as cross-study. [src: discoveries] See [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]].

### Metabolomics annotation limits
- Only ~2% of compounds in `nmdc_arkin.metabolomics_gold` have KEGG compound IDs. [src: discoveries]
- Pathway matching therefore uses compound-name substring patterns, not KEGG-based ontologies. [src: discoveries]
- Substring matching risks collisions, such as 'leucine' inside 'isoleucine'. The report recommends first-match-wins ordering with longer patterns first. [src: discoveries]
- Chorismate is rarely detected. Shikimic acid and 3-dehydroshikimic acid proxy it, but reflect precursor availability, not pool size. [src: discoveries]
- Three pathways (cys, his, lys) are untestable in the 175-sample overlap cohort because their compounds were not detected. [src: discoveries]
- Improving KEGG compound annotations in `metabolomics_gold` for the 3 missing amino acid pathways (cys, his, lys) would expand the H1 test set from 13 to 16 testable pathways. [src: nmdc_community_metabolic_ecology]

## Caveats

Based on agent memory, the platform report states that NMDC metabolomics (3.1M), proteomics (346K) and lipidomics (1.4M) layers are largely untapped, despite being a primary cross-validation source. [src: berdl_data_atlas]
