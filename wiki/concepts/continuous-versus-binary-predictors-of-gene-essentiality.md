---
type: "Concept"
description: "Comparison of continuous fitness, aggregated essentiality fraction and protein expression level as predictors of knockout essentiality by ROC AUC; stops at integration methods."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md"]
---
# Continuous versus binary predictors of gene essentiality

In Acinetobacter baylyi ADP1, continuous fitness predicts knockout essentiality better than the aggregated essentiality fraction. Fitness reached ROC AUC 0.70-0.73, and the essentiality fraction reached AUC 0.34-0.40. Log2 protein expression, measured in minimal media only, scored AUC 0.743. [src: adp1_triple_essentiality] The evidence comes from one organism and one report, [[summaries/adp1_triple_essentiality__REPORT]], with a supporting interpretive framing from [[summaries/adp1_deletion_phenotypes__REPORT]]. A separate report adds a caveat that binary KO presence/absence omits kinetics and expression. [src: genotype_to_phenotype_enigma] ROC is receiver operating characteristic, AUC is area under curve, and KO is KEGG ortholog.

## Predictors compared

All three predictors are continuous values, but they measure different things. TnSeq (transposon sequencing) fitness is a continuous measure of growth-rate cost. Essentiality fraction is the fraction of conditions with a fitness defect, aggregated across conditions. Its distribution is highly skewed toward zero, with mean=0.026 and median=0.0. Proteomics is log2 expression averaged across 7 Acinetobacter strains, a measure of expression requirement. Fitness was multiplied by -1 so that a higher value predicts essentiality. [src: adp1_triple_essentiality]

| Predictor | Media | ROC AUC | Genes |
|---|---|---|---|
| Fitness (inverted) | Rich | 0.700 | 1,933 [src: adp1_triple_essentiality] |
| Fitness (inverted) | Minimal | 0.725 | 2,011 [src: adp1_triple_essentiality] |
| Proteomics (log2) | Minimal | 0.743 | 2,288 [src: adp1_triple_essentiality] |
| Essentiality fraction | Rich | 0.344 | 1,933 [src: adp1_triple_essentiality] |
| Essentiality fraction | Minimal | 0.403 | 2,011 [src: adp1_triple_essentiality] |

The report calls fitness the best TnSeq predictor in both media types (AUC=0.70-0.73). In its refined analysis, it found that essentiality fraction performed worse than random. It calls proteomics the best overall continuous predictor, comparable to fitness and better than flux balance analysis (~60-70% accuracy). The direct comparison is fitness against essentiality fraction, which use the same gene counts within each medium. Proteomics covers a different gene set (2,288 genes) and only minimal media, so its AUC is not strictly like-for-like with the others. [src: adp1_triple_essentiality]

## Why the essentiality fraction fails

The fraction scores worse than random (AUC<0.5), and the report suggests it measures something orthogonal to lethality. Two explanations are offered. The fraction aggregates across too many diverse conditions, and fitness captures growth cost more directly. Fitness captures the magnitude of growth cost, which the report says correlates with lethality better than the fraction of conditions with any defect. These are the report's suggestions, not tested mechanisms. The report advises that condition-matched comparisons are more informative. It recommends continuous fitness scores, not binary classifications, as the primary TnSeq metric. [src: adp1_triple_essentiality]

## Expression as a predictor

Essential genes are more highly expressed. Proteomics correlates strongly with essentiality (r=0.35, AUC=0.74), and essential genes are expressed 6.5-fold higher. In minimal-media proteomics (N=2,288 genes), essential genes (n=464) had mean log2 expression 28.43 ± 2.94 and dispensable genes (n=1,824) had 25.73 ± 2.96. The difference is 2.70 log2 units, or 6.5-fold, with a [[entities/mann-whitney-u-test|Mann-Whitney U test]] p = 9.91×10⁻⁵⁹. Expression correlated with essentiality at Pearson r = 0.345 and Spearman ρ = 0.338. The report reads this as independent validation of essentiality along an expression axis. The report discusses this proteomics result as bearing on knockout essentiality. The report explains the pattern by saying essential functions need robust expression and dispensable genes can work at lower levels. It also says expression reflects functional importance independent of growth or fitness. An AUC of 0.743 is described as fair-to-good, so expression is a moderate predictor. [src: adp1_triple_essentiality]

## Integration

The report proposes a machine-learning predictor that combines flux balance analysis, fitness and proteomics, and says it may outperform any single method. [src: adp1_triple_essentiality] That proposal is untested here.

## Continuous versus binary framing

The report concludes that both ADP1 studies show continuous growth or fitness metrics capture biology that binary classifications miss. [src: adp1_triple_essentiality] The deletion-phenotype report supports this from another angle. It finds that gene essentiality varies continuously across conditions rather than forming discrete functional categories. It reads this as supporting the "adaptive flexibility" framework of Guzman et al. (2018), which argues that binary classifications miss condition-dependent effects. [src: adp1_deletion_phenotypes] See [[concepts/continuous-versus-discrete-structure-of-condition-dependent-gene-essentiality]] for that question.

The genotype-to-phenotype report ([[summaries/genotype_to_phenotype_enigma__REPORT]]) gives a related caveat for binary predictors. It says growth rate depends on enzyme kinetics, expression levels and ribosome efficiency, none of which binary KO presence/absence captures. [src: genotype_to_phenotype_enigma] Separately, the ADP1 proteomics result shows expression is associated with essentiality (AUC=0.74). [src: adp1_triple_essentiality] The two reports address different questions, and neither tests the other's point.

## Open Directions

- Evaluate fitness, essentiality fraction and expression on one shared gene set, so the AUC values compare directly, since the gene counts differ across rows.
- Build the combined predictor the report proposes, using flux balance analysis, fitness and proteomics, and test it against each single predictor with cross-validation.
- Compute the essentiality fraction on condition-matched subsets, to test whether mixing diverse conditions explains its below-random AUC.
- Test whether expression adds predictive power beyond fitness, for example by adding it to a fitness-only model.
- Repeat the comparison in another organism, since all results here come from ADP1.
