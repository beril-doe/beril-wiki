---
type: "Concept"
description: "Whether genes that predict growth across genera in a model are also genes whose disruption alters fitness in matched RB-TnSeq experiments, and why the two can disagree; it stops at model performance itself."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md"]
---
# Concordance between cross-genus predictive genes and within-strain gene fitness

Genes that predict growth across genera in a model only weakly coincide with genes whose disruption changes fitness in matched RB-TnSeq (random barcode transposon sequencing) experiments. The main evidence is one report, genotype_to_phenotype_enigma, which measured 1.19× enrichment and explains the gap as a difference in the biological question asked. [src: genotype_to_phenotype_enigma] Other reports add related cautions about what fitness and model predictions measure. See [[entities/fitness-browser]] for the fitness data.

## The measured concordance

Condition-matched Fitness Browser (FB) concordance was weak. The measure is the fraction of top SHAP (Shapley additive explanations) KOs (KEGG orthologs) that show significant fitness effects (|t|>4) in matched FB experiments. Top SHAP features were first expanded to correlated gene blocks at |r|>0.8, giving 57 KOs → 335 FB loci. [src: genotype_to_phenotype_enigma]

The result was 18.7% against a 16.3% random baseline, or 1.19x enrichment. The report reads this as a weak positive: the model's features are barely more fitness-significant than random genes under matched conditions. [src: genotype_to_phenotype_enigma]

Enrichment varied by strain. It ranged from 1.72x in Cup4G11 to 0.83x in pseudo1_N1B4, which showed no enrichment. The 7 FB anchor strains served as a biological validation set, not training data. The report describes the matching of 486 ENIGMA growth-curve and FB fitness pairs as the first integration of these datasets at condition-matched scale. [src: genotype_to_phenotype_enigma]

## Why the two can disagree

The report argues the two measures answer different questions. Weak concordance does not mean the features are non-mechanistic. Gene presence across genera (the prediction task) and gene essentiality within one strain (the FB fitness task) are different biological questions. [src: genotype_to_phenotype_enigma]

The report gives three mechanisms:
- A gene can be critical for prediction across genera, because genera without it do not grow on the substrate. Yet disrupting it in one strain shows no defect, because that strain has redundant pathways or the lab condition differs from the growth assay. [src: genotype_to_phenotype_enigma]
- SHAP spreads credit across correlated features. The causal gene may be a correlated neighbor of the highlighted one, which dilutes concordance. [src: genotype_to_phenotype_enigma]
- The model predicts growth through combinations of prevalence-variable KOs that act as genus-level proxies, not through individually causal genes. The reported AUC (area under curve) is 0.78 for amino acids. [src: genotype_to_phenotype_enigma]

The report still argues that the model uses condition-specific gene-level features. Its example is K10440, a ribose transporter that predicts ribose growth. This sits alongside the weak concordance rather than contradicting it: the features are described as mechanistically coherent, and the matched FB test gives only a weak positive. [src: genotype_to_phenotype_enigma]

## Tensions

- The report's own statements differ on how complete the validation is. It carries out a condition-matched test with correlation-group expansion and reports 1.19× enrichment. [src: genotype_to_phenotype_enigma] Yet another statement says the biological-meaningfulness hypothesis (H3) is only partially addressable and that full FB concordance validation with correlation-group expansion remains to be done. [src: genotype_to_phenotype_enigma] The report states both, and this page does not choose between them.

The report notes that the current 1.19× enrichment uses correlation-expanded blocks. It proposes expanding top-SHAP KOs to all KOs in the same KEGG module, which may recover mechanistic signal and distinguish "wrong feature, right pathway" from "wrong pathway". [src: genotype_to_phenotype_enigma]

## Related evidence from other reports

These findings come from other settings and only parallel the model result.

- In Acinetobacter baylyi ADP1, the report describes flux balance analysis (FBA) as a threshold classifier. It predicts whether a knockout reduces growth to zero, not how much growth falls. [src: adp1_triple_essentiality] RB-TnSeq systematically disagreed with ADP1 knockout experiments (κ<0 across all thresholds), which the report attributes to RB-TnSeq measuring fitness cost rather than lethality. [src: adp1_triple_essentiality] Almost all discordant aromatic degradation genes were FBA-under-predicted: the model gave zero flux, yet deletion impaired growth. [src: adp1_triple_essentiality]
- In the conservation synthesis, genes with no detectable fitness effect in any experiment are 66% core. [src: conservation_fitness_synthesis]
- The essential_genome report's experimentally defined universally essential set is smaller than a computational one. It requires lethal transposon disruption across all 48 tested organisms, which is more stringent than computational conservation. [src: essential_genome]
- In the metal fitness atlas, simple gene presence/absence did not predict metal tolerance, and the report says a regulatory or expression-based model is needed. [src: metal_fitness_atlas] This is a null result for gene content as a predictor in a different trait.

## Open Directions

- Expand top-SHAP KOs to all KOs in the same KEGG module and rerun the matched-experiment test, to separate "wrong feature, right pathway" from "wrong pathway".
- Relate per-strain enrichment to strain properties, such as pathway redundancy, to test why Cup4G11 (1.72x) and pseudo1_N1B4 (0.83x) differ.
- Compare enrichment with and without correlated-block expansion to measure how much SHAP credit dilution lowers concordance.
- Test whether a fitness-cost threshold, rather than significance at |t|>4, changes concordance, since the ADP1 result suggests fitness cost and lethality diverge.
