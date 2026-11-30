---
type: "Concept"
description: "Covers how negative cross-validated R² in models predicting soil functional gene counts from environmental predictors should be diagnosed (distributional shift, outlier leverage, true unpredictability) and what it does or does not imply about a biological null; stops at the clay-shield test itself."
sources: ["summaries/amr_fitness_cost__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/soil_frontier_genomics__REPORT.md"]
---
# Interpreting negative out-of-sample R² in environmental predictive models

In the soil clay-shield analysis of [[summaries/soil_frontier_genomics__REPORT]], all three predictive model families achieve negative cross-validated (CV) R², meaning they predict worse than the training mean. [src: soil_frontier_genomics] The report says its diagnosis is incomplete. The evidence is a single report, so the page sets out how to diagnose the result and what it does and does not imply. It stops short of the clay-shield test itself.

## What the soil result shows

All predictive models in the soil analysis have negative out-of-sample R². [src: soil_frontier_genomics] Values are given per model family:

| Model | Out-of-sample R² |
|---|---|
| Soil & Climate | −0.205 ± 0.197 [src: soil_frontier_genomics] |
| Geochemical | −0.331 ± 0.071 [src: soil_frontier_genomics] |
| Industrial | −0.221 ± 0.042 [src: soil_frontier_genomics] |

The report suggests that functional potential is not predictable from the measured stressors at this scale, likely because of spatial autocorrelation, batch effects and unmeasured confounders. [src: soil_frontier_genomics] That is the report's explanation, not a measured result.

## Three candidate causes

The report names three causes that it has not distinguished. They are (a) train/test distributional shift from spatial autocorrelation within GroupKFold folds, (b) high-leverage outlier samples in test folds that dominate the mean squared error, and (c) genuine unpredictability of functional gene counts from the measured predictors at global scale. [src: soil_frontier_genomics]

The causes differ in what they imply. Only (c) supports a strong biological null. Causes (a) and (b) would indicate a modelling failure. Separating them is still pending and needs a rerun with spatial blocking. [src: soil_frontier_genomics]

## What it implies for the biological null

A negative R² alone does not establish that the biological effect is absent. The report concludes the clay shield hypothesis is not supported at global scale. Its shield-efficiency test gave a difference of 0.024 [95% CI: −0.423, 0.161] between low-clay (−0.268) and high-clay (−0.292) CV R². That is not significant, because the CI includes zero. Clay does not improve predictive accuracy in high-clay soils. Both results sit on models whose negative R² has not been diagnosed. [src: soil_frontier_genomics] See [[concepts/clay-content-as-a-protective-modifier-of-soil-microbial-functional-potential]] for the hypothesis.

## Related cautions on nulls and effect sizes

Other reports also qualify a null or a headline effect size.

- A pre-registered absolute-zero threshold was over-stringent at UniRef50 resolution because the null distribution itself is shifted. [src: gene_function_ecological_agora] The report recommends calibrating criteria against empirical negative-control or housekeeping baselines instead of absolute zero. [src: gene_function_ecological_agora] See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].
- In a cystic fibrosis formulation study, out-of-sample predictive power of metabolic features is estimated as closer to 15% than 27%. Metabolic overlap is still a significant predictor (p = 2.3×10⁻⁶), but the effect size should be read conservatively. [src: cf_formulation_design]
- Adding phenotype features to a taxonomy-based metal tolerance model lowered predictive power slightly (delta R² = −0.009). The report reads this as phenotypes being noisier proxies for taxonomy. [src: bacdive_phenotype_metal_tolerance]
- Simple gene presence/absence failed validation for predicting metal tolerance, and the report says a regulatory or expression-based model is needed. [src: metal_fitness_atlas] See [[concepts/genome-encoded-metal-resistance-repertoire-versus-phenotype-as-predictor-of-metal-tolerance]].
- Confidence intervals in the resistance-gene null do not exclude small effects. The report reads the null as absence of a substantial phylogenetically conserved association. [src: comprehensive_metal_ecology]
- Most Fitness Browser (FB) species have few genomes (median 9), which makes the ≥95% core threshold imprecise. The core-versus-accessory null should be read cautiously for species with <20 genomes. [src: amr_fitness_cost]
- Weak FB concordance does not mean features are non-mechanistic. Cross-genus gene presence and within-strain essentiality address different biological questions. [src: genotype_to_phenotype_enigma] See [[concepts/concordance-between-cross-genus-predictive-genes-and-within-strain-gene-fitness]].

## Open Directions

- Rerun the soil models with spatial blocking and compare against the current GroupKFold folds. This tests cause (a), distributional shift.
- Compute per-sample squared error and refit with the highest-leverage test samples removed. This tests cause (b), outlier leverage.
- Add an empirical baseline, such as a spatially blocked permutation or a training-mean predictor. This would show whether R² near −0.2 to −0.3 is distinguishable from pure unpredictability (cause c).
- Rerun the shield-efficiency comparison once the models are diagnosed, so the clay null rests on a model that works.
