---
type: "Method"
description: "Gene knockdown approach proposed for essential dark genes that cannot be disrupted by transposon mutagenesis."
sources: ["summaries/functional_dark_matter__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
aliases: ["CRISPRi", "Mobile-CRISPRi"]
---
# CRISPR interference knockdown

This page covers CRISPR interference (CRISPRi) knockdown, the gene knockdown approach proposed for essential dark genes that transposon mutagenesis cannot disrupt. The report proposes CRISPRi as an experimental path to these genes that transposon mutagenesis cannot provide. [src: functional_dark_matter] The cited claims describe proposed experiments and candidate rankings. None of them reports a CRISPRi result. See [[summaries/functional_dark_matter__REPORT]] for the full report.

## Key facts

- The covering set contains 8,900 essential genes that cannot be studied by transposon knockout. [src: functional_dark_matter] The covering set assigns these genes to specific organisms for CRISPRi-based approaches. [src: functional_dark_matter] The action plans flag the same 8,900 genes for CRISPRi. [src: functional_dark_matter] See [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]] and [[concepts/limits-of-transposon-based-essentiality-calls]] for the underlying blind spot.
- Per-organism plans recommend CRISPRi knockdown for essential genes in tractable organisms. They recommend condition-specific transposon sequencing (TnSeq) for fitness-active genes and broad phenotypic screens for true knowledge gaps. [src: functional_dark_matter]
- The recommended approach is growth curves under standard and stress conditions, using Mobile-CRISPRi (Peters et al. 2019) for non-model organisms. [src: functional_dark_matter] A separate report, truly_dark_genes, suggests that Mobile-CRISPRi could enable rapid functional testing across organisms. [src: truly_dark_genes] See [[summaries/truly_dark_genes__REPORT]].

## Candidate prioritisation

The top essential dark gene candidates are genes with no viable knockout mutants. Gene-neighborhood context, cross-species conservation and domain structure make knockdown experiments feasible for them. NB07 ranks essential dark genes using gene neighbors, phylogenetic breadth, cross-organism conservation, domain annotations and CRISPRi tractability. It produces 50 ranked candidates amenable to CRISPRi knockdown. [src: functional_dark_matter]

Each of the top 50 candidates has a specific CRISPRi design. Each design gives the target organism, sgRNA target, growth condition, expected phenotype and validation strategy. [src: functional_dark_matter]

## Example: Keio:14796

The #1 candidate is Keio:14796, which has a YbeY domain. The report predicts an ion transport function from its operon with an annotated ion transport gene. It proposes testing this by CRISPRi knockdown in *Escherichia coli* Keio on varied carbon and nitrogen sources, with OD600 monitored for growth defects. The proposed *E. coli* K-12 route knocks down the top 20 essential dark genes with growth curves. It uses the highest-tractability organism (0.9) and mature CRISPRi tools. Keio:14796 (YbeY domain, score 0.875) is the top target. [src: functional_dark_matter] See [[entities/escherichia-coli]].
