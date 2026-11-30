<!-- tension-hash: 82ca4aa729fcee01 -->
# Clinical Sampling Bias and the Weak Ecotype Signal: Hypothesized Confound or Not?

Two projects disagree about whether clinical sampling bias helps explain the weak ecotype signal in analyses that use environment embeddings. env_embedding_explorer hypothesized that clinical bias partly explains the weak signal. [src: env_embedding_explorer] The reanalysis found no such effect and concluded the bias does not confound the relationship. [src: ecotype_env_reanalysis] This matters because it decides whether the weak environment–gene content signal should be read as a property of the data or as an artifact of who sampled which genomes. The background concept is [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].

## Evidence Sides

**Side A: clinical bias partly explains the weak signal (hypothesis)**

- env_embedding_explorer put forward the hypothesis that clinical bias partly explains the weak ecotype signal. [src: env_embedding_explorer]
- This is stated as a hypothesis, not as a measured result. The TENSION text gives no figure for this side.

**Side B: clinical bias does not confound the relationship (null result)**

- The reanalysis tested the hypothesis and found no such effect. [src: ecotype_env_reanalysis]
- It concluded that the bias does not confound the relationship. [src: ecotype_env_reanalysis]
- The finding is a null result: the effect was not found. It is not a demonstration that the bias is absent from the data. The concept context says the bias is real but does not confound the ecotype result. [src: ecotype_env_reanalysis]

## Possible Reconciliations

- **Hypothesis: the two projects tested different things.** The first project's claim may concern a partial contribution to the weak signal, while the reanalysis tested confounding of the relationship. A test for confounding could miss a partial contribution.
- **Hypothesis: the reanalysis lacked the power to detect a small effect.** A null result is compatible with a small effect that went undetected. This would leave the first hypothesis alive in weakened form.
- **Hypothesis: the weak signal has a different cause.** If clinical bias is real but not the cause, other factors would have to account for the weakness. No source in this record identifies them.

## Resolving Work

- **Data:** the genomes behind both analyses. **Method:** compare the sample sets and the definitions of clinical or human-associated used by each project. **Question:** did the two projects classify and filter genomes the same way?
- **Data:** the reanalysis results. **Method:** a power analysis or equivalence test on the null result. **Question:** what size of clinical-bias effect could the reanalysis have detected?
- **Data:** the embeddings and gene content for the same species. **Method:** rerun the ecotype analysis with clinical genomes down-weighted or removed. **Question:** does the weak signal change in either direction?
- **Data:** the species-level results. **Method:** examine heterogeneity across species. **Question:** does the bias matter in some species but not in others, so that a pooled null result hides it?

See also [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].
