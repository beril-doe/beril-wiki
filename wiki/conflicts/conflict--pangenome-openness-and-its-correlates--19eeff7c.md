<!-- tension-hash: 19eeff7c75714d75 -->
# Genome-Count Controls: Strengthened Pathway Correlation, Weakened CAZyme Correlation

Two projects ask how pangenome openness relates to gene-content variables, and they report different responses to controlling for genome count. Controlling for genome count strengthens the pathway–openness correlation, which the report reads as removal of suppressing confounding [src: pathway_capability_dependency]. The CAZyme (carbohydrate-active enzyme) correlation weakens under similar controls [src: cazyme_pangenome_ecology]. This matters because the same adjustment is used to judge whether openness has real correlates, and it does not behave the same way across them. The framing comes from [[concepts/pangenome-openness-and-its-correlates]].

## Evidence Sides

**Side A: the control clarifies the pathway signal**

- Controlling for genome count strengthens the pathway–openness correlation [src: pathway_capability_dependency].
- The report reads the strengthening as removal of suppressing confounding [src: pathway_capability_dependency].

**Side B: the control weakens the CAZyme signal**

- The CAZyme correlation weakens under similar controls [src: cazyme_pangenome_ecology].
- The input states a weakening only. It does not say the correlation disappears, and it gives no size for the change.

## Possible Reconciliations

- **Hypothesis: different confounding structure.** Genome count may suppress the pathway–openness relationship but track the CAZyme relationship. This is untested here.
- **Hypothesis: different controls.** The word "similar" in the CAZyme statement leaves open that the two analyses did not apply the same control. If so, the directions are not directly comparable.
- **Hypothesis: lineage dependence.** The pathway and CAZyme correlations may differ in how they vary across lineages, and lineage composition might explain the different responses to the control. This is untested here.

## Resolving Work

- Rerun the pathway and CAZyme analyses on the same species set with an identical genome-count control. Method: partial Spearman correlation. Question: do the directions still differ?
- Report the CAZyme correlation before and after the control, with the same denominator as the pathway analysis. Question: how large is the weakening?
- Stratify both correlations by phylogenetic group. Method: per-group partial correlation. Question: does the CAZyme weakening follow lineage?
- Test whether genome count acts as a suppressor or a proxy. Data: genome count and openness for each project's species. Method: compare partial correlations with and without each term. Question: does adjustment remove confounding or real signal?
- Vary the genome-count adjustment in the pathway analysis. Method: sensitivity analysis. Question: does the reading of suppressing confounding hold?
