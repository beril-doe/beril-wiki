<!-- tension-hash: 3e2ee62505739345 -->
# Stress Dominance Versus Stress Depletion Among Dark Genes

The disagreement concerns the role of stress in the condition-specific fitness of dark genes, as covered in [[concepts/condition-specific-fitness-of-dark-genes]]. One project reports that stress dominates among dark genes with strong effects. Another reports that truly dark genes are depleted in stress relative to annotation-lag genes. The two statements use different gene sets and different comparisons, so it is unclear whether they conflict or describe different slices of the same data. The answer matters for deciding which conditions to use when prioritizing unknown genes for follow-up.

## Evidence Sides

**Side A: stress dominates among strong-effect dark genes**

- The claim is that stress dominates among dark genes with strong effects [src: functional_dark_matter].
- The comparison set is dark genes with strong effects. The tension text gives no baseline, denominator or numeric threshold beyond "strong effects" and no figures for this claim [src: functional_dark_matter].
- The tension text gives no null result for this side.

**Side B: truly dark genes are depleted in stress**

- The claim is that truly dark genes are depleted in stress relative to annotation-lag genes [src: truly_dark_genes].
- The direction is depletion. The comparison is truly dark genes against annotation-lag genes [src: truly_dark_genes].
- The tension text gives no figures or threshold for this claim.

## Possible Reconciliations

- **Hypothesis: different gene populations.** The first claim concerns dark genes with strong effects. The second concerns truly dark genes versus annotation-lag genes. Stress could dominate in the first set while truly dark genes are still relatively depleted within it. This is untested here.
- **Hypothesis: different reference groups.** "Dominates" and "depleted relative to" may use different baselines. Neither can be compared until the baselines are stated.
- **Hypothesis: annotation-lag genes carry the stress signal.** If annotation-lag genes make up much of the strong-effect set, they could drive the stress dominance. This needs a direct overlap analysis.

## Resolving Work

- **Data:** the strong-effect dark gene set from functional_dark_matter, split by the truly dark versus annotation-lag labels from truly_dark_genes. **Method:** cross-tabulate condition class by label. **Question:** does stress dominate within each label, or only in one?
- **Data:** the condition annotations used by both projects. **Method:** compare how each project defines stress and other condition classes. **Question:** do "stress" and the strong-effect criterion mean the same in both?
- **Data:** a shared background of all dark genes. **Method:** test enrichment and depletion against that common baseline. **Question:** is the direction of the stress effect stable when the denominator is the same?
- **Data:** operon context and polar-effect flags noted in the concept page. **Method:** repeat the comparison with and without genes affected by polar effects. **Question:** do polar effects change the stress pattern for either side?
