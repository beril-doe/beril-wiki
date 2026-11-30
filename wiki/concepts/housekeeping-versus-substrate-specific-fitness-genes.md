---
type: "Concept"
description: "Separating pleiotropic biosynthesis genes that matter in every minimal-medium condition from genes specific to one carbon or nitrogen source in fitness screens."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Housekeeping versus substrate-specific fitness genes

Fitness screens mix pleiotropic biosynthesis genes, which matter in nearly every minimal-medium condition, with genes specific to one substrate. In Pseudomonas fluorescens FW300-N2E3 the report separates the two by how many conditions a gene is significant in. [src: fw300_metabolic_consistency] The clearest evidence is this one strain ([[entities/pseudomonas-fluorescens-fw300-n2e3]]). Context comes from Acinetobacter baylyi ADP1 ([[entities/acinetobacter-baylyi-adp1]]) and cross-species [[entities/fitness-browser]] analyses.

## Housekeeping genes in FW300-N2E3

Across 21 Web of Microbes (WoM) metabolites with matching Fitness Browser (FB) experiments, FW300-N2E3 had significant fitness effects (|fit| > 1, |t| > 4) for 601 unique genes. It had 4,764 significant gene-condition hits in total. Of these genes, 231 were significant in 3+ metabolite conditions. The top 18, significant in all 21 conditions, were amino acid biosynthesis enzymes. Examples are homoserine O-acetyltransferase (methionine), ATP (adenosine triphosphate) phosphoribosyltransferase (histidine), dihydroxy-acid dehydratase (branched-chain amino acids), isopropylmalate dehydrogenase (leucine), shikimate dehydrogenase (aromatic amino acids) and imidazoleglycerol-phosphate dehydratase (histidine). [src: fw300_metabolic_consistency]

The report says these genes score everywhere because they encode essential histidine, leucine, methionine and aromatic amino acid biosynthesis, not substrate-specific catabolism. It interprets them as essential for growth on any minimal medium, which it calls "housekeeping fitness". [src: fw300_metabolic_consistency]

## Substrate-specific genes

About 370 genes were significant in only 1-2 conditions. The report calls these the truly substrate-specific ones. Examples are carnitine-specific transporters, lactate dehydrogenases and trehalose-specific phosphotransferases. The most genetically complex metabolisms were carnitine (283 genes), alanine (295 genes across D/L forms), arginine (270 genes) and tryptophan (231 genes). [src: fw300_metabolic_consistency]

The report cautions that the fitness signal contains both components. It recommends separating them in future WoM–FB integration. [src: fw300_metabolic_consistency]

Emerged metabolites (produced de novo) had slightly more fitness-important genes than Increased metabolites (already present but amplified), with high variance. For 7 Emerged metabolites the report gives mean significant genes 184.4 +/- 115.5, mean detrimental 221.0 and mean beneficial 21.0. For 14 Increased metabolites it gives 163.5 +/- 74.1, 206.5 and 12.8. Both categories had detrimental:beneficial ratios of about 10:1. The report reads this as most fitness-significant genes being required for growth, not inhibitory. [src: fw300_metabolic_consistency]

## Related evidence from other organisms

In ADP1, 625 genes (31%) have a condition specificity score ≥ 1.0, so their growth importance is concentrated on one carbon source. The report says the top condition-specific genes for each carbon source match the expected metabolic pathways. It adds that these genes include many with known functions that a single carbon source would not reveal. [src: adp1_deletion_phenotypes] A separate ADP1 analysis found a mean pairwise defect correlation across conditions of 0.38 (range: -0.03 to 1.0). That indicates moderate but incomplete overlap in the genes required on different carbon sources. [src: adp1_triple_essentiality] See [[concepts/condition-specific-fitness-correlation-across-carbon-sources]].

In Fitness Browser genes, those tagged in specificphenotype for strong condition-specific effects are 77.3% core versus 70.3% for genes without specific phenotypes (OR (odds ratio)=1.78, p=1.8e-97). [src: fitness_effects_conservation]

The same logic appears for metals. The metal_specificity report interprets genes important only for metals, and not for antibiotics, osmotic stress, carbon sources or other conditions, as the bona fide metal resistance repertoire. [src: metal_specificity] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

Biosynthesis and utilization pathways also differ in how often they are latent. Carbon source utilization pathways were 3.7× more likely to be latent than amino acid biosynthesis pathways (24.3% vs 6.5%). The report predicts that nutrient-rich organisms lose carbon-pathway genes, while amino acid biosynthesis genes are retained under stronger purifying selection. [src: metabolic_capability_dependency] When fitness effects are stratified by condition type (nitrogen source, carbon source, stress, other), all 66 Latent Capability pathway-organism pairs become fitness-important under at least one condition type. [src: pathway_capability_dependency]

## Open Directions

- Apply a breadth cut-off like the FW300-N2E3 one (all 21 conditions versus 1-2) to ADP1 and other Fitness Browser organisms. This would show whether the housekeeping set is always amino acid biosynthesis.
- Recompute ADP1 condition specificity (625 genes) after removing the housekeeping set. This would show how much of the 0.38 correlation the housekeeping genes explain.
- Test whether the roughly 370 substrate-specific FW300-N2E3 genes are less conserved than the housekeeping genes. This would link the split to the core-versus-specific pattern in the Fitness Browser.
- Rerun the WoM–FB integration with housekeeping genes removed. This would check whether the Emerged versus Increased difference survives.
