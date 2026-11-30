---
type: "Summary"
description: "Summary of the project Condition-Specific Respiratory Chain Wiring in ADP1."
doc_type: "short"
full_text: "sources/respiratory_chain_wiring__REPORT.md"
---
# Condition-Specific Respiratory Chain Wiring in ADP1

This report asked whether the respiratory chain of [[entities/acinetobacter-baylyi-adp1|Acinetobacter baylyi ADP1]] is wired the same way on every carbon source. Its answer is that the wiring is condition-specific and qualitatively different per substrate, not a quantitative gradient. The evidence comes from growth data for 36 of 62 respiratory genes, theoretical stoichiometry, a cross-species check and proteomics. The mechanistic explanation is an interpretation, and key tests were impossible because NDH-2 has no growth data. The report also lists caveats on NDH-2 identification and proposes experimental tests. [src: respiratory_chain_wiring]

## Key Findings

### Condition-specific respiratory configurations

ADP1 has a branched respiratory chain of 62 genes across 8 subsystems, and its requirements differ by substrate. The inventory is Complex I (13 genes), NDH-2 (1), NADH-flavin oxidoreductases (5), cytochrome bo3 (4), cytochrome bd (5), Complex II/SDH (5), ATP synthase (9) and other components (20). [src: respiratory_chain_wiring] See [[entities/respiratory-complex-i-nadh-ubiquinone-oxidoreductase]].

- Quinate: only Complex I is required. Cytochrome bo3, cytochrome bd, SDH and all other components are dispensable. [src: respiratory_chain_wiring]
- Acetate: Complex I, cytochrome bo3, ACIAD3522 and more are required, so acetate is the most demanding source. [src: respiratory_chain_wiring]
- Lactate: cytochrome bo3 is required. Complex I has a mild effect and cytochrome bd is dispensable. [src: respiratory_chain_wiring]
- Glucose: no specific component is required, which indicates full redundancy. [src: respiratory_chain_wiring]
- Urea: all respiratory components are generally required. [src: respiratory_chain_wiring]

The report calls this the first systematic demonstration that a single bacterium uses qualitatively different respiratory configurations for different carbon sources. It reads the branching as functional specialization by substrate, not just structural redundancy. It relates this to Melo & Teixeira (2016), who described bacterial respiratory supercomplexes with multiple electron entry and exit points. [src: respiratory_chain_wiring] See [[concepts/condition-dependent-respiratory-chain-configuration]].

### Three parallel NADH dehydrogenases

ADP1 has three parallel NADH dehydrogenases with distinct condition profiles. The report interprets their non-overlapping requirements as metabolic division of labor. [src: respiratory_chain_wiring]

| Enzyme | Subunits | Pumps protons | Quinate | Glucose | Acetate |
|---|---|---|---|---|---|
| Complex I (NDH-1) | 13 | Yes (4 H⁺/NADH) | 0.37 (essential) | 1.44 (dispensable) | 0.49 (defect) [src: respiratory_chain_wiring] |
| NDH-2 | 1 | No | No data | No data | No data [src: respiratory_chain_wiring] |
| ACIAD3522 (NADH-FMN OR) | 1 | No | 1.39 (dispensable) | 1.39 (dispensable) | 0.013 (lethal) [src: respiratory_chain_wiring] |

NDH-2 is ACIAD_RS16420 with KO K03885. It is TnSeq-dispensable but missing from the deletion collection, so it has no growth data. It is a standalone core-genome gene outside a respiratory operon. [src: respiratory_chain_wiring] See [[entities/alternative-nadh-dehydrogenase-ndh-2]] and [[entities/aciad3522]].

Of the respiratory genes, 36 have growth data and 26 do not, including NDH-2 and several ATP synthase subunits. Because NDH-2 has no growth data, the central prediction that NDH-2 compensates on glucose cannot be tested directly with this dataset. [src: respiratory_chain_wiring]

ACIAD3522 may not be a true respiratory NADH dehydrogenase, because its "NADH-FMN oxidoreductase" annotation could indicate other metabolic functions. The report suggests that its acetate-lethality and FMN cofactor imply a specific role in acetate catabolism that deserves further investigation. [src: respiratory_chain_wiring]

### Rate versus yield: why quinate needs Complex I

Quinate gives fewer NADH per carbon atom (0.57) than glucose (1.50) or acetate (1.50), yet Complex I is more essential on quinate. The report resolves this paradox by NADH flux rate, not yield. Its explanation is that β-ketoadipate ring cleavage yields succinyl-CoA and acetyl-CoA simultaneously. This creates a concentrated TCA-cycle NADH burst that exceeds NDH-2's reoxidation capacity. Glucose spreads NADH production across Entner-Doudoroff steps and the TCA cycle, which stays within NDH-2 capacity. The report proposes that the principle should apply to any substrate whose catabolism produces concentrated reducing equivalents. [src: respiratory_chain_wiring] See [[concepts/substrate-dependent-complex-i-requirement-and-ndh-2-compensation]].

| Substrate | Total NADH | NADH/carbon | Source | Complex I growth |
|---|---|---|---|---|
| Quinate | 4 | 0.57 | Concentrated TCA burst | 0.37 (essential) [src: respiratory_chain_wiring] |
| Glucose | 9 | 1.50 | Distributed (ED + TCA) | 1.44 (dispensable) [src: respiratory_chain_wiring] |
| Acetate | 3 | 1.50 | All through TCA | 0.49 (defect) [src: respiratory_chain_wiring] |
| Lactate | 5 | 1.67 | Pyruvate + TCA | 0.77 (mild) [src: respiratory_chain_wiring] |

The report's per-substrate models follow from this. On quinate, cytochrome bo3 and bd are dispensable because NADH reoxidation, not terminal oxidation, is the bottleneck. On acetate, direct TCA entry gives continuous NADH production that needs all available dehydrogenases, with cytochrome bo3 as the primary terminal oxidase. On lactate, the mild Complex I effect (0.77) suggests that NDH-2 partially compensates. The report describes Complex I as the high-capacity primary system and NDH-2 as a low-capacity backup. It cites Lencina et al. (2018), who showed NDH-2 can be the sole NADH dehydrogenase in some organisms such as S. agalactiae. [src: respiratory_chain_wiring]

Limit: the stoichiometry uses theoretical pathway biochemistry, not measured flux distributions. [src: respiratory_chain_wiring]

### Passive, flux-based wiring

All three NADH dehydrogenases are expressed at similar protein levels under standard growth conditions. Complex I has mean 27.6 (66th percentile), NDH-2 27.0 (59th percentile) and ACIAD3522 26.2 (48th percentile), against a genome median of 26.4. The spread is only 1.4 units. The report concludes that NDH-2 is not repressed but constitutively co-expressed with Complex I. It interprets the wiring as operating at the metabolic level: all three enzymes are present, and which one limits depends on the NADH flux from the carbon source. The report calls this a passive, flux-based system, not an active transcriptional switch. [src: respiratory_chain_wiring]

### Flux balance analysis (FBA) misses these requirements

FBA predicts zero flux through NDH-2 on all standard carbon sources, routing all NADH through Complex I. The model also predicts zero flux through ACIAD3522 on all standard media. The report says this is because FBA optimizes growth rate and favors Complex I for its higher ATP yield per NADH. The report states that this is why FBA fails to predict condition-specific respiratory requirements. Optimal-pathway assumptions miss capacity constraints that force suboptimal alternatives at high flux. [src: respiratory_chain_wiring] See [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]].

### Cross-species test: NDH-2 compensation not supported

The cross-species analysis excluded organisms with more than 2 NDH-2 hits as likely misannotated Complex I subunits, and it retained organisms with 1-2 hits. After this filter, 5 of 14 organisms have validated NDH-2. Organisms with NDH-2 show larger Complex I aromatic deficits (mean -0.297) than those without (mean -0.156). This is the opposite of the compensation prediction, but the difference is not significant (p = 0.52). The report concludes that NDH-2 presence does not predict whether Complex I is dispensable on aromatics, so the compensation hypothesis is not supported by cross-species fitness data. It considers compensation likely ADP1-specific, and the ADP1 wiring pattern may be species-specific rather than a general rule. The report also says its P. putida aromatic fitness data align with published knowledge of Pseudomonas aromatic catabolism. It describes P. putida KT2440 as a well-studied aromatic degrader that channels diverse aromatics through the β-ketoadipate pathway. [src: respiratory_chain_wiring]

The comparison includes only 4 organisms without NDH-2, which the report calls insufficient for statistical significance. NDH-2 identification relied on text matching of gene descriptions, which likely gives false positives for organisms with incompletely annotated Complex I subunits. An example is pseudo3_N2E3, whose 8 "NDH-2" hits are probably a Complex I operon. The NDH-2 gene search in Fitness Browser (FB) organisms may also miss orthologs because of variable annotation. The report considers KO-based identification (K03885) more reliable. [src: respiratory_chain_wiring]

## Data and Methods

The analyses were notebooks for the respiratory chain map, indirect NDH-2 analysis, stoichiometry, cross-species respiratory comparison and proteomics expression. The report draws growth ratios, FBA predictions and reaction stoichiometry from the user-provided SQLite database berdl_tables.db (tables genome_features, gene_phenotypes, gene_reaction_data, genome_reactions). It draws cross-species aromatic experiments and Complex I/NDH-2 fitness from the kescience_fitnessbrowser tables experiment, gene and genefitness. [src: respiratory_chain_wiring]

## Caveats and Open Work

- NDH-2 has no growth data, so compensation on glucose is untested directly. [src: respiratory_chain_wiring]
- Stoichiometry is theoretical, not measured flux. [src: respiratory_chain_wiring]
- The cross-species NDH-2 result is not significant and depends on the false-positive filter. [src: respiratory_chain_wiring] Only 4 organisms lack NDH-2 [src: respiratory_chain_wiring], and text-matching NDH-2 calls may be false positives or miss orthologs. [src: respiratory_chain_wiring]
- ACIAD3522 may not be a respiratory NADH dehydrogenase. [src: respiratory_chain_wiring]
- The ADP1 wiring may be species-specific. [src: respiratory_chain_wiring]
- The planned pangenome KO co-occurrence analysis was not performed, so NDH-2/Complex I co-occurrence across Acinetobacter species remains untested. [src: respiratory_chain_wiring]

Next steps the report proposes:

- Construct an ADP1 NDH-2 deletion mutant. This is the definitive test of the prediction that NDH-2 deletion makes Complex I essential on glucose. [src: respiratory_chain_wiring]
- Measure NADH/NAD⁺ ratios per carbon source. The flux-rate hypothesis predicts higher ratios in quinate-grown than glucose-grown cells, and metabolomics could test this. [src: respiratory_chain_wiring]
- Query the full KBase Data Lakehouse pangenome for NDH-2 (K03885) and Complex I (K00330-K00343) co-occurrence across 27K species to get a much larger sample. [src: respiratory_chain_wiring]
- Characterize ACIAD3522 as a true respiratory NADH dehydrogenase or a metabolic enzyme. [src: respiratory_chain_wiring]
- Reanalyze respiratory chain proteins in Stuani et al. (2014) quinate-versus-succinate proteomics, to test whether ADP1 upregulates Complex I on aromatic substrates and NDH-2 on glucose. [src: respiratory_chain_wiring]

## Slots Into

- [[concepts/condition-dependent-respiratory-chain-configuration]]: qualitatively different configurations per carbon source. [src: respiratory_chain_wiring]
- [[concepts/substrate-dependent-complex-i-requirement-and-ndh-2-compensation]]: the flux-rate explanation, and the cross-species null result for NDH-2 compensation. [src: respiratory_chain_wiring]
- [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]]: FBA predicts zero NDH-2 and ACIAD3522 flux. [src: respiratory_chain_wiring]
