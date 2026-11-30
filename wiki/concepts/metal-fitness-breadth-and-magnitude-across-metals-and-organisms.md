---
type: "Concept"
description: "How many experiments, organisms and genes show metal fitness effects in the Fitness Browser, and differences between essential and toxic metals and between organisms."
sources: ["summaries/counter_ion_effects__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md"]
---
# Metal-fitness breadth and magnitude across metals and organisms

This page covers how many experiments, organisms and genes show metal fitness effects in the Fitness Browser (FB), and how essential and toxic metals and different organisms compare. Metal coverage is uneven across metals, and iron and essential-metal limitation give higher important-gene fractions than toxic metals. [src: metal_fitness_atlas] The evidence is descriptive counts from the metal_fitness_atlas report and three companion reports. See [[entities/metal-fitness-atlas]] and [[entities/fitness-browser]].

## How much metal data exists

The Fitness Browser contains 559 metal-related experiments, 8.2% of 6,804 total experiments, covering 16 metals. The Pan-Bacterial Metal Fitness Atlas reports 383,349 gene × metal fitness records across 24 organisms and 14 metals. It has metal data for 31 organisms, of which 24 have fitness matrices. [src: metal_fitness_atlas]

The metal_cross_resistance report classified 452 metal experiments across 37 organisms and 14 metals (Al, Cd, Co, Cr, Cu, Fe, Hg, Mn, Mo, Ni, Se, U, W, Zn). It extracted 119,561 genes with metal fitness data for 28 organisms with at least 3 metals. Thirty organisms were extracted, and 2 were excluded for having fewer than 3 metals. It analyzed 317 organism-pair observations across 85 unique metal pairs. [src: metal_cross_resistance] These figures come from different reports and selections, so this page states each on its own and does not compare them.

## Breadth across metals

Coverage varies widely by metal. Six metals have cross-species coverage in at least 3 organisms: cobalt (27 organisms), nickel (26), copper (23), aluminum (22), zinc (17) and iron (3). See [[entities/cobalt]], [[entities/nickel]], [[entities/copper]], [[entities/aluminum]], [[entities/zinc]] and [[entities/iron]]. Aluminum, cobalt and nickel are the three USGS (United States Geological Survey) critical minerals with broad FB coverage. [src: metal_fitness_atlas]

Uranium, chromium, mercury, cadmium, selenium and manganese were tested in only 1-2 organisms. Cross-species patterns for these rare metals therefore reflect DvH and psRCH2 biology. Six metals on the USGS critical minerals list are tested in only 1-2 organisms. The report proposes expanding coverage to 5+ organisms each to enable cross-species conservation analysis. [src: metal_fitness_atlas] See [[concepts/metal-coverage-gaps-and-proposed-validation-experiments]].

## Breadth across organisms

DvH is the most metal-profiled organism, with 149 experiments across 13 metals. See [[entities/desulfovibrio-vulgaris-hildenborough]]. Pseudomonas putida KT2440 has FB fitness matrices but zero metal experiments. It is the only FB organism with no metal data. [src: metal_fitness_atlas] See [[entities/pseudomonas-putida]].

## Magnitude: essential versus toxic metals

Iron and essential-metal limitation give the highest fractions of important genes, 12.3% for Fe and 11.2% for Mo/W. Toxic metals cluster around 2.7-4.4%. Overall, 3.3% of gene × metal records (12,838 / 383,349) show significant fitness defects (fit < -1, |t| > 4). The strict category comprises 5,667 metal-important genes (1.5%). [src: metal_fitness_atlas]

Organisms differ strongly in magnitude. DvH has 1,366 metal-important genes, 49.8% of its genome across 13 metals. The cyanobacterium Synechococcus elongatus (SynE) is notably metal-sensitive, with 33.6% of genes important across just 2 metals. [src: metal_fitness_atlas] See [[entities/synechococcus-elongatus]].

## How much of the signal is metal-specific

Across 24 organisms with fitness matrix data, 4,177 (54.9%) of 7,609 metal-important gene records are metal-specific. These show significant metal-stress fitness defects but a <5% sick rate across 5,945 non-metal experiments. The metal_specificity report attributes the lower specificity of novel candidates to their composition. Many were identified in deeply profiled organisms (DvH, Btheta, psRCH2), where the high experiment count gives more chances to detect pleiotropic effects and classify genes as general sick. [src: metal_specificity] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

The counter_ion_effects report separately interprets the overlap between metal and NaCl (sodium chloride) genes. The overlap exists for every metal tested, from 9.2% for molybdenum to 57.6% for manganese. The report concludes that a large fraction of the "metal fitness" signal reflects general cellular vulnerability shared between metal and osmotic/ionic stress. [src: counter_ion_effects] See [[concepts/shared-metal-and-osmotic-stress-fitness-determinants]].

The counter_ion_effects report also notes that metal_fitness_atlas found genes important only for metals, not other stresses, to be less core. It suggests that its own gene classification could refine that analysis. [src: counter_ion_effects]

## Open Directions

- Test uranium, chromium, mercury, cadmium, selenium and manganese in at least 5 organisms each. This would show whether the DvH and psRCH2 patterns for rare metals generalize.
- Run metal experiments on Pseudomonas putida KT2440, the only FB organism with none.
- Recompute the 12.3% (Fe) and 11.2% (Mo/W) versus 2.7-4.4% (toxic metals) comparison after removing genes that also show NaCl fitness defects. This would separate metal-specific magnitude from shared osmotic vulnerability.
- Normalize important-gene fractions by experiment count per organism. This would test whether the high values for DvH and SynE reflect biology or profiling depth.
- Apply the counter_ion_effects gene classification to the atlas's metal-only genes. This would test the report's suggestion that it refines the finding that these genes are less core.
