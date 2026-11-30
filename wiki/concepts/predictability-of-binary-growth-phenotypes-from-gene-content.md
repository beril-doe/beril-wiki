---
type: "Concept"
description: "How well KEGG ortholog presence/absence, and pathway-completeness rules compared with machine-learning models (with or without literature-corpus transfer), predict whether a genome grows on a substrate, by condition class and held-out genus; stops at continuous growth kinetics."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md"]
---
# Predictability of binary growth phenotypes from gene content

This page covers the predictability of binary growth phenotypes from gene content. It compares KEGG ortholog (KO) presence/absence models, pathway-completeness rules and flux-balance baselines. The strongest evidence comes from one project, genotype_to_phenotype_enigma. It finds that binary growth is predictable on amino acids and nucleosides, moderately predictable on carbon sources, and not predictable on metals, antibiotics or nitrogen. [src: genotype_to_phenotype_enigma] Continuous growth kinetics are covered in [[concepts/predictability-of-continuous-growth-kinetics-from-gene-content]].

## Literature Context

Only one candidate paper bears directly on predicting binary phenotypes from gene content. [PMID 42505143](https://pubmed.ncbi.nlm.nih.gov/42505143/) used complete genomes of 48 isolates from Alaskan permafrost, seasonally frozen active layer soils and terrestrial ice. It annotated them with KEGG orthologs and compared the annotations with phenotypic tests. Genome-predicted sugar-acid preference (SAP), a glycolytic versus gluconeogenic catabolic preference index, explained over 50% of the variance in observed SAP. Regularized elastic net models linked KEGG genes to specific substrate utilization and sensitivity phenotypes. They gave moderate but reproducible accuracy (AUC 0.70-0.79) for 11 substrates. The authors conclude that specific substrate responses may be predictable from relatively small subsets of KO genes. They describe the work as useful for hypothesis generation. They also note that environmental taxa are underrepresented in genomic databases. The abstract does not describe the validation procedure, so its AUCs cannot be compared directly with held-out-genus results.

The second candidate, [PMID 33622858](https://pubmed.ncbi.nlm.nih.gov/33622858/), is a dynamic genome-scale metabolic model of a Clostridium acetobutylicum/Clostridium ljungdahlii syntrophic coculture. It simulates growth kinetics and metabolite yields when cell fusion is active. It is a simulation study, not a test of binary growth prediction from gene content, so it gives no benchmark for the corpus's AUC values. It is relevant only as an example of the continuous growth-kinetics modeling at which the corpus stops. The corpus finds that growth rate is not predicted by gene content, and that finding is not tested against this paper.

The corpus's findings are consistent with the permafrost study. The permafrost AUCs of 0.70-0.79 for 11 substrates are close to the corpus's class-level AUCs for carbon sources (0.695), amino acids (0.775) and nucleosides (0.780). Both support the view that KO presence/absence carries a moderate, substrate-specific signal. The corpus extends this to a much larger collection: 46,389 pairs, 727 genomes and 4,293 shared KOs. It also reports results by condition class, with each of 106 genera held out in turn. The permafrost paper reports no genus-blocked evaluation, so which test is stricter is not established. The corpus's negative results are new relative to these candidates. Metals (0.605, with a 98% growth rate), antibiotics (0.619) and nitrogen (0.435, worse than random) are weak or uninformative. The permafrost paper does not examine these classes. The comparisons with GapMind pathway rules and with CSP transfer, and the gain from interaction features (mean AUC 0.620 to 0.653), have no counterpart in the candidate set. They rest on the single ENIGMA report.

The permafrost abstract also links GC content and phylum to metabolic strategy. This suggests that phylogenetic structure may help explain some predictability. The corpus's genus-blocked design is aimed at that kind of confound, but it did not test GC content.

## Pathway rules and flux-balance baselines

Mechanistic baselines catch most growers but are permissive. The GapMind baseline also covers few conditions. [[entities/gapmind]] pathway completeness reached AUC 0.646, accuracy 78.8% and coverage 24.3% for amino-acid and carbon conditions in preliminary ENIGMA work (AUC is area under curve). On 118 testable pairs it reached 96.5% recall and 79% precision. It almost never misses a grower, but it sometimes predicts growth when the pathway is present and unused. [src: genotype_to_phenotype_enigma] See [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

Flux balance analysis (FBA) shows the same permissive pattern. Across 574 organism-carbon source combinations, baseline FBA recall was 86.5% (244 of 282 growth-positive conditions). Its 42.5% accuracy was dominated by false positives from overly permissive draft models built from automated RAST annotations. [src: annotation_gap_discovery] In 14 Acinetobacter genomes, 105,376 of 121,519 growth predictions (87%) needed at least one gapfilled reaction. [src: acinetobacter_adp1_explorer] The ADP1 report describes FBA as a threshold classifier. It predicts whether a knockout drops growth to zero, not the size of the drop. [src: adp1_triple_essentiality] See [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]].

## Machine-learning models and literature transfer

Transfer from carbon source phenotype (CSP) data helps on matched conditions but leaves most conditions uncovered. Early ENIGMA-only gradient boosted decision tree (GBDT) models with generic KO features and n=7 had AUC 0.633. Nested LightGBM with leave-one-strain-out cross-validation on 486 pairs also gave AUC 0.633. CSP-trained KOs on matched conditions reached AUC 0.800, accuracy 76.8% and coverage 23%. CSP internal 5-fold evaluation reached AUC 0.858, presented as an achievable ceiling with sufficient data. The report treats its CSP-transfer hypothesis (H4) as supported for matched conditions. It treats its paradigm-complementarity hypothesis (H2) as supported. GapMind gives high-confidence pathway predictions with 24% coverage, and GBDT gives broader coverage with lower confidence. [src: genotype_to_phenotype_enigma]

About 76% of ENIGMA conditions have neither GapMind coverage nor CSP training data. Prediction there falls to AUC ~0.63, no better than generic KO features. [src: genotype_to_phenotype_enigma]

## Full-corpus model by condition class

The completed modeling uses genus-blocked holdout with 46,389 pairs and 106 genera, and evaluates 343 conditions. The training set is 13,632 ENIGMA and 32,757 CSP pairs, 727 genomes and 4,293 shared KOs. Validation holds out each of 106 genera with at least 50 pairs, trains on all other genera and reports AUC, accuracy and balanced F1 for each. Overall genus-blocked AUC is 0.620. Predictions were also aggregated by condition class. [src: genotype_to_phenotype_enigma]

Predictability varies strongly by class. Amino acids and nucleosides are predictable, carbon sources are moderate, and metals, antibiotics and nitrogen are not. [src: genotype_to_phenotype_enigma]

| Class | AUC | Pairs | Report's reading |
|---|---|---|---|
| Amino acids | 0.775 | 7,765 | Genuinely predictable [src: genotype_to_phenotype_enigma] |
| Nucleosides | 0.780 | 829 | Well-predicted [src: genotype_to_phenotype_enigma] |
| Carbon sources | 0.695 | 8,965 | Moderately predictable [src: genotype_to_phenotype_enigma] |
| Other | 0.654 | 24,590 | Mixed [src: genotype_to_phenotype_enigma] |
| Antibiotics | 0.619 | 238 | Marginal [src: genotype_to_phenotype_enigma] |
| Metals | 0.605 | 232 | Trivially "predicted" (98% growth rate) [src: genotype_to_phenotype_enigma] |
| Nitrogen | 0.435 | 152 | Worse than random [src: genotype_to_phenotype_enigma] |

The weak classes are mainly organic acids and nitrogen-cycle compounds. [src: genotype_to_phenotype_enigma] A separate report studied metal tolerance rather than growth on metals. It found that simple gene presence/absence does not predict metal tolerance and that a regulatory or expression-based model is needed. [src: metal_fitness_atlas] See [[concepts/pangenome-scale-prediction-of-metal-tolerance-from-gene-content]].

## Individual conditions and interaction features

Per-condition results are heterogeneous. The report evaluates 343 conditions with at least 30 predictions and both growth classes. Of these, 95 have AUC > 0.75. The best-predicted substrates are tryptophan (0.933), phenylalanine (0.932), valine (0.927), mannose (0.904) and galactose (0.895). The worst are turanose (0.059) and adonitol (0.010), complex sugars with rare catabolic pathways. [src: genotype_to_phenotype_enigma]

KEGG-pathway-based KO-by-condition interaction features raise mean AUC from 0.620 to 0.653 (+0.032). They improve 80 of 106 held-out genera. The gains are strongest for Microbacterium (+0.088) and Sphingomonas (+0.074). [src: genotype_to_phenotype_enigma]

## Scope: binary growth versus growth rate

The report supports its H1 (feature resolution must match phenotype resolution). Condition-specific KOs best predict binary amino-acid growth, while growth rate needs bulk features such as CUB that are not yet available. The full-corpus model across 727 genomes predicts binary amino-acid and nucleoside growth (AUC 0.78) but not growth rate. [src: genotype_to_phenotype_enigma] A separate report notes that endpoint optical density measures whether an organism can grow on a substrate, not how fast. [src: cf_formulation_design]

## Open Directions

- Test whether adding GapMind pathway-completeness features to the GBDT improves the conditions with no GapMind or CSP coverage. This targets the ~76% coverage gap.
- Collect more training pairs for nitrogen, antibiotic and metal conditions. Then check whether the AUC below 0.5 for nitrogen is a data-size effect or a feature limit.
- Calibrate FBA false positives against the GBDT per condition class. This would show whether combining them keeps FBA's high recall while improving precision.
- Extend condition-specific interaction features to organic acids, the weakest class in the full model.
- Run the genus-blocked test on conditions with rare catabolic pathways, such as turanose and adonitol, to see if any feature set rescues them.
