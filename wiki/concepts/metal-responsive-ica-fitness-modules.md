---
type: "Concept"
description: "ICA fitness modules that respond to metal experiments, how responsiveness and metal-specificity are thresholded and affected by normalization, and how conserved their genes are."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_modules__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pitfalls.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Metal-responsive ICA fitness modules

This page covers independent component analysis (ICA) fitness modules that respond to metal experiments. Responsive modules are mostly made of core genes. The Metal Fitness Atlas finds 600 responsive module records using z-scored activity [src: metal_fitness_atlas], while the metal_specificity module-level analysis found 0 metal-specific modules. [src: metal_specificity] These two counts come from different units and tests, so the report text does not make them directly comparable. Evidence comes from single projects, mostly the atlas. See [[entities/metal-fitness-atlas]] and [[entities/independent-component-analysis-fitness-modules]].

## Literature Context

The candidate papers give only indirect context for metal-responsive ICA (independent component analysis) fitness modules. None of them applies ICA to metal fitness data. The closest work is a barcoded transposon mutant study of Pseudomonas stutzeri RCH2 under denitrifying conditions. It combined mutant fitness data with regulon predictions to map Cu(2+) and Zn(2+) resistance, and it expanded what is known about the CzcCBA, CzcD and CusCBA exporters and their accessory proteins CzcI and CusF [PMID 27474723](https://pubmed.ncbi.nlm.nih.gov/27474723/). It also identified genes with no known link to zinc resistance (corB, corC, Psest_3226, Psest_3322 and Psest_0618) and genes with no known link to copper resistance (an Mrp antiporter subunit gene, Psest_2850 and Psest_0584). Deletion mutants confirmed the Zn-dependent phenotypes for corB, corC, Psest_3226 and Psest_3322 [PMID 27474723](https://pubmed.ncbi.nlm.nih.gov/27474723/). The same study reported a null result under Cu(2+) exposure. Mutants in some predicted Cu(2+) resistance systems did not show decreased fitness relative to the wild type [PMID 27474723](https://pubmed.ncbi.nlm.nih.gov/27474723/). That observation concerns only the conditions tested. It does not show that those genes lack phenotypes in general.

Two other papers touch on core versus accessory content. In Acinetobacter baumannii, a transposon sequencing study of pneumonia and septicaemia infections found that 89% of genes with aberrant in vivo fitness were part of the core genome. It also highlighted metal acquisition as important during septicaemia [PMID 41217819](https://pubmed.ncbi.nlm.nih.gov/41217819/). This is a host-infection setting, not a metal-stress screen. In a Klebsiella pneumoniae ST1412 strain, curing an IncFIB(K) plasmid that encodes heavy-metal resistance was accompanied by enhanced copper tolerance [PMID 34068663](https://pubmed.ncbi.nlm.nih.gov/34068663/). That is the opposite direction from what one might expect. It is a single-strain observation, and it does not show that accessory genes drive metal tolerance. In K. pneumoniae biofilms, sublethal carbapenem treatment downregulated genes coding for metal transporters, which was measured by RNA-Seq [PMID 25583711](https://pubmed.ncbi.nlm.nih.gov/25583711/). This shows that metal-related genes can respond to non-metal stress.

The corpus's conservation finding is consistent with the A. baumannii result. The atlas reported a mean core fraction of 0.826 and a median of 0.929 across 183 metal-responsive modules, and these figures agree in direction with the 89% core share in [PMID 41217819](https://pubmed.ncbi.nlm.nih.gov/41217819/). The two measure different things, however: modules versus individually perturbed genes, and metals versus infection. The P. stutzeri work is also consistent with the atlas finding that psRCH2 has 11 responsive modules across 6 metals. Its novel Zn and Cu determinants are the kind of genes that module-level analysis could group together. This is a hypothesis, because the candidate papers do not test it [PMID 27474723](https://pubmed.ncbi.nlm.nih.gov/27474723/).

The corpus's central points have no counterpart in these papers. These are the 600 responsive records (3.1%) at |z| > 2.0, the 0 metal-specific modules, and the normalization limitations the specificity report lists. One of those limitations is that per-module z-normalization gives max |z| < 2.0 for most metal experiments. That limitation may affect how the zero result should be read. The corpus's treatment of module thresholds and normalization is therefore novel relative to the candidate literature. The K. pneumoniae plasmid result is not in tension with the core-dominated picture, but it leaves open whether accessory elements matter for metal tolerance.

## Responsiveness and thresholds

The atlas analysis (NB05) covered 19,453 module × metal-experiment records across 31 organisms. It used module profiles standardized per module across all experiments. Of these records, 600 (3.1%) exceed the |z| > 2.0 responsiveness threshold. DvH has 47 responsive modules spanning 12 metals, and psRCH2 has 11 modules across 6 metals. The atlas data file of metal-responsive module conservation statistics has 183 rows. [src: metal_fitness_atlas]

Module membership itself depends on a threshold. For pan-bacterial fitness modules, the strict rule was |weight| >= 0.3 with at most 50 genes. Switching to absolute weight thresholds gave biologically coherent modules, with 94% enriched and 2.8x correlation enrichment. [src: fitness_modules] The module-conservation report cautions that this threshold decides which genes are in a module and could influence conservation composition. [src: module_conservation]

## Normalization determines what counts as responsive

Raw scores and z-scores give different answers. An initial atlas attempt with raw activity scores from module_conditions.csv found 0 responsive modules, because raw scores (max 0.96) are on a different scale than z-scores. Per-experiment profiles with z-normalization resolved this. [src: metal_fitness_atlas] The metal_specificity report makes the same point. Raw module-condition scores differ in scale from the z-scored profiles of atlas NB05. [src: metal_specificity]

The metal_specificity module-level analysis, using z-scored activity profiles, found 0 metal-specific modules. It reports that per-module z-normalization gave max |z| < 2.0 for most metal experiments, because metal experiments are a small fraction of each organism's experiments. [src: metal_specificity] The pitfalls digest gives the mechanism and an example (12/176 experiments for MR1). The standard deviation in the z-score denominator is dominated by non-metal experiments. [src: pitfalls] This is a limit on the null result, not clear evidence that no metal-specific modules exist.

The digest says the atlas avoided the problem with pre-computed z-scores from metal_modules.csv, standardized per module across all experiments rather than per experiment type. Recomputing z-scores from raw module_conditions.csv does not reproduce the same responsiveness threshold. The fix is to use upstream pre-computed z-scores. [src: pitfalls] The metal_specificity report likewise recommends using the atlas z-scores directly in a revised analysis, and proposes metal-specific module re-analysis with the pre-computed NB05 z-scored activities. [src: metal_specificity]

A separate soil study leaves open whether COG-metal associations are metal-specific or a generic stress response to multi-metal contamination. [src: soil_metal_functional_genomics]

## Conservation of the modules' genes

Metal-responsive modules are core-dominated. The 183 atlas modules with conservation data have a mean core fraction of 0.826, and a median of 0.929, so most are predominantly core genes. [src: metal_fitness_atlas]

This fits the wider picture for ICA modules. ICA fitness modules are enriched in core genes (86% vs 81.5% baseline, OR=1.46, p=1.6e-87), where OR is odds ratio. The median module is 93.4% core. [src: module_conservation] Across the ICA fitness modules, 59% are >90% core genes. [src: conservation_fitness_synthesis] In DvH, 52 ICA fitness modules have mean core fraction 0.886 and median 1.000. Among DvH gene classes, field-stress genes have the highest conservation at all tested thresholds and heavy-metals genes the lowest. [src: field_vs_lab_fitness] For metal tolerance genes in general, the metal_specificity project reported 88% core. [src: bacdive_metal_validation]

One limit applies to every conservation figure. No essential genes appear in any module, because essential genes have no fitness data and are invisible to ICA. [src: module_conservation]

### Shared stress genes

Shared-stress genes are about 90% core, and the remaining metal-specific genes are still highly core after their removal. After removing the ~40% shared-stress genes and restricting to metal-specific genes, core-genome enrichment was fully preserved for 12 of 14 metals. The counter-ion report concludes that atlas users need not filter NaCl-responsive genes. It reads the ~40% metal–osmotic overlap as consistent with the general stress response paradigm, in which RpoS-dependent genes respond to heavy metals, osmolarity and oxidative damage (Battesti et al. 2011). [src: counter_ion_effects] See [[concepts/metal-tolerance-determinants-and-shared-stress-confounding]].

## Proposed work in the source reports

The metal_cross_resistance report proposes applying ICA to metal conditions to find co-regulated metal-response modules and test whether cross-resistance genes cluster into coherent regulatory units. [src: metal_cross_resistance]

## Open Directions

- Re-run the module-level metal-specificity test using the atlas's pre-computed z-scores, to see whether the 0 metal-specific modules result survives.
- Apply ICA to metal conditions alone to test whether cross-resistance genes form coherent regulatory units.
- Compare modules defined at several |weight| cutoffs and recompute core fractions, to test whether the membership threshold changes conservation.
