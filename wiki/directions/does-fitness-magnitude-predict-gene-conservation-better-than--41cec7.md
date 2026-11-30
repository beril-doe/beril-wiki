---
type: "Research direction"
description: "Does the core genome reflect general functional importance rather than niche-specific selection, and does this hold beyond Desulfovibrio vulgaris Hildenborough?"
hypothesis: "Across Fitness Browser organisms, fitness magnitude predicts core membership better than condition class does, including in organisms with larger accessory genomes."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Experiment, gene and pangenome tables are in the catalog; fitness values and condition mapping need computing and manual curation."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.organism", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.pangenome"]
findings: ["field_vs_lab_fitness--6def5903", "field_vs_lab_fitness--133f8382", "field_vs_lab_fitness--18b97ff6", "field_vs_lab_fitness--e9a7edc7"]
conflicts: []
papers: ["37065130", "29769716", "36097170", "25848053"]
builds_on: ["findings/field_vs_lab_fitness--6def5903", "findings/field_vs_lab_fitness--133f8382", "findings/field_vs_lab_fitness--18b97ff6", "findings/field_vs_lab_fitness--e9a7edc7"]
projects: ["field_vs_lab_fitness"]
topics: ["gene-essentiality-and-perturbation-assay-validity"]
---
# Does fitness magnitude predict gene conservation better than condition type across bacteria?

Does the core genome reflect general functional importance rather than niche-specific selection, and does this hold beyond Desulfovibrio vulgaris Hildenborough?

## Hypothesis

Across Fitness Browser organisms, fitness magnitude predicts core membership better than condition class does, including in organisms with larger accessory genomes.

## Why it matters

If true, condition-specific genes are not special for conservation, and field-relevant genes cannot be found by pangenome status alone.

## How to test it

For each Fitness Browser organism with a pangenome link, classify experiments into condition classes using the experiment table. Compare models of core status using fitness magnitude alone, condition class alone, and both. Repeat in organisms with high and low accessory fractions, and compare with DvH, where the field-versus-lab comparison was not different and field-stress genes were somewhat more core.

## What would support or refute it

Support: magnitude outperforms condition class in most organisms. Refute: condition class adds clear predictive power, especially in organisms with large accessory genomes.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Experiment, gene and pangenome tables are in the catalog; fitness values and condition mapping need computing and manual curation.

## Builds on

- Finding: [[findings/field_vs_lab_fitness--6def5903|Fitness magnitude predicted conservation more than condition type in DvH]] (Candidate novel)
- Finding: [[findings/field_vs_lab_fitness--133f8382|No significant field-specific versus lab-specific conservation difference detected in DvH]] (Candidate novel)
- Finding: [[findings/field_vs_lab_fitness--18b97ff6|Field-stress genes are more core than baseline in DvH]] (Candidate novel)
- Finding: [[findings/field_vs_lab_fitness--e9a7edc7|Module conservation did not correlate with field activity in DvH]] (Candidate novel)

## Closest published work

- [PMID 37065130](https://pubmed.ncbi.nlm.nih.gov/37065130/) Large-scale genetic characterization of the model sulfate-reducing bacterium, Desulfovibrio vulgaris Hildenborough.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 36097170](https://pubmed.ncbi.nlm.nih.gov/36097170/) A bacterial pan-genome makes gene essentiality strain-dependent and evolvable.
- [PMID 25848053](https://pubmed.ncbi.nlm.nih.gov/25848053/) General and condition-specific essential functions of Pseudomonas aeruginosa.

PMID 37065130 gives DvH fitness data and 29769716 gives cross-bacterial fitness data, but neither compares condition type with fitness magnitude as predictors of conservation.
