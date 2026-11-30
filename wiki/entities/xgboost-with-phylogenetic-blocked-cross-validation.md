---
type: "Method"
description: "Gradient-boosted regression with SHAP importance and phylogenetically blocked CV used to compare model configurations."
sources: ["summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md"]
aliases: ["SHAP", "Shapley additive explanations", "XGBoost"]
---
# XGBoost with phylogenetic-blocked cross-validation

This page covers XGBoost with phylogenetic-blocked cross-validation: gradient-boosted regression with SHAP importance and phylogenetically blocked CV, used to compare model configurations. Two reports use XGBoost with SHAP: BacDive metal tolerance and community-weighted metal-gene density. [src: bacdive_phenotype_metal_tolerance, comprehensive_metal_ecology] A third report, on ENIGMA growth prediction, uses SHAP attribution and is included here for its handling of correlated features. [src: genotype_to_phenotype_enigma] SHAP stands for Shapley additive explanations, and CV for cross-validation.

## Key facts

- In the ENIGMA report, SHAP TreeExplainer computes per-prediction attributions that split into contributions from individual KOs (KEGG orthologs) and condition features. Global importance is the mean |SHAP| across predictions. [src: genotype_to_phenotype_enigma]

## BacDive metal tolerance

The notebook 04_multivariate_model.ipynb runs XGBoost with phylogenetic-blocked CV, SHAP importance and a 5-model comparison. The output file data/model_comparison.csv holds cross-validated R² for 5 model configurations. [src: bacdive_phenotype_metal_tolerance] See [[summaries/bacdive_phenotype_metal_tolerance__REPORT]].

In the 5-fold phylogenetic-blocked CV, a model using gene count alone reached R² = 0.063 (RMSE 0.045, n = 3,994, 1 feature). The full combined model reached R² = 0.633 (RMSE 0.028, n = 3,994, 17 features). [src: bacdive_phenotype_metal_tolerance]

SHAP in the full model ranks taxonomic class/order codes and n_metal_clusters as the top predictors. Phenotype features add little to individual predictions once taxonomy is included. The report reads this as classical phenotypes being phylogenetic proxies, not independent predictors of metal tolerance. [src: bacdive_phenotype_metal_tolerance] See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]] and [[concepts/genome-encoded-metal-resistance-repertoire-versus-phenotype-as-predictor-of-metal-tolerance]].

## Community-weighted metal-gene density (NB29)

This analysis is exploratory. Its spatial block CV transfers poorly, although metal features dominate SHAP. [src: comprehensive_metal_ecology]

NB29 (29_cwm_from_env.ipynb) trains XGBoost with spatial 5-fold block CV. It predicts community weighted mean (CWM) metal-gene density (mean_n_metal_clusters, RA-weighted; trait mean=12.7, SD=8.2). The predictors are pH, temperature, precipitation, elevation, NDVI, clay, lat/lon and log_Cu/Zn/Pb/Ni. [src: comprehensive_metal_ecology]

Held-out geographic blocks are predicted poorly. Mean CV RMSE is 11.89 (Block 0=19.37 to Block 3=6.20), comparable to the within-sample SD. [src: comprehensive_metal_ecology]

Cu+Zn+Pb+Ni contribute 45.9% of mean |SHAP|. The top predictor is log_Ni_ppm (mean |SHAP|=2.23). [src: comprehensive_metal_ecology] See [[entities/nickel]].

The report reads the metal-dominated SHAP and poor block RMSE as consistent with NB28. Metals structure community composition, but spatial heterogeneity makes environment-to-CWM transfer generalise poorly across regions. The hypothesis is only partially supported. Metals contribute beyond pH and climate in SHAP, but overall predictive power is low (RMSE ≈ SD). [src: comprehensive_metal_ecology] See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]] and [[summaries/comprehensive_metal_ecology__REPORT]].

## ENIGMA growth prediction and correlated features

Naive SHAP on 4,305 KOs splits credit across correlated gene blocks. To address this, the ENIGMA report groups features correlated at |r|>0.8 into connected-component blocks. The largest block has 63 features: genome size, gene count, operons, rRNA/tRNA and co-inherited KOs. The report calls it the "genome scale axis". This axis dominates with small training sets. [src: genotype_to_phenotype_enigma]

SHAP summed within groups gives group-level importance and avoids credit-splitting. Individual SHAP values inside a group should be read as "this group matters", not "this specific KO matters". [src: genotype_to_phenotype_enigma] See [[concepts/training-set-size-and-the-shift-from-genome-scale-to-gene-specific-predictive-features]] and [[summaries/genotype_to_phenotype_enigma__REPORT]].
