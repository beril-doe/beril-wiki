---
type: "Concept"
description: "Whether gene-fitness-derived traits such as metal tolerance measured in single-organism lab assays predict taxon abundance along field geochemical gradients; stops at this one site and genus-level matching."
sources: ["summaries/amr_fitness_cost__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md"]
---
# Laboratory fitness as a predictor of field abundance

Single-organism laboratory fitness does not yet reliably predict taxon abundance along a field geochemical gradient. The one direct test, at Oak Ridge, found a suggestive but nonsignificant correlation, and the report states that its power was limited. [src: lab_field_ecology] Gene-level concordance tests in other reports are more supportive, but they are a different kind of test (see [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers]]). This page stops at one site and genus-level matching.

## The Oak Ridge test

The [[summaries/lab_field_ecology__REPORT]] report claims the first study to link [[entities/fitness-browser]] (FB) lab fitness data directly to ENIGMA CORAL field community composition across a geochemical gradient. It scored lab metal tolerance as negative mean fitness under stress, so higher means more tolerant. That score correlated with the high-uranium/low-uranium field abundance ratio at Spearman rho=0.503, p=0.095, n=12 genera. Genera with higher lab tolerance tended to be more abundant at contaminated sites, but power was limited by the small number of genera. Only 12 FB genera had enough data. [src: lab_field_ecology]

The [[summaries/bacdive_metal_validation__REPORT]] report cites the same result as rho=0.50, p=0.095, n=11 genera. The two reports give different genus counts (12 and 11) for the same correlation, and I report both. The BacDive report calls its own analysis stronger evidence for the same hypothesis at larger scale (n=10 for heavy metal, n=176 for all contamination, d=+0.43-1.00). It attributes the difference in significance to the power gained from the larger sample. [src: bacdive_metal_validation] That comparison is the report's own reading. The two analyses differ in design, so this page does not treat them as a replication.

## Why lab and field may diverge

The lab_field_ecology report offers three explanations. They are hypotheses, not tested results.
- Field sites vary in pH, redox potential, carbon sources, sulfate, nitrate and many other parameters. A tolerant organism may lack the metabolism a given site requires. [src: lab_field_ecology]
- Field communities involve competition, cross-feeding and syntrophy, while lab fitness measures one organism in isolation. [src: lab_field_ecology]
- 16S amplicons resolve only to genus, but FB organisms are specific strains. A genus such as Pseudomonas contains thousands of species with different ecologies. [src: lab_field_ecology]

The report cites LaSarre et al. (2020), who showed that coculture interactions are "not necessarily predictable a priori" from single-organism fitness. It says this parallels its own result. It also cites Peng et al. (2022), who found that Oak Ridge Rhodanobacter strains acquired heavy metal resistance by horizontal gene transfer. It notes that this parallels its costly_dispensable_genes finding of metal resistance genes enriched in the accessory genome. [src: lab_field_ecology]

## Limits of the test and proposed fixes

- The metal tolerance score is a crude aggregate, and condition-specific scores such as uranium-only would be more informative. [src: lab_field_ecology] The report proposes per-metal fitness scores (uranium-specific, chromium-specific), correlated with the matching metal concentrations at each Oak Ridge site. [src: lab_field_ecology]
- The analysis did not control for pH, dissolved oxygen or carbon sources. [src: lab_field_ecology]
- The report proposes metagenomic data, if available in ENIGMA CORAL genome/assembly tables, to match FB organisms at species or strain level. [src: lab_field_ecology] The ENIGMA SSO report likewise says its functional inferences rest on taxonomy-to-trait mapping and proposes shotgun metagenomics at the same spatial resolution. [src: enigma_sso_asv_ecology]
- [[entities/rhodanobacter]] dominates contaminated Oak Ridge wells but is not in the FB. The report names adding it as a high-impact target. [src: lab_field_ecology]
- In the amr_fitness_cost report, all 25 organisms are lab-adapted strains. Compensatory evolution during lab maintenance may mean natural-population costs are underestimated. [src: amr_fitness_cost]
- Fitness experiments are biased toward laboratory conditions, which may inflate the latent pathway fraction. [src: metabolic_capability_dependency]
- Whether organisms from more variable environments have more core trade-off genes is open. The conservation_fitness_synthesis report proposes connecting lab fitness to AlphaEarth environmental data to address it. [src: conservation_fitness_synthesis]

## Supporting evidence from other designs

The [[summaries/functional_dark_matter__REPORT]] report finds that 29/47 (61.7%) of testable dark gene clusters were concordant with pre-registered condition–environment predictions. Carrier genomes were enriched in the environments predicted by lab fitness. It reports that NMDC metagenomic correlations confirmed 4/4 pre-registered predictions. It also reports that NMDC trait-condition analysis confirmed all 7 pre-registered predictions, for example nitrogen-source carriers with nitrogen_fixation trait scores (ρ=0.60). The report concludes that genes important under stress in the lab tend to come from organisms in stressful environments, which it takes to validate fitness data as a proxy for ecological function. [src: functional_dark_matter] This **supports** the proxy idea at the level of genes and carrier genomes. It does not resolve the genus-level abundance result at Oak Ridge, which tests a different quantity.

The [[summaries/comprehensive_metal_ecology__REPORT]] report claims a cross-genus, phylogenetically controlled relationship between genomic metal-gene investment and global ecological breadth. It contrasts this with prior studies of contaminated sites or strains within species. [src: comprehensive_metal_ecology]

Two caveats bear on phenotype-based proxies. In the [[summaries/bacdive_phenotype_metal_tolerance__REPORT]] report, adding phenotype features to a taxonomy-based model slightly lowered predictive power (delta R² = -0.009). The report reads phenotypes as noisy taxonomy proxies. Its Metal Fitness Atlas scores are genome-based predictions, so its associations are phenotype-to-genome, not phenotype-to-phenotype. [src: bacdive_phenotype_metal_tolerance]

## Open Directions

- Compute per-metal fitness scores and correlate them with the matching metal concentrations at each Oak Ridge site. This would test whether the aggregate score diluted the signal.
- Use metagenomic data to match FB organisms at species or strain level. This would close the genus-resolution gap.
- Add Rhodanobacter to the FB, so the dominant contaminated-well genus can be tested.
- Connect lab fitness to AlphaEarth environmental data to ask whether organisms from more variable environments carry more core trade-off genes.
- Add pH, oxygen and carbon-source covariates to the abundance model, to address the uncontrolled confounders.
