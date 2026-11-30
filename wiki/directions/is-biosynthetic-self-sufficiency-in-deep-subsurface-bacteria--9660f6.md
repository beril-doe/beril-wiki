---
type: "Research direction"
description: "Do uncultivated deep-subsurface lineages show higher amino acid pathway completeness than soil relatives, even though cultured clay isolates do not?"
hypothesis: "Pathway completeness in uncultivated deep-subsurface genomes exceeds that of soil congeners, and the cultured clay cohort misses it because of cultivation bias and a ceiling in the completeness metric."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Pathway scores and genome quality fields appear in the catalog; whether subsurface MAGs are present was not shown."
databases: ["kbase.ke_pangenome", "kescience.mgnify"]
tables: ["kbase.ke_pangenome.gapmind_pathways", "kbase.ke_pangenome.gtdb_metadata", "kescience.mgnify.genome", "kescience.mgnify.species"]
findings: []
conflicts: ["conflict--biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation--c7886090"]
papers: ["24910088", "40568968"]
builds_on: ["conflicts/conflict--biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation--c7886090"]
projects: ["bacillota_b_subsurface_accessory", "clay_confined_subsurface"]
topics: ["metabolic-traits-auxotrophy-and-community-dependence"]
---
# Is biosynthetic self-sufficiency in deep-subsurface bacteria hidden by cultivation bias rather than absent?

Do uncultivated deep-subsurface lineages show higher amino acid pathway completeness than soil relatives, even though cultured clay isolates do not?

## Hypothesis

Pathway completeness in uncultivated deep-subsurface genomes exceeds that of soil congeners, and the cultured clay cohort misses it because of cultivation bias and a ceiling in the completeness metric.

## Why it matters

It would settle whether self-sufficiency is a real subsurface adaptation, which the gene-content expansion supports and the direct completeness measure does not.

## How to test it

Compare GapMind amino acid pathway completeness between subsurface and soil genomes within the same phylum, such as Bacillota_B, using matched genome quality from the pangenome and MGnify genomes. Use a continuous score and a power analysis to check that the metric can detect a difference.

## What would support or refute it

Support: uncultivated subsurface genomes show higher completeness at matched quality. Refute: completeness is equal or lower even with a sensitive score, which leaves the expanded gene content to other functions.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Pathway scores and genome quality fields appear in the catalog; whether subsurface MAGs are present was not shown.

## Builds on

- Conflict: [[conflicts/conflict--biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation--c7886090|Expanded Gene Content Versus Biosynthetic Completeness in Deep-Subsurface Bacteria]]

## Closest published work

- [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/) Less is more: selective advantages can explain the prevalent loss of biosynthetic genes in bacteria.
- [PMID 40568968](https://pubmed.ncbi.nlm.nih.gov/40568968/) Microbial cross-feeding stabilized by segregation of a dependent mutant from its independent ancestor.

Paper 24910088 explains biosynthetic gene loss as advantageous; it does not test the opposite expectation in subsurface lineages.
