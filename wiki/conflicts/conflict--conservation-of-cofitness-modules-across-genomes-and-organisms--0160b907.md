<!-- tension-hash: 0160b907349e0050 -->
# Module Family Breadth and Core Fraction: Ceiling Effect or Gene-Level Conservation?

This tension comes from [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]]. Module families recur across organisms, yet the number of organisms a family spans does not track how much of the family is core. The reports explain that null result in two ways: as a ceiling effect, or as evidence that conservation is a gene-level property. The two readings predict different things for how module genes should be studied, so the choice matters. If the ceiling reading holds, a gradient may be hidden. If the gene-level reading holds, module membership adds little to conservation beyond the genes themselves.

## Evidence Sides

**Side A: breadth is real, but it does not track core fraction, and a ceiling effect explains why**

- Many families span several organisms. [src: discoveries]
- Breadth does not track core fraction. This is a null result and is stated as such. [src: conservation_fitness_synthesis]
- The report attributes the null to a ceiling effect from the high baseline core rate. This is an interpretation of the null, not a separate measurement. [src: discoveries, module_conservation]

**Side B: the null reflects conservation as a gene-level property**

- The same null is also read as conservation being a gene-level property. Conservation is then a feature of individual genes, not of the module or the family. [src: module_conservation]
- This reading rests on the same absence of a breadth effect as Side A. The reports offer it as an interpretation, not as a direct test. [src: module_conservation]

## Possible Reconciliations

- **Hypothesis: both readings hold.** A high baseline core rate could compress any family-level gradient, while conservation is still set mostly by the individual gene. Nothing in the tension text tests this.
- **Hypothesis: the ceiling is specific to the core-fraction measure.** A measure with more dynamic range, such as co-inheritance of module genes, might show a breadth effect that core fraction cannot. This is untested.
- **Hypothesis: the null is not informative.** If the ceiling effect is real, the null cannot separate the two readings. Neither reading would then be preferred.

## Resolving Work

- Data: module families with their per-gene core status. Method: compare breadth against core fraction within a stratum of families that have a lower baseline core rate. Question: does a breadth gradient appear once the ceiling is relaxed?
- Data: the same families and a gene-level conservation score. Method: model family membership as a predictor after controlling for gene-level conservation. Question: does module membership explain conservation beyond the individual gene?
- Data: the co-inheritance analysis and the families that span several organisms. Method: test whether breadth predicts co-inheritance of module genes. Question: does breadth matter for a measure that is not limited by the core rate?
- Data: a null model with a matched baseline core rate. Method: simulate family breadth under pure gene-level conservation. Question: does the observed null match the prediction of the gene-level reading, the ceiling reading, or both?
