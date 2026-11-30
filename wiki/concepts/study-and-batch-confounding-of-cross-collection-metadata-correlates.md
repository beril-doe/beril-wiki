---
type: "Concept"
description: "Whether environment-metadata associations with a measured sample property survive when study/batch is held out; covers univariate versus out-of-study models and the recommended controls, not wet-lab mechanisms."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md"]
---
# Study and batch confounding of cross-collection metadata correlates

The clearest test of whether an environment–metadata association survives study/batch control is the NMDC eukaryotic-fraction analysis. There, a strong univariate environment signal vanished when whole studies were held out. [src: euk_in_prok_correlates] Other reports raise related batch concerns, but most give only warnings, plans or limits, not a leave-study-out test. The evidence is strongest for NMDC eukaryotic fraction and thinner elsewhere. See [[summaries/euk_in_prok_correlates__REPORT]] and [[entities/nmdc-integrated-collections]].

## The NMDC eukaryotic-fraction test case

The univariate signal is strong but confounded. Eukaryotic fraction differs across sample matrices (Kruskal–Wallis H=77.8, p=1.3×10⁻¹⁷), and all pairwise matrix contrasts are significant after BH-FDR (Benjamini-Hochberg false discovery rate). The report says each biome is ~80–100% nested within a single study, so this signal cannot be separated from study/batch. Ecosystem_type is not independent confirmation, because it reduces to the same three biomes (Soil, Freshwater, Roots) once Unknown is excluded. An earlier version that kept the Unknown bucket reported an inflated p≈10⁻⁵⁰. The report removed that result as a missingness artifact. [src: euk_in_prok_correlates]

Out-of-study prediction removes the signal. For euk_logit prediction, the study_id-only model has random-CV R² of 0.24, which the report calls the batch ceiling. The environment model has random-CV R² of 0.35. With out-of-study GroupKFold, the environment model drops to R² of −0.30. Environment plus sequencing metadata gives −0.39 under GroupKFold. [src: euk_in_prok_correlates]

The report concludes that environment explains no more variance than study_id alone. With whole studies held out, it does worse than predicting the mean. Out-of-study eukaryotic detection has AUC = 0.56, approximately chance. Adding platform and depth metadata does not help. A naive cross-collection regression would therefore report a strong but largely spurious, batch-driven association. The report says this qualifies Eisenhofer et al.'s cross-collection biome correlate, which it finds inseparable from study/batch within NMDC. It also concludes that metadata-correlate analysis of eukaryotic fraction is feasible only under batch control. [src: euk_in_prok_correlates] The within-study counterpart is in [[concepts/within-study-environmental-drivers-of-eukaryotic-dna-in-soil-metagenomes]].

## Related evidence from other reports

These reports raise batch or study concerns, with weaker or indirect evidence.

- In the metal ecology report, environmental prediction of community weighted mean (CWM) metal-gene density performs poorly in held-out geographic blocks. Mean CV RMSE is 11.89 (Block 0=19.37 to Block 3=6.20), comparable to the within-sample SD. [src: comprehensive_metal_ecology] See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]].
- In the IBD phage report, the within-pooled bootstrap ARI of 0.937 is misleading as stability evidence. It measures reproducible recovery of cohort-batch structure. [src: ibd_phage_targeting] Cohort-aggregate metabolite differential abundance is dominated by batch effects (primary BAs 57 % concord; secondary BAs 40 %). The report prefers within-HMP2 paired sample-level correlations as mechanism evidence. [src: ibd_phage_targeting]
- Under within-IBD-substudy Crohn's disease (CD) vs nonIBD contrasts, Clostridium scindens is CD-enriched at +1.18 CLR-Δ, FDR 1e-8, with 4/4 sign-concordance. [src: ibd_phage_targeting] The report retracted the earlier reading of engraftment pathobionts as ecotype markers. It attributes the sign reversals to healthy-control and CD samples coming from different source studies. [src: ibd_phage_targeting] E0 and E2 have no confound-free contrast, because no IBD sub-study supplies nonIBD controls there. [src: ibd_phage_targeting] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]] and [[entities/clostridium-scindens]].
- In the NMDC metabolic ecology report, 95% of H1 samples (125/131) come from nmdc:sty-11-r2h77870 and the other 6 from nmdc:sty-11-547rwq94. [src: nmdc_community_metabolic_ecology] Cross-study LC-MS protocol heterogeneity is therefore largely absent as a confounder for leucine and arginine. [src: nmdc_community_metabolic_ecology]
- The lignin enrichment study has no extraction or library-prep batch metadata, so batch effects cannot be formally assessed. [src: lignin_community_enrichment] See [[concepts/unmeasured-wet-lab-metadata-as-a-limit-on-contamination-correlates]].
- The metal resistance biogeography report plans to test whether the Atacama hotspot (OR=9.8) and USA clusters are single-study artefacts, by checking distinct sample_accession prefixes per hotspot. [src: metal_resistance_global_biogeography]

## Recommended controls

The euk_in_prok_correlates report states the central control. Cross-collection correlate analyses must control study/batch, for example by GroupKFold by study or within-study contrasts, or they will over-claim. Its inference is non-parametric (Kruskal–Wallis, Mann–Whitney with BH-FDR) or cross-validated gradient boosting with GroupKFold by study. [src: euk_in_prok_correlates] Other reports propose complementary controls:

- Use a study-aware mixed model or a sample-level permutation that respects study structure, in place of a per-sample rank test. [src: enigma_carbon_census_1]
- Add well/location-level random effects in ENIGMA contamination-gradient models. [src: enigma_contamination_functional_potential]
- Model study-level random effects when multi-study coverage is broader. [src: nmdc_community_metabolic_ecology]
- Analyse at the workflow_run_id level. NMDC pools many biosamples into 1,067/2,759 ReadbasedAnalysis runs, and biosample-level joins inflate n by pseudoreplication. [src: euk_in_prok_correlates]
- Break the batch confound with more studies, by importing a many-study raw-read resource or computing eukaryotic fraction across a broader collection. [src: euk_in_prok_correlates]

## Limits of the controls

Within-study control is not randomized. Environment and geography may track sampling-campaign sub-batches. The NMDC read-based taxonomy spans only ~9 studies, and one soil study contributes ≈43% of runs. The cross-study test is therefore under-powered, and the within-study result is shown for one soil study only. Pooled runs inherit metadata from a single representative biosample, MIN(biosample_id). The report calls the resulting label noise conservative, since it can only weaken associations, not manufacture them. [src: euk_in_prok_correlates]

## Open Directions

- Run the planned single-study-artefact check on the Atacama and USA hotspots, using distinct sample_accession prefixes per hotspot. This would show whether geographic hotspots survive study control.
- Repeat the GroupKFold-by-study versus random-CV comparison on a many-study resource, so that the generalization test is no longer under-powered.
- Refit the ENIGMA contrasts with study-aware mixed models or study-respecting permutation, and compare them with the current per-sample rank ranking.
- Repeat the leave-study-out comparison of environment and study_id for the metal-gene CWM models, to separate geographic-block failure from study failure.
