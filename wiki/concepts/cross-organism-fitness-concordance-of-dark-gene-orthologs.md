---
type: "Concept"
description: "Whether orthologs of unannotated genes show fitness effects under the same condition class in several bacteria, and whether this differs from annotated genes."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Cross-organism fitness concordance of dark gene orthologs

Orthologs of unannotated ("dark") genes often show fitness effects under the same condition class in several bacteria, and their concordance is statistically indistinguishable from that of annotated genes. The evidence comes mainly from one report, functional_dark_matter, which tested 65 ortholog groups in the [[entities/fitness-browser]] (FB). The comparison with annotated genes is a null result from a single analysis, so it shows no detectable difference. It does not show that dark genes are equal to or no weaker than annotated genes. [src: functional_dark_matter]

## What concordance measures

Cross-organism fitness concordance asks whether orthologs of the same dark gene in several organisms show fitness effects under the same conditions. Of dark gene ortholog groups (OG) present in 3+ FB organisms, 65 show measurable concordance. The report says this reveals conserved phenotypes that no single organism could identify. [src: functional_dark_matter] The discoveries digest repeats the count of 65 groups with conserved fitness effects across 3+ organisms. [src: discoveries]

## Dark versus annotated genes

Dark-gene concordance was statistically indistinguishable from annotated genes. The comparison used 65 dark and 490 annotated ortholog groups (Mann-Whitney p=0.17). [src: functional_dark_matter, discoveries] The report also gives KS p=1.0, with dark and annotated medians both 1.0 and means of 0.976 and 0.985. The report reads this null as support for H1, that dark genes behave like real functional genes and not noise. It concludes that dark-gene phenotypes are reproducible across organisms and not single-species artifacts. It also marks H1c (cross-organism concordance) as supported for the 65 testable groups. [src: functional_dark_matter] A non-significant test does not show equivalence, and it does not show that dark genes are better than annotated ones.

The concordance scores and the annotated control scores are provided as data tables with 65 and 490 rows. [src: functional_dark_matter]

## Which conditions are concordant

Motility-related dark genes show the strongest concordance, which the report reads as conserved but incompletely annotated chemotaxis machinery. [src: discoveries, functional_dark_matter] Carbon-source genes span 3–8 organisms and motility genes 3 organisms each. The report suggests these are unannotated carbohydrate-metabolism and chemotaxis components. [src: functional_dark_matter] These are interpretations, not tested mechanisms.

### Examples of ortholog groups

| Group | Condition | Organisms | Concordance | Notes |
|---|---|---|---|---|
| OG11386 | carbon source | 8 | 1.00 | DUF5064; P. putida, P. syringae, P. stutzeri RCH2 [src: functional_dark_matter] |
| OG15006 | carbon source | 7 | 1.00 | Ralstonia spp. [src: functional_dark_matter] |
| OG14628 | carbon source | 5 | 1.00 | Ralstonia spp. [src: functional_dark_matter] |
| OG12530 | carbon source | 4 | 1.00 | DUF2844; B. thailandensis, Burkholderia sp. 376 [src: functional_dark_matter] |
| OG05812 | stress | 8 | 1.00 | Peptidase_M50; MR-1, SB2B; module-predicted TIGR01730 [src: functional_dark_matter] |
| OG05815 | stress | 8 | 1.00 | ParE_toxin; S. meliloti [src: functional_dark_matter] |
| OG03384 | stress | 6 | 1.00 | Metallophos; module-predicted glutathione S-transferase [src: functional_dark_matter] |
| OG10428 | motility | 3 | 1.00 | ThiS; S. meliloti; max abs fit = 2.2 [src: functional_dark_matter] |
| OG10455 | motility | 3 | 1.00 | MS_channel; S. meliloti [src: functional_dark_matter] |

The Peptidase_M50 domain (site-2 protease family) in OG05812 hints at a conserved regulatory protease under stress. [src: functional_dark_matter]

## Widely shared candidates

Among the top 500 dark-gene candidates, 101 ortholog groups span 2+ organisms. [src: functional_dark_matter] The widest are:

- OG03827 (carbon source) spans 6 organisms. [src: functional_dark_matter]
- OG02907 (nitrogen source) spans 6 organisms. [src: functional_dark_matter]
- OG01383 (pH) spans 5 organisms. [src: functional_dark_matter]
- OG03534 (stress) spans 5 organisms. [src: functional_dark_matter]
- OG01997 (stress) spans 4 organisms. [src: functional_dark_matter]

The report proposes stress experiments in MR-1 and P. putida N2C3 to give concordance data for OG01997. Adding nitrogen experiments would test OG02907 and OG01383 across several genetic backgrounds. [src: functional_dark_matter]

## Limits

Truly dark genes are poorly covered by this analysis. They are 4.2× less likely to have cross-organism orthologs (OR = 0.236), and their orthologs span a median of 1 organism versus 4 for annotation-lag genes. Only 3 of the 65 groups with concordance data contain truly dark genes. Ortholog data cover 3,449 pairs for 1,885 truly dark genes (29.3%) across 48 FB organisms. Bidirectional best hit (BBH) orthologs cover only 32 of 48 FB organisms, so truly dark genes from the other 16 lack concordance data. [src: truly_dark_genes] The 65-group result therefore mostly describes dark genes that already have orthologs in several organisms. See [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]].

## Related evidence

A different concordance test applies to cross-genus predictive genes. Condition-matched FB concordance of top Shapley-additive-explanations (SHAP) features was 18.7% against a 16.3% random baseline, or 1.19x enrichment. The report calls this a weak positive. It reads gene presence across genera and gene essentiality within a strain as different biological questions. [src: genotype_to_phenotype_enigma] See [[concepts/concordance-between-cross-genus-predictive-genes-and-within-strain-gene-fitness]]. Separately, an Acinetobacter baylyi ADP1 single-gene deletion analysis reaches the conclusion that condition-specific phenotyping greatly increases annotation yield. [src: adp1_deletion_phenotypes]

## Tensions

- The 65-group null (p=0.17) is read as support for H1. [src: functional_dark_matter] A non-significant difference alone does not show that dark genes are functional, and the truly dark subset is nearly absent from the tested groups. [src: truly_dark_genes]

## Open Directions

- Run the proposed stress and nitrogen experiments in MR-1 and P. putida N2C3 to test OG01997, OG02907 and OG01383. This would close the gap of few organisms with matching condition classes.
- Repeat the dark-versus-annotated comparison with an equivalence test or a confidence interval. Both medians are 1.0, so p=0.17 cannot show equivalence.
- Extend ortholog calls to the 16 FB organisms without BBH coverage. This would show whether truly dark genes are excluded by missing data.
- Test whether motility-concordant groups such as OG10428 and OG10455 cluster with known chemotaxis genes by genomic neighborhood.
