---
type: "Organism"
description: "Lung-adapted commensal that serves as the formulation anchor species."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md"]
aliases: ["N. mucosa"]
---
# Neisseria mucosa

Neisseria mucosa (N. mucosa) is a lung-adapted commensal that the cf_formulation_design report uses as the anchor species for cystic fibrosis (CF) formulations. The evidence comes from one report, with one digest entry that restates a pangenome result. The report calls N. mucosa the best single organism, but it also says low niche coverage limits its use alone. [src: cf_formulation_design]

## Key facts

- The core-species profile gives best inhibition of 88%, engraftability of 1.595, and a pangenome of 15 genomes (8 in the PROTECT clade). Amino acid (AA) pathway conservation is 16/18 (18/18 in the PROTECT clade), and 5 (33%) genomes are from the lung. [src: cf_formulation_design]
- Among inhibition-tested species, N. mucosa has the highest engraftability score. It combines high prevalence with strong transcriptional activity. [src: cf_formulation_design]
- Of 21 lung/respiratory genomes identified, N. mucosa contributes 5 (33%). [src: cf_formulation_design] The KBase Data Lakehouse digest says 33% of its genomes are from respiratory sources, which makes it disproportionately lung-associated compared with other formulation species. [src: discoveries]
- The report cites Weyand as reviewing Neisseria colonization models in the upper respiratory tract and noting N. mucosa's prevalence in oral tissue. [src: cf_formulation_design] The report treats N. mucosa engraftment as an assumption, with ecological context from that literature. [src: cf_formulation_design]

## Role in formulations

The report treats N. mucosa as the indispensable anchor at every formulation size. It lists the highest engraftability (1.6), strong inhibition (88%), lung adaptation (33%) and near-additive pairwise interactions. The strict-safe k=1 formulation is N. mucosa ASMA-3643, with composite 0.753, 18% PA14 niche coverage, 88% inhibition and engraftability 1.595. Low coverage limits it as a monotherapy. [src: cf_formulation_design]

Larger formulations build on it:
- The report recommends the k=2 formulation of [[entities/rothia-dentocariosa]] plus N. mucosa as the primary clinical candidate for CF airways. [src: cf_formulation_design]
- Both species are naturally lung-adapted, with 33–38% respiratory genomes in the pangenome. Both are dual-mechanism inhibitors, combining metabolic inhibition and direct antagonism. [src: cf_formulation_design]
- The k=3 formulation of Micrococcus luteus, N. mucosa and [[entities/streptococcus-salivarius]] is an aspirational second-line candidate. It depends on showing M. luteus lung engraftment in vivo. [src: cf_formulation_design]

See also [[concepts/multi-criterion-design-of-protective-microbiome-formulations]] and [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals]].

## Interactions and inhibition mechanism

Pairwise testing finds near-additive PA14 inhibition for N. mucosa combinations, though some pairs show modest antagonism. The two N. mucosa pairs were near-additive (+5.3% and −2.2%). The report reads this as support for its anchor role, because N. mucosa does not interfere with partners. [src: cf_formulation_design] See [[concepts/pairwise-interaction-among-commensals-in-competition-assays]].

In the report's metabolic model of PA14 inhibition, S. salivarius, N. mucosa and Gemella sanguinis show strong positive residuals. N. mucosa ASMA-3643 has a top positive residual of +57.2% relative to metabolic predictions. [src: cf_formulation_design] See [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]].

## Pangenome and pathway conservation

The pangenome has two N. mucosa clades. NB07 uses s__Neisseria_mucosa_A (15 genomes). The PROTECT reference genome GCA_003028315.1 maps to s__Neisseria_mucosa (8 genomes). [src: cf_formulation_design]

For the 15 genomes, 16/16 (100%) AA pathways and 27/27 (100%) carbon pathways are conserved at >95%. The same quote gives 16/18 for the 15-genome clade elsewhere in the profile. [src: cf_formulation_design] Neither claim explains the 16/16 versus 16/18 denominators, so this page states both.

A sensitivity check on the 8-genome clade shows stronger conservation. It finds 18/18 AA pathways at >95%, against 16/18 for the 15-genome clade. It also finds 37/62 carbon pathways, against 27/62. The report concludes that the primary analysis understates conservation for this anchor species. The 8-genome clade has only 1 respiratory genome, which limits how far the lung-adaptation figures carry over to it. [src: cf_formulation_design] See [[concepts/species-level-conservation-of-metabolic-pathways-across-pangenomes]].

## Open work proposed by the report

The report proposes comparative genomics of the top direct antagonists against low-inhibition isolates of the same species. These are ASMA-737 S. salivarius, ASMA-3044 G. sanguinis and ASMA-3643 N. mucosa. The search targets bacteriocin gene clusters, type VI secretion system (T6SS) loci and secreted enzymes. [src: cf_formulation_design]

Source: [[summaries/cf_formulation_design__REPORT]], [[summaries/discoveries]].
