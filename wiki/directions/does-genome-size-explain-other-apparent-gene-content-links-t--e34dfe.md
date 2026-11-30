---
type: "Research direction"
description: "Is genome size a general hidden driver of associations between gene-content traits and niche breadth or environment?"
hypothesis: "Most trait\u2013niche-breadth associations reverse or shrink by over half after genome-size control, except traits with specific environmental selection such as metal-type effects."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Metadata tables are in the catalog, but the trait tables and niche-breadth calculations need to be assembled."
databases: ["arkinlab.microbeatlas", "kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gtdb_metadata", "arkinlab.microbeatlas.sample_metadata", "arkinlab.microbeatlas.enriched_metadata_gee"]
findings: ["phb_granule_ecology--2bce1246", "pgp_pangenome_ecology--5c6dd1c3", "phage_defense_arsenal--023c48cb"]
conflicts: ["conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--d09d2da1"]
papers: ["14973198", "33941890", "24739623"]
builds_on: ["findings/phb_granule_ecology--2bce1246", "findings/pgp_pangenome_ecology--5c6dd1c3", "findings/phage_defense_arsenal--023c48cb", "conflicts/conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--d09d2da1"]
projects: ["microbeatlas_metal_ecology", "pgp_pangenome_ecology", "phage_defense_arsenal", "phb_granule_ecology"]
topics: ["sampling-coverage-and-statistical-confounding"]
---
# Does genome size explain other apparent gene-content links to niche breadth, as it did for PHB?

Is genome size a general hidden driver of associations between gene-content traits and niche breadth or environment?

## Hypothesis

Most trait–niche-breadth associations reverse or shrink by over half after genome-size control, except traits with specific environmental selection such as metal-type effects.

## Why it matters

It would tell which ecological links in gene content reflect selection and which reflect larger genomes occupying more habitats.

## How to test it

For GTDB species with niche breadth from environmental embeddings or MicrobeAtlas, compute partial correlations for PHB, acdS, defense systems and metal-resistance traits, controlling for genome size and genome count. Compare shrinkage between traits and stratify by genome-size quartile.

## What would support or refute it

Support: the majority of traits shrink by more than half, with a few surviving. Refute: most associations hold after control, making PHB the exception.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Metadata tables are in the catalog, but the trait tables and niche-breadth calculations need to be assembled.

## Builds on

- Finding: [[findings/phb_granule_ecology--2bce1246|Genome size, not PHB, explains the apparent niche-breadth association]] (Candidate novel)
- Finding: [[findings/pgp_pangenome_ecology--5c6dd1c3|acdS is strongly enriched in soil and rhizosphere species]] (Candidate novel)
- Finding: [[findings/phage_defense_arsenal--023c48cb|Defense–prophage association is positive in all nine major phyla]] (Candidate novel)
- Conflict: [[conflicts/conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--d09d2da1|Genome-Size Control and Niche Breadth: Does the Association Collapse or Persist?]]

## Closest published work

- [PMID 14973198](https://pubmed.ncbi.nlm.nih.gov/14973198/) Trends between gene content and genome size in prokaryotic species with larger genomes.
- [PMID 33941890](https://pubmed.ncbi.nlm.nih.gov/33941890/) Metabolic flexibility allows bacterial habitat generalists to become dominant in a frequently disturbed ecosystem.
- [PMID 24739623](https://pubmed.ncbi.nlm.nih.gov/24739623/) Implications of streamlining theory for microbial ecology.

14973198 links gene content to genome size, but no retrieved paper tests this across ecological traits.
