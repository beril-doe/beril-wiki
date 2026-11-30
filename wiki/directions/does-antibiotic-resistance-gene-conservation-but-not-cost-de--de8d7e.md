---
type: "Research direction"
description: "Why does resistance mechanism predict whether an AMR gene is core, yet not its knockout fitness?"
hypothesis: "Mechanism sorts AMR genes by conservation because efflux genes serve general physiology in core genomes while enzymatic genes are acquired, and both carry similar lab cost because the lab has no antibiotic; adding antibiotic conditions will separate them."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "AMR annotation and fitness tables are in the catalog; the gene-to-cluster link must be rebuilt."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.genefitness", "kescience.fitnessbrowser.experiment", "kbase.ke_pangenome.bakta_amr", "kbase.ke_pangenome.gene_cluster"]
findings: ["amr_fitness_cost--0371e1c6", "amr_fitness_cost--67395444", "amr_fitness_cost--7ffc7d6b", "amr_fitness_cost--95a8021f"]
conflicts: []
papers: ["26203082", "25861385", "20208551", "29769716"]
builds_on: ["findings/amr_fitness_cost--0371e1c6", "findings/amr_fitness_cost--67395444", "findings/amr_fitness_cost--7ffc7d6b", "findings/amr_fitness_cost--95a8021f"]
projects: ["amr_fitness_cost"]
topics: ["laboratory-fitness-versus-natural-selection-and-gene-conservation"]
---
# Does antibiotic resistance gene conservation, but not cost, depend on resistance mechanism?

Why does resistance mechanism predict whether an AMR gene is core, yet not its knockout fitness?

## Hypothesis

Mechanism sorts AMR genes by conservation because efflux genes serve general physiology in core genomes while enzymatic genes are acquired, and both carry similar lab cost because the lab has no antibiotic; adding antibiotic conditions will separate them.

## Why it matters

It would separate two forces on resistance genes, cost and maintenance, and indicate when lab cost is a poor guide to persistence.

## How to test it

Link AMR genes to Fitness Browser knockouts and pangenome clusters (bakta AMR table). Compare fitness of efflux, enzymatic, and metal-resistance genes in experiments with and without the relevant antibiotic, and test if a mechanism-by-condition interaction explains conservation beyond core status. Use organisms with at least 20 genomes to limit the core-threshold imprecision.

## What would support or refute it

Support: mechanisms diverge in antibiotic experiments, with efflux flipping more than enzymatic genes. Refute: no mechanism difference under antibiotics, leaving conservation unexplained by fitness.

## Data

Approach: lakehouse analysis. Readiness: needs compute. AMR annotation and fitness tables are in the catalog; the gene-to-cluster link must be rebuilt.

## Builds on

- Finding: [[findings/amr_fitness_cost--0371e1c6|Resistance mechanism does not explain AMR fitness cost differences]] (Candidate novel)
- Finding: [[findings/amr_fitness_cost--67395444|Mechanism predicts pangenome conservation of AMR genes]] (Candidate novel)
- Finding: [[findings/amr_fitness_cost--7ffc7d6b|Efflux genes flip more strongly under antibiotics than enzymatic genes]] (Candidate novel)
- Finding: [[findings/amr_fitness_cost--95a8021f|Core and accessory AMR genes have identical fitness distributions]] (Candidate novel)

## Closest published work

- [PMID 26203082](https://pubmed.ncbi.nlm.nih.gov/26203082/) Fitness cost of antibiotic susceptibility during bacterial infection.
- [PMID 25861385](https://pubmed.ncbi.nlm.nih.gov/25861385/) The fitness costs of antibiotic resistance mutations.
- [PMID 20208551](https://pubmed.ncbi.nlm.nih.gov/20208551/) Antibiotic resistance and its cost: is it possible to reverse resistance?
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.

26203082 shows resistance genes give in vivo fitness advantage; the reviews 20208551 and 25861385 cover cost, but none compares mechanism classes for cost versus conservation.
