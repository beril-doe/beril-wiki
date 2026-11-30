---
type: "Research direction"
description: "Does inhibition of PA14, an ExoU-type strain, predict inhibition of ExoS-type cystic fibrosis isolates by the same commensals?"
hypothesis: "Commensal inhibition depends on strain type through virulence-linked traits, so the ranking of commensals against ExoS-type isolates differs from the ranking against PA14."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "Strain selection can use catalog genome tables, but the inhibition assays against other strains are new measurements."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.genome", "kbase.ke_pangenome.gtdb_species_clade"]
findings: ["cf_formulation_design--87394070"]
conflicts: []
papers: ["11577145", "27881418", "25036925"]
builds_on: ["findings/cf_formulation_design--87394070"]
projects: ["cf_formulation_design"]
topics: ["translational-microbiome-and-phage-therapeutics"]
---
# Do inhibition results for PA14 hold for the ExoS-type strains that dominate cystic fibrosis infections?

Does inhibition of PA14, an ExoU-type strain, predict inhibition of ExoS-type cystic fibrosis isolates by the same commensals?

## Hypothesis

Commensal inhibition depends on strain type through virulence-linked traits, so the ranking of commensals against ExoS-type isolates differs from the ranking against PA14.

## Why it matters

If rankings differ, formulations built on PA14 may fail against most clinical strains, and assays need CF-representative reference strains.

## How to test it

Assay the top commensals against PA14, PAO1 and several ExoS-positive CF isolates, picked using T3SS typing of P. aeruginosa genomes in the pangenome tables. Compare commensal rankings across strains.

## What would support or refute it

Support: commensal rankings shift materially between strain types. Refute: rankings stay similar across ExoU and ExoS strains.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. Strain selection can use catalog genome tables, but the inhibition assays against other strains are new measurements.

## Builds on

- Finding: [[findings/cf_formulation_design--87394070|PA14 assay strain is unrepresentative of cystic fibrosis isolates]] (Extends retrieved work)

## Closest published work

- [PMID 11577145](https://pubmed.ncbi.nlm.nih.gov/11577145/) Prevalence of type III secretion genes in clinical and environmental isolates of Pseudomonas aeruginosa.
- [PMID 27881418](https://pubmed.ncbi.nlm.nih.gov/27881418/) Environmental Pseudomonads Inhibit Cystic Fibrosis Patient-Derived Pseudomonas aeruginosa.
- [PMID 25036925](https://pubmed.ncbi.nlm.nih.gov/25036925/) Predominant pathogen competition and core microbiota divergence in chronic airway infection.

Paper 11577145 found exoS predominates in CF isolates, but it did not test whether commensal inhibition depends on strain type.
