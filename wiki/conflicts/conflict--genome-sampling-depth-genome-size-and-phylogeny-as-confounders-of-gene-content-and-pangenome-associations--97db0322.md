<!-- tension-hash: 97db0322c6a45233 -->
# Genome-count correction: does it shrink or strengthen the pangenome openness association?

Two projects control for genome count when relating a gene-content measure to pangenome openness, and they report opposite directions. In the CAZyme (carbohydrate-active enzyme) report the association shrinks after the correction. In pathway_capability_dependency it strengthens. This matters because genome sampling depth is a recurring confounder in gene-content and pangenome analyses, and the direction of its effect decides how much each association can be trusted. The disagreement sits within [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Evidence Sides

**Controlling for genome count shrinks the association (CAZyme report)**

- Controlling for genome count shrinks the association to ρ = 0.101. [src: cazyme_pangenome_ecology]
- The control in the concept context is a partial correlation controlling for genome size and genome count, and the CAZyme-density correlation with cloud fraction is the quantity that dropped to ρ = 0.101. [src: cazyme_pangenome_ecology]
- In that analysis genome_count was a severe confound of cloud_fraction. [src: cazyme_pangenome_ecology]

**Controlling for genome count strengthens the association (pathway_capability_dependency)**

- Controlling for genome count strengthens the pathway–openness correlation to rho=0.530. [src: pathway_capability_dependency]
- The report interprets this as suppression by shared sampling confounds. [src: pathway_capability_dependency]

The two results come from separate projects with different controls, so they are not directly comparable. The CAZyme control also included genome size, which the other report's control, as given here, did not.

## Possible Reconciliations

- **Hypothesis: different confound structure.** Genome count may track the openness measure in one dataset, inflating the raw association. In the other it may track the gene-content measure in a way that masks the association. The sign of the correction would then follow from which variable genome count correlates with.
- **Hypothesis: different predictors.** CAZyme density and pathway variability may respond differently to sampling depth, so the two corrections need not agree.
- **Hypothesis: the added genome-size control matters.** Controlling for genome size alongside genome count in the CAZyme analysis may account for part of the shrinkage. This is untested here.

## Resolving Work

- Apply one identical partial-correlation protocol, with the same covariates, to both CAZyme density and pathway variability on the same species set. The question is whether the direction of the genome-count correction persists under a common method.
- Run the CAZyme analysis controlling for genome count only, then genome size only, then both. The question is how much of the shrinkage to ρ = 0.101 comes from each covariate.
- Run the pathway analysis with genome size added as a covariate. The question is whether rho=0.530 holds or changes.
- Subsample genomes to equal depth per species and recompute both associations. The question is whether the direction depends on sampling effort.
- Compare how genome count correlates with each predictor and with openness in each dataset. The question is whether suppression by shared sampling confounds, as the pathway report interprets it, explains the strengthening, and whether the CAZyme shrinkage reflects the opposite structure.
