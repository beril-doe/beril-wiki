---
type: "Concept"
description: "Covers whether regulatory genes are transferred less or more than metabolic genes across the bacterial tree, and the role of architectural promiscuity; stops at mobile-element mechanisms."
sources: ["summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md"]
---
# Complexity hypothesis: regulatory versus metabolic gene transfer asymmetry

This page asks whether regulatory genes are transferred less or more than metabolic genes across the bacterial tree, and what architectural promiscuity adds. The evidence comes from one project, gene_function_ecological_agora (see [[summaries/gene_function_ecological_agora__REPORT]]), at GTDB scale. The pre-registered strong-form asymmetry (Cohen's d ≥ 0.3) was not supported. A small effect did appear in the direction the complexity hypothesis predicts: regulatory KOs (KEGG orthologs) are less transferred. The architectural-promiscuity mechanism is a proposal of the report, not an established result. [src: gene_function_ecological_agora]

## Regulatory versus metabolic KOs at GTDB scale

**No test reached the pre-registered threshold.** The report says NB11 falsifies the strong-form asymmetry prior at GTDB scale and at d ≥ 0.3. Its verdict was H1 REFRAMED with an H0-atlas fallback. Two of four tests gave small signals that survived Bonferroni correction, and two were null. The signals sat at d=0.14-0.21, below the threshold. The pools were large, with 1,554 regulatory and 4,970 metabolic KOs, so the report concludes that sample size is not the limit and the effects are genuinely small. The report calls d=0.14-0.21 statistically significant but biologically small (see [[entities/cohen-s-d-effect-size]]). [src: gene_function_ecological_agora]

- T1 producer_z_median (n_reg 1,554, n_met 4,970): Cohen's d +0.059, 95% bootstrap CI (confidence interval) [−0.011, +0.124], two-sided MW p 0.71, no signal. [src: gene_function_ecological_agora]
- T2 consumer_z_median (n_reg 1,552, n_met 4,964): d −0.211, CI [−0.288, −0.150], p <10⁻¹⁵, a small effect in the opposite direction that fails the combined criteria. [src: gene_function_ecological_agora]
- T3 recent_acquisition_pct (1,554 and 4,970): d +0.141, CI [+0.092, +0.189], p 3.0×10⁻⁶, a small effect with weak direction match. [src: gene_function_ecological_agora]
- T4 n_clades_with_max (1,552 and 4,964): d +0.020, CI [−0.045, +0.082], p 0.12, no signal. [src: gene_function_ecological_agora]

A separate P4-D5 residualization table lists NB11 regulatory versus metabolic producer_z with raw Cohen's d = +0.06, D2-residualized d = +0.06 and residualized p = 0.69. It lists consumer_z with raw d = −0.21, residualized d = −0.21 and residualized p <10⁻¹⁰. Of the residualization replication tests, 5 of 6 survived. The report says the one that did not is the NB11 null it reframed in the small-effect complexity-hypothesis direction, and calls it not a false positive. [src: gene_function_ecological_agora]

## Direction: consistent with the complexity hypothesis

The direction of the consumer result is contrary to the strong prior that regulatory genes flow more. Regulatory KOs were more phylogenetically clumped than metabolic KOs, which means more vertical inheritance. The report reads this as less HGT (horizontal gene transfer) for regulatory KOs, as the complexity hypothesis predicts. It treats NB11 as direction-consistent with Jain 1999 rather than contradicting it. [src: gene_function_ecological_agora] The related concept is [[concepts/phylogenetic-signal-of-gene-content-and-traits]].

**External support.** The report treats Burch et al. 2023 (PMID:37232518) as genomic-level empirical validation of the complexity hypothesis, with NB11 as its GTDB-scale instantiation. Burch et al. used 74-prokaryote-genome shotgun libraries into Escherichia coli. They found that transferability declines as connectivity increases, with translational proteins showing the strongest effect. The report says the two studies recover the same signal at different scales. Burch measured donor-by-E. coli HGT rate against connectivity. NB11 measured clade-by-KO phyletic clumping against the regulatory/metabolic split. It frames the NB11 verdict as a contribution to the empirical literature rather than a contradiction of its working hypothesis. [src: gene_function_ecological_agora]

**Limits.** The TCS (two-component system) histidine-kinase signal is real, with TCS-HK versus tRNA-synthetase d = 0.65 in the NB10 M21 sanity rail. It does not generalize across the regulatory category as a whole. The small signals are descriptive under the H0-atlas fallback. They are not evidence for a strong-form asymmetry. The null does not invalidate the four pre-registered clade × function hypotheses. It only prevents using regulatory/metabolic asymmetry to predict them. The report reframed its headline from regulatory-versus-metabolic asymmetry to clade-level innovation and an acquisition-depth atlas. [src: gene_function_ecological_agora]

## Mixed-category KOs

Mixed KOs, which take part in both regulatory and metabolic pathways, were the most exchange-active. Their Innovator-Exchange rate was 0.57%, against 0.27% for pure regulatory and 0.28% for pure metabolic, which is 2×. [src: gene_function_ecological_agora, discoveries] The report reads this as fewer constraints than either pure category. The NB10 map of 50K Innovator-Exchange clade × KO tuples was not concentrated by the regulatory/metabolic split. [src: gene_function_ecological_agora]

Clade × KO tuples by category, with percentages for Innovator-Exchange, Innovator-Isolated, Sink/Broker-Exchange and Stable:

- Metabolic: 5,038,487 tuples; 0.28, 4.24, 5.20, 87.85. [src: gene_function_ecological_agora]
- Regulatory: 1,609,066 tuples; 0.27, 5.72, 7.16, 84.50. [src: gene_function_ecological_agora]
- Mixed: 4,888,614 tuples; 0.57, 8.04, 5.71, 83.68. [src: gene_function_ecological_agora]
- Other: 398,805 tuples; 0.33, 4.08, 9.96, 82.73. [src: gene_function_ecological_agora]
- Unannotated: 1,804,190 tuples; 0.13, 4.88, 2.52, 89.98. [src: gene_function_ecological_agora]

Acquisition-depth percentages (recent, older_recent, mid, older, ancient):

- Metabolic: 45.92, 32.17, 10.23, 7.04, 4.64. [src: gene_function_ecological_agora]
- Regulatory: 47.27, 32.07, 9.68, 6.64, 4.34. [src: gene_function_ecological_agora]
- Mixed: 47.62, 32.75, 9.82, 6.15, 3.66. [src: gene_function_ecological_agora]
- Other: 39.99, 30.17, 11.38, 9.71, 8.75. [src: gene_function_ecological_agora]
- Unannotated: 46.88, 31.37, 9.79, 6.95, 5.01. [src: gene_function_ecological_agora]

## Architectural promiscuity

Higher architectural diversity per KO correlates with elevated cross-clade exchange at the atlas level. Mixed-category KOs have a median of 46 architectures per KO, against 1 for PSII (photosystem II). NB17 reports consumer-side architectural-versus-KO concordance r=0.67, from a TCS HK architectural back-test. The report frames these as analogs of Denise 2019 ("modular systems exchange more"). It also says both the Denise study and NB15 link structural simplicity to cross-clade flow. The report therefore treats NB15 as a GTDB-scale instance of an established modular-gene-family pattern, not a wholly novel one. It still claims novelty for framing cross-clade exchange propensity as a function of within-KO architectural promiscuity. [src: gene_function_ecological_agora]

**Proposed mechanism.** The report proposes, rather than establishes, that KOs permitting many domain combinations are more modular and less constrained by host-specific protein interaction networks. This would extend the Jain 1999 complexity hypothesis from function class to architecture. [src: gene_function_ecological_agora]

**Caveat.** The promiscuity finding is explicitly exploratory and not pre-registered. Independent structural validation, for example with AlphaFold confidence scores or domain-shuffling literature, is deferred. [src: gene_function_ecological_agora]

## Mobile-element signal

Regulatory KOs have a ~10× higher MGE (mobile genetic element) machinery rate, at 4.13%, than metabolic (0.37%) or mixed (0.27%) KOs. The report calls this consistent with transposon-bound and phage-bound regulators. [src: gene_function_ecological_agora] See [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]] for the mechanisms.

## Open Directions

- Test whether the small consumer effect (d=−0.211) holds within single functional subclasses, such as TCS histidine kinases and transcription factors, to see which regulatory subclasses carry the signal.
- Remove MGE-bound regulators and re-run T2, to see whether the 4.13% MGE rate hides a larger vertical-inheritance effect.
- Check the architectural-promiscuity correlation against AlphaFold confidence or domain-shuffling data, which would close the exploratory gap.
- Test the proposed modularity mechanism directly, for example by asking whether host protein-interaction connectivity is lower for KOs with many domain combinations.
- Model the mixed-category Innovator-Exchange excess (0.57%) against KO annotation breadth, to separate fewer constraints from annotation bias (see [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]]).
