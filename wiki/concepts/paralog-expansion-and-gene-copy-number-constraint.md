---
type: "Concept"
description: "Whether housekeeping categories stay near single-copy while adaptive categories expand into paralogs, how core/accessory status modulates this, and whether the Alm 2006 histidine kinase expansion result reproduces at other scales."
sources: ["summaries/ecotype_functional_differentiation__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md"]
---
# Paralog expansion and gene copy-number constraint

This page asks whether housekeeping gene categories stay near single-copy while adaptive categories expand into paralogs, and how core versus accessory status changes that. The best evidence is one pangenome-wide test of 24 bacterial species. It finds the housekeeping-versus-adaptive difference in every species, but it is concentrated in accessory gene clusters. [src: gene_copy_number_variation] A second line of evidence tests whether the Alm 2006 histidine kinase expansion result (r ≈ 0.74) reproduces at other scales. It does not reproduce quantitatively at full GTDB scale (r=0.10–0.29, n=18,989), and it was not seen at UniRef50 resolution, though an architectural-resolution analysis supports the qualitative result (r=0.67). [src: gene_function_ecological_agora] Evidence from ecotype and essentiality analyses is indirect. See [[concepts/mechanisms-and-confounders-of-copy-number-variation-in-pangenomes]] for the mechanisms behind copy-number variation.

## Literature Context

The one candidate paper is about human paralogs, not bacterial copy number, so it bears on this page only indirectly. It reports a CRISPR screen of 678 human paralog pairs to identify pairs with negative genetic interactions (nGIs) or compensatory paralogs. The authors combined the screen with four other studies into two resources, the 2168-pair Union dataset and the 4859-pair Ito dataset [PMID 42953730](https://pubmed.ncbi.nlm.nih.gov/42953730/). They classified paralogs as core (broadly compensating), conditional or non-interacting. Core nGI pairs showed prenatal co-expression, depletion of disease genes and enrichment for upregulation after paralog loss in cancer. The authors say these signals were often moderate, and they conclude that paralogous compensation is moderately prevalent in vivo in humans [PMID 42953730](https://pubmed.ncbi.nlm.nih.gov/42953730/).

The paper also reports evolutionary results. Similar fractions (∼2%) of core compensators were found among ancient and young paralogs. Ancient pairs retain overlaps likely under pleiotropic and dosage constraints [PMID 42953730](https://pubmed.ncbi.nlm.nih.gov/42953730/). Only the abstract was available, and the work is in humans.

The corpus findings concern bacteria and a different question, so they cannot be called consistent or inconsistent with this paper in any direct sense. The corpus reports that adaptive COG categories L, V, M and K have higher multi-copy rates than housekeeping categories F and H in 24 of 24 species, and that this effect is concentrated in accessory clusters. Core clusters are near-uniformly single-copy whatever their category. The human paper does not test this. It does mention dosage constraint on ancient pairs, which loosely echoes the corpus's dosage-balance reading of single-copy housekeeping genes. That echo is only a thematic parallel, because the human data concern functional compensation between paralog pairs, not copy-number rates across pangenome clusters.

The corpus's Alm 2006 histidine kinase tests (r = 0.10–0.29 at 18,989 species representatives, against Alm's r ≈ 0.74, and the absent UniRef50 producer signal) have no counterpart in the candidate. On these points the corpus is novel relative to the supplied evidence. The abstract supports only the general view that paralog retention is shaped by several forces, and it gives no evidence for or against the bacterial two-component expansion results. Searching for bacterial paralog-expansion literature would fill this gap.

## Adaptive versus housekeeping categories across phyla

Adaptive COG (clusters of orthologous groups) categories L, V, M and K have higher cluster-carrier-weighted multi-copy rates than housekeeping categories F and H in 24 of 24 species. The species span 5 phyla and have 50–249 genomes each. The median species-level ratio is 8.14× (paired Wilcoxon signed-rank, p = 5.96 × 10⁻⁸). The report states that the direction is unanimous across 5 phyla and 24 species. All 8 pairwise (F, H) × (L, V, M, K) tests reject equal medians at BH-FDR (Benjamini-Hochberg false discovery rate) adjusted p < 0.01, with smallest p-adj = 4.8 × 10⁻⁷ for F–L and H–L. [src: gene_copy_number_variation]

Species-level median multi-copy rates by category:

| COG category | Median multi-copy rate |
|---|---|
| L (replication/recombination/repair) | 1.12% [src: gene_copy_number_variation] |
| K (transcription) | 0.12% [src: gene_copy_number_variation] |
| V (defense) | 0.11% [src: gene_copy_number_variation] |
| M (cell wall) | 0.11% [src: gene_copy_number_variation] |
| F (nucleotide metabolism) | 0.062% [src: gene_copy_number_variation] |
| H (coenzyme metabolism) | 0.041% [src: gene_copy_number_variation] |

The report reads F and H, at 0.06% and 0.04%, as three orders of magnitude below the ~5% pseudogene / rare-variant background expected under neutral drift. It says adaptive categories, especially L, show 20–30× the housekeeping rate. It interprets near-uniform single-copy housekeeping clusters as consistent with the dosage-balance hypothesis extended to bacteria. It judges the hypothesis strongly supported on all three sub-claims. [src: gene_copy_number_variation]

The effect size varies about 4-fold across phyla while keeping its direction. [src: gene_copy_number_variation]

| Phylum | n species | Mean housekeeping (%) | Mean adaptive (%) | Ratio |
|---|---|---|---|---|
| Pseudomonadota | 5 | 0.034 [src: gene_copy_number_variation] | 0.528 [src: gene_copy_number_variation] | 15.4× [src: gene_copy_number_variation] |
| Bacillota | 5 | 0.061 [src: gene_copy_number_variation] | 0.570 [src: gene_copy_number_variation] | 9.4× [src: gene_copy_number_variation] |
| Actinomycetota | 5 | 0.078 [src: gene_copy_number_variation] | 0.705 [src: gene_copy_number_variation] | 9.0× [src: gene_copy_number_variation] |
| Bacteroidota | 5 | 0.172 [src: gene_copy_number_variation] | 0.871 [src: gene_copy_number_variation] | 5.1× [src: gene_copy_number_variation] |
| Campylobacterota | 4 | 0.077 [src: gene_copy_number_variation] | 0.309 [src: gene_copy_number_variation] | 4.0× [src: gene_copy_number_variation] |

Adaptive exceeded housekeeping in every species of every phylum. The report interprets the variation as tracking accessory-genome dynamics. Pseudomonadota had the highest ratio and the largest, most mobile accessory genomes in the set. Campylobacterota had the lowest ratio and the smallest, most streamlined ones. [src: gene_copy_number_variation] See [[entities/pseudomonadota]].

## Dosage-constrained controls in the producer null

A separate project, built on a producer null model for paralog counts, gives a second look at housekeeping constraint. In its Phase 1A pilot, negative controls clustered tightly at 1 paralog, consistent with single-copy housekeeping, while positive controls (AMR, antimicrobial resistance, and CRISPR-Cas) showed modest paralog inflation. Ribosomal proteins, tRNA synthetases and RNAP (RNA polymerase) core subunits all had negative producer z, −0.15 to −0.24 σ across ranks, with 95% CIs (confidence intervals) entirely below zero. The report concludes that the producer null distinguishes dosage-constrained genes from typical paralog-expansion patterns. It interprets its housekeeping acquisition signature as extending low paralogy under dosage constraint to low recent acquisition under dosage constraint, both manifestations of the same selective regime. [src: gene_function_ecological_agora]

Pilot UniRef50 raw paralog counts at phylum rank show the housekeeping controls below the cohort mean:

| Class | Rank | n | Observed mean | Cohort mean | Raw Δ | Producer z |
|---|---|---|---|---|---|---|
| neg_ribosomal | phylum | 315 | 1.04 | 1.18 | −0.13 (−11.4%) | −0.15 [src: gene_function_ecological_agora] |
| neg_trna_synth | phylum | 248 | 1.02 | 1.20 | −0.18 (−15.0%) | −0.19 [src: gene_function_ecological_agora] |
| pos_tcs_hk | phylum | 186 | 1.07 | 1.30 | −0.24 (−18.4%) | −0.23 [src: gene_function_ecological_agora] |

The natural_expansion class shows the positive direction in the pilot. Its pilot values are n = 975, +0.11 (+9.3%), z +0.13 at genus; n = 802, +0.18 (+14.3%), z +0.19 at family; and n = 482, +0.46 (+36.0%), z +0.50 at class. At full GTDB scale the class (UniRefs with documented within-species paralog count ≥ 3 in ≥ 5 species) shows monotone-growing positive producer z across all 5 ranks, stronger than the pilot. Mean producer z was +0.19 σ (+14.3% paralogs above cohort) at family, +0.31 σ (+22.3%) at order and +0.89 σ (+64.5%) at phylum. The phylum figure has p ≈ 10⁻⁸⁰, so the producer null is responsive. That full-scale figure uses obs_mean = 2.09 and cohort_mean = 1.27; the pilot means were different and should not be mixed with it. [src: gene_function_ecological_agora]

## Core versus accessory status

Most of the class effect sits in accessory clusters. This **refines** the species-level result above: the unstratified 8× effect collapses to 2× when restricted to fixation-level (core) clusters. Core clusters are copy-number-constrained whatever their category. The adaptive-core median is 0.06% and the housekeeping-core median is 0.03%, a 2× difference (p = 4.9 × 10⁻⁴). Within accessory clusters the effect re-emerges: adaptive is 1.55% and housekeeping is 0.29%, a 5× difference (p = 3.3 × 10⁻⁶). [src: gene_copy_number_variation]

Accessory clusters also exceed core clusters within each class. Adaptive accessory clusters have a median of 1.55%, 25× the adaptive core rate of 0.06% (Wilcoxon p = 5.96 × 10⁻⁸). Housekeeping accessory clusters are at 0.29%, 10× the housekeeping core rate of 0.03% (p = 1.2 × 10⁻⁴). The report's 2×2 class × core-status analysis (NB04) found all four one-sided Wilcoxon tests significant. The report states that the interaction is much stronger than either main effect alone, with adaptive-accessory 25× adaptive-core against 5× for housekeeping. [src: gene_copy_number_variation]

The report concludes that paralog expansion happens in accessory clusters, and within them preferentially in L, V, M and K. It also concludes that the pattern is largely encoded in the core/accessory split rather than the COG label, with core clusters near-uniformly single-copy at median rates of 0.03–0.06%. It reframes the class effect as being about which clusters get to expand into paralogy, not which genes tolerate paralogy at fixation. It reads adaptive-accessory clusters as the main site of variation as consistent with dosage-driven amplification of environmentally responsive genes. The practical rule is to stratify by is_core before inferring functional constraint, because an unstratified 8× class effect becomes 2× within core and 5× within accessory clusters. [src: gene_copy_number_variation] See also [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]].

## How categories are assigned

Results depend on which categories count as housekeeping. The pilot first showed category J (translation) at 2.07% multi-copy, 5th of 21 categories. Ribosomal protein paralogs, tRNA duplications and rRNA operon multiplicity drove this. The refined analysis (NB01b) therefore used F and H as housekeeping, L, V, M and K as adaptive, and C and J as "mixed" categories tracked separately. Moving J to mixed, together with C (energy production, which has cytochrome paralogs), was essential to making the test tight. The report says J behaves as mixed at species scale in the pangenome projects that use COG categories. It also argues that {F, H} is stricter than the textbook informational-versus-operational divide. [src: gene_copy_number_variation] See [[entities/clusters-of-orthologous-groups-functional-categories]].

The partition is coarse. Housekeeping covers ~5% of species-level rows and adaptive ~15%. About 80% of clusters fall into "other" and are excluded from the primary test, so extrapolating to all bacterial genes is not automatic. [src: gene_copy_number_variation]

The report calls this the first pangenome-scale systematic test of the hypothesis across bacterial phyla. It also calls it the first demonstration that the effect concentrates in accessory clusters. Earlier work by Pushker, Gevers and Lalanne tested individual pairs of related bacteria or single organisms. [src: gene_copy_number_variation]

## Does the Alm 2006 histidine kinase expansion reproduce?

The Alm 2006 quantitative result does not reproduce at larger scale, but the qualitative result holds at architectural resolution. The report states that the r ≈ 0.74 TCS (two-component system) HK (histidine kinase) count versus LSE (lineage-specific expansion) fraction was not reproduced at full GTDB scale, with r=0.10–0.29 across four framings in n=18,989 (P4-D3). That hypothesis has raw p=1×10⁻⁴³ and survives Bonferroni correction. It is still called not reproduced, because r=0.10–0.29 is too small and the significance reflects large n. NB17 architectural concordance was r=0.67 consumer-side, supporting the qualitative result but not the quantitative point estimate. [src: gene_function_ecological_agora]

### Full-GTDB correlations

P4-D3 correlations use 18,989 P1B-qualified species representatives. HPK (histidine protein kinase) count against recent TCS gains at genus rank gave Pearson r = 0.288 and Spearman r = 0.333 (p <10⁻³⁰⁰). HPK count against the recent-LSE fraction per gene cluster gave Pearson r = 0.157 and Spearman r = 0.222 (p <10⁻¹⁰⁵). The Alm-2006-style HPK fraction versus recent-LSE fraction gave Pearson r = 0.105, Spearman r = 0.106, p <10⁻⁴⁷. The report says the quantitative point estimate did not survive scaling from 207 to 18,989 genomes. [src: gene_function_ecological_agora]

The report names three mechanisms for the failure: substrate-scale heterogeneity, tree-aware versus paralog-count operationalization, and tree-rank granularity. It holds that methodology generalization holds while point-estimate reproduction fails. [src: gene_function_ecological_agora]

- Alm 2006 used 207 genomes, mostly cultivated isolates with high annotation density and broad taxonomic spread. The substrate here is 18,989 species representatives across GTDB, including DPANN, CPR (candidate phyla radiation) and weakly annotated lineages where HPK detection is sparse. [src: gene_function_ecological_agora]
- The report detects expansion with M22 Sankoff-parsimony recent-rank gain attribution on the species tree. That approach would miss expansions entirely within one recent species and measures overlapping but non-identical phenomena to Alm's per-genome HK-family paralog counts. [src: gene_function_ecological_agora]
- A close reading of Alm 2006 found the project had misread it in three ways. Alm 2006 never named producer/consumer or four-quadrant categories (the four-quadrant framework is this project's construction) and reported r = 0.74 between HPK count and recent-LSE fraction. It worked at the single-domain level (IPR005467 / COG4582), comparable to UniRef50. It used phylogenetic-tree-aware reconciliation, not parent-rank dispersion. [src: gene_function_ecological_agora]
- The earlier claim that Phase 2 KO (KEGG ortholog) aggregation would recover Alm-style signal was therefore based on a misreading. [src: gene_function_ecological_agora]

### UniRef50 pilot (Phase 1A)

Phase 1A did not reproduce Alm 2006 TCS HK paralog expansion at UniRef50. It deferred reproduction to Phases 2/3 under the v2 plan. The pilot's earlier rationale was that this was a negative result at sequence-cluster resolution rather than a methodology failure, because Alm, Huang & Arkin (2006) were read as counting distinct HK genes per genome at HK-family level, which UniRef50 cannot aggregate to. The report's later close reading replaced that rationale: Alm 2006 worked at the single-domain level, comparable to UniRef50, not at family aggregation. The earlier statement that the result rules out the simpler interpretation that any sequence-cluster-level methodology will reproduce Alm 2006 is still given by the report. The report also said the pilot validates the v2 substrate hierarchy, with reproduction pre-registered for Phase 2 KO aggregation (KEGG ko02020) and Phase 3 Pfam multidomain architecture census. The close reading showed the Phase 2 claim rested on a misreading. [src: gene_function_ecological_agora]

TCS HK UniRefs scored by rank showed little positive signal. At genus, 73 were scored, 8 (11%) had positive z, 2 were above 2σ, and mean producer z was −0.10. At order, 157 were scored, 7 (4%) were positive, 3 were above 2σ, and mean z was −0.19. At class, 174 were scored, 9 (5%) were positive, 2 were above 2σ, and mean z was −0.23. [src: gene_function_ecological_agora]

A one-sided t-test power analysis (α=0.05) shows small n does not explain this. At genus (n = 73) the minimum detectable d at 80% power was 0.29, observed z was −0.10, and power was 0.81 for d=0.3 and 0.99 for d=0.5. At order (n = 157) the minimum detectable d was 0.20, observed z −0.19, power 0.98 and 1.00. At class (n = 174) the minimum detectable d was 0.19, observed z −0.23, power 0.99 and 1.00. The report concludes that underpowering does not explain the result. At UniRef50 the TCS HK paralog signal is absent and slightly negative. [src: gene_function_ecological_agora] This list of ranks is partial.

### Architectural resolution (NB17)

NB17 decomposed 292 TCS HK candidate KOs into ~4,000 distinct Pfam architectures across 3.2M gene_clusters. Family-rank consumer concordance between KO and architecture was r = 0.673, confirmatory and above the 0.6 threshold. The report frames this as the analog of Denise 2019's claim that modular systems exchange more. The canonical PF00512 + PF02518 architecture was concentrated at recent ranks. The top TCS HK architectures by gain count all showed ~45% recent and ~4–5% ancient acquisition. [src: gene_function_ecological_agora]

| Architecture | Interpretation | Gain events |
|---|---|---|
| PF00072 | Response_reg alone | 39,861 [src: gene_function_ecological_agora] |
| PF00512_PF00672_PF02518 | HisKA + ExtSensor + HATPase_c | 25,878 [src: gene_function_ecological_agora] |
| PF00512_PF02518 | HisKA + HATPase_c, the canonical Alm 2006 architecture | 25,462 [src: gene_function_ecological_agora] |

The limits are stated next to the result. Producer-signal architectural concordance was exploratory (r=0.09), because paralog count is intrinsically per-KO and decomposing it across architectures dilutes the signal. The report lists TCS architectural concordance as mixed. It defers the full per-genome HPK count versus recent-LSE fraction reproduction to Phase 4 P4-D3. [src: gene_function_ecological_agora]

The report also separates the Mycobacteriaceae × mycolic-acid test from Alm 2006, which tested HPK count versus LSE fraction across 207 genomes broadly. It reads the Alm result and the mycolic-acid Innovator-Isolated finding as biologically consistent: paralog expansion is detectable as a clade-level signature in specific function classes. [src: gene_function_ecological_agora]

## Related lines of evidence

### Ecotype functions

Ecotypes differ in both adaptive and housekeeping functions. Adaptive categories (defense, transport, secondary metabolism, cell wall) show substantially larger proportional shifts than housekeeping categories (translation, nucleotide metabolism, coenzyme metabolism, energy production). Within the accessory genome, effect sizes are 2.1x larger for adaptive than housekeeping categories (p = 2.53 x 10^-6). The significance-rate advantage is only 1.16x, because housekeeping categories also differentiate in most species. The report notes that its core-housekeeping, accessory-adaptive gradient matches single-species studies of *Pasteurella multocida*, *Lactococcus garvieae*, *Mycobacterium bovis* and *Lysinibacillus boronitolerans*. [src: ecotype_functional_differentiation] See [[concepts/functional-differentiation-of-gene-content-ecotypes-across-cog-categories]].

### Essential genes

Among universally essential ortholog families, 839 are strict single-copy families (copy ratio <=1.5, no non-essential paralogs) and 20 contain paralogs. The essentiality report separately interprets variable essentiality as depending on genomic context, including paralogs, alternative pathways or compensatory accessory-genome functions. [src: essential_genome] See [[concepts/universal-versus-variable-gene-essentiality-across-bacteria]].

## Tensions

- The 8.14× species-level class effect [src: gene_copy_number_variation] and the 2× effect among core clusters [src: gene_copy_number_variation] describe the same data stratified differently. The report's guidance is to stratify by is_core, since the unstratified 8× becomes 2× within core and 5× within accessory clusters, and it concludes the pattern is largely encoded in the core/accessory split rather than the COG label. [src: gene_copy_number_variation]
- The ecotype analysis finds adaptive categories shift more, but housekeeping categories also differentiate in most species, so the significance-rate contrast is modest at 1.16x. [src: ecotype_functional_differentiation] The copy-number analysis defines housekeeping as the strict {F, H} set, covering ~5% of species-level rows. [src: gene_copy_number_variation]
- Alm 2006 reported r = 0.74 between HPK count and recent-LSE fraction, while the GTDB-scale analysis gives r=0.10–0.29 in n=18,989. [src: gene_function_ecological_agora] The architectural analysis supports the qualitative result (r=0.67) but not the point estimate. [src: gene_function_ecological_agora] The producer-side architectural concordance is only r=0.09. [src: gene_function_ecological_agora]
- At UniRef50 the TCS HK producer signal is slightly negative (mean z −0.10 to −0.23 across the ranks listed), while the natural_expansion class shows positive z at the same scale. [src: gene_function_ecological_agora]

## Open Directions

- Repeat the 2×2 class × core-status copy-number test with J and C analysed as separate mixed classes. This would show whether they behave like housekeeping in core clusters and like adaptive in accessory clusters.
- Extend the stratified test beyond the ~20% of clusters in the F, H, L, V, M, K partition. A finer functional annotation would close the extrapolation gap for "other" clusters.
- Compute per-phylum core and accessory ratios. This would test whether the 4.0× to 15.4× spread reflects accessory-genome size and mobility.
- Rerun the P4-D3 HPK versus recent-LSE correlation within strata of annotation density and cultivation status, excluding DPANN and CPR. This would test whether sparse HPK detection explains the drop from Alm's 207-genome r ≈ 0.74.
- Compute per-genome HK-family paralog counts directly, as Alm 2006 did, alongside the tree-aware gain attribution on the same genomes. This would separate the operationalization difference from the scale difference.
- Run HPK and TCS family copy numbers through the core/accessory stratification. This would link the correlations to the paralog-expansion question.
- For the 20 universally essential families that contain paralogs, check whether the paralogs are core or accessory. This would test the context-dependence interpretation of essentiality.
