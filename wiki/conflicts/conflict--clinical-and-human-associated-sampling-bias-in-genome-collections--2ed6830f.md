<!-- tension-hash: 2ed6830fd0a044c4 -->
# Human-Associated Skew Versus Environmental-Isolate Skew in AlphaEarth Coverage

Two reports describe the composition of the genomes that have AlphaEarth embeddings in different ways. One reports that the AlphaEarth subset is 38% human-associated. [src: env_embedding_explorer] The other describes AlphaEarth coverage (28.4% of genomes) as skewed toward environmental isolates. [src: snipe_defense_system] A third statement from the first project says the same 28.4% coverage is biased toward genomes with valid lat/lon metadata. [src: env_embedding_explorer] The tension matters because analyses that use AlphaEarth to relate environment to genome content depend on what kind of genomes the subset contains. The source claims are given as separate statements and do not compare them. See [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]].

## Evidence Sides

**Side A: the AlphaEarth subset is heavily human-associated**

- env_embedding_explorer reports the AlphaEarth subset as 38% human-associated. [src: env_embedding_explorer]
- The denominator for the 38% is the AlphaEarth subset. No threshold is given in the tension text.
- The same project says the 28.4% coverage is biased toward genomes with valid lat/lon metadata. [src: env_embedding_explorer]

**Side B: AlphaEarth coverage is skewed toward environmental isolates**

- The SNIPE defense-system report describes AlphaEarth coverage (28.4% of genomes) as skewed toward environmental isolates. [src: snipe_defense_system]
- The denominator for the 28.4% is genomes, and it is stated as coverage. No threshold is given in the tension text.

The two figures use different bases. The 38% is a share of the AlphaEarth subset [src: env_embedding_explorer], and the 28.4% is coverage of genomes [src: snipe_defense_system]. Both are reported as stated, with no comparison and no averaging.

## Possible Reconciliations

- **Hypothesis: different reference groups.** The statements may use different comparison groups. One may describe composition within the subset, and the other may describe who is covered relative to all genomes. The tension text does not say which.
- **Hypothesis: a metadata filter drives both statements.** If coverage depends on valid lat/lon metadata, as env_embedding_explorer states, the subset could be both human-heavy and environmental-skewed under different definitions of "environmental". This is untested.
- **Hypothesis: loose wording in one report.** The SNIPE description may be a short caveat that was not checked against the composition figure. The tension text does not show this.

## Resolving Work

- **Data:** the AlphaEarth subset and the full genome set, each with isolation-source categories. **Method:** tabulate the category shares in each set under one shared category scheme. **Question:** is the subset enriched or depleted in human-associated and environmental genomes relative to all genomes?
- **Data:** the SNIPE-associated genomes with and without embeddings. **Method:** compare their category composition. **Question:** does the "environmental isolates" skew in snipe_defense_system hold for the genomes that report analyzed?
- **Data:** genomes with and without valid lat/lon metadata. **Method:** compare the human-associated share between the two groups. **Question:** does the lat/lon requirement explain the composition of the 28.4% coverage?
- **Data:** the category definitions used by each project. **Method:** map them onto a common scheme. **Question:** do "environmental" and "human-associated" mean the same thing in both reports?
