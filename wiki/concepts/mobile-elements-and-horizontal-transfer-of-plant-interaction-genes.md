---
type: "Concept"
description: "Evidence from transposase proxies, contig co-location and mobilome data on whether plant-interaction genes are mobile, including the genus-versus-genome scale discrepancy."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Mobile elements and horizontal transfer of plant-interaction genes

This page asks whether plant-interaction genes are mobile. The main evidence is one project, plant_microbiome_ecotypes, which used transposase proxies, contig co-location and MGnify mobilome data. Its results point both ways. Transposase co-occurrence is strong, but marker singletons are less enriched than average, and the genus-level and genome-level mobilome signals disagree. Without GeNomad mobile-element annotations, the report assessed horizontal gene transfer indirectly through proxies. [src: plant_microbiome_ecotypes] Contig co-location shows markers and transposases on the same contigs, but it does not show that the markers themselves are mobile. The MGnify counts quantify mobile elements per genus, not per marker gene.

## Literature Context

The candidate literature establishes that mobile genetic elements (MGEs) are widespread in soil and plant-associated bacteria and are treated as a major route of adaptation. Reviews describe MGEs in soil and plant-associated bacteria and the factors affecting gene transfer [PMID 17961477](https://pubmed.ncbi.nlm.nih.gov/17961477/). They also describe plasmids as supplying metabolic, resistance and pathogenicity-related genes in the plant environment, while noting that the role of mobile elements for plant-associated bacteria is only beginning to be understood [PMID 30070649](https://pubmed.ncbi.nlm.nih.gov/30070649/). Another review argues that gain and loss of genomic islands and other MGEs frequently mediate lifestyle transitions in agroecosystem bacteria, while core genome stability is preserved [PMID 42283811](https://pubmed.ncbi.nlm.nih.gov/42283811/). A phytosphere review cautions that the selective forces driving gene transfer and persistence in situ are not well understood [PMID 33873398](https://pubmed.ncbi.nlm.nih.gov/33873398/).

More specific evidence comes from genomes. An analysis of 5,565 plant-associated bacterial genomes found integrons abundant in Pseudomonadales, Burkholderiales and Xanthomonadales. It detected nearly 9,000 gene cassettes and reported that integrons facilitate cross-species HGT, particularly in the phyllosphere [PMID 38741746](https://pubmed.ncbi.nlm.nih.gov/38741746/). In four Pseudomonas amygdali pv. aesculi genomes, effector genes were mostly associated with insertion sequence elements, and the coronatine cluster moved from a chromosomal location to a mobilizable plasmid [PMID 37541538](https://pubmed.ncbi.nlm.nih.gov/37541538/). A survey of 9,725 unique plasmid sequences found that plasmid traits varied with environment, including plant, and with host taxonomy. Environment differences in broad COG categories were not fully explained by host taxonomy, which suggests selection on plasmid traits [PMID 36629415](https://pubmed.ncbi.nlm.nih.gov/36629415/).

The corpus's transposase and integrase co-occurrence result (OR=15.95 among 1,136 plant-associated species) is consistent with this picture of mobile-element-linked plant-interaction genes. It is a proxy, though, and does not show transfer. The corpus's adjacent marker–transposase pairs involve effectors, T6SS, type III secretion, quorum sensing, cellulase and T4SS. Those pairs are compatible with the plasmid and effector mobilization reported in P. amygdali [PMID 37541538](https://pubmed.ncbi.nlm.nih.gov/37541538/). The hub does not identify the transposases as insertion sequences, so this is only a loose parallel. Its partial H4 proxy results align with the integron work [PMID 38741746](https://pubmed.ncbi.nlm.nih.gov/38741746/).

The MGnify finding of 3.7 vs 2.8 mobile elements per genome in plant-associated genera is direct mobile-element quantification, but only for soil-biome genera. It shows MGE presence and is not a measure of HGT activity. It is compatible with the reviews' view of MGEs as common in soil and plant-associated bacteria [PMID 42283811](https://pubmed.ncbi.nlm.nih.gov/42283811/), but it does not by itself demonstrate active transfer. The candidate papers do not address the corpus's genus-versus-genome discrepancy with Levy et al. (2018) and Bograd et al. (2025). The corpus's hypothesis that adaptation involves accessory acquisition followed by core stabilization echoes the review's emphasis on dynamic MGEs with preserved core genome stability [PMID 42283811](https://pubmed.ncbi.nlm.nih.gov/42283811/). It remains untested here. The singleton enrichment of 0.78, below the genomic average, has no direct counterpart in these papers and is novel relative to them.

## Transposase proxy evidence

Plant-interaction markers co-occur strongly with transposase/integrase singletons, which supports the idea of mobility. The proxy was 986,464 transposase/integrase singleton clusters (722,674 transposase and 263,790 integrase). [src: plant_microbiome_ecotypes] Among 1,136 plant-associated species, those carrying singleton marker gene clusters were 16× more likely to carry transposase/integrase singletons (Fisher's exact OR=15.95, p=8.8e-20). [src: plant_microbiome_ecotypes, discoveries] The discoveries digest reads this as recent horizontal acquisition on mobile genetic elements. [src: discoveries]

Per-marker odds ratios for transposase co-occurrence differ across marker classes:
- DAPG biocontrol: OR=8.75. [src: plant_microbiome_ecotypes]
- ACC (1-aminocyclopropane-1-carboxylate) deaminase: OR=6.43. [src: plant_microbiome_ecotypes]
- Nitrogen fixation: OR=3.76. [src: plant_microbiome_ecotypes]
- Pathogenic markers: T4SS (type IV secretion system) OR=3.23, T6SS (type VI secretion system) OR=2.66, and effectors OR=2.67. [src: plant_microbiome_ecotypes]

This **limits** the strong co-occurrence result. The overall singleton enrichment ratio for markers was 0.78, so markers are less mobile than the genomic average (Wilcoxon p<1e-300). The report reads the mixed signal this way: individual HGT (horizontal gene transfer) events are common, but markers as a class are under stronger purifying selection, probably because they are functionally important once acquired. It also says the mixed signal shows the limits of proxy approaches. [src: plant_microbiome_ecotypes]

## Contig co-location

Contig co-location analysis found 498,677 marker-transposase pairs on shared contigs across 18,569 species. T4SS had the most co-located pairs (84,411) and the closest median distance (238 genes). Fifteen pairs were immediately adjacent at gene-number distance 1. They spanned effectors, T6SS, T3SS (type III secretion system), quorum sensing, cellulase and T4SS, in species including Rhizobium ecuadorense, Phytobacter ursingii and Burkholderia puraquae. [src: plant_microbiome_ecotypes] For T4SS in particular, see [[entities/type-iv-secretion-system]].

## Genus versus genome scale

MGnify genus-level data show more mobile elements in plant-associated genera. The median was 3.7 vs 2.8 mobile elements per genome (Mann-Whitney U p=1.49×10⁻⁵). The soil analysis detected 17,323 mobilome entries across 563 pangenome genera, using ISEScan, ICEfinder and geNomad. Element types included IS110, IS701, IS1634, IS256 and IS3 elements, plasmids, prophages, terminal inverted repeats and viral sequences. [src: plant_microbiome_ecotypes] See [[entities/kescience-mgnify]].

This appears to **contradict** genome-level studies (Levy et al. 2018; Bograd et al. 2025), which report fewer mobile elements in plant-associated genomes. The report suggests the difference reflects rhizosphere/soil genera versus endosphere-focused comparisons. It hypothesizes a scale-dependent resolution. At the genome level, plant-adapted strains may shed mobile elements as beneficial functions stabilize into the core genome. At the genus level, accessory-element diversity across strains inflates the aggregate count. It frames this as HGT-mediated accessory acquisition followed by core stabilization. The report documents the scale dependence. [src: plant_microbiome_ecotypes]

The genus-level result aligns with Rajabal et al. (2024), who describe the rhizosphere as an HGT hotspot. The partial H4 proxy results align with Ghaly et al. (2024) on integrons as HGT hotspots in plant-associated bacteria. They also align with Pinto-Carbo et al. (2016) on HGT between obligate plant symbionts. [src: plant_microbiome_ecotypes]

The MGnify comparison has a further limit. BGC (biosynthetic gene cluster), mobilome and defense annotations exist only for the soil biome, not the tomato, maize or barley rhizosphere biomes. The analyses therefore compare soil-dwelling plant-associated genera with soil-dwelling non-plant genera, not rhizosphere with bulk soil. [src: plant_microbiome_ecotypes]

## Direct annotation gap

Catalog verification found that genomad_mobile_elements is not ingested in the KBase Data Lakehouse. [src: gene_function_ecological_agora] The plant report proposes replacing its proxies with direct geNomad mobile-element predictions when available, to strengthen H4 conclusions and resolve the genus-versus-genome signal. [src: plant_microbiome_ecotypes] A separate report proposes using bakta_amr or genomad_mobile_elements cross-references, if available, to split COG (clusters of orthologous groups) category L into IS-element loci versus true DNA repair loci (recA, mutL, uvr*). [src: gene_copy_number_variation] For phaC, a different report proposes a gene tree compared with the species tree to find incongruent HGT branches, rather than relying on core/accessory status as a proxy. [src: phb_granule_ecology]

## Related evidence from other projects

These results are from other projects and other gene sets. They give context for the proxy approach and do not test plant genes.
- Known mobile AMR (antimicrobial resistance) elements blaTEM, tet(C) and ant(2'')-Ia are 0% core, fully accessory/singleton. [src: amr_pangenome_atlas] In contrast, AMR genes in the predominantly environmental Fitness Browser organisms look like well-integrated intrinsic genes, not recent mobile acquisitions. [src: amr_pangenome_atlas]
- Co-occurrence of AMR genes in islands may reflect linkage on one mobile element, not co-selection. [src: amr_strain_variation]
- The HGT evidence table in comprehensive_metal_ecology gives a median NCBI mobile-element fraction of 0.000 in both double-signal (n=13) and control (n=10) KOs (KEGG orthologs) (p = 0.062). [src: comprehensive_metal_ecology] That report treats HGT-mobile resistance genes as decoupled from ecological specialisation. [src: comprehensive_metal_ecology]
- The 5,526 costly+dispensable genes are overwhelmingly associated with mobile genetic elements. [src: costly_dispensable_genes] 12.0% of truly dark genes lie within 2 genes of a mobile element. [src: truly_dark_genes]
- Accessory-enriched defense systems had singleton fractions 1.5–1.8× above the 37.9 % background baseline, which the report calls consistent with active horizontal transfer of defense loci through mobile genetic elements. [src: phage_defense_arsenal]
- Elevated phaC accessory rate in phylogenetically discordant species (60.1% vs 32.3%) is read as pangenome-scale evidence of ongoing transfer. [src: phb_granule_ecology]

## Tensions

- Strong transposase co-occurrence (OR=15.95) [src: plant_microbiome_ecotypes] sits against marker singleton enrichment of 0.78, below the genomic average. [src: plant_microbiome_ecotypes]
- Genus-level mobilome enrichment in plant-associated genera [src: plant_microbiome_ecotypes] sits against genome-level depletion reported in the literature. [src: plant_microbiome_ecotypes] The report's scale-dependent explanation is a hypothesis. [src: plant_microbiome_ecotypes]

## Open Directions

- Ingest or obtain geNomad mobile-element predictions and replace the transposase and MGnify proxies, to resolve the genus-versus-genome discrepancy.
- Reconstruct gene trees for plant markers and compare them with species trees to identify incongruent HGT branches directly.
- Test the shedding hypothesis by comparing mobile-element counts per genome with core fraction within the same plant-associated genera.
- Repeat the mobilome comparison with rhizosphere biome data if it becomes available, to remove the soil-only limit.
