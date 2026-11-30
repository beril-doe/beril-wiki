---
type: "Concept"
description: "How cases and controls from different substudies make diagnosis collinear with study, how clustering on features later tested within clusters causes selection-on-outcome leakage, and which within-study designs repair them."
sources: ["summaries/discoveries.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pitfalls.md"]
---
# Substudy nesting and feature leakage in pooled-cohort microbiome comparisons

Pooled microbiome comparisons can fail in two linked ways. Cases and controls may come from different substudies, so diagnosis is collinear with study. Samples may also be clustered on the same features that are later tested within clusters, which leaks the outcome into the test. The ibd_phage_targeting report measured both problems directly: it reports leakage Jaccard values and a mixed-model convergence failure. The report retracted NB04's reading of the classical engraftment pathobionts as ecotype markers rather than CD drivers, and attributes the sign reversals to HC and CD samples coming from different source studies within each ecotype. It also retracted NB04's within-ecotype results for several named species. [src: ibd_phage_targeting] A second project, euk_in_prok_correlates, shows the nesting problem in environmental data. [src: euk_in_prok_correlates]

## Substudy nesting makes diagnosis collinear with study

[[entities/curatedmetagenomicdata]] bundles samples from ~50+ published studies into CMD_HEALTHY and CMD_IBD buckets. Every CMD_HEALTHY sample comes from a healthy-cohort study, such as LifeLinesDeep_2016, AsnicarF_2021, YachidaS_2019 and HansenLBS_2018. Every CMD_IBD CD sample comes from an IBD-cohort study: HallAB_2017, VilaAV_2018, LiJ_2014, IjazUZ_2017 or NielsenHB_2014. No sub-study in that comparison contains both CD and HC samples. [src: pitfalls]

In the ecotype-assigned [[entities/crohnsphage-data-mart]] slice, 45 sub-studies have ≥ 10 HC (healthy control) samples and 5 have ≥ 10 CD (Crohn's disease) samples, but zero have both. The report gives the slice as 8,489 samples. A pooled CD-versus-HC mixed model with a substudy random effect is therefore structurally unidentifiable, because the random effect perfectly predicts diagnosis. [src: ibd_phage_targeting, pitfalls] The model either fails to converge or absorbs the whole CD effect into the random intercept. `statsmodels.mixedlm` with lbfgs returns without error but gives no usable fixed-effect estimate. [src: pitfalls] It silently failed to converge for every battery species. The report's `data/nb04c_lme.tsv` has 0 rows for this reason. The report names this nesting as a generalizable methodology contribution. It also treats its H1c result as a concrete instance: `is_ibd` dominates classifier AUC (area under curve) but collapses on a single-cohort test. [src: ibd_phage_targeting]

Vujkovic-Cvijin 2020 cites this kind of structural confounding as the reason to adjust, but a standard random-effects model cannot adjust it in the pooled cMD contrast. If a pooled CD-vs-HC effect must be reported, the report says to quote it with an explicit caveat that study, cohort, sequencing center and sample prep are all collinear with diagnosis. The report says the issue extends to the KBase Data Lakehouse `fact_taxon_abundance` analyses and to any pooled public dataset whose cases and controls came from different groups. [src: pitfalls]

The same pattern appears outside gut microbiomes. In NMDC, each biome is ~80–100% nested within a single study, so the strong univariate environment signal cannot be separated from study or batch. The report recommends controlling study or batch, for example with GroupKFold by study or within-study contrasts. It proposes extending the within-study design to aquatic and plant-associated NMDC studies, to test whether the vegetation and geography effect generalizes beyond soil. [src: euk_in_prok_correlates] See [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]] and [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

### Resolving the substudy of a sample

For cMD IBD samples, a participant_id such as `CMD:HallAB_2017:SKST006` encodes the substudy in its middle colon-separated token. For HC samples, the substudy is under the key `"study"` in the `dim_samples.external_ids` JSON blob, for example `"AsnicarF_2021"`. Together these cover ≈ 80 % of cMD samples. A short-prefix regex on sample IDs covers < 20 % and produces mostly noise categories. [src: pitfalls]

### Consequences for Clostridium scindens

The preliminary pooled Mann–Whitney analysis called [[entities/clostridium-scindens]] CD-enriched at log₂FC +2.67. That conflicted with its described protective role and ~79 % prevalence in healthy individuals. Compositional correction alone did not remove the enrichment, so strain heterogeneity and ecotype mixing stayed open. In the confound-free design the report attributes the enrichment to higher prevalence in IBD-cohort source studies than in healthy-cohort source studies. The report concludes that pooled relative-abundance Mann–Whitney is systematically under-sensitive for protective-species depletion, because of compositional bias and pooled-cohort heterogeneity. In the protective-species battery, raw Mann-Whitney mis-directed 4+ of 8 protective species, while CLR correction recovered them. *C. scindens* remains pooled-CLR CD↑. The report retracts its original claim that within-ecotype stratification resolves this, and uses a within-IBD-substudy CD-vs-nonIBD meta-analysis instead. [src: ibd_phage_targeting]

## Feature leakage in cluster-stratified testing

Clustering samples on taxon abundance and then testing the same taxa within clusters is selection-on-outcome confounding. Cluster membership is a function of the features being tested, so within-cluster effects are mechanically inflated for cluster-defining taxa. [src: ibd_phage_targeting, pitfalls] The within-cluster top-N list is largely the cluster definition itself. [src: pitfalls] The adversarial review found this in the NB04 within-cluster analysis. [src: discoveries] In NB04, K=4 LDA ecotypes were trained on MetaPhlAn3 species abundances and then tested within ecotype by CLR-Mann-Whitney on the same species matrix. NB04 reported a 33-species within-ecotype Tier-A list with effect sizes +0.5 to +3.0 CLR-Δ. [src: pitfalls]

The same leakage recurred in the v1.6 plan, which stratified pathway differential abundance by pathway-feature ecotype. The v1.6 plan's N14 dual-basis analysis also used a leakage-poisoned same-axis ecotype basis. [src: discoveries] The report names feature leakage in cluster-stratified DA (differential abundance) as a generalizable contribution. [src: ibd_phage_targeting] It extends the warning to enterotypes and to single-cell type-stratified DE, where clustering on expression then testing gene DE within cluster is the analog. [src: pitfalls] It proposes rebuilding ecotypes on a functional (pathway or KEGG) feature matrix to break the taxonomic-feature leakage. [src: discoveries]

### Measured size of the leakage

The NB04b held-out-species check used 5 random 50/50 species splits. It refit LDA on half A, retested half B, and compared the refit top-30 with the original top-30 ∩ half-B by Jaccard. The heuristic treats > 0.5 as leakage bounded and < 0.3 as leakage dominating. [src: pitfalls] Observed values were E1 = 0.230 and E3 = 0.064. [src: ibd_phage_targeting, pitfalls] Because the criterion fails in both ecotypes, the report says NB04's original within-ecotype Tier-A cannot be trusted directly. The report retracted the NB04 Tier-A list of 33 species (18 E1, 15 E3). [src: ibd_phage_targeting]

The leakage changed conclusions in both directions:
- NB04's nonsignificant *C. scindens* result inside ecotypes was a leakage artifact [src: ibd_phage_targeting, discoveries], which the report attributes to self-selection. [src: pitfalls] NB04 had used that call as the basis for "paradox resolved". [src: pitfalls] Leave-one-species-out refitting (per battery species, refit ecotypes on all other species, re-derive labels, retest the held-out species [src: pitfalls]) showed *C. scindens* CD↑ within both E1 and E3. [src: ibd_phage_targeting] The intervals were E1 CI +0.68, +0.87 [src: pitfalls] and E3 CI +1.13, +1.71. [src: pitfalls] The report retracts H2c, the paradox resolution. [src: ibd_phage_targeting]
- Of 18 original E1 candidates, 14 had negative within-substudy effects in an independent confound-free contrast, so they were ecotype markers rather than CD drivers. [src: ibd_phage_targeting] One summary states that all 14 E1 candidates passing filters (1) and (2) were negative. [src: discoveries] It attributes the apparent CD↑ to feature leakage and compositional bias compounding. [src: discoveries] The digest likewise says most NB04 Tier-A E1 candidates had negative within-study effects. [src: pitfalls]
- NB04 called *F. prausnitzii*, *R. hominis* and *L. eligens* CD↑ within E1 and E3. The confound-free analysis shows them CD↓. [src: ibd_phage_targeting] NB04's *C. scindens* "n.s." call is likewise contradicted. [src: ibd_phage_targeting]
- The report attributes the direction reversals to leakage plus pooled-cohort substudy × diagnosis confounding. [src: ibd_phage_targeting]

The classical engraftment pathobionts (donor 2708 → P1 → P2) point the other way. Under the confound-free design the report calls them unambiguously CD-enriched, opposite to NB04's within-ecotype reading. It retracts the NB04 narrative that they are ecotype markers, not CD drivers. It says the within-ecotype DA reversed their sign because HC and CD samples within each ecotype came from entirely different source studies. [src: ibd_phage_targeting] The retracted NB04 within-ecotype results were:

| Species | NB04 within-ecotype result |
|---|---|
| *M. gnavus* | E1 CD↓ −2.7, E3 CD↑ +1.6 [src: ibd_phage_targeting] |
| *E. lenta* | E1 CD↓ −2.4, E3 CD↓ −0.8 [src: ibd_phage_targeting] |
| *E. coli* | E1 CD↓ −1.8, E3 CD↓ −0.9 [src: ibd_phage_targeting] |
| *E. bolteae* | E1 CD↓ −1.6, E3 n.s. +0.6 [src: ibd_phage_targeting] |
| *H. hathewayi* | E1 CD↓ −1.4, E3 n.s. −0.1 [src: ibd_phage_targeting] |

See [[entities/mediterraneibacter-gnavus]], [[entities/eggerthella-lenta]] and [[entities/escherichia-coli]].

Method agreement does not fix this. CLR-MW and LinDA use the same ecotype-defined subsamples and share the selection-on-outcome bias, so bootstrap stability does not remove leakage. [src: ibd_phage_targeting] See [[entities/clr-based-differential-abundance-analysis]].

### Statistics replaced

The original target-set Jaccard of 0.14 was near the random-overlap baseline of ~0.10. The argument rested on an effect size without a reference distribution. The replacement gives observed Jaccard 0.104 against a permutation null (200 random-label permutations, mean 0.785 ± 0.054), with empirical p = 0.000. The report says H2b is supported at high confidence. The conclusion survives; the original statistic did not. The report retracts two of NB04's three headline claims, including H2c, that stratification resolved the *C. scindens* paradox. [src: ibd_phage_targeting]

## Within-study designs that repair both problems

The clean CD-effect estimate runs a within-study CLR-Δ or regression in each sub-study, then combines them by inverse-variance weighted meta-analysis. The report treats that meta-analysis as the benchmark for sanity-checking any pooled effect. Four cMD IBD sub-studies (HallAB_2017, LiJ_2014, IjazUZ_2017, NielsenHB_2014) each have ≥ 10 CD and nonIBD samples, with aggregate 242 CD / 369 nonIBD. [src: pitfalls]

The report's refinement is a within-ecotype × within-substudy design. Ecotype partitions the samples, and CLR-Δ is computed within each partition across sub-studies. The report asserts that this leaves no feature-leakage self-reference. It states that this design is structurally immune to leakage because its clustering and DA axes are disjoint. Its viability verdict is stored in `data/nb04e_option_A_viability.json`. [src: ibd_phage_targeting] Only the within-substudy CD-vs-nonIBD contrast is an independent evidence source. NB04d Tier-A gating therefore requires within-substudy concordance. [src: ibd_phage_targeting, discoveries] In NB04c, requiring both within-ecotype DA and an independent CD-vs-control contrast shrank Tier-A from 33 to 3 candidates. [src: pitfalls] Under this contrast *C. scindens* is CD↑ at +1.18 CLR-Δ, FDR (false discovery rate) 1e-8, with 4/4 sign-concordance across sub-studies. [src: ibd_phage_targeting]

The stricter test also removed a candidate. *Blautia wexlerae* does not replicate in the E3 × HallAB_2017 test (+0.25, FDR 0.80), so it leaves the NB04d rock-solid E3 set. The report reads the E1 clostridial Tier-A candidates as underlying ecology, not ecotype-marker artifacts, because the within-substudy meta-analysis controls the selection-on-outcome pattern. [src: ibd_phage_targeting]

The design is limited by cell sizes. It fails gracefully when substudy × ecotype × diagnosis cells are too small, and it reports which ecotypes are meta-viable, single-study-only or not viable. NB04e E1 is meta-viable across two sub-studies, whereas E3 is supported only by HallAB_2017. [src: ibd_phage_targeting] The report proposes the within-substudy analysis stratified by ecotype as the primary one, but says cells need ≥ 10 samples each and their availability needs checking. [src: discoveries] Three cells met the ≥ 10 CD and ≥ 10 nonIBD bar [src: ibd_phage_targeting]:

| Ecotype | Substudy | CD | nonIBD |
|---|---|---|---|
| E1 | HallAB_2017 | 67 | 41 [src: ibd_phage_targeting] |
| E1 | NielsenHB_2014 | 15 | 239 [src: ibd_phage_targeting] |
| E3 | HallAB_2017 | 22 | 31 [src: ibd_phage_targeting] |

E0 and E2 are not viable. They are healthy-cohort ecotypes with no nonIBD samples from IBD studies. [src: ibd_phage_targeting] The v1.6 plan inherited "4-substudy meta-viable" from NB04e without re-verifying the pathway data, which actually had 3+1. [src: discoveries]

The report also proposes leave-one-feature-out refitting for any feature whose DA call would drive a decision. Pathway-level clustering would define clusters on a functional matrix (KEGG pathways, MetaCyc, EC numbers) and then test taxonomic DA. That makes leakage structurally impossible. Rebuilding Pillar 1 on a functional feature matrix was flagged as future work, not performed. [src: pitfalls] See [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

### An environmental example

Within the NMDC study with batch fixed, eukaryotic fraction differs with vegetation (H=119.1, p=7.6×10⁻²¹) and with geography (H=310.4, p=2.4×10⁻⁴⁶). This is demonstrated for one soil study only and may not extend to aquatic or host-associated collections. Within-study control is also not randomized, because `env_local_scale` and geography may track sampling-campaign sub-batches. [src: euk_in_prok_correlates] See [[concepts/within-study-environmental-drivers-of-eukaryotic-dna-in-soil-metagenomes]].

A separate report, microbeatlas_metal_ecology, reads its PRJNA1084851 Track B results as within-study support for its core phylogenetic generalized least squares finding. [src: microbeatlas_metal_ecology]

## Review and detection

Two independent automated review runs found no critical issues in pre-repair NB04. An adversarial reviewer found 5 critical and 6 important issues, which NB04b and NB04c confirmed empirically. [src: ibd_phage_targeting] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

A permutation null in another project was read as ruling out chance exploitation of within-cluster category labels when ANI (average nucleotide identity) clusters are ecology-defined. [src: gc_ecotype_ecology]

## Open Directions

- Rebuild the ecotypes on a functional (pathway or KEGG) feature matrix to break the taxonomic-feature leakage. Then test whether the E1 and E3 conclusions hold.
- Count substudy × ecotype × diagnosis cells with ≥ 10 samples each before running the within-substudy stratified analysis as the primary one.
- Repeat the leave-one-feature-out refit for every cluster-defining taxon, not only *C. scindens*, to size leakage across the full candidate list.
- Extend the within-study design to the aquatic and plant-associated NMDC studies. This would test whether the vegetation and geography effect generalizes beyond soil.
- Use sampling-campaign identifiers, where they exist, to test whether the NMDC within-study effects survive control for sub-batches.
- Test whether the E3 result, supported by only HallAB_2017, replicates once another sub-study with enough E3 CD and nonIBD samples is available.
