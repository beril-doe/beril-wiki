---
type: "Research direction"
description: "Among substrates not yet tested, such as sugar alcohols, mucins, polyamines and lipids, does any favor lung commensals over P. aeruginosa?"
hypothesis: "Substrates outside the 22 tested, especially sugar alcohols such as xylitol, are used by core commensals but poorly by PA14, giving a selectivity that amino acids and common sugars lack."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "Genomic predictions can be checked in catalog tables, but growth on untested substrates needs new assays."
databases: ["globalusers.carbon_source_phenotypes", "kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gapmind_pathways", "globalusers.carbon_source_phenotypes.phenotype_data_table"]
findings: ["cf_formulation_design--32945b8a"]
conflicts: []
papers: ["17873029", "23707554", "34588194", "35174108"]
builds_on: ["findings/cf_formulation_design--32945b8a"]
projects: ["cf_formulation_design"]
topics: ["translational-microbiome-and-phage-therapeutics"]
---
# Are there selective prebiotics for commensals over P. aeruginosa among substrates the genomes predict?

Among substrates not yet tested, such as sugar alcohols, mucins, polyamines and lipids, does any favor lung commensals over P. aeruginosa?

## Hypothesis

Substrates outside the 22 tested, especially sugar alcohols such as xylitol, are used by core commensals but poorly by PA14, giving a selectivity that amino acids and common sugars lack.

## Why it matters

A selective prebiotic would let a commensal formulation be supported without feeding the pathogen, which the tested panel could not do.

## How to test it

Run sole-carbon-source growth of the five core commensal species and PA14 on the genomically predicted candidate substrates. Check predictions first against pathway calls and carbon-source phenotype data in the lakehouse. Then repeat in mixed culture to see whether commensal products feed PA14.

## What would support or refute it

Support: at least one substrate gives clearly higher growth for commensals than for PA14, and this holds in mixed culture. Refute: PA14 grows equally well on all candidates, or mixed culture shows cross-feeding.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. Genomic predictions can be checked in catalog tables, but growth on untested substrates needs new assays.

## Builds on

- Finding: [[findings/cf_formulation_design--32945b8a|No selective amino acid or sugar prebiotic among tested substrates]] (Candidate novel)

## Closest published work

- [PMID 17873029](https://pubmed.ncbi.nlm.nih.gov/17873029/) Nutritional cues control Pseudomonas aeruginosa multicellular behavior in cystic fibrosis sputum.
- [PMID 23707554](https://pubmed.ncbi.nlm.nih.gov/23707554/) Probiotic strategies for treatment of respiratory diseases.
- [PMID 34588194](https://pubmed.ncbi.nlm.nih.gov/34588194/) R othia mucilaginosa is an anti-inflammatory bacterium in the respiratory tract of patients with chronic lung disease.
- [PMID 35174108](https://pubmed.ncbi.nlm.nih.gov/35174108/) Commensal Bacteria in the Cystic Fibrosis Airway Microbiome Reduce P. aeruginosa Induced Inflammation.

Paper 17873029 describes sputum nutrition for P. aeruginosa, but no retrieved paper screens substrates for selectivity between commensals and the pathogen.
