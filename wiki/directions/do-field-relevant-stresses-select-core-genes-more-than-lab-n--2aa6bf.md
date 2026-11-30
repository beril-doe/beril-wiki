---
type: "Research direction"
description: "Does the enrichment of field-stress genes in the core genome, seen in one sulfate reducer, appear in organisms with larger accessory genomes?"
hypothesis: "In organisms with larger pangenomes, field-like stress genes are more core than lab-nutrient genes, an effect hidden in DvH by a high baseline core fraction."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Tables are in the catalog; condition classification for new organisms must be done."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.genefitness", "kescience.fitnessbrowser.experiment", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.alphaearth_embeddings_all_years"]
findings: ["field_vs_lab_fitness--133f8382", "field_vs_lab_fitness--18b97ff6", "field_vs_lab_fitness--6def5903", "field_vs_lab_fitness--bb9be0bb"]
conflicts: ["conflict--core-genome-enrichment-of-metal-stress-fitness-genes--a11a1fa9"]
papers: ["37065130", "29769716", "36097170", "42262111"]
builds_on: ["findings/field_vs_lab_fitness--133f8382", "findings/field_vs_lab_fitness--18b97ff6", "findings/field_vs_lab_fitness--6def5903", "findings/field_vs_lab_fitness--bb9be0bb", "conflicts/conflict--core-genome-enrichment-of-metal-stress-fitness-genes--a11a1fa9"]
projects: ["counter_ion_effects", "field_vs_lab_fitness", "metal_fitness_atlas"]
topics: ["laboratory-fitness-versus-natural-selection-and-gene-conservation"]
---
# Do field-relevant stresses select core genes more than lab nutrient conditions in other organisms?

Does the enrichment of field-stress genes in the core genome, seen in one sulfate reducer, appear in organisms with larger accessory genomes?

## Hypothesis

In organisms with larger pangenomes, field-like stress genes are more core than lab-nutrient genes, an effect hidden in DvH by a high baseline core fraction.

## Why it matters

A single-organism null result cannot tell if lab versus field context is irrelevant for conservation or if the gene sets were just too small to show it.

## How to test it

Classify Fitness Browser conditions as field-like or lab-type, as done for Desulfovibrio vulgaris Hildenborough, in organisms with many genomes. Compare core fraction of field-specific versus lab-specific genes using shuffling tests and larger gene sets, and link with isolation environment of carrier genomes (AlphaEarth embeddings).

## What would support or refute it

Support: field-specific genes are more core than lab-specific genes in large-pangenome organisms. Refute: no difference even with larger gene sets, or fitness magnitude alone predicts conservation.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Tables are in the catalog; condition classification for new organisms must be done.

## Builds on

- Finding: [[findings/field_vs_lab_fitness--133f8382|No significant field-specific versus lab-specific conservation difference detected in DvH]] (Candidate novel)
- Finding: [[findings/field_vs_lab_fitness--18b97ff6|Field-stress genes are more core than baseline in DvH]] (Candidate novel)
- Finding: [[findings/field_vs_lab_fitness--6def5903|Fitness magnitude predicted conservation more than condition type in DvH]] (Candidate novel)
- Finding: [[findings/field_vs_lab_fitness--bb9be0bb|Lab-antibiotic and heavy-metal genes are least conserved in DvH]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--core-genome-enrichment-of-metal-stress-fitness-genes--a11a1fa9|Core-genome enrichment of metal-stress fitness genes: DvH low conservation versus atlas high conservation]]

## Closest published work

- [PMID 37065130](https://pubmed.ncbi.nlm.nih.gov/37065130/) Large-scale genetic characterization of the model sulfate-reducing bacterium, Desulfovibrio vulgaris Hildenborough.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 36097170](https://pubmed.ncbi.nlm.nih.gov/36097170/) A bacterial pan-genome makes gene essentiality strain-dependent and evolvable.
- [PMID 42262111](https://pubmed.ncbi.nlm.nih.gov/42262111/) Systemic trade-offs between core and accessory genomes govern stress adaptation in Rhodococcus erythropolis.

37065130 gives DvH lab fitness and 36097170 strain-dependent essentiality; neither compares field versus lab conditions with conservation.
