<!-- tension-hash: 90ebef4948117d3d -->
# Species-Level Environment Labels Versus Genome-Level Classification in Metabolic Ecotype Conclusions

The disagreement concerns how environment should be assigned when asking whether within-species metabolic ecotypes track environment, a topic covered in [[concepts/within-species-metabolic-ecotypes-from-pathway-variation]]. Majority-vote species-level environment labels collapse within-species variation, so a "clinical" species may include environmental strains. Genome-level classification could change the ecotype conclusion. The two projects treat the label problem differently: one accepts the species-level label and tests its robustness with a sensitivity analysis, while the other was framed as a test of whether genome-level classification changes the result. It matters because the ecotype–environment link is already described as mixed, so the way environment is labelled may shape which conclusion looks right.

## Evidence Sides

**Species-level majority-vote labels, mitigated by sensitivity analysis (amr_environmental_resistome)**

- Majority-vote species-level environment labels collapse within-species variation, so a "clinical" species may include environmental strains. [src: amr_environmental_resistome]
- A sensitivity analysis at 60-90% thresholds mitigates this. The text states this as a mitigation, not as elimination of the problem. [src: amr_environmental_resistome]

**Genome-level classification as a test of the ecotype conclusion (ecotype_env_reanalysis)**

- The ecotype_env_reanalysis project was framed as the first test of whether genome-level environment classification, rather than species-level manual assignment, changes the ecotype conclusion. [src: ecotype_env_reanalysis]
- The TENSION text gives this framing only. It reports no direction, denominator or threshold for the outcome. [src: ecotype_env_reanalysis]

## Possible Reconciliations

- **Hypothesis: the threshold sensitivity range is sufficient.** If results hold across the 60-90% thresholds, species-level labels may be an adequate proxy, and genome-level classification would leave the ecotype conclusion unchanged. The TENSION text does not show this.
- **Hypothesis: label granularity matters only for mixed species.** Genome-level classification may change conclusions mainly where a species contains both clinical and environmental strains, and species-level labels may suffice elsewhere.
- **Hypothesis: the two projects answer different questions.** One concerns label robustness and the other the ecotype conclusion, so they may not conflict directly.

None of these is established, and none prefers one side.

## Resolving Work

- **Data:** the same species set labelled both by species-level majority vote and by genome-level environment. **Method:** compare the ecotype–environment association under each labelling. **Question:** does the ecotype conclusion change when labels move from species level to genome level?
- **Data:** species labelled at the 60-90% majority-vote thresholds. **Method:** repeat the ecotype analysis at each threshold. **Question:** which species change label, and does the ecotype result change with them?
- **Data:** species with both clinical and environmental strains. **Method:** stratify by within-species label mixture. **Question:** is any difference concentrated in mixed species?
- **Data:** genome counts per species and phylogenetic placement. **Method:** repeat the genome-count-adjusted partial correlations with phylogeny as a covariate. **Question:** do sampling bias and intra-species phylogeny account for the environment signal under either labelling?
