---
type: "Method"
description: "Gradient-boosted tree learner used for all growth-prediction models, with heavy regularization for the 46K-pair corpus."
sources: ["summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md"]
aliases: ["GBDT", "LightGBM"]
---
# LightGBM gradient-boosted decision trees

This page covers LightGBM gradient-boosted decision trees (GBDT, gradient boosted decision tree). The ENIGMA genotype-to-phenotype report uses LightGBM for all its models. [src: genotype_to_phenotype_enigma] The IBD phage-targeting report uses it to classify ecotypes. [src: ibd_phage_targeting] The evidence is configuration detail plus two AUC (area under curve) values, each from a single report.

## Key facts

- The ENIGMA genotype-to-phenotype report uses LightGBM v4.6 for all models, with regularization tuned for the 46K-pair corpus. [src: genotype_to_phenotype_enigma] See [[summaries/genotype_to_phenotype_enigma__REPORT]].
- The report chose GBDT because growth phenotype depends on non-linear gene interactions (epistasis, threshold effects, condition-dependent gene importance). It states that linear models underestimate the contribution of specific KOs (KEGG orthologs) because they cannot capture interactions between gene presence and condition type. [src: genotype_to_phenotype_enigma]
- GBDT handles the 4,293-dimensional binary feature space through tree splits, with no dimensionality reduction. [src: genotype_to_phenotype_enigma]

## ENIGMA hyperparameters

The report writes the feature count as 4,300 in the feature_fraction setting and as 4,293 dimensions in its description of the feature space. [src: genotype_to_phenotype_enigma] The claims do not say how the two figures relate, and this page does not reconcile them.

| Setting | Purpose stated in the report |
|---|---|
| num_leaves=31, min_data_in_leaf=20 | prevent overfitting to small genera [src: genotype_to_phenotype_enigma] |
| feature_fraction=0.3 | subsample 30% of the features per tree, as built-in feature selection [src: genotype_to_phenotype_enigma] |
| bagging_fraction=0.8, bagging_freq=5 | row subsampling for variance reduction [src: genotype_to_phenotype_enigma] |
| reg_alpha=0.5, reg_lambda=2.0 | L1 + L2 regularization on leaf weights [src: genotype_to_phenotype_enigma] |
| n_estimators=300, learning_rate=0.05 | moderate ensemble with slow learning [src: genotype_to_phenotype_enigma] |

## Performance reported

Nested LightGBM models, using leave-one-strain-out cross-validation (CV) on 486 pairs, reach AUC 0.633 for binary growth with the full feature set. [src: genotype_to_phenotype_enigma] See [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content]] and [[concepts/training-set-size-and-the-shift-from-genome-scale-to-gene-specific-predictive-features]].

## Use in IBD phage targeting

The IBD phage-targeting report trains two LightGBM classifiers on the pooled CMD cohort. They predict the K = 4 consensus ecotype from clinical covariates. The extended classifier adds hbi_max, sccai_max and calp_max, uses an n = 1,675 subset, and reaches macro AUC = 0.810. [src: ibd_phage_targeting] See [[summaries/ibd_phage_targeting__REPORT]] and [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]]. The two AUC values come from different tasks and populations, so the reports give no basis to compare them. [src: genotype_to_phenotype_enigma, ibd_phage_targeting]
