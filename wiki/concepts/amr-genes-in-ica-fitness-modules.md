---
type: "Concept"
description: "Membership of AMR genes in independent-component-analysis (ICA) fitness modules, module size and cross-organism conservation of module families; stops at network-level enrichment."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/discoveries.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_modules__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/module_conservation__REPORT.md"]
---
# AMR genes in ICA fitness modules

Only a minority of antimicrobial resistance (AMR) genes fall into independent component analysis (ICA) fitness modules, but the modules they join are larger than other modules and almost all belong to cross-organism conserved families. [src: amr_cofitness_networks] The evidence comes mainly from one Fitness Browser AMR analysis. Other reports supply the background on module size, essential genes and core-genome content. The page stops at module membership and does not cover network-level enrichment. See [[entities/independent-component-analysis-fitness-modules]] for the method.

## Membership of AMR genes in modules

In the Fitness Browser AMR analysis, 24% of AMR genes (192/801) are assigned to ICA fitness modules. [src: amr_cofitness_networks] The AMR genes that do land in modules sit in larger modules, with a median of 46 genes versus 27 for non-AMR modules (Mann-Whitney U (MWU) p = 1.7×10⁻⁸). [src: amr_cofitness_networks, discoveries] The report regards the size result as robust. It argues that ICA captures condition-specific co-regulation, not just shared mean fitness. It reads this as AMR genes sitting in large, multi-function cellular programs, not small isolated modules. [src: amr_cofitness_networks]

Module size does not differ between efflux and enzymatic resistance mechanisms (both 48, MWU p = 0.91). This is a null result that limits any mechanism-specific reading of module size. [src: amr_cofitness_networks] See [[entities/efflux-pumps]] and [[concepts/organism-specific-versus-mechanism-specific-wiring-of-amr-support-networks]].

## Module size and families in the wider ICA set

ICA decomposition identified 1,116 co-regulated fitness modules across 32 organisms. [src: conservation_fitness_synthesis] In the pan-bacterial fitness-module work, median module size was 7-50 genes per module, described as a biologically correct range. That work used a strict membership threshold of |weight| >= 0.3 with at most 50 genes. [src: fitness_modules] The module_conservation analysis notes that this threshold affects which genes are in a module and could influence conservation composition. [src: module_conservation]

Of the cross-organism module families, 145 had consensus functional labels (93%). The largest family spans 21 organisms, which the fitness_modules report takes as evidence for deeply conserved co-regulation programs. [src: fitness_modules]

## Conservation of AMR module families

AMR genes occur in 136 unique module families, and 99% are in cross-organism conserved families. At the level of assignments, 99% (208/209) of AMR gene-module assignments fall in conserved families. The report interprets this as ancient regulatory relationships. The report cites Sagawa et al. (2017) as validating that cofitness recovers transcriptional regulatory relationships in 24 bacteria. [src: amr_cofitness_networks] See [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]].

## Core-genome content and essential genes

ICA fitness modules are enriched in core genes, at 86% versus a 81.5% baseline (OR = 1.46, p = 1.6e-87). The module_conservation analysis puts module genes at 86.0% core versus 81.5% for all genes, +4.5 percentage points. [src: module_conservation] Across all modules, 59% are >90% core genes. [src: conservation_fitness_synthesis] Across 52 DvH ICA fitness modules, the mean core fraction is 0.886 and the median is 1.000. [src: field_vs_lab_fitness] The 183 metal-responsive modules with conservation data have a mean core fraction of 0.826. [src: metal_fitness_atlas] See [[concepts/metal-responsive-ica-fitness-modules]]. Not all conserved families are core-heavy. The analysis counts 38 families with <50% core genes, which it describes as co-regulated accessory gene modules conserved across organisms. [src: module_conservation]

The family-breadth null result (rho = -0.01) suggests that conservation is a property of individual genes, not of the cross-organism scope of their module. [src: module_conservation] That bears on reading the AMR family result: a conserved family does not by itself imply core genes.

No essential genes appear in any module. ICA captures only non-essential genes with measurable fitness variation and transposon insertions. Essential genes are invisible because they have no fitness data. [src: module_conservation] See [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

## Open Directions

- Test whether the AMR size contrast (46 vs 27) survives re-running ICA with other membership thresholds than |weight| >= 0.3 and the 50-gene cap. This would close the threshold caveat.
- Compare the core fraction of AMR-containing modules with non-AMR modules. The AMR reports give conserved-family share but not core share.
- Ask why most AMR genes are not placed in modules. Check whether unassigned AMR genes are essential, low-variance or weakly co-regulated.
- Check whether the 99% conserved-family share exceeds that of non-AMR module assignments. This would show whether the conservation is specific to AMR.
