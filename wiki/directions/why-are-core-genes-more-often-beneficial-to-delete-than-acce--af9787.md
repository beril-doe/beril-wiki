---
type: "Research direction"
description: "Is the higher rate of positive deletion effects among core genes a real burden or a detectability effect, since core genes sit in more pathways and conditions?"
hypothesis: "After matching core and accessory genes on pathway membership, annotation depth and number of conditions tested, the core excess of positive deletion effects shrinks to near zero."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Fitness and pangenome tables appear in the catalog; matching variables must be built."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.genefitness", "kescience.fitnessbrowser.seedroles", "kescience.fitnessbrowser.experiment", "kbase.ke_pangenome.gene_cluster"]
findings: ["fitness_effects_conservation--6e6a4a45", "conservation_fitness_synthesis--d4f23c67", "conservation_fitness_synthesis--0435a2a0", "core_gene_tradeoffs--fbfb5326", "core_gene_tradeoffs--fef60979"]
conflicts: ["conflict--gene-fitness-importance-as-a-predictor-of-pangenome-conservation--9ddbf07a", "conflict--condition-dependent-fitness-trade-offs-of-core-versus-accessory-genes--d53ec169"]
papers: ["29769716", "22761588", "42262111"]
builds_on: ["findings/fitness_effects_conservation--6e6a4a45", "findings/conservation_fitness_synthesis--d4f23c67", "findings/conservation_fitness_synthesis--0435a2a0", "findings/core_gene_tradeoffs--fbfb5326", "findings/core_gene_tradeoffs--fef60979", "conflicts/conflict--gene-fitness-importance-as-a-predictor-of-pangenome-conservation--9ddbf07a", "conflicts/conflict--condition-dependent-fitness-trade-offs-of-core-versus-accessory-genes--d53ec169"]
projects: ["amr_fitness_cost", "amr_pangenome_atlas", "conservation_fitness_synthesis", "core_gene_tradeoffs", "fitness_effects_conservation"]
topics: ["laboratory-fitness-versus-natural-selection-and-gene-conservation"]
---
# Why are core genes more often beneficial to delete than accessory genes?

Is the higher rate of positive deletion effects among core genes a real burden or a detectability effect, since core genes sit in more pathways and conditions?

## Hypothesis

After matching core and accessory genes on pathway membership, annotation depth and number of conditions tested, the core excess of positive deletion effects shrinks to near zero.

## Why it matters

It would show whether the streamlining expectation fails because accessory genes are cheap, or because core genes are simply measured better.

## How to test it

From Fitness Browser gene fitness, count conditions with positive fitness per gene, link genes to pangenome core status, and match core and accessory genes on SEED subsystem, annotation depth and tested-experiment count. Compare the share ever beneficial (24.4% core versus 19.9% auxiliary before matching) and the Cell Wall and RNA Metabolism category reversals after matching.

## What would support or refute it

Support: the gap disappears after matching. Refute: the core excess remains in the same direction, so core genes carry real condition-specific burden. A reversed direction would favour streamlining.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Fitness and pangenome tables appear in the catalog; matching variables must be built.

## Builds on

- Finding: [[findings/fitness_effects_conservation--6e6a4a45|Core genes are more often beneficial to delete than auxiliary genes]] (Candidate novel)
- Finding: [[findings/conservation_fitness_synthesis--d4f23c67|Core genes are more often burdens when deleted]] (Candidate novel)
- Finding: [[findings/conservation_fitness_synthesis--0435a2a0|Accessory genes are not systematically burdensome]] (Candidate novel)
- Finding: [[findings/core_gene_tradeoffs--fbfb5326|Cell Wall reverses the core-gene burden pattern]] (Candidate novel)
- Finding: [[findings/core_gene_tradeoffs--fef60979|Core RNA Metabolism genes are disproportionately burdensome in the lab]] (Candidate novel)
- Conflict: [[conflicts/conflict--gene-fitness-importance-as-a-predictor-of-pangenome-conservation--9ddbf07a|Burden, Cost and Conservation: Do Core and Accessory Genes Differ in Fitness Cost?]]
- Conflict: [[conflicts/conflict--condition-dependent-fitness-trade-offs-of-core-versus-accessory-genes--d53ec169|Core AMR Genes: Less Costly Than Other Core Genes, or an Exception to Core-Gene Burden?]]

## Closest published work

- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 22761588](https://pubmed.ncbi.nlm.nih.gov/22761588/) Selection-driven gene loss in bacteria.
- [PMID 42262111](https://pubmed.ncbi.nlm.nih.gov/42262111/) Systemic trade-offs between core and accessory genomes govern stress adaptation in Rhodococcus erythropolis.

42262111 reports core-accessory trade-offs in Rhodococcus and 22761588 gene loss under cost; neither tests detectability-matched burden across many bacteria.
