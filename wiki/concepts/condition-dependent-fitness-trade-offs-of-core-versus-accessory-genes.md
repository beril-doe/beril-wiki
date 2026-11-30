---
type: "Concept"
description: "Genes important in some conditions and burdensome in others, and whether core genes are enriched for such trade-offs relative to accessory genes; stops at laboratory knockout evidence."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Condition-dependent fitness trade-offs of core versus accessory genes

Laboratory knockout data from the Fitness Browser (FB) show that many genes are important in some conditions and burdensome in others, and that core genes are somewhat enriched for these trade-offs relative to accessory genes. [src: core_gene_tradeoffs] The enrichment is an odds ratio (OR) of 1.29, and the synthesis report gives the same figure. [src: conservation_fitness_synthesis, core_gene_tradeoffs] All of the evidence comes from laboratory conditions, which capture only a fraction of what bacteria face in nature, and FB condition types are biased toward experimental convenience rather than ecological relevance. [src: core_gene_tradeoffs] See [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation]] for the wider context.

## Trade-off genes and core enrichment

In the FB analysis, 25,271 genes (17.8%) are true trade-off genes, important (fit < -1) in some conditions and burdensome (fit > 1) in others. These genes are 1.29x more likely to be core (OR=1.29, p=1.2e-44). [src: core_gene_tradeoffs, discoveries] The synthesis report gives the same 1.29x figure for genes that are both important and burdensome depending on conditions. [src: conservation_fitness_synthesis]

Condition-specific effects point the same way. Genes tagged in specificphenotype for strong condition-specific effects are 77.3% core versus 70.3% for genes without specific phenotypes (OR=1.78, p=1.8e-97). [src: fitness_effects_conservation] The synthesis report states this as genes with strong specific phenotypes being 1.78x more likely to be core. [src: conservation_fitness_synthesis] The core gene trade-off report reads it as evidence that the conserved genome is functionally active. [src: core_gene_tradeoffs]

The "ephemeral niche gene" pattern is neutral overall but critical in one condition. It fits 4,450 genes (2.7%). It is more common in core genes (3.0%) than in auxiliary (1.7%) or singleton (1.6%) genes. [src: fitness_effects_conservation]

Core genes also have heavier tails than auxiliary genes in both the important (negative) and burdensome (positive) fitness directions. [src: fitness_effects_conservation]

## Core genes show more deletion benefit than accessory genes

Core genes are more likely than auxiliary genes to show positive fitness effects when deleted: 24.4% are ever beneficial versus 19.9% for auxiliary (OR=0.77 for auxiliary vs core). [src: fitness_effects_conservation] The discoveries digest reports p=5.5e-48 for this result. This runs counter to the expectation that accessory genes carry a cost, and the digest says it challenges the "streamlining" model of accessory genes as metabolic burdens. The discoveries digest also states that core genes are simultaneously more burdensome and more essential than accessory genes. [src: discoveries]

A related result limits any simple split by dispensability. Condition-specific phenotypes occur in 14.1% of costly+dispensable genes versus 16.7% of costly+conserved genes. [src: costly_dispensable_genes] See [[concepts/costly-but-conserved-genes-laboratory-burden-versus-conservation]].

## Proposed explanations

These are interpretations, not tests. The reports propose that core genes take part in more pathways with condition-dependent costs and benefits. [src: core_gene_tradeoffs, discoveries, fitness_effects_conservation] They also propose that core genes have more measurable or detectable condition-specific effects, perhaps because their pathways are well characterized. [src: fitness_effects_conservation] One digest says this would explain why core genes are both more burdensome and more essential than accessory genes. [src: discoveries]

## Related cases

- Metal fitness genes in the Pan-Bacterial Metal Fitness Atlas are 87.4% core (OR=2.08). This reverses the common assumption of accessory enrichment. [src: metal_fitness_atlas] It contradicts the initial H1a hypothesis, which was based on a prior DvH finding of 71.2% core for condition-specific heavy-metal genes. [src: metal_fitness_atlas] The report reads this as metal tolerance resting on core genome robustness. [src: metal_fitness_atlas] See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].
- The counter_ion_effects report notes that metal_fitness_atlas found genes important only for metals, not other stresses, to be less core. It suggests its own gene classification could refine that analysis. [src: counter_ion_effects]
- For DvH genes, 376 Field-core genes are 82.4% core (OR 1.46, false discovery rate q=0.026) and 292 Lab-other genes are 81.5% core (OR 1.37, q=0.073). [src: field_vs_lab_fitness]
- Antimicrobial resistance (AMR) gene knockouts show systematically higher fitness than non-AMR knockouts under non-antibiotic conditions, which the report reads as a metabolic burden. [src: amr_fitness_cost] Under any antibiotic, 57% of AMR genes become relatively more important when knocked out (Wilcoxon signed-rank p = 0.0001, N = 797). [src: amr_fitness_cost] The cofitness report proposes that AMR, flagellar and biosynthetic genes are all burdens under standard laboratory conditions. [src: amr_cofitness_networks] See [[concepts/antibiotic-dependent-fitness-flip-of-resistance-genes]].
- All 66 Latent Capability pathway-organism pairs become fitness-important under at least one condition type. [src: pathway_capability_dependency] The report reads this as showing that laboratory fitness is an incomplete proxy for natural selection. [src: pathway_capability_dependency]

## Tensions

- Core AMR genes appear less costly than non-AMR core genes. The amr_pangenome_atlas report calls this an exception to the core_gene_tradeoffs finding that core genes are more burdensome overall. [src: amr_pangenome_atlas] That finding rests on core genes showing more positive deletion effects and more trade-offs, which the report attributes to participation in more pathways. [src: discoveries, fitness_effects_conservation]
- Condition-specific does not mean niche-specific. Strongly condition-specific genes are more likely core, not more accessory, because core genes have more detectable effects. [src: conservation_fitness_synthesis] This limits any reading of these effects as niche adaptation.

## Caveats

- Laboratory conditions capture only a fraction of the conditions bacteria face in nature. [src: core_gene_tradeoffs]
- FB condition types are biased toward experimental convenience rather than ecological relevance. [src: core_gene_tradeoffs]
- "Burden" (fit > 1) may reflect trade-offs rather than true dispensability. [src: core_gene_tradeoffs]
- Whether organisms from more variable environments have more core trade-off genes remains open. [src: conservation_fitness_synthesis]

## Open Directions

- Test whether organisms from more variable environments carry more core trade-off genes. Connect laboratory fitness to AlphaEarth environmental data, as the synthesis report proposes.
- Control for detectability. Compare trade-off rates between core and accessory genes after matching on pathway membership and annotation depth. This would test whether the proposed explanation accounts for the 1.29x enrichment.
- Re-run the metal-specific versus general-stress split using the counter_ion_effects gene classification. This would reconcile the "less core" result with the 87.4% core result.
- Split trade-off genes by whether the burden condition is ecologically plausible. This would address the convenience bias in FB conditions.
