---
type: "Concept"
description: "Whether ecotypes, metabolite clusters and classifiers stay stable across cohorts, methods and batches, and whether clinical proxies can substitute for metagenomic assignment."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/discoveries.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pitfalls.md"]
aliases: ["Cross-cohort portability and batch dominance in microbiome and metabolomic stratification", "Gut microbiome ecotype stability and cross-study reproducibility"]
---
# Cross-cohort and cross-method stability of microbiome ecotypes and metabolomic clusters

This page covers the stability of microbiome ecotypes, metabolite clusters and classifiers across cohorts, methods and batches, and whether clinical proxies can replace metagenomic assignment. Nearly all the evidence comes from one project, ibd_phage_targeting, as restated in the discoveries digest, the pitfalls digest and the project report. Taxonomic ecotypes were portable across cohorts, metabolomic clusters were not, and a clinical-variable classifier failed as a proxy for metagenomic projection. [src: discoveries] Some single metabolite themes did replicate between two cohorts, at sign-concordance levels that the report calls moderately above chance overall. [src: ibd_phage_targeting] A separate pair of AMR (antimicrobial resistance) reports agrees in direction on environment proxies. [src: amr_environmental_resistome, amr_strain_variation] Pooled-cohort designs also carry structural confounding that limits what cross-cohort contrasts can show. [src: pitfalls]

## Taxonomic ecotypes: portable but with limits

Taxonomic ecotypes were cross-cohort portable, but cross-method agreement was only moderate. K=4 LDA-GMM consensus (GMM is Gaussian mixture model) on 8,489 curatedMetagenomicData MetaPhlAn3 samples (5,333 HC and 3,156 IBD/other) gave four ecotypes. They align with published enterotype literature and separate disease from healthy samples. The selected ecotypes are E0 healthy, E1 Bacteroides2 disease, E2 Prevotella and E3 severe Bacteroides. [src: discoveries] The report describes the NB01b consensus K=4 framework as stratifying 8,489 cMD samples, 1,627 HMP2 samples and 23 UC Davis patients into E0 healthy-commensal, E1 Bact2-transitional, E2 Prevotella and E3 severe-Bacteroides clusters. All 23 UC Davis patients were projected onto the four-ecotype embedding through the report's synonymy layer. [src: ibd_phage_targeting] CD (Crohn's disease) and UC patients spread across E1 and E3, which gives a stratification signal. [src: discoveries] HMP2 skews more toward E1 than cMD's more balanced E1+E3 distribution, which the report suggests likely reflects recruitment of newly-diagnosed or milder IBD rather than flare-dominated severe disease. [src: ibd_phage_targeting] See [[entities/curatedmetagenomicdata]].

The report says the framework reproduces published enterotype structure with improved disease resolution between E1 transitional and E3 severe Bacteroides-dominant states. It maps E0, E1, E2 and E3 recognizably onto the Bacteroides, Prevotella and Ruminococcus enterotype framework, with E1 and E3 reflecting the Bacteroides2 low-cell-count dysbiosis signature documented in CD. E2, the Prevotella copri enterotype, has n = 920, P. copri at 28 % and F. prausnitzii at 6 %, and a diagnosis pattern of 16.9 % HC and about 0 % disease, described as non-Western healthy. [src: ibd_phage_targeting]

The report attributes this portability to MetaPhlAn3 abundances being unitless and sum-to-1 per sample, which normalizes across cohorts. It generalizes that compositional feature spaces (taxonomy, pathway fraction, MAG fraction) are usually portable as-is. An adversarial review nonetheless flagged 48.9 % cross-method agreement and no external replication for the ecotype framework. The framework remains usable for patient stratification, and NB02 H1b stands. [src: discoveries] The report concludes that the cross-study-variable framework is externally usable because projected ecotypes stratify disease and Tier-A replicates at 88 %. It also acknowledges real cross-study variance in the framework. [src: ibd_phage_targeting]

### Stability tests inside cMD

Internal and leave-one-substudy-out tests show the cluster boundaries are shaky. NB04d's internal stability stopping criterion failed, with bootstrap ARI 0.16 against a threshold of > 0.30. NB04f gave a mean LOSO ARI of 0.113 (range 0.000–0.282) and mean per-sample agreement of 55.0 % (range 16.9 %–85.5 %). Sub-studies differ: LifeLinesDeep (ARI 0.21, 85 % agreement) and HansenLBS (65 %) align well with the consensus, while AsnicarF (38 %) and VilaAV (17 %) do not. The report says part of this gap is the LDA-to-consensus disagreement baseline, because the NB01b LDA+GMM consensus had only 48.9 % cross-method agreement. [src: ibd_phage_targeting]

Refitting on disjoint features recovers the structure only in part. NB04g refit K=4 LDA on HUMAnN3 pathway features in 3,145 CMD_IBD samples, with ARI 0.113 against the taxon-based consensus ecotype and E1 agreement of 65 %. E2 agreement was 47.4 % (n=19). The report reads the E1 result as the meaningful one: the E1 taxon-ecotype is substantially recoverable from a disjoint pathway feature basis. This refit is within-disease only, because fact_pathway_abundance covers CMD_IBD but has no healthy-control pathway coverage. [src: ibd_phage_targeting]

The report separates framework stability from operational-claim replication. A project can have shaky cluster boundaries but robust cluster-specific findings, and it says that describes this project. It also treats ecotype calls as hard assignments of an underlying continuum, to be used as operational labels rather than biology, and it keeps soft probabilities for downstream use. The report lists LOSO ARI as an honest stability metric among its generalizable methodology contributions. [src: ibd_phage_targeting]

### Choosing K

LDA training perplexity and GMM BIC on CLR + PCA-20 were monotone with K and always preferred the largest K. Five-fold held-out perplexity gave the same monotone signal at about 8.5K samples, so it did not separate overfitting from real structure. [src: discoveries] The report notes that LDA held-out perplexity and GMM BIC decrease monotonically with K, as expected for flexible latent-factor models. Per-sample agreement between the two methods at K = 4 is 48.9 %. [src: ibd_phage_targeting] Cross-method ARI (adjusted Rand index) between LDA and GMM had peaks and valleys. The report argues that agreement marks real partitions rather than method artifacts. ARI peaked at K=7 (0.140) and K=4 (0.131). A parsimony rule (smallest K within 0.02 of the peak) chose K=4. The report recommends choosing K by strongest cross-method agreement rather than each model's own preference. [src: discoveries]

Ecotype divergence survived a permutation null, with p = 0.000 and observed Jaccard 0.104 versus null mean 0.785 ± 0.054. The report concludes the divergence is real but that NB04's effect-size framing used the wrong statistic. [src: discoveries]

## Metabolomic clusters: batch dominates

Pooling HMP2 and Franzosa metabolomics on a 122 m/z-bridge metabolite panel and clustering with PCA plus K-means K=4 gave clusters that separated completely by cohort, not diagnosis. [src: discoveries] Another statement of the same result gives the panel as 111 features. [src: ibd_phage_targeting] PC1 explained 79 % of variance and was essentially the cohort batch effect. [src: discoveries] It separated HMP2 (PC1 about +12) from Franzosa (PC1 about −5) cleanly. Cluster 1 held 58 subjects, all from HMP2, made up of 29 CD, 23 UC and 6 nonIBD. [src: ibd_phage_targeting] Cross-cohort LOSO (leave one substudy out) ARI was 0.000, against a taxonomic-ecotype LOSO baseline of 0.113. [src: discoveries, ibd_phage_targeting] The report therefore finds that NB09d does not support H3d-clust: metabolite-feature clustering did not improve cross-cohort stability over taxonomic clustering. [src: ibd_phage_targeting]

The report explains that metabolite clustering inherits absolute-intensity scale differences between LC-MS runs (different instruments, ionization tuning and solvent batches). It requires explicit batch correction before PCA and K-means. [src: discoveries, ibd_phage_targeting] Candidates are ComBat, SVA, RUV and within-method quantile normalization. It generalizes that absolute-intensity spaces (mass spectrometry, RNA-seq counts, protein abundance) are not portable without correction, and batch will dominate. Within-pooled bootstrap stability then measures batch reproducibility, not biological reproducibility. The failure is specifically about cross-cohort portability. Within-cohort metabolite ecotypes may still help within a single laboratory's pipeline. [src: discoveries]

Two limits apply to this null. The K=4 was imposed by the plan to match the taxonomic ecotypes, and the natural cluster count might be K=2, separating HMP2 from Franzosa. Metabolite-feature ecotype refitting is not a drop-in replacement for the taxonomic framework in this project's data scope, and it would need external batch-correction infrastructure. The project keeps taxonomic features as its primary ecotype basis. The report also names cohort-batch dominance of clustering for absolute-intensity multi-cohort modalities as a portable methodology contribution. [src: ibd_phage_targeting]

Pathway and metabolite directions can also differ without contradiction. The 06_polyamine_urea pathway theme was CD-DOWN (OR=0.42) in NB07 v1.8 §9. Polyamines as a metabolite class were CD-UP at OR=14.6 in NB09a §12, the largest theme-level metabolite effect in the project. [src: discoveries] The report contrasts the pathway-level CD-DOWN signal (OR=0.42) with the metabolite-level CD-UP HMP2 signal (OR=14.6). [src: ibd_phage_targeting] It says production capacity and steady-state pool size are different quantities, so disagreement is informative. [src: discoveries]

### Metabolite themes that replicate across cohorts

Despite the clustering failure, some chemical themes replicate in sign between HMP2 and Franzosa. NB09b matched 122 of 592 named HMP2 metabolites to a Franzosa peak, and 118 of 122 passed the Franzosa CD-versus-Control differential-abundance filters. The report calls overall 64 % sign concordance moderately above the 50 % chance baseline and the 9 strict replications firmly above chance. Three themes passed the ≥75 % threshold. [src: ibd_phage_targeting]

| Theme | Sign concordance | Direction and median Franzosa cliff |
|---|---|---|
| urobilin/porphyrin | 100 % | CD-DOWN, −0.747 [src: ibd_phage_targeting] |
| acyl-carnitines | 80 % | CD-up, +0.53 [src: ibd_phage_targeting] |
| long-chain PUFAs | 75 % | CD-up, +0.273 [src: ibd_phage_targeting] |
| lipid classes | 52 % (11 of 21 matched) | median Franzosa cliff −0.069 [src: ibd_phage_targeting] |
| secondary bile acids | 40 % | weaker cohort-aggregate signal [src: ibd_phage_targeting] |

For long-chain PUFAs, 12 metabolites matched, 12 were CD-up in HMP2, 9 were CD-up in Franzosa and 9 were sign-concordant. For lipid classes, 21 matched, 14 were CD-up in HMP2 and 4 in Franzosa. The urobilin effect is the project's strongest replicated effect and is interpreted as loss of bilirubin-reducing commensals across cohorts. The report says the bile-acid result is weaker than the NB09c paired sample-level evidence. [src: ibd_phage_targeting]

Polyamines could not be tested. The m/z bridge returned 0 polyamine matches and recovered none of the 9 polyamines behind the HMP2 OR=14.6 enrichment. The report attributes this to a low-mass HILIC-pos gap, so the HMP2 polyamine result stands as a single-cohort finding. [src: ibd_phage_targeting]

## Projection across classifiers

LDA on pseudo-counts is robust to the Kaiju-versus-MetaPhlAn3 mismatch, because nondetection does not force a projection coordinate. Under LDA, UC Davis Kuehl samples mapped to E0, E1 and E3 at 27 / 42 / 31 %, described as plausible. [src: discoveries] See [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]].

GMM on CLR + PCA was fragile. Kuehl detects only 54 % of training species, and 70 % of training species have no Kuehl detection. All 26 Kuehl samples projected to E3 at GMM confidence > 0.97, which the report calls an artifact. The report attributes this to CLR zero imputation with a small pseudocount, after which PCA places sparse vectors in one dominant Gaussian region regardless of biology. It recommends LDA, MMvec and similar methods as primary and CLR-based methods as advisory at best. [src: discoveries]

## Clinical proxies do not replace metagenomic assignment

A classifier using is_ibd, sex and age to predict K=4 ecotypes reached macro OvR (one-versus-rest) AUC 0.80 in 5-fold CV, above the 0.70 threshold. [src: discoveries] Applied to UC Davis patients, who were all IBD with is_ibd = 1 constant, it agreed with the NB02 metagenomic projection only 41 % of the time (9/22). It predicted E1 for 19/22 patients, because its dominant rule was IBD implying E1, the marginal mode. [src: discoveries, ibd_phage_targeting] The report says the classifier collapses to IBD → E1 because is_ibd dominates and is constant in the test cohort, so metagenomics remains required for patient-level ecotype assignment in an all-CD cohort. [src: ibd_phage_targeting] The AUC counted HC-versus-IBD separability, whereas the UC Davis task needed the harder separation of E1 transitional from E3 severe within IBD. [src: discoveries] The extended classifier's training subset was 702 E1, 959 E3, 3 E0 and 11 E2, effectively an E1-versus-E3 problem, and severity markers did not separate the two reliably. A trial that screens patients by ecotype would ideally use routine data, and H1c's nominal AUC meets that bar, yet the UC Davis translation shows the classifier cannot separate E1 from E3 without metagenomics. The report concludes that clinical-covariate-only assignment is not viable and that metagenomics remains required for UC Davis-type cohorts. [src: ibd_phage_targeting]

Training-cohort AUC is a weak proxy when a strong cohort-axis variable is constant in held-out patients. [src: discoveries] The report calls the finding that is_ibd dominates AUC but collapses on a single-cohort test a concrete instance of pooled-cohort confounding. [src: ibd_phage_targeting] It recommends testing on an independent cohort with that variable held fixed and treating agreement there as the translation-honest metric. [src: discoveries]

### Environment proxies in AMR reports

This is a different kind of proxy. Clinical-dominated species have 4.4× more AMR clusters than the environmental comparison group (mean 72.9 vs 16.4, MWU p = 2×10⁻¹⁸). [src: amr_environmental_resistome] Both environment classifiers in the strain-variation report agree in direction, with human-clinical isolates showing the highest AMR burden. [src: amr_strain_variation] See [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance]].

## Batch confounding beyond IBD

A report on eukaryotic fraction in prokaryotic metagenomes proposes two ways past a study-level batch confound. One is to import a many-study raw-read resource, or to compute eukaryotic fraction across a broader collection, for a properly powered cross-study analysis. The other is to extend the within-study design to aquatic and plant-associated NMDC studies, testing whether the vegetation/geography effect generalizes beyond soil. [src: euk_in_prok_correlates] See [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]].

The NMDC community metabolic ecology report has a similar single-study limit. All 33 Freshwater samples lacked paired NMDC metabolomics, so H1 is effectively soil-only and freshwater community-scale Black Queen dynamics are untested. The current H1 dataset is effectively single-study. The report proposes replication in additional NMDC studies with paired taxonomy and metabolomics, to test whether the leucine and arginine signals generalise beyond the current cohort. [src: nmdc_community_metabolic_ecology] See [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]].

## Structural confounding in pooled cohort contrasts

In the reported CMD_HEALTHY versus CMD_IBD comparison, no curatedMetagenomicData sub-study contains both CD and HC samples. Within ecotype-assigned CrohnsPhage samples (8,489 total), 45 sub-studies have ≥ 10 HC samples and 5 have ≥ 10 CD samples, but 0 have both. A pooled log_abundance ~ diagnosis + (1 | substudy) mixed model is therefore structurally unidentifiable, because substudy perfectly predicts diagnosis. On this design, statsmodels.mixedlm with lbfgs returns without error but yields no usable fixed-effect estimate. The report cites Vujkovic-Cvijin 2020 on structural confounding but says a standard random-effects model cannot adjust it in the pooled-cohort contrast. If a pooled CD-vs-HC effect must be reported, the report says to quote it as is, with a caveat that study, cohort, sequencing center and sample prep are all collinear with diagnosis. Four IBD sub-studies have both CD and nonIBD samples with ≥ 10 each: HallAB_2017, LiJ_2014, IjazUZ_2017 and NielsenHB_2014, with aggregate 242 CD / 369 nonIBD. [src: pitfalls]

Naming also splits cohorts. Pivoting on taxon_name_original or another string key can silently split the same species into non-overlapping rows when MetaPhlAn3 database vintages or cMD processing stages differ. In the CrohnsPhage mart, a naive pivot gave log₂FC ≈ 28 (≈ 2.68 × 10⁸ fold) for every renamed species, because one cohort's mean abundance collapsed to pseudocount. [src: pitfalls] See [[entities/crohnsphage-data-mart]].

## Leakage and repair of within-ecotype calls

The v2 preliminary report called C. scindens CD-enriched (log₂FC = +2.67) from pooled Mann-Whitney differential abundance, and the report identifies this as a false call. Proposed causes are a relative-abundance artifact from Ruminococcaceae loss, strain heterogeneity in bai operon carriage and ecotype mixing. Pre-computed ref_* tables are treated as starting points to verify, not ground truth. [src: discoveries] See [[entities/clostridium-scindens]].

The repair then corrected the within-ecotype analysis. In NB04, K=4 LDA ecotypes were trained on MetaPhlAn3 species abundances, then within-ecotype CD-vs-HC CLR-Mann-Whitney tests ran on the same species matrix. NB04 reported a 33-species within-ecotype Tier-A list with effect sizes +0.5 to +3.0 CLR-Δ [src: pitfalls], and had 33 candidates (18 E1, 15 E3) and marked the H2c paradox resolved. Within-substudy confound-free analysis directly contradicted that resolution. C. scindens is CD↑ (pooled CLR-Δ +1.18, FDR 1e-8, 4/4 sign concordance). Leave-one-out refitting showed it CD↑ in E1 and E3 once the test species was excluded from ecotype definition, so NB04's nonsignificant within-ecotype call was a leakage artifact. [src: discoveries] NB04 had called C. scindens nonsignificant within both ecotypes, the basis of its paradox-resolved claim. Under leave-one-species-out refitting it was CD-increased in E1 (CI +0.68, +0.87) and in E3 (CI +1.13, +1.71). The report attributes the earlier nonsignificant call to self-selection. [src: pitfalls] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

### Sensitivity analyses

The NB04b held-out-species sensitivity analysis used 5 random 50/50 species splits, refitting LDA on half A and testing half B, with Jaccard comparison of the refit top-30 against the original top-30 ∩ half-B. The heuristic treats Jaccard > 0.5 as leakage bounded and < 0.3 as leakage dominating. Observed Jaccard was 0.230 for E1 and 0.064 for E3. The NB04b leave-one-species-out analysis refitted ecotypes without each battery species, re-derived labels and retested the held-out species. [src: pitfalls]

### Filters and the shrunken Tier-A

NB04b and NB04c applied three evidence filters to each candidate. One required LinDA CD↑ with FDR < 0.10 in the same ecotype. Only the within-substudy meta-analysis was independent of the ecotype definition. [src: discoveries] NB04c gated within-ecotype Tier-A candidates with this confound-free within-substudy CD-vs-nonIBD stream. [src: pitfalls] None of the 18 E1 candidates passed all three. The report attributes the apparent CD↑ of the E1 candidates in within-ecotype differential abundance to compounded feature leakage and compositional bias. [src: discoveries] The 14 that passed filters 1 and 2 had negative effects under the confound-free contrast, so they are ecotype markers, not CD drivers. [src: discoveries, pitfalls] In E3, 3 of 15 candidates passed all three filters and were designated trustworthy Tier-A: Mediterraneibacter gnavus (within-substudy CD↑ +5.13, LinDA E3 +1.64), Flavonifractor plautii (+1.89, LinDA +2.91) and Blautia wexlerae (+0.91, LinDA +2.00). [src: discoveries] Requiring both within-ecotype differential abundance and an independent CD-vs-control contrast shrank Tier-A from 33 to 3 candidates. [src: pitfalls] Per-ecotype Tier-A fell from 33 candidates across E1 and E3 to 3 candidates, E3 only. E1 needs a reformulated approach before NB05. The repair applies to the next three Pillar 2 deliverables, including Tier-A scoring and cocktail draft preparation for UC Davis patients. [src: discoveries] See [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

### Proposed reformulations

The report proposes three approaches for E1. One is rebuilding ecotypes on a functional pathway or KEGG feature matrix to break taxonomic-feature leakage. Another is within-IBD-substudy CD-vs-nonIBD analysis stratified by ecotype, which needs substudy × ecotype × diagnosis cells with at least 10 samples each, and whose availability needs checking. The third is combining UC-vs-HC and CD-vs-HC as IBD-vs-control for power. [src: discoveries]

## Tensions

- Ecotype framework: the report holds the divergence is real (permutation p = 0.000) [src: discoveries] and usable for stratification. [src: discoveries] The adversarial review found 48.9 % cross-method agreement and no external replication [src: discoveries], and NB04d's bootstrap ARI of 0.16 missed its > 0.30 criterion. [src: ibd_phage_targeting]
- E1 candidates: the repair found none of the 18 E1 candidates passed all three filters. [src: discoveries] A separate statement says E1 Tier-A replicated in HMP2 at 88.2 % sign-concordance, with 45 / 51 candidates CD↑ in both cohorts. [src: ibd_phage_targeting] Both are stated as the report gives them, and the page does not reconcile them.
- Classifier: AUC 0.80 passed the threshold [src: discoveries], but agreement with metagenomic projection was 41 %. [src: discoveries]
- Projection: LDA gave plausible proportions [src: discoveries], while GMM on CLR sent all 26 samples to E3. [src: discoveries]
- Metabolite replication: individual themes replicated in sign across HMP2 and Franzosa [src: ibd_phage_targeting], yet clustering on the pooled panel separated by cohort with LOSO ARI 0.000. [src: discoveries, ibd_phage_targeting]

## Open Directions

- Rebuild ecotypes on a functional pathway or KEGG feature matrix to test whether this breaks taxonomic-feature leakage.
- Check substudy × ecotype × diagnosis cell sizes, then run within-IBD-substudy CD-versus-nonIBD analysis stratified by ecotype.
- Combine UC-vs-HC and CD-vs-HC as IBD-vs-control to gain power for E1.
- Repeat the metabolomic clustering after ComBat, SVA, RUV or within-method quantile normalization, and re-measure LOSO ARI against the 0.113 taxonomic baseline. Also test K=2 against the plan-imposed K=4.
- Replicate the K=4 ecotypes on an external cohort, to address the missing external replication.
- Find a way to bridge polyamines between HMP2 and Franzosa beyond m/z-only matching, to test the OR=14.6 finding in a second cohort.
- Repeat the E1 filter comparison against the HMP2 replication to find why the two results differ.
- Replicate the NMDC H1 analysis in additional studies with paired taxonomy and metabolomics, including freshwater samples.
