---
type: "Concept"
description: "Whether pangenome core/accessory status relates to FBA-experiment discordance; stops at ADP1 evidence."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md"]
---
# Pangenome conservation of metabolic-model discordant genes

In Acinetobacter baylyi ADP1, pangenome core/accessory status was not significantly enriched in the genes where flux balance analysis (FBA) and transposon sequencing (TnSeq) disagree (Fisher odds ratio 0.89, p = 0.80). [src: adp1_triple_essentiality] The evidence comes from one organism and one report, and it is a null result. A separate ADP1 report finds that pangenome conservation does relate to a different property, gene dispensability. [src: adp1_deletion_phenotypes] See [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]] for the wider model-versus-experiment question.

## Discordant genes and pangenome status

The ADP1 triple-essentiality analysis found pangenome status overwhelmingly core across all concordance classes (93–100%). Discordant genes showed no significant enrichment for pangenome status: the Fisher odds ratio (OR) was 0.89 with p = 0.80. [src: adp1_triple_essentiality] This is a single-species result, and a nonsignificant test does not show that no relation exists.

An earlier report posed a related but different question. It noted 227 genes with discordant FBA and TnSeq essentiality calls and proposed testing them for pathway or regulatory-function enrichment to guide model refinement. [src: acinetobacter_adp1_explorer] The pangenome test above addresses conservation only.

## Contrast: dispensability and conservation

Conservation does track a different gene class. In the ADP1 deletion-phenotype report, 93.3% of present dispensable genes were pangenome core, against 76.5% of missing dispensable genes (p = 1.4×10⁻²⁰). The report reads this as the 272 missing dispensable genes being less conserved across Acinetobacter species. It suggests that dispensability and pangenome status are linked through evolutionary retention pressure. [src: adp1_deletion_phenotypes] This is an interpretation, not a tested mechanism. See also [[concepts/coverage-gaps-in-deletion-collections-and-their-link-to-pangenome-conservation]].

## Caveats

The core/accessory calls come from the KBase Data Lakehouse species-level A. baylyi pangenome. The deletion-phenotype report notes that this may have limited resolution compared with a population-level analysis. [src: adp1_deletion_phenotypes] The triple-essentiality report proposes expanding the FBA-growth analysis to other Acinetobacter species across the pangenome, comparing aromatic degradation capabilities and separating species-specific from universal patterns. [src: adp1_triple_essentiality]

## Open Directions

- Repeat the discordance test with a population-level pangenome for ADP1 strains. This would show whether the species-level resolution limit hides an effect.
- Test the 227 discordant genes for pathway and regulatory-function enrichment, which the pangenome test did not cover.
- Run the discordance test in other Acinetobacter species. This would show whether the null result is species-specific or universal.
- Compare discordant genes against the missing dispensable genes. This would show whether the two sets overlap.
