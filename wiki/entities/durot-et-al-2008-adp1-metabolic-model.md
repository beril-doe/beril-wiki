---
type: "Dataset"
description: "Genome-scale metabolic model of Acinetobacter baylyi ADP1 providing FBA predictions."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md"]
aliases: ["ADP1 FBA model", "ModelSEED ADP1 model"]
---
# Durot et al. 2008 ADP1 metabolic model

This page is about the genome-scale metabolic model of Acinetobacter baylyi ADP1 that provides flux balance analysis (FBA) predictions. The ADP1 report cites Durot et al. (2008) as the source of FBA predictions for both of its studies. [src: adp1_triple_essentiality] The evidence comes from single-organism analyses. See [[entities/flux-balance-analysis]] for the method.

## Key facts

- The ADP1 report cites Durot et al. (2008), "Iterative reconstruction of a global metabolic model of *Acinetobacter baylyi* ADP1 using high-throughput growth phenotype and gene essentiality data" (*BMC Systems Biology* 2:85). [src: adp1_triple_essentiality]
- The same report credits Durot et al. (2008) with an original report of ~75% FBA-TnSeq concordance. [src: adp1_triple_essentiality]
- The report builds on the Durot et al. (2008) FBA metabolic model. [src: adp1_triple_essentiality]
- The original analysis uses essential, variable, or blocked predictions from a ModelSEED metabolic model in minimal media. [src: adp1_triple_essentiality]
- Minimal-media predictions are stored as `minimal_media_class` for 866 genes. [src: adp1_triple_essentiality]
- Rich-media predictions are stored as `rich_media_class` for 866 genes. [src: adp1_triple_essentiality]

For the concordance question, see [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]]. Full report: [[summaries/adp1_triple_essentiality__REPORT]].

## Behaviour on aromatic substrates

The model sees increased Complex I demand on aromatic substrates but misses the resulting bottleneck. It predicts 1.76× higher Complex I flux on aromatic substrates (0.55 vs 0.31). It still predicts 0% Complex I essentiality. [src: aromatic_catabolism_network]

The aromatic catabolism report gives reasons for this failure. FBA models optimize for growth rate and can redistribute flux through alternative pathways. Complex I acts as one multi-subunit complex, so loss of any subunit eliminates function entirely. The report calls this a threshold effect that FBA's linear programming framework does not capture. [src: aromatic_catabolism_network]

The model also has coverage gaps. In ADP1, 30/51 quinate-specific genes have no FBA reaction mappings. Cofactor supply chains (pyrroloquinoline quinone, PQQ, and iron) and regulatory genes are therefore invisible to the model. [src: aromatic_catabolism_network]

These limits are examples of the pattern in [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]]. Full report: [[summaries/aromatic_catabolism_network__REPORT]].
