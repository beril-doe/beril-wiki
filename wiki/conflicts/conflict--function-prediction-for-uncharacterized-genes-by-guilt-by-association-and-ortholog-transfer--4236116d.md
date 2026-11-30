<!-- tension-hash: 4236116df14c887d -->
# Module methods: low KO-level scores versus added predictions for essential and dark genes

Module methods score <1% at the KO level [src: fitness_modules], yet they add predictions for essential genes [src: discoveries] and dark genes [src: functional_dark_matter]. The disagreement is over how to read one output: as a KO-level assignment, where the score is <1%, or as process context, where the report says modules contribute [src: fitness_modules]. It matters because the choice of reading decides what a module-based prediction is taken to claim, and which genes it can be applied to. See [[concepts/function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer]].

## Evidence Sides

**Side A: module output scores <1% at the KO level [src: fitness_modules]**

- Module methods score <1% at the KO level. [src: fitness_modules]
- This is a KO-level result for module output. The tension text does not give a threshold or denominator beyond "at the KO level", so none is added here. [src: fitness_modules]

**Side B: module output still adds predictions for genes that other methods miss**

- Modules add predictions for essential genes. [src: discoveries]
- Modules add predictions for dark genes. [src: functional_dark_matter]
- The report reads module output as process context, not as KO assignment. [src: fitness_modules]
- The concept context says the module-based predictions are guilt-by-association inferences, not direct experimental validation. [src: functional_dark_matter]

The discoveries excerpt calls the KO-level result expected and informative. That is context for how the two sides relate. It does not settle which reading is right.

## Possible Reconciliations

- **Hypothesis: the two sides measure different things.** KO-level scoring tests specific molecular function, while the added predictions are process-level. If so, both statements can hold without either being revised. [src: fitness_modules]
- **Hypothesis: the added predictions for essential and dark genes carry process context only.** Under this reading they would not count as KO assignments. [src: discoveries] [src: functional_dark_matter]
- **Hypothesis: the dark-gene and essential-gene predictions differ in quality from the scored set.** The <1% score may not describe them. This is untested here. [src: fitness_modules]

## Resolving Work

- Data: module predictions for essential genes. Method: score them against a process-level reference instead of KO labels. Question: does process-level scoring support the added predictions? [src: discoveries]
- Data: module predictions for dark genes. Method: compare them with independent evidence such as operon, cross-species synteny or co-fitness. Question: do these layers agree with the module-based guilt-by-association inferences? [src: functional_dark_matter]
- Data: the module output scored at the KO level. Method: split the scored genes by whether they are essential, dark or annotated. Question: does the <1% KO-level result hold in each group? [src: fitness_modules]
- Data: modules versus ortholog transfer on the same genes. Method: check where module context covers genes that ortholog transfer does not. Question: what does each method add for essential genes? [src: discoveries]
