<!-- tension-hash: b65a3917ecff02b9 -->
# Phylogeny-Only Phenotype Signal Versus Adaptation Signal Beyond Phylogeny in Metal Tolerance Scores

Two BacDive-based reports disagree about how much of the metal tolerance signal is explained by phylogeny. The phenotype report says the phenotype signal is entirely phylogenetic. [src: bacdive_phenotype_metal_tolerance] The validation report says the metal tolerance score carries adaptation signal beyond phylogeny in two phyla. [src: bacdive_metal_validation] The two reports test different things: one tests phenotypes, the other tests the score. The distinction matters for deciding whether classical phenotypes or the score can serve as a metal tolerance predictor once taxonomy is accounted for. See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].

## Evidence Sides

**Phenotype report: the signal is entirely phylogenetic**

- Classical phenotypes (Gram stain, urease, catalase, oxygen tolerance) do correlate with metal tolerance scores in BacDive. Once taxonomy is in the model, they add nothing. [src: bacdive_phenotype_metal_tolerance]
- Within classes, the catalase association reverses sign, which is a Simpson's paradox. [src: bacdive_phenotype_metal_tolerance]
- The urease association disappears or is zero within other classes. [src: bacdive_phenotype_metal_tolerance]
- Gram stain cannot be tested within classes. [src: bacdive_phenotype_metal_tolerance]

**Validation report: the score carries adaptation signal beyond phylogeny in two phyla**

- The metal tolerance score carries adaptation signal beyond phylogeny in two phyla. [src: bacdive_metal_validation]
- This report tests the score, not phenotypes. [src: bacdive_metal_validation]
- Its within-phylum deltas are nonsignificant. [src: bacdive_metal_validation] This is a null result and stays one, so the beyond-phylogeny claim is weak on its own terms.

## Possible Reconciliations

- **Hypothesis: different objects.** Phenotypes may be pure proxies for lineage, while the genome-based score captures something phenotypes lack. The phenotype report's result would then say nothing about the score. Both reports would hold.
- **Hypothesis: limited power within phyla.** The nonsignificant within-phylum deltas may reflect too little data to detect an effect. The adaptation signal would then be real but unconfirmed.
- **Hypothesis: the beyond-phylogeny claim is not supported.** If the nonsignificant deltas are taken at face value, the score may also be phylogenetically confounded, as the phenotypes are. This would bring the two reports into agreement.

None of these is established by the current evidence.

## Resolving Work

- Data: BacDive species with both phenotype features and metal tolerance scores. Method: fit the same taxonomy-aware model to the score and to each phenotype. Question: does the score retain signal that phenotypes lose?
- Data: the within-phylum deltas in the two phyla. Method: a power analysis or an increase in sample size. Question: are the nonsignificant deltas null or underpowered?
- Data: the classes where catalase reverses sign. Method: a stratified analysis of the score within those classes. Question: does the score show the same Simpson's paradox?
- Data: isolation environment labels alongside phenotype features. Method: a joint model with taxonomy as a covariate. Question: does environment explain score variation that phenotypes cannot?
