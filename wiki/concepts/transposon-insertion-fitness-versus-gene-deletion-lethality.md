---
type: "Concept"
description: "Why RB-TnSeq (random barcode transposon sequencing) calls disagree with complete-deletion knockout essentiality, across thresholds, and what each method measures; stops at choice of continuous predictor."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/module_conservation__REPORT.md"]
---
# Transposon insertion fitness versus gene deletion lethality

In Acinetobacter baylyi ADP1, RB-TnSeq (random barcode transposon sequencing) calls disagree with knockout (KO) essentiality at every threshold tested. The main evidence is the refined study [[summaries/adp1_triple_essentiality__REPORT]]. That study attributes the disagreement to the two methods measuring different things: TnSeq measures fitness cost, and KO measures lethality. The KO method removes the gene completely and yields no protein. [src: adp1_triple_essentiality] Reports on other organisms add a further point: a missing transposon-insertion signal can also come from gene size, sequence composition or position, so "essential" calls from insertion data are an upper bound. [src: conservation_vs_fitness, essential_genome]

## How far the calls disagree

Cohen's kappa was negative at all five thresholds (0.01, 0.025, 0.05, 0.10, 0.20). The report reads this as systematic disagreement worse than random chance. Threshold choice did not resolve the discordance. The optimal F1 was at 0.025, and even there F1 was only 0.077. [src: adp1_triple_essentiality]

| Threshold | Recall | Precision | F1 | Kappa |
|---|---|---|---|---|
| 0.01 | 18.8% | 4.8% | 0.076 | -0.139 [src: adp1_triple_essentiality] |
| 0.025 | 15.3% | 5.1% | 0.077 | -0.122 [src: adp1_triple_essentiality] |
| 0.05 | 7.9% | 5.8% | 0.067 | -0.081 [src: adp1_triple_essentiality] |
| 0.10 | 2.6% | 7.5% | 0.039 | -0.024 [src: adp1_triple_essentiality] |
| 0.20 | 0.4% | 4.3% | 0.008 | -0.014 [src: adp1_triple_essentiality] |

These values are for rich media, N=1,933 genes. [src: adp1_triple_essentiality]

The study tested five thresholds without formal multiple-testing correction. It argues that correction would not change the conclusion, because every threshold gives negative kappa. [src: adp1_triple_essentiality]

At the 0.05 cutoff, 1,933 genes were compared. Of these, 18 were true positives, 293 false positives, 211 false negatives and 1,411 true negatives. Specificity was 82.8%. F1 was 0.067 and kappa -0.081. The report also states that TnSeq catches only 7.9% (18/229) of KO-essential genes "at optimal threshold". The per-threshold table above lists 7.9% recall at 0.05, while it marks 0.025 as the optimal F1 threshold. [src: adp1_triple_essentiality] The claims do not say which criterion C27 means by "optimal".

## Where the calls differ

The 0.05 cutoff gives four categories. [src: adp1_triple_essentiality]

| Category | Genes (share) | Mean essentiality_fraction | Mean fitness |
|---|---|---|---|
| Both essential | 18 (0.9%) | 0.0969 | -1.18 [src: adp1_triple_essentiality] |
| Both dispensable | 1,411 (73.0%) | 0.0116 | -0.32 [src: adp1_triple_essentiality] |
| KO-essential, TnSeq-dispensable | 211 (10.9%) | 0.0034 | -0.79 [src: adp1_triple_essentiality] |
| KO-dispensable, TnSeq-essential | 293 (15.2%) | 0.1023 | -0.34 [src: adp1_triple_essentiality] |

The 18 genes called essential by both methods have the highest fitness cost of any category. The report treats them as unambiguous true positives. [src: adp1_triple_essentiality]

## What each method measures

The report states that transposon insertion is not gene deletion. A KO deletion removes the gene completely and yields no protein. A transposon insertion may still allow partial or truncated protein, read-through transcription, or functional domains upstream of the insertion. [src: adp1_triple_essentiality]

This explains the 211 KO-essential, TnSeq-dispensable genes. The report suggests that they tolerate partial function from transposon-disrupted alleles. Such genes are truly essential but rarely show fitness defects under TnSeq conditions. A gene can also be essential under KO conditions but dispensable under most TnSeq conditions. That gives a low essentiality_fraction despite high lethality. [src: adp1_triple_essentiality]

The 293 KO-dispensable, TnSeq-essential genes are read differently. The report suggests they are fitness-important but not lethal, so they matter for competitive fitness but not for viability. They cause slower growth, not zero growth. The report's summary is that fitness cost is not lethality. [src: adp1_triple_essentiality]

The report therefore suggests that RB-TnSeq in ADP1 likely measures fitness importance, not lethality. It assigns a different quantity to each method: FBA (flux balance analysis) measures metabolic necessity, KO measures lethality, TnSeq measures fitness cost, proteomics indicates expression requirement, and growth measurements capture condition-specific optimization. It calls KO experiments the best proxy for lethality, and says no single method is ground truth. [src: adp1_triple_essentiality]

This also limits the earlier ADP1 study. That study had no direct lethality measurements and used TnSeq as a proxy. It analyzed only TnSeq-dispensable genes (n=478). The report calls this constraint limiting because TnSeq misses most truly essential genes. [src: adp1_triple_essentiality]

Other reports point to related sources of bias. Transposon insertions can cause polar effects on downstream genes, which can potentially confound fitness measurements for AMR (antimicrobial resistance) genes in operons. [src: amr_fitness_cost] Essential genes are slightly shorter on average, which is consistent with some insertion bias. [src: conservation_vs_fitness] See also [[concepts/limits-of-transposon-based-essentiality-calls]].

## Insertion coverage as a non-biological source of missing calls

Several reports in other datasets caution that absent insertion data is not proof of essentiality. Two reports treat their essential-gene definition as an upper bound, because genes without insertions or fitness data may be short, in low-complexity or AT-rich sequence, or at scaffold edges. [src: conservation_vs_fitness, essential_genome] In the DvH analysis, gene length is confounded with fitness measurement quality, since shorter genes get fewer transposon insertions, and with core status, since core genes tend to be longer. [src: field_vs_lab_fitness] Singleton or novel genes may lack fitness data because of poor transposon coverage, not true neutrality. [src: fitness_effects_conservation] The reverse also holds: ICA (independent component analysis) modules capture only non-essential genes with measurable fitness variation and insertions, and 0 essential genes appear in any module, so essential genes are invisible to ICA. [src: module_conservation]

These coverage effects differ in kind from the ADP1 finding. In ADP1 the disagreement is with knockout experiments, and the report suggests partial function of insertion alleles as the explanation for the KO-essential, TnSeq-dispensable genes. [src: adp1_triple_essentiality] The coverage caveats concern insertion density and gene properties such as length and sequence composition. [src: conservation_vs_fitness, field_vs_lab_fitness]

## Choice of continuous predictor

The revision summary reports that fitness predicts essentiality better (AUC=0.70-0.73, area under curve) than essentiality_fraction (AUC=0.34-0.40). [src: adp1_triple_essentiality] A related report interprets ADP1 essentiality as varying continuously across conditions, not forming discrete functional categories. [src: adp1_deletion_phenotypes] See [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]].

## Caveats

- The refined study reports systematic discordance (κ<0) between TnSeq and knockout experiments. [src: adp1_triple_essentiality]
- A separate ADP1 report suggests that module-structure differences from Escherichia coli may reflect deletion versus chemical perturbation methods, or a more interconnected ADP1 metabolism. [src: adp1_deletion_phenotypes]
- Essential-gene definitions based on missing insertions are upper bounds. [src: conservation_vs_fitness, essential_genome]

## Follow-up the reports propose

The reports propose four analyses. One report proposes investigating the 211 KO-essential, TnSeq-dispensable genes to understand tolerance of partial function. It also proposes comparing N-terminal and C-terminal insertion effects and testing whether transposon position affects phenotype. It proposes running TnSeq in media identical to the KO experiments, to test whether condition matching improves concordance and to separate condition effects from method effects. [src: adp1_triple_essentiality] A second report proposes testing the 227 genes where FBA and TnSeq disagree for enrichment in particular pathways or regulatory functions. [src: acinetobacter_adp1_explorer]

## Open Directions

- Characterize the 211 KO-essential, TnSeq-dispensable genes for partial-function tolerance, which would test the partial-function explanation.
- Map insertion position within genes (N-terminal versus C-terminal) against phenotype, which would test the truncated-protein explanation.
- Run condition-matched TnSeq alongside KO, which would separate condition effects from method effects.
- Test the 227 FBA–TnSeq discordant genes for pathway or regulatory enrichment, to guide model refinement.
- Clarify whether the 7.9% (18/229) figure refers to the 0.05 cutoff or the optimal-F1 threshold, by recomputing recall at 0.025.
- Regress insertion density on gene length and GC content in ADP1 to see how much of the 293 TnSeq-essential, KO-dispensable calls are coverage artefacts rather than fitness cost.
