---
type: "Summary"
description: "Summary of the project BacDive Phenotype Signatures of Metal Tolerance."
doc_type: "short"
full_text: "sources/bacdive_phenotype_metal_tolerance__REPORT.md"
---
# BacDive Phenotype Signatures of Metal Tolerance

This report asks whether classical BacDive phenotypes (Gram stain, oxidase, motility, urease and others) predict metal tolerance in bacteria. Several phenotypes correlate with metal-tolerance scores, but taxonomy captures the signal, so phenotypes add nothing independent. The report concludes that these phenotypes capture real biological differences that phylogenetic structure entirely explains. It describes the work as the first large-scale test of BacDive phenotypes as metal tolerance predictors, covering 5,647 species and 10 phenotype features cross-referenced to Metal Fitness Atlas genome-based scores. The evidence comes mainly from univariate tests and phylogenetic-blocked cross-validated models on BacDive strains matched to pangenomes. A small direct check against Fitness Browser organisms is also reported. [src: bacdive_phenotype_metal_tolerance] See [[entities/bacdive]] and [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].

## Key Findings

### Univariate phenotype associations

Seven of ten tested phenotype features pass false discovery rate (FDR) correction at q < 0.05. The ten features were 8 binary and 2 continuous. [src: bacdive_phenotype_metal_tolerance]

| Feature | Effect | n species | p | FDR q |
|---|---|---|---|---|
| Gram stain (+) | d = -0.610 | 3,272 | 4.0e-61 | 4.0e-60 [src: bacdive_phenotype_metal_tolerance] |
| Oxidase (+) | d = +0.530 | 1,799 | 2.7e-25 | 1.3e-24 [src: bacdive_phenotype_metal_tolerance] |
| Motility | d = +0.345 | 3,138 | 2.2e-23 | 7.2e-23 [src: bacdive_phenotype_metal_tolerance] |
| Urease (+) | d = -0.175 | 3,035 | 3.7e-06 | 9.1e-06 [src: bacdive_phenotype_metal_tolerance] |
| Enzyme breadth | rho = -0.058 | 3,746 | 4.1e-04 | 8.2e-04 [src: bacdive_phenotype_metal_tolerance] |
| Nitrate reduction | d = +0.100 | 3,088 | 4.4e-03 | 7.4e-03 [src: bacdive_phenotype_metal_tolerance] |
| Catalase (+) | d = +0.104 | 2,930 | 2.8e-02 | 4.1e-02 [src: bacdive_phenotype_metal_tolerance] |

Three features are not significant:
- H₂S production: d = -0.867, n = 880, q = 7.3e-02. [src: bacdive_phenotype_metal_tolerance] The report calls this effect size unreliable. Only 8 negative controls exist, so small-sample bias likely inflates it. [src: bacdive_phenotype_metal_tolerance] The report also calls it underpowered because only 8 H₂S-negative species occur in the matched set. [src: bacdive_phenotype_metal_tolerance]
- Metabolite breadth: rho = -0.013, n = 3,930, q = 4.7e-01. [src: bacdive_phenotype_metal_tolerance]
- Acetate utilization: d = +0.005, n = 422, q = 7.9e-01. [src: bacdive_phenotype_metal_tolerance]

Gram-negative species score higher than Gram-positive species (Cohen's d = -0.61, p < 1e-60, n = 3,272 species). This is the largest phenotype effect tested. [src: bacdive_phenotype_metal_tolerance]

### Hypothesis outcomes

- H1a (Gram-negative species are more tolerant): supported univariately (d = -0.61) but phylogenetically confounded. [src: bacdive_phenotype_metal_tolerance]
- H1b (anaerobes tolerate redox metals better): not supported (d = -0.02, ns). [src: bacdive_phenotype_metal_tolerance]
- H1c (broader metabolism gives higher tolerance): not supported (rho = -0.01, ns). [src: bacdive_phenotype_metal_tolerance] The report also states that the hypothesis that metabolically versatile organisms harbor more resistance genes was not supported. [src: bacdive_phenotype_metal_tolerance] Metabolite utilization breadth shows no correlation with metal score (rho = -0.01). The report tentatively attributes this to metabolic versatility operating in different genomic neighborhoods from metal resistance. [src: bacdive_phenotype_metal_tolerance]
- H1d (catalase-positive species tolerate Cu, Cr and Fe): marginally supported (d = +0.10, q = 0.04). [src: bacdive_phenotype_metal_tolerance] See the catalase section below for why this is an artifact.
- H1e (urease-positive species handle nickel better): reversed (d = -0.18) and driven by Actinomycetes. [src: bacdive_phenotype_metal_tolerance]
- H1f (H₂S producers tolerate Zn, Cu and Cd): unreliable, because the effect likely reflects small-sample inflation. [src: bacdive_phenotype_metal_tolerance]

### The Gram-stain signal is a lineage signal

The Gram association cannot be tested within taxonomic classes. It is almost entirely a between-lineage contrast of Gram-positive Actinomycetes against Gram-negative Proteobacteria. The matched phenotype data contain no Gram-positive Proteobacteria and no Gram-negative Actinomycetes. The report calls the link mechanistically plausible, since the Gram-negative outer membrane is a permeability barrier restricting metal cation uptake, but statistically confounded with phylogeny. It describes the Gram-negative advantage as real but predictively indistinguishable from being a Proteobacterium. [src: bacdive_phenotype_metal_tolerance]

### Urease runs opposite to the nickel prediction

Urease-positive species have lower metal tolerance (d = -0.18, p < 1e-5). This is opposite to the prediction that nickel import for urease would confer nickel tolerance. Actinomycetes drive the effect (d = -0.59, p < 1e-16), and their urease-positive species form a distinct low-score subgroup. The effect disappears within Gammaproteobacteria (d = +0.08, ns) and within Bacilli (d = +0.06, ns). The report states that within classes other than Actinomycetes the urease effect is zero. It attributes the urease-negative, higher-tolerance finding entirely to Actinomycetes. [src: bacdive_phenotype_metal_tolerance] See [[entities/urease]].

The report explains why this is not a true paradox. Urease-positive bacteria require nickel import and handling machinery, so they should tolerate nickel. Yet urease positivity correlates with Actinomycetes and other lineages that have fewer metal resistance genes overall. The nickel-handling machinery is narrowly specific to nickel and does not confer general metal tolerance. Because urease activity is tightly coupled to nickel efflux, nickel homeostasis in urease producers is a balancing act rather than a broad tolerance mechanism. [src: bacdive_phenotype_metal_tolerance]

### Catalase: a Simpson's paradox

The overall catalase effect is d = +0.10, with catalase-positive species scoring slightly higher, marginally supporting H1d. [src: bacdive_phenotype_metal_tolerance] Within every major class the direction reverses, and catalase-negative species score higher. The class-stratified effects are:
- Actinomycetes: d = -0.62, p < 1e-5. [src: bacdive_phenotype_metal_tolerance]
- Gammaproteobacteria: d = -0.49, p = 0.004. [src: bacdive_phenotype_metal_tolerance]
- Betaproteobacteria: d = -0.51, p = 0.006. [src: bacdive_phenotype_metal_tolerance]

The report interprets the overall positive effect as a between-class composition artifact. Catalase-positive classes (Proteobacteria) happen to have higher metal scores than catalase-negative classes. It calls this the same Simpson's paradox pattern as urease. [src: bacdive_phenotype_metal_tolerance]

### Oxygen tolerance has no meaningful effect

Among 3,751 species with oxygen tolerance data, the anaerobe–aerobe difference is negligible (d = -0.016, p = 0.55). Facultative anaerobes have the highest mean score (0.221), against aerobes (0.216) and anaerobes (0.215). A Kruskal-Wallis test across the three groups is marginally significant (H = 8.53, p = 0.014), but the report calls the effect biologically trivial. [src: bacdive_phenotype_metal_tolerance] See [[concepts/metabolic-versatility-oxygen-tolerance-and-metal-tolerance]].

### Phenotypes add nothing beyond taxonomy

Taxonomy (phylum, class, order) explains 35.4% of metal-tolerance variance, and phenotype alone explains 16.3%. Combined, they give R² = 34.5%, slightly worse than taxonomy alone. The report states that phenotype features add nothing beyond taxonomy (Delta R² = -0.009). It interprets the drop as phenotypes being noisier proxies for taxonomy, not independent predictors. Phenotype features alone capture signal with R² = 0.16. It concludes that the phenotype signal is entirely captured by phylogenetic structure. [src: bacdive_phenotype_metal_tolerance]

The report links this to the literature. Goberna & Verdú (2016) showed by meta-analysis that bacterial trait–environment associations routinely reflect shared ancestry. Van Assche & Álvarez (2017) found phylogenetic signal values up to λ = 0.98 for chemical sensitivity traits in *Acinetobacter*, which the report calls directly analogous. [src: bacdive_phenotype_metal_tolerance]

The table gives the model comparison from 5-fold phylogenetic-blocked cross-validation (CV), with n = 3,994 for every model. [src: bacdive_phenotype_metal_tolerance]

| Model | R² | RMSE | Features |
|---|---|---|---|
| Gene count only | 0.063 | 0.045 | 1 [src: bacdive_phenotype_metal_tolerance] |
| Phenotype only | 0.163 | 0.043 | 13 [src: bacdive_phenotype_metal_tolerance] |
| Taxonomy only | 0.354 | 0.038 | 3 [src: bacdive_phenotype_metal_tolerance] |
| Taxonomy + phenotype | 0.345 | 0.038 | 16 [src: bacdive_phenotype_metal_tolerance] |
| Full (all combined) | 0.633 | 0.028 | 17 [src: bacdive_phenotype_metal_tolerance] |

Adding the number of metal resistance gene clusters (`n_metal_clusters`) lifts the full model to R² = 0.63. The report takes this as showing that the genome-encoded metal resistance repertoire is the true predictor. Gene content explains more variance than all phenotype features combined and substantially more than taxonomy alone. Gene count contributes the lion's share of the improvement, with delta R² = +0.28 over taxonomy alone. The report says this aligns with Schwan et al. (2023), who found strong genotype–phenotype concordance for metal resistance gene presence in *Salmonella* and *E. coli*. Shapley additive explanations (SHAP) importance in the full XGBoost model ranks taxonomic class/order codes and `n_metal_clusters` highest. Phenotype features contribute minimally once taxonomy is included. The report reads this as classical phenotypes being phylogenetic proxies, not independent predictors. [src: bacdive_phenotype_metal_tolerance] See [[concepts/genome-encoded-metal-resistance-repertoire-versus-phenotype-as-predictor-of-metal-tolerance]] and [[entities/xgboost-with-phylogenetic-blocked-cross-validation]].

### Direct Fitness Browser check

Twelve [[entities/fitness-browser]] organisms match BacDive by taxonomy identifier (ID). They represent 6 unique species: Cupriavidus basilensis, Methanococcus maripaludis, Ralstonia solanacearum, Pseudomonas simiae, Azospirillum brasilense and Pseudomonas fluorescens. The report supports this check with the notebook 05_fb_bacdive_case_studies.ipynb. All Gram-typed organisms are Gram-negative, so H1a cannot be tested within this set. All urease-typed organisms are urease-negative yet routinely tested against nickel. The report calls this consistent with urease status not predicting metal tolerance at pangenome scale. The single anaerobe, *Methanococcus*, has only 1 metal tested versus 4–5 for aerobes, but the report considers n = 1 not interpretable. [src: bacdive_phenotype_metal_tolerance]

## Data and Methods

The BacDive bridge holds 97,334 strains. Of these, 37,368 (38.4%) matched a pangenome and a metal score. Separately, the analysis includes 5,647 unique GTDB species. 3,994 species have at least 5 phenotype features. 9 taxonomic classes have at least 50 species. [src: bacdive_phenotype_metal_tolerance] Coverage differs by phenotype (strains in BacDive, matched strains, species with a metal score):

| Phenotype | Strains | Matched | Species |
|---|---|---|---|
| Isolation source | 43,378 | 22,581 | 4,531 [src: bacdive_phenotype_metal_tolerance] |
| Metabolite breadth | 29,784 | 16,454 | 3,930 [src: bacdive_phenotype_metal_tolerance] |
| Enzyme breadth | 28,836 | 16,005 | 3,746 [src: bacdive_phenotype_metal_tolerance] |
| Oxygen tolerance | 23,252 | 11,708 | 3,751 [src: bacdive_phenotype_metal_tolerance] |
| Gram stain | 15,194 | 7,411 | 3,272 [src: bacdive_phenotype_metal_tolerance] |
| Motility | 13,759 | 6,474 | 3,138 [src: bacdive_phenotype_metal_tolerance] |
| Nitrate reduction | 20,726 | 11,357 | 3,088 [src: bacdive_phenotype_metal_tolerance] |
| Urease | 24,438 | 14,343 | 3,035 [src: bacdive_phenotype_metal_tolerance] |
| Catalase | 15,295 | 7,876 | 2,930 [src: bacdive_phenotype_metal_tolerance] |
| Oxidase | 7,813 | 5,014 | 1,799 [src: bacdive_phenotype_metal_tolerance] |
| H₂S production | 5,254 | 2,611 | 880 [src: bacdive_phenotype_metal_tolerance] |
| Acetate utilization | 1,980 | 475 | 422 [src: bacdive_phenotype_metal_tolerance] |

The data come from three sources. The `kescience_bacdive` tables strain, physiology, metabolite_utilization, enzyme, isolation, taxonomy and sequence_info give phenotype features for 97K strains. Metal Fitness Atlas scores via `kbase_ke_pangenome` give genome-based metal tolerance predictions for 27,702 species. The `kescience_fitnessbrowser` organism mapping and metal experiments give 12 direct Fitness Browser–BacDive organism matches and metal experiment metadata. The generated tables include the bridge (97,334 rows, all strains matched or not), matched strains (37,368 rows), and the species-level phenotype matrix (5,647 rows, 37 columns). The univariate results table has 10 rows of FDR-corrected tests. The class-stratified table has 17 binary feature tests. The model comparison table covers 5 model configurations. The Fitness Browser combined table has 12 rows. [src: bacdive_phenotype_metal_tolerance]

## Caveats and Open Work

- The Gram-stain effect cannot be tested within classes. [src: bacdive_phenotype_metal_tolerance]
- The H₂S effect size rests on only 8 negative controls. [src: bacdive_phenotype_metal_tolerance] With d = -0.87 it is unreliable. [src: bacdive_phenotype_metal_tolerance]
- Metal Fitness Atlas scores are genome-based predictions, not direct measurements. Controlling for `n_metal_clusters` in partial correlations mitigates circularity. The associations remain phenotype-to-genome rather than phenotype-to-phenotype. [src: bacdive_phenotype_metal_tolerance]
- BacDive species-name matching achieves only 38.4% (5,647/27,702 GTDB species). GCA accession matching could recover additional links but was not implemented. [src: bacdive_phenotype_metal_tolerance] The report suggests it could recover 10–30% more species. [src: bacdive_phenotype_metal_tolerance]
- The 12-organism direct validation is underpowered. All Gram-typed organisms are Gram-negative, which prevents within-set testing of the strongest association. [src: bacdive_phenotype_metal_tolerance]
- BacDive testing is biased toward well-studied organisms such as Pseudomonas and E. coli. Poorly studied species have sparse data. [src: bacdive_phenotype_metal_tolerance]
- The Fitness Browser overlap has only Gram-negative organisms among those Gram-typed, so it cannot test H1a within the set. [src: bacdive_phenotype_metal_tolerance] Its urease-typed organisms are all urease-negative. [src: bacdive_phenotype_metal_tolerance]
- The urease and Gram signals are phylogenetically confounded. [src: bacdive_phenotype_metal_tolerance]
- The analysis uses only measured phenotype values. [src: bacdive_phenotype_metal_tolerance] Including BacDive's ML-predicted Gram stain, motility and oxygen tolerance could increase coverage substantially. [src: bacdive_phenotype_metal_tolerance] It would also introduce model-dependent bias. [src: bacdive_phenotype_metal_tolerance]

> **Erratum.** The report gives 38.4% for two different denominators. 37,368 of 97,334 matched strains is 38.4%; 5,647 of 27,702 GTDB species, the figure this sentence uses, is about one fifth, roughly half what the percentage suggests. [src: bacdive_phenotype_metal_tolerance]

### Next analyses the report proposes

- Per-metal phenotype analysis, such as catalase for copper and urease for nickel, instead of composite scores. [src: bacdive_phenotype_metal_tolerance] This would require per-metal scores for the 27K species. [src: bacdive_phenotype_metal_tolerance]
- PGLS (phylogenetic generalized least squares) or phylogenetic principal component analysis (PCA) to remove phylogenetic signal formally before testing phenotype–metal associations. [src: bacdive_phenotype_metal_tolerance]
- Experimental testing of the H₂S to chalcophilic-metal hypothesis with sulfate-reducing bacteria and zinc/copper challenge. [src: bacdive_phenotype_metal_tolerance]
- Per-metal fitness profiling of urease+ versus urease- bacteria from the same class, ideally Gammaproteobacteria, where the pangenome-scale urease effect is near zero. [src: bacdive_phenotype_metal_tolerance] RB-TnSeq (random barcode transposon sequencing) with matched urease+/- strains under nickel versus other metals would directly test nickel-specific tolerance. [src: bacdive_phenotype_metal_tolerance]
