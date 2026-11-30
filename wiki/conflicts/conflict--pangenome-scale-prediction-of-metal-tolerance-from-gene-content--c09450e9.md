<!-- tension-hash: c09450e9c3e0a42f -->
# Gene content separating isolation environments versus bioleaching genera lacking group enrichment

Gene-content scores from metal fitness data are used to predict metal tolerance across species, as described in [[concepts/pangenome-scale-prediction-of-metal-tolerance-from-gene-content]]. Two findings seem to pull apart. Gene content separates isolation environments [src: bacdive_metal_validation], yet bioleaching genera as a group are not enriched after normalization [src: metal_fitness_atlas]. It matters because it is unclear whether the gene-content signal reflects a general property of metal-tolerant lineages or only the ecology of where organisms were isolated. The answer decides how far the scores can be trusted as a predictor.

## Evidence Sides

**Side A: gene content separates isolation environments**

- Gene content separates isolation environments [src: bacdive_metal_validation].
- The direction is a separation between environments. The TENSION text gives no figure, denominator or threshold for it, and none is supplied here.

**Side B: bioleaching genera as a group are not enriched after normalization**

- Bioleaching genera as a group are not enriched after normalization [src: metal_fitness_atlas]. This is a null result and is kept as a null.
- "After normalization" names the analysis condition. The TENSION text gives no significance threshold, test or denominator, so none is stated here.
- The concept context notes that individual specialist genera rank high even though the group is not enriched [src: metal_fitness_atlas].

## Possible Reconciliations

- **Hypothesis 1: different grouping units.** Isolation environment may be a better organizing variable than genus membership. Bioleaching genera may be too heterogeneous as a group, with the signal carried by a few specialists. This is untested.
- **Hypothesis 2: normalization removes shared signal.** Normalization may remove variation that the environment comparison retains. This would make the two results measure different things. This is untested.
- **Hypothesis 3: different prediction targets.** The two analyses may score different things, so the disagreement could reflect the analysis design rather than biology. This is untested.

None of these hypotheses is preferred here, and neither side is averaged into the other.

## Resolving Work

- Data: the gene-content scores and the isolation-environment labels. Method: repeat the environment comparison with and without normalization. Question: does the separation by isolation environment survive the normalization applied to the bioleaching comparison?
- Data: the bioleaching genus assignments. Method: state an explicit significance threshold and denominator, then test group enrichment. Question: is the null group result sensitive to that threshold?
- Data: scores for the individual specialist genera that rank high. Method: compare them against the rest of the group. Question: does a small subset explain the lack of group enrichment?
- Data: organisms with measured metal tolerance. Method: compare gene-content predictions with the measurements. Question: do the environment signal and the genus result both hold for measured tolerance?
- Data: organisms that fall in both a bioleaching genus and an isolation environment. Method: cross-tabulate the two labels. Question: how much do the two analyses overlap?
