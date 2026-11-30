---
type: "Research direction"
description: "Essential-metal tolerance genes show a larger core-fraction shift than toxic-metal genes, and bioleaching genera are not enriched as a group. Does the essential-metal shift reflect housekeeping homeostasis roles rather than metal-specific adaptation?"
hypothesis: "The larger core shift for essential metals comes from genes that are also important under non-metal conditions. After removing them, essential and toxic metals show similar core shifts."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Fitness and pangenome tables appear in the catalog; the per-metal, per-stratum recalculation needs the gene-to-cluster mapping to be built."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.organism", "kbase.ke_pangenome.gene_cluster"]
findings: ["metal_fitness_atlas--9bd179d0", "metal_fitness_atlas--7bedd365", "metal_fitness_atlas--b6961196"]
conflicts: []
papers: ["12829273", "29769716", "30523276", "37065130"]
builds_on: ["findings/metal_fitness_atlas--9bd179d0", "findings/metal_fitness_atlas--7bedd365", "findings/metal_fitness_atlas--b6961196"]
projects: ["metal_fitness_atlas"]
topics: ["pangenome-structure-and-genome-evolution"]
---
# Why do essential-metal tolerance genes shift toward the core genome more than toxic-metal genes?

Essential-metal tolerance genes show a larger core-fraction shift than toxic-metal genes, and bioleaching genera are not enriched as a group. Does the essential-metal shift reflect housekeeping homeostasis roles rather than metal-specific adaptation?

## Hypothesis

The larger core shift for essential metals comes from genes that are also important under non-metal conditions. After removing them, essential and toxic metals show similar core shifts.

## Why it matters

It would show whether the contrast reflects a distinct essential-metal mechanism or the general overlap of metal handling with core cellular functions. That would also clarify how to read the bioleaching null.

## How to test it

For the atlas organisms, compute each metal's core-fraction shift separately for metal-important genes with and without defects in non-metal experiments. Compare essential metals (Fe, Mo, W, Se, Mn) with toxic metals in each stratum. Restrict to metals tested in many organisms, and repeat leaving out the Desulfovibrio vulgaris and Pseudomonas RCH2 organisms, since rare metals were tested in only 1-2 organisms.

## What would support or refute it

Support: the gap shrinks or vanishes in the non-overlapping stratum. Refute: the gap persists there at a similar size, pointing to metal-specific core genes. Uneven metal coverage may leave too few organisms per metal to decide, and the result would then be inconclusive.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Fitness and pangenome tables appear in the catalog; the per-metal, per-stratum recalculation needs the gene-to-cluster mapping to be built.

## Builds on

- Finding: [[findings/metal_fitness_atlas--9bd179d0|Essential-metal tolerance genes are more core-enriched than toxic-metal genes]] (Candidate novel)
- Finding: [[findings/metal_fitness_atlas--7bedd365|Metal-stress fitness genes are enriched in the core genome]] (Candidate novel)
- Finding: [[findings/metal_fitness_atlas--b6961196|Bioleaching genera are not enriched for metal-tolerance signature]] (Candidate novel)

## Closest published work

- [PMID 12829273](https://pubmed.ncbi.nlm.nih.gov/12829273/) Efflux-mediated heavy metal resistance in prokaryotes.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 30523276](https://pubmed.ncbi.nlm.nih.gov/30523276/) The selective pressures on the microbial community in a metal-contaminated aquifer.
- [PMID 37065130](https://pubmed.ncbi.nlm.nih.gov/37065130/) Large-scale genetic characterization of the model sulfate-reducing bacterium, Desulfovibrio vulgaris Hildenborough.

PMIDs 12829273 and 30523276 cover metal efflux and selective pressures in a contaminated aquifer, and 29769716 supplies fitness data methods; none compares core shifts between essential and toxic metals.
