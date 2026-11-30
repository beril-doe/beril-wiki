<!-- tension-hash: 47afc9ec820c38dc -->
# Gene Count as Tolerance Predictor Versus Failed Repertoire Validation Against Metal Fitness

The disagreement concerns whether gene content can predict metal tolerance across bacteria. One project reports that gene count explains more tolerance variance than phenotype or taxonomy [src: bacdive_phenotype_metal_tolerance]. Another reports that repertoire prediction failed validation against metal fitness [src: metal_fitness_atlas]. It matters because pangenome-scale prediction of tolerance from genomes would be useful only if it holds against measured outcomes. The first result rests on genome-based scores [src: bacdive_phenotype_metal_tolerance]. See [[concepts/pangenome-scale-prediction-of-metal-tolerance-from-gene-content]] for the wider context.

## Evidence Sides

**Side A: gene count carries the tolerance signal**

- Gene count explains more tolerance variance than phenotype or taxonomy [src: bacdive_phenotype_metal_tolerance].
- This result rests on genome-based scores, not on measured tolerance [src: bacdive_phenotype_metal_tolerance].

**Side B: repertoire prediction failed validation**

- Repertoire prediction failed validation against metal fitness [src: metal_fitness_atlas].
- This is a failed validation, not a measured positive result for the repertoire approach [src: metal_fitness_atlas].

The TENSION text gives no figures for either side. Neither side is preferred here, and the two are not averaged.

## Possible Reconciliations

- **Hypothesis: different targets.** Side A explains variance in genome-based scores. Side B tests against metal fitness. The two may be measuring different things, so both could hold.
- **Hypothesis: circularity of scores.** Genome-based scores may be built from gene content. Gene count would then explain them well without predicting measured fitness.
- **Hypothesis: variance versus prediction.** Explaining variance across species may not carry over to predicting fitness for a single organism.

## Resolving Work

- Data: measured tolerance or fitness for the same species that have genome-based scores. Method: compare gene-count prediction against both the scores and the measurements. Question: does the advantage over phenotype and taxonomy survive when the outcome is measured?
- Data: the metal fitness validation set used in the failed repertoire prediction. Method: rerun the repertoire prediction with the genome-based score as the target. Question: does the failure come from the target or from the predictor?
- Data: gene-count and taxonomy features across species. Method: variance partitioning that holds taxonomy fixed. Question: does gene count add information beyond lineage?
- Data: genome-based scores and their input gene sets. Method: check whether score construction overlaps with the gene-count predictor. Question: is the variance explained partly circular?
