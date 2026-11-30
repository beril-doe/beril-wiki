<!-- tension-hash: d53ec169734e7235 -->
# Core AMR Genes: Less Costly Than Other Core Genes, or an Exception to Core-Gene Burden?

The concept [[concepts/condition-dependent-fitness-trade-offs-of-core-versus-accessory-genes]] holds that core genes are more burdensome overall. A separate report finds that core AMR genes appear less costly than non-AMR core genes. The disagreement matters because it asks whether the general claim about core genes holds for every class of core gene.

## Evidence Sides

**Side A: core genes are more burdensome overall**

- The finding is that core genes are more burdensome overall. It rests on core genes showing more positive deletion effects and more trade-offs. The report attributes this to participation in more pathways. [src: discoveries, fitness_effects_conservation]

**Side B: core AMR genes are an exception**

- Core AMR genes appear less costly than non-AMR core genes. [src: amr_pangenome_atlas]
- The amr_pangenome_atlas report calls this an exception to the core_gene_tradeoffs finding that core genes are more burdensome overall. [src: amr_pangenome_atlas]

## Possible Reconciliations

- **Hypothesis: AMR is a distinct subclass.** Core AMR genes may take part in fewer pathways than other core genes. If the pathway-participation explanation holds, they would then show fewer trade-offs. The input does not test this.
- **Hypothesis: the two sides measure different things.** The general finding is framed as positive deletion effects and trade-offs. The AMR statement is framed as apparent cost. These may not be the same quantity, and the input does not establish that they are.
- **Hypothesis: the exception is a matter of scale.** The AMR comparison may cover a small subset of the core genes. The overall pattern could then remain intact while the subset differs. The input does not test this either.

None of these hypotheses is supported by direct evidence in the tension. Neither side is preferred here.

## Resolving Work

- Data: Fitness Browser deletion effects for core genes, split into AMR and non-AMR. Method: compare the fraction with positive deletion effects and the trade-off counts in each group. Question: does the AMR exception appear when both classes are measured with the same metric?
- Data: pathway membership for core AMR and non-AMR core genes. Method: test whether the number of pathways a gene participates in explains the difference. Question: does pathway participation account for the apparent lower cost of core AMR genes?
- Data: the core-versus-accessory trade-off comparison. Method: recompute it with core AMR genes removed and then with them included. Question: does the general core-gene burden depend on the AMR class?
- Data: the evidence behind the amr_pangenome_atlas statement. Method: trace which measurement supports "less costly". Question: is it the same kind of knockout evidence used for the general finding?
