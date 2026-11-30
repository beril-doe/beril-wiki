---
type: "Compound"
description: "Divalent metal whose toxicity cross-correlates strongly with cobalt and zinc at gene level."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md"]
aliases: ["Ni"]
---
# Nickel

Nickel (Ni) is a divalent metal. Its gene-level fitness profiles correlate most strongly with cobalt, and also with zinc. [src: metal_cross_resistance]

## Key facts

- Fitness Browser metal experiments cover nickel in 26 organisms. [src: metal_fitness_atlas]
- Nickel is categorized as toxic. It has 1,760 important genes, with core fraction 0.877, delta +0.088, OR (odds ratio) 1.93 and p-value 3.0e-22. [src: metal_fitness_atlas] See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].
- Of 2,271 nickel metal-important gene records, 993 (43.7%) are metal-specific. [src: metal_specificity] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

## Cross-resistance with other metals

Co-Ni is the strongest pair, with median r ≈ 0.58 across 28 organisms from Proteobacteria, Bacteroidetes, Firmicutes and Actinobacteria. The consensus matrix gives mean Pearson r = 0.56 across 28 organisms with 100% sign consistency. The report describes this as validating the classic divalent cation cross-resistance pair at gene resolution across diverse phyla. [src: metal_cross_resistance] See [[entities/cobalt]].

The other consensus pairs for nickel are listed below.

- Ni-Zn: mean Pearson r = 0.51 across 18 organisms, 100% sign consistency. [src: metal_cross_resistance] See [[entities/zinc]].
- Cu-Ni: mean Pearson r = 0.43 across 24 organisms, 96% sign consistency. [src: metal_cross_resistance] See [[entities/copper]].
- Fe-Ni: mean Pearson r = 0.38 across 7 organisms, 100% sign consistency. [src: metal_cross_resistance] See [[entities/iron]].
- Al-Ni: mean Pearson r = 0.34 across 20 organisms, 95% sign consistency. [src: metal_cross_resistance] See [[entities/aluminum]].

See also [[concepts/universal-positivity-and-chemistry-specific-magnitude-of-metal-cross-resistance]].

## Overlap with chloride and NaCl stress

In Desulfovibrio vulgaris Hildenborough (DvH), the whole-genome fitness correlation between nickel and NaCl (sodium chloride) was r=0.446. DvH is the most extensively profiled organism, with 13 metals and 6 NaCl experiments. [src: counter_ion_effects] See [[entities/desulfovibrio-vulgaris-hildenborough]].

Across 17 organisms, nickel (as chloride) had a mean NaCl overlap of 39.3%, with mean maximum Cl⁻ of 2 mM. [src: counter_ion_effects]

For nickel-important genes, the core fraction changed from 0.882 to 0.892 against a baseline of 0.794. The delta strengthened from +0.088 to +0.098. [src: counter_ion_effects] See [[concepts/counter-ion-confounding-in-metal-fitness-assays]].

## Ecology and niche breadth

Bedrock nickel does not explain genus niche breadth on its own. In the GeoROC J_Ni model without pH control (n = 1,220 genera), metal-gene density has β_metal = −0.0206 (p_metal = 8.2×10⁻⁸). Bedrock Ni has β_bedrock = +0.0015 (p_raw = 0.614, p_BH = 0.614). [src: comprehensive_metal_ecology]

With pH control (K_Ni, n = 1,220 genera), bedrock Ni stays non-significant (β = +0.0017, p = 0.557). pH is significant (β = +0.0117, p = 2.7×10⁻⁴). [src: comprehensive_metal_ecology] See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]].

In the joint GeoROC M model, bedrock Ni reverses sign (β = −0.0164, p = 5.5×10⁻⁵), described as a suppressor relative to Cr. The report reads this as a partial-regression effect consistent with Cr and Ni sharing a mafic rock association. It advises cautious interpretation because the result is exploratory. [src: comprehensive_metal_ecology]

In the global MGnify MAG (metagenome assembled genomes) niche-breadth analysis, the Ni-specific set of 84 KOs (KEGG orthologs) has a significant negative association (β = −0.025, BH-FDR (Benjamini-Hochberg false discovery rate) p = 1.9×10⁻⁷). [src: comprehensive_metal_ecology]

In NB29, an XGBoost model predicts the community weighted mean (CWM) from environment. Under spatial block cross-validation, log_Ni_ppm is the top predictor. The same summary reports poor spatial generalisation. [src: comprehensive_metal_ecology] See [[entities/xgboost-with-phylogenetic-blocked-cross-validation]].

## Open Directions

- Test whether the Ni suppressor effect persists in models that control for other mafic-associated metals, not only Cr.
- Repeat the Ni-NaCl overlap analysis in organisms beyond DvH. That would show whether the correlation of 0.446 reflects chloride rather than nickel itself.
