---
type: "Dataset"
description: "KBase Data Lakehouse collection of MGnify genomes with metadata, CAZy class counts (genome_cazy) and pre-computed pangenome statistics (pangenome_stats)."
sources: ["summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
aliases: ["MGnify", "MGnify MAGs", "MGnify genome catalog", "kescience_mgnify.genome_cazy", "kescience_mgnify.pangenome_stats"]
---
# kescience_mgnify

kescience_mgnify is a collection in the [[entities/kbase-data-lakehouse|KBase Data Lakehouse]] that holds MGnify genomes (also called MGnify MAGs or the MGnify genome catalog). It has genome metadata, CAZy class counts (genome_cazy) and pre-computed pangenome statistics (pangenome_stats). Reports used it for CAZyme ecology [src: cazyme_pangenome_ecology], metal ecology [src: comprehensive_metal_ecology], biome labelling [src: gene_function_ecological_agora], metal biogeography [src: metal_resistance_global_biogeography] and plant microbiome work. [src: plant_microbiome_ecotypes] The collection is also the Lakehouse's EBI MGnify metagenomics service, so its name is mgnify, not "magnify". [src: discoveries]

## Key facts

- Tables used include genome, genome_cazy and pangenome_stats, which gave metadata, CAZy class counts and pangenome statistics for 49K genomes across 18 biomes. [src: cazyme_pangenome_ecology]
- Plant microbiome work used species, genome, gene_mobilome, gene_bgc, genome_kegg_module and genome_cog (BGC = biosynthetic gene cluster). [src: plant_microbiome_ecotypes]
- Biome labels came from the species, biome and genome tables, with 28.4% species coverage and 18 biomes. [src: gene_function_ecological_agora]
- The collection supplies an OTU × sample abundance matrix (via [[entities/microbeatlas|MicrobeAtlas]]) for Levins' niche breadth calculation (OTU = operational taxonomic unit). [src: comprehensive_metal_ecology]

## CAZyme tables

genome_cazy has about 345K rows. It joined cleanly to genome on genome_id with no performance issues. Pivoting 49K genomes × 7 CAZy classes to wide format took seconds in pandas, with no Spark needed. pangenome_stats is pre-computed, so per-gene tables need no aggregation. The study found CAZyme class composition (GH and GT in particular) differs 3–4× across bacterial biomes (GH = glycoside hydrolase, GT = glycosyl transferases). [src: cazyme_pangenome_ecology] See [[concepts/biome-level-carbohydrate-active-enzyme-repertoire-differentiation]].

Caveat: genome_cazy gives only 7 top-level classes (GH, GT, PL, CE, AA, CB, CL), not individual families such as GH1 or GH2. [src: cazyme_pangenome_ecology]

## Biome coverage

In an audit of 18,989 species, kescience_mgnify.species biome_id covered 28.4% (5,392 species) with 18 discrete biome categories. [src: gene_function_ecological_agora] The discoveries digest also lists 28.4% categorical biome coverage. [src: discoveries] That project did not query MGnify's per-sample taxa-coverage matrices, which it names as a future direction for finer ecological inference. For Mycobacteriaceae, the MGnify breakdown shows 53 human-skin, 16 human-vaginal, 15 human-gut and 11 chicken-gut species. [src: gene_function_ecological_agora] See [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]] and [[entities/mycobacteriaceae]].

## Metal ecology

Both P1 and P5 use per-Mb metal-gene density from the same MGnify MAG dataset (01_pgls_input_bacteria.csv), so the predictor is consistent by construction. An exploratory analysis (NB22) used mean completeness and contamination per genus from kescience_mgnify.genome, for n = 1,107 genera. An independent niche metric was the per-genus Shannon entropy of biome_name across MAGs, with n = 1,006 genera having both metrics. [src: comprehensive_metal_ecology] See [[concepts/robustness-and-replication-of-niche-breadth-associations]].

In MGnify, 5/8 double-signal KOs (KO = KEGG ortholog) with data were significant for environmental metal enrichment at FDR q < 0.1 (FDR = false discovery rate). Five other double-signal KOs (nrsD, merE, merD, shp, doxDA) were absent from the dataset and could not be assessed this way. [src: comprehensive_metal_ecology]

## Metal resistance biogeography

The biogeography project extracted 260,652 environmental MAGs from MGnify, and 30,497 remained after filtering host-associated biomes. Of these, 22,356 had usable coordinates, which is 73.3% coverage. In that georeferenced set, 2.8% of MAGs carry at least one metal resistance type. The report calls metal resistance rare in the global environmental MAG pool. [src: metal_resistance_global_biogeography] See [[concepts/geographic-and-biome-distribution-of-environmental-metal-resistance]].

## Plant microbiome cross-validation

The MGnify genome catalogue used for cross-validation has 20,473 species across 4 biomes. It was integrated with pangenome data for 293K genomes. The taxonomy bridge linked these species to 1,185 pangenome genera, with 9,603 MGnify species in matched genera. [src: plant_microbiome_ecotypes]

| Biome | Species | Genera |
|---|---|---|
| soil | 19,472 | 4,229 [src: plant_microbiome_ecotypes] |
| tomato rhizosphere | 579 | 309 [src: plant_microbiome_ecotypes] |
| maize rhizosphere | 336 | 212 [src: plant_microbiome_ecotypes] |
| barley rhizosphere | 86 | 52 [src: plant_microbiome_ecotypes] |

Findings:
- In the MGnify mobilome analysis, plant-associated genera carried significantly more mobile elements per genome than non-plant genera: median 3.7 vs 2.8, Mann-Whitney U p=1.49×10⁻⁵. [src: plant_microbiome_ecotypes] This comparison is limited to soil-dwelling plant-associated genera against soil-dwelling non-plant genera. [src: plant_microbiome_ecotypes] The soil mobilome analysis detected 17,323 entries across 563 pangenome genera, using ISEScan, ICEfinder and geNomad. [src: plant_microbiome_ecotypes] The report sets this genus-level enrichment against genome-level mobile element depletion in the literature. [src: plant_microbiome_ecotypes] See [[concepts/mobile-elements-and-horizontal-transfer-of-plant-interaction-genes]].
- T3SS (type III secretion system) enrichment in rhizosphere versus soil was 2× from MGnify. [src: plant_microbiome_ecotypes]
- KEGG modules M00238, M00769, M00136, M00615 and M00438 were each 2–3× enriched in rhizosphere. [src: plant_microbiome_ecotypes]
- The soil BGC analysis classified 17,608 BGCs into MiBIG categories across 579 pangenome genera. [src: plant_microbiome_ecotypes] The shares were Polyketide 23.1% [src: plant_microbiome_ecotypes], NRP 13.9% [src: plant_microbiome_ecotypes], Saccharide 13.2% [src: plant_microbiome_ecotypes], RiPP 12.6% [src: plant_microbiome_ecotypes] and Terpene 12.7%. [src: plant_microbiome_ecotypes] Average BGC-to-MiBIG similarity ranged from 0.38–0.89. [src: plant_microbiome_ecotypes]

Caveat: BGC, mobilome and defense annotations are available only for the soil biome, not for tomato, maize or barley rhizosphere. The mobilome and BGC comparisons are therefore soil-dwelling plant-associated genera against soil-dwelling non-plant genera, not rhizosphere against bulk soil. [src: plant_microbiome_ecotypes] See [[concepts/isolation-metadata-versus-metagenomic-cross-validation-of-plant-associated-taxa]].
