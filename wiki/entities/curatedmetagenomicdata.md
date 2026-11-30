---
type: "Dataset"
description: "Curated MetaPhlAn3 metagenome collection used to derive four gut ecotypes spanning health and disease."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pitfalls.md"]
aliases: ["CMD", "CMD_HEALTHY", "CMD_IBD", "cMD"]
---
# curatedMetagenomicData

This page covers curatedMetagenomicData (also CMD, cMD, CMD_HEALTHY, CMD_IBD), the MetaPhlAn3 metagenome collection used to derive four gut ecotypes. The report trained four reproducible IBD ecotypes on 8,489 of its samples. [src: ibd_phage_targeting] See [[summaries/ibd_phage_targeting__REPORT]], [[summaries/discoveries]] and [[summaries/pitfalls]].

## Key facts

- The collection pools samples across ≈ 51 source studies. [src: ibd_phage_targeting] Another digest describes it as bundling ~50+ published studies into CMD_HEALTHY and CMD_IBD buckets. [src: pitfalls]
- Every CMD_HEALTHY sample comes from a healthy-cohort study, such as LifeLinesDeep_2016, AsnicarF_2021, YachidaS_2019 and HansenLBS_2018. [src: pitfalls, ibd_phage_targeting]
- Every CMD_IBD Crohn's disease (CD) sample comes from an IBD-cohort study: HallAB_2017, VilaAV_2018, LiJ_2014, IjazUZ_2017 or NielsenHB_2014. [src: pitfalls, ibd_phage_targeting]
- The report trained ecotype models on 8,489 MetaPhlAn3 samples from fact_taxon_abundance (CMD_HEALTHY + CMD_IBD). It used LDA on pseudo-counts and a Gaussian mixture model (GMM) on centered log-ratio (CLR) + PCA-20, across K ∈ {2..8}. [src: ibd_phage_targeting]
- The 8,489 samples comprise 5,333 healthy controls (HC) and 3,156 IBD/other samples. [src: ibd_phage_targeting]

## The four ecotypes

K=4 LDA-GMM consensus gave four ecotypes. They align with published gut enterotype literature and separate disease from healthy samples. Healthy samples concentrate in E0 + E2 (84 % combined). [src: discoveries]

| Ecotype | n | Defining taxa | Sample composition |
|---|---|---|---|
| E0 Diverse commensal | 3,604 | F. prausnitzii 6.8 %, R. bromii 4.5 %, B. uniformis 4.6 %, P. vulgatus 4.4 % [src: ibd_phage_targeting] | 66.8 % of HC [src: discoveries, ibd_phage_targeting] |
| E1 Bacteroides2 transitional | 2,601 | P. vulgatus 9.8 %, B. uniformis 7.2 %, Phocaeicola dorei 3.5 % [src: ibd_phage_targeting] | 48 % CD, 58 % UC, 100 % T1D, 97 % T2D, 67 % nonIBD [src: discoveries, ibd_phage_targeting] |
| E2 Prevotella copri | 920 | P. copri 28 %, F. prausnitzii 6 % [src: ibd_phage_targeting] | 16.9 % HC, ~0 % disease (non-Western healthy) [src: discoveries, ibd_phage_targeting] |
| E3 Severe Bacteroides-expanded | 1,364 | P. vulgatus 14.2 %, B. fragilis 3.6 % [src: ibd_phage_targeting] | 50 % CD, 40 % UC, 67 % IBD acute, 38 % CDI, donor 2708 [src: discoveries, ibd_phage_targeting] |

CD and UC patients spread across E1 and E3 rather than sitting in one ecotype. The report calls this the patient-stratification signal for later within-ecotype analyses. The report reads the link between the Bacteroides2 ecotype and both metabolic disease (T1D, T2D) and IBD as echoing the broader "low-diversity disease state" hypothesis. This is an interpretation, not a test. [src: discoveries]

## Robustness limits

Ecotype alignment varies across sub-studies. LifeLinesDeep (0.21 / 85 % agreement) and HansenLBS (65 %) align well. AsnicarF (38 %) and VilaAV (17 %) do not. Refitting K=4 LDA on 2,000 top-variance HUMAnN3 pathways recovered the ecotypes only partly: ARI (adjusted Rand index) was 0.113 against the taxon-based consensus on 3,145 CMD_IBD samples. [src: ibd_phage_targeting] For wider context see [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

## Sub-study structure and confounding

Disease status is fully nested in source study. In the ecotype-assigned slice, 45 sub-studies have ≥ 10 HC and 5 have ≥ 10 CD, but none has both. [src: ibd_phage_targeting, pitfalls] A pooled CD-versus-HC mixed-effects model with a sub-study random effect is therefore structurally unidentifiable. statsmodels.mixedlm silently failed to converge on every battery species. [src: ibd_phage_targeting] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

The report's confound-free alternative is a within-IBD-sub-study CD-versus-nonIBD contrast. [src: ibd_phage_targeting] Four studies have ≥ 10 of each group (CD/nonIBD counts): [src: pitfalls]

- HallAB_2017: 89/73 [src: ibd_phage_targeting]
- LiJ_2014: 76/10 [src: ibd_phage_targeting]
- IjazUZ_2017: 56/38 [src: ibd_phage_targeting]
- NielsenHB_2014: 21/248 [src: ibd_phage_targeting]

The aggregate is 242 CD / 369 nonIBD. [src: pitfalls]

Sub-study resolution depends on where the label is stored. For IBD samples, participant_id such as CMD:HallAB_2017:SKST006 holds the sub-study in its middle colon-separated token. For HC samples, it sits under the "study" key of the dim_samples.external_ids JSON blob. Together these cover ≈ 80 % of samples. A short-prefix regex on sample IDs covers < 20 % and produces mostly noise categories. [src: pitfalls]

## External replication with HMP2

The Human Microbiome Project 2 (HMP2) MetaPhlAn3 profiles were pulled live from curatedMetagenomicData v3.18. They were not in the training set. The pull gave 1,627 samples, 130 subjects and 582 species, with 255/335 training-feature overlap after synonymy. The notebooks were NB04f, NB04g and NB04h. [src: ibd_phage_targeting]

For paired analysis, 468 of 546 HMP2 metabolomics samples (86 %) match cMD metagenomics samples by sample-ID code. They cover 106 diagnosed subjects (50 CD + 30 UC + 26 nonIBD). NB09c uses these 468 paired samples under plan v1.9's no-raw-reads scope. [src: ibd_phage_targeting]
