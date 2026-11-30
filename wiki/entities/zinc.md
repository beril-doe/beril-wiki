---
type: "Compound"
description: "Metal with highest NaCl fitness correlation in DvH."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md"]
aliases: ["Zn"]
---
# Zinc

Zinc (Zn) is a metal whose fitness profiles in DvH correlate with sodium chloride (NaCl) fitness more strongly than any other metal tested (r=0.715). [src: counter_ion_effects] DvH is described on [[entities/desulfovibrio-vulgaris-hildenborough]].

## Key facts

- Zinc has Fitness Browser metal-experiment coverage in 17 organisms. [src: metal_fitness_atlas]
- In DvH, the whole-genome fitness correlation between zinc and NaCl was r=0.715. This was the top of a hierarchy that ran Zinc > Manganese (0.545) > Copper (0.532) > Cobalt (0.498) > Mercury (0.478) > Nickel (0.446) > Aluminum (0.420) > Molybdenum (0.396) > Uranium (0.350) > Selenium (0.342) > Chromium (0.318) > Tungsten (0.298) > Iron (0.086). [src: counter_ion_effects]

## Overlap with NaCl stress and the chloride question

Zinc is supplied as sulfate with no chloride, yet it overlaps strongly with NaCl stress. This argues against chloride as the cause of metal–NaCl overlap (see [[concepts/counter-ion-confounding-in-metal-fitness-assays]] and [[entities/zinc-sulfate]]). [src: counter_ion_effects]

- Zinc (sulfate) had mean NaCl gene overlap of 44.6% across 12 organisms, with mean maximum Cl⁻ of 0 mM. [src: counter_ion_effects]
- It ranked 4th in NaCl overlap, above 10 of 14 metals. [src: counter_ion_effects]
- It exceeded cobalt at 41.3% (up to 500 mM Cl⁻), copper at 41.0% and nickel at 39.3%. [src: counter_ion_effects]
- The report reads the highest DvH NaCl correlation together with the 4th-highest overlap as support for rejecting chloride confounding. [src: counter_ion_effects]

## Cross-resistance with other metals

Zinc cross-resistance is positive with every partner listed, with 100% sign consistency across organisms. See [[concepts/universal-positivity-and-chemistry-specific-magnitude-of-metal-cross-resistance]]. [src: metal_cross_resistance]

- Fe-Zn: mean Pearson r = 0.61 across 6 organisms. [src: metal_cross_resistance]
- Co-Zn: r = 0.52 across 18 organisms. [src: metal_cross_resistance]
- Ni-Zn: r = 0.51 across 18 organisms. [src: metal_cross_resistance]
- Cu-Zn: r = 0.48 across 16 organisms. [src: metal_cross_resistance]
- Al-Zn: r = 0.44 across 13 organisms. [src: metal_cross_resistance]

The report calls the Fe-Zn value unexpectedly strong. It suggests this likely reflects shared disruption of iron-sulfur cluster proteins, which is an explanation rather than a measured result. [src: metal_cross_resistance]

## Conservation and specificity

Zinc-important genes are enriched in the core genome. The enrichment is reduced, but not removed, by shared-stress correction (see [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]] and [[entities/metal-fitness-atlas]]). [src: metal_fitness_atlas, counter_ion_effects]

- In the atlas, zinc (toxic) has 1,517 important genes, core fraction 0.890, delta +0.151, OR (odds ratio) 2.94 and p-value 2.0e-49. [src: metal_fitness_atlas]
- Zinc's +0.151 delta is the second strongest enrichment, after manganese (+0.198). [src: metal_fitness_atlas]
- After shared-stress correction in the counter-ion report, zinc's core fraction goes from 0.895 to 0.865 against a 0.750 baseline. The delta weakens from +0.145 to +0.115. [src: counter_ion_effects]
- For metal specificity, 843/1,786 zinc metal-important gene records (47.2%) were metal-specific. [src: metal_specificity] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

## Niche breadth in the environment

Bedrock zinc does not explain genus niche breadth in any GeoROC model reported, but zinc-specific gene content in bacterial MAGs (metagenome assembled genomes) does associate with it. See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]]. [src: comprehensive_metal_ecology]

- In the GeoROC J_Zn model without pH control (n = 1,213 genera), metal-gene density had β_metal = −0.0210 (p_metal = 4.5×10⁻⁸). Bedrock Zn had β_bedrock = −0.0034 (p_raw = 0.278, p_BH = 0.333). [src: comprehensive_metal_ecology]
- With pH control (K_Zn, n = 1,213), bedrock Zn had β = −0.0033 (p = 0.289, not significant). pH had β = +0.0114 (p = 4.3×10⁻⁴). [src: comprehensive_metal_ecology]
- In the joint GeoROC M model, bedrock Zn had β = −0.0016 (p = 0.630, not significant). [src: comprehensive_metal_ecology]
- In the global MGnify MAG analysis of bacteria, the Zn-specific set (67 KEGG orthologs) had β = −0.023 (Benjamini-Hochberg false discovery rate, BH-FDR, p = 1.1×10⁻⁶). [src: comprehensive_metal_ecology]

See also [[entities/fitness-browser]], [[summaries/counter_ion_effects__REPORT]] and [[summaries/metal_cross_resistance__REPORT]].
