---
type: "Gene_Or_Pathway"
description: "Conjugative/secretion machinery (VirB4/6/8/9/10/11, VirD4, TraI/D, TrwB, TraG) used to identify transfer-capable genomes, including virB4/virD4 enrichment in cultured genomes."
sources: ["summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/t4ss_cazy_environmental_hgt__REPORT.md"]
aliases: ["Conjugation machinery virB4 and virD4", "T4SS", "virB4", "virD4"]
---
# Type IV secretion system

This page covers the type IV secretion system, also called conjugation machinery virB4 and virD4. Reports use T4SS marker genes to flag genomes that may transfer DNA, and they define the markers in environmental MAGs as VirB4/6/8/9/10/11, VirD4, TraI/D, TrwB and TraG. [src: t4ss_cazy_environmental_hgt] Three projects measured it. Each result comes from a single project, and several explanations are stated only as hypotheses.

## Key facts

- The plant marker panel gated KEGG module M00333 (T4SS) at ≥3 genes. [src: plant_microbiome_ecotypes]

## Cultured genomes versus subsurface MAGs

The markers virB4 and virD4 were predicted to be depleted by plasmid loss during cultivation. They were instead enriched in cultured genomes (log2 +2.8 to +3.3). In the cultured-isolate versus subsurface-MAG comparison, the conjugation/MGE group (mobile genetic elements) had 2 KOs. Their mean log2 ratio was +3.08, and 2 of 2 were significant, contrary to the predicted depletion. [src: oak_ridge_cultivation_gap]

The report hypothesizes that isolates retain genomically integrated conjugation machinery, while episomal elements are lost during cultivation. It also suggests that the published prediction of MGE depletion may apply only to episomal elements, which whole-genome sequencing of either cohort does not capture. [src: oak_ridge_cultivation_gap] See [[concepts/mobile-genetic-element-retention-in-cultured-isolates-versus-episomal-loss]] and [[summaries/oak_ridge_cultivation_gap__REPORT]].

## Plant-associated genomes

T4SS gene clusters were strongly accessory/singleton-enriched, with 48.5% singleton. T4SS had 45.8% prevalence among plant-associated genomes in the refined marker analysis. [src: plant_microbiome_ecotypes]

T4SS pathogenic markers showed significant transposase enrichment (OR=3.23, odds ratio). T4SS also had the most co-located marker-transposase pairs (84,411) and the closest median distance (238 genes). [src: plant_microbiome_ecotypes] See [[concepts/mobile-elements-and-horizontal-transfer-of-plant-interaction-genes]], [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]] and [[summaries/plant_microbiome_ecotypes__REPORT]].

## Environmental MAGs and carbohydrate-active enzymes

T4SS/conjugative machinery occurred in 21.8% of 30,497 high-quality environmental MAGs (6,652 MAGs). T4SS+ genomes had 10× higher MGE density (p<0.001). [src: t4ss_cazy_environmental_hgt]

The report finds T4SS machinery significantly co-localised with GT2 glycosyltransferase cassettes. It also reports phylogenetic incongruence in the GT2 gene tree as positive evidence for 32 cross-phylum horizontal gene transfer (HGT) events. In the GT2 neighbourhood analysis, list-format parsing found T4SS in 503 neighbourhood entries and GT2 in 495. The report reads this as confirming syntenic co-localisation at the contig level. [src: t4ss_cazy_environmental_hgt] See [[concepts/horizontal-transfer-of-carbohydrate-active-enzymes-via-conjugative-machinery]], [[entities/glycosyl-transferases]] and [[summaries/t4ss_cazy_environmental_hgt__REPORT]].
