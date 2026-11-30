---
type: "Concept"
description: "Which metric detects acquisition and gene flow on a species tree at genomic scale (Sankoff parsimony, dispersion nulls, DTL reconciliation), and how positive and negative control classes were built and failed."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Horizontal gene transfer inference metrics and control-class calibration

This page covers which metric detects acquisition and gene flow on a species tree at genomic scale (Sankoff parsimony, dispersion nulls, DTL reconciliation), and how positive and negative control classes were built and failed. The main evidence is one project, gene_function_ecological_agora, plus a digest, a metal-ecology report, and a phaC report that uses a cruder proxy for transfer. In the main project, the NB08c diagnostic named the parent-rank dispersion permutation null as the wrong metric and replaced it with Sankoff parsimony. The order-rank dispersion diagnostic had shown no discrimination in the expected direction. Several control definitions were also revised or found flawed, and the Sankoff method has not been benchmarked against DTL (duplication transfer loss) reconciliation. [src: gene_function_ecological_agora]

## Dispersion nulls: what they detected and where they failed

The Phase 1A producer null detected real paralog signal using the natural_expansion class. Producer z rose with rank, from +0.19 σ at family (95% CI [0.13, 0.26], n = 802) to +0.55 σ at phylum (95% CI [0.43, 0.67], n = 457). UniRef50 parent-phylum dispersion was z ≈ −4 σ at genus/family/order rank and z ≈ −1.4 σ at class rank. At full GTDB scale, the report considers multi-rank null construction validated, with a clean monotone clumping gradient. Class children anchored to phylum parents had informative mean consumer z −1.84. At family rank the informative UniRef50 subset had mean consumer z −3.95 (n_informative = 329), read as strong vertical inheritance. [src: gene_function_ecological_agora]

The HGT (horizontal gene transfer) controls did not discriminate as expected. At family rank pos_amr had median consumer z −7.37, Δ vs neg_ribosomal −0.37 and one-sided Mann-Whitney p 0.94. pos_crispr_cas had Δ +1.18 with p 1×10⁻⁸⁰. The order-rank diagnostic showed no discrimination in the expected direction (one-sided p = 1.0). K bias did not explain the order-rank anomaly. [src: gene_function_ecological_agora]

The report offers explanations, which are hypotheses. A cross-phylum null makes intra-phylum AMR (antimicrobial resistance) HGT look clumped. Intra-phylum HGT-active genes may cluster within a few orders and so be more clumped at parent=class than housekeeping genes. The report notes that its pattern fits the literature on within-phylum HGT. It also attributes an AMR detection bias to bakta_amr being sourced from the Pseudomonadota-heavy AMRFinderPlus reference set. [src: gene_function_ecological_agora] See [[entities/bakta-amr]] and [[entities/amrfinderplus]].

A post-gate diagnostic (NB08b) found positive HGT classes +0.6–1.2 σ less clumped than housekeeping at family rank (p << 10⁻⁷). The report later says this framing used parent-rank z-units rather than Cohen's d and overstated effect magnitude. The NB08c diagnostic identified the parent-rank dispersion permutation null as the wrong metric, replaced by Sankoff parsimony with recipient-rank gain attribution. The Sankoff diagnostic recovered the H1 direction. Panel C gave Cohen's d = 0.15 (p = 2.1×10⁻⁵). The UniRef50 Sankoff effect is small, Cohen's d = 0.146, and the detected signal is well below the pre-registered absolute Innovator-Exchange threshold. [src: gene_function_ecological_agora]

## Sankoff parsimony at tree scale

M22 [[entities/sankoff-parsimony]] attributed 17M gain events on the GTDB-r214 species tree to five acquisition-depth bins: recent, older_recent, mid, older and ancient. The recent-to-ancient ratio separated control classes. CRISPR-Cas had a ratio of 24.5×, read as an HGT-active signature. Strict housekeeping (RNAP (RNA polymerase) core, tRNA-synth, ribosomal) had ~1×, read as vertical inheritance. The digest proposes this ratio per function class as a substantive characterization of vertical versus horizontal dominance, separate from any pre-registered test. [src: discoveries] See [[entities/crispr-cas]].

In the full GTDB atlas, HGT-active classes have a recent/ancient gain ratio 4–10× higher than clean housekeeping classes. neg_ribosomal_strict has a ratio of 38.9 / 6.3 = 6.2, described as mixed and expected for the contaminated strict-K range. The CRISPR-Cas (24.5×) and tRNA-synth (2.3×) ratios align qualitatively with the HGT literature but had not been quantitatively cross-validated against an independent dataset. The report also interprets P4-D4 as an informative atlas-scale null, meaning M22 and pangenome openness measure distinct evolutionary phenomena. [src: gene_function_ecological_agora]

In the GTDB KO (KEGG ortholog) atlas, the gain distributions differ by class. pos_betalac has 139,000 gains: recent (genus-level) 44.2%, older_recent 32.7%, mid 10.7%, older 7.5%, ancient (phylum-or-above) 4.9%. neg_trna_synth_strict has 15,060 gains: recent 24.7%, older_recent 31.8%, mid 17.5%, older 15.2%, ancient 10.7%. [src: gene_function_ecological_agora]

Median Sankoff/n_present was 19.0 for pos_betalac (above housekeeping) and 14.0 for neg_trna_synth. natural_expansion was 4.5, correctly lowest because selection conserves it broadly. Strict housekeeping classes fall in the low-recent-gain, high-[[entities/leaf-consistency]] vertical quadrant: RNAP core strict 0.97, tRNA-synth strict 0.94, ribosomal strict 0.92. The ancient-patchy quadrant holds only paralog-inflated loose-housekeeping classes. The report says the independent leaf_consistency signal validates the housekeeping-versus-HGT-active framework. [src: gene_function_ecological_agora]

## Control-class construction and failure

### Producer-null controls

The Phase 1A pilot put all three housekeeping negative controls at producer z ≈ −0.15 with CIs entirely below zero. The criterion was revised post-hoc to "CI upper bound ≤ 0.5". The report later says the pre-registered "near zero" criterion was wrong and the correct one is "≤ 0 with CI not strongly positive". At full GTDB scale these controls sit ~12 % below cohort with z ≈ −0.15, the dosage-constrained signature. [src: gene_function_ecological_agora]

### Sankoff controls: the ribosomal problem

In NB09b, 0/9 pairs passed the d ≥ 0.3 and CI lower-bound > 0 threshold. neg_ribosomal had 249 KOs with median Sankoff/n_present 11.35, while neg_trna_synth had 54 KOs with 0.30. In NB09c, pos_crispr_cas vs neg_trna_synth_strict passed M18 (n_pos 6, n_neg 20, Cohen's d +3.558, 95% CI [+2.93, +21.53], one-sided MW (the report's abbreviation) p 4×10⁻⁶). pos_betalac vs neg_rnap_core_strict also passed (n_pos 110, n_neg 3, d +0.753, 95% CI [+0.67, +0.86], p 0.0017). pos_crispr_cas vs neg_ribosomal_strict failed (n_pos 6, n_neg 83, d −0.919, 95% CI [−1.15, −0.66], p 0.71). [src: gene_function_ecological_agora]

The report blames the ribosomal range (K02860-K02899 + K02950-K02998) as a pre-2000 KEGG-numbering approximation mixing universal r-proteins with accessory variants. It documents the range as contaminated and bimodal, with q25=0.11 and median=18.83 on Sankoff/n_present. It finds tRNA synthetase and RNAP core clean, while about half of the 83 ribosomal_strict KOs are universal and half clade-restricted. See [[entities/ribosomal-protein-families]]. The report broke the plan v2.7 methodology freeze to admit M21 after contamination was diagnosed. At full atlas scale, 6/6 strict pairs pass. For example, pos_betalac vs neg_trna_synth_strict had n_neg = 21 and d = 0.792, CI [0.68, 0.90]. The report says d values match NB09c almost exactly and reconfirm the substrate-hierarchy claim. The NB09c panel-subset (6/9 strict pairs pass at d ≥ 0.3, best d = 3.56) and NB10 full-atlas (6/6, best d = 2.50) validations match within Cohen's d ≤ 0.04 across all comparable pairs. The report states that the M18 amplification gate passed at d=0.665-3.558 and was reproduced at full atlas scale with 95% CI lower bounds > 0, which it says directly contradicts the opposing claim. [src: gene_function_ecological_agora]

### Metal-gene controls

In comprehensive_metal_ecology, all three named housekeeping controls showed strongly negative β (−0.029 to −0.034), a streamlining baseline rather than true nulls. The report says a valid control must have per-Mb density that does not scale with specialisation. It identifies five functional categories as true negatives, described as variable, inducible or horizontally acquired sets not coupled to genome size. [src: comprehensive_metal_ecology] See [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]].

## Proxy-based transfer inference in the phaC report

The phb_granule_ecology report infers transfer without a tree-based method. It interprets a significantly elevated phaC accessory rate in phylogenetically discordant species (60.1% vs 32.3%) as pangenome-scale evidence for ongoing horizontal transfer. It identifies 311 putative phaC acquisition events and calls this the first systematic pan-bacterial quantification of ongoing phaC transfer. This rests on a core/accessory proxy, so the report proposes reconstructing a phaC gene tree and comparing it with the species tree to find incongruent branches directly. [src: phb_granule_ecology] See [[concepts/horizontal-transfer-of-storage-pathway-genes-inferred-from-pangenome-core-accessory-status]].

## Tensions

- The family-rank dispersion diagnostic found +0.6–1.2 σ less clumping for HGT classes [src: gene_function_ecological_agora], but the report later says this overstated effect magnitude. [src: gene_function_ecological_agora]
- The strict housekeeping controls work against tRNA-synth and RNAP core but fail against ribosomal_strict. [src: gene_function_ecological_agora]

## Caveats

- Sankoff has no principled benchmarking against DTL reconciliation and is "a generation behind the state of the art". [src: gene_function_ecological_agora] DTLOR/Bansal cross-validation is out of scope. [src: gene_function_ecological_agora] Tree-based donor inference (M26) shipped as exploratory with explicit ambiguity bookkeeping, and full DTL cross-validation (Liu 2021 DTLOR or Bansal 2013) is future work. [src: gene_function_ecological_agora]
- The report proposes benchmarking M22 against López Sánchez 2026 on a shared substrate. [src: gene_function_ecological_agora]
- Monte Carlo error propagation (~1-2 weeks) is deferred. The report advises weighting findings by convergence across three substrates. [src: gene_function_ecological_agora]
- Genus-rank tree-proxy donor labels are exploratory pending composition-based confirmation. [src: gene_function_ecological_agora]
- The prophage_ecology report proposes running geNomad or VIBRANT on representative genomes to estimate false positive and negative rates of annotation-based prophage detection and calibrate module prevalence estimates. [src: prophage_ecology]

## Open Directions

- Run a DTL reconciliation (for example Liu 2021 DTLOR or Bansal 2013) on a subset of KOs and compare it with M22 gain depths. This would close the benchmarking gap.
- Benchmark M22 against López Sánchez 2026 on a shared substrate.
- Rebuild ribosomal_strict from universal r-proteins only, using current KO membership. This tests whether the three ribosomal failures come from range contamination.
- Replace the cross-phylum dispersion null with an intra-phylum null. This tests the clumping explanation for AMR.
- Do the deferred composition-based confirmation (M25) for donor-like genera.
- Add Monte Carlo error propagation to the Sankoff attribution.
- Build a phaC gene tree and run M22-style gain attribution on it, to test the core/accessory proxy behind the 311 putative events.
