---
type: "Method"
description: "Nonparametric two-group rank test, with or without Benjamini-Hochberg correction, used to compare scores or pathway completeness between groups; stops at multi-group tests such as Kruskal-Wallis."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
aliases: ["Benjamini-Hochberg FDR", "Mann-Whitney", "Mann-Whitney U", "Mann-Whitney U test with Benjamini-Hochberg correction"]
---
# Mann-Whitney U test

The Mann-Whitney U test is used in these reports to compare two groups, for example essential versus dispensable gene expression. [src: adp1_triple_essentiality] Some uses are small-sample or uncorrected, and the sections note this. [src: enigma_carbon_census_1]

## Key facts

- ADP1 refined study: the test was used as a non-parametric comparison of expression between essential and dispensable genes. [src: adp1_triple_essentiality]
- Clay subsurface report: a two-sided test for self-sufficiency, with [[entities/cohen-s-d-effect-size|Cohen's d]] for effect size. [src: clay_confined_subsurface]
- BacDive metal validation: a notebook runs Mann-Whitney tests, power analysis and phylum-stratified analysis. [src: bacdive_metal_validation]

## Uses and results

### Gene expression and essentiality

In Acinetobacter baylyi ADP1 minimal-media proteomics (N=2,288 genes), essential genes had 2.70 log2 units, or 6.5-fold, higher expression than dispensable genes (Mann-Whitney U test p = 9.91×10⁻⁵⁹). [src: adp1_triple_essentiality] See [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]].

### Antimicrobial resistance (AMR)

Clinical-dominated species have 4.4× more AMR clusters (mean 72.9 vs 16.4, MWU p = 2×10⁻¹⁸). They also have a higher percentage of accessory AMR (MWU p=0.004). Of 15 pairwise environment comparisons of species AMR diversity, 13 are significant after FDR (false discovery rate) correction. The largest effect is clinical versus aquatic (rank-biserial r = −0.49). [src: amr_environmental_resistome] See [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance]].

### Metal tolerance in BacDive

BacDive heavy metal contamination isolates have metal tolerance scores a full standard deviation above the environmental baseline (Cohen's d = +1.00, Mann-Whitney p=0.006, n=10). The metal utilization comparison is a null result limited by power: with 8 positive and 16 negative results it is underpowered (Mann-Whitney p=0.14, d=-0.57). [src: bacdive_metal_validation] See [[concepts/isolation-environment-validation-of-genome-predicted-metal-tolerance]].

### Pseudomonas carbon pathways

Comparing 7 Pseudomonas s.s. species with 189 Pseudomonas_E species (each with >=5 genomes), Mann-Whitney tests with Benjamini-Hochberg FDR correction found 43 of 62 pathways significantly different (q < 0.05). Nineteen pathways showed no significant difference between subgenera. Rhamnose pathway completeness was higher in P. aeruginosa (66.8%) than in the P. fluorescens group (41.3%), and fucose was 66.8% versus 45.1%. Neither difference was significant after FDR correction. [src: pseudomonas_carbon_ecology] See [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism]].

### Small-sample, uncorrected use in the ENIGMA carbon census

With only n=9 callable compounds, the physicochemical comparison is directional, not inferential. It reports Mann–Whitney directions and uncorrected p values. Callable compounds have median Complexity 133 versus 207 for dark compounds (p=0.034). Median MolecularWeight is 152 versus 179 (p=0.066). Median HeavyAtomCount is 11 versus 13 (p=0.057). The report says to read these as descriptive, not as calibrated significance. [src: enigma_carbon_census_1] See [[concepts/annotation-coverage-bias-in-chemical-class-callability]].

### Other uses

- Pangenome gene copy number: the refined bacterial pilot gave a pooled ratio of 3.3× and a Mann-Whitney test on cluster CVs of p = 1.6 × 10⁻⁷. It passed all 4 pre-registered gates. [src: gene_copy_number_variation]
- Harvard Forest warming: heated mineral samples had a mean ChEBI count of 155 ± 4 (heated-versus-control MW p=0.012). [src: harvard_forest_warming] Heated organic samples had 160 ± 13 (p=0.209, same direction), which is not significant. [src: harvard_forest_warming] See [[concepts/soil-metabolite-richness-under-warming-and-substrate-depletion]].
- NMDC community metabolic ecology: Soil versus Freshwater PC1 (principal component 1) separation had U = 3,674, p < 0.0001, with median PC1 Soil = +3.86 and Freshwater = −6.28. [src: nmdc_community_metabolic_ecology] See [[concepts/ecosystem-differentiation-of-community-metabolic-potential]].
