<!-- tension-hash: 19f68284efef167f -->
# Ecotype Divergence as Real Stratification Signal Versus Weak Cross-Method and Replication Support

The disagreement concerns the ecotype framework in the IBD phage-targeting work, covered by [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]]. One reading holds that the divergence between ecotypes is real, with a permutation p = 0.000, and usable for stratification. [src: discoveries] The other reading rests on an adversarial review that found 48.9 % cross-method agreement and no external replication [src: discoveries], and on a bootstrap ARI of 0.16 that missed its > 0.30 criterion. [src: ibd_phage_targeting] It matters because stratifying targets by ecotype is only worthwhile if the ecotypes are stable across methods and cohorts. Nearly all the evidence comes from one project, so the two readings are not independent tests.

## Evidence Sides

**Divergence is real and usable for stratification**

- The report holds that the ecotype divergence is real, with permutation p = 0.000. [src: discoveries]
- The same report holds that the framework is usable for stratification. [src: discoveries]

**Stability is not established**

- The adversarial review found 48.9 % cross-method agreement. [src: discoveries]
- The same review found no external replication. [src: discoveries]
- NB04d's bootstrap ARI of 0.16 missed its > 0.30 criterion. [src: ibd_phage_targeting]

The permutation result and the stability results measure different things. The tension text does not say how they relate, so neither is treated as outweighing the other.

## Possible Reconciliations

- **Hypothesis: different questions.** The permutation test may show that target sets differ between ecotypes. The agreement and ARI figures may show that ecotype assignment itself is unstable. Both could then hold at once.
- **Hypothesis: method dependence.** The 48.9 % cross-method agreement may mean the ecotypes depend on the clustering method. Divergence under one method would then not carry over to others.
- **Hypothesis: threshold choice.** The > 0.30 ARI criterion may be stricter than stratification needs. This is untested, and the criterion was missed as stated.

## Resolving Work

- **Data:** an independent cohort with both ecotype assignments and diagnosis labels. **Method:** apply the ecotype assignment without refitting. **Question:** does the divergence replicate externally, given that no external replication exists so far?
- **Data:** the existing samples, assigned by each clustering method. **Method:** a cross-method comparison that reports where the agreement fails. **Question:** is the disagreement concentrated in particular ecotypes or samples?
- **Data:** the NB04d bootstrap resamples. **Method:** repeat the ARI with the permutation test run on the same assignments. **Question:** does divergence survive in the resamples where assignments are least stable?
- **Data:** stratified target lists from each method. **Method:** compare the lists directly. **Question:** does the choice of method change which targets are chosen?
