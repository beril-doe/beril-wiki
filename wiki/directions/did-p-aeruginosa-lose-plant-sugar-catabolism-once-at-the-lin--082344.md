---
type: "Research direction"
description: "Is the loss of xylose, arabinose and myo-inositol catabolism in the P. aeruginosa group a single ancestral event?"
hypothesis: "Loss of these sugar pathways maps to a single branch at the base of the P. aeruginosa group, not repeated independent losses within it."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Pathway calls and taxonomy are in the catalog; tree reconstruction is new computation."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gapmind_pathways", "kbase.ke_pangenome.gtdb_taxonomy_r214v1", "kbase.ke_pangenome.gtdb_species_clade"]
findings: ["pseudomonas_carbon_ecology--3c250ab4", "pseudomonas_carbon_ecology--68dd02b4", "pseudomonas_carbon_ecology--c0ba5786"]
conflicts: []
papers: ["29636437", "18287045", "22576821"]
builds_on: ["findings/pseudomonas_carbon_ecology--3c250ab4", "findings/pseudomonas_carbon_ecology--68dd02b4", "findings/pseudomonas_carbon_ecology--c0ba5786"]
projects: ["pseudomonas_carbon_ecology"]
topics: ["metabolic-traits-auxotrophy-and-community-dependence"]
---
# Did P. aeruginosa lose plant-sugar catabolism once at the lineage base or repeatedly?

Is the loss of xylose, arabinose and myo-inositol catabolism in the P. aeruginosa group a single ancestral event?

## Hypothesis

Loss of these sugar pathways maps to a single branch at the base of the P. aeruginosa group, not repeated independent losses within it.

## Why it matters

A single ancestral loss would mean clinical specialisation did not drive the loss, which changes how infection-associated metabolic loss is read.

## How to test it

Map GapMind pathway completeness for the sugar pathways onto a Pseudomonas species tree from GTDB taxonomy and reconstruct ancestral states. Compare clinical and environmental isolates, weighting for the 53% share of P. aeruginosa genomes.

## What would support or refute it

Support: reconstruction shows one loss at the group base, with no regain. Refute: multiple independent losses across the group, or variable completeness among environmental isolates.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Pathway calls and taxonomy are in the catalog; tree reconstruction is new computation.

## Builds on

- Finding: [[findings/pseudomonas_carbon_ecology--3c250ab4|P. aeruginosa metabolic loss may be ancestral, not acquired in infection]] (Candidate novel)
- Finding: [[findings/pseudomonas_carbon_ecology--68dd02b4|P. aeruginosa group lost plant sugar catabolism kept by P. fluorescens group]] (Candidate novel)
- Finding: [[findings/pseudomonas_carbon_ecology--c0ba5786|Amino acid and core organic acid catabolism stays near-universal in both subgenera]] (Insufficient literature evidence)

## Closest published work

- [PMID 29636437](https://pubmed.ncbi.nlm.nih.gov/29636437/) Convergent Metabolic Specialization through Distinct Evolutionary Paths in Pseudomonas aeruginosa.
- [PMID 18287045](https://pubmed.ncbi.nlm.nih.gov/18287045/) Dynamics of Pseudomonas aeruginosa genome evolution.
- [PMID 22576821](https://pubmed.ncbi.nlm.nih.gov/22576821/) Identification of traits shared by rhizosphere-competent strains of fluorescent pseudomonads.

Papers 29636437 and 18287045 address specialisation in infection and genome plasticity; neither maps pathway loss to the lineage.
