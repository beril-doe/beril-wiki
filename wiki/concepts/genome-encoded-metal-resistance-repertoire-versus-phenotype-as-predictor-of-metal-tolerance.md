---
type: "Concept"
description: "Relative predictive power of gene counts, taxonomy and phenotypes for genome-based metal tolerance scores, and the caveat that scores are genome-derived."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/discoveries.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
---
# Genome-encoded metal resistance repertoire versus phenotype as predictor of metal tolerance

This page asks what predicts a genome-based metal tolerance score: gene counts, taxonomy or classical phenotypes. In the BacDive analysis, metal resistance gene count adds the most predictive power beyond taxonomy. Phenotypes add nothing beyond taxonomy. The evidence comes mainly from one project's phylogenetically blocked models. Every score is genome-derived, so the results are not direct tolerance measurements. [src: bacdive_phenotype_metal_tolerance]

## Literature Context

Several candidate papers compare metal-resistance genotype with measured phenotype in single isolate collections. In Salmonella enterica and Escherichia coli from swine feed mills (33 and 30 isolates), all isolates that possessed the copper resistance operon were resistant to the highest concentration tested (40 mM) [PMID 37290750](https://pubmed.ncbi.nlm.nih.gov/37290750/). The abstract reports 99% and 98.3% genotype–phenotype concordance for Salmonella and E. coli, but that figure is for antimicrobial resistance, not metals [PMID 37290750](https://pubmed.ncbi.nlm.nih.gov/37290750/). In Xanthomonas arboricola pv. pruni, deleting both copies of a plasmid copper cluster abolished resistance. The copL-D genes were the main contributors, and adding copF-cusB raised resistance further [PMID 41363119](https://pubmed.ncbi.nlm.nih.gov/41363119/). This was a single strain, so it is evidence of gene function, not of a population-level predictor. In multidrug-resistant Salmonella (19 isolates tested for metal susceptibility), reduced susceptibility to zinc, copper, silver, arsenic and tellurite was attributed to specific genes such as zitB, pcoA/pcoD and silA/silE, and isolates often carried several metal resistance genes [PMID 30480469](https://pubmed.ncbi.nlm.nih.gov/30480469/).

Other candidates describe metal genes or tolerance without a quantitative link between them. Environmental Pseudomonas aeruginosa isolates were tolerant mainly to copper, cadmium and zinc and carried metal tolerance genes related to these metals [PMID 37221353](https://pubmed.ncbi.nlm.nih.gov/37221353/). Among 60 ESBL E. coli from chicken meat, zitB, copA and cueO were highly prevalent, but the abstract reports no matched metal tolerance measurements [PMID 35843029](https://pubmed.ncbi.nlm.nih.gov/35843029/). Electroplating-sludge isolates showed multiple resistance genotypes and phenotypes, and the strain with the most resistance gene sequences (10) resisted seven metal categories [PMID 31228823](https://pubmed.ncbi.nlm.nih.gov/31228823/). Taxonomic partitioning of phenotype was not tested in any of these studies.

The hub's central claim is that taxonomy explained more variance in genome-based tolerance scores than phenotypes did, and that n_metal_clusters added the most once combined with taxonomy (R² = 0.633 in the full model). This is consistent in direction with the isolate studies. Those studies link gene content to measured copper phenotypes in small collections [PMID 37290750](https://pubmed.ncbi.nlm.nih.gov/37290750/) [PMID 41363119](https://pubmed.ncbi.nlm.nih.gov/41363119/). They do not test the hub's actual comparison of gene count, taxonomy and phenotype across 3,994 genomes. The gene-count-only R² of 0.063 is also lower than the phenotype-only R² of 0.163, which these papers neither support nor contradict. The literature therefore gives only qualitative support. The hub's own caveat stands: its scores are genome-derived, so it does not show that gene count predicts directly measured tolerance.

The corpus extends this literature with a cross-taxon, phylogenetically blocked model comparison, which none of the candidates attempt. The candidates do suggest a test the corpus lacks. Gene-to-phenotype concordance for metals could be checked against measured tolerance in matched isolates, as in the Salmonella and E. coli feed-mill work [PMID 37290750](https://pubmed.ncbi.nlm.nih.gov/37290750/). The candidates do not address the Metal Fitness Atlas report's tension, that gene presence alone failed validation and regulatory or expression information may be needed.

## Gene count, taxonomy and phenotype models

Taxonomy explains more variance than phenotype, and gene count raises the full model well above both. The table gives the model comparison, all with n = 3,994. The report heads this comparison as 5-fold phylogenetic-blocked cross-validation (CV). [src: bacdive_phenotype_metal_tolerance]

| Model | R² | RMSE (root mean square error) | Features |
|---|---|---|---|
| Gene count only | 0.063 [src: bacdive_phenotype_metal_tolerance] | 0.045 [src: bacdive_phenotype_metal_tolerance] | 1 [src: bacdive_phenotype_metal_tolerance] |
| Phenotype only | 0.163 [src: bacdive_phenotype_metal_tolerance] | 0.043 [src: bacdive_phenotype_metal_tolerance] | 13 [src: bacdive_phenotype_metal_tolerance] |
| Taxonomy only | 0.354 [src: bacdive_phenotype_metal_tolerance] | 0.038 [src: bacdive_phenotype_metal_tolerance] | 3 [src: bacdive_phenotype_metal_tolerance] |
| Taxonomy + phenotype | 0.345 [src: bacdive_phenotype_metal_tolerance] | 0.038 [src: bacdive_phenotype_metal_tolerance] | 16 [src: bacdive_phenotype_metal_tolerance] |
| Full (all combined) | 0.633 [src: bacdive_phenotype_metal_tolerance] | 0.028 [src: bacdive_phenotype_metal_tolerance] | 17 [src: bacdive_phenotype_metal_tolerance] |

Gene count alone is a weak predictor in this table, yet it gives the largest gain when added to taxonomy. The report puts that gain at delta R² = +0.28 over taxonomy alone. [src: bacdive_phenotype_metal_tolerance] The report reads this as evidence that the genome-encoded metal resistance repertoire is the true predictor. [src: bacdive_phenotype_metal_tolerance, discoveries] Here n_metal_clusters is the number of metal resistance gene clusters. Shapley additive explanations (SHAP) rank taxonomic class/order codes and n_metal_clusters as the top predictors. [src: bacdive_phenotype_metal_tolerance] See [[entities/xgboost-with-phylogenetic-blocked-cross-validation]] and [[entities/metal-fitness-atlas]].

## Phenotypes as phylogenetic proxies

Phenotypes carry real signal alone, but none beyond taxonomy. Phenotype features alone reach R² = 0.16. Adding them to taxonomy lowers performance slightly, with delta R² = -0.009. The report concludes that phenotypes are noisier proxies for taxonomy, not independent predictors. They also contribute minimally to individual predictions once taxonomy is included. [src: bacdive_phenotype_metal_tolerance] The report cites this as support for genome-based prediction over phenotype-based screening. [src: discoveries] It also cites Schwan et al. for strong genotype–phenotype concordance of metal resistance gene presence in Salmonella and E. coli. [src: bacdive_phenotype_metal_tolerance] See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].

## Counts across species versus within species

A separate project reconciles core enrichment with the gene-count signal. Core enrichment describes the within-species pattern, because most metal genes are present in most genomes of a species. Variation between species in total metal tolerance gene counts creates the environmental signal. The report states that species with larger core genomes encoding more metal tolerance functions score higher and occur more often in contaminated environments. [src: bacdive_metal_validation] A later project cites this work as showing that prediction needs pangenome-scale analysis (42K strains, Cohen's d = +1.0) for statistical power. [src: metal_cross_resistance] See [[concepts/pangenome-scale-prediction-of-metal-tolerance-from-gene-content]].

Within BacDive-linked phyla, the contamination-versus-environment differences are small and nonsignificant. The tolerance score delta is -0.012 (p=0.285) in Bacillota, comparing 19 contamination isolates with 492 environmental isolates. In Bacteroidota it is -0.008 (p=0.456), comparing 5 with 156. [src: bacdive_metal_validation]

## Breadth, not depth

In a global phylogenetic generalized least squares (PGLS) analysis of niche breadth, metal type diversity predicts breadth, not gene count or core fraction. The report interprets this as breadth of the repertoire, not depth (many genes for few metals), tracking ecological versatility. The effect holds after controlling for genome size. [src: microbeatlas_metal_ecology] See [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].

## Tensions

- Gene presence predicts BacDive tolerance scores. [src: discoveries] In the Metal Fitness Atlas report, however, repertoire prediction failed validation against metal fitness. That report says a regulatory or expression-based model is needed. [src: metal_fitness_atlas] It compares this to Rosconi et al. (2022), who found that essentiality is context-dependent. [src: metal_fitness_atlas]
- Gene count is a strong predictor in the BacDive models. [src: bacdive_phenotype_metal_tolerance] In the niche-breadth PGLS, total gene cluster count and core fraction do not predict breadth. [src: microbeatlas_metal_ecology]

## Caveats

The scores are genome-based predictions, not direct tolerance measurements. The phenotype associations are therefore phenotype-to-genome, even with n_metal_clusters controlled in partial correlations. [src: bacdive_phenotype_metal_tolerance] The tolerance score is also a crude aggregate, and condition-specific scores such as uranium-only fitness would be more informative. [src: lab_field_ecology] The BacDive API may hold further metal tests, such as MIC data and growth inhibition, that the current table lacks. [src: bacdive_metal_validation]

## Open Directions

- Test the repertoire against measured tolerance, such as MIC data, if the API tests in the BacDive caveat can be obtained. This would close the genome-derived circularity gap.
- Rebuild the models with condition-specific scores such as uranium-only fitness. This would show whether the aggregate score hides metal-specific gene effects.
- Compare gene count with metal type diversity as predictors in one phylogenetically blocked model. This would reconcile the BacDive and niche-breadth results.
- Repeat the contamination-versus-environment test at pangenome scale in phyla where the BacDive-linked samples were too small.
