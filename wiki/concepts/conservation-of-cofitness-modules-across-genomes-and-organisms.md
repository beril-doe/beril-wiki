---
type: "Concept"
description: "Whether genes in co-regulated fitness (ICA) modules are conserved, core-enriched or co-inherited across genomes and organisms, and how this relates to family breadth."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_modules__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pitfalls.md"]
aliases: ["Conservation of cofitness modules across genomes and organisms", "Conservation of cofitness modules in the core genome"]
---
# Conservation and core-genome enrichment of cofitness modules

Genes in co-regulated fitness modules (found by independent component analysis, ICA) are mostly core-genome genes. [src: conservation_fitness_synthesis] Module families recur across organisms: 156 span 2+ organisms and 28 span 5+. The largest spans 21 of 32 organisms. [src: discoveries] Two limits apply. Module-family breadth does not predict core fraction. [src: conservation_fitness_synthesis, module_conservation] Co-inheritance of module genes is modest overall and differs between organisms: Btheta shows 61% significant modules and Korea shows 0%. The core-enrichment results come from several reports. The co-inheritance results come from one six-organism analysis. [src: cofitness_coinheritance] See [[entities/independent-component-analysis-fitness-modules]] for the method.

## Core enrichment of ICA modules

ICA modules sit preferentially in the core genome, and the core genome contains coordinated functional units, not only single essential genes. [src: conservation_fitness_synthesis, discoveries] Genes assigned to ICA modules are described as co-regulated functional units that skew toward the conserved core genome. [src: module_conservation] ICA decomposition identified 1,116 co-regulated fitness modules across 32 organisms. [src: conservation_fitness_synthesis] Modules are enriched in core genes: 86% core versus 81.5% baseline, OR (odds ratio)=1.46, p=1.6e-87. [src: conservation_fitness_synthesis, module_conservation] This is a difference of +4.5 percentage points. [src: module_conservation] The module_conservation analysis reports the same figures over 29 organisms, with a per-organism paired Wilcoxon p=1.0e-03 and 22/29 organisms showing enrichment. [src: discoveries] Of the modules, 59% contain >90% core genes. [src: conservation_fitness_synthesis, discoveries] The report reads this as extending the concept of "core" from individual genes to functionally coherent regulatory units. [src: module_conservation]

Among 974 modules with >=3 mapped genes [src: module_conservation]:
- 577 (59%) are core modules with >90% core genes. [src: module_conservation]
- 349 (36%) are mixed modules with 50-90% core genes. [src: module_conservation]
- 48 (5%) are accessory modules with <50% core genes. [src: module_conservation]

The median module is 93.4% core. [src: module_conservation]

Metal-responsive modules in the [[entities/metal-fitness-atlas]] show the same pattern. The 183 modules with conservation data have a mean core fraction of 0.826. Their median is 0.929, so most are predominantly core genes. [src: metal_fitness_atlas]

The field-versus-lab classification uses the mean core fraction (0.886) as its conservation threshold. [src: field_vs_lab_fitness] The modules fall into four classes:
- Ecological (field-active + conserved): 21 modules, mean core fraction 0.980. [src: field_vs_lab_fitness]
- Conserved-quiet (low field activity + conserved): 17 modules, mean core fraction 0.983. [src: field_vs_lab_fitness]
- Field-variable (field-active + less conserved): 5 modules, mean core fraction 0.829. [src: field_vs_lab_fitness]
- Lab (low field + less conserved): 9 modules, mean core fraction 0.516. [src: field_vs_lab_fitness]

The 9 lab modules are notably less conserved and contain accessory-genome genes. The report suggests that accessory-genome modules exist and tend to respond to lab-type conditions. The 21 ecological modules contain 239 genes, 52 of them unannotated and proposed as candidates for novel environmental adaptation functions. The report regards these as distinct from the 9 lab modules and as supporting a functional core relevant to environmental survival. Module conservation did not correlate with field condition activity (Spearman rho=0.071, p=0.62), so hypothesis H2 was not supported. [src: field_vs_lab_fitness]

Core enrichment also holds for metal-fitness genes. After removing the ~40% shared-stress genes, core enrichment in the atlas was fully preserved for 12 of 14 metals. The report concludes that this enrichment is not an artifact of shared-stress overlap. [src: counter_ion_effects] In the metal_specificity analysis, all gene specificity categories are significantly core-enriched above baseline. Metal-specific genes are the least enriched, consistent with a modest tendency for specialized metal-resistance mechanisms to sit in the accessory genome. [src: metal_specificity] See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].

## Cross-organism module families and family breadth

BBH (bidirectional best hit) ortholog fingerprints revealed 156 module families spanning 2+ organisms. [src: discoveries] The alignment used 1.15M BBH pairs across 32 organisms to obtain 13,402 ortholog groups. [src: fitness_modules] Of the families, 28 span 5+ organisms, 7 span 10+ and 1 spans 21. [src: discoveries, fitness_modules] Of these families, 145 (93%) had consensus functional labels. [src: fitness_modules] The largest spans 21 of 32 organisms across Proteobacteria, Bacteroidetes, Firmicutes and Archaea, which the report reads as deeply conserved fitness regulons. [src: discoveries, fitness_modules] The report states that conserved fitness regulons exist across diverse bacterial phyla. [src: fitness_modules] For antimicrobial resistance (AMR) genes, 99% (208/209) of gene-module assignments fall in cross-organism conserved families, which the report interprets as ancient regulatory relationships. Those assignments lie in 136 unique families. [src: amr_cofitness_networks] See [[concepts/amr-genes-in-ica-fitness-modules]].

A related metal cross-resistance analysis identified 318 conserved cross-resistance gene families spanning >=2 organisms. The most broadly conserved span up to 14 organisms and encode cell envelope, energy metabolism, DNA repair and ion homeostasis functions. [src: metal_cross_resistance]

Family discovery depended on ortholog scope. A pilot with BBH pairs from 5 organisms (10K pairs, 1,861 OGs, ortholog groups) was compared with all 32 organisms (1.15M pairs, 13,402 OGs). The pilot found only 27 families, none spanning more than 4 organisms. [src: discoveries] Widening scope changed families from 27 to 156 (6x). [src: discoveries, pitfalls] It changed families spanning 5+ organisms from 0 to 28. It also changed family-backed predictions from 31 (4%) to 493 (56%). [src: discoveries] The report advises extracting orthologs for all organisms, because adding organisms creates new transitive connections. [src: discoveries, pitfalls] Partial extraction severely underestimates cross-organism conservation. [src: pitfalls]

Breadth does not predict conservation. Module families spanning more organisms do not have higher core fractions (rho=-0.01, p=0.91). [src: conservation_fitness_synthesis] The module_conservation analysis reports Spearman rho=-0.01, p=0.914, and notes that families are nearly all core regardless of breadth. [src: discoveries, module_conservation] The pathway_capability_dependency report cites this result. [src: pathway_capability_dependency] The report attributes this to a ceiling effect: with a baseline core rate of about 82%, there is no room for a gradient. It does not take the result as evidence against a conservation–function relationship. [src: conservation_fitness_synthesis, discoveries, module_conservation] It also interprets the null as suggesting that conservation is a property of individual genes, not of the cross-organism scope of their regulatory module. [src: module_conservation]

38 module families have <50% core genes. The report calls these co-regulated accessory gene modules conserved across organisms. It hypothesizes that they may be horizontally transferred functional units or niche-specific operons. [src: module_conservation]

## Co-inheritance of module genes

Module genes co-occur across genomes more than chance predicts, but the effect is modest. In 6 organisms (Koxy, Btheta, Putida, Korea, Phaeo, pseudo3_N2E3), within-module mean pairwise phi was compared with 1000 prevalence-matched random gene sets, with Benjamini–Hochberg FDR (false discovery rate) correction. For 195 modules, mean phi was 0.229 against a null of 0.177. Delta was +0.053, and 51/195 modules (26%) were significant at p<0.05. After FDR correction, 21/195 (11%) remained significant at q<0.05. [src: cofitness_coinheritance] See [[concepts/co-fitness-as-a-predictor-of-gene-co-inheritance-in-pangenomes]].

Accessory modules show the strongest signal, which refines the core-enrichment picture above. The cofitness_coinheritance result that 73% of accessory modules show co-inheritance with co-fitness is treated by pathway_capability_dependency as validating pathway-level fitness aggregation. [src: pathway_capability_dependency]
- Accessory (<50% core), n=11: mean delta phi +0.108; 8/11 (73%) significant at p<0.05 and 4/11 (36%) at FDR q<0.05. [src: cofitness_coinheritance]
- Core (>90% core), n=120: mean delta phi +0.059; 29/120 (24%) at p<0.05 and 13/120 (11%) at FDR q<0.05. [src: cofitness_coinheritance]
- Mixed (50–90%), n=64: mean delta phi +0.031; 14/64 (22%) at p<0.05 and 4/64 (6%) at FDR q<0.05. [src: cofitness_coinheritance]

The accessory-versus-core difference only trended toward significance (Mann–Whitney p=0.051). The strong accessory result rests on only 11 modules. [src: cofitness_coinheritance]

Organisms differ widely (modules, number significant, mean phi, null mean):
- Koxy: 44 modules, 14 (32%) significant, mean phi 0.079, null 0.040. [src: cofitness_coinheritance]
- Btheta: 36 modules, 22 (61%), mean phi 0.192, null 0.086. [src: cofitness_coinheritance]
- Putida: 38 modules, 6 (16%), mean phi 0.266, null 0.202. [src: cofitness_coinheritance]
- Korea: 29 modules, 0 (0%), mean phi 0.357, null 0.308. [src: cofitness_coinheritance]
- Phaeo: 37 modules, 3 (8%), mean phi 0.108, null 0.095. [src: cofitness_coinheritance]
- pseudo3_N2E3: 40 modules, 4 (10%), mean phi 0.444, null 0.409. [src: cofitness_coinheritance]

Btheta shows the strongest module-level signal. Korea, the best pairwise organism, shows 0% significant modules; all its modules are >90% core with prevalence near 1.0. [src: cofitness_coinheritance] This fits the core-prevalence ceiling described in [[concepts/co-fitness-as-a-predictor-of-gene-co-inheritance-in-pangenomes]].

The report suggests that coordinated multi-gene regulation, not just pairwise functional similarity, most strongly constrains co-inheritance. It argues that ICA modules may better reflect selective units than pairwise co-fitness. It describes the 48 accessory modules from module_conservation as functionally coherent units that travel together through the pangenome. [src: cofitness_coinheritance] It cites two supporting studies:
- Hall et al. (2021), PMID 34499026, found that E. coli accessory genes co-occur by function and via mobile genetic elements. [src: cofitness_coinheritance]
- Choudhury et al. (2025), PMID 40304385, showed distinct co-occurrence networks among P. aeruginosa phylogroups. [src: cofitness_coinheritance]

## Caveats on the module analyses

- Ceiling effect: the baseline core rate is already ~81.5%, so the maximum observable enrichment is limited. The +4.5pp difference to 86% is statistically significant but a modest absolute effect. [src: module_conservation]
- The module_conservation analysis covers 29 of 32 organisms. Cola, Kang and SB2B lack pangenome links because their species had too few genomes in GTDB for pangenome construction. [src: module_conservation]
- Upstream ICA membership uses |Pearson r| >= 0.3 with at most 50 genes per module. [src: module_conservation] This threshold affects which genes are in a module and could influence conservation composition. [src: module_conservation]
- The 90% and 50% cutoffs for core, mixed and accessory classes are convenient, not biologically motivated. [src: module_conservation]

## Unanswered questions in the source reports

The conservation_fitness_synthesis report leaves two questions open. It asks what co-regulated functions live exclusively in the flexible genome, in the 48 accessory modules. It also asks whether universally essential gene families exist across all 43 organisms. [src: conservation_fitness_synthesis]

The fitness_modules report proposes integrating module predictions with core, auxiliary and singleton pangenome classes. It also proposes testing which modules are enriched in accessory genes. [src: fitness_modules]

## Tensions

- Core enrichment versus co-inheritance. Modules are mostly core. [src: conservation_fitness_synthesis] Co-inheritance is strongest in the few accessory modules. [src: cofitness_coinheritance] In Korea, all modules are >90% core with prevalence near 1.0, and none were significant. [src: cofitness_coinheritance]
- Breadth and conservation. Many families span several organisms. [src: discoveries] Breadth does not track core fraction. [src: conservation_fitness_synthesis] The report attributes this to a ceiling effect from the high baseline core rate. [src: discoveries, module_conservation] It also reads the null as conservation being a gene-level property. [src: module_conservation]

## Open Directions

- Test whether any module-family gradient appears when the baseline is removed, for example by using a non-core subset. This would check the ceiling-effect explanation.
- Extend the co-inheritance test beyond 6 organisms, and add more accessory modules, since the accessory estimate rests on 11 modules.
- Annotate the 48 accessory modules to identify the co-regulated functions that live only in the flexible genome.
- Ask whether universally essential gene families exist across all 43 organisms.
- Link DvH lab modules to mobile elements to test whether accessory modules travel by horizontal transfer.
