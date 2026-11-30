---
type: "Research direction"
description: "Do weak species-level environment effects on gene content arise because adaptation tracks genus-level lifestyle rather than differences among species of one genus?"
hypothesis: "Environment classes predict gene content between genera much better than between species of the same genus. Within-genus label shuffles remove most of the signal."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Pathway, taxonomy and environment metadata tables are in the catalog, but classifiers and permutation tests must be built."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gapmind_pathways", "kbase.ke_pangenome.ncbi_env", "kbase.ke_pangenome.gtdb_taxonomy_r214v1", "kbase.ke_pangenome.genome", "kbase.ke_pangenome.gtdb_species_clade"]
findings: ["plant_microbiome_ecotypes--9a9aeb0d", "pseudomonas_carbon_ecology--3c250ab4", "pseudomonas_carbon_ecology--2c6859d6", "pseudomonas_carbon_ecology--68dd02b4"]
conflicts: []
papers: ["29255260", "22792073", "18287045", "29636437", "22576821"]
builds_on: ["findings/plant_microbiome_ecotypes--9a9aeb0d", "findings/pseudomonas_carbon_ecology--3c250ab4", "findings/pseudomonas_carbon_ecology--2c6859d6", "findings/pseudomonas_carbon_ecology--68dd02b4"]
projects: ["plant_microbiome_ecotypes", "pseudomonas_carbon_ecology"]
topics: ["ecotypes-and-environmental-gene-content-differentiation"]
---
# Is environment-linked gene-content structure genus-scale rather than species-scale across bacteria?

Do weak species-level environment effects on gene content arise because adaptation tracks genus-level lifestyle rather than differences among species of one genus?

## Hypothesis

Environment classes predict gene content between genera much better than between species of the same genus. Within-genus label shuffles remove most of the signal.

## Why it matters

Plant-association markers looked genus-scale. If this holds generally, the near-null species-level environment effects are expected, and adaptation studies should be designed at genus level.

## How to test it

Classify species by environment from genome-level isolation metadata. Predict environment from gene-cluster or GapMind pathway profiles with and without within-genus label permutation, as in the plant study. Include Pseudomonas, where aeruginosa-group sugar-catabolism loss may be ancestral, as a test case. Compare accuracy at genus and species scale.

## What would support or refute it

Support: accuracy falls to chance under within-genus shuffles, and between-genus contrasts carry the signal. Refute: environment remains predictable among congeneric species after shuffling.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Pathway, taxonomy and environment metadata tables are in the catalog, but classifiers and permutation tests must be built.

## Builds on

- Finding: [[findings/plant_microbiome_ecotypes--9a9aeb0d|Most marker plant-association signals are genus-scale, not species-scale]] (Candidate novel)
- Finding: [[findings/pseudomonas_carbon_ecology--3c250ab4|P. aeruginosa metabolic loss may be ancestral, not acquired in infection]] (Candidate novel)
- Finding: [[findings/pseudomonas_carbon_ecology--2c6859d6|Carbon pathway profiles associate with isolation environment among free-living and plant-associated species]] (Extends retrieved work)
- Finding: [[findings/pseudomonas_carbon_ecology--68dd02b4|P. aeruginosa group lost plant sugar catabolism kept by P. fluorescens group]] (Candidate novel)

## Closest published work

- [PMID 29255260](https://pubmed.ncbi.nlm.nih.gov/29255260/) Genomic features of bacterial adaptation to plants.
- [PMID 22792073](https://pubmed.ncbi.nlm.nih.gov/22792073/) Comparative genomics of plant-associated Pseudomonas spp.: insights into diversity and inheritance of traits involved in multitrophic interactions.
- [PMID 18287045](https://pubmed.ncbi.nlm.nih.gov/18287045/) Dynamics of Pseudomonas aeruginosa genome evolution.
- [PMID 29636437](https://pubmed.ncbi.nlm.nih.gov/29636437/) Convergent Metabolic Specialization through Distinct Evolutionary Paths in Pseudomonas aeruginosa.
- [PMID 22576821](https://pubmed.ncbi.nlm.nih.gov/22576821/) Identification of traits shared by rhizosphere-competent strains of fluorescent pseudomonads.

Papers 29255260 and 22792073 describe plant-associated genomic features, and 18287045 and 29636437 describe P. aeruginosa genome evolution. None tests scale of signal across genera.
