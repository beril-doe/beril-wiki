---
type: "Concept"
description: "How clinical and isolate sampling skew, environment classification, annotation-tool coverage and sparse or noisy collection-date and isolation-source metadata bias inference of environmental and temporal AMR patterns."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Sampling bias and metadata sparsity in AMR resistome surveys

Antimicrobial resistance (AMR) surveys of public genomes rest on skewed samples and sparse metadata. Clinical over-sampling, coarse environment labels, annotation-database limits and missing collection dates and isolation sources all limit what the data can say about environmental and temporal AMR patterns. [src: amr_environmental_resistome, amr_strain_variation] The evidence is a set of caveats the reports state, plus one null temporal result.

## Clinical and isolate sampling skew

Genome databases over-represent clinical pathogens, and this inflates AMR counts for human-associated species. [src: amr_pangenome_atlas] NCBI holds many clinical isolates and few soil and aquatic ones. The "clinical species carry more AMR" finding therefore partly reflects that clinical species get sequenced because they have AMR. [src: amr_environmental_resistome] The strain-variation report describes the same skew: the GTDB/NCBI collection is heavily biased toward clinical and human-associated isolates, especially *K. pneumoniae*, *S. aureus* and *E. coli*, and environmental species are underrepresented. [src: amr_strain_variation] See [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]] for the wider pattern.

Other projects report the same skew outside AMR work. In the bacterial genome dataset, 57K clinical genomes contrast with 384 plant_microbiome genomes. A report on a GC-content ecology analysis says geographic sampling bias correlated with isolation source cannot be ruled out as a hidden confounder of an observational result. [src: gc_ecotype_ecology] A report on gene-function ecology attributes a failed soil enrichment in Mycobacteriaceae to clinical-isolate skew among the species representatives in the KBase Data Lakehouse. [src: gene_function_ecological_agora]

AlphaEarth embeddings carry their own skew. In one report, 38% of the AlphaEarth subset is clinical/human, and that share may not represent the wider NCBI or pangenome population. That report attributes the bias to NCBI's pathogen-sequencing focus: clinical isolates have good geographic metadata from epidemiological tracking, so they get embeddings. [src: env_embedding_explorer] A defense-system report instead describes AlphaEarth coverage of 28.4% as skewed toward environmental isolates. [src: snipe_defense_system] The reports state these two directions separately. A reanalysis concludes that the clinical bias is real and significant for embedding-based analyses but does not confound the ecotype environment–gene content relationship. [src: ecotype_env_reanalysis] See [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].

## Environment classification and annotation coverage

Coarse labels and incomplete annotation add further bias.

- **Majority-vote labels.** Species-level majority-vote classification collapses within-species variation, so a species labelled clinical may include environmental strains. A sensitivity analysis at 60-90% thresholds mitigates this. [src: amr_environmental_resistome]
- **Classifier quality.** BacDive and NCBI keyword classifiers are approximate, and the report says dedicated metadata curation would improve ecotype analyses. [src: amr_strain_variation]
- **Annotation tool.** AMRFinderPlus focuses on known resistance genes, so novel resistance in environmental bacteria may be underestimated. This would bias results toward more AMR in clinical species, whose resistance genes are well characterized. [src: amr_environmental_resistome] The strain-variation report likewise notes that mechanisms absent from the database are missed. [src: amr_strain_variation] See [[entities/amrfinderplus]].
- **Unclassified clusters.** 18.7% of AMR clusters (15,550) could not be assigned a mechanism and were excluded from the mechanism fractions. This could bias the analysis if they are non-randomly distributed across environments. [src: amr_environmental_resistome]
- **Core/accessory labels.** The 95% prevalence threshold for "core" depends on species genome count, and many species have few genomes, so their labels are imprecise. [src: amr_environmental_resistome]
- **Species-level proxy.** The clinical-exposure analysis is a species-level proxy, not a per-genome within-species comparison, which would need billion-row joins. [src: amr_environmental_resistome]
- **Continuous embeddings.** The continuous AlphaEarth analysis confirms the discrete environment findings but adds limited interpretability, because the dimensions are opaque and genome coverage is 28%. [src: amr_environmental_resistome]
- **Habitat versus sampling effort.** In MicrobeAtlas, OTU (operational taxonomic unit) detection across 13 environment categories conflates genuine habitat use with sampling intensity, primer bias and uneven SRA/ENA contributions. [src: microbeatlas_metal_ecology]
- **Source mismatch.** One report attributes low pangenome–MGnify concordance to differing data sources (isolation metadata versus metagenomic detection) and sampling biases, not to classification error. [src: plant_microbiome_ecotypes]

## Sparse and noisy metadata

The reports give these figures for missing or unusable isolation-source data. They differ by project and denominator, so each stands on its own and they are not directly comparable. [src: amr_pangenome_atlas, amr_strain_variation, env_embedding_explorer, gc_ecotype_ecology]

- In the AMR pangenome atlas, 7,838 of 14,723 AMR-carrying species (53.2%) had a non-Other/Unknown environment class, and the Kruskal-Wallis test used only these species across 6 categories. [src: amr_pangenome_atlas] The Other/Unknown bin holds 46.8% of species and reflects sparse, inconsistent free-text isolation_source metadata in NCBI BioSample. [src: amr_pangenome_atlas]
- In the strain-variation report, 52.7% of genomes have no classifiable isolation_source. [src: amr_strain_variation]
- In an isolation-source mapping, 71% of genomes get a label, 17% remain Other and 12.5% are Unknown (missing or null isolation_source). [src: env_embedding_explorer]
- In the bacterial genome dataset, isolation_source is missing for ~16% of genomes and ~30% map only to other. [src: gc_ecotype_ecology]
- For Pseudomonas, keyword classification of free-text sources gave ~6.7% unknown and ~29.1% other, and misclassification could attenuate ecological signal. [src: pseudomonas_carbon_ecology]
- A report on metabolic capability proposes that insufficient resolution of NCBI isolation-source fields for marine isolates may explain non-significant environment-cluster associations. [src: metabolic_capability_dependency]
- In the ncbi_env attributes, the most populated are collection_date (273K genomes), geo_loc_name (272K) and isolation_source (245K). [src: env_embedding_explorer]
- In the P4-D1 audit of 18,989 species, gtdb_metadata.ncbi_isolation_source had 74.6% non-trivial text coverage and was redundant with ncbi_env. [src: gene_function_ecological_agora]

See [[concepts/harmonizing-free-text-isolation-source-and-environment-metadata]] and [[entities/ncbi-env-environmental-metadata]].

Sparse metadata limits tests directly. Only 2 species had enough within-species environmental diversity for chi-squared testing of environment–ecotype association, after strict expected-frequency criteria. [src: amr_strain_variation]

## Temporal inference

Among 513 species with at least 20 genomes spanning at least 3 years (post-1990), none show significant temporal trends in AMR gene count after Benjamini-Hochberg false discovery rate (FDR) correction. The slopes are roughly symmetric around zero, with 251 positive and 262 negative. The report suggests this null likely reflects sparse and noisy BioSample collection dates, not a true absence of trends. It cites well-documented AMR expansions in *S. aureus* and *K. pneumoniae*. It adds that only 70% of genomes had parseable dates. The report proposes partnering with NCBI metadata curation to obtain higher-quality collection dates for temporal trend analysis. [src: amr_strain_variation] See [[concepts/within-species-variation-of-antimicrobial-resistance-gene-content]].

## Open Directions

- Re-run the species-level clinical versus environmental AMR comparison after reweighting or subsampling to equalise clinical and environmental genome counts per species. This would test how much of the "clinical carries more AMR" result is sequencing bias.
- Compare AMRFinderPlus results with a homology- or profile-based search for novel resistance genes in environmental genomes. This would measure how much the known-gene focus biases the comparison.
- Re-run the temporal trend test using only genomes with curated, validated collection dates, including the *S. aureus* and *K. pneumoniae* positive controls. This would check whether the null reflects the data or real absence of trends.
- Test whether the 18.7% of AMR clusters without mechanism and the Other/Unknown species bins are random with respect to environment. This would bound the bias they introduce.
- Pilot manual or model-assisted curation of isolation source for a sample of Other/Unknown genomes. This would show how many could be placed in an environment and how that changes the ecotype tests.
