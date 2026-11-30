---
type: "Concept"
description: "Whether co-occurring plant-associated genera in soil and rhizosphere communities are metabolically complementary or redundant, including effect-size formula error, aggregation choices and pathway resolution."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Functional redundancy versus complementarity among co-occurring genera

Co-occurring plant-associated genera in soil and rhizosphere communities look functionally redundant rather than complementary, but the effect is small. The headline effect size from the first analysis (Cohen's d = -7.54) was largely a formula error: the mean difference was divided by the SD of permutation means rather than the raw pair-level SD. After correction the effect is about |d| ≈ 0.4 in the same direction. [src: plant_microbiome_ecotypes] The evidence comes mostly from one project, plant_microbiome_ecotypes, at a resolution of 80 GapMind pathways, which the report warns may be too coarse. [src: discoveries, plant_microbiome_ecotypes]

## The original result and its correction

The early digest reported redundancy with permutation p=1.0 and Cohen's d=-7.54. It concluded that environmental filtering dominates niche partitioning, so plant compartments select a common functional toolkit rather than complementary specialists. [src: discoveries] The original report read d = -7.54 as strong redundancy. It also proposed environmental filtering for the same functions as the likely dominant assembly mechanism. [src: plant_microbiome_ecotypes]

The project's later review found that value implausibly large. The original analysis (NB06) divided the mean difference by the SD (standard deviation) of permutation means. That SD shrinks toward zero by the central limit theorem. The consistent version (NB14) divides by the raw pair-level SD, which is much larger. An earlier statement attributed the inflation to max-aggregated species-to-genus scores. The later review assigns most of it to the formula. [src: plant_microbiome_ecotypes]

Recomputing the max-aggregated complementarity with the consistent formula gave d ≈ -0.43. Prevalence-weighted aggregation then gave d = -0.39. The report attributes the apparent 20× reduction to about 90% formula change and about 10% aggregation change. [src: plant_microbiome_ecotypes]

Max-aggregation means binary pathway presence or absence per genus. Prevalence-weighting uses the fraction of species with the pathway. Switching between them reduced |d| from ≈0.43 to 0.39, a ≈10% effect. The direction held under both methods. [src: plant_microbiome_ecotypes]

## What the corrected result supports

Co-occurring genus pairs are slightly less complementary than random pairs (permutation p < 0.001). In NMDC soil communities the effect is Cohen's d ≈ -0.4, which supports redundancy at a small effect size. In the 1,048 co-occurring pairs, mean complementarity was 10.72. A richness-preserving permutation null gave 12.74±0.27 over 1,000 iterations. The report keeps H3 (that co-occurring genera are complementary) as not supported, because the conclusion is robust to aggregation choice. It says the corrected result agrees with Louca et al. (2018), who argued that functional redundancy is an emergent property of microbial systems. The small size now lies in the range typical of comparable analyses. The report also calls the result consistent with Puente-Sanchez et al. (2024). That work found that complementarity can drive genome streamlining in some contexts. [src: plant_microbiome_ecotypes]

Other projects bear on the question only loosely. One report reads preferential co-occurrence among genera that invest heavily in metal processing as consistent with a metal-tolerance guild. [src: comprehensive_metal_ecology] See [[concepts/co-occurrence-network-structure-and-metal-tolerance-guilds]]. An ENIGMA contamination analysis says its result is compatible with contamination-driven taxonomic turnover that is functionally redundant, or too fine-scale (species, strain or pathway level) for the mapping used. [src: enigma_contamination_functional_potential] In another project, assigning 65 annotated genera to 11 metabolic guilds showed distinct assemblages at each well. [src: enigma_sso_asv_ecology]

## Limits of pathway resolution and coverage

The redundancy direction is robust only at the resolution tested. The report warns that the 80 GapMind pathways may be too coarse. Complementarity could exist at finer metabolic resolution. It proposes reaction-level or substrate-specific analysis. [src: plant_microbiome_ecotypes] Similar worries appear elsewhere. One report suggests that metabolic differences in marine oligotrophs may come from gene-content differences GapMind does not capture. [src: metabolic_capability_dependency] Another attributes moderate ecology-classification accuracy in Pseudomonas partly to the coarse resolution of 62 GapMind pathways. [src: pseudomonas_carbon_ecology] BacDive metabolite utilization matched GapMind predictions at 83.1% consistency. The report reads this as confirming that completeness scores are reliable. [src: plant_microbiome_ecotypes] See [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]] and [[entities/gapmind]].

Core-level GapMind completeness was 0% across all plant compartments. The report suggests the threshold is too stringent, and it remains an open question. [src: plant_microbiome_ecotypes]

Taxonomic coverage also limits the result. All 69 genera in 348 soil/rhizosphere samples had GapMind data across 80 pathways. The NMDC taxonomy bridge, however, matched only 260 of 322 genera (80.7%) to GTDB and lost 62 (19.3%). The effect on H3 is unknown. If unmatched genera include key complementary partners, the redundancy signal could be artifactual. Sensitivity analysis was deferred. [src: plant_microbiome_ecotypes] See [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits]]. A separate NMDC analysis found that genus-proxy-ambiguous taxa account for ~6.5% of mapped abundance. This bounds the sensitivity of community completeness scores to representative-clade choice. That analysis had no paired metabolomics for its 33 freshwater samples, so its H1 test is effectively soil-only. [src: nmdc_community_metabolic_ecology]

## The PGP–pathogen exclusion test

The original NMDC co-occurrence data could not support a plant growth promoting (PGP) versus pathogen exclusion C-score analysis. It had 0 PGP-dominant and 2 pathogen-dominant genera, and the other 67 were dual-nature. The refined-cohort re-test found 0 PGP-dominant, 3 pathogen-dominant and 66 dual-or-mixed among 69 genera. Verification #12 (≥5 PGP-only genera) was not met, and this did not change H3. The report concludes that the test is structurally underpowered in this dataset. The cause is the dominance of dual-nature genera under both the 25-marker and 17-marker panels, not a marker-panel artifact. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

## Tensions

- The early digest's strong redundancy claim (d=-7.54) conflicts with the project's later correction (|d| ≈ 0.4). Both sides are stated in the reports, and the report says the large value was an artifact. [src: discoveries, plant_microbiome_ecotypes]
- An earlier statement blamed max-aggregation for the inflation. The later review assigns about 90% to the formula and about 10% to aggregation. [src: plant_microbiome_ecotypes]

## Open Directions

- Repeat the genus-pair complementarity test at reaction level or with substrate-specific pathways. This would show whether redundancy holds below the 80-pathway resolution.
- Run the deferred sensitivity analysis for the 62 unmatched NMDC genera, for example by bounding the effect of adding partners. This would show whether the redundancy signal is artifactual.
- Re-score GapMind completeness with a relaxed core-level threshold. This would show whether the 0% completeness hides compartment differences.
- Repeat the complementarity test on freshwater samples, once paired metabolomics exist. This would extend the soil-only evidence.
