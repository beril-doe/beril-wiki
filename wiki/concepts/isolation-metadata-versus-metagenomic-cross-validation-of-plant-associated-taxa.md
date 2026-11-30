---
type: "Concept"
description: "How pangenome-based plant classification from isolation metadata compares with metagenome-derived rhizosphere and soil catalogues, including concordance, T3SS enrichment and host-specific genera."
sources: ["summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Isolation-metadata versus metagenomic cross-validation of plant-associated taxa

Pangenome-based plant classification from isolation metadata agrees only weakly with metagenome-derived rhizosphere catalogues at genus level. The main evidence is one report, plant_microbiome_ecotypes, which compared KBase Data Lakehouse pangenomes with the MGnify catalogue. A functional marker, the type III secretion system (T3SS), validated well in that comparison, but taxon lists overlapped little. [src: plant_microbiome_ecotypes] One other report attributes a low soil/rhizosphere share to metadata sampling bias, and a prophage report found concordance with pangenome results for some modules. [src: pgp_pangenome_ecology, prophage_ecology]

## Literature Context

The candidate papers show that rhizosphere communities differ from bulk soil, but they do not test how isolation metadata compare with metagenomic catalogues. A saline-soil study of three salt-tolerant plant species found bacterial and fungal taxa enriched in rhizosphere versus non-rhizosphere soil. It also found plant growth-promoting and salt-adaptation genes more abundant in the rhizosphere, with Pseudomonas and Woeseia as core genera [PMID 41242205](https://pubmed.ncbi.nlm.nih.gov/41242205/). A transcriptome-guided study of a rhizosphere Pseudomonas found genes induced during root colonization that were more abundant in rhizosphere communities than in bulk soils. Some of these genes were more prevalent in plant-associated Pseudomonas genomes than in genomes from other environments [PMID 41345977](https://pubmed.ncbi.nlm.nih.gov/41345977/). That combination of comparative genomics and metagenomes is the same logic the corpus applies to plant-association markers.

Host and context dependence also appears in the candidates. Wheat domestication and host genotype co-shaped rhizosphere microbiomes and their metabolic functions [PMID 37004105](https://pubmed.ncbi.nlm.nih.gov/37004105/). Sugarcane tissues and rhizosphere soil carried distinct microbial communities, with Burkholderia varying across four sugarcane species [PMID 39560390](https://pubmed.ncbi.nlm.nih.gov/39560390/). In squash, 199 of 1009 bacterial genera were exclusively associated with roots under arid conditions. That result came from a small shotgun set (N = 6 rhizospheres) [PMID 34818799](https://pubmed.ncbi.nlm.nih.gov/34818799/). A pomegranate study found comparable diversity in bulk and rhizosphere soil, so rhizosphere enrichment is not universal [PMID 38805323](https://pubmed.ncbi.nlm.nih.gov/38805323/). Finally, a study of IAA (indole-3-acetic acid) degraders found 21 of 183 root isolates able to degrade IAA. It also used metagenome-assembled genomes from different habitats to show increased colonization preference from soil to root [PMID 39591453](https://pubmed.ncbi.nlm.nih.gov/39591453/). That is a case where isolate genomics and metagenomes were combined.

Against this background, the corpus's host-specific genera are consistent in direction with the host-dependent assembly reported above. It found 117 genera unique to tomato, 54 to maize and 5 to barley rhizosphere. The corpus's low genus-level concordance (11.7% Jaccard overlap between 487 pangenome plant genera and 438 MGnify rhizosphere genera) has no direct counterpart in these candidates. None of them compares isolation-metadata classification with a metagenomic catalogue, so this result is novel relative to the retrieved literature. The corpus's own explanations, opportunistic isolates and uncultured lineages, remain untested.

The corpus's T3SS result is also not directly supported or contradicted by the candidates. It reported T3SS prevalence of 24.0% in tomato, 21.6% in maize and 22.3% in barley rhizosphere, against 12.3% in bulk soil. The candidates report functional enrichment in the rhizosphere, but none of them examines T3SS. They therefore give only general context. The core 17-genus set, which includes Pseudomonas_E and Streptomyces, overlaps taxonomically with genera highlighted in the Pseudomonas, Streptomyces and Burkholderia work above. That overlap is suggestive only, and these studies are single-crop or single-site.

## Two sources of "plant-associated"

The pangenome classification rests on cultivation metadata, meaning where a strain was isolated. MGnify instead records where a genome is detected in a metagenome. The census started from 293,059 GTDB r214 genomes. It used NCBI isolation_source regex matching as the primary source. ncbi_env EAV table cross-validation upgraded 695 genomes. BacDive isolation records identified 2,482 plant strains but gave 0 new upgrades. Only 7,995 of 293,059 genomes (2.7%) had plant-associated annotations. Compartment classification depends on isolation_source metadata of variable quality and coverage. [src: plant_microbiome_ecotypes]

Related skews appear elsewhere. In the plant growth promoting (PGP) analysis, only 1,637 species (5.9% of species with an environment label) were soil/rhizosphere dominant. The report attributes this to NCBI's clinical and host-associated sampling bias. [src: pgp_pangenome_ecology] In the ecotype analysis, 106 of 224 species (47%) were majority human-associated. [src: ecotype_env_reanalysis] A separate report attributes a failed soil enrichment in Mycobacteriaceae to clinical-isolate skew among species representatives. [src: gene_function_ecological_agora]

## Concordance of genus lists

Concordance was low. Pangenome-derived plant genera (487) and MGnify rhizosphere genera (438) had only 11.7% Jaccard overlap. The report attributes this to different data sources and sampling biases rather than classification error. It also says the gap limits the strength of cross-validation conclusions. [src: plant_microbiome_ecotypes]

The report offers two untested interpretations:
- The 390 pangenome-only plant genera likely include opportunistic soil bacteria isolated from plants rather than rhizosphere specialists. [src: plant_microbiome_ecotypes]
- The 341 MGnify-only rhizosphere genera may include uncultured lineages absent from GTDB. [src: plant_microbiome_ecotypes]

MGnify contained 93 pangenome plant genera in soil but not in rhizosphere, which suggests broader environmental associations. [src: plant_microbiome_ecotypes]

## Cross-validation in other reports

Metagenomic cross-validation of a different kind came from the prophage_ecology report. Its NMDC cross-validation with pangenome results confirmed concordance for prophage modules B, C, and G. [src: prophage_ecology]

In the pseudomonas_carbon_ecology report, environment classification of Pseudomonas from pathway content was only moderately successful. A Random Forest assigned strains to 4 environment classes (soil: 13, freshwater: 13, plant_surface: 19, rhizosphere: 6; n = 51 after filtering). It reached balanced accuracy of 0.408 +/- 0.169 in 5-fold stratified CV, above the 0.250 chance baseline. The report says the moderate accuracy likely reflects small class sizes, overlap between related environment types such as soil and rhizosphere, and the coarse resolution of 62 GapMind pathways. [src: pseudomonas_carbon_ecology]

## MGnify catalogue and taxonomy bridge

The MGnify catalogue has 20,473 species across 4 biomes. The taxonomy bridge linked them to 1,185 pangenome genera, with 9,603 MGnify species in matched genera. [src: plant_microbiome_ecotypes] Biome composition was:
- soil: 19,472 species in 4,229 genera. [src: plant_microbiome_ecotypes]
- tomato rhizosphere: 579 species in 309 genera. [src: plant_microbiome_ecotypes]
- maize rhizosphere: 336 species in 212 genera. [src: plant_microbiome_ecotypes]
- barley rhizosphere: 86 species in 52 genera. [src: plant_microbiome_ecotypes]

## T3SS enrichment as a functional cross-check

T3SS prevalence in MGnify was roughly 2× higher in crop rhizosphere biomes (tomato 24.0%, maize 21.6%, barley 22.3%) than in bulk soil (12.3%). The report presents this as independent confirmation of T3SS as a plant-association marker. KEGG module M00332 (T3SS) was enriched in all 3 rhizosphere biomes (22–24%) over soil (12.3%). Modules M00238, M00769, M00136, M00615 and M00438 were each 2–3× enriched in rhizosphere. [src: plant_microbiome_ecotypes]

The report says this agrees with Gonzalez-Vallina et al. (2024), who found family-specific T3SS/T6SS (type VI secretion system) enrichment in rhizosphere metagenomes. It also cites Tampakaki (2022), who found T3SS widespread in both beneficial and pathogenic plant bacteria. The report states that integrating the pangenome data with MGnify independently validates T3SS enrichment, mobilome patterns and core rhizosphere genera. [src: plant_microbiome_ecotypes]

A related within-pangenome result is that *P. syringae* dark genes with in-planta or stress phenotypes are enriched in plant-associated genomes. [src: functional_dark_matter] Three of five focal PGP genes were enriched in soil at BH-FDR (Benjamini-Hochberg false discovery rate) q < 0.05, comparing 1,039 soil/rhizosphere species with 10,233 other species. For acdS, enrichment held in a strict rhizosphere-only sensitivity analysis (OR = 10.6, q = 7.6e-38). [src: pgp_pangenome_ecology] Glycoside hydrolase genes were also 3–4× more abundant in fiber-rich environments, including tomato-rhizosphere (31.9) and barley-rhizosphere (37.7), than marine (9.0). [src: cazyme_pangenome_ecology]

Metagenomic cross-validation of an unrelated trait, PHB (polyhydroxybutyrate) granule carriage, was reported separately. A genus-level cross-validation matched 693 genera between pangenomes and NMDC metagenomes, and PHB-high genera were more abundant (Mann-Whitney p = 8.41 x 10^-22). A separate NMDC cross-validation (H1c) gave significant but small abiotic correlations (|rho| < 0.12). [src: phb_granule_ecology]

## Host-specific and core genera

MGnify detected 17 genera in all 3 crop rhizospheres, including Pseudomonas_E, Streptomyces, Variovorax, Telluria and Acidovorax. Host-unique genera numbered 117 for tomato, 54 for maize and 5 for barley. The host-specificity matrix (NB11) is the source of these counts. The report proposes the 17 shared genera as a candidate core rhizosphere microbiome for crop-agnostic biocontrol. It proposes host-specific genera as candidates for crop-specific formulations. [src: plant_microbiome_ecotypes]

Among plant-associated genera, 84 produce NRP/siderophore BGCs (biosynthetic gene clusters). The top producers were Mycobacterium (406), Pseudomonas_E (125) and Streptomyces (113). The report calls this consistent with the importance of siderophore-mediated iron acquisition in plant colonization. It regards these 84 genera as prime candidates for synthetic community design. The soil BGC analysis classified 17,608 BGCs into MiBIG categories across 579 pangenome genera with data. [src: plant_microbiome_ecotypes]

## Limits of the MGnify comparison

BGC, mobilome and defense annotations in MGnify exist only for the soil biome, not for the tomato, maize or barley rhizosphere biomes. So those analyses compare soil-dwelling plant-associated genera with soil-dwelling non-plant genera, not rhizosphere with bulk soil. [src: plant_microbiome_ecotypes]

## Open Directions

- Re-score the 487 pangenome plant genera against MGnify detection at species level. This would show whether the 11.7% Jaccard overlap is a genus-aggregation artefact.
- Test whether the 390 pangenome-only genera are opportunistic soil bacteria. Compare their abundance in MGnify soil with their isolation-source diversity.
- Check whether the 341 MGnify-only genera lack GTDB representatives. That would test the uncultured-lineage explanation.
- Obtain rhizosphere-biome BGC and mobilome annotations. That would allow a direct rhizosphere versus bulk-soil comparison.
- Repeat the T3SS comparison with family-level stratification, to compare with the family-specific results of Gonzalez-Vallina et al.
- Enlarge the Pseudomonas rhizosphere class (6 strains) and add finer pathway resolution, to test whether soil versus rhizosphere overlap limits environment classification.
