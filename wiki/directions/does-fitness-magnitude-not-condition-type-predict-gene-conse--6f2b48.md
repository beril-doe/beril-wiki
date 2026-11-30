---
type: "Research direction"
description: "Is the Desulfovibrio vulgaris result, that fitness magnitude predicts core status more than field-versus-lab condition type, general across bacteria with larger accessory genomes?"
hypothesis: "Across organisms with larger accessory genomes, condition class adds little to predicting core status beyond fitness magnitude, and accessory genes are no more likely than core genes to carry strong condition-specific effects."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Catalog shows the fitness, gene and pangenome tables; the gene-to-cluster mapping and models must be built."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.organism", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.pangenome"]
findings: ["field_vs_lab_fitness--6def5903", "field_vs_lab_fitness--133f8382", "field_vs_lab_fitness--18b97ff6", "conservation_fitness_synthesis--0435a2a0", "metal_fitness_atlas--7bedd365"]
conflicts: []
papers: ["37065130", "29769716", "36097170", "39745363", "25848053"]
builds_on: ["findings/field_vs_lab_fitness--6def5903", "findings/field_vs_lab_fitness--133f8382", "findings/field_vs_lab_fitness--18b97ff6", "findings/conservation_fitness_synthesis--0435a2a0", "findings/metal_fitness_atlas--7bedd365"]
projects: ["conservation_fitness_synthesis", "field_vs_lab_fitness", "metal_fitness_atlas"]
topics: ["gene-fitness-landscapes-and-cofitness-modules"]
---
# Does fitness magnitude, not condition type, predict gene conservation across Fitness Browser organisms?

Is the Desulfovibrio vulgaris result, that fitness magnitude predicts core status more than field-versus-lab condition type, general across bacteria with larger accessory genomes?

## Hypothesis

Across organisms with larger accessory genomes, condition class adds little to predicting core status beyond fitness magnitude, and accessory genes are no more likely than core genes to carry strong condition-specific effects.

## Why it matters

It would test the idea that the core genome reflects general functional importance rather than niche-specific selection, which affects how lab fitness is used to infer ecology.

## How to test it

For Fitness Browser organisms linked to pangenome clades, model core status of each gene on its maximum absolute fitness, number of conditions affected, and condition class (stress, carbon, nitrogen, metal). Compare variance explained by magnitude versus class, including within the Desulfovibrio case where the field-specific and lab-specific gene sets are small, and in species with open pangenomes. Control for essential genes missing from fitness data.

## What would support or refute it

Support: magnitude explains most variance and condition class adds little in all organisms. Refute: condition class adds clear predictive power in organisms with larger accessory genomes.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Catalog shows the fitness, gene and pangenome tables; the gene-to-cluster mapping and models must be built.

## Builds on

- Finding: [[findings/field_vs_lab_fitness--6def5903|Fitness magnitude predicted conservation more than condition type in DvH]] (Candidate novel)
- Finding: [[findings/field_vs_lab_fitness--133f8382|No significant field-specific versus lab-specific conservation difference detected in DvH]] (Candidate novel)
- Finding: [[findings/field_vs_lab_fitness--18b97ff6|Field-stress genes are more core than baseline in DvH]] (Candidate novel)
- Finding: [[findings/conservation_fitness_synthesis--0435a2a0|Accessory genes are not systematically burdensome]] (Candidate novel)
- Finding: [[findings/metal_fitness_atlas--7bedd365|Metal-stress fitness genes are enriched in the core genome]] (Candidate novel)

## Closest published work

- [PMID 37065130](https://pubmed.ncbi.nlm.nih.gov/37065130/) Large-scale genetic characterization of the model sulfate-reducing bacterium, Desulfovibrio vulgaris Hildenborough.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 36097170](https://pubmed.ncbi.nlm.nih.gov/36097170/) A bacterial pan-genome makes gene essentiality strain-dependent and evolvable.
- [PMID 39745363](https://pubmed.ncbi.nlm.nih.gov/39745363/) Transposon-sequencing across multiple Mycobacterium abscessus isolates reveals significant functional genomic diversity among strains.
- [PMID 25848053](https://pubmed.ncbi.nlm.nih.gov/25848053/) General and condition-specific essential functions of Pseudomonas aeruginosa.

37065130 gives Desulfovibrio fitness data and 36097170 and 39745363 show strain-dependent essentiality, but none asks whether condition type or fitness magnitude better predicts conservation.
