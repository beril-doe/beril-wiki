---
type: "Concept"
description: "Whether FBA class or flux predicts quantitative mutant growth defects among genes dispensable by TnSeq, including threshold sensitivity and per-carbon-source correlations; stops at lethality calls."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md"]
---
# Metabolic model prediction of growth defects among dispensable genes

The evidence comes from one organism and one report. The null result held across the Q10–Q35 growth-defect thresholds. Per-carbon-source flux correlations were weak and mixed in sign, from ρ = -0.257 on asparagine to ρ = +0.246 on glucarate. [src: adp1_triple_essentiality] See [[entities/flux-balance-analysis]] and [[summaries/adp1_triple_essentiality__REPORT]].

## The central null result

FBA class was not significantly associated with growth-defect status among 478 triple-covered genes (chi-squared = 0.93, p = 0.63, 2 df). The original study found the same: FBA does not predict growth defects among TnSeq-dispensable genes (p=0.63). FBA essentiality class does not capture mutant growth defects (p=0.63). All 478 genes with TnSeq, FBA and growth data are TnSeq-dispensable on minimal media, so the analysis covers growth effects among dispensable genes only. The Kruskal-Wallis test on mean growth rates across FBA classes was also non-significant (H = 1.67, p = 0.43). The report concludes that FBA does not predict growth defects among TnSeq-dispensable genes, and that growth-defect rates are uniform (~70-73%) across FBA classes. [src: adp1_triple_essentiality]

Defect rates by FBA class:

| FBA class | Genes with growth defects |
|---|---|
| FBA-essential | 73.1% (57/78) [src: adp1_triple_essentiality] |
| FBA-variable | 73.5% (150/204) [src: adp1_triple_essentiality] |
| FBA-blocked | 69.4% (136/196) [src: adp1_triple_essentiality] |

Because every triple-covered gene is TnSeq-dispensable, the "discordant" genes are the 78 FBA-essential ones. Of these, 57/78 (73%) show growth defects, which matches the background rate of 72% across all 478 genes. The other 21/78 (27%) grow normally, which the report calls FBA over-prediction. Among FBA-blocked genes, 136/196 (69%) show growth defects, which the report calls under-prediction. The remaining 60/196 (31%) grow normally, consistent with FBA. The report concludes that growth measurements do not differentially validate FBA-essential against FBA-blocked predictions. [src: adp1_triple_essentiality]

## Why FBA class cannot rank growth

The report gives a structural reason. Among dispensable genes, growth rates vary from 10% to 100% of wild-type. A gene with 95% wild-type growth and one with 5% are both "dispensable", and FBA cannot distinguish them. The report attributes this variation to condition-specific pathway usage, not core essentiality. It states that FBA gives no growth-rate information within the non-lethal space. Neither FBA class nor TnSeq essentiality captures this variation. [src: adp1_triple_essentiality]

A separate report states that a requirement it describes was not predicted by the ADP1 FBA model and has not been systematically documented. [src: aromatic_catabolism_network] In the explorer database, 20% of genes (177/866) change FBA flux class between rich and minimal media. FBA flux covers only 15% of genes, the sparsest modality, which limits that concordance analysis to 866 genes. [src: acinetobacter_adp1_explorer] Related: [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]].

## Threshold sensitivity

The null result held from Q10 to Q35. Q25 is the standard choice. The Q25 threshold flags ~25% of genes per condition, so aggregating "any defect" over 8 conditions gives a high background rate by design. The expected rate is 1 − 0.75⁸ = 90% if conditions were independent, against 72% observed. The report attributes the gap to positive inter-condition correlation. [src: adp1_triple_essentiality]

| Threshold | Any defect | Essential | Variable | Blocked | chi-squared p |
|---|---|---|---|---|---|
| Q10 | 41% | 41% | 42% | 41% | 0.985 [src: adp1_triple_essentiality] |
| Q15 | 56% | 55% | 57% | 55% | 0.887 [src: adp1_triple_essentiality] |
| Q20 | 65% | 65% | 68% | 62% | 0.405 [src: adp1_triple_essentiality] |
| Q25 | 72% | 73% | 74% | 69% | 0.629 [src: adp1_triple_essentiality] |
| Q30 | 77% | 79% | 79% | 73% | 0.313 [src: adp1_triple_essentiality] |
| Q35 | 82% | 85% | 85% | 77% | 0.058 [src: adp1_triple_essentiality] |
| Q40 | 85% | 90% | 88% | 81% | 0.048 [src: adp1_triple_essentiality] |

Only at Q40 did a marginal association appear (p = 0.048). The report attributes it to a slight divergence between FBA-essential and FBA-blocked defect rates (90% vs 81%). [src: adp1_triple_essentiality] See also [[concepts/calibration-of-fitness-phenotype-thresholds-against-genome-background]].

## Per-carbon-source flux correlations

Correlations between FBA flux and measured mutant growth are weak overall (ρ = -0.26 to +0.25). The sign is not consistent across conditions: most sources are negative, while glucarate is positive. [src: adp1_triple_essentiality]

| Carbon source | n genes | Spearman ρ | p |
|---|---|---|---|
| Glucose | 387 | -0.021 | 0.677 (no correlation) [src: adp1_triple_essentiality] |
| Acetate | 352 | -0.153 | 0.004 (weak negative) [src: adp1_triple_essentiality] |
| Asparagine | 286 | -0.257 | <0.001 (strongest) [src: adp1_triple_essentiality] |
| Butanediol | 137 | -0.145 | 0.092 (non-significant trend) [src: adp1_triple_essentiality] |
| Glucarate | 127 | +0.246 | 0.005 (positive) [src: adp1_triple_essentiality] |
| Lactate | 135 | -0.160 | 0.065 (non-significant trend) [src: adp1_triple_essentiality] |

The report reads the negative asparagine correlation as expected, since higher flux through a gene implies a greater growth impact when it is deleted. The positive glucarate correlation is opposite to prediction. The report suggests condition-specific model inaccuracies. [src: adp1_triple_essentiality] Related: [[concepts/condition-specific-fitness-correlation-across-carbon-sources]].

## Implications

The report concludes that for dispensable genes FBA cannot predict growth defects. It recommends growth assays on specific carbon sources. It also concludes that growth measurements provide genuinely independent information and are not an FBA tie-breaker. It proposes testing continuous FBA flux, with linear or rank regression against growth rate, instead of binary class. It also proposes condition-specific FBA simulations that match the FBA carbon source to each growth assay. [src: adp1_triple_essentiality]

## Tensions

- The report treats the Q10–Q35 null as robust, but Q40 gives p = 0.048. [src: adp1_triple_essentiality]

## Open Directions

- Regress continuous FBA flux on growth rate across all dispensable genes, to test whether flux carries information that binary class lacks.
- Run FBA with the carbon source matched to each assay, and check whether the glucarate sign reversal disappears.
- Compare the class-level test with the per-carbon-source correlations on the same gene sets, to see whether weak per-condition flux signals survive class-level grouping.
- Repeat the analysis on organisms with a larger TnSeq-essential subset, since all 478 triple-covered ADP1 genes are dispensable.
- Expand FBA flux coverage beyond 15% of genes to raise the number of genes in the comparison.
