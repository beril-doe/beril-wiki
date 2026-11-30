---
type: "Concept"
description: "Mapping heterogeneous isolation_source and ENVO metadata onto consistent environment categories, with coverage and residual-ambiguity limits; stops at coordinate quality."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Harmonizing free-text isolation source and environment metadata

This page is about harmonizing free-text isolation source and environment metadata. Keyword rules can map isolation_source text onto broad environment categories, and reports built such mappings on different populations. [src: env_embedding_explorer, gc_ecotype_ecology, phb_granule_ecology] Several of these mappings leave records in an Other or Unknown class or unlabelled. [src: env_embedding_explorer, gc_ecotype_ecology, phb_granule_ecology, pseudomonas_carbon_ecology] The evidence is a set of single-project mappings, not a controlled comparison. See [[entities/ncbi-env-environmental-metadata]] for the source table.

## Source fields and their coverage

The NCBI ncbi_env table holds 334 distinct harmonized attribute names across 4.1M rows. The most populated are collection_date (273K genomes), geo_loc_name (272K) and isolation_source (245K). [src: env_embedding_explorer]

- In the AlphaEarth subset of env_embedding_explorer, cleaned lat/lon covers 83,286 genomes (100.0%) [src: env_embedding_explorer] and geo_loc_name covers 83,270 (100.0%). [src: env_embedding_explorer] Isolation_source covers 76,295 (91.6%) [src: env_embedding_explorer] and host covers 53,091 (63.7%). [src: env_embedding_explorer] env_broad_scale covers 34,800 (41.8%) [src: env_embedding_explorer], env_local_scale 31,541 (37.9%) [src: env_embedding_explorer] and env_medium 31,483 (37.8%). [src: env_embedding_explorer]
- In the gc_ecotype_ecology bacterial master table, coverage was GC 100%, isolation_source 84%, host 58%, env_broad_scale 30%, lat_lon 47% and AlphaEarth 28%. [src: gc_ecotype_ecology]
- In the P4-D1 audit of 18,989 species, ncbi_env isolation_source covered 76.8% as text with EAV harmonized names. [src: gene_function_ecological_agora] env_broad_scale (ENVO, Environment Ontology) covered 48.6% as a controlled standardized biome ontology. [src: gene_function_ecological_agora] kescience_mgnify.species biome_id covered 28.4% (5,392 species) with 18 discrete biome categories. [src: gene_function_ecological_agora] gtdb_metadata.ncbi_isolation_source had 74.6% non-trivial text coverage and was redundant with ncbi_env. [src: gene_function_ecological_agora]
- Per-genome parsing in amr_strain_variation gave 52.7% Unknown labels (94,957/180,025 genomes), because most BioSample records lack structured isolation metadata. [src: pitfalls]
- In pseudomonas_carbon_ecology, classifiable isolation source metadata was available for 64.2% of the Pseudomonas genomes (8,171/12,732). [src: pseudomonas_carbon_ecology]

## Keyword mappings to broad categories

Each report below states its own coverage on its own denominator, so the figures are listed separately and not compared. [src: amr_strain_variation, env_embedding_explorer, pgp_pangenome_ecology]

- env_embedding_explorer mapped 5,774 unique isolation_source values to 12 broad categories by keyword matching. [src: env_embedding_explorer] It offers the mapping as reusable. [src: env_embedding_explorer] The mapping labels 71% of genomes, leaving 17% as Other and 12.5% as Unknown (missing or null isolation_source). [src: env_embedding_explorer] The same 12-category, 5,774-value harmonization was reused in ecotype_env_reanalysis. [src: discoveries]
- ecotype_env_reanalysis classified each species by majority vote of its genomes' environments using that mapping. [src: ecotype_env_reanalysis] The report calls this more systematic than the earlier manual species-level categorization. It says the approach confirms clinical bias without confounding the ecotype results. [src: discoveries] See [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]].
- phb_granule_ecology harmonized isolation_source, env_broad_scale, env_local_scale and host into 11 categories, with environment metadata for 293,050 genomes across all 27,690 species. [src: phb_granule_ecology]
- gc_ecotype_ecology used 14 broad categories with conservative regex rules that favour other or unknown. [src: gc_ecotype_ecology]
- pseudomonas_carbon_ecology classified free-text Pseudomonas isolation sources by keywords. [src: pseudomonas_carbon_ecology]
- pgp_pangenome_ecology found 291,279 genomes with ncbi_isolation_source metadata, of which 93.5% were classifiable. This denominator covers only genomes that already have the metadata. [src: pgp_pangenome_ecology]
- In amr_strain_variation, the NCBI keyword classifier assigned environments to 91% of species (1,190/1,307). [src: amr_strain_variation] The BacDive-approximating classifier assigned 35% (459/1,307). [src: amr_strain_variation] The pitfalls digest recommends species-level majority-vote labels for cross-species work, with 91% coverage. [src: pitfalls]
- plant_microbiome_ecotypes used isolation_source regex matching as the primary source of plant association across 293,059 GTDB r214 genomes. It added ncbi_env EAV cross-validation and BacDive isolation records. [src: plant_microbiome_ecotypes] The EAV step upgraded 695 genomes. [src: plant_microbiome_ecotypes] Species labels used majority vote with mean confidence 0.88. [src: plant_microbiome_ecotypes] The census found 1,136 plant species and 7,995 plant genomes [src: plant_microbiome_ecotypes], against 25,375 known non-plant species and 285,064 non-plant genomes. [src: plant_microbiome_ecotypes] Only 2.7% of genomes had plant-associated annotations. [src: plant_microbiome_ecotypes]

## Residual ambiguity

Several reports state limits from unlabelled or coarse records. One report says its main signals survive them. [src: lanthanide_methylotrophy_atlas]

- In pseudomonas_carbon_ecology, keyword classification left ~6.7% of genomes "unknown" and ~29.1% "other". The report warns that misclassification could attenuate true ecological signal. [src: pseudomonas_carbon_ecology]
- In amr_pangenome_atlas, 46.8% of species fall in the Other/Unknown bin, because free-text isolation_source is sparse and inconsistent. [src: amr_pangenome_atlas] Its clinical–environmental comparison still extends Hua et al.'s US isolate findings to 7,838 species with text-classified isolation sources. [src: amr_pangenome_atlas]
- In phb_granule_ecology, 34.9% of species have other_unknown as primary environment. The report says enrichment results may underestimate the true signal. [src: phb_granule_ecology]
- gc_ecotype_ecology found isolation_source missing for ~16% of genomes and ~30% mapping only to other. [src: gc_ecotype_ecology] It calls its scheme coarse and conservative, noting that finer categories likely exist but were not extracted. [src: gc_ecotype_ecology]
- env_embedding_explorer reports 13,944 genomes (17%) as Other. They carry site-specific labels such as Aspo HRL and Olkiluoto, generic terms such as water and bodily fluid, and clinical sites the keywords miss. [src: env_embedding_explorer] It says keyword matching also misses non-English terms. [src: env_embedding_explorer] It proposes reducing Other by adding keywords for clinical body sites, underground labs and generic water sources, with env_broad_scale as a fallback. [src: env_embedding_explorer]
- Majority vote hides within-species mixture. A species with 51% gut genomes is labelled human-associated. The report says a continuous Spearman analysis addresses this and confirms the null result. [src: ecotype_env_reanalysis]
- The lanthanide_methylotrophy_atlas notes that ncbi_env classification comes from text mining with hierarchical regex priorities. Its host_associated class is broad and covers gut, skin, oral and infection contexts. [src: lanthanide_methylotrophy_atlas] The report says misclassification is possible but that the soil/sediment enrichment and host depletion survive. [src: lanthanide_methylotrophy_atlas]
- The clay cohort's compartment field is keyword-inferred from isolation_source. Some bentonite or rock entries could be porewater or rock-attached. [src: clay_confined_subsurface] The cohort was assembled from kbase_ke_pangenome.ncbi_env with clay-related isolation_source and env_* keywords, joined through genome.ncbi_biosample_id. [src: clay_confined_subsurface] See [[entities/clay-confined-cultured-genome-cohort]].
- In comprehensive_metal_ecology, adding isolation source as a covariate changed the metal-gene coefficient from 0.021 to 0.018. That is 14.5% attenuation at p = 3×10⁻⁶, classified as robust. [src: comprehensive_metal_ecology]
- metabolic_capability_dependency proposes that insufficient resolution of NCBI isolation-source fields for marine isolates may explain non-significant environment-cluster associations. [src: metabolic_capability_dependency] It also proposes supplementing NCBI isolation source with BacDive or GTDB environmental labels. [src: metabolic_capability_dependency]
- nmdc_community_metabolic_ecology proposes resolving the habitat identity of NMDC samples classified as Unknown, using NMDC ENVO annotations or study-level metadata. It suggests this could improve H2 power. [src: nmdc_community_metabolic_ecology]

## ENVO fields as a cleaner but narrower source

The env_broad_scale ENVO field is cleaner than isolation-source text but covers only 42% of genomes. Many values are bare ENVO IDs without labels (such as ENVO:00000428) or generic terms such as "not applicable" and "missing". [src: env_embedding_explorer] ecotype_env_reanalysis identifies env_broad_scale as providing structured ENVO terms that may classify environments more accurately, and proposes repeating the analysis with them. [src: ecotype_env_reanalysis] env_embedding_explorer proposes comparing ENVO-based and keyword-based classification where env_broad_scale exists. [src: env_embedding_explorer]

## Fixed external categories

MicrobeAtlas uses 13 broad categories. Its aquatic class combines marine, freshwater, estuarine, hydrothermal vent and pond environments. The report cannot test within-category heterogeneity, because splitting needs a revised taxonomy and a re-run of the niche breadth computation. The report treats the question of ecologically meaningful categories as partially addressed by leave-one-out sensitivity analysis. Sub-category splitting requires new metadata. [src: microbeatlas_metal_ecology] See [[entities/microbeatlas]].

## Open Directions

- Cross-validate ENVO-based and keyword-based labels on the 42% of AlphaEarth genomes with env_broad_scale, to measure classification accuracy.
- Extend the keyword list with clinical body sites, underground laboratories and generic water terms, using env_broad_scale as a fallback. Then re-measure the 17% Other share.
- Repeat the ecotype analysis with ENVO terms in place of isolation-source keywords, to test whether the null result holds.
- Supplement NCBI isolation source with BacDive or GTDB environmental labels, and test whether marine ecotype–environment associations then become detectable.
- Resolve the habitat identity of Unknown NMDC samples through ENVO annotations or study-level metadata, and check whether H2 power improves.
- Re-run the Pseudomonas carbon analysis after reducing its "other" class, to test whether misclassification has attenuated the ecological signal.
