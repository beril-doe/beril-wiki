<!-- tension-hash: d09d2da1e011ed5c -->
# Genome-Size Control and Niche Breadth: Does the Association Collapse or Persist?

Two projects test whether a gene-content trait still tracks niche breadth once genome size is controlled, and they report different outcomes. The PHB (polyhydroxybutyrate) niche-breadth association collapses after genome-size control [src: phb_granule_ecology]. The metal-type niche-breadth effect remains significant after it [src: microbeatlas_metal_ecology]. The two analyses use different predictors. This matters because genome size, genome counts and phylogeny can each create or hide associations between gene content and ecology, as the parent concept describes: [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Evidence Sides

**Association collapses after genome-size control (PHB)**

- The PHB niche-breadth association collapses after genome-size control, with partial rho = -0.047 [src: phb_granule_ecology].
- Genome size explained most of the PHB–niche breadth association, while the environmental enrichment of PHB survived genome-size stratification [src: phb_granule_ecology].
- The predictor here is PHB, and the outcome is niche breadth.

**Association remains after genome-size control (metal type)**

- The metal-type niche-breadth effect remains significant after genome-size control [src: microbeatlas_metal_ecology].
- The bacterial metal-type effect on niche breadth survived rarefaction, genome-count covariates and genome-size covariates [src: microbeatlas_metal_ecology].
- The predictor here is metal type, and the outcome is niche breadth.

The evidence comes from separate projects with different controls, so the results are not directly comparable. Neither result is averaged with the other or preferred over it.

## Possible Reconciliations

- **Hypothesis: the predictors differ in how closely they track genome size.** PHB may be more entangled with genome size than metal type is. Both results could then hold, each for its own predictor.
- **Hypothesis: the controls differ.** The metal analysis used rarefaction, genome-count covariates and genome-size covariates [src: microbeatlas_metal_ecology]. The PHB analysis used partial correlation and genome-size stratification [src: phb_granule_ecology]. The different outcomes could partly reflect these different procedures.
- **Hypothesis: the two analyses answer different questions.** Each project may ask about a different kind of association, so the two outcomes may not conflict.

## Resolving Work

- Data: the PHB and metal-type predictors for the same set of taxa. Method: apply the same genome-size control to both. Question: does the difference in outcome persist under identical controls?
- Data: the metal-type niche-breadth data. Method: partial correlation with genome size, as in the PHB analysis. Question: does the metal-type effect remain significant under that control?
- Data: the PHB data. Method: rarefaction plus genome-count and genome-size covariates, as in the metal analysis. Question: does the PHB association still collapse?
- Data: genome size and both predictors. Method: quantify the overlap between each predictor and genome size. Question: is PHB more strongly confounded with genome size than metal type?
- Data: both projects' outputs. Method: add a phylogeny-aware model to each. Question: do the conclusions change once phylogeny is controlled in both?
