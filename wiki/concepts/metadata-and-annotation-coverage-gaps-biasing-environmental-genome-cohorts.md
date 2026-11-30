---
type: "Concept"
description: "How missing or coarse isolation-source, geographic and embedding metadata, uneven sampling, keyword-based classification, NaN embeddings and incomplete per-gene annotation tables silently shrink or skew the cohorts that analyses actually test; stops at identifier mismatches."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Metadata and annotation coverage gaps biasing environmental genome cohorts

Isolation-source and coordinate metadata are also often missing or coarse. [src: discoveries, gc_ecotype_ecology] Per-gene annotation tables have gaps too. [src: alphafold_msa_annotation, annotation_gap_discovery, cf_formulation_design] The evidence is a set of coverage figures and author-stated caveats from several projects. Most are descriptive counts, and only a few tests show whether the bias changes a conclusion. See also [[entities/alphaearth-environmental-embeddings]] and [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].

## Embedding coverage

AlphaEarth embeddings reach only a minority of genomes. The table covers 83,287 genomes, which is 28.4% of 293,059 in the pangenome database. [src: env_embedding_explorer] Separate reports state coverage as 28% [src: amr_pangenome_atlas, functional_dark_matter], as 28.4% [src: ecotype_analysis, env_embedding_explorer], and as 28% or 83,227 genomes. [src: gc_ecotype_ecology] The snipe_defense_system report also lists 28.4% genome coverage as a caveat and says it is skewed toward environmental isolates. [src: snipe_defense_system] The pitfalls digest gives 83,227 of 293,059 genomes (28.4%). [src: pitfalls] Other reports give 28% of genomes (83K/293K) [src: phb_granule_ecology], and say only 28% of genomes have embeddings, biasing the subsample toward clinically and environmentally well-sampled lineages. [src: prophage_ecology] Another report says this would significantly limit the sample size of a proposed niche-breadth analysis. [src: pathway_capability_dependency] The PHB report's AlphaEarth analysis includes 2,008 species, which is 7.2% of total species diversity. [src: phb_granule_ecology] Coverage is biased toward genomes with geographic metadata. [src: amr_pangenome_atlas, env_embedding_explorer] At species level, 27.2% of 18,989 species (5,157) have embeddings. Another report lists the same 27.2% for AlphaEarth 64-dim environmental vectors, and calls it 27% of atlas species. [src: gene_function_ecological_agora] Only 6.8% of species (1,872 of 27,690) have at least 5 genomes with embeddings, because most NCBI genomes, especially clinical isolates, lack latitude/longitude. [src: discoveries] The digest likewise says embeddings require valid lat/lon, which is often missing in NCBI metadata, especially for clinical isolates. [src: pitfalls]

Coverage is also thin among specific cohorts. In the lanthanide methylotrophy report, AlphaEarth covers 39.5% of xoxF genomes (1,457 / 3,690). That is better than the 28% pangenome baseline, but it leaves 60.5% of xoxF carriers without environmental coordinates. [src: lanthanide_methylotrophy_atlas]

Some embeddings are unusable. Of the 83,287 genomes, 79,449 have valid values in all 64 dimensions. [src: env_embedding_explorer] The other 3,838 have NaN (not a number) in at least one dimension. [src: discoveries, env_embedding_explorer] The digest gives the same count, 3,838 of 83,287 (4.6%). [src: pitfalls] The cause is unclear: it may be missing imagery or coordinates outside satellite coverage, such as polar regions or ocean. [src: discoveries, env_embedding_explorer] These genomes must be filtered before embedding analysis. [src: discoveries] NaNs can make UMAP (uniform manifold approximation and projection), cosine distance and other operations fail or silently return NaN. Filtering any-NaN genomes reduces the dataset from 83,287 to 79,449 genomes. [src: pitfalls]

Embeddings may also miss relevant environmental variation. For host-associated organisms, coordinates reflect the collection site, not the organism's microenvironment. [src: ecotype_analysis]

### Pooling hides the geographic signal

In env_embedding_explorer, the pooled geographic-versus-embedding distance curve shows a 2.0x near-versus-far ratio. It blends two populations: environmental samples show 3.4x, a strong signal, and human-associated samples 2.0x, a weak signal. The report states the pooled curve underestimates the true geographic signal. It recommends stratifying by environment category, and considering excluding human-associated samples when embeddings serve as environment proxies. [src: pitfalls]

## Geographic and isolation-source metadata

Coordinates are often missing or imprecise, which lowers the quality of environmental associations. [src: ecotype_analysis] The gtdb_metadata ncbi_lat_lon field is most commonly NULL. It also holds malformed strings such as "missing" or "not collected", and low-precision values such as "37.0 N 122.0 W". [src: pitfalls] Within the AlphaEarth genomes, cleaned lat/lon covers 83,286 (100.0%) and geo_loc_name covers 83,270 (100.0%). Isolation_source covers 76,295 (91.6%), host 53,091 (63.7%), env_broad_scale 34,800 (41.8%), env_local_scale 31,541 (37.9%) and env_medium 31,483 (37.8%). [src: env_embedding_explorer]

In amr_strain_variation, per-genome parsing of isolation_source and host from ncbi_env gives 52.7% Unknown labels (94,957/180,025 genomes), because most BioSample records lack structured isolation metadata. For cross-species analyses the digest recommends species-level majority-vote labels, with 91% coverage by keyword classification of NCBI metadata. [src: pitfalls]

In the bacterial master table of one report, coverage was GC 100%, isolation_source 84%, host 58%, env_broad_scale 30%, lat_lon 47% and AlphaEarth 28%. That report says isolation_source is missing for about 16% of genomes and about 30% map only to "other". It also states lat/lon coverage as about 28% globally. [src: gc_ecotype_ecology]

The audit of 18,989 species gave species-level coverages, which use a different denominator from the genome-level figures above [src: gene_function_ecological_agora]:

- ncbi_env isolation_source covered 76.8%. [src: gene_function_ecological_agora]
- ncbi_env geo_loc_name covered 88.8%. [src: gene_function_ecological_agora]
- ncbi_env env_broad_scale (ENVO, Environment Ontology) covered 48.6%. [src: gene_function_ecological_agora]
- ncbi_env lat_lon covered 47.3%. [src: gene_function_ecological_agora]
- gtdb_metadata.ncbi_isolation_source had 74.6% non-trivial text coverage and was redundant with ncbi_env. [src: gene_function_ecological_agora]
- MGnify biome_id covered 28.4% (5,392 species), with 18 biomes. [src: gene_function_ecological_agora]
- BacDive phenotype tables covered 32% (6,066 species), via GCF→GCA fallback. [src: gene_function_ecological_agora]
- NMDC species-taxid overlap covered 9.4% (1,791 species) as supplementary sample-level data. [src: gene_function_ecological_agora]
- Fitness Browser BBH (bidirectional best hit) covered 0.18% (35 species), suitable only for point validation. [src: gene_function_ecological_agora]

Atlas biome assignment combines MGnify, ENVO env_broad_scale and isolation_source, covering 76.8–88.8%. The report concludes that these internal substrates give richer environmental annotation than its earlier external-substrate plan suggested. [src: gene_function_ecological_agora] See [[entities/ncbi-env-environmental-metadata]].

Species-level environment metadata is sparse in other projects. In the PHB report, 34.9% of species have "other_unknown" as primary environment, so enrichment results may underestimate the true signal. That category dominates PHB family patterns (30/41 enriched, 26/62 depleted). [src: phb_granule_ecology] The prophage report says its NCBI isolation_source metadata is sparse and inconsistently labeled, and that its 10 categories collapse within-category variation. Its "other_unknown" category holds 9,659 species (35%), limiting statistical power. [src: prophage_ecology]

One report proposes that insufficient resolution in NCBI isolation-source fields for marine isolates could explain non-significant environment-cluster associations. [src: metabolic_capability_dependency]

### Public-archive coordinates

In the metal-resistance biogeography report, 22,356 environmental MGnify MAGs have usable coordinates, which is 73.3% coverage of the environmental MAG set. ENA (European Nucleotide Archive) batch API retrieval returned 24,511 sample records, of which 16,964 (69.2%) have valid latitude/longitude pairs, a 30.8% spatial data gap. The report first read this as substantial geographic blind spots for public-archive global maps, independent of the biology. The spatial analysis then corrected that reading. 0 of 532 MAG grid cells lack ENA coordinate coverage, and the ENA file covers all areas in the MAG coordinate set. The 30.8% gap (16,964/24,511 valid pairs) is per-sample, not geographic. It reflects samples without coordinates, not grid cells with no samples. The corrected reading stands. Which biomes are most underrepresented remains an open question. [src: metal_resistance_global_biogeography]

Among georeferenced MAGs, hotspot identification and sampling-effort correction are required before regional patterns can be interpreted. The hotspot analysis uses a 5° grid with 289 cells containing ≥5 MAGs, with Fisher's exact test and Benjamini–Hochberg false-discovery-rate correction. Whether hotspots persist after normalising by log(n_MAGs) is not yet confirmed. The Atacama hotspot (OR=9.8) and the USA clusters might be single-study artefacts. The report plans to check distinct sample_accession prefixes per hotspot, and that check is pending. [src: metal_resistance_global_biogeography]

MicrobeAtlas detection across 13 environment categories confounds habitat use with sampling intensity, V3–V4 or V4 primer bias, and uneven geographic and temporal SRA/ENA contributions. Its 48 archaeal genera with AMR data are biased toward cultured methanogens, halophiles and thermoacidophiles, and miss the environmentally dominant Thaumarchaeota and Woesearchaeota. [src: microbeatlas_metal_ecology]

### Missing abiotic variables and Unknown habitats

In the NMDC community metabolic ecology report, abiotic features (such as pH, temperature and total organic carbon) were all NaN for the 174-sample analysis matrix. That prevented partial correlations controlling for environmental gradients that could confound H1 and H2. The report proposes resolving the habitat of samples classed as Unknown, using NMDC ENVO annotations or study-level metadata, to improve H2 power. [src: nmdc_community_metabolic_ecology]

## Classification and sampling skew

Keyword mapping of isolation source captures 71% of genomes with a label. Another 17% remain "Other" and 12.5% are "Unknown" because the field is missing or null. Keyword matching misses site-specific labels and non-English terms. The ENVO field env_broad_scale is cleaner but covers only 42% of genomes. Many of its values are bare ENVO IDs (identifiers) without labels, or generic terms such as "not applicable" and "missing". [src: env_embedding_explorer] The GC report calls its own categorical scheme coarse and conservative, and says finer categories likely exist but were not extracted. [src: gc_ecotype_ecology] See [[concepts/harmonizing-free-text-isolation-source-and-environment-metadata]].

### Pseudomonas

In the Pseudomonas carbon report, P. aeruginosa makes up 53% of all genomes (6,760/12,732) because of its clinical importance, while many environmental species have <10 sequenced genomes, which affects the power of species-level comparisons. Keyword classification of free-text isolation sources gave ~6.7% "unknown" and ~29.1% "other", and misclassification could attenuate ecological signal. Classifiable isolation source metadata was available for 64.2% of genomes (8,171/12,732). Keyword classification assigned genomes to 10 environment categories [src: pseudomonas_carbon_ecology]:

| Category | Genomes | Share |
|---|---|---|
| Clinical | 4,197 | 33.0% [src: pseudomonas_carbon_ecology] |
| Human (other) | 1,659 | 13.0% [src: pseudomonas_carbon_ecology] |
| Freshwater | 566 | 4.4% [src: pseudomonas_carbon_ecology] |
| Soil | 551 | 4.3% [src: pseudomonas_carbon_ecology] |
| Plant surface | 503 | 4.0% [src: pseudomonas_carbon_ecology] |
| Rhizosphere | 275 | 2.2% [src: pseudomonas_carbon_ecology] |
| Food/dairy | 141 | 1.1% [src: pseudomonas_carbon_ecology] |
| Animal | 136 | 1.1% [src: pseudomonas_carbon_ecology] |
| Industrial | 80 | 0.6% [src: pseudomonas_carbon_ecology] |
| Marine | 63 | 0.5% [src: pseudomonas_carbon_ecology] |

At the species level, 387 of 433 Pseudomonas species had at least one classifiable genome. Majority-lifestyle assignments were 204 free-living, 109 host-associated, 59 plant-associated and 15 food-associated. Assigning each species one category by majority vote obscures generalist species that inhabit multiple environments. The report proposes moving to genome-level analysis with the full 789K genome-pathway matrix and genome-specific isolation sources, to increase statistical power. [src: pseudomonas_carbon_ecology]

### Plant-associated cohorts

In the PGP (plant growth promoting) analysis, 291,279 genomes have ncbi_isolation_source metadata and 93.5% were classifiable. Only 1,637 species (5.9% of species with an environment label) are soil/rhizosphere dominant, which reflects NCBI's clinical and host-associated sampling bias. The report considers the acdS and pqqC enrichment effects (ORs of 7.0 and 2.9) likely underestimates, since many soil isolates carry broader "environmental" labels. [src: pgp_pangenome_ecology]

In the plant microbiome ecotype study, compartment classification rests on NCBI isolation_source metadata of variable quality and coverage. Only 7,995 of 293,059 genomes (2.7%) had plant-associated annotations. BacDive isolation records identified 2,482 plant strains but yielded 0 new upgrades. This is a null result: it indicates complete overlap between BacDive and ncbi_env for the plant-associated genome set. Soil-biome MGnify data exist for 19/30 genera in the refreshed plant-associated dossiers. [src: plant_microbiome_ecotypes]

### Species-level sampling

Sampling is uneven. One dataset has 57K clinical genomes against 384 plant_microbiome genomes. [src: gc_ecotype_ecology] Majority-vote species labels collapse within-species variation, so a species labelled clinical may include environmental strains. A sensitivity analysis at 60–90% thresholds mitigates this. [src: amr_environmental_resistome] Among 224 species chosen for ecotype analysis, 106 (47%) are majority human-associated, 47 (21%) majority environmental and 71 (32%) mixed or other. [src: ecotype_env_reanalysis]

## Does the bias change conclusions?

The evidence is mixed, and it is partly a null result. The original ecotype analysis found no significant environment effect in 156 species (90.7%). [src: ecotype_analysis] The report on the reanalysis states that the original found phylogeny dominant, with p=0.66 for a coarse manual environment-versus-host comparison, and that its genome-level harmonized reanalysis confirmed the null at p=0.83. The reanalysis concludes that clinical sampling bias in AlphaEarth is real and significant for embedding-based analyses. It also concludes that the bias does not confound the ecotype environment–gene content relationship. [src: ecotype_env_reanalysis] The ecotype report warns that partial correlations assume linear relationships between distance matrices and may miss nonlinear effects. [src: ecotype_analysis]

For GC content, geographic sensitivity was tested in only 16 of 40 bacterial species. The other 24 had fewer than 30 genomes with parseable lat_lon. Of the testable species, 75% stayed significant after geographic control. Residual geographic confounding in the untested species cannot be ruled out. The result is observational, so hidden confounders such as geographic sampling bias correlated with isolation source remain possible. The GC model is linear/categorical, so nonlinear environmental effects are not captured. It uses genome-level GC only, so within-genome heterogeneity that might amplify or contradict the genome-mean signal is not analyzed. Within-species tests need many genomes, genome-level metadata and phylogenetic control, which is why they are rare. [src: gc_ecotype_ecology]

## Annotation and temporal gaps

Annotation tables have gaps of a similar kind. The 71% of gene clusters without AlphaFold entries skews toward poorly characterised organisms. It likely hides a larger annotation gap than the analysed subset. [src: alphafold_msa_annotation] Organisms with better-annotated references and stronger Fitness Browser coverage showed higher annotation-gap resolution rates. [src: annotation_gap_discovery] In the PROTECT collection of 651 PA genomes, 45% are unannotated for T3SS (type III secretion system) effectors because of a coverage gap in GenomeDepot gene names. [src: cf_formulation_design] In the strain-variation study, the null temporal result is likely driven by incomplete BioSample collection-date metadata, with only 70% of genomes having parseable dates. [src: amr_strain_variation]

### NEON per-gene KO tables

The NEON per-MAG re-analysis found that nmdc_results.annotation_kegg_orthology covers only 57% of NEON MetagenomeAnnotation workflows (1,799 / 3,137). [src: neon_mag_functional_discovery, pitfalls] The pitfalls digest notes that annotation_kegg_orthology (1.83 B rows), pfam_annotation_gff (2.68 B rows) and annotation_enzyme_commission (1.23 B rows) do not cover every MetagenomeAnnotation workflow in functional_annotation_agg. The gap is habitat-biased, and the digest calls it non-random and strongly correlated with habitat and genus. [src: pitfalls] Per-gene KO coverage and NB04b cohort outcome, by group:

- Surface-water cyanobacteria (Planktothrix, Dolichospermum, Rubrivivax): 100% coverage; all 27 MAGs survived. [src: neon_mag_functional_discovery, pitfalls]
- Benthic generalists (Ferruginibacter, Flavobacterium, UBA953): ~85% coverage; 16 / 19 survived. [src: neon_mag_functional_discovery, pitfalls]
- Soil acidobacteria (Sulfotelmatobacter, Palsa-465, Palsa-1447): ~30% coverage; 12 / 40 survived. [src: neon_mag_functional_discovery, pitfalls]
- Soil cultured genera (Mycobacterium, Bradyrhizobium, Acidoferrum): ~10% coverage; 5 / 65 survived. [src: neon_mag_functional_discovery, pitfalls]
- Soil unculturable / novel (Acidocella, BOG-234, Pseudolabrys, Pseudonocardia, Reyranella): 0% coverage; 0 / 28 survived. [src: neon_mag_functional_discovery, pitfalls]

Per-MAG analyses that need the per-gene tables (members_id to gene_id joins) silently drop zero-coverage genera. In NB04b, the H4 cohort of 246 MAGs collapsed to 73 MAGs across 19 genera, biased toward water habitats. The later KEGG module enrichment was driven heavily by cyanobacterial photosystem modules, partly real biology and partly a habitat-skewed cohort. [src: pitfalls]

Five soil genera with strong a-priori monoterpene-/lactone-catabolism relevance returned 0 MAGs with per-gene KO data. The report says they are novel-lineage candidates, most likely in workflows not yet fully processed into per-gene tables. It records this as a generalizable pitfall. [src: neon_mag_functional_discovery]

The 73-MAG H4b cohort is a non-random 30% subset of the 246-MAG target, with 173 MAGs missing. It over-represents water habitats. The analysis supports the hypothesis on the available cohort but inherits a 53% cohort attrition. The result generalizes within a water-skewed sub-cohort, and the photosystem-heavy enrichment list reflects that bias. The report bounded the dependence on missing MAGs with four estimators [src: neon_mag_functional_discovery]:

- Naive (observed only, n=73): median field-only KOs per MAG 371, median Jaccard 0.43, 100% of MAGs with ≥ 10 field-only KOs. [src: neon_mag_functional_discovery]
- Inverse-coverage-reweighted (effective n=218): 319, Jaccard 0.43, 100%. [src: neon_mag_functional_discovery]
- Best-case imputation (missing MAGs = same-genus median): 371, Jaccard not reported, 100%. [src: neon_mag_functional_discovery]
- Worst-case (missing MAGs = 0 field-only): 0, Jaccard not reported, 29.7%. [src: neon_mag_functional_discovery]

The bootstrap 95% CI on the reweighted median (2,000 weighted resamples) was 180–384, overlapping the naive 371. Only the worst case fails H4b, landing at the pre-registered 30% falsification threshold. The report calls that scenario biologically unrealistic, because none of the five fully attrited soil genera is known to be monoterpene-naïve or aldehyde-dehydrogenase-only. It places the realistic range between the reweighted and best-case scenarios, both of which fully support H4b. The 15-MAG K14731 cohort and the dissected pathway-class distribution are lower bounds, since the full sub-Arctic peat soil cohort likely holds more carriers hidden by the gap. Whether pfam_annotation_gff and annotation_enzyme_commission fill the soil gap is unknown, because bounded SQL (structured query language) could not query their per-workflow coverage. A PySpark scan on JupyterHub, estimated at ~30 minutes, is proposed to resolve this. [src: neon_mag_functional_discovery] See [[entities/nmdc-results-annotation-kegg-orthology]].

### Guidance from the pitfalls digest

The digest advises querying coverage per study and habitat before staking a hypothesis on per-MAG resolution, and treating effect sizes as cohort-conditional. It recommends functional_annotation_agg, which covers essentially every workflow with annotation output, for sample- or workflow-level KO/COG/Pfam analysis. It suggests this table for habitat-versus-chemistry analysis, PCoA and PERMANOVA, where per-gene resolution is not required. Per-gene tables should be used only when per-MAG resolution is essential, with cohort attrition reported explicitly. It warns not to assume pfam_annotation_gff fills the gap left by annotation_kegg_orthology. Bounded queries for one workflow_run_id time out at scan-only cost, because the tables have 2–3 B rows and the filter does not partition-prune cleanly. [src: pitfalls]

## Open Directions

- Re-run the species-level ecotype tests on the 3,838 NaN-embedding genomes after tracing their coordinates. This would show whether the NaNs come from ocean or polar sites.
- Compare ENVO-based classes with keyword harmonization on the genomes that have env_broad_scale, to measure the accuracy of the keyword mapping.
- Extend geographic-sensitivity testing to the 24 GC species that lack enough lat_lon, by recovering coordinates from geo_loc_name.
- Re-estimate annotation-gap resolution after weighting by organism annotation quality, to separate real gaps from reference bias.
- Try alternative embedding distances or environmental metadata directly, to see whether the null ecotype result depends on the AlphaEarth metric.
- Run the PySpark coverage scan of pfam_annotation_gff and annotation_enzyme_commission per NEON workflow, to see whether soil genera can re-enter the H4 analysis.
- Check sample_accession prefixes per metal-resistance hotspot and normalise by log(n_MAGs), to test whether the Atacama and USA clusters are sampling artefacts.
- Redo the Pseudomonas environment prediction at genome level with genome-specific isolation sources, to test whether majority-vote labels and the 53% P. aeruginosa share weaken the signal.
