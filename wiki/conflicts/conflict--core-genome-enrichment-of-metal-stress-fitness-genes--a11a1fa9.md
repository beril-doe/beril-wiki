<!-- tension-hash: a11a1fa918caa637 -->
# Core-genome enrichment of metal-stress fitness genes: DvH low conservation versus atlas high conservation

Two analyses disagree about how conserved metal-stress fitness genes are in the pangenome. In DvH (Desulfovibrio vulgaris Hildenborough), 198 Heavy-metals genes are 71.2% core, below the 76.3% baseline [src: field_vs_lab_fitness], while the original atlas reports 87.4% core for metal-important genes [src: field_vs_lab_fitness, counter_ion_effects]. The atlas report ascribes the gap to gene selection. [src: metal_fitness_atlas] It matters because it decides whether metal resistance is mostly core or accessory biology. See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].

## Evidence Sides

**Side A: DvH Heavy-metals genes are less core**
- In DvH, 198 Heavy-metals genes are 71.2% core (OR 0.77, FDR q=0.14, FDR meaning false discovery rate). [src: field_vs_lab_fitness]
- The report calls heavy-metal resistance genes among the least conserved, below the 76.3% baseline. [src: field_vs_lab_fitness]
- The trend is not significant. [src: field_vs_lab_fitness]
- Core percentages across fitness thresholds -3.0, -2.0, -1.5 and -1.0 are 70.6%, 71.2%, 76.7% and 76.7%. [src: field_vs_lab_fitness]
- This is one organism. [src: field_vs_lab_fitness, counter_ion_effects]

**Side B: the atlas finds metal-important genes highly core**
- The core fraction of metal-important genes in the original atlas is 87.4%. [src: field_vs_lab_fitness, counter_ion_effects]
- The atlas report ascribes the gap to gene selection: the DvH set was condition-specific. [src: metal_fitness_atlas]

## Possible Reconciliations

- **Hypothesis: gene selection.** The DvH set was condition-specific, so it sampled a different gene population from the atlas set, as the atlas report proposes. [src: metal_fitness_atlas] This remains a hypothesis here.
- **Hypothesis: lack of power.** The DvH trend is not significant, so the 71.2% figure may not differ reliably from the 76.3% baseline. [src: field_vs_lab_fitness]
- **Hypothesis: organism specificity.** DvH is a single organism, so its pattern may not generalise. [src: field_vs_lab_fitness, counter_ion_effects]

None of these is preferred, and the two sides are not averaged.

## Resolving Work

- Data: DvH metal-important genes and the atlas gene set. Method: compare the two gene lists directly and measure their overlap. Question: does the condition-specific selection in DvH account for the gap?
- Data: the atlas gene set restricted to DvH. Method: recompute the core fraction against the 76.3% baseline. Question: does DvH stay below baseline when the atlas selection rules are used?
- Data: the DvH Heavy-metals genes at thresholds -3.0, -2.0, -1.5 and -1.0. Method: apply the same thresholds to the atlas genes. Question: does the threshold dependence (70.6%, 71.2%, 76.7%, 76.7%) appear in the atlas?
- Data: several organisms, each with condition-specific metal gene sets. Method: repeat the DvH analysis with FDR correction. Question: is the DvH shortfall repeatable beyond one organism?
- Data: DvH Heavy-metals genes split by mechanism. Method: compare efflux and metal-binding genes with others. Question: does gene function explain the low core fraction?
