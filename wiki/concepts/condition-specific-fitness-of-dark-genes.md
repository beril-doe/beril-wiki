---
type: "Concept"
description: "In which experimental conditions dark genes show strong fitness effects (stress versus nutrient/community), and caveats such as polar effects and operon context."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Condition-specific fitness of dark genes

This page covers the conditions in which dark genes show strong fitness effects, stress versus nutrient and community, and the caveats of polar effects and operon context.

Stress conditions dominate among dark genes with strong fitness effects in the functional_dark_matter report. [src: functional_dark_matter] Truly dark genes with strong phenotypes are instead depleted in stress and enriched in nutrient, mixed community and iron conditions in the truly_dark_genes report. The two reports use different comparisons, so the page does not resolve them. The truly_dark_genes report notes that some of its strong phenotypes may reflect polar effects. [src: truly_dark_genes] The costly_dispensable_genes report notes that its condition-specific phenotype data are biased toward lab-testable conditions. [src: costly_dispensable_genes]

## Literature Context

The one candidate paper is a CRISPR interference (CRISPRi, gene repression) screen of the cyanobacterium Synechocystis sp. PCC 6803. It used a pooled library of 21,705 individual mutants, with high redundancy over all open reading frames and noncoding RNAs. The library was screened in 11 bioreactor-controlled conditions that spanned multiple light regimes and carbon sources [PMID 37494719](https://pubmed.ncbi.nlm.nih.gov/37494719/). This is a single-organism study, and only its abstract was available for this section.

The authors report that repressing a gene was beneficial in one condition but generally detrimental in others. This was most visible for light-harvesting and light-conversion genes, such as antenna components at high light and PSII subunits during photoheterotrophy. They interpret this as a tradeoff of reduced growth speed for enhanced robustness to perturbation. The data set also assigns condition-specific importance to many previously unannotated genes, and it points to extra functions for central metabolic enzymes. Phosphoribulokinase, glyceraldehyde-3-phosphate dehydrogenase and the small protein CP12 were critical for mixotrophy and photoheterotrophy [PMID 37494719](https://pubmed.ncbi.nlm.nih.gov/37494719/).

The paper's general point is that unannotated genes can be given a functional context by the conditions in which they matter. This is consistent with the hub's framing of dark genes by condition class. The hub reports that stress conditions dominate among dark genes with strong effects overall. It also reports that truly dark genes are depleted in stress (OR=0.53, p<0.001) relative to annotation-lag genes and are enriched in nutrient, mixed community and iron conditions. The paper does not test the stress-versus-community contrast, and it does not address truly dark genes as a class. It therefore neither supports nor contradicts that result.

The paper does extend the hub in a limited way. It reports that fitness effects can vary in sign across conditions for a single gene, and that this reflects physiological tradeoffs. That makes it a cautionary analogy for how condition-specific phenotypes are read, and it should not be read as a general rule about fitness phenotypes. The paper does not address polar effects or operon context, which are the hub's main caveats, so that caveat has no support or challenge from this literature. The hub's open directions, namely removing genes in operons with strongly fit neighbours and following up with targeted assays, remain untested here. The hub's nutrient and community enrichment of truly dark genes is novel relative to this candidate.

## Stress versus nutrient and community conditions

Among functionally dark genes in the [[entities/fitness-browser]], 7,787 show strong fitness effects (|fitness| ≥ 2 in at least one condition). Stress conditions (metals, oxidative, osmotic) dominate among these, followed by carbon source and nitrogen source utilization. The report says this corroborates earlier work in which fitness profiling in *Pseudomonas stutzeri* RCH2 identified novel metal resistance genes among hypotheticals. [src: functional_dark_matter]

The truly_dark_genes report finds the opposite direction for truly dark genes. Truly dark genes with strong phenotypes (|f| ≥ 2) are depleted in stress conditions relative to annotation-lag genes (28.7% vs 43.2%, OR = 0.53, p < 0.001). [src: truly_dark_genes, discoveries] A second list in the same report gives stress as 43.3% vs 54.7%. The report rejects H2, the stress-enrichment hypothesis. [src: truly_dark_genes]

Truly dark genes are enriched in nutrient, mixed community and iron conditions. [src: discoveries, truly_dark_genes] Mixed community is 7.5% vs 0% and iron is 0.7% vs 0% for annotation-lag genes. The report also lists enrichment in nutrient time-series and rich media. They are depleted in carbon-source conditions (13.7% vs 21.7%) and motility conditions (1.2% vs 3.2%). [src: truly_dark_genes]

The report suggests these genes may have novel metabolic or inter-species interaction functions rather than stress-response functions. [src: discoveries, truly_dark_genes] That is a hypothesis, not a measured result. See also [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]].

Nitrogen limitation and stress are the most frequent triggers that make Latent Capability pathways fitness-important. [src: pathway_capability_dependency]

## Condition specificity and conservation

Condition-specific effects are common. Of 478 *Acinetobacter baylyi* ADP1 genes, 333 (70%) showed condition-specific growth defects. [src: adp1_triple_essentiality]

Stress-linked dark genes are not more accessory. Fisher's exact test (n=7,491) found stress-condition dark genes 23.0% accessory versus 25.5% for carbon/nitrogen genes (OR=1.15, p=0.013), opposite to the prediction. The report rejects that hypothesis. It suggests the link between condition specificity and conservation is more complex than a stress=accessory, metabolism=core split. [src: functional_dark_matter]

Other reports agree that specificity does not imply niche specificity. Fitness Browser genes with strong condition-specific effects (tagged in specificphenotype) are 77.3% core versus 70.3% without (OR=1.78, p=1.8e-97). The report suggests core genes may have more measurable effects because they sit in well-characterized pathways. [src: fitness_effects_conservation] The synthesis report states that condition-specific does not mean niche-specific, because core genes have more detectable effects. [src: conservation_fitness_synthesis] For *Desulfovibrio vulgaris* Hildenborough, 452 genes important under Lab-nutrient conditions are 81.4% core (OR 1.36, FDR q=0.037). [src: field_vs_lab_fitness] See [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation]].

## Candidate examples

The functional_dark_matter report ranks candidates by condition. In the "Route A" ranking, *Pseudomonas putida* N2C3 AO356_11255 is first (score 0.715), with nitrogen as top condition (fit=3.4). *Shewanella oneidensis* MR-1 gene 202463 is second (0.698), with stress as top condition (fit=6.4), the highest fitness magnitude among top candidates. The K03306-family paralogs 199738, 203545 and 202450 follow, all with nitrogen as top condition (fits 5.5, 4.0 and 3.9). Comparing the paralogs' mutants tests functional redundancy. [src: functional_dark_matter] See [[entities/shewanella-oneidensis-mr-1]].

The report proposes follow-up screens. It would test 202463 under oxidative, osmotic and heat stress, and the paralog trio under nitrogen limitation with single and double mutants. An RB-TnSeq (random barcode transposon sequencing) stress screen under 5 conditions (oxidative, osmotic, metal, heat, pH) would address 161 hypothesis-bearing dark genes. A nitrogen screen would address 74 total dark genes. [src: functional_dark_matter]

Truly dark candidates have supporting context:
- PV4/5210953 (score 10) has a motility phenotype (|f| = 5.5), an operon with TatC and ICA (independent component analysis) module M016. [src: truly_dark_genes]
- ANA3/7026383 (score 9) has a nitrogen source phenotype (|f| = 8.6), an operon with an ABC (ATP-binding cassette) transporter and module M018. [src: truly_dark_genes]
- DvH/206658 (score 9) has a stress phenotype (|f| = 5.4). eggNOG suggests trehalose synthase despite the hypothetical annotation, a potential mis-annotation or novel variant. [src: truly_dark_genes]

Among truly dark genes in ICA organisms, 25.9% show operon-like cofitness (|r| ≥ 0.3) with adjacent genes. 594 belong to ICA fitness modules, where guilt-by-association points to phage integrases, metal transporters, chemotaxis systems and iron regulation. [src: truly_dark_genes]

## Caveats: polar effects, operons and lab bias

- Some strong phenotypes may reflect polar effects on downstream genes rather than the truly dark gene's own function. [src: truly_dark_genes]
- Transposon insertions can cause polar effects on downstream genes, which can confound fitness measurements for AMR (antimicrobial resistance) genes in operons. [src: amr_fitness_cost]
- Operon context can be predicted. In ADP1, predictions match the experimentally mapped pca/qui organization of Dal et al. (2005), including a 12-gene operon spanning pcaIJFBDCHG-quiABC plus transport genes. [src: aromatic_catabolism_network]
- Functional enrichment in cofitness neighborhoods can reflect shared laboratory context rather than biological co-regulation. [src: amr_cofitness_networks]
- Condition-specific phenotype data are biased toward lab-testable conditions. [src: costly_dispensable_genes]
- Top conditions in the experimental plans derive from fitness data or keyword inference. [src: functional_dark_matter]
- In the metal_specificity report, general sick genes show slightly higher enrichment for general-stress keywords (13.7%) than metal-specific genes (11.5%). [src: metal_specificity]

## Tensions

- Stress dominates among dark genes with strong effects [src: functional_dark_matter], yet truly dark genes are depleted in stress relative to annotation-lag genes. [src: truly_dark_genes]
- Stress dark genes were predicted to be more accessory, but the test found the reverse direction. [src: functional_dark_matter]

## Open Directions

- Rerun the stress-versus-nutrient comparison on one gene set, using both the all-dark and truly dark definitions, to see whether the opposing results come from the comparison group.
- Check strong truly dark phenotypes for polar effects by testing whether downstream operon genes carry the same fitness profile.
- Run the proposed RB-TnSeq nitrogen and stress screens in MR-1 to test the Route A condition predictions.
- Test whether the mixed-community enrichment survives when controlling for how many experiments of each condition class exist.
