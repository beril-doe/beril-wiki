---
type: "Concept"
description: "How choice of pairwise strain contrast (cumulative versus isolating) affects the test of CtpA as a proposed LpxF-equivalent, and why borderline thresholds must be pre-registered; stops at CtpA."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md"]
---
# Contrast design and confounding in testing a putative lipid A-processing enzyme

This page asks how the choice of pairwise contrast affects the test of CtpA as a proposed LpxF-equivalent lipid A-processing enzyme in Caulobacter crescentus. The contrast designed to isolate the Δlpxc-specific response was rejected at the pre-registered bar. A separate cumulative contrast was significant by FDR (false discovery rate) but mixes several deletions. The evidence comes from one report on one organism, and the report leaves the hypothesis untested. [src: caulobacter_fur_lipida_loss] See also [[summaries/caulobacter_fur_lipida_loss__REPORT]].

## The two contrasts

The pre-registered contrast, 4599-vs-4584, was designed to isolate the Δlpxc-specific response. It gave a CtpA transcript logFC of +0.58, pvalue=0.048 and FDR=0.109, and the protein was not detected. The report rejected CtpA at the pre-registered bar. [src: caulobacter_fur_lipida_loss]

The pre-registered bar had two parts. The PASS criterion was FDR<0.05 OR ≥2× protein. The BORDERLINE criterion required both 0.05 < pvalue < 0.15 and protein detected. The pvalue of 0.048 fails the BORDERLINE lower bound of 0.05, and the FDR of 0.109 fails the PASS bar of 0.05. CtpA was also not detected in the single-replicate outer-membrane proteome. The report corrects earlier drafts that mislabeled this result as BORDERLINE. [src: caulobacter_fur_lipida_loss]

The cumulative contrast, 4599-vs-4580, showed CtpA upregulation with logFC +0.76 and FDR 0.035. That contrast conflates Δfur, ΔsspB and Δlpxc effects, so it cannot attribute the change to lipid A loss. The report treats it as a supplemental observation consistent with CtpA being Fur-regulated. It does not count it as evidence for lipid-A-loss-driven CtpA induction. [src: caulobacter_fur_lipida_loss]

## Why thresholds must be fixed in advance

The isolating contrast and the cumulative contrast give different values: the isolating contrast has pvalue=0.048 with FDR=0.109, and the cumulative contrast has FDR=0.035. Only the isolating contrast was designed to answer the lipid A question, and the report notes the cumulative result as supplemental. Written criteria make the verdict checkable. Under them, the result fails both the PASS bar and the BORDERLINE bar, and the report corrected earlier drafts that had labeled it BORDERLINE. [src: caulobacter_fur_lipida_loss]

The same discipline appears in other reports. One report separates pre-registered tests, which carry specific Cohen's d thresholds and falsification criteria, from descriptive exploratory observations. It says the two should not be conflated. Another report finds that no test reaches a pre-registered d ≥ 0.3 threshold, and it reports that result as a falsification of the strong-form prior. [src: gene_function_ecological_agora] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

## Confounding in other designs

Related confounding problems appear in other datasets. One report says cross-collection metadata-correlate analyses must control for study or batch, for example with GroupKFold by study or within-study contrasts, or they will over-claim. [src: euk_in_prok_correlates] Another report treats only the within-substudy Crohn's disease (CD)-vs-nonIBD contrast as an independent evidence source. In an independent confound-free contrast, 14 of 18 original E1 candidates had negative within-substudy effects, so they were read as ecotype markers rather than CD drivers. [src: ibd_phage_targeting] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]] and [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]].

## What stays open

The report predicts that CtpA-mediated processing in rescued cells should produce a specific CPG headgroup, as the LpxF substitute step. The report did not test this prediction. [src: caulobacter_fur_lipida_loss]

## Open Directions

- Test Δlpxc against its otherwise matched parent with several replicates. This would show whether the pvalue of 0.048 holds up.
- Measure CtpA protein with a replicated, more sensitive proteome. The single-replicate outer-membrane proteome did not detect it.
- Add a Δfur-only contrast to separate Fur regulation from lipid A loss in the cumulative signal.
- Chemically assay lipid A for the predicted CPG headgroup. This would test the LpxF-substitute prediction directly.
