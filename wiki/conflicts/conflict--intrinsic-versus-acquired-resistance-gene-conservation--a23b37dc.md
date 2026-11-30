<!-- tension-hash: a23b37dccd6edcf0 -->
# Weaker Signal for Core AMR Genes Versus a Core-Fraction Signal in Genera: A Tension in Resistance Gene Conservation

Two projects give seemingly opposed readings of how strongly phylogeny tracks resistance genes. In one, intrinsic (core) AMR (antimicrobial resistance) genes show weaker phylogenetic signal than putatively acquired genes, which is counter-intuitive. In the other, a Pagel's λ test on genera points the other way, with the core fraction carrying the strongest signal. This matters because the concept page [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]] reads core, vertically inherited genes as intrinsic and accessory genes as horizontally acquired. If signal strength is used to separate the two, the two tests need to be understood first.

## Evidence Sides

**Side A: core genes carry weaker signal than non-core genes**

- Median Mantel r is 0.117 for core genes and 0.222 for non-core genes (paired t-test: t = -8.35, p = 7.0e-16, n = 489). [src: amr_strain_variation]
- The report says near-universal core genes have near-zero Jaccard distances and little variance, which suppresses distance-based metrics. This artifact partly explains the lower signal, independent of biology. [src: amr_strain_variation]

**Side B: the core fraction in genera carries the strongest signal**

- The Pagel's λ result for core fraction in genera points the other way, with the core fraction carrying the strongest signal. [src: microbeatlas_metal_ecology]
- The two tests use different units, so they are not directly comparable. [src: microbeatlas_metal_ecology]

Neither side is a null result. The disagreement is one of direction, and the units differ between the sides.

## Possible Reconciliations

- **Hypothesis: the variance artifact.** Core genes that are near-universal have little variance, which suppresses Mantel-type distance metrics, so the lower Mantel r may reflect the metric and not biology. [src: amr_strain_variation] This would not by itself explain why the λ result runs the other way.
- **Hypothesis: different units answer different questions.** Mantel r on gene-content distances and Pagel's λ on core fraction in genera measure different quantities, so both may hold at once. [src: microbeatlas_metal_ecology]
- **Hypothesis: a mixed explanation.** The artifact explains only part of the lower core signal, as the report says. [src: amr_strain_variation] Any remaining difference would need a biological explanation, which no source in this tension supplies.

## Resolving Work

- Data: the AMR gene sets from amr_strain_variation. Method: re-run the core versus non-core comparison with a metric that does not depend on variance, such as one that is robust to near-universal genes. Question: does the core signal stay weaker than the non-core signal once the artifact is removed?
- Data: the genus-level core fraction from microbeatlas_metal_ecology. Method: compute a Mantel-type statistic on the same units used for Pagel's λ. Question: does the core fraction still carry the strongest signal?
- Data: the same species or genera scored in both projects. Method: compute both statistics side by side on shared units. Question: do the two tests disagree in direction on matched data?
- Data: the 489 species in the paired comparison. Method: stratify by how near-universal each core gene is and compare signal across strata. Question: how much of the lower core signal tracks low variance?
- Data: the concept page's core versus accessory labels. Method: check whether the labels agree with signal strength per gene. Question: is signal strength a valid way to separate intrinsic from acquired genes?
