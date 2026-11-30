---
type: "Method"
description: "Tool annotating known resistance genes, which may underestimate novel environmental resistance."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
aliases: ["AMRFinder", "AMRFinderPlus metal resistance genes", "NCBI AMRFinderPlus"]
---
# AMRFinderPlus

This page covers AMRFinderPlus, a tool that annotates known resistance genes and may underestimate novel environmental resistance. Several reports caution that it can underestimate novel resistance in environmental bacteria. [src: amr_environmental_resistome, amr_strain_variation] The evidence is a mix of descriptive counts and stated caveats from single projects.

## Key facts

- AMRFinderPlus focuses on known resistance genes. It may underestimate novel resistance in environmental bacteria, which would bias results toward more AMR in clinical species with well-characterized resistance genes. [src: amr_environmental_resistome]
- A second report says that AMR identification relies on the AMRFinderPlus database, so novel mechanisms absent from it are missed. [src: amr_strain_variation] This **supports** the first caveat. [src: amr_environmental_resistome]
- Its Reference Gene Catalog includes stress response genes. [src: amr_pangenome_atlas] The 83K hits in [[entities/bakta-amr]] are therefore not all antibiotic resistance, because mercury and arsenic genes are in scope. [src: amr_pangenome_atlas]

## Scale and detection in bakta_amr

The bakta_amr table holds 83,008 AMRFinderPlus hits on gene cluster representatives. They cover 82,908 distinct clusters across 14,723 species, which is 53.2% of the 27,690 pangenome species. The hits span 1,939 distinct AMR gene families and 2,079 AMR products. Detection methods were HMM (51.5%), BLASTP (22.7%), EXACTP (13.0%), PARTIALP (9.7%) and ALLELEP (3.0%). [src: amr_pangenome_atlas] See [[summaries/amr_pangenome_atlas__REPORT]].

## Metal resistance detection

One report states that its metal AMR annotations use AMRFinderPlus HMM-based detection against the NCBI Bacterial AMR Reference Gene Database. For metals it uses curated Hidden Markov Models built from experimentally validated reference sequences, such as merA/merB for mercury, arsABCDR for arsenate and copABCD for copper. HMM gathering thresholds are set during calibration to balance sensitivity and specificity. No extra identity threshold is applied, because HMM scores are not identity values. [src: microbeatlas_metal_ecology]

The same report notes a misclassification risk. Cross-reactive metalloproteases or ABC (ATP-binding cassette) transporters with structural similarity to metal resistance proteins could be misclassified. AMRFinderPlus applies taxon-specific cutoffs to reduce this. [src: microbeatlas_metal_ecology] See [[concepts/metal-resistance-genes-within-amr-catalogs]].

In the georeferenced environmental MAG (metagenome assembled genomes) dataset, 2.8% of 22,356 MAGs carry at least one metal resistance type. The report calls this rare in the global environmental MAG pool. It contrasts this with 21.8% type IV secretion system (T4SS) prevalence. It concludes that AMRFinderPlus metal-resistance genes and T4SS horizontal-gene-transfer machinery are distinct features that are not uniformly co-distributed. The report's drafted global map uses geopandas and matplotlib. It shows metal-resistant MAGs (n_metal_types > 0) against susceptible MAGs, coloured by metal diversity. [src: metal_resistance_global_biogeography]

## Taxonomic bias

Among AMR UniRefs, the median Pseudomonadota fraction is 50%, and 49% of AMR UniRefs are more than 50% Pseudomonadota. All other diagnostic classes have a median of 4% or less. The report attributes an AMR detection bias to bakta_amr being sourced from AMRFinderPlus's Pseudomonadota-heavy reference set. [src: gene_function_ecological_agora]

## Annotations of dark genes

Bakta's AMRFinderPlus assigns AMR annotations to 5 dark genes. [src: functional_dark_matter] They are:

- MerF mercury resistance transport in Marinobacter [src: functional_dark_matter]
- YbtP yersiniabactin transporter in Klebsiella oxytoca [src: functional_dark_matter]
- Asr acid resistance protein in Klebsiella oxytoca [src: functional_dark_matter]
- HdeD-GI heat resistance membrane protein in Pseudomonas stutzeri [src: functional_dark_matter]
- An S8 family peptidase in PV4 [src: functional_dark_matter]

See [[entities/bakta]] and [[summaries/functional_dark_matter__REPORT]].
