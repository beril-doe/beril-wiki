<!-- tension-hash: b06be6b7fb9f8453 -->
# Annotation Depth: Signal Amplifier or Negligible Bias in Functional Enrichment?

Two projects describe the effect of annotation depth on functional results in different terms. One reports that annotation depth amplified the metal-gene signal as a suppressor [src: comprehensive_metal_ecology]. The other reports that producer scores showed no annotation-density bias (R² = 0.000) and that consumer scores carried small bias (R² = 0.053) that changed no verdict [src: gene_function_ecological_agora]. The two analyses use different models, and the claims do not show a general direction of bias. This matters because enrichment results may depend on annotation coverage, so the right correction is unclear. See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

## Evidence Sides

**Annotation depth acts as a suppressor of the metal-gene signal**

- Annotation depth amplified the metal-gene signal as a suppressor. [src: comprehensive_metal_ecology]
- The TENSION text gives no figure for this effect, so none is stated here.

**Annotation-density bias is absent or small in the atlas**

- Producer scores showed no annotation-density bias (R² = 0.000). This is a null result. [src: gene_function_ecological_agora]
- Consumer scores carried small bias (R² = 0.053), and it changed no verdict. [src: gene_function_ecological_agora]

**Shared caveat**

The two analyses use different models, and the claims do not show a general direction of bias. Neither side should be averaged with the other or preferred over it.

## Possible Reconciliations

- **Hypothesis: the model difference explains the divergence.** The metal-gene analysis and the atlas analysis may handle annotation depth differently, so a suppressor effect in one need not appear as bias in the other. Nothing in the evidence tests this.
- **Hypothesis: the effects concern different quantities.** The metal-gene result is about a signal being amplified. The atlas result is about bias in producer and consumer scores. These may not be the same thing, and a signal can be affected without any bias in a score being detected.
- **Hypothesis: the effect is specific to the gene class.** Annotation depth may matter for metal genes and not for the atlas scores. This would mean no general direction of bias exists, which is consistent with the TENSION text but untested.

## Resolving Work

- **Data:** the metal-gene dataset from comprehensive_metal_ecology. **Method:** repeat the annotation-density residualization used in the atlas. **Question:** does the amplified signal persist, shrink or change direction once annotation density is accounted for?
- **Data:** the atlas producer and consumer scores from gene_function_ecological_agora. **Method:** refit with the metal-gene model's treatment of annotation depth. **Question:** does the null producer result (R² = 0.000) hold under that model?
- **Data:** both projects' annotation-depth measures. **Method:** compare how each is defined and applied side by side. **Question:** do the two analyses measure the same property?
- **Data:** the gene classes covered by each project. **Method:** run the same bias test on each class under one shared model. **Question:** is any difference tied to gene class rather than to model choice?
