---
type: "Dataset"
description: "KEGG orthologs (KOs) and modules used for functional annotation, enrichment and benchmark labels, with names resolved from the KEGG REST API and legacy snapshots."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/fitness_modules__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md"]
aliases: ["KEGG KO", "KEGG module and orthology resources", "KEGG modules", "KEGG ortholog", "KEGG orthology", "KO"]
---
# KEGG

This page covers KEGG orthologs (KOs) and modules used for functional annotation, enrichment and benchmark labels. Names were resolved from the KEGG REST (representational state transfer) API (application programming interface) and legacy snapshots. [src: neon_mag_functional_discovery] KOs served as model features in the ENIGMA growth model, where the report chose them for named, interpretable functions. [src: genotype_to_phenotype_enigma] In the fitness-module report they reached 95.8% strict precision for ortholog transfer but were too gene-specific for module-level enrichment. [src: fitness_modules]

## Key facts

- KOs are described as standardized functional annotations. Each KO ID (identifier) represents a specific enzymatic reaction or transport function with a defined metabolic role. [src: genotype_to_phenotype_enigma]
- Also known as: KEGG KO, KEGG module and orthology resources, KEGG modules, KEGG ortholog, KEGG orthology, KO.

## KOs in pangenome-scale annotation

The gene_function_ecological_agora project built a KO substrate from the Phase 1B set of 18,989 species. It took KEGG_ko assignments from the KBase Data Lakehouse eggNOG annotation table. [src: gene_function_ecological_agora] See [[entities/eggnog-orthologous-groups]] and [[summaries/gene_function_ecological_agora__REPORT]].

- The extraction covers 103,629,867 gene clusters across the 18,989 species. [src: gene_function_ecological_agora]
- Parsing the KEGG_ko field gives 43,803,890 gene-cluster–KO edges. [src: gene_function_ecological_agora]
- It detects 13,062 unique KOs. [src: gene_function_ecological_agora]
- Aggregation gives 28,008,764 species–KO presence rows. Paralog count is the number of distinct UniRef90s per species–KO pair. [src: gene_function_ecological_agora] See [[entities/uniref]].

## KOs as model features (ENIGMA growth prediction)

The genotype_to_phenotype_enigma project used KO presence/absence as growth-model features. See [[summaries/genotype_to_phenotype_enigma__REPORT]].

The combined corpus has 46,389 pairs across 727 genomes and 363 conditions, with 4,293 shared KOs as features. The features come from genome depot protein-to-KO annotations. [src: genotype_to_phenotype_enigma]

A prevalence filter across the 727-genome corpus removes 456 core KOs, present in more than 95% of genomes, because they have no discriminative power. It also removes 2,406 rare KOs, present in fewer than 5% of genomes, because they are too sparse for statistical learning. The report states that 4,305 informative KOs are retained as named KEGG orthologs for SHAP (Shapley additive explanations) interpretability. The report also gives 4,293 as the feature count. [src: genotype_to_phenotype_enigma] Both counts appear in the report, and the claims do not reconcile them.

The report states no PCA (principal component analysis) was used, so every feature is a named KO. It favors KOs over genome-scale scalars because KOs carry condition-specific mechanistic information. It favors them over PCA or embeddings because each feature is a named gene function. Such a function can be interpreted via KEGG pathway maps and validated against independent fitness data. [src: genotype_to_phenotype_enigma]

## KOs in fitness-module benchmarks

The fitness_modules NB07 benchmark withheld 20% of KEGG-annotated genes. Four methods predicted their KO groups. In that benchmark, ortholog transfer reached 95.8% strict precision, 91.2% coverage and F1 of 0.934. [src: fitness_modules] See [[entities/ortholog-transfer-function-prediction]] and [[summaries/fitness_modules__REPORT]].

The report attributes near-zero strict KO precision for Module-ICA and cofitness to the gene-level nature of KO groups, which average ~1.2 genes per unique KO. A module with 20 annotated members typically has 20 different KOs. The report concludes that KEGG KOs are too gene-specific for module-level enrichment. [src: fitness_modules]

In amr_cofitness_networks, old KEGG annotations identified 2 mechanism-specific terms at FDR (false discovery rate) <0.05, lipoprotein and toluene tolerance. InterProScan GO (Gene Ontology) identified 0. [src: amr_cofitness_networks] See [[summaries/amr_cofitness_networks__REPORT]] and [[concepts/annotation-coverage-and-resolution-in-genome-wide-cofitness-analysis]].

## KOs in metagenomes and metatranscriptomes

The Harvard Forest report used the nmdc_results tables kraken2_classification_report, gtdbtk_bacterial_summary, annotation_kegg_orthology, pfam_annotation_gff and annotation_statistics. They supplied read-based taxonomy, MAG (metagenome assembled genomes) taxonomy, DNA and RNA KEGG KO annotations, Pfam domains and assembly QC (quality control). The dataset data/ko_counts_by_sample.tsv.gz has 561,330 rows of KO counts per biosample, DNA or RNA source, and KO. The metatranscriptome assembly recovered 14,302 distinct KOs versus 12,863 in the metagenome. [src: harvard_forest_warming] See [[summaries/harvard_forest_warming__REPORT]] and [[concepts/dna-versus-rna-pool-sensitivity-to-environmental-perturbation]].

Metatranscriptome KO counts from contig annotations measure transcript-pool composition, not TPM-quantified expression. Contig-level annotation count approximates relative transcript abundance but is biased by assembly quality. [src: harvard_forest_warming]

## KEGG modules and missing labels

The NEON report used nmdc_arkin.kegg_ko_module and kegg_module_terms to map KOs to modules for Fisher enrichment. [src: neon_mag_functional_discovery] See [[summaries/neon_mag_functional_discovery__REPORT]] and [[concepts/habitat-and-soil-chemistry-structuring-of-metagenomic-functional-gene-content]].

The kegg_module_terms table has empty name, description and category columns for all 370 modules. Only module_id is populated. This limited the habitat interpretation. The labels for top hits had to come from external KEGG references. The report resolved module names from the KEGG REST API and legacy KEGG snapshots, and it records the lookup in data/kegg_module_names.tsv. [src: neon_mag_functional_discovery] See [[concepts/annotation-and-environmental-metadata-table-gaps-in-the-data-lakehouse]].

## Tensions

- In the fitness_modules benchmark, ortholog transfer reached 95.8% strict precision [src: fitness_modules], yet the same report found KEGG KOs too gene-specific for module-level enrichment. [src: fitness_modules]
- The ENIGMA report gives 4,305 retained KOs [src: genotype_to_phenotype_enigma] and 4,293 shared KO features. [src: genotype_to_phenotype_enigma]

## Open Directions

- Reconcile the 4,293 and 4,305 KO feature counts in the growth model by tracing the filter steps.
- Test KEGG module-level aggregation as an enrichment unit for fitness modules. This would address the gene-specificity of KOs.
- Fill the kegg_module_terms names from the KEGG REST API in the Data Lakehouse, so analyses need no external lookup.
