<!-- tension-hash: ab65ba8f01554219 -->
# Moderate Gene Overlap Versus Below-Independence Defect Rate Across Carbon Sources in ADP1

Two analyses of Acinetobacter baylyi ADP1 growth defects across carbon sources seem to point in different directions. One reports moderate gene overlap between conditions, with a median r = 0.25 [src: adp1_deletion_phenotypes]. The other reports an "any defect" rate of 72%, below the 90% expected under independence [src: adp1_triple_essentiality]. The two readings bear on how independent the gene requirements of each carbon source are, and so on how to interpret condition-specific fitness. The tension comes from [[concepts/condition-specific-fitness-correlation-across-carbon-sources]].

## Evidence Sides

**Side A: gene overlap is moderate**

- Gene overlap looks moderate in ADP1, with a median r = 0.25 [src: adp1_deletion_phenotypes].
- This is read as weak sharing of requirements between carbon sources.

**Side B: the "any defect" rate is below independence**

- The "any defect" rate of 72% is below the 90% expected under independence [src: adp1_triple_essentiality].
- The shortfall indicates some positive correlation between conditions [src: adp1_triple_essentiality].
- Both figures are reported, so this is a difference in interpretation. The two figures do not conflict as measurements.

Neither side is preferred here. Each figure is kept with its own project's citation.

## Possible Reconciliations

- **Hypothesis: both are true at different scales.** A median r = 0.25 can still be positive correlation. Even modest positive correlation could pull the aggregated "any defect" rate below the independence expectation of 90%.
- **Hypothesis: the measures differ in what they summarise.** One summarises pairwise overlap between conditions, and the other summarises a binary flag across all conditions. They may therefore not be directly comparable.
- **Hypothesis: the framing of "moderate" is the real disagreement.** The same data may support "largely independent" or "positively correlated", depending on the reference point chosen.

## Resolving Work

- Data: the per-gene, per-condition defect calls behind both projects. Method: recompute the pairwise correlation and the "any defect" rate on one shared gene set. Question: do the two projects use the same genes and the same threshold?
- Data: the same defect calls. Method: compare the observed "any defect" rate with a permutation null that keeps each condition's defect rate fixed. Question: how far below the 90% independence expectation is the 72%, and is the gap more than chance?
- Data: the condition-by-condition correlations. Method: test whether the correlation is concentrated in a few condition pairs. Question: does a subset of conditions carry the positive correlation?
- Data: defect calls at several thresholds. Method: a sensitivity analysis. Question: does the below-independence result hold when the threshold changes?
- Data: the Fitness Browser strain FW300-N2E3. Method: repeat the overlap and "any defect" analyses. Question: does the pattern appear outside ADP1?
