---
type: "Research direction"
description: "Do genes that look burdensome in laboratory fitness assays yet stay conserved across genomes owe their conservation to selection in natural conditions the assays missed, or to weak selection and pangenome structure?"
hypothesis: "Costly-but-conserved genes are more strongly enriched for functions tied to environmental or host habitats (stress, transport, biofilm) than costly genes that are not conserved, and are no more conserved than expected from a neutral-gene baseline once genome count per species is matched."
approach: "analysis then experiment"
readiness: "needs compute"
readiness_basis: "The catalog shows fitness, cluster and annotation tables, but the link between fitness genes and clusters and the habitat metadata coverage were not shown."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.genefitness", "kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.bakta_annotations", "kbase.ke_pangenome.ncbi_env"]
findings: ["core_gene_tradeoffs--35113c1c", "conservation_fitness_synthesis--b05bd909", "conservation_fitness_synthesis--fe95d817"]
conflicts: ["conflict--gene-fitness-importance-as-a-predictor-of-pangenome-conservation--ab3ed898"]
papers: ["29769716", "22761588", "34520557", "26508635"]
builds_on: ["findings/core_gene_tradeoffs--35113c1c", "findings/conservation_fitness_synthesis--b05bd909", "findings/conservation_fitness_synthesis--fe95d817", "conflicts/conflict--gene-fitness-importance-as-a-predictor-of-pangenome-conservation--ab3ed898"]
projects: ["conservation_fitness_synthesis", "core_gene_tradeoffs", "fitness_effects_conservation"]
topics: ["laboratory-fitness-versus-natural-selection-and-gene-conservation"]
---
# Are costly-but-conserved genes kept by selection in natural habitats absent from laboratory panels?

Do genes that look burdensome in laboratory fitness assays yet stay conserved across genomes owe their conservation to selection in natural conditions the assays missed, or to weak selection and pangenome structure?

## Hypothesis

Costly-but-conserved genes are more strongly enriched for functions tied to environmental or host habitats (stress, transport, biofilm) than costly genes that are not conserved, and are no more conserved than expected from a neutral-gene baseline once genome count per species is matched.

## Why it matters

The claim that lab-costly, conserved genes show purifying selection in nature is an inference. Testing it would show whether lab fitness can say anything about natural selection on the core genome.

## How to test it

Using Fitness Browser gene fitness and experiment tables linked to pangenome gene clusters, define costly-and-conserved, costly-and-dispensable and always-neutral sets. Compare their functional annotation (COG category, Pfam), and compare habitat metadata of carrier genomes (isolation-source attributes in the pangenome environment table). Use the fraction of genomes carrying each gene instead of a binary core call, and restrict to species with at least 20 genomes. Then, for a few chosen genes, run Fitness Browser organisms in field-like conditions.

## What would support or refute it

Support: costly-conserved genes are enriched for habitat-linked functions and their carrier fraction exceeds that of neutral genes at matched genome counts. Refute: they look like always-neutral genes in function and carrier fraction, which would point to conservation without selection.

## Data

Approach: analysis then experiment. Readiness: needs compute. The catalog shows fitness, cluster and annotation tables, but the link between fitness genes and clusters and the habitat metadata coverage were not shown.

## Builds on

- Finding: [[findings/core_gene_tradeoffs--35113c1c|Costly yet conserved genes suggest purifying selection despite metabolic cost]] (Candidate novel)
- Finding: [[findings/conservation_fitness_synthesis--b05bd909|Costly yet conserved genes suggest purifying selection in nature]] (Insufficient literature evidence)
- Finding: [[findings/conservation_fitness_synthesis--fe95d817|Even genes with no fitness effect are mostly core]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--gene-fitness-importance-as-a-predictor-of-pangenome-conservation--ab3ed898|Modest Importance Gradient or Mostly Core Regardless: Reading Fitness and Conservation]]

## Closest published work

- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 22761588](https://pubmed.ncbi.nlm.nih.gov/22761588/) Selection-driven gene loss in bacteria.
- [PMID 34520557](https://pubmed.ncbi.nlm.nih.gov/34520557/) GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy.
- [PMID 26508635](https://pubmed.ncbi.nlm.nih.gov/26508635/) The essential gene set of a photosynthetic organism.

22761588 shows costly superfluous genes can be lost and 29769716 supplies the fitness data, but neither tests whether costly conserved genes track natural habitat.
