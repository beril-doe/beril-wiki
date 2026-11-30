---
type: "Research direction"
description: "Do resistance genes with nearby mobile elements differ in lab fitness effect from those without, and does mechanism alone explain which genes are conserved?"
hypothesis: "Resistance genes with nearby mobile elements are mostly accessory and differ in knockout fitness from mobile-free, conserved ones within the same mechanism class. Mechanism predicts conservation through its mobility, not through cost."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Fitness and pangenome AMR tables appear in the catalog, but mobile-element labels for Fitness Browser genes must be computed."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kbase.ke_pangenome.bakta_amr", "kbase.ke_pangenome.pangenome", "kbase.ke_pangenome.eggnog_mapper_annotations"]
findings: ["amr_fitness_cost--0371e1c6", "amr_fitness_cost--67395444", "amr_fitness_cost--6ff13010", "amr_pangenome_atlas--b397cdb4", "amr_strain_variation--1d3c3dfa"]
conflicts: ["conflict--horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes--adf411e3", "conflict--horizontal-transfer-signatures-of-metal-resistance-genes--716ef285"]
papers: ["25861385", "20208551", "28258228", "29769716", "30068738", "23499305"]
builds_on: ["findings/amr_fitness_cost--0371e1c6", "findings/amr_fitness_cost--67395444", "findings/amr_fitness_cost--6ff13010", "findings/amr_pangenome_atlas--b397cdb4", "findings/amr_strain_variation--1d3c3dfa", "conflicts/conflict--horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes--adf411e3", "conflicts/conflict--horizontal-transfer-signatures-of-metal-resistance-genes--716ef285"]
projects: ["amr_environmental_resistome", "amr_fitness_cost", "amr_pangenome_atlas", "amr_strain_variation"]
topics: ["resistance-defense-systems-and-mobile-elements"]
---
# Are resistance genes in environmental bacteria intrinsic, and does mobile context change their cost?

Do resistance genes with nearby mobile elements differ in lab fitness effect from those without, and does mechanism alone explain which genes are conserved?

## Hypothesis

Resistance genes with nearby mobile elements are mostly accessory and differ in knockout fitness from mobile-free, conserved ones within the same mechanism class. Mechanism predicts conservation through its mobility, not through cost.

## Why it matters

Resistance knockouts were on average fitter than other knockouts, yet mechanism did not explain differences in cost. A mobility explanation would show why acquired and intrinsic resistance should be analyzed separately, and would temper the assumption that accessory status means transfer.

## How to test it

For Fitness Browser organisms linked to pangenomes, label each resistance gene as core or accessory and by mobile-element neighbors. Compare knockout fitness between mobile and non-mobile groups within each mechanism (efflux, enzymatic inactivation, metal resistance). Also compare gene presence with lineage structure to test clonal inheritance. A previous scan of 513 species with at least 20 genomes spanning at least 3 years found no trend in resistance gene count that survived correction for repeated tests; only 70% of genomes had parseable dates, so use better-dated genomes if revisiting trends.

## What would support or refute it

Support: mobile-context genes differ in knockout fitness from non-mobile ones after accounting for mechanism. Refute: mobile context predicts neither cost nor conservation beyond mechanism, favoring intrinsic or clonal explanations.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Fitness and pangenome AMR tables appear in the catalog, but mobile-element labels for Fitness Browser genes must be computed.

## Builds on

- Finding: [[findings/amr_fitness_cost--0371e1c6|Resistance mechanism does not explain AMR fitness cost differences]] (Candidate novel)
- Finding: [[findings/amr_fitness_cost--67395444|Mechanism predicts pangenome conservation of AMR genes]] (Candidate novel)
- Finding: [[findings/amr_fitness_cost--6ff13010|AMR knockouts consistently fitter than background across organisms]] (Candidate novel)
- Finding: [[findings/amr_pangenome_atlas--b397cdb4|AMR genes carry slightly less lab fitness cost than other genes]] (Candidate novel)
- Finding: [[findings/amr_strain_variation--1d3c3dfa|No significant temporal trends in AMR gene count]] (Candidate novel)
- Conflict: [[conflicts/conflict--horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes--adf411e3|Does Accessory Status Imply Transfer? Intrinsic Integration and Clonal Inheritance Versus Horizontal Acquisition of AMR Genes]]
- Conflict: [[conflicts/conflict--horizontal-transfer-signatures-of-metal-resistance-genes--716ef285|Clonal Inheritance versus Horizontal Transfer of Acquired AMR Genes]]

## Closest published work

- [PMID 25861385](https://pubmed.ncbi.nlm.nih.gov/25861385/) The fitness costs of antibiotic resistance mutations.
- [PMID 20208551](https://pubmed.ncbi.nlm.nih.gov/20208551/) Antibiotic resistance and its cost: is it possible to reverse resistance?
- [PMID 28258228](https://pubmed.ncbi.nlm.nih.gov/28258228/) Fitness costs associated with the acquisition of antibiotic resistance.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Mobile Genetic Elements Associated with Antimicrobial Resistance.
- [PMID 23499305](https://pubmed.ncbi.nlm.nih.gov/23499305/) Intrinsic antibiotic resistance: mechanisms, origins, challenges and solutions.

25861385, 20208551 and 28258228 cover fitness costs of resistance, and 23499305 covers intrinsic resistance, but none splits gene-level knockout fitness by mobile context within mechanism classes.
