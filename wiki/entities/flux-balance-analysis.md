---
type: "Method"
description: "Constraint-based in-silico prediction of metabolic gene requirement from a genome-scale model."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/respiratory_chain_wiring__REPORT.md"]
aliases: ["FBA"]
---
# flux balance analysis

Flux balance analysis (FBA) is a constraint-based, in-silico method that predicts whether a metabolic gene is required, using a genome-scale model. Across the four reports below, FBA agrees with transposon sequencing (TnSeq) essentiality calls for about three quarters of ADP1 genes. [src: acinetobacter_adp1_explorer] It is a coarse threshold classifier [src: adp1_triple_essentiality], and in the respiratory-chain report it fails to predict condition-specific respiratory requirements. [src: respiratory_chain_wiring]

## Key facts

- In the Acinetobacter baylyi ADP1 triple-essentiality analysis, FBA measures metabolic necessity. It asks whether flux through a gene is required for growth in defined media. [src: adp1_triple_essentiality]
- Its output is binary (essential or dispensable), and the report uses it as a first-pass computational screen. [src: adp1_triple_essentiality]
- The original ADP1 analysis uses essential, variable or blocked predictions from a ModelSEED metabolic model in minimal media. [src: adp1_triple_essentiality] It takes per-condition flux from the gene_phenotypes table for 6 matched carbon sources. [src: adp1_triple_essentiality]
- The refined study uses a binary essential versus non-essential classification from ModelSEED predictions. [src: adp1_triple_essentiality] It classifies 866 genes in rich media and 866 genes in minimal media. [src: adp1_triple_essentiality]
- FBA-blocked genes have zero predicted flux (n=196). [src: adp1_triple_essentiality]

## Agreement with experiment

Of 866 ADP1 genes with both FBA flux predictions and TnSeq essentiality calls, 639 (73.8%) are concordant. [src: acinetobacter_adp1_explorer] See [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]].

FBA flux class also depends on the medium. In ADP1, 20% of genes (177/866) change flux class between rich and minimal media. [src: acinetobacter_adp1_explorer]

In the annotation-gap report, baseline FBA across 574 organism-carbon source combinations had 42.5% overall accuracy. Recall was 86.5%, with 244 of 282 growth-positive conditions correctly predicted. Precision was only 42.5%, with 244 of 574 growth predictions correct. The 330 false positives are attributed to overly permissive draft models. Draft models built from automated RAST annotations contain systematic errors, and false positives dominate the low accuracy. [src: annotation_gap_discovery] These figures come from a different test (growth on carbon sources) than the ADP1 gene-essentiality concordance, so the two numbers are not directly comparable.

## Limits

- FBA is a threshold classifier. It predicts whether a knockout reduces growth to zero, not how large the reduction is. [src: adp1_triple_essentiality] It cannot distinguish a gene with 95% wild-type growth from one with 5% wild-type growth, because both count as dispensable. [src: adp1_triple_essentiality] See [[concepts/continuous-versus-discrete-structure-of-condition-dependent-gene-essentiality]].
- In the respiratory-chain report, FBA predicts zero flux through ADP1 NDH-2 on all standard carbon sources and routes all NADH through Complex I. [src: respiratory_chain_wiring] The reported reason is that FBA optimizes growth rate and Complex I yields more adenosine triphosphate (ATP) per NADH than NDH-2 does. The model predicts zero flux through ACIAD3522 as well. [src: respiratory_chain_wiring] See [[entities/alternative-nadh-dehydrogenase-ndh-2]].
- The report states this is the fundamental reason FBA models fail to predict condition-specific respiratory requirements. They assume the optimal pathway is always used and miss capacity constraints that force suboptimal alternatives at high flux. [src: respiratory_chain_wiring] See [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]].
- Gene knockout simulation in the annotation-gap report showed zero wildtype growth on minimal carbon source media. The report calls this an expected limitation, because the models need the gapfilled reactions themselves to grow on those carbon sources. [src: annotation_gap_discovery] The knockout validation was therefore inconclusive, because single-gene knockout analysis is circular in this context. [src: annotation_gap_discovery]

## Open Directions

- Compare FBA flux classes with continuous TnSeq fitness values, not only binary calls, to see which graded defects FBA misses.
- Add enzyme-capacity constraints to the ADP1 model and test whether it predicts NDH-2 use under high flux.
- Repeat the knockout validation on models gapfilled for growth in a way that does not make the knockouts circular.
