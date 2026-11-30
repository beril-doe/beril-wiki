<!-- tension-hash: d9c2aa63f1340b97 -->
# Technically Correct FAIL Versus Not a Refutation: Reading the v1.7 Verdict

The disagreement concerns how to read the v1.7 verdict in the report's treatment of pathway-enrichment categorization. One side holds that the v1.7 FAIL was technically correct under its schema. The other holds that the same verdict should not have been read as a refutation. It matters because a FAIL that is correct under one category schema can be mistaken for evidence against a hypothesis. This is the wider issue in [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]], where the choice of category schema bears on the verdict. The TENSION text gives no figures for either side.

## Evidence Sides

**Side A: the v1.7 FAIL was technically correct under its schema**

- The report's treatment of the v1.7 verdict holds that v1.7 FAIL was technically correct under its schema. [src: discoveries]
- This side concerns the correctness of the verdict relative to the schema used. It does not, in the TENSION text, say whether the verdict should be read as a refutation.

**Side B: the v1.7 FAIL should not have been read as a refutation**

- The report also says the v1.7 verdict should not have been read as a refutation. [src: discoveries, ibd_phage_targeting]
- This side concerns how the verdict is interpreted. It does not, in the TENSION text, say the FAIL was technically wrong.

The two statements are made in the same treatment of the verdict. The TENSION text gives no thresholds, denominators or numerical results for either side.

## Possible Reconciliations

- **Hypothesis: the claims address different questions.** "Technically correct" may describe whether the verdict follows from its schema. "Not a refutation" may describe whether the verdict bears on the underlying hypothesis. Both could then hold at once. This is untested.
- **Hypothesis: the schema limits what a FAIL can mean.** If the v1.7 schema was a poor fit for the question, a FAIL under it could be valid as a computation but uninformative about the hypothesis. This would need a check of the schema itself.
- **Hypothesis: the two citation sets reflect different scopes.** Side A is cited to discoveries alone. Side B is cited to discoveries and ibd_phage_targeting. The sources may be describing different levels of the same case. This is untested.

None of these is established, and none favors either side.

## Resolving Work

- **Data:** the v1.7 verdict records and the schema definition in discoveries. **Method:** read the schema against the hypothesis it tested. **Question:** what exactly did the FAIL test, and did the schema match it?
- **Data:** the ibd_phage_targeting report text on the v1.7 verdict. **Method:** side-by-side comparison of its wording with the discoveries wording. **Question:** do the two sources use "refutation" in the same sense?
- **Data:** the same input data scored under more than one category schema. **Method:** rerun the enrichment test with each schema and keep each verdict separate. **Question:** does the verdict depend on the schema?
- **Data:** other reports that use pathway-enrichment verdicts. **Method:** survey how they label a schema-dependent FAIL. **Question:** is "technically correct but not a refutation" a consistent reading across projects?
