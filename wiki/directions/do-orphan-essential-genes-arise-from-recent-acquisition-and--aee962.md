---
type: "Research direction"
description: "Are orphan essential genes with no detectable orthologs recently acquired, and does process-level scoring support the module-based predictions for them?"
hypothesis: "Orphan essential genes are enriched for mobile-element proximity and narrow taxonomic distribution relative to universally essential families. Module predictions for them are supported when scored at the process level, not at the KO level."
approach: "analysis then experiment"
readiness: "needs compute"
readiness_basis: "Gene and pangenome tables appear in the catalog. The essential-gene calls and module predictions are not shown there, so they must be rebuilt."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.seedannotation", "kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.eggnog_mapper_annotations"]
findings: ["essential_genome--ea3a8689", "essential_genome--9aedbc94", "essential_genome--28731145"]
conflicts: ["conflict--function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer--4236116d"]
papers: ["36097170", "20949199", "27013737", "29769716", "26508635"]
builds_on: ["findings/essential_genome--ea3a8689", "findings/essential_genome--9aedbc94", "findings/essential_genome--28731145", "conflicts/conflict--function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer--4236116d"]
projects: ["essential_genome", "fitness_modules", "functional_dark_matter"]
topics: ["functional-dark-matter-and-annotation-resolution"]
---
# Do orphan essential genes arise from recent acquisition, and can modules predict their function?

Are orphan essential genes with no detectable orthologs recently acquired, and does process-level scoring support the module-based predictions for them?

## Hypothesis

Orphan essential genes are enriched for mobile-element proximity and narrow taxonomic distribution relative to universally essential families. Module predictions for them are supported when scored at the process level, not at the KO level.

## Why it matters

It would show whether orthology transfer is bound to miss a class of essential genes, and whether module methods help for them.

## How to test it

Define orphan and universal essential genes in Fitness Browser organisms, then compare pangenome class, GC deviation and cluster breadth. For genes with module predictions, score against a process-level reference such as pathway membership and compare with KO-level scoring. Optionally test selected predictions by CRISPRi knockdown.

## What would support or refute it

Support: orphans are more accessory and narrower than universal essentials, and process-level scoring supports the predictions. Refute: orphans match universal essentials in breadth, or process-level scoring is no better than chance.

## Data

Approach: analysis then experiment. Readiness: needs compute. Gene and pangenome tables appear in the catalog. The essential-gene calls and module predictions are not shown there, so they must be rebuilt.

## Builds on

- Finding: [[findings/essential_genome--ea3a8689|Orphan essential genes are the most uncharacterized category]] (Insufficient literature evidence)
- Finding: [[findings/essential_genome--9aedbc94|A small fraction of ortholog families is universally essential across bacteria]] (Insufficient literature evidence)
- Finding: [[findings/essential_genome--28731145|Clade size does not predict essentiality rate]] (Candidate novel)
- Conflict: [[conflicts/conflict--function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer--4236116d|Module methods: low KO-level scores versus added predictions for essential and dark genes]]

## Closest published work

- [PMID 36097170](https://pubmed.ncbi.nlm.nih.gov/36097170/) A bacterial pan-genome makes gene essentiality strain-dependent and evolvable.
- [PMID 20949199](https://pubmed.ncbi.nlm.nih.gov/20949199/) Predicting conserved essential genes in bacteria: in silico identification of putative drug targets.
- [PMID 27013737](https://pubmed.ncbi.nlm.nih.gov/27013737/) Design and synthesis of a minimal bacterial genome.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 26508635](https://pubmed.ncbi.nlm.nih.gov/26508635/) The essential gene set of a photosynthetic organism.

PMID 36097170 and 27013737 address essential genes and unknown-function genes, but not the origin of orphan essentials or how module predictions score at the process level.
