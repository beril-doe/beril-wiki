---
type: "Research direction"
description: "For metabolic reactions needing gapfilling with no EC number, does structure-based search find candidate genes that BLAST misses?"
hypothesis: "Structure-based remote-homology search assigns candidate genes to a meaningful share of the unresolved reaction-organism pairs, including EC-less reactions, which homology search resolved much less often."
approach: "analysis then experiment"
readiness: "needs compute"
readiness_basis: "Reaction and gene tables appear in the catalog. Structure search is new computation, and the catalog did not show the gap-pair tables."
databases: ["kbase.msd_biochemistry", "kescience.alphafold", "kescience.fitnessbrowser"]
tables: ["kbase.msd_biochemistry.reaction", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.genedomain", "kescience.alphafold.alphafold_msa_depths"]
findings: ["annotation_gap_discovery--127bffdf", "annotation_gap_discovery--ccaed616", "annotation_gap_discovery--7e672e34"]
conflicts: []
papers: ["40791542", "42695892", "34791371", "22125499"]
builds_on: ["findings/annotation_gap_discovery--127bffdf", "findings/annotation_gap_discovery--ccaed616", "findings/annotation_gap_discovery--7e672e34"]
projects: ["annotation_gap_discovery"]
topics: ["functional-dark-matter-and-annotation-resolution"]
---
# Can structure-based search resolve gapfilled reactions that sequence homology leaves unassigned?

For metabolic reactions needing gapfilling with no EC number, does structure-based search find candidate genes that BLAST misses?

## Hypothesis

Structure-based remote-homology search assigns candidate genes to a meaningful share of the unresolved reaction-organism pairs, including EC-less reactions, which homology search resolved much less often.

## Why it matters

It would show whether structure prediction can close metabolic-model gaps, and which gaps need biochemistry instead.

## How to test it

Take the unresolved gap pairs and the EC-less dark reactions in the 14 Fitness Browser organisms. Predict or fetch structures for fitness-important candidate genes, run Foldseek-style remote search and score hits against reaction chemistry. Check candidates against fitness on the matching carbon source.

## What would support or refute it

Support: structure search proposes candidates for a clear share of unresolved pairs that also show carbon-source fitness. Refute: it adds essentially nothing beyond BLAST.

## Data

Approach: analysis then experiment. Readiness: needs compute. Reaction and gene tables appear in the catalog. Structure search is new computation, and the catalog did not show the gap-pair tables.

## Builds on

- Finding: [[findings/annotation_gap_discovery--127bffdf|Dark reactions without EC numbers are resolved far less often]] (Insufficient literature evidence)
- Finding: [[findings/annotation_gap_discovery--ccaed616|Over half of gap pairs have no convincing gene candidate]] (Insufficient literature evidence)
- Finding: [[findings/annotation_gap_discovery--7e672e34|BLAST homology is the strongest single evidence stream but not sufficient]] (Insufficient literature evidence)

## Closest published work

- [PMID 40791542](https://pubmed.ncbi.nlm.nih.gov/40791542/) Fold first, ask later: structure-informed function annotation of Pseudomonas phage proteins.
- [PMID 42695892](https://pubmed.ncbi.nlm.nih.gov/42695892/) ProtPen Combines Sequence- and Structure-based Approaches to Facilitate Protein Function Predictions on a Proteome-wide Scale.
- [PMID 34791371](https://pubmed.ncbi.nlm.nih.gov/34791371/) AlphaFold Protein Structure Database: massively expanding the structural coverage of protein-sequence space with high-accuracy models.
- [PMID 22125499](https://pubmed.ncbi.nlm.nih.gov/22125499/) Evidence-based annotation of gene function in Shewanella oneidensis MR-1 using genome-wide fitness profiling across 121 conditions.

PMID 40791542 and 42695892 use structure for protein function prediction. Neither applies it to gapfilled metabolic reactions without EC numbers.
