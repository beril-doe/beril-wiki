---
type: "Concept"
description: "Whether habitat type (Soil vs Freshwater) structures community-weighted pathway completeness, and which pathway classes drive the separation; stops at genome-predicted potential."
sources: ["summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Ecosystem differentiation of community metabolic potential

Soil and Freshwater communities differ in genome-predicted metabolic potential. The report suggests that carbon-utilization pathways, not amino acid pathways, are the main axis of that difference. [src: discoveries, nmdc_community_metabolic_ecology] In the National Microbiome Data Collaborative (NMDC) cohort, community-weighted GapMind pathway completeness separates the two habitats almost completely. [src: nmdc_community_metabolic_ecology, discoveries] The evidence comes mainly from one analysis, nmdc_community_metabolic_ecology, which the central discoveries digest restates. The result describes predicted potential only, not measured activity or dependency. [src: pathway_capability_dependency] See [[entities/nmdc-integrated-collections]], [[entities/gapmind]] and [[entities/principal-component-analysis]].

## Soil versus Freshwater separation in NMDC

A principal component analysis (PCA) of a 220-sample × 80-pathway completeness matrix separates the two habitats on its first axis. [src: nmdc_community_metabolic_ecology, discoveries] PC1 explained 49.4% of variance and PC2 16.6%. The first five components explained 83.0%. The cohort had 126 Soil samples, 33 Freshwater samples and 61 with unrecorded ecosystem type. [src: nmdc_community_metabolic_ecology]

Soil and Freshwater occupied nearly non-overlapping regions of PC space. Kruskal-Wallis across the three ecosystem types gave H = 52.98 on PC1 and H = 123.74 on PC2, both p < 0.0001. [src: nmdc_community_metabolic_ecology] The pairwise PC1 contrast gave Mann-Whitney U = 3,674, p < 0.0001, with median PC1 of +3.86 in Soil and −6.28 in Freshwater. [src: nmdc_community_metabolic_ecology, discoveries] See [[entities/mann-whitney-u-test]].

The report reads this as consistent with the hypothesis that aquatic versus terrestrial physicochemistry selects different community metabolic configurations, not just different taxa. It also says the result extends metabolome ecology to genome-predicted potential, because what resident taxa are capable of making clusters strongly by ecosystem. [src: nmdc_community_metabolic_ecology] Both statements are interpretation.

## Which pathways drive the separation

Carbon-utilization pathways, not amino acid pathways, dominate PC1. [src: discoveries, nmdc_community_metabolic_ecology] The top positive PC1 loadings, in the Soil direction, were glucuronate (0.146), fumarate (0.144), succinate (0.143), lysine (0.140) and cellobiose (0.139). The report reads the near-uniform positive loadings as broadly higher carbon substrate completeness in Soil than in Freshwater. It suggests carbon substrate availability is the primary axis of community metabolic type. It puts amino acid biosynthesis second, at PC2. [src: nmdc_community_metabolic_ecology]

Amino acid pathways load more strongly on PC2, which separates communities within the Soil cluster. [src: discoveries, nmdc_community_metabolic_ecology]

Amino acid pathways still differ by habitat. Kruskal-Wallis tests with Benjamini-Hochberg false discovery rate (BH-FDR) correction found 17 of 18 pathways differing across ecosystem types (q < 0.05). [src: nmdc_community_metabolic_ecology, discoveries] The strongest were glycine (H = 92.98, q = 1.2×10⁻¹⁹), asparagine (H = 66.19, q = 3.8×10⁻¹⁴) and cysteine (H = 62.66, q = 1.5×10⁻¹³). Tyrosine was the only exception (q = 0.71). [src: nmdc_community_metabolic_ecology] The report describes the primary driver as carbon substrate availability, not biosynthesis capacity. [src: discoveries] It suggests freshwater taxa may face different selective pressures on retaining amino acid biosynthesis. [src: nmdc_community_metabolic_ecology] See [[entities/kruskal-wallis-test-with-eta-squared-effect-size]] and [[entities/tyrosine-biosynthesis]].

## Corroboration from other datasets

Other datasets also show habitat structure, but they measure different things and are not direct replicates. [src: neon_mag_functional_discovery, pseudomonas_carbon_ecology, cazyme_pangenome_ecology]

- NEON functional gene content partitions by habitat (PERMANOVA pseudo-F = 137, p = 0.001; soil n=1,800, benthic n=618, water n=88). [src: neon_mag_functional_discovery] Benthic habitat had 23 KEGG modules enriched at BH-FDR < 0.05. [src: neon_mag_functional_discovery] See [[concepts/habitat-and-soil-chemistry-structuring-of-metagenomic-functional-gene-content]].
- Pseudomonas environment classification used 62 GapMind pathways, a resolution the report calls coarse. [src: pseudomonas_carbon_ecology] Random Forest balanced accuracy was 0.408 ± 0.169, above the 0.250 chance baseline (n = 51; soil 13, freshwater 13, plant_surface 19, rhizosphere 6). [src: pseudomonas_carbon_ecology] The report attributes the moderate accuracy to small classes, overlapping environments such as soil and rhizosphere, and coarse pathway resolution. [src: pseudomonas_carbon_ecology] See [[concepts/carbon-pathway-profiles-as-predictors-of-environment-and-lifestyle]].
- A cited study found environment-specific differences between freshwater and soil CAZyme (carbohydrate-active enzyme) metagenomes in the Caatinga biome. [src: cazyme_pangenome_ecology]

## Caveats

- The soil-versus-freshwater abundance contrast in a related report is labelled exploratory. [src: enigma_carbon_census_1]
- The 61 samples with "Unknown" ecosystem likely mix soil subtypes or sediments. The report proposes resolving them through NMDC ENVO (Environment Ontology) annotations or study metadata. It expects this could improve power for its second hypothesis (H2) and reveal finer niche structure. [src: nmdc_community_metabolic_ecology]
- After excluding Unknown or missing metadata, NMDC ecosystem_type reduces to Soil, Freshwater and Roots. A test on it is therefore identical to the matrix test and is not independent confirmation. [src: euk_in_prok_correlates]
- Carbon substrate range is the dominant axis and can confound amino acid pathway analyses. The report recommends PC1-residualized or ecosystem-stratified Black Queen Hypothesis tests. [src: discoveries]
- In a separate report, GapMind trp and tyr completeness scores were proxies for overall metabolic pathway completeness, so isolating specific biochemical coupling would need control for genome size or total pathway count. [src: pgp_pangenome_ecology] A complete encoded pathway does not imply dependency on it. [src: pathway_capability_dependency] Another report concludes completeness is near-universal rather than strictly universal. [src: essential_metabolome]

## Open Directions

- Resolve the 61 Unknown NMDC samples with ENVO annotations or study metadata. Then test whether the Soil/Freshwater PC1 separation holds with finer habitat classes.
- Rerun amino acid pathway tests after PC1 residualization or within ecosystem strata. This would show whether the 17/18 differentiation survives control for the carbon axis.
- Repeat the PCA with genome size or total pathway count as a covariate. This would test whether GapMind completeness differences reflect overall completeness rather than specific pathways.
- Compare the NMDC PC1 loadings with NEON habitat-enriched modules. This would test whether the two datasets share the same carbon-driven axis.
