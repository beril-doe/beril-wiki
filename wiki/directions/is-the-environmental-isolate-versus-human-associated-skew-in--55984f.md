---
type: "Research direction"
description: "Which isolation sources are over- or under-represented among genomes with AlphaEarth embeddings, and does this change environment\u2013gene content results?"
hypothesis: "Embedding coverage is skewed toward genomes with valid coordinates within each source class, and reweighting to the full genome set shifts the weak environmental-versus-human gene-content difference."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Metadata is in the catalog, but the embedding table was not shown, so coverage sets must be assembled."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.ncbi_env", "kbase.ke_pangenome.gtdb_metadata"]
findings: ["env_embedding_explorer--43490c25", "ecotype_env_reanalysis--1601510d"]
conflicts: ["conflict--clinical-and-human-associated-sampling-bias-in-genome-collections--2ed6830f", "conflict--clinical-sampling-bias-in-environment-embedding-analyses--82ca4aa7"]
papers: ["37022232", "28460092", "38376357"]
builds_on: ["findings/env_embedding_explorer--43490c25", "findings/ecotype_env_reanalysis--1601510d", "conflicts/conflict--clinical-and-human-associated-sampling-bias-in-genome-collections--2ed6830f", "conflicts/conflict--clinical-sampling-bias-in-environment-embedding-analyses--82ca4aa7"]
projects: ["ecotype_env_reanalysis", "env_embedding_explorer", "snipe_defense_system"]
topics: ["sampling-coverage-and-statistical-confounding"]
---
# Is the environmental-isolate versus human-associated skew in AlphaEarth coverage real, and does it hide ecotype signal?

Which isolation sources are over- or under-represented among genomes with AlphaEarth embeddings, and does this change environment–gene content results?

## Hypothesis

Embedding coverage is skewed toward genomes with valid coordinates within each source class, and reweighting to the full genome set shifts the weak environmental-versus-human gene-content difference.

## Why it matters

Two projects describe the skew in opposite directions. Settling it shows whether the weak ecotype signal is a data property.

## How to test it

Compare isolation-source composition and species composition of genomes with and without embeddings using NCBI environment metadata and pangenome tables. Reweight the environmental versus human-associated partial correlation comparison to the full genome distribution and recheck.

## What would support or refute it

Support: coverage differs across source classes, and reweighting changes the median difference noticeably. Refute: composition matches and results are unchanged.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Metadata is in the catalog, but the embedding table was not shown, so coverage sets must be assembled.

## Builds on

- Finding: [[findings/env_embedding_explorer--43490c25|Human-associated genomes show a flatter embedding distance gradient]] (Candidate novel)
- Finding: [[findings/ecotype_env_reanalysis--1601510d|Environmental species show no stronger environment–gene content correlation than human-associated species]] (Candidate novel)
- Conflict: [[conflicts/conflict--clinical-and-human-associated-sampling-bias-in-genome-collections--2ed6830f|Human-Associated Skew Versus Environmental-Isolate Skew in AlphaEarth Coverage]]
- Conflict: [[conflicts/conflict--clinical-sampling-bias-in-environment-embedding-analyses--82ca4aa7|Clinical Sampling Bias and the Weak Ecotype Signal: Hypothesized Confound or Not?]]

## Closest published work

- [PMID 37022232](https://pubmed.ncbi.nlm.nih.gov/37022232/) Quantifying Shared and Unique Gene Content across 17 Microbial Ecosystems.
- [PMID 28460092](https://pubmed.ncbi.nlm.nih.gov/28460092/) Comparative Genomics of Host-Symbiont and Free-Living Oceanobacillus Species.
- [PMID 38376357](https://pubmed.ncbi.nlm.nih.gov/38376357/) (Pan)genomic analysis of two Rhodococcus isolates and their role in phenolic compound degradation.

37022232 compares gene content across ecosystems, but not how embedding coverage biases such comparisons.
