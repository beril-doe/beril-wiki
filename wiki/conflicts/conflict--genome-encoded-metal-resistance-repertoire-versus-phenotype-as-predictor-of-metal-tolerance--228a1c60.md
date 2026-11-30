<!-- tension-hash: 228a1c60ad65a9bb -->
# Gene presence as predictor of metal tolerance: BacDive scores versus metal fitness

This tension concerns whether the genome-encoded metal resistance repertoire, meaning which resistance genes a genome carries, predicts metal tolerance. One line of evidence says gene presence predicts BacDive tolerance scores. Another says the repertoire failed validation against metal fitness. It matters because a repertoire-based score is only useful if it tracks what organisms do under metal stress. The question is framed in [[concepts/genome-encoded-metal-resistance-repertoire-versus-phenotype-as-predictor-of-metal-tolerance]].

## Evidence Sides

**Side A: gene presence predicts tolerance scores**

- Gene presence predicts BacDive tolerance scores. [src: discoveries]
- The TENSION text gives no figures, threshold or denominator for this claim, so none are stated here.

**Side B: the repertoire failed against metal fitness**

- In the Metal Fitness Atlas report, repertoire prediction failed validation against metal fitness. [src: metal_fitness_atlas]
- That report says a regulatory or expression-based model is needed. [src: metal_fitness_atlas]
- It compares this to Rosconi et al. (2022), who found that essentiality is context-dependent. [src: metal_fitness_atlas]

The two sides use different targets. Side A predicts BacDive tolerance scores. Side B validates against metal fitness. The TENSION text gives no figures for either side.

## Possible Reconciliations

- **Hypothesis: the targets differ.** Tolerance scores and measured metal fitness may capture different things, so gene presence could predict one and not the other without a real conflict.
- **Hypothesis: regulation or expression carries the missing signal.** If the Metal Fitness Atlas report is right that a regulatory or expression-based model is needed, gene presence could work for scores but fail for fitness.
- **Hypothesis: context-dependence limits the repertoire.** Following Rosconi et al. (2022), the repertoire's predictive power may vary with condition.

## Resolving Work

- Score the same organisms with both targets. Use BacDive tolerance scores and metal fitness data, and compare the repertoire's predictive power on each. This asks whether the disagreement comes from the target or from the organisms.
- Re-run the repertoire validation against metal fitness with the same modelling design used for the BacDive scores. This asks whether the failure depends on the modelling design.
- Build a regulatory or expression-based model, as the Metal Fitness Atlas report proposes, and test whether it beats the repertoire on metal fitness. This asks whether context-dependence explains the failure.
- Compare gene-presence predictions against direct tolerance measurements. This asks whether the BacDive result holds outside tolerance scores.
- Test the repertoire across several conditions. This asks whether predictive performance changes with context, as the context-dependent essentiality reported by Rosconi et al. (2022) suggests.
