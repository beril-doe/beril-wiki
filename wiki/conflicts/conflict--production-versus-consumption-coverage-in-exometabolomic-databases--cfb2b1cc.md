<!-- tension-hash: cfb2b1cc9f404243 -->
# Missing Consumption Action Versus 486 Reported Consumption Associations

The Web of Microbes (WoM) snapshot and a downstream analysis seem to disagree about consumption. The snapshot has no organism consumption action. [src: discoveries, webofmicrobes_explorer] The genotype_to_phenotype_enigma analysis nonetheless reports 486 consumption associations. [src: genotype_to_phenotype_enigma] This matters because consumption-based analyses depend on knowing whether consumption can be observed in this database at all. See [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]].

## Evidence Sides

**Side A: the snapshot has no organism consumption action**

- The snapshot has no organism consumption action. [src: discoveries, webofmicrobes_explorer]
- The concept context adds that WoM action codes separate de novo production (Emerged), amplification (Increased), no change and, for the control, detection. The snapshot therefore records production but not consumption, which blocks consumption-based analyses. [src: discoveries, webofmicrobes_explorer]

**Side B: 486 consumption associations are reported**

- The genotype_to_phenotype_enigma analysis reports 486 consumption associations. [src: genotype_to_phenotype_enigma]

The TENSION text does not say how that analysis defined consumption or which data it drew the 486 associations from. Neither side's direction, denominator or threshold is stated beyond what is given above.

## Possible Reconciliations

- **Hypothesis: different data sources.** The 486 associations may come from a dataset other than the WoM action codes. This is untested.
- **Hypothesis: different definition of consumption.** The analysis may use an operational definition, for example one based on the other action categories, rather than an explicit consumption action. This is untested.
- **Hypothesis: a labelling or scope mismatch.** The word "consumption" may name different things in the two reports. This is untested.

None of these hypotheses favours either side. Both findings stand as reported.

## Resolving Work

- **Data:** the genotype_to_phenotype_enigma notebooks and tables. **Method:** trace each of the 486 consumption associations back to its source dataset and field. **Question:** does any of them rely on a WoM organism action?
- **Data:** the analysis's code and documentation. **Method:** extract the operational definition of a consumption association. **Question:** is it an observed decrease or an inference?
- **Data:** the WoM snapshot action codes. **Method:** tabulate organism actions again and check them against the webofmicrobes_explorer report. **Question:** is an organism consumption action really absent?
- **Data:** the original publication's description of the actions. **Method:** compare it with the snapshot encoding. **Question:** was consumption dropped from the snapshot, or never encoded?
- **Data:** the 486 associations and the production-only records. **Method:** test whether the associations can be reproduced without any consumption label. **Question:** do the associations hold up as consumption evidence?
