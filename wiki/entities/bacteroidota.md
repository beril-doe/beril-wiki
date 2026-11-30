---
type: "Organism"
description: "Bacterial phylum with the most GH-skewed CAZyme profiles; soil members carry the highest GH counts."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md"]
aliases: ["Bacteroidetes"]
---
# Bacteroidota

Bacteroidota (also called Bacteroidetes) is a bacterial phylum. Soil members carry the highest GH counts of any phylum–biome combination in the cited CAZyme survey. This page draws on three reports, each cited below: a pangenome CAZyme survey [src: cazyme_pangenome_ecology], an ecological gene-flow atlas [src: gene_function_ecological_agora] and an antimicrobial resistance (AMR) atlas. [src: amr_pangenome_atlas] See [[entities/glycoside-hydrolases]] and [[summaries/cazyme_pangenome_ecology__REPORT]].

## Key facts

- Bacteroidota has 1,835 species with AMR and 5,458 total AMR. Mean AMR per species is 3.0, and 50.6% of species have AMR. [src: amr_pangenome_atlas]
- The gene-flow report's Bacteroidota set has 2,581 species, 8.4× the 309 species of Cyanobacteriia. [src: gene_function_ecological_agora]

## CAZymes and soil specialization

Soil Bacteroidota carry a mean of 65.3 GH genes, which is 2.8× the Bacteroidota average across biomes. [src: cazyme_pangenome_ecology]

- This is consistent with their established role as primary polysaccharide degraders. The report says the magnitude of soil enrichment had not been quantified at genome-resolved scale. [src: cazyme_pangenome_ecology]
- The report claims its 65.3 mean GH per genome quantifies this specialization at pan-bacterial scale for the first time. [src: cazyme_pangenome_ecology]
- The report presents its analysis as extending a single-clade, single-biome gut study to a pan-bacterial, multi-biome comparison. [src: cazyme_pangenome_ecology]
- Huang et al. (2023) showed Bacteroidota's successional role in paddy-soil straw decomposition, with the highest proportion of total GHs and the most CAZyme gene clusters. [src: cazyme_pangenome_ecology] Nweze et al. (2024) found them to be the primary agents of complex carbon degradation in arthropod gut microbiomes. [src: cazyme_pangenome_ecology]
- Pudlo et al. (2022) showed wide variation in carbohydrate utilization across 354 gut Bacteroidetes isolates. CAZyme repertoire diversity drove within-species phenotypic diversification. [src: cazyme_pangenome_ecology]

The link to [[concepts/pangenome-openness-and-its-correlates]] is modest. Within Bacteroidota, CAZyme density correlated with pangenome openness across 1,618 species at Spearman ρ = 0.147 (BH-adjusted p = 1.3 × 10^-8, significant). The report reads this weak correlation as suggesting that CAZymes sit in the accessory gene pool of particular lineages, especially [[entities/bacillota-a]] and Bacteroidota. [src: cazyme_pangenome_ecology] See also [[concepts/biome-level-carbohydrate-active-enzyme-repertoire-differentiation]].

## Ecology and phenotype grounding

The report says BacDive phenotype anchors confirm the Bacteroidota saccharolytic profile and the Phase 1B Bacteroidota predictions. [src: gene_function_ecological_agora] See [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures]].

- Bacteroidota (n=2,581) were 36.1% gut/rumen versus 25.8% of the atlas. That is a 1.40× enrichment with Fisher p < 10⁻³⁵. [src: gene_function_ecological_agora]
- The phylum-level sanity check also gave 36.1% gut/rumen. [src: gene_function_ecological_agora]
- The raw p was 3.6×10⁻³⁶, and the enrichment survives Bonferroni correction. [src: gene_function_ecological_agora]
- The NB24 phenotype set had n=577 BacDive species. [src: gene_function_ecological_agora]
  - Gram stain: negative 339, positive 4. [src: gene_function_ecological_agora]
  - Cell shape: rod-shaped 344. [src: gene_function_ecological_agora]
  - Motility: 78% non-motile. [src: gene_function_ecological_agora]
  - Oxygen tolerance: 33.2% anaerobe versus 22.0% atlas-wide, a 1.5× enrichment, despite type-strain culture bias toward aerobes. 48.7% were aerobe. [src: gene_function_ecological_agora]
- Saccharolytic signature: maltose 230+, raffinose 155+, esculin 228+, cellobiose, glucose and lactose utilization. The report calls this the strongest available BacDive anchor for the Phase 1B PUL Innovator-Exchange finding. [src: gene_function_ecological_agora]
- Top enzymes were leucyl-aminopeptidase (415), β-galactosidase (391), α-galactosidase (340), β-glucosidase (339) and β-N-acetylhexosaminidase (299). The report calls this a GH-rich profile consistent with PUL. [src: gene_function_ecological_agora]
- In NB25, Bacteroidota (n_AE=729) were spread across clusters 0/1/3 (~18% each). The report reads this as a wide gut plus marine niche range. [src: gene_function_ecological_agora]

## Gene flow and PUL hypothesis

The Phase 1B pre-registered hypothesis predicted Bacteroidota as Innovator-Exchange on PUL CAZymes at a deep-rank category. It was tested in notebook 07. [src: gene_function_ecological_agora] See [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

- The result is a qualified pass. The deep-rank absolute-zero prediction was falsified, but the Sankoff diagnostic recovers, with atlas d=0.15 in NB08c. [src: gene_function_ecological_agora]
- Across 439,968 Bacteroidota genus × candidate-KO tuples, M26 labels 56.5% (248,581) Open-Innovator, 4.5% (19,663) Broker, 5.4% (23,612) Sink and 33.7% (148,112) Insufficient. [src: gene_function_ecological_agora]
- The report reads the majority Open-Innovator distribution with a Broker/Sink tail as environment-driven flow. [src: gene_function_ecological_agora]
- PUL leaf consistency is 0.41, which the synthesis calls a phylum tendency. [src: gene_function_ecological_agora]

### Mobile element context

Bacteroidota × PUL has 1,023 recent gains and a mean MGE-machinery fraction of 0.00%. Per-cluster MGE machinery is 0%. The report notes literature consensus on Integrative Conjugative Element (ICE)-mediated transfer (Sonnenburg 2010). [src: gene_function_ecological_agora] See [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]].
