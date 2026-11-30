<!-- tension-hash: 2752a5a14ea239ad -->
# Housekeeping versus adaptive gene categories: a modest contrast or a sharp divide?

The concept page [[concepts/paralog-expansion-and-gene-copy-number-constraint]] asks whether housekeeping gene categories stay near single-copy while adaptive categories expand into paralogs. Two projects bear on this and frame housekeeping differently. The ecotype analysis finds that housekeeping categories also differentiate in most species, so its significance-rate contrast is modest at 1.16x. [src: ecotype_functional_differentiation] The copy-number analysis defines housekeeping as a strict {F, H} set covering ~5% of species-level rows. [src: gene_copy_number_variation] The two analyses may not be measuring the same housekeeping group. That matters for how strongly the housekeeping-versus-adaptive distinction can be stated.

## Evidence Sides

**Ecotype differentiation: a modest contrast**

- Adaptive categories shift more, but housekeeping categories also differentiate in most species. [src: ecotype_functional_differentiation]
- The significance-rate contrast between the two groups is modest, at 1.16x. [src: ecotype_functional_differentiation]
- This side therefore does not describe housekeeping as undifferentiated. The difference it reports is one of degree.

**Copy-number variation: a strict housekeeping set**

- Housekeeping is defined as the strict {F, H} set, covering ~5% of species-level rows. [src: gene_copy_number_variation]
- The ~5% figure describes the share of rows that this narrow definition covers. It is not a rate of variation.
- The concept context adds that this project finds the housekeeping-versus-adaptive difference in every species, concentrated in accessory gene clusters. [src: gene_copy_number_variation]

## Possible Reconciliations

- **Hypothesis: definition scope.** The ecotype analysis may use a broader housekeeping grouping than the strict {F, H} set. If so, the less constrained categories would raise housekeeping differentiation and shrink the contrast. This is untested.
- **Hypothesis: different quantities.** One analysis compares how often categories differ between ecotypes. The other concerns copy-number constraint. Both could hold, because a category can differ between ecotypes without gaining paralogs. This is untested.
- **Hypothesis: accessory concentration.** If the copy-number difference sits mainly in accessory gene clusters, a measure that mixes core and accessory content could show a weaker contrast. This is untested.

None of these hypotheses prefers one side, and none averages the two.

## Resolving Work

- Data: the ecotype category assignments. Method: re-run the significance-rate comparison with housekeeping restricted to the strict {F, H} set. Question: does the 1.16x contrast change under the narrower definition?
- Data: the copy-number rows. Method: repeat the analysis with the ecotype analysis's housekeeping grouping. Question: does the housekeeping-versus-adaptive difference persist under the broader definition?
- Data: species present in both projects. Method: a per-species comparison of ecotype differentiation against copy-number variation by category. Question: do categories that differentiate between ecotypes also vary in copy number?
- Data: gene clusters labelled core or accessory. Method: stratify both analyses by that label. Question: is the contrast between categories confined to accessory clusters in both projects?
- Data: category definitions in both projects. Method: a side-by-side audit of which categories each counts as housekeeping and adaptive. Question: how much of the disagreement comes from definitions rather than from the biology?
