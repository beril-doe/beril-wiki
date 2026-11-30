---
type: "Concept"
description: "Covers how biome enrichment, BacDive phenotypes and environmental embeddings were used to test whether atlas findings match expected habitats, and the limits of such association evidence."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_analysis__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Ecological and phenotypic grounding of gene-flow signatures

This page is about the ecological and phenotypic grounding of gene-flow signatures. It covers how biome enrichment, BacDive phenotypes and environmental embeddings were used to test whether atlas findings match expected habitats, and where association evidence stops. The strongest evidence comes from one project, gene_function_ecological_agora, where three pre-registered atlas findings were grounded in biomes and phenotypes. That report itself says the biome results show statistical association, not causal mechanism. [src: gene_function_ecological_agora] Elsewhere, sparse coverage, genome-based scores and compositional confounds limit what the evidence shows. [src: bacdive_metal_validation, bacdive_phenotype_metal_tolerance, functional_dark_matter, neon_mag_functional_discovery, pathway_capability_dependency] One project (prophage_ecology) found no significant lineage-level environmental enrichment. [src: prophage_ecology]

## Substrates available for grounding

The [[entities/kbase-data-lakehouse]] offers several environmental and phenotype substrates, each with partial coverage. ncbi_env gives 88.8% biosample geographic coverage. kescience_mgnify gives 28.4% categorical biome coverage. kescience_bacdive gives 32% phenotype coverage via a GCF→GCA fallback. kescience_fitnessbrowser gives bidirectional best hit (BBH) coverage for ~30 organisms. [src: discoveries] The agora report says the two pangenome-internal substrates (ncbi_env and the AlphaEarth satellite-imagery embeddings), combined with MGnify, yield richer environmental annotation than its earlier external-substrate plan suggested. The agora report gives BacDive metabolic phenotype anchors a 32% species coverage. Its MGnify labels covered 28% of species in 18 biome categories. [src: gene_function_ecological_agora]

## Three-substrate convergence in the atlas

The report states that three pre-registered findings ground in expected biomes at p < 10⁻¹¹. These are NB12 mycolic-acid Innovator-Isolated, NB16 photosystem II (PSII) Innovator-Exchange and the Phase 1B Bacteroidota polysaccharide utilization locus (PUL) finding. It adds that two of three were also confirmed by BacDive phenotype anchors and all three by AlphaEarth environmental-cluster concentration. A separate statement says the confirmed Mycobacteriaceae mycolic-acid and Cyanobacteria PSII hypotheses both survive D2 residualization and are grounded in expected biomes at p < 10⁻¹¹. [src: gene_function_ecological_agora] The report argues the findings are robust because three independent substrates converge: atlas effect sizes, ecology grounding and phenotype anchors. [src: gene_function_ecological_agora, discoveries] It calls independent-substrate convergence the project's defining methodological move. [src: gene_function_ecological_agora] The discoveries digest restates that concordance makes a clade-level verdict robust against single-substrate failure. [src: discoveries] These are the report's own arguments, and the atlas evidence comes from the gene_function_ecological_agora project. [src: gene_function_ecological_agora]

### Biome enrichment

| Clade | Biome | Clade % | Atlas % | Fold | Fisher p |
|---|---|---|---|---|---|
| Cyanobacteriia (n=309) | photic aquatic | 63.8% | 23.0% | 2.77× | < 10⁻⁵² [src: gene_function_ecological_agora] |
| Cyanobacteriia (n=309) | marine | 35.3% | 15.1% | 2.33× | < 10⁻¹⁸ [src: gene_function_ecological_agora] |
| Mycobacteriaceae (n=459) | soil OR host-pathogen | 29.0% | 16.4% | 1.76× | < 10⁻¹¹ [src: gene_function_ecological_agora] |

Other NB23 results are Mycobacteriaceae at 7.88× in host-pathogen environments with p<10⁻⁴⁵ and Bacteroidota at 1.40× in gut/rumen with p<10⁻³⁵. [src: gene_function_ecological_agora]

Raw p-values for four of these tests are 8.3×10⁻¹⁹ for Cyanobacteriia × marine, 1.5×10⁻⁵³ for Cyanobacteriia × photic aquatic, 3.6×10⁻⁴⁶ for Mycobacteriaceae × host-pathogen and 8.0×10⁻¹² for Mycobacteriaceae × (soil OR host-pathogen). All four survive Bonferroni correction. Of six ecology tests, 5 survive, and the one that does not is the previously reported Mycobacteriaceae soil null. [src: gene_function_ecological_agora]

A phylum-level sanity check matched well-established ecology. Cyanobacteriota were 33.2% marine and 60.7% photic. Bacillota_A (Clostridia) were 81.0% gut/rumen. Verrucomicrobiota were 65.6% photic. Planctomycetota were 38.7% marine. [src: gene_function_ecological_agora]

### A null result next to the anchor

[[entities/mycobacteriaceae]] were not enriched for soil: 12.9% versus 14.5% of the atlas, fold 0.88×, Fisher p 0.87. The soil enrichment for the mycolic-acid signature is null, and host-pathogen enrichment is the clean anchor. The report attributes the failure to clinical-isolate skew among species representatives. The clade is overwhelmingly host-pathogen-associated in the metadata, with an MGnify breakdown of 53 human-skin, 16 human-vaginal, 15 human-gut and 11 chicken-gut species. [src: gene_function_ecological_agora]

### BacDive phenotype anchors

The report says BacDive anchors confirm the mycobacterial aerobic-rod and Bacteroidota saccharolytic profiles. [src: gene_function_ecological_agora]

For Mycobacteriaceae, Gram stain was positive 171 / negative 1. Motility was non-motile 195/196 (99%). Oxygen tolerance was 89.4% aerobic-leaning (aerobe 40.9% + obligate aerobe 31.1% + microaerophile 17.4%). NB24 describes the profile as Gram-positive, non-motile, rod-shaped and catalase-positive. An aerobic-rod-catalase anchor was reported in n=318. [src: gene_function_ecological_agora]

For [[entities/bacteroidota]], rod-shaped records numbered 344, and 78% were non-motile. NB24 reports a 1.5× anaerobe enrichment with saccharolytic, glycoside-hydrolase-rich profiles; the PUL anchor is saccharolytic and GH-rich (n=577). Utilization of maltose (230+), raffinose (155+), esculin (228+), cellobiose, glucose and lactose is described as a saccharolytic, PUL-predicted signature, and as the strongest available BacDive anchor for the PUL finding. Top enzymes were leucyl-aminopeptidase (415), β-galactosidase (391), α-galactosidase (340), β-glucosidase (339) and β-N-acetylhexosaminidase (299), a glycoside-hydrolase-rich profile consistent with PUL. [src: gene_function_ecological_agora]

Cyanobacteriia are anchored by biome (p < 10⁻⁵²) and environmental-cluster concentration, because BacDive coverage is too thin. The BacDive coverage there is n=4. [src: gene_function_ecological_agora]

### Environmental clusters

AlphaEarth-based clusters (NB25) separate habitats, and the report says focal clades concentrate in the expected clusters. Cluster 0 (n=818) is marine + sponge tissue + hypoxic seawater. Cluster 1 (n=812) is chicken-gut + human-gut + activated sludge. Cluster 4 (n=328) is sheep-rumen + stool + rumen. Cluster 6 (n=228) is hypersaline soda lake sediment + Microcystis lake. [src: gene_function_ecological_agora]

Cyanobacteriia (n_AE=90) had 35.6% in cluster 0 and 17.8% in clusters 5+8, matching NB16 expectations. Mycobacteriaceae (n_AE=50) had 34.0% in cluster 1 and 20.0% in cluster 3, matching the host-pathogen anchor. [src: gene_function_ecological_agora]

Mean recent-gain counts per species (KEGG orthologs, KOs) varied by cluster:

| Cluster | Regulatory | Metabolic | Mixed | Description |
|---|---|---|---|---|
| 5 | 3,178 | 10,891 | 6,418 | mouse-gut + marine + acid mine drainage [src: gene_function_ecological_agora] |
| 8 | 3,091 | 10,063 | 6,008 | marine + human-gut + soil [src: gene_function_ecological_agora] |
| 3 | 2,627 | 8,173 | 5,446 | gut [src: gene_function_ecological_agora] |
| 6 | 490 | 1,475 | 1,100 | hypersaline + Microcystis [src: gene_function_ecological_agora] |

Mixed-biome clusters 5 and 8 carried the highest recent-gain density, and the hypersaline cluster 6 the lowest. The report calls this consistent with Innovator-Exchange dominance and ecology-driven horizontal gene transfer (HGT). [src: gene_function_ecological_agora]

## Grounding beyond the atlas

In functional_dark_matter, 29/47 (61.7%) of testable dark gene clusters matched pre-registered condition–environment predictions. Carrier genomes were enriched in the environments predicted by their lab fitness phenotype. Pseudomonas syringae dark genes with in-planta or stress phenotypes were enriched in plant-associated genomes. The report reads the directional concordance across datasets as supporting the inference that lab fitness phenotypes reflect real ecological function. It also states that NMDC trait correlations show ecological co-occurrence, not causal gene–phenotype links. [src: functional_dark_matter]

In prophage_ecology, the lack of significant lineage-level enrichment (H1b) contrasts with Paez-Espino et al.'s (2016) finding of strong habitat-type specificity for most viral groups. [src: prophage_ecology]

## Limits of association evidence

- The biome enrichments show statistical association between focal clades and expected biomes. They do not say whether environment drives function-class innovation, innovation drives niche occupancy, or a third factor drives both. [src: gene_function_ecological_agora]
- The report proposes the wording "ecology consistency" or "ecology anchoring" in place of "ecology grounding", and "consistent with" the expected biome in place of "grounded in". [src: gene_function_ecological_agora]
- Habitat enrichment of universal cellular machinery usually reflects a taxonomic-abundance shift, such as Cyanobacteria over-represented in water, rather than a novel functional capability (neon_mag_functional_discovery). [src: neon_mag_functional_discovery]
- MGnify use in the agora report was limited to categorical biome labels. Per-sample taxa-coverage matrices were not queried, and the report names them as a direction for finer ecological inference. [src: gene_function_ecological_agora]
- Abundance is not activity. No environmental dataset measures the census compounds, so the global atlas is a biome-occupancy proxy. Genus enrichment in soil does not establish degradation there. [src: enigma_carbon_census_1]
- BacDive metal-utilization validation was inconclusive because only 24 records matched. [src: bacdive_metal_validation]
- Taxonomy alone explains 35.4% of metal-tolerance variance and phenotype alone 16.3%. Their combination gives R² = 34.5%, slightly worse than taxonomy alone. [src: bacdive_phenotype_metal_tolerance]
- Metal Fitness Atlas scores are genome-based predictions. The phenotype associations are therefore phenotype-to-genome rather than phenotype-to-phenotype, despite partial-correlation control for n_metal_clusters. [src: bacdive_phenotype_metal_tolerance]
- BacDive testing is biased toward well-studied organisms such as Pseudomonas and E. coli. [src: bacdive_phenotype_metal_tolerance]
- AlphaEarth embeddings have only 28.4% genome coverage in the ecotype report. [src: ecotype_analysis] In pathway_capability_dependency they cover only 28% of genomes (83K/293K), which would significantly limit the sample size of a proposed niche-breadth analysis. [src: pathway_capability_dependency] The ecotype report suggests they may not fully capture ecologically relevant variation. [src: ecotype_analysis] The env_embedding_explorer report reads a plateau above ~5,000 km as suggesting that embeddings capture land use and vegetation more than raw distance. [src: env_embedding_explorer]
- The agora report acknowledges that M22 lacks validation anchors and defers them to Phase 4 P4-D1/P4-D3. [src: gene_function_ecological_agora]

## Open Directions

- Test the Mycobacteriaceae soil null by re-running the enrichment on non-clinical representatives only. This would show whether clinical-isolate skew explains it.
- Extend BacDive anchoring to Cyanobacteriia (n=4 now) with other phenotype sources, so that PSII is not anchored by biome alone.
- Add direct tolerance measurements to the metal analyses to replace genome-predicted scores. That would turn the associations into phenotype-to-phenotype tests.
- Compare enrichments computed only on genomes with MGnify or AlphaEarth coverage against all genomes. This would quantify how partial coverage shifts the fold values.
- Query MGnify per-sample taxa-coverage matrices to test whether finer-grained ecology still matches the categorical biome results.
- Build a non-genome validation for M22, the item the report defers to P4-D1/P4-D3.
