---
type: "Concept"
description: "Whether metal-stress fitness genes, by metal, organism and specificity (general, shared, metal-specific), are preferentially core, including robustness to NaCl shared-stress correction; stops at gene-level conservation."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Core-genome enrichment of metal-stress fitness genes

Metal-stress fitness genes are mostly core in the pangenome, and this holds after correcting for genes shared with sodium chloride (NaCl) stress. [src: counter_ion_effects, metal_cross_resistance] Direct atlas measurements across 22 organisms and 14 metals show 87.4% core versus a 76.9% baseline (OR=2.08, p=4.3e-162). [src: metal_fitness_atlas] The result comes from the counter_ion_effects analysis of the [[entities/metal-fitness-atlas]], the metal_cross_resistance tiers and the metal_specificity categories. A DvH (Desulfovibrio vulgaris Hildenborough) analysis is a partial exception. [src: field_vs_lab_fitness] Specificity matters only modestly. In the metal_specificity categories, metal-specific genes are the least core-enriched, though all categories sit above baseline. [src: metal_specificity] In the metal_cross_resistance tiers, metal-specific genes are also the least conserved. [src: metal_cross_resistance] The metal_specificity report finds the atlas figure was not inflated by general stress genes, and finds the two-tier model only partially supported. [src: metal_specificity] This page stops at gene-level conservation.

## Overall enrichment and its explanation

The original atlas found metal-important genes to be 87.4% core (odds ratio, OR, = 2.08). [src: counter_ion_effects] The atlas report says this reverses the common assumption of accessory enrichment. [src: metal_fitness_atlas] The metal_cross_resistance report cites the same 87.4% figure. [src: metal_cross_resistance] A separate report says the metal_specificity project found metal tolerance genes to be 88% core. That report explains that core enrichment is a within-species pattern, while between-species differences in total gene counts create the environmental signal. [src: bacdive_metal_validation] Another report attributes core efflux genes to constitutive service in host-associated organisms, and accessory metal resistance to variable environmental exposure. [src: amr_environmental_resistome] It also says the accessory genome contributes only modestly to metal resistance machinery. [src: discoveries]

Two other reports reuse the atlas result. The pathway_capability_dependency report adopts its OR-based conservation validation and cross-species aggregation, citing 87.4% core (OR=2.08). It uses the finding that fitness-important genes are core-enriched (OR=2.08) in its evolutionary interpretation. It also says the direction of its own small enrichment for Active Dependencies is aligned with the atlas finding. [src: pathway_capability_dependency]

The atlas report attributes the enrichment to core processes that metal disrupts (cell envelope, DNA repair, central metabolism), not to specialized resistance mechanisms. It names cell envelope integrity, DNA repair, protein quality control and central metabolism as the main determinants of survival. It reads the result as reframing metal tolerance as core genome robustness rather than accessory gene acquisition. The report says this contradicts the assumption that metal resistance is mainly accessory (Li et al. 2017; Peng et al. 2022). Those studies focused on annotated resistance genes such as efflux pumps and czc operons, which are indeed accessory. It also says the result aligns with Borchert et al. (2019), who found core cellular functions universally stress-sensitive. [src: metal_fitness_atlas]

The atlas contradicts its own initial hypothesis H1a, which predicted accessory enrichment for toxic-metal genes from the earlier DvH finding of 71.2% core. The report explains that the DvH analysis isolated condition-specific genes, important only for metals, while the atlas captures all genes with any metal fitness defect. The report calls its two-tier model only partially supported and in need of reframing. In that model, tier 1 (core) is general stress response, the majority of metal fitness genes, conserved for essential functions beyond metal tolerance. Tier 2 (accessory) is a smaller fraction giving specific resistance through efflux, sequestration or enzymatic detoxification, visible only after controlling for general stress. [src: metal_fitness_atlas]

A coreness-matched permutation test (1,000 sets) found the overall metal-gene β magnitude unexceptional among conserved gene sets of equivalent structure (emp_p = 0.298). The report reads this as pervasive streamlining, not a metal-specific association. [src: comprehensive_metal_ecology] This limits any claim that metal genes are special in their conservation. For comparison, essential genes have a median odds ratio of 1.56 for being core. [src: conservation_vs_fitness]

Core enrichment is not unique to metal genes. Independent component analysis (ICA) fitness modules are also enriched in core genes (86% vs 81.5% baseline, OR=1.46, p=1.6e-87). The module_conservation report attributes a limited gradient in family breadth versus conservation to a high core baseline of ~82%. [src: module_conservation]

## Enrichment by metal and organism

Enrichment is nearly universal across organisms. Core enrichment is individually significant at p<0.05 for 12 of 14 metals. Metal-important genes are more core than baseline in 21 of 22 organisms, with 14 significant at p<0.05. The only exception is P. fluorescens FW300-N2E3, with a negligible negative delta (-0.003, p=0.70). [src: metal_fitness_atlas]

Essential-metal tolerance genes (Fe, Mo, W, Se, Mn) have a mean core-fraction delta of +0.148, nearly double the toxic-metal delta of +0.081 (Mann-Whitney U=39, p=0.015, one-sided). The strongest deltas are manganese (+0.198, all 30 important genes core), zinc (+0.151), molybdenum (+0.148), tungsten (+0.145) and iron (+0.116). [src: metal_fitness_atlas]

| Metal | Type | Important genes | Core fraction | Delta | OR | p |
|---|---|---|---|---|---|---|
| Manganese | essential | 30 | 1.000 | +0.198 | inf | 2.0e-03 [src: metal_fitness_atlas] |
| Zinc | toxic | 1,517 | 0.890 | +0.151 | 2.94 | 2.0e-49 [src: metal_fitness_atlas] |
| Molybdenum | essential | 302 | 0.950 | +0.148 | 5.32 | 1.3e-14 [src: metal_fitness_atlas] |
| Tungsten | essential | 303 | 0.947 | +0.145 | 4.98 | 5.3e-14 [src: metal_fitness_atlas] |
| Mercury | toxic | 106 | 0.934 | +0.132 | 3.62 | 1.6e-04 [src: metal_fitness_atlas] |
| Selenium | essential | 134 | 0.933 | +0.131 | 3.59 | 2.9e-05 [src: metal_fitness_atlas] |
| Iron | essential | 651 | 0.919 | +0.116 | 3.07 | 8.5e-18 [src: metal_fitness_atlas] |
| Aluminum | toxic | 1,381 | 0.898 | +0.107 | 2.37 | 1.2e-26 [src: metal_fitness_atlas] |
| Copper | toxic | 2,139 | 0.867 | +0.090 | 1.91 | 3.8e-27 [src: metal_fitness_atlas] |
| Nickel | toxic | 1,760 | 0.877 | +0.088 | 1.93 | 3.0e-22 [src: metal_fitness_atlas] |
| Cobalt | toxic | 1,859 | 0.859 | +0.072 | 1.67 | 8.1e-16 [src: metal_fitness_atlas] |
| Chromium | toxic | 262 | 0.710 | +0.060 | 1.33 | 4.0e-02 [src: metal_fitness_atlas] |
| Uranium | toxic | 178 | 0.685 | +0.035 | 1.18 | 3.4e-01 [src: metal_fitness_atlas] |
| Cadmium | toxic | 92 | 0.522 | -0.010 | 0.96 | 9.2e-01 [src: metal_fitness_atlas] |

Cadmium (1 organism, delta=-0.010, p=0.92) and uranium (2 organisms, delta=+0.035, p=0.34) are not significant, likely because of limited organism coverage. For uranium, the report leaves open whether the genes are truly neutral or the test was underpowered. Manganese and tungsten each rest on one organism (DvH). Manganese shows 100% core (delta=+0.198), and tungsten shows delta=+0.145. [src: metal_fitness_atlas]

## Robustness to NaCl shared-stress correction

Shared osmotic-stress machinery is core, so it could in principle inflate the atlas enrichment. [src: counter_ion_effects] After removing the ~40% shared-stress genes and restricting to metal-specific genes, enrichment was fully preserved for 12 of 14 metals. [src: counter_ion_effects, discoveries] Shared-stress genes are ~90% core, and the remaining metal-specific genes are still highly core. [src: counter_ion_effects] The report concludes that the atlas result is not an artifact of shared stress. [src: counter_ion_effects, discoveries] It also says atlas users need not filter NaCl-responsive genes. It reads the result as strengthening the core genome robustness model, in which metal fitness genes are core because they represent fundamental cellular processes. The hypothesis H1c, that enrichment weakens after correction, was rejected. [src: counter_ion_effects]

The metal_specificity report reaches the same conclusion by another route. It says the Metal Atlas's 87.4% core finding is not an artifact, because removing all pleiotropic genes leaves a metal-specific set that is 88% core. [src: metal_specificity]

Enrichment increased for 7 of 14 metals: Mo, W, Hg, Se, Ni, Cr and U. [src: counter_ion_effects] The report describes Mo, W, Se and Hg as essential metals, and they show stronger enrichment. [src: discoveries] Molybdenum rose from +0.132 to +0.145, tungsten from +0.129 to +0.134, mercury from +0.116 to +0.133 and selenium from +0.115 to +0.131. Aluminum and zinc, broadly toxic metals, show modest decreases. The report names cadmium as reversing, with low power, and the table also labels iron as reversed with n=9 from one organism. [src: counter_ion_effects] Values below are core fraction (original → corrected) and delta against baseline.

| Metal | Core fraction | Baseline | Delta | Result |
|---|---|---|---|---|
| Manganese | 1.000 → 1.000 | 0.818 | +0.182 → +0.182 | unchanged [src: counter_ion_effects] |
| Molybdenum | 0.950 → 0.964 | 0.818 | +0.132 → +0.145 | stronger [src: counter_ion_effects] |
| Tungsten | 0.947 → 0.952 | 0.818 | +0.129 → +0.134 | stronger [src: counter_ion_effects] |
| Mercury | 0.934 → 0.951 | 0.818 | +0.116 → +0.133 | stronger [src: counter_ion_effects] |
| Selenium | 0.933 → 0.949 | 0.818 | +0.115 → +0.131 | stronger [src: counter_ion_effects] |
| Zinc | 0.895 → 0.865 | 0.750 | +0.145 → +0.115 | weaker [src: counter_ion_effects] |
| Nickel | 0.882 → 0.892 | 0.794 | +0.088 → +0.098 | stronger [src: counter_ion_effects] |
| Copper | 0.882 → 0.876 | 0.792 | +0.090 → +0.084 | slightly weaker [src: counter_ion_effects] |
| Cobalt | 0.866 → 0.866 | 0.790 | +0.076 → +0.076 | unchanged [src: counter_ion_effects] |
| Aluminum | 0.897 → 0.866 | 0.799 | +0.099 → +0.068 | weaker [src: counter_ion_effects] |
| Chromium | 0.710 → 0.723 | 0.654 | +0.056 → +0.069 | stronger [src: counter_ion_effects] |
| Uranium | 0.685 → 0.694 | 0.654 | +0.031 → +0.040 | slightly stronger [src: counter_ion_effects] |
| Cadmium | 0.522 → 0.422 | 0.530 | -0.008 → -0.108 | reversed (n=92, 1 org) [src: counter_ion_effects] |
| Iron | 0.778 → 1.000 | 0.818 | -0.040 → +0.182 | reversed, n=9, 1 org [src: counter_ion_effects] |

### Caveats

- Cadmium had very low statistical power, with only 92 original genes from 1 organism. [src: counter_ion_effects]
- Cadmium (n=92) and iron (n=9), each from one organism, have statistically unreliable corrected deltas. [src: counter_ion_effects]
- Manganese (n=30, 1 organism) is low-powered, but its 100% core result is robust by ceiling effect. [src: counter_ion_effects]
- Putative essential genes (~14.3% of protein-coding genes) lack insertions and are absent from both datasets. They are 82% core, and excluding them affects the original and corrected analyses equally. [src: counter_ion_effects]
- The atlas report says the exclusion of these genes (~14.3%, ~82% core) makes the observed core enrichment a conservative estimate. [src: metal_fitness_atlas] The metal_specificity report likewise says the true baseline is likely below 81%, so the deltas are conservative. [src: metal_specificity]
- The atlas defines metal-important genes broadly (fit < -1 OR n_sick ≥ 1, ~3.3% of genes), and most are general stress genes rather than metal-specific. [src: metal_fitness_atlas]

## Specificity tiers: general, shared and metal-specific

Conservation falls along a gradient of specificity, but all tiers are highly core. The metal_cross_resistance report defines general-stress genes as pleiotropic, metal-shared genes as important for ≥2 metals, and metal-specific genes as important for exactly 1 metal. It found general-stress genes most conserved, shared genes intermediate and metal-specific genes least conserved. It classified 8,162 metal-important genes into three tiers across 28 organisms. [src: metal_cross_resistance]

- General stress: 1,484 genes, 18.2% of the total, mean core 92.0%, fully core (≥95%) 57.2%. [src: metal_cross_resistance]
- Metal-shared: 2,306 genes, 28.3%, mean core 91.0%, fully core 50.4%. [src: metal_cross_resistance]
- Metal-specific: 4,372 genes, 53.6%, mean core 89.8%, fully core 45.7%. [src: metal_cross_resistance]

The mean-core gradient is 92% > 91% > 90%. The fully core gradient (57.2% → 50.4% → 45.7%) is an 11.5 percentage point spread. The report reads this as an evolutionary model: ancestral general stress defense in the deepest core, slower-evolving shared metal defense, then faster-evolving, more accessory metal-specific resistance. It proposes the three-tier decomposition as a framework for metal tolerance evolution. This is an interpretation, not a tested result. Keyword analysis found general-stress genes enriched for energy/respiration and cell-envelope functions. Metal-specific genes were enriched for transporters/efflux and iron/metal-related functions, consistent with dedicated transport systems. [src: metal_cross_resistance]

### metal_specificity categories

The metal_specificity report compared pooled core fractions (total core / total genes) with organism-mean fractions across the 22 organisms with pangenome links. [src: metal_specificity]

| Category | Pooled core | Organism-mean | Mean delta | Positive | Significant |
|---|---|---|---|---|---|
| Metal-specific | 84.8% (2,969/3,500) | 88.0% | +6.9% | 19/22 | 12/22 [src: metal_specificity] |
| Metal+stress | 94.3% (467/495) | 93.6% | +10.9% | 13/13 | 1/13 [src: metal_specificity] |
| General sick | 90.2% (2,183/2,420) | 90.2% | +9.0% | 21/21 | 8/21 [src: metal_specificity] |
| Baseline | 79.8% (73,957/92,650) | 81.1% | — | — | — [src: metal_specificity] |

The lower pooled metal-specific fraction reflects organisms with large gene sets and lower core fractions. All categories are significantly core-enriched above baseline, and metal-specific genes are least enriched, though the difference is modest. The Cochran-Mantel-Haenszel (CMH) test finds metal-specific genes less core-enriched than general sick genes across organisms (p=0.011). On organism means, metal-specific genes are core-enriched (88.0% vs 81.1% baseline), but less so than general sick genes (90.2%; CMH p=0.011). The report concludes that specialized metal resistance genes are slightly more likely to be in the accessory genome than general stress genes. It reads the 2% gap (88% vs 90.2%) as a detectable signal of accessory genome contribution. [src: metal_specificity]

A related result in the discoveries digest: metal-specific genes were 84.8% core (pooled) versus 90.2% for general sick genes (CMH p=0.011). Both categories were above the 79.8% baseline. The report says this partially supports the Metal Atlas two-tier model, because both tiers are predominantly core. [src: discoveries] It adds that general stress is more core than specific resistance, but both tiers are strongly core-enriched and the accessory contribution is small. [src: metal_specificity] The earlier atlas report found genes important only for metals to be less core, and the counter_ion_effects report suggests its classification could refine that. [src: counter_ion_effects] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

## Tensions

- In DvH, 198 Heavy-metals genes are 71.2% core (OR 0.77, FDR q=0.14, FDR meaning false discovery rate). [src: field_vs_lab_fitness] The report calls heavy-metal resistance genes among the least conserved, below the 76.3% baseline. [src: field_vs_lab_fitness] The trend is not significant. [src: field_vs_lab_fitness] Core percentages across fitness thresholds -3.0, -2.0, -1.5 and -1.0 are 70.6%, 71.2%, 76.7% and 76.7%. [src: field_vs_lab_fitness] This is one organism, and it contrasts with the 87.4% core fraction of metal-important genes in the original atlas. [src: field_vs_lab_fitness, counter_ion_effects] The atlas report ascribes the gap to gene selection: the DvH set was condition-specific. [src: metal_fitness_atlas]
- Fitness importance predicts conservation only weakly, even where the 16pp gradient is statistically robust. [src: fitness_effects_conservation]

## Open Directions

- Rerun the DvH heavy-metals test across the 28 organisms of the tier analysis to see whether its sub-baseline core fraction is organism-specific.
- Add more organisms for cadmium, uranium and iron, where n=92, 2 organisms and n=9 leave the deltas unreliable or unresolved between neutrality and low power.
- Test manganese and tungsten in organisms beyond DvH, such as Shewanella MR-1 or archaea, to see whether their strong core enrichment is universal.
- Refit the NB20 coreness-matched permutation test per metal and per tier, to see whether any metal exceeds the pervasive streamlining background.
- Compare the pooled 84.8% versus 90.2% core split with the tier means, to settle how much of the specificity gradient survives matching for baseline core fraction.
