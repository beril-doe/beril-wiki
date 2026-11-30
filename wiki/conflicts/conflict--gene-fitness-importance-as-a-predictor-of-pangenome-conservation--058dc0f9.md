<!-- tension-hash: 058dc0f9cb532dfe -->
# Breadth, Magnitude and Ecological Context in Fitness-Based Prediction of Pangenome Conservation

Two project reports bear on how properties of gene fitness relate to pangenome conservation, but they pose different questions. One is framed as breadth versus magnitude. The other is framed as context versus magnitude. The reports also draw on different organism sets. The tension is that, read together, they could seem to rank "magnitude" differently: below breadth in one framing, above ecological context in the other. It matters because the concept page [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation]] needs to say which fitness property to use when predicting conservation, and these claims do not directly answer that together.

## Evidence Sides

**Breadth predicts conservation better than magnitude**

The pathway report cites the fitness_effects_conservation report as finding that breadth predicts conservation better than magnitude. The question here is breadth versus magnitude. The pathway report itself is a separate pathway-level analysis, and its Active Dependency versus Latent Capability comparison is not the basis for this cited finding. [src: pathway_capability_dependency, field_vs_lab_fitness]

**Magnitude matters more than ecological context**

The DvH report (Desulfovibrio vulgaris Hildenborough, a single organism) finds that magnitude matters more than ecological context. The question here is context versus magnitude. [src: pathway_capability_dependency, field_vs_lab_fitness]

The tension text states that these address different questions in different organism sets. Neither side is preferred here, and no result from one is carried over to the other.

## Possible Reconciliations

- **Hypothesis: different comparisons, no conflict.** Breadth versus magnitude and context versus magnitude may be separate contrasts. Magnitude could outrank context while breadth outranks magnitude, because the two comparisons do not share the same pair of properties.
- **Hypothesis: organism-set dependence.** The breadth result and the DvH result come from different organism sets. Any difference in the role of magnitude may reflect those sets and not the properties themselves.
- **Hypothesis: breadth and context are related.** Breadth across conditions may partly capture ecological context. If so, the two framings would measure overlapping things. This is not shown by either report.

## Resolving Work

- **Data:** the fitness data behind the breadth-versus-magnitude finding, plus the DvH fitness data. **Method:** compute breadth, magnitude and ecological-context measures for the same genes, then compare their predictive power for conservation. **Question:** does the ranking of magnitude change when all three properties are in one model?
- **Data:** the DvH experiments with their condition classes. **Method:** repeat the breadth-versus-magnitude comparison within DvH. **Question:** does breadth outperform magnitude in the organism where magnitude beat context?
- **Data:** the organism set used for the breadth finding. **Method:** repeat the context-versus-magnitude comparison in those organisms. **Question:** does magnitude still outrank ecological context there?
- **Data:** breadth and context labels for the same genes. **Method:** measure their overlap and test whether one adds predictive value beyond the other. **Question:** are breadth and context separable properties?
- **Data:** results per organism from both analyses. **Method:** compare organism by organism, with no pooling. **Question:** does the apparent difference follow the organism sets?
