<!-- tension-hash: b6baa6e743958eb1 -->
# Gene Count as Predictor: Genome-Derived Tolerance Score Versus Niche Breadth

Two projects report different results for gene-based predictors, but for different outcomes. The BacDive models predict a genome-derived metal tolerance score, and gene count is a strong predictor there. [src: bacdive_phenotype_metal_tolerance] The niche-breadth PGLS predicts breadth, and total gene cluster count and core fraction do not predict it. [src: microbeatlas_metal_ecology] This is a contrast across outcomes, not a direct disagreement about one outcome. It matters because it affects whether a larger gene repertoire can be treated as evidence of metal-related success. The concept page [[concepts/genome-encoded-metal-resistance-repertoire-versus-phenotype-as-predictor-of-metal-tolerance]] frames the wider question of what predicts a genome-based metal tolerance score.

## Evidence Sides

**Side A: gene count predicts the genome-derived tolerance score (BacDive models)**

Gene count is a strong predictor in the BacDive models. [src: bacdive_phenotype_metal_tolerance] The concept context adds that metal resistance gene count adds the most predictive power beyond taxonomy, and phenotypes add nothing beyond taxonomy. [src: bacdive_phenotype_metal_tolerance] The evidence comes mainly from one project's phylogenetically blocked models. Every score is genome-derived, so the results are not direct tolerance measurements. [src: bacdive_phenotype_metal_tolerance]

**Side B: total gene cluster count and core fraction do not predict niche breadth (niche-breadth PGLS)**

In the niche-breadth PGLS, total gene cluster count and core fraction do not predict breadth. [src: microbeatlas_metal_ecology] This is a null result for those two predictors only. The outcome is niche breadth, not a tolerance score.

## Possible Reconciliations

- **Hypothesis: the outcomes differ.** A genome-derived tolerance score and ecological niche breadth may respond differently to repertoire size, so both results can hold at once.
- **Hypothesis: the predictors differ.** The BacDive result concerns gene count, and the PGLS null concerns total gene cluster count and core fraction. These may not measure the same quantity.
- **Hypothesis: the model designs differ.** The BacDive models and the PGLS may control for phylogeny in different ways, which could change which predictors retain signal.

## Resolving Work

- Fit the BacDive-style phylogenetically blocked models with niche breadth as the outcome. Question: does gene count predict breadth when the outcome matches the PGLS?
- Fit the niche-breadth PGLS with the genome-derived tolerance score as the outcome. Question: do total gene cluster count and core fraction predict that score?
- Compare how each project defines its gene count and gene cluster predictors on shared species. Question: do they measure the same quantity?
- Compare the phylogenetic controls of the two analyses on shared species. Question: does the choice of control change which predictors keep signal?
- Where direct tolerance measurements exist, compare them with the genome-derived scores. Question: does gene count predict measured tolerance, not only the score?
