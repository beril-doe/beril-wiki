---
type: "Concept"
description: "Whether lab-burdensome genes are conserved in the core genome, and which SEED functional categories show excess burden in core versus accessory genes; stops at the lab-to-nature inference."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
aliases: ["Costly but conserved genes: laboratory burden versus conservation", "Function-specific burden of core genes"]
---
# Laboratory burden of conserved genes and its functional distribution

This page asks whether genes that are burdensome in the laboratory are conserved in the core genome, and which SEED functional categories carry excess burden in core versus accessory genes. The evidence adds pangenome conservation to Fitness Browser (FB) phenotypic data. [src: costly_dispensable_genes] Core genes are more often burdensome than accessory genes, and the excess is concentrated in a few functions. [src: conservation_fitness_synthesis, fitness_effects_conservation, discoveries] The step from laboratory burden to natural selection is an interpretation, not a measurement, and lab conditions are an impoverished proxy for nature. [src: conservation_fitness_synthesis]

## Are burdensome genes conserved?

Core genes are more likely than accessory genes to be burdens. 24.4% of core genes show positive fitness when deleted, against 19.9% of accessory genes. [src: conservation_fitness_synthesis] A second report gives the same figures: 24.4% ever beneficial versus 19.9% for auxiliary genes, with OR=0.77 for auxiliary versus core. [src: fitness_effects_conservation] This runs against the "streamlining" expectation, since accessory genes are less costly than core genes rather than more. [src: conservation_fitness_synthesis] One report suggests that core genes more often take part in trade-offs, helping in some conditions and costing in others. [src: fitness_effects_conservation]

The selection signature matrix puts 28,017 genes in the costly and conserved class. [src: core_gene_tradeoffs, costly_dispensable_genes] Another report (pathway_capability_dependency) cites the core_gene_tradeoffs finding that 28,017 genes across the Fitness Browser are "costly in lab but conserved in nature." [src: pathway_capability_dependency] The report reads these as maintained by natural selection because they are essential in natural environments that lab experiments do not capture. [src: core_gene_tradeoffs] It calls them its strongest evidence for purifying selection in natural environments. [src: conservation_fitness_synthesis, core_gene_tradeoffs] A cross-project digest repeats this reading. [src: discoveries, pathway_capability_dependency] Treat it as an interpretation. The reports state caveats that limit it (see below).

Other classes in the matrix:
- 5,526 costly, dispensable genes, called candidates for ongoing gene loss. [src: core_gene_tradeoffs, discoveries]
- 21,886 neutral, dispensable genes, called niche-specific. [src: core_gene_tradeoffs, discoveries]
- 86,761 neutral, conserved genes, called classic housekeeping genes. [src: core_gene_tradeoffs]

A separate report calls its costly+dispensable analysis the first systematic characterization of genes that are both burdensome and not conserved. It covers 142,190 genes across 43 bacteria. [src: costly_dispensable_genes] See [[concepts/mobile-element-origin-of-costly-non-conserved-genes]].

Antimicrobial resistance (AMR) genes are a partial exception. Core and accessory AMR genes showed no fitness-cost difference (Mann-Whitney U p = 0.33). One report describes a small, consistent burden across 25 species, all mechanisms, and both gene pools. [src: amr_fitness_cost] Another says intrinsic AMR genes look less costly than non-AMR core genes, an exception to the core-burden pattern. Singleton AMR genes are costliest, with median fitness -0.019. [src: amr_pangenome_atlas] See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]].

## Which functions drive the excess?

The core-burden excess is function-specific, not a uniform property of the core genome. [src: discoveries] Core genes are more burdensome in RNA metabolism (+12.9pp), motility and chemotaxis (+7.8pp), and protein metabolism (+6.2pp). Cell wall reverses the pattern: non-core cell wall genes are more burdensome (-14.1pp). [src: conservation_fitness_synthesis, core_gene_tradeoffs, discoveries]

The costly+conserved class is enriched in Protein Metabolism, Respiration, and Motility. In costly+dispensable genes, 14 SEED top-level categories are significantly depleted (false discovery rate, FDR, < 0.05). They include Protein Metabolism, Respiration, Carbohydrates, Amino Acids, Cofactors/Vitamins, Motility, Stress Response, and RNA Metabolism. The report interprets core cellular functions in the costly+conserved quadrant as having lab-measured burdens offset by natural selection in the environment. [src: costly_dispensable_genes] Genes with strong condition-specific effects are also more likely to be core. The report takes this to mean the conserved genome is functionally active. [src: core_gene_tradeoffs]

The reports explain the pattern this way: flagella are energetically expensive but essential for chemotaxis in natural environments. Ribosomal components are costly but required for rapid growth responses. [src: conservation_fitness_synthesis, core_gene_tradeoffs] Core genes are more burdensome because they encode such functions. [src: core_gene_tradeoffs] The reports also describe AMR, flagellar, and biosynthesis genes as metabolic burdens under FB conditions. [src: amr_cofitness_networks]

Two papers are cited as consistent. Rosconi et al. (2022) showed strain-dependent essentiality across *S. pneumoniae* pangenomes. Koskiniemi et al. (2012) showed fitness costs of dispensable genes in *Salmonella*. [src: core_gene_tradeoffs]

## Limits on the lab-to-nature inference

The inference stops at the laboratory. Lab conditions are an impoverished proxy for nature. [src: conservation_fitness_synthesis, core_gene_tradeoffs] A gene with positive fitness when deleted in rich media may be essential in soil, biofilm, or host tissue. [src: conservation_fitness_synthesis] FB condition types favour experimental convenience over ecological relevance. [src: core_gene_tradeoffs, costly_dispensable_genes] The report frames the two data types as complementary: the lab captures maintenance cost and the pangenome captures pressure to retain genes. [src: conservation_fitness_synthesis]

Other caveats:
- "Burden" (fit > 1) may reflect trade-offs rather than true dispensability. [src: core_gene_tradeoffs]
- Burden is defined as max_fit > 1 in any experiment, so one experiment can classify a gene as burdensome, which makes the call sensitive to noise. [src: costly_dispensable_genes]
- The 90% identity threshold for DIAMOND matching may miss rapidly evolving genes. [src: core_gene_tradeoffs]
- The core/auxiliary classification is binary. [src: costly_dispensable_genes]
- With only 2–9 genomes, a gene present in all 9 is labeled core but could be accessory at larger sampling depth. [src: amr_fitness_cost]

The costly+dispensable report proposes replacing the binary call with the fraction of species genomes carrying each gene cluster, to distinguish "almost core" from "rare accessory" genes. [src: costly_dispensable_genes]

Related pages: [[concepts/condition-dependent-fitness-trade-offs-of-core-versus-accessory-genes]], [[concepts/field-relevant-versus-laboratory-fitness-as-a-predictor-of-gene-conservation]], [[entities/fitness-browser]].

## Open Directions

- Use the fraction of genomes carrying each gene cluster in place of the binary core/accessory call, to test whether the costly+conserved class survives.
- Redo the function-specific excess (RNA metabolism, motility, protein metabolism, cell wall) with a burden threshold less sensitive to a single experiment, to show whether the excess is noise.
- Re-test the costly+conserved class in species with many genomes, to address the 2–9 genome sampling limit.
- Compare costly+conserved genes with fitness measured under field-like conditions, to test the natural-selection reading directly.
