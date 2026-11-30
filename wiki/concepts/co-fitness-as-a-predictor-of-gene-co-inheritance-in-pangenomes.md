---
type: "Concept"
description: "Whether gene pairs with correlated lab fitness co-occur across genomes more than prevalence-matched random pairs, including how near-universal core-gene prevalence attenuates the test."
sources: ["summaries/aromatic_catabolism_network__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
aliases: ["Co-fitness as a predictor of gene co-inheritance in pangenomes", "Core-gene prevalence ceiling on co-occurrence signal"]
---
# Co-fitness as a predictor of gene co-inheritance in pangenomes, including the core-gene prevalence ceiling

Gene pairs whose lab fitness profiles correlate (co-fitness) co-occur across genomes only slightly more often than prevalence-matched random pairs. The evidence comes mainly from one report, [[summaries/cofitness_coinheritance__REPORT]], covering 9 organisms. It finds a weak but consistent positive signal that is small in effect size. The report says the signal is attenuated by a core-gene prevalence ceiling. [src: cofitness_coinheritance]

## Literature Context

Phylogenetic profiling, the detection of genes that co-occur across genomes, is an established way to infer functional associations between genes. PhyloCorrelate applied it in all-by-all comparisons across the bacterial tree of life, using metrics that account for phylogenetic history. It linked genes with overlapping GO terms and KEGG pathways, and it produced functional predictions for many proteins of unknown function [PMID 33416870](https://pubmed.ncbi.nlm.nih.gov/33416870/). An earlier map of gene-gene co-occurrence across about 600 bacterial species found that co-occurring genes (correlogs) were highly enriched for physically interacting proteins and for co-expressed transcripts. That study removed indirect correlations before scoring [PMID 22219725](https://pubmed.ncbi.nlm.nih.gov/22219725/). Both studies measured co-occurrence against external functional annotations. Neither tested it against lab fitness profiles.

Going beyond pairs, a study of 77 cyanobacterial genomes built networks of co-occurring ortholog clusters. It found modules with a high degree of functional coherence, and it attributed this to the similar-yet-diverse nature of cyanobacteria [PMID 29522508](https://pubmed.ncbi.nlm.nih.gov/29522508/). Co-occurrence is also used as a proxy for conserved interaction. In prokaryotes, transcription factor genes showed lower co-occurrence than other genes, which the authors read as fast evolution of regulation [PMID 25515977](https://pubmed.ncbi.nlm.nih.gov/25515977/). FunCoup 4 uses phylogenetic profiles as one of several evidence types in a naive Bayesian integration for functional association networks [PMID 29165593](https://pubmed.ncbi.nlm.nih.gov/29165593/).

The corpus finding is that co-fitness pairs co-occur only slightly more than prevalence-matched random pairs. The mean delta phi was +0.011 across 9 organisms, and the aggregate delta was +0.003. This is broadly consistent with the literature's premise that functionally coupled genes tend to co-occur, since the direction is positive in 7 of 9 organisms. The across-organism Wilcoxon test was not significant (W=9, p=0.13), and Putida was null. The literature above reports enrichment against annotation or interaction benchmarks, not an effect on a fitness-derived delta phi. The two sets of results are therefore stated separately, not compared by size. Using lab co-fitness as the functional reference and prevalence-matched random pairs as the null extends the field. I found no candidate paper that did this.

The corpus also adds a caveat. PhyloCorrelate emphasises that phylogenetic structure is hard to account for [PMID 33416870](https://pubmed.ncbi.nlm.nih.gov/33416870/). The corpus's pairwise test did not use a phylogeny-aware null, so its small positive delta may partly reflect population structure. The module-level co-inheritance reported in the linked pathway report is consistent with the module coherence in cyanobacteria [PMID 29522508](https://pubmed.ncbi.nlm.nih.gov/29522508/). The cyanobacterial study did not use fitness data, and it did not test whether that coherence survives the prevalence-matched null used here.

## Pairwise signal across organisms

The report compared 2,253,491 cofit pairs with 22,534,910 random pairs in 9 organisms. The pairs show a weak positive co-occurrence signal. The measure is delta phi, the cofit mean minus the random mean. Mean delta phi was +0.011 across organisms, with 7 of 9 positive and 8 of 9 significant at p<0.05 (Mann-Whitney, two-sided). Overall mean phi was 0.092 for cofit pairs and 0.089 for random pairs. The aggregate delta was +0.003 (Mann-Whitney p=1.66e-29). [src: cofitness_coinheritance]

The effect is small. The report concludes that lab-measured functional coupling explains only a tiny fraction of co-inheritance patterns. The Wilcoxon signed-rank test across organisms was not significant (W=9, p=0.13), reflecting high inter-organism variance. [src: cofitness_coinheritance]

| Organism | Cofit pairs | Cofit phi | Random phi | Delta | p |
|---|---|---|---|---|---|
| Ddia6719 | 16,957 | 0.182 | 0.089 | +0.093 | <1e-300 [src: cofitness_coinheritance] |
| pseudo3_N2E3 | 31,959 | 0.458 | 0.433 | +0.026 | 6.6e-16 [src: cofitness_coinheritance] |
| Phaeo | 14,728 | 0.231 | 0.222 | +0.009 | 6.5e-4 [src: cofitness_coinheritance] |
| SyringaeB728a | 129,385 | 0.049 | 0.043 | +0.006 | 2.9e-4 [src: cofitness_coinheritance] |
| Koxy | 162,160 | 0.041 | 0.038 | +0.003 | 3.3e-2 [src: cofitness_coinheritance] |
| Smeli | 230,516 | 0.029 | 0.026 | +0.002 | <1e-17 [src: cofitness_coinheritance] |
| Btheta | 242,676 | 0.067 | 0.067 | +0.001 | <1e-6 [src: cofitness_coinheritance] |
| Putida | 205,323 | 0.171 | 0.171 | -0.000 | 0.41 [src: cofitness_coinheritance] |
| Korea | 7,994 | 0.447 | 0.489 | -0.042 | <1e-6 [src: cofitness_coinheritance] |

Only 0.7% of cofit pairs were adjacent within 5 genes. Excluding them did not change the pattern. Two Ralstonia organisms (UW163 and GMI1000) were excluded because the [[entities/fitness-browser]] holds no co-fitness data for them. The report notes that their high phylogenetic diversity and low ANI (average nucleotide identity) would likely have made them the most informative. [src: cofitness_coinheritance]

## Near-clonal species with accessory variation

The strongest signal came from Ddia6719 (delta +0.093), although it is near-clonal (ANI 99.47%). pseudo3_N2E3 (ANI 99.66%) also had a positive delta (+0.026). See [[entities/pseudomonas-fluorescens-fw300-n2e3]]. The report says both species have enough accessory-gene variation to detect co-inheritance despite low overall diversity. Species with more gene-content diversity show the largest positive deltas. The report cautions that the high baseline phi in these two species makes absolute phi values less interpretable. [src: cofitness_coinheritance]

## The core-gene prevalence ceiling

The report states that a prevalence ceiling attenuates the pairwise signal. Most Fitness Browser genes map to core clusters (>95% prevalence). There phi approaches 0 for both cofit and random pairs, because almost no variance remains to correlate. The report does not say how much of the attenuation the ceiling accounts for. Stronger co-fitness scores weakly predicted lower phi across 1.04M pairs (Spearman rho=-0.109, p<1e-300). The report suggests this negative association likely reflects the ceiling: the strongest co-fitness pairs are core genes with near-universal prevalence. The analysis is most informative for species with substantial auxiliary gene content. The report proposes re-analysis restricted to pairs whose clusters are both auxiliary (<95% prevalence), to maximize presence/absence variance. [src: cofitness_coinheritance]

Korea shows the ceiling most clearly. Its negative delta (-0.042) comes from 95.2% of cofit pairs having NaN phi (not a number), because both genes had 100% prevalence across 72 genomes. That gives zero-variance vectors. Only about 8,000 of 166,601 pairs were computable. The report attributes the negative delta to statistical noise, not biology. Korea was the best pairwise organism by the report's description, yet it had 0% significant modules. All its modules are >90% core with prevalence near 1.0. Btheta had the strongest module-level signal (61% significant). [src: cofitness_coinheritance]

## Related uses of co-fitness

Another report treats the cofitness_coinheritance result that 73% of accessory modules show co-inheritance with co-fitness as validation of pathway-level fitness aggregation. [src: pathway_capability_dependency] Co-fitness is also used as functional evidence outside co-inheritance. In the dark-gene operon validation, 1,129 pairs were mutual top-5 cofit pairs, described as the strongest possible co-expression signal from the Fitness Browser. The report tested 32,075 pairs for co-fitness. It calls co-fitness-confirmed operons the strongest functional inference for essential genes that lack direct fitness data. [src: functional_dark_matter] A caveat from a different system: the ADP1 co-fitness analysis uses only 8 conditions, which limits the resolution of gene-gene correlations. [src: aromatic_catabolism_network]

## Open Directions

- Re-run the pairwise test using only pairs where both clusters are auxiliary (<95% prevalence). This maximizes presence/absence variance and tests how much the ceiling limits the signal.
- Obtain co-fitness data for the Ralstonia organisms, or similarly diverse low-ANI species. They would test whether the signal grows with accessory diversity.
- Stratify delta phi by prevalence bin, rather than by organism, to separate the ceiling from phylogenetic structure (see [[concepts/phylogenetic-confounding-of-gene-co-occurrence]]).
- Add organisms to the across-organism test. The current 9 give a non-significant signed-rank test.
