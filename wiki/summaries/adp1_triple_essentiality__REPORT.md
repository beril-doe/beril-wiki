---
type: "Summary"
description: "Summary of the project Triple Essentiality Concordance Analysis for *Acinetobacter baylyi* ADP1."
doc_type: "short"
full_text: "sources/adp1_triple_essentiality__REPORT.md"
---
# Triple Essentiality Concordance Analysis for *Acinetobacter baylyi* ADP1

This report asks how well flux balance analysis (FBA), random barcode transposon sequencing (RB-TnSeq), knockout phenotypes, mutant growth rates and proteomics agree as predictors of gene essentiality in *Acinetobacter baylyi* ADP1. Its main answer is that the methods measure different biology, so none is ground truth. The evidence comes from one organism, in an original study and a refined study (Henry, 2026-02-19). [src: adp1_triple_essentiality]

## Key Findings

### FBA is moderately concordant with knockouts but blind to growth variation

FBA agrees moderately with knockout essentiality (κ≈0.49, F1≈0.62-0.67). It does better in minimal media (F1=0.67) than rich media (F1=0.62). It does not predict growth defects among TnSeq-dispensable genes (p=0.63). That null result covers 478 genes (chi-squared = 0.93, p = 0.63) and is reported as robust across Q10–Q35 thresholds. Only at Q40 did a marginal association appear (p = 0.048). The report explains the null by FBA being a threshold classifier that predicts zero growth, not growth magnitude. Condition-specific flux correlations are also weak (ρ = -0.26 to +0.25). The null is limited because all 478 genes are TnSeq-dispensable, so it says nothing about essential genes. The report states that FBA predictions need experimental validation. [src: adp1_triple_essentiality]

See [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]] and [[concepts/metabolic-model-prediction-of-growth-defects-among-dispensable-genes]].

### Aromatic degradation is a systematic FBA gap

Aromatic degradation genes are enriched among FBA-discordant genes (OR=9.7). The test used Fisher's exact test with BH-FDR correction across 157 discordant genes. Almost all discordant aromatic genes were blocked in FBA yet showed growth defects. The report reads this as a gap in the model's environmental assumptions, not in network topology, and notes that FBA lacks aromatic substrates. This explanation is the report's interpretation. Separately, the report suggests that experimental media may contain trace aromatics from yeast extract or agar impurities. Lipid metabolism, by contrast, is well captured (OR = 0.34). [src: adp1_triple_essentiality]

### RB-TnSeq disagrees with knockouts, while continuous measures do better

RB-TnSeq disagrees systematically with knockout experiments (κ<0 at all thresholds), which the report attributes to TnSeq measuring fitness cost rather than lethality. No threshold fixed this. Of knockout-essential genes, only 7.9% (18/229) are caught by TnSeq at the 0.05 threshold. Continuous essentiality fraction performs worse than random (AUC 0.344 in rich media), while inverted fitness reaches AUC 0.700. The report therefore recommends continuous fitness scores. [src: adp1_triple_essentiality] See [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality]] and [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]].

### Proteomics adds an independent signal

Averaged proteomics across 7 *Acinetobacter* strains correlates with essentiality (r=0.35, AUC=0.74), and essential genes are expressed 6.5-fold higher. The report presents this as independent validation, absent from the original study. [src: adp1_triple_essentiality]

### Growth importance is condition-dependent

Of 478 genes, 333 (70%) show condition-specific growth defects, and mean pairwise defect correlation across conditions is 0.38. The report concludes that neither FBA nor TnSeq captures this continuous variation. Together, these results support the report's view that each method captures a different phenomenon. [src: adp1_triple_essentiality]

## Continuous fitness versus essentiality fraction as essentiality predictors

In *Acinetobacter baylyi* ADP1, continuous fitness predicts essentiality better than the continuous essentiality fraction does. The report recommends continuous fitness scores for TnSeq analysis. [src: adp1_triple_essentiality] The evidence comes from ROC analyses in one organism, in rich and minimal media. See [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]] for the wider question.

### Fitness beats essentiality fraction

Inverted fitness reached AUC (area under curve) 0.70-0.73, while essentiality_fraction scored AUC<0.5. The refined analysis tested both predictors and gave essentiality_fraction AUC=0.34-0.40, worse than random. The report calls fitness the best TnSeq predictor across both media types. [src: adp1_triple_essentiality]

The refined study inverted fitness (fitness × -1). Negative fitness indicates a defect, so higher inverted fitness, meaning more negative original fitness, should predict essentiality. [src: adp1_triple_essentiality]

| Predictor | Media | AUC | Genes | Report's label |
|---|---|---|---|---|
| Fitness (inverted) | Rich | 0.700 | 1,933 | Fair, best predictor [src: adp1_triple_essentiality] |
| Fitness (inverted) | Minimal | 0.725 | 2,011 | Fair, best TnSeq-based predictor [src: adp1_triple_essentiality] |
| Proteomics (log2) | Minimal | 0.743 | 2,288 | Fair to very good, best overall continuous predictor [src: adp1_triple_essentiality] |
| Essentiality fraction | Rich | 0.344 | 1,933 | Worse than random [src: adp1_triple_essentiality] |
| Essentiality fraction | Minimal | 0.403 | 2,011 | Worse than random [src: adp1_triple_essentiality] |

### Proposed explanations

The report offers these as suggestions about why essentiality fraction fails.

- An AUC below 0.5 suggests that essentiality fraction measures something orthogonal to lethality. [src: adp1_triple_essentiality]
- Essentiality fraction may aggregate across too many diverse conditions. [src: adp1_triple_essentiality]
- Fitness may capture growth cost more directly than essentiality fraction. [src: adp1_triple_essentiality]

The report concludes that both ADP1 studies show continuous growth or fitness metrics capture biology that binary classifications miss. [src: adp1_triple_essentiality]

## FBA concordance with knockout essentiality in rich and minimal media

Flux balance analysis (FBA) shows moderate concordance with experimental knockout essentiality in *Acinetobacter baylyi* ADP1, and it does somewhat better in minimal media than in rich media. The evidence is a single organism, scored as confusion-matrix statistics against knockout calls in the refined study. The report states that FBA predictions need experimental validation. [src: adp1_triple_essentiality]

### Headline concordance

The report summarises FBA agreement with experimental knockouts as moderate, with Cohen's kappa of about 0.49 and F1 of about 0.62-0.67. It says the moderate concordance applies at the essential/dispensable boundary. The reported recall for essential genes is 60.8% in rich media and 65.6% in minimal media. The refined study found this moderate concordance with knockout lethality (κ≈0.49). [src: adp1_triple_essentiality]

The report names Durot et al. (2008) as the source of an original report of about 75% FBA-TnSeq concordance. The refined study's binary essential/non-essential FBA calls come from ModelSEED predictions. The refined study classified 866 genes by FBA in rich media and 866 genes in minimal media. The FBA-versus-knockout comparisons below used 724 genes in rich media and 833 genes in minimal media. [src: adp1_triple_essentiality]

### Rich versus minimal media

FBA scored higher in minimal media (F1=0.673) than in rich media (F1=0.624). Kappa was 0.486 in rich media and 0.493 in minimal media. [src: adp1_triple_essentiality]

| Measure | Rich media (N = 724 genes) | Minimal media (N = 833 genes) |
|---|---|---|
| True positives | 164 [src: adp1_triple_essentiality] | 229 [src: adp1_triple_essentiality] |
| False positives | 92 [src: adp1_triple_essentiality] | 102 [src: adp1_triple_essentiality] |
| False negatives | 106 [src: adp1_triple_essentiality] | 120 [src: adp1_triple_essentiality] |
| True negatives | 362 [src: adp1_triple_essentiality] | 382 [src: adp1_triple_essentiality] |
| Recall | 60.8% [src: adp1_triple_essentiality] | 65.6% [src: adp1_triple_essentiality] |
| Precision | 64.0% [src: adp1_triple_essentiality] | 69.2% [src: adp1_triple_essentiality] |
| Specificity | 79.7% [src: adp1_triple_essentiality] | 78.9% [src: adp1_triple_essentiality] |
| F1 | 0.624 [src: adp1_triple_essentiality] | 0.673 [src: adp1_triple_essentiality] |
| Cohen's kappa | 0.486 [src: adp1_triple_essentiality] | 0.493 [src: adp1_triple_essentiality] |

The report describes kappa in both media as moderate agreement. In rich media, FBA caught 61% of truly essential genes, and its essential calls had a precision of 64.0%. [src: adp1_triple_essentiality]

### Interpretation and use

The report reads FBA as a reasonable predictor with moderate concordance. It tentatively attributes the better minimal-media result to tighter metabolic constraints and to FBA assumptions that better match reality. This is the report's explanation, not a tested result. For essentiality prediction, it recommends FBA as a first-pass computational screen, with moderate agreement (κ≈0.49) to expect. The report also says FBA does not predict growth defects among TnSeq-dispensable genes (p=0.63). [src: adp1_triple_essentiality]

For wider context, see [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]] and [[entities/flux-balance-analysis]].

## Systematic disagreement between RB-TnSeq and knockout essentiality

In *Acinetobacter baylyi* ADP1, RB-TnSeq calls disagree systematically with knockout essentiality calls: kappa is below zero at every threshold tested. The report attributes this to RB-TnSeq measuring fitness cost rather than lethality. [src: adp1_triple_essentiality] See also [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality]].

### Threshold choice does not rescue concordance

None of the 5 thresholds tested (0.01, 0.025, 0.05, 0.10, 0.20) gave a positive kappa, so threshold choice did not resolve the discordance. The essentiality_fraction distribution had mean=0.026 and median=0.0. The report reads the negative kappa as systematic disagreement, worse than random chance. [src: adp1_triple_essentiality]

The table gives the rich-media threshold scan (N=1,933 genes), one row per threshold [src: adp1_triple_essentiality]:

| Threshold | Recall | Precision | F1 | Kappa | Report's reading |
|---|---|---|---|---|---|
| 0.01 | 18.8% | 4.8% | 0.076 | -0.139 | Poor [src: adp1_triple_essentiality] |
| 0.025 | 15.3% | 5.1% | 0.077 | -0.122 | Optimal F1 [src: adp1_triple_essentiality] |
| 0.05 | 7.9% | 5.8% | 0.067 | -0.081 | Poor [src: adp1_triple_essentiality] |
| 0.10 | 2.6% | 7.5% | 0.039 | -0.024 | Very poor [src: adp1_triple_essentiality] |
| 0.20 | 0.4% | 4.3% | 0.008 | -0.014 | Very poor [src: adp1_triple_essentiality] |

Even the F1-optimal threshold gave an F1 of only 0.077. Elsewhere the report states that at the optimal threshold TnSeq catches only 7.9% (18/229) of knockout-essential genes. That 7.9% matches the recall in the 0.05 row of the table, whereas the table labels 0.025 as the F1-optimal threshold. [src: adp1_triple_essentiality]

### Concordance breakdown at cutoff 0.05

Only 18 genes were essential by both methods. Most genes were dispensable by both, and the discordant genes outnumber the concordant essential ones. The counts below are from the rich-media comparison (TnSeq at 0.05 versus knockout) [src: adp1_triple_essentiality]:

- Both essential: 18 genes (0.9%). [src: adp1_triple_essentiality]
- Both dispensable: 1,411 genes (73.0%). [src: adp1_triple_essentiality]
- Knockout-essential but TnSeq-dispensable: 211 genes (10.9%), called false negatives. [src: adp1_triple_essentiality]
- Knockout-dispensable but TnSeq-essential: 293 genes (15.2%), called false positives. [src: adp1_triple_essentiality]

Further metrics at this cutoff were recall 7.9%, precision 5.8% and specificity 82.8%. F1 was 0.067 and kappa -0.081. [src: adp1_triple_essentiality]

### Profile of each category

The report characterized mean essentiality_fraction and fitness for each category. Essentiality fraction is the fraction of conditions with a fitness defect. Fitness is the growth-rate cost of disruption. [src: adp1_triple_essentiality]

| Category | Genes | Mean essentiality_fraction (SD) | Mean fitness (SD) |
|---|---|---|---|
| Knockout-essential, TnSeq-dispensable | 211 (10.9%) | 0.0034 (0.010) [src: adp1_triple_essentiality] | -0.79 (0.93) [src: adp1_triple_essentiality] |
| Knockout-dispensable, TnSeq-essential | 293 (15.2%) | 0.1023 (0.118) [src: adp1_triple_essentiality] | -0.34 (0.66) [src: adp1_triple_essentiality] |
| Both dispensable | 1,411 (73.0%) | 0.0116 (0.016) [src: adp1_triple_essentiality] | -0.32 (0.60) [src: adp1_triple_essentiality] |
| Both essential | 18 (0.9%) | 0.0969 (0.041) [src: adp1_triple_essentiality] | -1.18 (1.49) [src: adp1_triple_essentiality] |

The report calls the 18 genes essential by both methods the unambiguous "true positives". They have the highest fitness cost of any category. [src: adp1_triple_essentiality]

### Proposed explanations

The report words these explanations as likely or possible. [src: adp1_triple_essentiality]

- **Transposon insertion is not gene deletion.** The report says RB-TnSeq captures different biology than complete gene deletion. [src: adp1_triple_essentiality] A knockout deletion removes the gene completely and gives zero protein. [src: adp1_triple_essentiality] A transposon insertion may still allow partial or truncated protein, read-through transcription, or functional domains upstream of the insertion. [src: adp1_triple_essentiality]
- **Partial function.** The report suggests that the 211 knockout-essential, TnSeq-dispensable genes tolerate partial function from transposon-disrupted alleles. [src: adp1_triple_essentiality] It uses this to explain their mean essentiality_fraction of 0.0034. [src: adp1_triple_essentiality] It reads them as truly essential genes that rarely show fitness defects in TnSeq conditions. [src: adp1_triple_essentiality]
- **Fitness cost without lethality.** The report suggests that the 293 knockout-dispensable, TnSeq-essential genes are fitness-important but not lethal. [src: adp1_triple_essentiality] It explains their mean essentiality_fraction of 0.10 by defects that slow growth without stopping it. [src: adp1_triple_essentiality] It describes them as important for competitive fitness but not for viability. Their mean fitness of -0.34 is a lower cost than in the knockout-essential genes. [src: adp1_triple_essentiality]
- **Different conditions.** Knockout experiments use defined LB or minimal media. [src: adp1_triple_essentiality] Fitness Browser TnSeq spans diverse conditions across many studies. [src: adp1_triple_essentiality] Essentiality_fraction aggregates across conditions. [src: adp1_triple_essentiality] A gene could therefore be essential under the knockout conditions yet dispensable under most TnSeq conditions. It would then have a low essentiality_fraction despite high lethality. [src: adp1_triple_essentiality]
- **Magnitude over breadth.** The report states that the magnitude of growth cost correlates with lethality better than the fraction of conditions with any fitness defect. [src: adp1_triple_essentiality] It concludes that RB-TnSeq likely measures fitness importance rather than lethality. [src: adp1_triple_essentiality]

The knockout side asks whether the organism can survive without the gene. [src: adp1_triple_essentiality]

## Proteomic expression as a predictor of essentiality

In *Acinetobacter baylyi* ADP1, protein expression separates essential genes from dispensable ones. The report presents this as a new, independent line of evidence, using proteomics averaged across 7 *Acinetobacter* strains. Essential genes are expressed 6.5-fold higher, with Pearson r=0.35 and AUC (area under curve)=0.74. [src: adp1_triple_essentiality]

### What was added and tested

The refined study added average log2 proteomics expression across 7 *Acinetobacter* strains. It covers 2,383 genes from the KBase Data Lakehouse. It tested the hypothesis that essential genes require robust expression. Locus tags were parsed from feature IDs by searching for `[locus_tag=` and extracting up to `]`. The report describes proteomics as protein abundance across strains or conditions, used as a continuous measure of expression. [src: adp1_triple_essentiality]

### Expression difference

The minimal-media comparison used 2,288 genes: 464 essential and 1,824 dispensable. Essential genes had mean log2 expression 28.43 ± 2.94. Dispensable genes had 25.73 ± 2.96. The difference was 2.70 log2 units, or 6.5-fold. A [[entities/mann-whitney-u-test|Mann-Whitney U test]] gave p = 9.91×10⁻⁵⁹. [src: adp1_triple_essentiality]

### Correlation and prediction

Expression correlated positively with essentiality. Pearson r was 0.345 (p = 5.32×10⁻⁶⁵). Spearman ρ was 0.338 (p = 3.28×10⁻⁶²). The ROC AUC was 0.743, which the report calls a fair-to-good predictor. [src: adp1_triple_essentiality]

The report compares this AUC with other predictors. It calls proteomics comparable to fitness (AUC=0.70-0.73) and better than FBA (flux balance analysis, ~60-70% accuracy). It also calls proteomics a best continuous predictor alongside fitness. [src: adp1_triple_essentiality] See [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]].

### Interpretation

These points are the report's interpretation, not separate measurements.
- It treats proteomics as independent validation of knockout essentiality. [src: adp1_triple_essentiality]
- It says the analysis was not part of the original study. [src: adp1_triple_essentiality]
- It calls this the first integration of proteomics into ADP1 essentiality analysis. It says this strongly supports knockout essentiality as a meaningful biological category. [src: adp1_triple_essentiality]
- It reasons that essential functions need robust expression for viability. [src: adp1_triple_essentiality]
- It says dispensable genes can function at lower expression. [src: adp1_triple_essentiality]
- It says expression reflects functional importance independently of growth or fitness. [src: adp1_triple_essentiality]

For minimal-media studies, the report calls proteomics and FBA complementary. Proteomics validates essentiality (AUC=0.74). FBA predicts metabolic requirement (F1=0.67). [src: adp1_triple_essentiality]

## Aromatic degradation genes as systematic FBA discordance

The report found that aromatic degradation genes are enriched among the *Acinetobacter baylyi* ADP1 genes where flux balance analysis (FBA) disagrees with experiment (OR = 9.7, where OR is the odds ratio), and it reads this as a systematic model gap. The enrichment comes from a Fisher's exact test with Benjamini-Hochberg false discovery rate (BH-FDR) correction on one organism. The environmental explanation is the report's interpretation, and the report recommends testing it in future work. [src: adp1_triple_essentiality]

### Enrichment result

The test used RAST function annotations with 100% gene coverage on the 157 discordant genes. Two functional categories showed significant enrichment among them. Aromatic degradation was strongly enriched (OR = 9.70, q = 0.012). Of 11 aromatic degradation genes, 9 were discordant. Lipid metabolism was depleted (OR = 0.34, q = 0.042), and only 7 of 46 lipid metabolism genes were discordant. The report suggests the model handles lipid pathways more accurately than aromatic catabolism. [src: adp1_triple_essentiality]

Pangenome status was overwhelmingly core across all concordance classes (93–100%). It showed no significant enrichment in discordant genes (Fisher OR = 0.89, p = 0.80). [src: adp1_triple_essentiality]

### Direction of the discordance

Almost all discordant aromatic degradation genes were FBA-under-predicted. The model assigned them zero flux (blocked), yet deleting them impaired growth. A directional analysis gave OR = 12.0, q = 0.004 for FBA-under-prediction. The refined study confirms this under-prediction for genes that are blocked in FBA but KO-essential or show a growth defect. The report calls aromatic genes systematically under-predicted and aromatic degradation the main source of FBA discordance. [src: adp1_triple_essentiality]

The discordant genes include enzymes of the beta-ketoadipate pathway: 4-carboxymuconolactone decarboxylase and beta-ketoadipate enol-lactone hydrolase. The report presents these as central to ADP1's well-characterized aromatic catabolism. It describes ADP1 as renowned for aromatic compound metabolism (Barbe et al. 2004) and the pathway as a signature feature. [src: adp1_triple_essentiality]

### Proposed explanation

The report attributes the zero-flux predictions to the model's minimal medium, which lacks aromatic substrates. It therefore calls the problem a systematic gap in environmental assumptions, not in network topology. For the observed growth defects, it offers two explanations: trace aromatics in the experimental media, or moonlighting gene functions. It suggests the trace aromatics could come from yeast extract or agar impurities. [src: adp1_triple_essentiality] These are proposed explanations.

### Proposed follow-up

The report recommends adding trace aromatic compounds to the minimal-media definition. It would then test whether aromatic degradation discordance resolves, and match the in silico environment to experimental reality. Its future-work item adds a test of the beta-ketoadipate pathway and an update based on measured media composition. The OR = 9.7 comes from the original study. [src: adp1_triple_essentiality]

## FBA class and growth defects among TnSeq-dispensable genes

In *Acinetobacter baylyi* ADP1, flux balance analysis (FBA) class does not predict growth defects among transposon sequencing (TnSeq)-dispensable genes. The null result is stated for 478 genes and held across most defect thresholds, so it rests on direct tests, though only in one organism and one gene set. [src: adp1_triple_essentiality]

### The constraint on the gene set

All 478 genes with TnSeq, FBA and growth data are TnSeq-dispensable on minimal media. This restricts the original analysis to growth effects among dispensable genes. The report calls this constraint limiting, because TnSeq misses most truly essential genes. It cites 7.9% (18/229) of KO-essential genes caught by TnSeq at the 0.05 threshold in its refined study. [src: adp1_triple_essentiality]

### Main test

The original analysis set a growth defect at the 25th percentile (Q25) of each condition's growth-rate distribution. Each condition is thresholded independently, and a gene is flagged if it has a defect on at least one of 8 conditions. The background rate is 72% of 478 genes. The report says 90% would be expected if conditions were independent, and attributes the lower observed rate to inter-condition correlation. The study tested FBA class against defects with chi-squared and Kruskal-Wallis tests. [src: adp1_triple_essentiality]

FBA class was not significantly associated with defect status (chi-squared = 0.93, p = 0.63, 2 df). The Kruskal-Wallis test on mean growth rates was also non-significant (H = 1.67, p = 0.43). [src: adp1_triple_essentiality] The defect rates by class were:

| FBA class | Genes with growth defects |
|---|---|
| FBA-essential | 73.1% (57/78) [src: adp1_triple_essentiality] |
| FBA-variable | 73.5% (150/204) [src: adp1_triple_essentiality] |
| FBA-blocked | 69.4% (136/196) [src: adp1_triple_essentiality] |

The report describes the rate as uniform (~70-73%) across classes. [src: adp1_triple_essentiality]

### Threshold sensitivity

The study repeated the test at Q10, Q15, Q20, Q25, Q30, Q35 and Q40. The null result held from Q10 through Q35, and the report notes Q25 as the standard choice. Only at Q40 did a marginal association appear, which the report attributes to a slight divergence between FBA-essential and FBA-blocked rates (90% vs 81%). [src: adp1_triple_essentiality]

| Threshold | All genes | Essential | Variable | Blocked | Chi-squared p |
|---|---|---|---|---|---|
| Q10 | 41% | 41% | 42% | 41% | 0.985 [src: adp1_triple_essentiality] |
| Q15 | 56% | 55% | 57% | 55% | 0.887 [src: adp1_triple_essentiality] |
| Q20 | 65% | 65% | 68% | 62% | 0.405 [src: adp1_triple_essentiality] |
| Q25 | 72% | 73% | 74% | 69% | 0.629 [src: adp1_triple_essentiality] |
| Q30 | 77% | 79% | 79% | 73% | 0.313 [src: adp1_triple_essentiality] |
| Q35 | 82% | 85% | 85% | 77% | 0.058 [src: adp1_triple_essentiality] |
| Q40 | 85% | 90% | 88% | 81% | 0.048 [src: adp1_triple_essentiality] |

### Growth data cannot break FBA–TnSeq ties

Because all 478 genes are TnSeq-dispensable, the discordant genes are the 78 FBA-essential ones. Of these, 57/78 (73%) show growth defects, which matches the 72% background rate. The other 21/78 (27%) grow normally, which the report calls FBA over-prediction. [src: adp1_triple_essentiality]

FBA-blocked genes have zero predicted flux (n=196). Of these, 136/196 (69%) show defects, which the report calls FBA under-prediction. The other 60/196 (31%) grow normally, consistent with FBA. Defect rates are uniform across classes, so growth measurements do not differentially validate FBA-essential versus FBA-blocked predictions. The report concludes that growth measurements do not work as a tie-breaker for FBA predictions and give independent information. [src: adp1_triple_essentiality]

### Report's explanation

The following is the report's interpretation, not a separate measurement. It says FBA is a threshold classifier. It predicts whether a knockout reduces growth to zero, not how much growth falls. A gene with 95% of wild-type growth and one with 5% are both "dispensable", and FBA cannot tell them apart. Among dispensable genes, growth rates vary from 10% to 100% of wild-type. The report attributes this variation to condition-specific pathway usage, not core essentiality. Within the non-lethal space, FBA gives no growth-rate information. The same p=0.63 result is restated across the report. [src: adp1_triple_essentiality]

See also [[concepts/metabolic-model-prediction-of-growth-defects-among-dispensable-genes]] and [[entities/flux-balance-analysis]].

## Condition-specific growth defects and FBA flux correlations

FBA (flux balance analysis) flux explains little of the condition-specific growth of *Acinetobacter baylyi* ADP1 mutants. Across six matched carbon sources the Spearman correlations are weak and mixed in sign, and most genes show growth defects on some conditions but not others. The evidence comes from one organism and one original analysis. [src: adp1_triple_essentiality]

### FBA flux versus mutant growth

The original analysis took per-condition FBA flux from the `gene_phenotypes` table for 6 matched carbon sources. It correlated flux with growth rate using Spearman correlations. The report summarises the range as ρ = -0.26 to +0.25. [src: adp1_triple_essentiality] In the table, acetate, asparagine and glucarate have p ≤ 0.005. Glucose, butanediol and lactate are non-significant.

| Carbon source | n genes | Spearman ρ | p | Note |
|---|---|---|---|---|
| Glucose | 387 | -0.021 | 0.677 | no correlation [src: adp1_triple_essentiality] |
| Acetate | 352 | -0.153 | 0.004 | weak negative [src: adp1_triple_essentiality] |
| Asparagine | 286 | -0.257 | <0.001 | strongest reported [src: adp1_triple_essentiality] |
| Butanediol | 137 | -0.145 | 0.092 | non-significant weak trend [src: adp1_triple_essentiality] |
| Glucarate | 127 | +0.246 | 0.005 | positive [src: adp1_triple_essentiality] |
| Lactate | 135 | -0.160 | 0.065 | non-significant weak trend [src: adp1_triple_essentiality] |

The report reads the negative asparagine correlation as biologically expected. Higher FBA flux through a gene should mean a larger growth impact when the gene is deleted. The positive glucarate correlation is opposite to that prediction. The report suggests it reflects condition-specific model inaccuracies. That explanation is a suggestion, not a tested result. [src: adp1_triple_essentiality]

### Condition-specific growth defects

Most of the 478 genes have defects on some conditions but not all. Of these genes, 333 (70%) showed condition-specific growth defects. Ten (2%) had defects across all 8 conditions, and 135 (28%) had no defect on any condition. The mean pairwise defect correlation across conditions was 0.38 (range: -0.03 to 1.0). The report reads this as moderate but incomplete overlap in the genes required on different carbon sources. [src: adp1_triple_essentiality]

One caveat limits the "any defect" figure. The Q25 threshold flags ~25% of genes per condition, so aggregating over 8 conditions gives a high background rate by design. Under independence the expected rate is 1 − 0.75⁸ = 90%, against 72% observed. [src: adp1_triple_essentiality]

### What this means

The report concludes that growth importance is condition-dependent and continuous. Mutant growth rates vary by condition in ways that FBA class does not capture. Neither FBA class nor TnSeq (transposon sequencing) essentiality captures this variation. The report attributes the variation to metabolic pathway usage that varies by substrate. It measures the outcome as substrate-specific growth rates and condition-dependent growth defect magnitudes. [src: adp1_triple_essentiality]

### Proposed follow-up

For dispensable genes, the report recommends growth assays on specific carbon sources, because FBA cannot predict their growth defects. It proposes using continuous flux values instead of a binary essentiality class, with linear or rank regression against growth rate, which may capture quantitative growth effects. It also proposes condition-specific FBA simulations that match each carbon source to its growth assay, to test whether per-condition predictions improve. [src: adp1_triple_essentiality] See also [[concepts/condition-specific-fitness-correlation-across-carbon-sources]] and [[concepts/metabolic-model-prediction-of-growth-defects-among-dispensable-genes]].

The report states that this analysis supports the finding that 70% of genes show condition-specific defects. [src: adp1_triple_essentiality]

## Study scope, collaborators and the distinct biology each method measures

This section covers what the report set out to compare in *Acinetobacter baylyi* ADP1, who did the work, and what each method measures. The report argues that the methods measure different biology, so no single one is ground truth. [src: adp1_triple_essentiality] The evidence is a comparison within one organism.

### Scope of the two studies

The report evaluates how well flux balance analysis (FBA), random barcode transposon sequencing (RB-TnSeq), knockout phenotypes, mutant growth rates and proteomics agree as predictors of gene essentiality. The original study (Dehal, 2026-02-18) asked whether FBA correctly predicts growth defects among transposon sequencing (TnSeq)-dispensable genes. It also asked whether growth measurements can resolve FBA–TnSeq disagreements. The refined study (Henry, 2026-02-19) compared FBA, RB-TnSeq at several thresholds, knockout experiments and proteomics across rich and minimal media. It asked how well FBA, RB-TnSeq and proteomics agree with experimental knockout truth across all genes. It also asked what continuous predictors (fitness, expression) show that binary classifications miss. [src: adp1_triple_essentiality]

The refined study widened the gene set and added ground truth:

- The original analysis covered only TnSeq-dispensable genes (n=478) with a single binary TnSeq classification. The refined study covered all genes (n=5,852), including TnSeq-essential genes, at RB-TnSeq thresholds 0.01, 0.025, 0.05, 0.10 and 0.20. [src: adp1_triple_essentiality]
- The original study had no direct lethality measurements and used TnSeq as a proxy. [src: adp1_triple_essentiality] The refined study used experimental knockout data from de Berardinis et al. (2008) as biological ground truth. [src: adp1_triple_essentiality]
- The original study used mutant growth rates on 8 carbon sources as a continuous predictor. The refined study used fitness from TnSeq data. [src: adp1_triple_essentiality]

### What each method measures

The report says the experimental methods measure fundamentally different aspects of gene importance, and it names five distinct biological phenomena. In the original study, TnSeq captured lethal or severe fitness impairment. FBA captured metabolic flux requirement in silico, and growth measurements captured condition-specific growth-rate optimization. The summary view assigns FBA to metabolic necessity, knockouts to lethality, TnSeq to fitness cost, proteomics to expression requirement and growth to condition-specific optimization. [src: adp1_triple_essentiality]

| Method | Measures | Output | Use stated by report |
|---|---|---|---|
| Knockout | Lethality | Binary (lethal/viable) | Ground truth for essentiality [src: adp1_triple_essentiality] |
| FBA | Metabolic necessity | Binary (essential/dispensable) | First-pass computational screen [src: adp1_triple_essentiality] |
| TnSeq (fitness) | Growth rate cost | Continuous | Fitness effects, gene importance [src: adp1_triple_essentiality] |
| TnSeq (essentiality fraction) | Cross-condition fitness | Continuous (poor for lethality) | Condition-dependent importance [src: adp1_triple_essentiality] |
| Proteomics | Expression requirement | Continuous | Validates essentiality [src: adp1_triple_essentiality] |
| Growth assays | Condition-specific optimization | Continuous per condition | Metabolic pathway usage [src: adp1_triple_essentiality] |

Knockout lethality is the absolute requirement for viability. It is measured by complete gene deletion and viable colony formation, and DNA replication, cell division and core metabolic pathways are examples. FBA metabolic necessity asks whether flux through a gene is required for growth in defined media, given environmental constraints. The report cautions that FBA depends on environmental assumptions, such as missing aromatic substrates. Fitness cost is growth-rate optimization and competitive fitness, measured continuously by transposon-insertion fitness and mutant growth rates. The report stresses that fitness cost is not lethality, because many genes impose a fitness cost without being lethal. [src: adp1_triple_essentiality]

The report says no single method is ground truth, and that integrating complementary methods gives the most complete picture. It calls knockouts the best proxy for lethality, while fitness, expression and growth rates reveal additional biology. In its revision summary, TnSeq systematically disagrees with knockouts (κ<0). Fitness predicts essentiality better (AUC=0.70-0.73, area under curve) than essentiality fraction (AUC=0.34-0.40). [src: adp1_triple_essentiality] See [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]] and [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality]].

### Interpretation advice for TnSeq

The report recommends allowing for partial gene function in transposon mutants, through truncated proteins or read-through transcription. It notes this differs mechanistically from complete gene deletion. It also cautions that essentiality fraction mixes diverse conditions, so condition-matched comparisons are more informative. [src: adp1_triple_essentiality]

### Proposed follow-up work

- Investigate the 211 knockout-essential/TnSeq-dispensable genes to understand tolerance of partial function. [src: adp1_triple_essentiality]
- Analyze N-terminal versus C-terminal insertion effects, and test whether transposon position affects phenotype. [src: adp1_triple_essentiality]
- Develop a machine-learning predictor combining FBA, fitness and proteomics, which may outperform any single method. [src: adp1_triple_essentiality]
- Test predictions experimentally in ADP1: validate high-confidence FBA predictions, confirm proteomics-based predictions and resolve ambiguous cases. [src: adp1_triple_essentiality]
- Run TnSeq in media identical to the knockout experiments. This would test whether condition matching improves concordance and separate condition effects from method effects. [src: adp1_triple_essentiality]
- Expand to other *Acinetobacter* species across the pangenome. This would compare species with different aromatic degradation capabilities and identify species-specific versus universal patterns. [src: adp1_triple_essentiality]

### Collaborators, resources and funding

Paramvir Dehal (ORCID 0000-0001-5810-2497, Lawrence Berkeley National Laboratory, US Department of Energy) conducted the original study dated 2026-02-18. Christopher Henry (ORCID 0000-0001-8058-9123, same institution) conducted the refined analysis and integration dated 2026-02-19. The report builds on the de Berardinis et al. (2008) knockout collection and the Durot et al. (2008) FBA metabolic model. It uses Fitness Browser RB-TnSeq aggregation (fit.genomics.lbl.gov) and acknowledges the KBase Data Lakehouse infrastructure. Funding came from the U.S. Department of Energy, Office of Science, Biological and Environmental Research. [src: adp1_triple_essentiality]

## Data sources, ground truth definitions and statistical methods

The ground truth for the ADP1 triple-essentiality report is the de Berardinis et al. (2008) knockout collection. The report compares it with transposon sequencing (TnSeq) and flux balance analysis (FBA) predictions. [src: adp1_triple_essentiality]

### Data sources: original study

The original analysis used binary TnSeq essentiality classifications from the [[entities/fitness-browser]], measured in minimal media. It used essential, variable or blocked FBA predictions from a ModelSEED metabolic model in minimal media. Mutant growth data came from de Berardinis et al. (2008). They cover deletion mutants on 8 carbon sources: glucose, acetate, asparagine, butanediol, glucarate, lactate, pyruvate and succinate. Gene annotations were COG categories, KEGG pathways, RAST functions and pangenome cluster assignments. [src: adp1_triple_essentiality]

### Primary sources and provenance

The knockout collection supplied mutant growth rates on 8 carbon sources for the original study. It supplied essentiality ground truth, as calls in rich (LB) and minimal media, for the refined study. See [[entities/de-berardinis-et-al-2008-adp1-deletion-mutant-collection]]. The refined study took these calls from `user_data/berdl_tables.db`, which was first assembled in the `acinetobacter_adp1_explorer` project. That database integrates ADP1 genome features, experimental phenotypes, FBA predictions and pangenome annotations from the [[entities/kbase-data-lakehouse]]. [src: adp1_triple_essentiality] See also [[entities/adp1-sqlite-database-berdl-tables-db]].

Durot et al. (2008) is the source of the FBA metabolic-model predictions for both studies. See [[entities/durot-et-al-2008-adp1-metabolic-model]]. Barbe et al. (2004) is cited for genome annotation and aromatic degradation pathways, and as context for the aromatic-catabolism findings. [src: adp1_triple_essentiality]

The Fitness Browser supplies RB-TnSeq data aggregated across multiple studies. The original study used it for binary TnSeq essentiality. The refined study used it for essentiality fraction and fitness. The Lakehouse supplies proteomics expression across 7 Acinetobacter strains for the refined study. It also supplies genome features and annotations for both studies, and pangenome cluster assignments for the original study. [src: adp1_triple_essentiality]

Four methodological references are cited:
- Price et al. (2018) for Fitness Browser and RB-TnSeq methodology, and as context for TnSeq essentiality metrics. [src: adp1_triple_essentiality]
- Monk et al. (2013) for FBA model reconstruction. [src: adp1_triple_essentiality]
- Guzman et al. (2018) as a conceptual framework for condition-dependent essentiality. [src: adp1_triple_essentiality]
- Suárez et al. (2020) as context for combining FBA and TnSeq in ADP1 genome engineering. [src: adp1_triple_essentiality]

### Ground-truth definitions

The knockout data cover two media. The rich-media (LB) set tested 2,953 genes: 346 essential and 2,607 dispensable. The minimal-media set tested 3,092 genes, of which 499 were essential. The two sets are merged by prioritizing `essentiality_minimal` and falling back to `essentiality_lb`. [src: adp1_triple_essentiality]

| Condition | FBA predictions | Knockout ground truth | Other predictors |
|---|---|---|---|
| Rich media | `rich_media_class`, 866 genes [src: adp1_triple_essentiality] | `essentiality_lb`, 2,953 genes: 346 essential, 2,607 dispensable [src: adp1_triple_essentiality] | Continuous fitness, inverted for ROC analysis [src: adp1_triple_essentiality] |
| Minimal media | `minimal_media_class`, 866 genes [src: adp1_triple_essentiality] | Merged `essentiality_minimal` + `essentiality_lb`, 3,092 genes with 499 essential [src: adp1_triple_essentiality] | RB-TnSeq: `essentiality_fraction` plus fitness-based classification [src: adp1_triple_essentiality] |

For TnSeq, the refined study built binary vectors at 5 thresholds (0.01–0.20). It also kept continuous essentiality_fraction and fitness. The thresholds were chosen from the essentiality_fraction distribution, which has mean=0.026 and median=0.0. [src: adp1_triple_essentiality]

### Statistical methods

The refined analysis used ROC curves for continuous predictors (fitness, essentiality_fraction, proteomics expression), Pearson and Spearman correlations, Mann-Whitney U tests, and area under the curve (AUC). [src: adp1_triple_essentiality] It carried out five groups of analysis:
- Binary concordance used confusion matrices, sensitivity (recall), specificity, precision (PPV), F1 score and Cohen's kappa (κ). [src: adp1_triple_essentiality]
- Continuous correlation used parametric Pearson r and non-parametric Spearman ρ. [src: adp1_triple_essentiality]
- Group comparison used the [[entities/mann-whitney-u-test]] on expression of essential versus dispensable genes. [src: adp1_triple_essentiality]
- ROC analysis used AUC for continuous predictors. [src: adp1_triple_essentiality]
- Discordant genes were broken down by concordance category with mean metrics. [src: adp1_triple_essentiality]

The report defines its metrics as follows:
- Sensitivity = TP / (TP + FN), the fraction of essential genes caught. [src: adp1_triple_essentiality]
- Precision = TP / (TP + FP), the accuracy when predicting essential. [src: adp1_triple_essentiality]
- F1 = 2 × (Precision × Recall) / (Precision + Recall), a harmonic mean. [src: adp1_triple_essentiality]
- Pearson is used for linear relationships and Spearman for monotonic ones, with P-values reported for significance. [src: adp1_triple_essentiality]

The report reads κ > 0.6 as substantial agreement, κ 0.4–0.6 as moderate agreement and κ < 0 as systematic disagreement. For AUC, it reads > 0.7 as a fair predictor, > 0.8 as a good predictor and < 0.5 as worse than random. Sensitivity, specificity, precision and F1 are the performance measures. [src: adp1_triple_essentiality]

Two tests belong to the original study only. A non-parametric Kruskal-Wallis test compared growth rate by FBA class. Fisher's exact test with Benjamini-Hochberg FDR correction tested functional-category enrichment in discordant genes. It reported odds ratios and adjusted q-values. [src: adp1_triple_essentiality] See [[entities/kruskal-wallis-test-with-eta-squared-effect-size]] and [[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]].

### Multiple testing caveat

Five TnSeq thresholds were tested without formal multiple-testing correction. The report argues that correction would not change its conclusion. All thresholds show negative Cohen's kappa, which it reads as systematic disagreement of TnSeq with the knockout experiments. [src: adp1_triple_essentiality]

### Software

The report lists these tools:
- Python 3.11+ and pandas 2.0+; pandas is for data manipulation. [src: adp1_triple_essentiality]
- scikit-learn 1.3+ for ROC curves and confusion matrices. [src: adp1_triple_essentiality]
- scipy 1.11+ for Mann-Whitney, Spearman, chi-squared and Kruskal-Wallis tests. [src: adp1_triple_essentiality]
- matplotlib 3.7+ for plotting and seaborn 0.12+ for statistical visualization. [src: adp1_triple_essentiality]
- sqlite3 for database queries. [src: adp1_triple_essentiality]

## Data files, notebooks and scripts

The report provides its analysis code, data and figures in the project directory. It gives notebooks for an original study and for a refined study. It also gives data tables for both. [src: adp1_triple_essentiality]

The original study's notebook `notebooks/01_data_assembly.ipynb` builds a 478-gene triple table from SQLite, and that table is saved as `data/triple_gene_table.csv`. The refined study's `data/essentiality_vectors.csv` holds 5,852 genes × 19 columns. Its notebooks cover essentiality vectors, binary concordance, proteomics correlation, ROC (receiver operating characteristic) analysis of continuous predictors, and discordant genes. [src: adp1_triple_essentiality]

The refined study's discordant-gene lists hold 211 genes (KO essential, TnSeq dispensable) and 293 genes (KO dispensable, TnSeq essential). The report names a shared data source, `user_data/berdl_tables.db`, a 136 MB SQLite database that is not in git. Its `genome_features` table has 5,852 genes and 51 columns. [src: adp1_triple_essentiality] See [[entities/adp1-sqlite-database-berdl-tables-db]].

## Caveats and Open Work

- The original study covers only TnSeq-dispensable genes (n=478). [src: adp1_triple_essentiality]
- The Q25 "any defect" aggregation over 8 conditions has a high background rate by design (expected 90% under independence, observed 72%). [src: adp1_triple_essentiality]
- Essentiality fraction mixes diverse conditions, and the report says condition-matched TnSeq comparisons are more informative. [src: adp1_triple_essentiality]
- Transposon insertion is not gene deletion; the report hypothesizes that knockout-essential, TnSeq-dispensable genes tolerate partial function from disrupted alleles. [src: adp1_triple_essentiality]
- Proposed future work: add aromatic compounds to the FBA minimal-media definition, test whether β-ketoadipate pathway discordance resolves, and update assumptions from measured media composition. [src: adp1_triple_essentiality]

## Slots Into

- [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]]: continuous fitness (AUC 0.700 in rich media) beat essentiality fraction (AUC 0.344). [src: adp1_triple_essentiality]
- [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality]]: κ<0 between RB-TnSeq and knockouts at all thresholds. [src: adp1_triple_essentiality]
- [[concepts/metabolic-model-prediction-of-growth-defects-among-dispensable-genes]]: FBA class does not predict growth defects among 478 dispensable genes (p=0.63). [src: adp1_triple_essentiality]
- [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]]: moderate FBA concordance (κ≈0.49). [src: adp1_triple_essentiality]
- [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]]: aromatic degradation enrichment among discordant genes (OR=9.7). [src: adp1_triple_essentiality]
- [[concepts/condition-specific-fitness-correlation-across-carbon-sources]]: mean pairwise defect correlation of 0.38 across carbon sources. [src: adp1_triple_essentiality]
