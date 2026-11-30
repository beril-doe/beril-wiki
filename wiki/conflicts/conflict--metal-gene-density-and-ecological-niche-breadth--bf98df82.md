<!-- tension-hash: bf98df8217f6803c -->
# Metal-Gene Density and Type Diversity as Predictors of Niche Breadth: A Tension

Two reports relate metal-related genes to ecological niche breadth, but they use different predictors. One finds that density per Mb is negatively associated with breadth [src: comprehensive_metal_ecology]. The other finds that metal type diversity predicts breadth and that gene count does not [src: microbeatlas_metal_ecology]. The question matters because "more metal genes" can mean different quantities, and the choice of quantity may change what one concludes about metal-gene investment and ecological range. See [[concepts/metal-gene-density-and-ecological-niche-breadth]].

## Evidence Sides

**Density per Mb is negatively associated with breadth**

- Per-megabase density of metal-processing genes is negatively associated with genus niche breadth, and the pre-registered hypothesis is confirmed [src: comprehensive_metal_ecology].
- Density explains only a small fraction of niche-breadth variance [src: comprehensive_metal_ecology].
- Replication is uneven: archaea and an Australia-only panel are not significant [src: comprehensive_metal_ecology]. This is reported as lack of significance, not as established absence of an effect.

**Metal type diversity predicts breadth; gene count does not**

- The other report uses metal type diversity rather than gene density as its predictor [src: microbeatlas_metal_ecology].
- It finds that metal type diversity predicts breadth and that gene count does not [src: microbeatlas_metal_ecology].
- The text provided for this tension does not state the direction of the type-diversity association, so this page does not assign one.

## Possible Reconciliations

- **Hypothesis: the predictors capture different properties.** Density per Mb and type diversity are different predictors, so each may relate to breadth differently. This is untested here.
- **Hypothesis: the studies differ in design.** The reports use different predictors, and differences in other choices, such as genus sets or breadth definitions, could contribute. The TENSION does not establish this.
- **Hypothesis: density and diversity are partly separable.** A model containing both predictors might show whether each carries independent information about breadth.

None of these hypotheses favours either report, and neither result is averaged into the other.

## Resolving Work

- Data: genus-level density per Mb, metal type diversity and gene count for the same genera. Method: fit all three predictors in one phylogenetically controlled model. Question: does each keep its association with breadth when the others are included?
- Data: the genus set from the density report. Method: compute type diversity for those genera and repeat the analysis. Question: does the type-diversity result hold on that genus set?
- Data: the genus set from the type-diversity report. Method: compute density per Mb and repeat the analysis. Question: does the negative density association appear there?
- Data: archaea and the Australia-only panel. Method: compare effect sizes and uncertainty for density and for type diversity. Question: is the lack of significance a power problem or a real difference?
- Data: the two reports' niche-breadth definitions. Method: recompute both predictors against a single common breadth measure. Question: does the direction of each association depend on how breadth is defined?
