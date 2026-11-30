---
type: "Concept"
description: "Practical limits of Lakehouse annotation and metadata tables for MAG-level and NMDC-derived analysis (empty labels, missing coverage, zero-row or excluded tables, zeroed abiotic features); stops at identifier-format join failures."
sources: ["summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/nmdc_context_audit__REPORT.md", "summaries/pitfalls.md"]
---
# Annotation and environmental-metadata table gaps in the Data Lakehouse

This page covers gaps in Lakehouse annotation and environmental-metadata tables that limit MAG-level (metagenome assembled genomes) and NMDC-derived analysis. The best-documented case is NEON per-gene KEGG ortholog (KO) coverage, where `nmdc_results.annotation_kegg_orthology` covers only 57% of NEON workflows (1,799 / 3,137). [src: neon_mag_functional_discovery, pitfalls] Other gaps, such as empty module labels and all-zero abiotic features, are single-project observations. [src: neon_mag_functional_discovery, harvard_forest_warming] The page stops at identifier-format join failures; see [[concepts/join-key-validity-and-identifier-format-mismatches]] for those.

## Literature Context

The one candidate paper describes Microbiome Datahub, an open-access platform for metagenome-assembled genomes (MAGs). It addresses a problem close to the one this page covers. The authors say MAG datasets deposited in public repositories such as INSDC are often hard to reuse. They cite heterogeneous quality, inconsistent taxonomic and functional annotations, and insufficiently curated environmental metadata [PMID 41840729](https://pubmed.ncbi.nlm.nih.gov/41840729/). They also note that secondary databases such as MGnify, IMG/M and SPIRE reconstruct MAGs de novo from public reads. These databases therefore do not represent the MAGs originally reported in publications [PMID 41840729](https://pubmed.ncbi.nlm.nih.gov/41840729/).

Their remedy is to collect 214,427 MAGs and re-annotate them uniformly. The pipeline uses DFAST for gene prediction, CheckM for quality, GTDB-Tk for taxonomy, PZLAST for MBGD ortholog clusters and KEGG Orthology IDs, and the Metagenome and Microbes Environmental Ontology for environmental metadata [PMID 41840729](https://pubmed.ncbi.nlm.nih.gov/41840729/). The abstract reports that about 19% of proteins were not assigned to MBGD ortholog clusters. The authors read this as a sign of novelty [PMID 41840729](https://pubmed.ncbi.nlm.nih.gov/41840729/). This is an abstract-level finding about that platform. It says nothing about the KBase Data Lakehouse.

The corpus's findings are consistent with the paper's general diagnosis. Both find that functional annotation and environmental metadata are incomplete and uneven, and that this limits MAG-level reuse. Examples from this page are the 57% workflow coverage of nmdc_results.annotation_kegg_orthology (1,799 / 3,137), the habitat-biased loss of soil genera, and the empty name, description and category columns in nmdc_arkin.kegg_module_terms. The Lakehouse's zeroed abiotic_features, which are all zeros for Harvard Forest, are another example. The paper's unassigned-protein fraction is a different kind of gap. It reflects possibly novel proteins, while the Lakehouse gaps come from missing or empty table content. The two should not be equated.

The corpus extends the paper in one respect. It documents specific failure modes inside a single integrated platform: a silent loss of cohort members on joins, zeros stored in place of NULL, and zero-row tables. The paper does not report these. It also leaves open how well curated ontology-based environmental annotation would fix the abiotic gaps seen here. The paper does not test that, and it gives no evidence on NMDC-derived data. Whether a re-annotation approach like Microbiome Datahub's would fill the NEON soil gap is a hypothesis, not a finding. No candidate contradicts the corpus.

## Partial per-gene annotation coverage in NMDC

The pitfalls digest adds that annotation_kegg_orthology (1.83 B rows), pfam_annotation_gff (2.68 B rows) and annotation_enzyme_commission (1.23 B rows) do not cover every MetagenomeAnnotation workflow in `nmdc_metadata.functional_annotation_agg`. [src: pitfalls] See [[entities/nmdc-results-annotation-kegg-orthology]].

The 43% gap is non-random. It correlates strongly with habitat and genus. [src: pitfalls] Coverage ran from complete in water to absent in novel soil genera:

| NEON group | Per-gene KO coverage | NB04b cohort outcome |
|---|---|---|
| Surface-water cyanobacteria (Planktothrix, Dolichospermum, Rubrivivax) | 100% | All 27 MAGs survived [src: neon_mag_functional_discovery] |
| Benthic generalists (Ferruginibacter, Flavobacterium, UBA953) | ~85% | 16 / 19 survived [src: neon_mag_functional_discovery] |
| Soil acidobacteria (Sulfotelmatobacter, Palsa-465, Palsa-1447) | ~30% | 12 / 40 survived [src: neon_mag_functional_discovery] |
| Soil cultured genera (Mycobacterium, Bradyrhizobium, Acidoferrum) | ~10% | 5 / 65 survived [src: neon_mag_functional_discovery] |
| Soil unculturable / novel (Acidocella, BOG-234, Pseudolabrys, Pseudonocardia, Reyranella) | 0% | 0 / 28 survived [src: neon_mag_functional_discovery, pitfalls] |

Per-MAG analyses that need the per-gene tables silently drop genera with zero coverage. In NB04b the H4 cohort of 246 MAGs collapsed to 73 MAGs across 19 genera, biased toward water habitats. The later KEGG module enrichment was driven heavily by cyanobacterial photosystem modules, which the digest attributes partly to biology and partly to a habitat-skewed cohort. [src: pitfalls]

The per-MAG route works as follows. `workflow_execution_set_mags_list.members_id` is an array<string> of contig IDs per MAG. `annotation_kegg_orthology.gene_id` is structured as `<contig_id>_<start>_<end>`. Equi-joining on the extracted contig portion connects per-gene KO calls to MAGs. [src: neon_mag_functional_discovery]

The report could not tell whether pfam_annotation_gff and annotation_enzyme_commission fill the soil-genera gap. Bounded SQL (structured query language) could not query their per-workflow coverage. [src: neon_mag_functional_discovery] The recommended practice is to query coverage per study and habitat before staking a hypothesis on per-MAG resolution, and to treat effect sizes as cohort-conditional. [src: pitfalls] The report recorded this as a generalizable pitfall. [src: neon_mag_functional_discovery]

Annotation gaps are not unique to NMDC. In the lanthanide atlas, 1,288 of 2,185 genomes (59 %) with no eggNOG pqq had at least one bakta PQQ product. The report identifies these as annotation gaps. [src: lanthanide_methylotrophy_atlas] Related: [[concepts/annotation-pipeline-concordance-for-kegg-ortholog-calls]].

## Empty labels and absent tables

The NEON report found that `nmdc_arkin.kegg_module_terms` has empty name, description and category columns for all 370 modules, and only module_id is populated. The report resolved module labels against external KEGG references. It used the KEGG REST API (representational state transfer API) and legacy KEGG snapshots, recorded in `data/kegg_module_names.tsv`. The empty labels limited its interpretation of NEON habitat. [src: neon_mag_functional_discovery]

The audited catalog has the same problem at a higher level. Tables carry no Comment, databases have empty Properties (owner tgu2), and the lakehouse itself gives zero human-readable context. [src: nmdc_context_audit] See [[concepts/documentation-discovery-and-currency-gaps-in-lakehouse-catalogs-and-tooling]].

Some tables are absent or empty:
- `genomad_mobile_elements` is not ingested; this was catalog-verified. [src: gene_function_ecological_agora]
- The `nmdc_arkin` _gold tables return zero NEON rows. [src: neon_mag_functional_discovery] The NEON report excluded them by design, along with external NEON climate-station, vegetation and eddy-covariance data. [src: neon_mag_functional_discovery]
- The `project` and `library` tables in planetmicrobe_planetmicrobe and planetmicrobe_planetmicrobe_raw have count=0, so joins through them return nothing. [src: pitfalls]
- All four kescience_structural_biology tables start empty and grow with Phenix agent usage, so cross-project queries return nothing until projects accumulate. [src: pitfalls]
- For the SSO Subsurface Observatory campaign, 221 sample tubes are registered in ENIGMA CORAL `sdt_sample`. Zero Assay Geochemistry processes are linked, because the analytical values were never ingested. [src: discoveries]
- A saved file, `data/nmdc_metabolomics_coverage.csv`, has 0 rows. It was saved before the `omics_files_table` bridge was found and is superseded by `analysis_ready_matrix.csv`. [src: nmdc_community_metabolic_ecology]

## Sparse compound and environmental fields

Only ~2% of compounds in `nmdc_arkin.metabolomics_gold` have KEGG compound IDs. [src: discoveries] The community metabolic ecology report states the same 2% annotation rate. It says this limits KEGG-based matching, and cysteine, histidine and lysine stay untestable. Improving these annotations would expand the H1 test set from 13 to 16 testable pathways. All 33 Freshwater samples lacked paired NMDC metabolomics. They were excluded from H1 and retained for H2 PCA (principal component analysis) using pathway completeness alone. [src: nmdc_community_metabolic_ecology]

Abiotic features are a second problem. The `nmdc_arkin` abiotic_features table stores 0.0 rather than NULL for unmeasured variables, and the digest recommends replacing zeros with NaN (not a number). It also has no `annotations_water_content` column. [src: pitfalls] In the metabolic ecology report, abiotic features were all NaN for the 174-sample matrix. This prevented partial correlations controlling for gradients that could confound H1 and H2. [src: nmdc_community_metabolic_ecology] In Harvard Forest, abiotic_features were all zeros, a study-specific NMDC parsing artifact. There were no in-lakehouse soil temperature, pH or nitrogen measurements, so the +5°C treatment label was the only environmental contrast. [src: harvard_forest_warming]

Other metadata fields are missing too:
- NMDC does not populate DNA-extraction kit, size fractionation/filtration, host-depletion method or library-prep fields, so wet-lab factors cannot be tested. [src: euk_in_prok_correlates] Processing booleans in `biosample_to_workflow_run` are near-constant, and has_filtration is all false. [src: euk_in_prok_correlates] See [[concepts/unmeasured-wet-lab-metadata-as-a-limit-on-contamination-correlates]].
- The NEON soil study has zero non-null depth values. The depth association in that report is therefore cross-study and not part of its batch-controlled result. [src: euk_in_prok_correlates]
- The biosample_set environment-label join gives 99% coverage across two ontologies, against ~13% for study_table GOLD alone. [src: enigma_carbon_census_1] Label source therefore matters a great deal.
- Splitting "aquatic" into marine, freshwater and saline needs sample-metadata re-analysis. That is not available in the current extraction. [src: microbeatlas_metal_ecology]

## Scope exclusions and uneven omics coverage

Harvard Forest used only `nmdc_metadata` and `nmdc_results`. It therefore has no quantitative metabolomics, NOM or proteomics. Equivalent layers exist in `nmdc_arkin.{nom_gold, metabolomics_gold, proteomics_gold}` and could be added if scope expands. Its omics coverage is also unbalanced. The NMDC pipeline produced no metagenomes for organic-direct or some mineral-direct samples. This drives the H1 sensitivity caveat. All organic-horizon DNA samples are lab-incubated, so incubation cannot be cleanly factored out. [src: harvard_forest_warming]

The gene_function_ecological_agora report lists the `nmdc_arkin` taxonomy_features table as providing P4-D1 NMDC sample-level taxa enrichment, with 9.4% species coverage. [src: gene_function_ecological_agora]

## Open Directions

- Run per-workflow coverage counts for pfam_annotation_gff and annotation_enzyme_commission, outside bounded SQL, for NEON soil genera. This would show whether either table fills the gap that annotation_kegg_orthology leaves.
- Tabulate annotation coverage per study and habitat across all NMDC MetagenomeAnnotation workflows, not just NEON, to see how general the habitat bias is.
- Populate `kegg_module_terms` labels from a versioned KEGG snapshot, to replace per-report external lookups.
- Re-code zeros as NaN in abiotic_features, then count how many studies have any measured abiotic values. This would show which analyses can control for environmental gradients.
- Add the quantitative `nmdc_arkin` layers (nom_gold, metabolomics_gold, proteomics_gold) to Harvard Forest, and test whether results survive a cohort restricted to samples with those layers.
