---
type: "Compound"
description: "Metal tested as CuCl2 and CuSO4 across organisms."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
aliases: ["Cu"]
---
# Copper

Copper (Cu) is a metal tested as CuCl₂ and CuSO₄ across organisms. It has fitness data in 23 Fitness Browser organisms. [src: metal_fitness_atlas]

## Key facts

- Copper has Fitness Browser metal-experiment coverage in 23 organisms. [src: metal_fitness_atlas] See [[entities/fitness-browser]].
- In the Pan-Bacterial Metal Fitness Atlas, copper (toxic) has 2,139 important genes, core fraction 0.867, delta +0.090, OR (odds ratio) 1.91 and p-value 3.8e-27. [src: metal_fitness_atlas] See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].
- 1,346 of 2,594 copper-important gene records (51.9%) are metal-specific. [src: metal_specificity] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

## Counter-ion and salt effects

The copper salt comparison is confounded by growth conditions, so chloride effects are not cleanly separated. [src: counter_ion_effects] See [[concepts/counter-ion-confounding-in-metal-fitness-assays]] and [[summaries/counter_ion_effects__REPORT]].

- The report cites Danilova et al. (2020) for 2.5-fold CuSO₄–CuCl₂ toxicity differences at 0.5 M, a range where osmotic effects dominate. [src: counter_ion_effects]
- [[entities/pseudomonas-stutzeri-rch2]] (psRCH2) is the only organism tested with copper as both CuCl₂ (anaerobic, 3 replicates) and CuSO₄ (aerobic, 3 replicates). [src: counter_ion_effects]
- Its cross-salt copper fitness correlation is r=0.439. Within-replicate correlations are higher: r=0.720 for CuCl₂ and r=0.859 for CuSO₄. [src: counter_ion_effects]
- This comparison is severely confounded by aerobic versus anaerobic growth, because hundreds of genes differ between those conditions independent of copper. [src: counter_ion_effects]
- Aerobic CuSO₄ without Cl⁻ correlated more strongly with NaCl (sodium chloride) (r=0.450) than anaerobic CuCl₂ did (r=0.212). [src: counter_ion_effects] The report reads this as arguing against chloride as the primary confound and as suggesting shared aerobic stress mechanisms. [src: counter_ion_effects]
- In DvH ([[entities/desulfovibrio-vulgaris-hildenborough]]), the whole-genome fitness correlation between copper and NaCl was r=0.532. [src: counter_ion_effects] See [[concepts/shared-metal-and-osmotic-stress-fitness-determinants]].
- In the per-metal NaCl-overlap analysis, copper (chloride) had mean overlap 41.0% across 16 organisms, with mean maximum Cl⁻ of 2 mM. [src: counter_ion_effects]

## Cross-resistance with other metals

Copper's fitness profiles correlate positively with those of each of the five metals shown below in the consensus matrix. [src: metal_cross_resistance] The values are mean Pearson r. See [[concepts/universal-positivity-and-chemistry-specific-magnitude-of-metal-cross-resistance]] and [[summaries/metal_cross_resistance__REPORT]].

| Pair | Mean r | Organisms | Sign consistency |
|---|---|---|---|
| Cu-Zn ([[entities/zinc]]) | 0.48 | 16 | 100% [src: metal_cross_resistance] |
| Cu-Fe ([[entities/iron]]) | 0.45 | 7 | 100% [src: metal_cross_resistance] |
| Co-Cu ([[entities/cobalt]]) | 0.43 | 24 | 96% [src: metal_cross_resistance] |
| Cu-Ni ([[entities/nickel]]) | 0.43 | 24 | 96% [src: metal_cross_resistance] |
| Al-Cu ([[entities/aluminum]]) | 0.34 | 17 | 94% [src: metal_cross_resistance] |

## Environmental associations

Bedrock copper is not significantly associated with genus niche breadth in the three GeoROC models cited here (J_Cu, K_Cu and the joint M model). [src: comprehensive_metal_ecology] See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]].

- In the GeoROC J_Cu model without pH control (n = 1,212 genera), metal-gene density has β_metal = −0.0208 (p_metal = 6.6×10⁻⁸). Bedrock Cu has β_bedrock = −0.0036 (p_raw = 0.235, p_BH = 0.333). [src: comprehensive_metal_ecology]
- With pH control (K_Cu, n = 1,212), bedrock Cu has β = −0.0024 (p = 0.437, NS, not significant). pH has β = +0.0110 (p = 7.9×10⁻⁴). [src: comprehensive_metal_ecology]
- In the joint GeoROC M model, bedrock Cu has β = −0.0011 (p = 0.736, NS). [src: comprehensive_metal_ecology]
- In the bacterial global MGnify MAG (metagenome assembled genomes) analysis, the Cu-specific set of 71 KOs (KEGG orthologs) has a significant negative association (β = −0.019, BH-FDR p = 7.7×10⁻⁵). [src: comprehensive_metal_ecology]

## Soil functional genomics

The copper-specific soil analysis found 116 COGs (clusters of orthologous groups) at FDR (false discovery rate) < 0.05, using 7,566 samples with nearby KBase genomes at 10 km. Top positive associations include cell division and nucleotide transport (BQ, FQ, FK, CF). Top negative associations include energy production (DI, CE), which suggests energetic trade-offs under copper stress. The report calls this direction, with membrane transport enrichment, consistent with known copper toxicity mechanisms in bacteria. [src: soil_metal_functional_genomics] See [[summaries/soil_metal_functional_genomics__REPORT]] and [[concepts/spatial-matching-of-environmental-samples-to-genomes]].

Caveats:
- The 10 km matching criterion means many nearby genomes may not be co-located with the copper measurements. [src: soil_metal_functional_genomics]
- The report says sensitivity analyses at 5 km and 20 km are needed before COG-copper associations can be attributed to the measured sites. [src: soil_metal_functional_genomics] That rerun is still pending. [src: soil_metal_functional_genomics]
