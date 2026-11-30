---
type: "Organism"
description: "A GTDB family tested for mycolic-acid Innovator-Isolated signal, with BacDive and biome anchors."
sources: ["summaries/gene_function_ecological_agora__REPORT.md", "summaries/phb_granule_ecology__REPORT.md"]
aliases: ["Mycobacteriaceae (GTDB f__Mycobacteriaceae)"]
---
# Mycobacteriaceae

Mycobacteriaceae (GTDB f__Mycobacteriaceae) is a bacterial family tested in gene_function_ecological_agora for a mycolic-acid Innovator-Isolated signal; the family-rank test supports it. The report calls this the first pre-registered weak-prior hypothesis in the project to be empirically supported. Host-pathogen biome enrichment anchors the signal. A leaf-consistency follow-up narrows the supported claim to a mycolate-producing sub-clade. [src: gene_function_ecological_agora] See [[summaries/gene_function_ecological_agora__REPORT]] and [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

## Key facts

- The Phase 2 pre-registered hypothesis predicted Mycobacteriota as Innovator-Isolated on the mycolic-acid pathway. [src: gene_function_ecological_agora]
- NB12 planned the test on mycolic-acid KOs (KEGG ortholog; KEGG ko00540 + FAS-II + mycolyl transferase) in Mycobacteriota or Mycobacteriaceae, at q < 0.0125 (Bonferroni for 4 focal tests). [src: gene_function_ecological_agora]
- The hypothesis was supported at family and order ranks, with producer d=+0.31 and consumer d=−0.19 in NB12. [src: gene_function_ecological_agora]
- Both pre-registered criteria passed after Bonferroni correction at both ranks: Producer above the atlas median and Consumer below it. [src: gene_function_ecological_agora]
- The report calls NB12 a quantitative phylogenomic confirmation, at GTDB scale, of the literature-derived mechanism. It used 459 Mycobacteriaceae species × 715 mycolic-acid candidate KOs × Sankoff parsimony attribution. [src: gene_function_ecological_agora]
- The family has documented niche divergence among M. tuberculosis, M. avium, M. smegmatis and environmental species, which motivates anchoring the atlas finding to phenotypes. [src: gene_function_ecological_agora]

## NB12 family and order results

Family and order ranks both gave an Innovator-Isolated verdict. [src: gene_function_ecological_agora]

- Family f__Mycobacteriaceae: 582 mycolic KOs, producer d +0.309 (p 2×10⁻⁶), consumer d −0.193 (p <10⁻¹⁵). [src: gene_function_ecological_agora]
- Order o__Mycobacteriales: 614 mycolic KOs, producer d +0.288 (p 5×10⁻⁶), consumer d −0.285 (p <10⁻¹⁵). [src: gene_function_ecological_agora]

In the family-rank subset of 582 (clade × KO) tuples, Innovator-Isolated was 67 tuples (11.51%) against an atlas-wide 5.85% (803K / 13.7M). The report reads this as a 2.0× enrichment, meaning elevated lineage-specific paralog expansion and within-clade containment. [src: gene_function_ecological_agora] The other classes were:

- Stable: 497 tuples (85.40%) against 86.10%. [src: gene_function_ecological_agora]
- Sink/Broker-Exchange: 17 tuples (2.92%) against 5.40%. [src: gene_function_ecological_agora]
- Innovator-Exchange: 1 tuple (0.17%) against 0.36%. [src: gene_function_ecological_agora] The report describes this as essentially absent, against ≥ 50K tuples typical of HGT-active classes. [src: gene_function_ecological_agora]

The genus-rank quadrant summary shows Open-Innovator dominance (75%) for Mycobacteriaceae, consistent with NB12 and the tree-proxy. [src: gene_function_ecological_agora]

Mycolic-acid gain events recipient'd to Mycobacteriaceae (n=53,916) were recent 79.87%, older_recent 16.72%, mid 3.41%, and older and ancient 0.00%. The report describes essentially all of them as genus-rank (79.9%) or family-rank (16.7%). Mycolic-acid clusters had 0.57% MGE-machinery, below the atlas 1.37%. [src: gene_function_ecological_agora] See [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]].

## Biome and ecology anchors

Mycobacteriaceae (n=459) were 16.6% host-pathogen against 2.1% of the atlas. That is a 7.88× enrichment with Fisher p < 10⁻⁴⁵. The raw p was 3.6×10⁻⁴⁶ and survives Bonferroni correction. The report says the mycolic-acid signature concentrates in host-pathogen mycobacteria, not soil mycobacteria. [src: gene_function_ecological_agora]

- Soil enrichment is null: 12.9% against 14.5%, 0.88×, Fisher p 0.87. [src: gene_function_ecological_agora] This p does not survive Bonferroni correction. [src: gene_function_ecological_agora]
- Soil OR host-pathogen (OR = odds ratio) was 29.0% against 16.4%, 1.76×, p < 10⁻¹¹. The raw p was 8.0×10⁻¹² and survives Bonferroni correction. [src: gene_function_ecological_agora]
- The report attributes the failed soil enrichment to clinical-isolate skew among species representatives in the KBase Data Lakehouse. [src: gene_function_ecological_agora] See [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]].
- Lakehouse MGnify metadata for the clade show 53 human-skin, 16 human-vaginal, 15 human-gut and 11 chicken-gut species. [src: gene_function_ecological_agora] See [[entities/kescience-mgnify]].
- The report attributes the host-pathogen enrichment primarily to mycolic-positive pathogenic sub-clades. [src: gene_function_ecological_agora]

### PHB context

In the phb_granule_ecology report, Mycobacteriaceae is among the PHB-enriched families in Actinomycetota, together with Nocardioidaceae. [src: phb_granule_ecology] See [[summaries/phb_granule_ecology__REPORT]].

## Phenotype grounding (BacDive)

The NB24 phenotype set had n=318 [[entities/bacdive]] species. The report says phenotype anchors confirm the Mycobacteriaceae predictions. [src: gene_function_ecological_agora]

- Gram stain: positive 171 / negative 1. [src: gene_function_ecological_agora]
- Cell shape: rod-shaped 194/216 (95%). [src: gene_function_ecological_agora]
- Motility: non-motile 195/196 (99%). [src: gene_function_ecological_agora]
- Oxygen: 89.4% aerobic-leaning (aerobe 40.9% + obligate aerobe 31.1% + microaerophile 17.4%). [src: gene_function_ecological_agora]
- Catalase EC (Enzyme Commission) 1.11.1.6 at 317 instances, read as an aerobic marker. [src: gene_function_ecological_agora]

NB25 placed Mycobacteriaceae (n_AE=50) 34.0% in cluster 1 (gut+sludge) and 20.0% in cluster 3 (gut). The report calls this host-clustered and says it matches the NB12 host-pathogen anchor. [src: gene_function_ecological_agora] See [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures]].

## Sub-clade refinement

The family-rank effect is a mixture, so the report narrows its claim. Mycolic leaf_consistency (LC) was 0.15 against an atlas reference of 0.20 (0.75× lower), with focal n of 33,643. Mycolic gains land in clades where the KO is present in only 15% of family members. See [[entities/leaf-consistency]]. Mycolic-acid-positive species are therefore a sub-clade, not a uniform family trait. [src: gene_function_ecological_agora]

- Original NB12 family rank: 13 genera, producer d +0.309, consumer d −0.193. [src: gene_function_ecological_agora]
- Mycolic-positive sub-clade (LC ≥ 0.5): 10 genera, producer d +0.394, consumer d +0.006. [src: gene_function_ecological_agora]
- The mycolic-low sub-clade has 3 genera with mean LC < 0.5: g__Mycobacterium, g__Corynebacterium and g__Rhodococcus. [src: gene_function_ecological_agora]
- The review response (REVIEW_9 I10) recomputes d=0.39 for the mycolic-positive sub-clade against family-rank d=0.31. The report calls this modest amplification, and within-clade heterogeneity does not dramatically dilute the original finding. [src: gene_function_ecological_agora]
- The refined supported claim is that the mycolate-producing sub-clade (10 of 13 genera) is mycolic-acid Innovator-Isolated, producer d=0.39 at genus rank. [src: gene_function_ecological_agora]
- The family-rank d=0.31 averages mycolic-positive sub-clades (M. tuberculosis, M. leprae and M. avium complexes) with mycolic-negative or atypical members. [src: gene_function_ecological_agora]
- Two datasets back the split: an 8-row table of Cohen's d by rank and sub-clade, and a 13-row table of per-genus mean leaf_consistency. [src: gene_function_ecological_agora]

## Related

[[entities/actinomycetota]] is the broader lineage. [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]] covers the review and correction approach.
