---
type: "Research direction"
description: "Metal-stress fitness genes are core-enriched in the atlas, yet the DvH pattern suggests accessory, mobile resistance. Do the two readings describe different gene classes rather than conflicting biology?"
hypothesis: "Core enrichment comes mainly from general stress genes that also matter under non-metal stresses. The smaller set of metal-specific resistance genes is more often accessory and more often linked to mobile-element domains than other metal-important genes."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows fitness tables and pangenome cluster tables, but the gene-to-cluster link and condition classification must be built; the catalog did not show that link."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.besthitkegg", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.interproscan_domains", "kbase.ke_pangenome.bakta_amr"]
findings: ["metal_fitness_atlas--7bedd365", "metal_fitness_atlas--7525aa5a"]
conflicts: ["conflict--core-versus-accessory-partitioning-of-gene-functions-and-trait-genes--2d110151"]
papers: ["12829273", "31972871", "29769716", "37065130", "27959344"]
builds_on: ["findings/metal_fitness_atlas--7bedd365", "findings/metal_fitness_atlas--7525aa5a", "conflicts/conflict--core-versus-accessory-partitioning-of-gene-functions-and-trait-genes--2d110151"]
projects: ["comprehensive_metal_ecology", "field_vs_lab_fitness", "metal_fitness_atlas"]
topics: ["pangenome-structure-and-genome-evolution"]
---
# Do metal-specific resistance genes sit in the accessory genome while general stress genes drive core enrichment?

Metal-stress fitness genes are core-enriched in the atlas, yet the DvH pattern suggests accessory, mobile resistance. Do the two readings describe different gene classes rather than conflicting biology?

## Hypothesis

Core enrichment comes mainly from general stress genes that also matter under non-metal stresses. The smaller set of metal-specific resistance genes is more often accessory and more often linked to mobile-element domains than other metal-important genes.

## Why it matters

It would show whether the two projects' opposing readings come from mixing gene classes. If so, 'metal genes are core' and 'metal resistance is accessory' could both hold for different gene sets.

## How to test it

For Fitness Browser organisms in the atlas (including Desulfovibrio vulgaris Hildenborough), link metal-important genes to pangenome clusters. Split them into metal-specific genes (defects under metals but not under non-metal stresses) and general stress genes. Compare the core fraction of each set to baseline, and compare the share of clusters carrying transposase or integrase domains or an AMR annotation. Also measure how patchily each cluster is distributed across genomes of its species. Repeat at several core thresholds, since one project found no metal KO core at the 95% threshold.

## What would support or refute it

Support: metal-specific genes are less core than general stress genes and show more mobile-element domains and patchier distribution. Refute: metal-specific genes are as core as the rest and no more mobile-linked, so the disagreement is not explained by gene class. The test measures mobility signals and patchiness. It does not show direction of transfer.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows fitness tables and pangenome cluster tables, but the gene-to-cluster link and condition classification must be built; the catalog did not show that link.

## Builds on

- Finding: [[findings/metal_fitness_atlas--7bedd365|Metal-stress fitness genes are enriched in the core genome]] (Candidate novel)
- Finding: [[findings/metal_fitness_atlas--7525aa5a|Core enrichment reverses the initial accessory-enrichment hypothesis for toxic metals]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--core-versus-accessory-partitioning-of-gene-functions-and-trait-genes--2d110151|Accessory Metal Resistance Versus Core-Enriched Metal Genes: A Tension in Core/Accessory Partitioning]]

## Closest published work

- [PMID 12829273](https://pubmed.ncbi.nlm.nih.gov/12829273/) Efflux-mediated heavy metal resistance in prokaryotes.
- [PMID 31972871](https://pubmed.ncbi.nlm.nih.gov/31972871/) Dissemination and conservation of cadmium and arsenic resistance determinants in Listeria and other Gram-positive bacteria.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 37065130](https://pubmed.ncbi.nlm.nih.gov/37065130/) Large-scale genetic characterization of the model sulfate-reducing bacterium, Desulfovibrio vulgaris Hildenborough.
- [PMID 27959344](https://pubmed.ncbi.nlm.nih.gov/27959344/) Co-occurrence of antibiotic and metal resistance genes revealed in complete genome collection.

PMIDs 12829273 and 31972871 describe efflux and resistance determinants and their spread, and 29769716 supplies the fitness approach; none splits metal-important genes into specific and general classes and compares core status and mobile-element context.
