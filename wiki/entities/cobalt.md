---
type: "Compound"
description: "Divalent metal forming the strongest cross-resistance pair with nickel."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md"]
aliases: ["Co"]
---
# Cobalt

Cobalt (Co) is a divalent metal that forms the strongest cross-resistance pair with nickel in Fitness Browser (FB) data. [src: metal_cross_resistance] Cobalt also appears in niche-breadth models of bedrock chemistry [src: comprehensive_metal_ecology], in counter-ion analyses [src: counter_ion_effects], and in the Pan-Bacterial Metal Fitness Atlas. [src: metal_fitness_atlas] Co-Ni is the strongest pair, and Co-Ni, Co-Zn and Co-Fe each show 100% sign consistency. [src: metal_cross_resistance] The ecological evidence is modest and depends on the model. [src: comprehensive_metal_ecology]

## Key facts

- Cobalt has FB metal-experiment coverage in 27 organisms. [src: metal_fitness_atlas]
- Aluminum, cobalt and nickel are the three United States Geological Survey (USGS) critical minerals with broad FB coverage. [src: metal_fitness_atlas]
- In the atlas conservation analysis, toxic cobalt has 1,859 important genes, core fraction 0.859, delta +0.072, odds ratio (OR) 1.67 and p-value 8.1e-16. [src: metal_fitness_atlas] See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].
- For cobalt, 1,167/2,324 metal-important gene records are metal-specific (50.2%). [src: metal_specificity] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

## Cross-resistance

Cobalt-nickel is the strongest cross-resistance pair. Cobalt-aluminum is among the weakest. [src: metal_cross_resistance] See [[concepts/universal-positivity-and-chemistry-specific-magnitude-of-metal-cross-resistance]].

| Pair | Mean Pearson r | Organisms | Sign consistency |
|---|---|---|---|
| Co-Ni | 0.56 | 28 | 100% [src: metal_cross_resistance] |
| Co-Zn | 0.52 | 18 | 100% [src: metal_cross_resistance] |
| Co-Fe | 0.45 | 7 | 100% [src: metal_cross_resistance] |
| Co-Cu | 0.43 | 24 | 96% [src: metal_cross_resistance] |
| Al-Co | 0.30 | 20 | 95% [src: metal_cross_resistance] |

- The Co-Ni median r was about 0.58 across 28 organisms spanning Proteobacteria, Bacteroidetes, Firmicutes and Actinobacteria. [src: metal_cross_resistance]
- The report says this validates the classic divalent cation pair at gene resolution across diverse phyla. [src: metal_cross_resistance] See [[entities/nickel]].
- Al-Co and Al-Ni were the weakest pairs, with median r about 0.30. The report ties this to aluminum's distinct toxicity mechanism. [src: metal_cross_resistance] See [[entities/aluminum]].

## Counter-ion effects

Cobalt chloride is a test case for chloride confounding. [src: counter_ion_effects] See [[concepts/counter-ion-confounding-in-metal-fitness-assays]].

- Cobalt chloride delivers up to 500 mM Cl⁻. Its overlap with NaCl (sodium chloride) genes is 41.3%, lower than zinc sulfate's. [src: counter_ion_effects] See [[entities/zinc-sulfate]].
- Across 18 organisms, mean overlap was 41.3% and mean maximum Cl⁻ was 28 mM. [src: counter_ion_effects]
- In Desulfovibrio vulgaris Hildenborough (DvH), the whole-genome fitness correlation between cobalt and NaCl was r=0.498. [src: counter_ion_effects] See [[entities/desulfovibrio-vulgaris-hildenborough]].
- For cobalt-important genes, the original and corrected core fractions are both 0.866, against a baseline of 0.790. The delta of +0.076 is unchanged. [src: counter_ion_effects]
- The report proposes comparing CoCl₂ 0.1 mM with CoSO₄ 0.1 mM in DvH. Cobalt has the highest Cl⁻ load in the current data, and the sulfate form would confirm the mechanism. [src: counter_ion_effects]

## Environmental niche breadth

Cobalt is a secondary contributor to the geological niche-breadth signal. The signal is attenuated by pH control and not significant in the joint model. [src: comprehensive_metal_ecology] See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]].

- Without pH control (GeoROC model J_Co, n = 1,214 genera), bedrock Co has β = +0.0091, p_raw = 2.8×10⁻³ and p_BH = 8.4×10⁻³. Metal-gene density has β = −0.0215, p = 1.9×10⁻⁸. [src: comprehensive_metal_ecology]
- With pH control (K_Co), bedrock Co has β = +0.0072, p = 0.020. pH has β = +0.0100, p = 2.3×10⁻³. [src: comprehensive_metal_ecology]
- In the joint model M, bedrock Co has β = +0.0046, p = 0.171, which is not significant. [src: comprehensive_metal_ecology]
- The report notes that Co is enriched in mafic rocks and komatiites. [src: comprehensive_metal_ecology]
- The Q4 mechanism analysis names Co, with Cr, as a driver of the GeoROC composite association (BH p=0.0084). [src: comprehensive_metal_ecology]
- Soil moisture correlates negatively with bedrock cobalt (r = −0.140, p = 9.3×10⁻⁷). [src: comprehensive_metal_ecology]
- Adding soil moisture (N_Co, n = 1,213 genera) leaves bedrock Co at β = +0.0072, p = 0.021. pH has β = +0.0120, p = 5.2×10⁻³. Moisture is not significant (β = +0.003, p = 0.50). [src: comprehensive_metal_ecology]
- In the global MGnify metagenome-assembled genome (MAG) niche-breadth analysis, the Co-specific set of 101 KEGG orthologs (KOs) has a negative association (β = −0.022, BH-FDR p = 3.9×10⁻⁶). [src: comprehensive_metal_ecology]

See also [[summaries/comprehensive_metal_ecology__REPORT]], [[summaries/metal_cross_resistance__REPORT]] and [[summaries/counter_ion_effects__REPORT]].
