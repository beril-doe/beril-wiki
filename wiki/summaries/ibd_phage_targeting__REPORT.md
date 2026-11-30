---
type: "Summary"
description: "Summary of the project Metagenome-Prioritized Phage Cocktails for Crohn's Disease and IBD."
doc_type: "short"
full_text: "sources/ibd_phage_targeting__REPORT.md"
---
# Metagenome-Prioritized Phage Cocktails for Crohn's Disease and IBD

This report asks whether reproducible gut-microbiome ecotypes can be defined, UC Davis Crohn's disease (CD) patients placed on them, and ecotype-specific and per-patient pathobiont target lists derived for phage-cocktail design. Its main answer is that cohort-level cocktails will mismatch individual patients unless ecotype is known first. It declares all 5 pillars closed, with 31 notebooks in the final tally, after two adversarial reviews that caught 9 critical and 16 important methodological issues. Replication differs by ecotype. The E1 Tier-A list replicated in HMP2 at 88.2 % sign concordance, with 45 / 51 candidates CD-positive in both cohorts. The E3 Tier-A list of 40 candidates comes from a single study (HallAB_2017) and stays provisional, because HMP2 places only 10 of 130 subjects in E3 and cannot supply a second-study meta-analysis. Its iron and bile-acid mechanism lines rest on several analyses with stated limits, and its dosing rule rests on one patient. [src: ibd_phage_targeting]

## Key Findings

### Ecotypes are usable but not bit-reproducible
The report trained four ecotypes on 8,489 curatedMetagenomicData samples and placed all 23 UC Davis patients on them. Leave-one-substudy-out testing gave mean ARI (adjusted Rand index) 0.113, which fails the report's stability threshold, so the "four reproducible ecotypes" framing must be qualified. Per-sample agreement between the two training methods at K = 4 is 48.9 %. The report separates framework stability from operational replication. Cluster boundaries can be shaky while cluster-specific findings hold. The E1 Tier-A list replicated in HMP2 at 88.2 % sign concordance, and HMP2-projected ecotypes stratified diagnosis (χ² = 15.61, p = 0.016). Clinical covariates alone did not assign ecotypes. The two classifiers agreed with metagenomic calls for 41 % and 36 % of UC Davis patients, so metagenomics remains required. [src: ibd_phage_targeting]

### Rigor repair changed which target claims stand
The original within-ecotype analysis was substantially leakage-driven, with held-out-species Jaccard 0.230 for E1 and 0.064 for E3. The report retracted two of its three headline claims, including the C. scindens paradox resolution. Under a confound-free within-substudy design, five of the six engraftment pathobionts are CD-up. The report's four-criterion stopping rule had mixed results. The feature-leakage criterion failed for E1 and E3. The ecotype-specific Tier-A criterion was met, with 51 candidates in E1 and 40 in E3, although E3 had single-study support. The engraftment-pathobiont criterion was met at cohort level. The internal-stability criterion failed, with bootstrap ARI 0.16 against a threshold above 0.30. Ecotype-specific targeting survives a permutation test (observed Jaccard 0.104, empirical p = 0.000). E1 yields 51 Tier-A candidates from two sub-studies. E3 yields 40 candidates from one study and is provisional. NB05 scored 71 candidates and found 6 actionable targets. [src: ibd_phage_targeting]

### Mechanism evidence converges on iron and bile acids, with nulls
Iron/heme acquisition is the dominant CD-up pathway theme (OR 8.1, FDR 7e-6). Among actionable Tier-A species, only E. coli carries the iron-siderophore signature. The 44× odds ratio is partly inflated, and the strict interaction test was dropped. The report reads its paired sample-level correlations as direct confirmation of a CD bile-acid 7α-dehydroxylation deficit. Those paired data are 468 HMP2 samples with metabolomics and metagenomics. Bile-acid coupling cost replaced metabolic-coupling cost as the primary ecological annotation. Cross-feeding between a commensal anchor and pathobionts was not supported by paired data. Cohort-level metabolite clustering did not beat taxonomy (ARI 0.000 against 0.113). The serology hypothesis failed its strict threshold. One joint HMP2 axis (CC1) separates CD from non-IBD, and all 6 actionable species load CD-positive on it. This was a pilot, not a formal hypothesis test. [src: ibd_phage_targeting]

### Phage availability limits cocktail design
Three evidence layers agree that E. coli has phage options and that H. hathewayi and F. plautii are gaps. Only 2 of the 5 E1 module species have direct lytic phage options, so a pure phage cocktail is not feasible for E1 and the report requires a hybrid. [src: ibd_phage_targeting] For E. coli, a 5-phage cocktail covers 94.7 % of 188 strains. Concrete drafts exist for 14 of 23 patients (61 %). Highest-scored species H. hathewayi and M. gnavus have the weakest phage availability. [src: ibd_phage_targeting]

## Thesis and executive summary of the phage-cocktail report

The report asks whether reproducible ecotypes can be defined, UC Davis Crohn's disease (CD) patients assigned to them, and ecotype-specific and per-patient pathobiont target lists derived for phage-cocktail design. It reports that CD and ulcerative colitis microbiomes are heterogeneous, and that this heterogeneity partitions into reproducible ecotypes with distinct pathobiont signatures. Its main answer is that cohort-level cocktails will mismatch individual patients unless ecotype is known first. The report declares all 5 pillars closed. [src: ibd_phage_targeting] Limits are stated beside the results.

### A single dominant axis in joint species–metabolite space

The report describes CD at the gut-microbiome level as a single principal-direction phenomenon in joint species–metabolite space, not a many-axis manifold. The dominant cross-modality structure in HMP2 metagenomics and metabolomics is a canonical correlation pair with r = 0.96. [src: ibd_phage_targeting] On this axis:

- All 6 actionable Tier-A core pathobionts load CD-positive: H. hathewayi, M. gnavus, E. coli, E. lenta, F. plautii and E. bolteae. [src: ibd_phage_targeting]
- The commensals R. bromii, A. putredinis and L. eligens load CD-negative. [src: ibd_phage_targeting]
- Urobilin and secondary bile acids load CD-negative. [src: ibd_phage_targeting]
- Polyamines, long-chain PUFAs, fatty-acid amides described as ebf/ecf substrates, and E. coli-specific cadaverine load CD-positive. [src: ibd_phage_targeting]

A single composite axis stratifies CD from non-IBD subjects at cliff δ = +0.50 (p = 4×10⁻⁴). The report interprets its separate pathway, BGC, metabolomics, paired species–metabolite and co-occurrence module analyses as projections of this same axis. Two cross-corroborated 6-line narratives sit within it as orthogonal molecular sub-mechanisms. One is iron acquisition centred on E. coli AIEC (adherent-invasive Escherichia coli). The other is bile-acid 7α-dehydroxylation centred on F. plautii, E. lenta and E. bolteae. [src: ibd_phage_targeting]

### Phage targetability

The framework stacks literature curation (NB12), experimental susceptibility (NB13) and in-vivo phageome data (NB14). [src: ibd_phage_targeting] Evidence differs by species:

- **E. coli:** A 5-phage AIEC cocktail (DIJ07_P2 + LF73_P1 + AL505_Ev3 + 55989_P2 + LF110_P2) covers 94.7 % of 188 PhageFoundry-tested strains, the measured value in the NB13 section. [src: ibd_phage_targeting] The report classes it as clinical-trial-stage, with EcoActive as precedent. [src: ibd_phage_targeting]
- **E. lenta and E. bolteae:** Lytic-literature phages exist: PMBT5 and PMBT24. [src: ibd_phage_targeting]
- **M. gnavus:** Only temperate phage evidence exists, from 6 phages. [src: ibd_phage_targeting]
- **H. hathewayi and F. plautii:** Both are coverage-gap species [src: ibd_phage_targeting], with NB05 scores of 4.0 and 3.3. [src: ibd_phage_targeting]

INPHARED and IMG/VR external database queries remain the highest-priority follow-up. The report flags them and multi-cohort prospective validation as out-of-scope clinical-translation prerequisites. [src: ibd_phage_targeting]

### Per-patient cocktails in the UC Davis cohort

The framework profiles 23 UC Davis CD patients by ecotype, Montreal classification, calprotectin, medication and Kuehl_WGS Tier-A presence. Concrete cocktail drafts were produced for 14 of 23 patients (61 %). All 9 E1 patients carry the full Tier-A pathobiont module. A pure phage cocktail is not feasible for any E1 patient. The report proposes a 3-strategy hybrid [src: ibd_phage_targeting]:

1. Direct phage targeting of E. coli AIEC, E. bolteae (PMBT24) and E. lenta (PMBT5). [src: ibd_phage_targeting]
2. Alternative therapies: H. hathewayi GAG-degrading enzyme inhibitors and F. plautii bile-acid-binding co-therapy. [src: ibd_phage_targeting]
3. Limited or engineered M. gnavus approaches: lytic-locked phage engineering or a biochemical glucorhamnan-synthesis target. [src: ibd_phage_targeting]

F. plautii is present in 78 % of patients, including all 9 E1 patients. Its bile-acid-coupling cost is the dominant E1 design constraint. With its phage gap this is a double penalty, so the report deprioritizes it. E. coli is present in only 35 % of patients, much lower carriage than expected for an AIEC-canonical species. The NB13 5-phage cocktail is therefore potentially applicable to only about 8 of 23 patients, the E. coli-positive ones. This depends on AIEC strain resolution, since detectable E. coli is not confirmed AIEC, and on testing against patient isolates, since coverage was measured on PhageFoundry strains. [src: ibd_phage_targeting]

### Longitudinal check and dosing rules

Patient 6967 is the only UC Davis patient with biological-replicate samples at multiple timepoints. This patient shows E1→E3 ecotype drift across 2 visits, with M. gnavus expanding 14×, from 0.53 to 7.45 reads. The cocktail Jaccard between visits is 0.60. H. hathewayi, M. gnavus and E. lenta are shared, which the report calls the universal Tier-1 trio. E. bolteae and F. plautii are included only in the visit-1 cocktail, described as E1-specific. Both species are present at both visits: E. bolteae rises from 0.25 to 0.54 and F. plautii from 0.84 to 1.62. Patient 1112 technical replicates give Tier-A Spearman ρ = 1.000, read as Kaiju reliability across resequencing replicates. [src: ibd_phage_targeting]

The 5 state-dependent dosing rules (Novel Contribution #24) include re-testing ecotype every 3-6 months. F. plautii inclusion is E1-specific and dropped on E1→E3. E. coli inclusion is E3-specific, subject to AIEC strain detection. The universal Tier-1 trio is the backbone for any active-disease CD patient. M. gnavus qPCR is proposed as a cheap ecotype-state proxy, where a 5-fold change triggers a full ecotype re-test. The workflow runs from ecotype assignment to an ecotype-specific cocktail, then 3-6 month follow-up with calprotectin, qPCR and a decision tree. NB17 adds a master table, a target decision matrix and a 4-phase roadmap. The project has 31 notebooks and 24 numbered Novel Contributions. [src: ibd_phage_targeting]

### Rigor repair and replication

The original NB04 analysis was superseded by a seven-notebook pipeline after an adversarial review found 5 critical and 6 important issues that two standard reviews missed. NB04b–e did the rigor repair; NB04f–h tested leave-one-study-out stability, feature leakage and HMP_2019_ibdmdb external replication. The rigor-controlled E1 Tier-A set replicates at 88.2 % sign concordance on HMP2 (45 of 51 E1 Tier-A candidates), though the ecotype framework itself has real cross-study variance. E3 remains provisional because HMP2 has too few E3 subjects for a second-study meta-analysis. The generalizable pitfalls are cMD substudy-nesting and feature leakage in cluster-stratified differential abundance. [src: ibd_phage_targeting]

## Ecotypes, Tier-A pathobiont targets and mechanism evidence

The report's central question was whether ecotype-specific and per-patient pathobiont target lists can be derived for rational phage-cocktail design. It reports a project-internal answer that is robust across pathway, BGC, metabolite, strain, serology, phage-evidence and per-patient longitudinal evidence streams. The completed project contains 31 notebooks across Pillars 1–5, and it underwent two adversarial reviews that caught 9 critical and 16 important methodological issues. All 5 pillars are declared closed; only out-of-scope Pillar-4-followup external-database queries remain. [src: ibd_phage_targeting]

### Ecotypes

The NB01b consensus K=4 framework stratifies 8,489 cMD samples, 1,627 HMP2 samples and 23 UC Davis patients into four clusters: E0 healthy-commensal, E1 Bact2-transitional, E2 Prevotella and E3 severe-Bacteroides. The report describes four operational IBD ecotypes from 8,489 cMD MetaPhlAn3 samples, with H1a directionally supported. These ecotypes carry real cross-study variance: NB04f leave-one-substudy-out testing gave mean ARI 0.113 (range 0.000–0.282), which fails the >0.30 stability threshold. The "four reproducible ecotypes" wording therefore needs that qualification. [src: ibd_phage_targeting]

The UC Davis H1b test gave χ² p=0.019. The framework also replicated externally on HMP2 (NB04h projection). HMP2 projection confidence had median maximum LDA posterior 0.861, with 80.4 % of samples above a maximum posterior of 0.70. Subject-level ecotype stratified CD, UC and nonIBD diagnosis with χ² = 15.61, p = 0.016. HMP2 also gave 88.2 % E1 Tier-A external replication. [src: ibd_phage_targeting]

The H1c clinical-covariate classifier passed AUC 0.80 in cross-validation. It reached only 41 % agreement with metagenomics on UC Davis, so the report concludes that metagenomics remains required. [src: ibd_phage_targeting]

The H3d-clust test failed. Taxonomic-feature ecotypes therefore remain the primary clinical-translation basis, because metabolite-feature ecotypes require external batch correction. [src: ibd_phage_targeting]

### Six Tier-A targets

NB05 yields six actionable Tier-A targets. Their scores are in the table. The NB17 matrix adds ecotype membership, bile-acid (BA) cost, phage tier, UC Davis prevalence and priority. [src: ibd_phage_targeting]

| Species | NB05 score | Ecotype membership | BA cost | Phage tier | UC Davis prevalence | Priority |
|---|---|---|---|---|---|---|
| H. hathewayi | 4.0 | E1+E3 | none | GAP | 83 % | Tier-1 phage GAP; INPHARED/IMG-VR query priority [src: ibd_phage_targeting] |
| M. gnavus | 3.8 | E1+E3 | none | temperate-only | 91 % | Tier-1 limited; lytic-locked engineering or a biochemical glucorhamnan target [src: ibd_phage_targeting] |
| E. coli | 3.6 | E3-specific | none | clinical-trial | 35 % | Tier-1 with strain resolution; NB13 5-phage cocktail; AIEC diagnostic required [src: ibd_phage_targeting] |
| E. lenta | 3.3 | universal Tier-1 | moderate | lytic (PMBT5) | 70 % | Tier-2; PMBT5 with BA monitoring [src: ibd_phage_targeting] |
| F. plautii | 3.3 | E1-specific | HIGHEST | GAP | 78 % | Tier-2 deprioritize; triple penalty; UDCA/BA-binding co-therapy [src: ibd_phage_targeting] |
| E. bolteae | 2.8 | E1+E3 | moderate | lytic (PMBT24) | 83 % | Tier-2; PMBT24 with BA monitoring [src: ibd_phage_targeting] |

The matrix shows that score alone does not set priority. H. hathewayi and F. plautii are the two Pillar-4 GAP species. They are not the two highest-scored species: by NB05 score the top pair is H. hathewayi (4.0) and M. gnavus (3.8). The report's own sentence calling H. hathewayi and F. plautii the two highest-scored is a slip that the ranked scores contradict. E. coli has the most complete phage precedent but is the rarest target in UC Davis, at 35 % carriage. M. gnavus is near-universal but has only temperate phage options. The report recommends deprioritizing F. plautii despite its NB05-actionable status. It converts "Tier-A score = phage target priority" into a multi-attribute decision framework. [src: ibd_phage_targeting] See [[entities/flavonifractor-plautii]], [[entities/mediterraneibacter-gnavus]], [[entities/eggerthella-lenta]] and [[entities/escherichia-coli]].

### Mechanism narratives

The report builds two cross-corroborated 6-line mechanism narratives, each with six independent evidence streams. Iron acquisition in the E. coli AIEC subset has OR=8.1 for pathway evidence and OR=44 for BGC evidence. Bile-acid 7α-dehydroxylation rests on a substrate-product signature at paired-sample level for F. plautii, E. lenta and E. bolteae. Pillar 3 produced these two narratives, cross-cohort replication on 3 themes and a multi-omics joint factor pilot. [src: ibd_phage_targeting]

All Pillar 3 narratives collapse into one multi-omics joint factor, NB07d CC1, with canonical r=0.96 and CD-vs-nonIBD cliff=+0.50. The report interprets this CCA result as confirmation that per-modality analyses converge on the same biology. Its final thesis calls Crohn's disease at the gut-microbiome level a single principal-direction phenomenon (NB07d CC1 r=0.96). Within it, 6 actionable Tier-A pathobionts and the 2 mechanism narratives define a state-dependent hybrid-cocktail design framework. That framework includes concrete per-patient drafts for 14 of 23 UC Davis CD patients. [src: ibd_phage_targeting]

NB09b replicated three metabolite signatures from HMP2 to Franzosa at ≥75% sign-concordance. Urobilin is CD-DOWN, read as loss of bilirubin-reducer commensals. Acyl-carnitines are CD-up. Long-chain PUFAs are CD-up and described as inflammatory eicosanoid precursors. [src: ibd_phage_targeting]

The per-target cocktail-design profile distinguishes iron/AIEC-mediated from other CD specialization, bile-acid coupling cost, and species-abundance-mediated from strain-content-mediated mechanisms. The H3a-new shared-environment reframing sharpens the "metabolic-coupling cost" annotation into a more rigorous "bile-acid coupling cost" annotation. [src: ibd_phage_targeting]

### Hypothesis verdicts and methods

All 8 H3 sub-hypotheses were tested with 12 notebooks. The verdict score is 5 SUPPORTED, 1 PARTIALLY SUPPORTED, 2 PARTIAL (single-cohort caveat) and 1 NOT SUPPORTED. [src: ibd_phage_targeting]

Pillar 2 superseded NB04 with the rigor-repair notebooks NB04b+c+d+e. It added LOSO stability, pathway-feature refitting, HMP2 external replication, Tier-A scoring and per-ecotype co-occurrence networks. The NB04e within-IBD-substudy CD-vs-nonIBD meta-analysis design resolves the feature-leakage and substudy-confounding pitfalls of pooled-cohort differential abundance. [src: ibd_phage_targeting]

The report names these generalizable methodology contributions:
- cMD substudy-nesting unidentifiability [src: ibd_phage_targeting]
- feature leakage in cluster-stratified differential abundance [src: ibd_phage_targeting]
- LOSO ARI as an honest stability metric [src: ibd_phage_targeting]
- pool ≠ flux for pathway versus metabolite differential abundance [src: ibd_phage_targeting]
- multi-line cross-corroboration as a portable rigor pattern [src: ibd_phage_targeting]
- cohort batch dominating clustering for absolute-intensity multi-cohort modalities [src: ibd_phage_targeting]

## Per-patient cocktail design, phage evidence and clinical-translation roadmap

The report's final synthesis (NB17) consolidates Pillars 1–5 into three clinical-translation artifacts. The immediate phase of its roadmap delivered 23 patient cocktail drafts. The report also gives a phased roadmap with a 4-phase structure. Concrete cocktail drafts are reported for 14 of 23 patients (61 %), and a pure phage cocktail was not feasible for E1. [src: ibd_phage_targeting]

### Per-patient cocktail design: what NB17 delivers
NB17 consolidates Pillars 1–5 into three artifacts that make up the project's clinical-translation deliverable. One is a per-patient master table for all 23 UC Davis CD patients. It combines NB02 ecotype, Montreal classification, calprotectin, medication, Tier-A presence, design category, cocktail strategy and longitudinal status. Another is a target decision matrix for 6 actionable Tier-A targets across 5 attributes (NB05 score, ecotype membership, BA-coupling cost, mediation mode, phage tier), which maps each target to a final priority class. The report also lists a 4-phase clinical-translation roadmap. NB17 builds on the phage-evidence stack from NB12 (curated literature), NB13 (PhageFoundry susceptibility data) and NB14 (HMP2 in-vivo phageome data). INPHARED and IMG/VR external database queries remain future work in the near-term roadmap. [src: ibd_phage_targeting]

### Strategy assignments
Concrete cocktail drafts cover 14 of 23 patients (61 %). Separately, 12 quiescent patients (calprotectin below 250 or unmeasured) get the same Tier-A panel as a "reserve for flare" rather than an active cocktail. [src: ibd_phage_targeting] The assignments are:

| Strategy | Patients | Content |
|---|---|---|
| Reserve for flare (category C) | 12 | No active cocktail; calprotectin monitoring plus M. gnavus qPCR [src: ibd_phage_targeting] |
| E1 hybrid 3-strategy, no E. coli | 4 | PMBT24, PMBT5, alternatives for H. hathewayi, F. plautii and M. gnavus, and UDCA/BA-binding [src: ibd_phage_targeting] |
| E0 limited (priority targets are GAP or temperate-only) | 4 | Limited cocktail; consider non-phage strategies [src: ibd_phage_targeting] |
| E1 hybrid 3-strategy, full, with E. coli AIEC | 1 | NB13 5-phage E. coli cocktail, PMBT24, PMBT5, alternatives and UDCA [src: ibd_phage_targeting] |
| E3 focused, with E. coli | 1 | NB13 5-phage E. coli cocktail, PMBT5 and alternatives [src: ibd_phage_targeting] |
| State-dependent dosing | 1 | Patient 6967: the cocktail rebalances on E1↔E3 ecotype shifts [src: ibd_phage_targeting] |

### Design constraints
A pure phage cocktail was not feasible for E1, which needs a 3-strategy hybrid. F. plautii bile-acid (BA) cost is the dominant E1 design constraint. E. coli occurred in only 35 % of the cohort. [src: ibd_phage_targeting] See [[entities/flavonifractor-plautii]] and [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

### State-dependent dosing
Patient 6967's longitudinal E1 ↔ E3 shift in NB02 is the central per-patient-stability test for whether dosing should be state-dependent. The report states that this drift was validated, with a 14× expansion of M. gnavus. It also states that 5 state-dependent dosing rules were established (Novel Contribution #24). The mid-term roadmap proposes expanded longitudinal sampling beyond patient 6967. [src: ibd_phage_targeting]

### Phage evidence
Pillar 4 used NB12, NB13 and NB14 to produce a 3-layer phage-evidence stack. NB13 yielded a 5-phage E. coli cocktail that covers 94.7 % of 188 PhageFoundry-tested E. coli strains. [src: ibd_phage_targeting] These strains are not explicitly annotated as AIEC versus commensal. [src: ibd_phage_targeting] The gut-anaerobe Tier-A phage-coverage gap was confirmed across all 3 evidence layers. [src: ibd_phage_targeting] The E0 patients' priority targets are phage gaps (GAP) or temperate-only, and non-phage strategies are considered for them. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

### Clinical-translation roadmap
The roadmap has four phases. The immediate phase is already delivered: 23 patient cocktail drafts, F. plautii BA-cost annotation, 4-category stratification, and 5 state-dependent dosing rules plus a clinical workflow. [src: ibd_phage_targeting]

- **Near-term (6–12 months):** INPHARED and IMG/VR external database queries for three gut-anaerobe lytic-phage coverage gaps, an AIEC strain-resolution diagnostic, and M. gnavus qPCR validation. The roadmap's own wording is "3 GAP species". The report's target decision matrix assigns GAP to H. hathewayi and F. plautii and temperate-only to M. gnavus, so the three gaps are those two GAP species plus lytic alternatives for M. gnavus. [src: ibd_phage_targeting]
- **Mid-term (12–24 months):** a targeted qPCR ecotype panel, a per-patient bile-acid panel, a multi-cohort serology meta-analysis, and expanded longitudinal sampling beyond patient 6967. [src: ibd_phage_targeting]
- **Long-term (24+ months):** a hybrid 3-strategy cocktail clinical pilot, lytic-locked phage engineering for M. gnavus, and GAG-degrading enzyme inhibitor screening for H. hathewayi. [src: ibd_phage_targeting]

## Ecotype framework stability, leakage and study confounding

The report's ecotype framework is more stable in its cluster-specific findings than in its cluster boundaries. Cluster boundaries vary across studies and feature bases, yet the NB04e E1 Tier-A result replicated on HMP2. Follow-up analyses found substantial feature leakage in the original NB04 within-ecotype result. They also addressed study confounding through a within-ecotype × within-substudy design. [src: ibd_phage_targeting]

### Framework stability versus operational replication

The report's four-ecotype IBD framework on 8.5 K samples reproduces published enterotype structure. It adds disease resolution between E1 (transitional) and E3 (severe Bacteroides-dominant) states. [src: ibd_phage_targeting]

Bootstrap 80 %-subsample ARI (adjusted Rand index) in NB04b was 0.13–0.17. LOSO ARI across 8 independent sub-studies in NB04f was 0.00–0.28, with mean 0.113. The report says this reveals per-substudy variation that bootstrap masks. [src: ibd_phage_targeting]

NB04f and NB04g show real cross-study and cross-feature-basis ecotype variance. NB04h still replicated the NB04e E1 Tier-A at 88.2 % sign concordance on HMP2, with high projection confidence. The 88.2 % figure is an E1 result, and this section does not report an HMP2 replication for E3. [src: ibd_phage_targeting]

The report concludes that framework stability and operational-claim replication are distinct properties that need separate tests. It describes the project as having "shaky cluster boundaries but robust cluster-specific findings", and says NB05 should operate on those findings. [src: ibd_phage_targeting]

In the Kaiju-to-MetaPhlAn3 projection, LDA is robust and CLR+GMM is fragile. [src: ibd_phage_targeting]

### Feature leakage

Clustering samples by taxon abundance and then running differential abundance (DA) on the same taxa within clusters is selection-on-outcome confounding. It mechanically inflates within-cluster effect sizes for cluster-defining taxa. The report proposes two ways to detect this leakage: held-out-species sensitivity, where Jaccard > 0.5 means leakage is bounded, or leave-one-species-out refitting. [src: ibd_phage_targeting]

NB04b measured E1 Jaccard 0.230 and E3 Jaccard 0.064. The report says this confirmed that the original NB04 within-ecotype Tier-A was substantially leakage-driven. [src: ibd_phage_targeting]

### Study confounding

In the ecotype-assigned curatedMetagenomicData slice, 45 sub-studies have ≥ 10 HC samples and 5 have ≥ 10 CD (Crohn's disease) samples, but zero have both. A pooled CD-versus-HC mixed-effects model with a substudy random effect is therefore structurally unidentifiable. `statsmodels.mixedlm` silently failed to converge on every battery species. The confound-free alternative is the within-IBD-substudy CD-versus-nonIBD contrast, and 4 curatedMetagenomicData studies carry both groups. [src: ibd_phage_targeting]

NB04e's within-ecotype × within-substudy meta-analysis addresses both problems at once. The clustering axis and the DA axis are disjoint, which removes feature leakage. Within-substudy contrasts carry no study-level variation, which removes study confounding. The design has a limit. It fails when substudy × ecotype × diagnosis cells are too small, and it reports which ecotypes are meta-viable, single-study-only or not viable. [src: ibd_phage_targeting]

### Review process

Two independent `/berdl-review` runs on the pre-repair NB04 concluded "no critical issues". An adversarial reviewer with explicit "find flaws" framing caught 5 critical and 6 important issues, all empirically confirmed by NB04b and NB04c. [src: ibd_phage_targeting]

### Methods the report proposes

- Cross-method ARI as a K-selection criterion when per-method fit decreases monotonically with K. [src: ibd_phage_targeting]
- The OvR-AUC versus per-patient agreement gap as a diagnostic of classifier-utility overstatement when a cohort-axis variable dominates features. [src: ibd_phage_targeting]
- A project-wide synonymy layer as a reusable artifact for multi-cohort microbiome work. [src: ibd_phage_targeting]

See also [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]] and [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

## Pathobiont mechanisms, bile-acid and iron axes, and metabolomic replication

The report found that pathobiont ecology in Crohn's disease (CD) runs along a few coherent axes: iron acquisition, bile-acid 7α-dehydroxylation, and a single joint species–metabolite direction in HMP2. Its first cross-feeding cost annotation did not survive paired testing. [src: ibd_phage_targeting]

### Pathway categorization and iron acquisition

On the same data and the same differential-abundance pipeline, a regex scheme on pathway names categorized 44/409 pathways in 7 themes and gave H3a (b) "FAIL — degenerate". A curator-validated MetaCyc class hierarchy from ModelSEEDDatabase categorized 514/575 pathways in 12 themes and gave "SUPPORTED", with iron/heme acquisition an 8.1× enriched dominant theme. The report describes AIEC (adherent-invasive Escherichia coli) iron acquisition as the dominant CD pathobiont specialization. It cites five independent evidence streams at three analytical granularities: literature-MIBiG lookup, sample-level pathway × species correlation, cohort-level pathway-class enrichment, sample-level pathway × species co-variation, and genomic biosynthetic gene cluster content. It frames this as a six-line convergence narrative: NB05, NB07a, NB07 v1.8, NB07c, NB08a and AIEC literature. [src: ibd_phage_targeting]

### Co-clustering, cross-feeding and the revised cost annotation

NB06 H2d showed pathobionts co-cluster in single CD-specific modules. NB07c found strong positive species-level coupling between non-pathobiont module anchors and the pathobiont set. The anchor named was Anaerostipes caccae, described as the only genuine butyrate producer, and the coupling was consistent with cross-feeding. The report first proposed a per-target ecological-cost annotation, because depleting pathobionts might incidentally remove anti-inflammatory commensals through loss of substrate. It then replaced this with bile-acid coupling cost as the primary Pillar 4 ecological annotation (NB09c §13). [src: ibd_phage_targeting]

The reason is a null result. NB09c's paired sample-level test did not identify a metabolic intermediate supporting cross-feeding: lactate had opposite signs for A. caccae and the pathobionts, and there were only 7 strict triangles in total. [src: ibd_phage_targeting]

### Bile-acid 7α-dehydroxylation axis

NB09c identifies the bile-acid 7α-dehydroxylation network as the dominant per-target ecological-cost axis. F. plautii, E. lenta and E. bolteae carry active 7α-dehydroxylation activity in HMP2 paired samples. The report predicts that phage targeting of these species would shift the bile-acid pool toward inflammatory primary tauro-conjugated forms. It describes this as a second six-line convergence narrative: NB07b F420-pathway, NB09a tauro-muricholate, NB09c paired correlation, NB05 actionable status, Franzosa 2019, and Devlin/Fischbach mechanism literature. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]] and [[entities/flavonifractor-plautii]].

Cohort-aggregate bile-acid differential abundance was weaker than the NB09c paired evidence, with primary concordance 57 % and secondary 40 %. The report treats these as different evidence streams, so one can be weaker without invalidating the other. [src: ibd_phage_targeting]

### Strain-adaptation null for Flavonifractor plautii

NB10a found zero FDR<0.10 strain-adaptation genes among 3,245 F. plautii genes tested in Kumbhari. This held even though F. plautii has a confirmed species-level CD association and active 7α-dehydroxylation evidence. The report reads the null as showing that the CD association depends on how much F. plautii is present, not on which strain dominates. It hypothesizes that the activity is encoded by core bai-operon genes present in essentially all strains. It predicts that phage targeting of such species would predictably deplete the encoded activity, with no within-species gene-content escape route. [src: ibd_phage_targeting]

### Polyamines: pool versus flux

The polyamine/urea theme was CD-DOWN at pathway level (OR=0.42, biosynthesis flux). Polyamines as a metabolite class were CD-UP at OR=14.6, the largest theme-level effect in the metabolomics analysis. The report states that pool and flux measurements are not interchangeable. [src: ibd_phage_targeting]

### Metabolomic pooling and cross-cohort replication

Pooling HMP2 and Franzosa metabolomics on a 111-feature m/z bridge, then clustering with PCA plus K-means K=4, gave clusters that separated completely by cohort, not diagnosis. PC1 explained 79 % of variance and was essentially a cohort batch effect. Cross-cohort leave-one-study-out ARI (adjusted Rand index) was 0.000, well below the 0.113 taxonomic-ecotype baseline. [src: ibd_phage_targeting]

The report attributes the portability of taxonomic ecotypes to MetaPhlAn3 relative abundances being unitless and sum-to-1 per sample. Metabolite clustering needs explicit ComBat/SVA/RUV batch correction. Within-pooled bootstrap stability is misleading here, because it measures batch reproducibility, not biological reproducibility. [src: ibd_phage_targeting] See [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

NB09b replication from HMP2 to FRANZOSA_2019 used an m/z bridge at ±0.005 Da. It established 9 strict and 3 theme-level replications. [src: ibd_phage_targeting] Three chemical-class themes passed the ≥75 % sign-concordance threshold:

| Theme | Concordance | Direction |
|---|---|---|
| Urobilin/porphyrin | 100 % | CD-DOWN [src: ibd_phage_targeting] |
| Acyl-carnitines | 80 % | CD-up [src: ibd_phage_targeting] |
| Long-chain PUFAs | 75 % | CD-up [src: ibd_phage_targeting] |

The urobilin signal had a median Franzosa cliff of −0.747, the strongest replicated effect in the project. The report interprets it as loss of bilirubin-reducing commensals across cohorts. [src: ibd_phage_targeting]

### Joint species–metabolite axis

A single CCA canonical pair on HMP2 paired taxonomy and metabolomics (CC1) had r=0.96 and a CD-versus-nonIBD cliff of +0.50, p=4e-4. It recovered the separately developed iron, bile-acid, polyamine, PUFA and urobilin signatures in one joint axis. On this axis all 6 actionable Tier-A core species load CD-positive. Urobilin and secondary bile acids load CD-negative. Polyamines, PUFAs, fatty-acid amides, sphingolipids, cadaverine and N-acetylputrescine all load CD-positive. The report concludes that the CD-versus-nonIBD state in HMP2 is a single principal direction, not a many-axis manifold. It adopts CC1 as the operational definition of CD biology in HMP2 for cocktail design and clinical translation. [src: ibd_phage_targeting]

## Phage evidence stack and cocktail design for Crohn's patients

The report's phage evidence points to a hybrid cocktail for the E1 pathobiont module in Crohn's disease (CD) patients, not a phage-only one. Three evidence layers agree on which pathobionts have phage options, and the per-patient design for 23 UC Davis CD patients shows that only some targets of the E1 module can be hit by lytic phage. The report notes that pure phage cocktails can work for Enterobacteriaceae-dominated dysbiosis. The longitudinal dosing rule rests on one patient (n=1) and is a hypothesis for prospective validation. [src: ibd_phage_targeting]

### Three-layer phage evidence

The report built three independent phage-evidence layers: curated literature (NB12), experimental susceptibility from [[entities/phagefoundry]] (NB13; 96 phages × 188 E. coli strains × 17,672 pairs), and in-vivo phageome data from HMP2 (NB14; 630 samples). The layers converge per target. [[entities/escherichia-coli]] shows phage availability across layers, while Hungatella hathewayi and [[entities/flavonifractor-plautii]] are coverage gaps in all of them. The report treats literature curation, host-range data and in-vivo phageome observation as each necessary and none sufficient for any phage-cocktail design. [src: ibd_phage_targeting]

### Per-patient cocktails and the E1 module

All 9 E1 patients among the 23 UC Davis CD patients carried the full 5-species Tier-A module: H. hathewayi, F. plautii, Enterocloster bolteae, Eggerthella lenta and Mediterraneibacter gnavus. Only 2 of the 5 have direct lytic phage options: E. lenta PMBT5 and E. bolteae PMBT24. E. coli AIEC (adherent-invasive Escherichia coli) is an additional option if present, but it is not one of the five module species. H. hathewayi and F. plautii remain phage-coverage gaps, so the report concludes that a pure phage cocktail covering the full E1 module is structurally infeasible. [src: ibd_phage_targeting]

The report proposes a 3-strategy hybrid [src: ibd_phage_targeting]:
- direct phage targeting where lytic phages exist;
- alternative therapies, namely GAG-degrading enzyme inhibitors for H. hathewayi and BA-binding co-therapy for F. plautii;
- lytic-locked phage engineering or a biochemical glucorhamnan-synthesis target for M. gnavus.

More generally, the report names gut-anaerobe phage availability as the structural ceiling on cocktail completeness. Pure phage cocktails work for Enterobacteriaceae-dominated dysbiosis, such as the E. coli AIEC subset with high phage diversity (EcoActive precedent). The dominant anaerobic pathobionts (H. hathewayi, M. gnavus, F. plautii) need alternative or hybrid strategies. [src: ibd_phage_targeting]

### State-dependent dosing from one longitudinal patient

Patient 6967 was the only multi-timepoint UC Davis CD patient with biological replicates. This patient drifted from E1 to E3 across 2 visits, with M. gnavus expanding 14× (0.53 → 7.45). Cocktail Jaccard between visits was 0.60, with 3 shared targets and 2 visit-1-only targets. Two resequencing replicates of the same biological sample from patient 1112 gave Tier-A Spearman ρ = 1.000, which the report uses to support Kaiju reliability for the longitudinal comparison. [src: ibd_phage_targeting]

From this trajectory the report derives these rules:
- The Tier-1 trio of M. gnavus, H. hathewayi and E. lenta spans E1 and E3. It is the backbone that needs no re-evaluation on ecotype shift. [src: ibd_phage_targeting]
- F. plautii inclusion is E1-specific and dropped on E1→E3. E. coli inclusion is E3-specific and subject to AIEC strain detection on E3→E1. [src: ibd_phage_targeting]
- M. gnavus qPCR is a candidate cheap proxy for ecotype state. A 5-fold change in abundance would trigger a full ecotype retest. [src: ibd_phage_targeting]

Separately, because ecotype is dynamic, the report recommends retesting ecotype every 3-6 months for active CD patients on phage cocktail therapy. The report gives no timing information between patient 6967's visits, so this interval is a clinical-convention default and not a timing rule derived from the trajectory. [src: ibd_phage_targeting]

The report states that n=1 limits statistical generalization. It calls the rule a hypothesis for prospective validation, not established clinical practice. [src: ibd_phage_targeting]

## Ecotype structure and compositional-analysis methods

The report's K = 4 IBD (inflammatory bowel disease) ecotypes line up with the canonical gut enterotypes, and its K = 4 assignments show 48.9 % between-method agreement. The report also describes pooled-cohort confounding and compositional bias in raw relative-abundance tests, and it uses LinDA as a second-method check. The report states these points in its literature context, and it ties several to its own analyses. [src: ibd_phage_targeting]

### Ecotype structure

The K = 4 structure maps onto the Bacteroides, Prevotella and Ruminococcus clusters first described by Arumugam et al. (2011). E0 matches the diverse Ruminococcus-type and E2 matches the Prevotella-type. E1 and E3 are variations of the Bacteroides enterotype: E1 is the transitional state and E3 the severe state. [src: ibd_phage_targeting]

Holmes et al. (2012) introduced Dirichlet multinomial mixtures as the canonical ecotype-discovery method. The report says LDA on pseudo-counts gives equivalent assignments at this sample scale. It checked this by cross-method adjusted Rand index (ARI) against an independent CLR-based Gaussian mixture model. [src: ibd_phage_targeting]

The K = 4 assignments show 48.9 % between-method agreement. The report reads this as consistent with a real microbiome continuum that it discretizes for operational purposes. [src: ibd_phage_targeting]

### Compositional-analysis methods

Pooled multi-cohort differential abundance is heavily confounded by host age, diet and geography, according to Vujkovic-Cvijin et al. (2020). The report's H1c finding is a concrete instance. The is_ibd feature dominates classifier AUC but collapses on a single-cohort test. [src: ibd_phage_targeting]

Raw Mann-Whitney tests on relative abundance are systematically biased by the sum-to-constant constraint, as Gloor et al. (2017), Lin & Peddada (2020) and Tsilimigras & Fodor (2016) establish. NB00 reproduces this compositional bias directly on a curated battery. The report uses LinDA (linear CLR regression with bias correction) as the second-method concordance check in NB04c §4. [src: ibd_phage_targeting]

## Pathobiont candidates, virulence gene clusters and phage-targeting rationale

The report's literature context ties its E. coli candidate to known AIEC (adherent-invasive Escherichia coli) virulence biology and to a phage-targeting precedent. The other Tier-A core species are handled differently: their Crohn's disease (CD) associations are not captured by MIBiG-themed analysis. Escherichia coli is the one actionable Tier-A core species carrying the canonical AIEC biosynthetic gene cluster (BGC) repertoire. The other five core species sit in "MIBiG dark matter". [src: ibd_phage_targeting]

### AIEC virulence and the phage precedent

The report ties its E. coli MIBiG hits to known AIEC determinants. AIEC drives ileal CD mucosal invasion. Yersiniabactin is the iron-capture siderophore AIEC LF82 uses to survive in macrophage phagolysosomes. Colibactin is a pks+ genotoxin implicated in AIEC-associated colorectal carcinogenesis. Enterobactin is another AIEC siderophore active in mucosal-associated IBD (inflammatory bowel disease) settings. IBD-specific E. coli genomic adaptations (Dubinsky 2022) independently confirm that the species is over-abundant in IBD, with disease-specific lineages. [src: ibd_phage_targeting] See also [[entities/escherichia-coli]] and [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

E. coli alone among the 6 actionable Tier-A core species carries the canonical AIEC virulence BGC repertoire: 19 Yersiniabactin BGCs, 16 Enterobactin BGCs, 19 siderophore-class BGCs, 8 Colibactin BGCs and 15 Microcin B17 BGCs. The report uses the Elmassry 2025 BGC catalog (10,060 BGCs across 6,221 species-annotated entries) as genomic-content evidence. [src: ibd_phage_targeting]

Galtier 2017 (PMID 28130329) showed that AIEC-specific bacteriophages targeting CEACAM6-bound E. coli can reduce AIEC-associated intestinal mucosal signal in CD models. The report treats this as direct precedent for its Pillar-4 phage-targetability strategy and as validating E. coli (NB05 Tier-A #3, with 3 MIBiG virulence matches) as a feasible phage target. [src: ibd_phage_targeting]

The report argues for multi-target cocktails rather than AIEC-only ones. NB06 found 5 of 6 actionable Tier-A candidates co-occurring in a single module, so the pathobiont module would likely re-equilibrate around a remaining hub if only one species were targeted. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

Sheikh 2024 (PMID 38532703) showed that CD-patient microbiome transplanted into germ-free mice produces colitis with discontinued-pattern, proximal colonic localization, the hallmark CD phenotype. The report reads this as direct evidence that microbiome composition is causally sufficient to produce the disease phenotype, supporting the premise that a composition-modifying cocktail can have therapeutic effect. [src: ibd_phage_targeting]

### Other pathobionts and the oral-gut axis

Ruminococcus gnavus produces an inflammatory glucorhamnan polysaccharide (Henke et al. 2019). Erysipelatoclostridium innocuum is a vancomycin-resistant CD-associated pathobiome correlated with creeping-fat and intestinal strictures (Le et al. 2025). [src: ibd_phage_targeting]

The NB05 Streptococcus salivarius Salivaricin MIBiG hits are lantibiotic bacteriocins whose proimmune activity regulates the oral microbiome (Barbour 2023). A growing literature documents oral-cavity species as ectopic colonizers of the IBD gut and argues for an "oral-gut axis" in disease pathogenesis. The top E1 Tier-A candidates S. salivarius, S. thermophilus and S. parasanguinis are all oral streptococci, and their within-substudy CD-enrichment is consistent with this framework. S. salivarius is reported as a salivary biomarker for orofacial granulomatosis co-occurring with CD (Goel 2019). The report says the leakage-contaminated NB04 analysis instead produced this expected biology as "commensal Simpson's paradox" noise. [src: ibd_phage_targeting] See [[entities/streptococcus-salivarius]].

### Anaerostipes caccae and ecological cost

A. caccae is a well-characterized butyrate producer that grows on lactate/acetate co-substrates and host-mucin-derived sugars, and Schwiertz 2002 and Duncan 2004 establish it as a primary lactate utilizer in the colon. [src: ibd_phage_targeting] The interim NB07c analysis found strong positive species-level coupling of A. caccae with M. gnavus, F. plautii, H. hathewayi and E. bolteae and read it as consistent with cross-feeding. [src: ibd_phage_targeting] The later NB09c paired sample-level analysis did not support that reading. It found only 7 strict triangles in total, and lactate had opposite signs for A. caccae and the pathobionts. [src: ibd_phage_targeting] The report therefore reframes the coupling as shared-environment co-occurrence in healthy/normobiotic samples, not evidence for cross-feeding circuits. [src: ibd_phage_targeting] The earlier NB07c note that the coupling was not iron-mediated (ρ(A. caccae × iron-pwy) ≪ ρ(E. coli × iron-pwy)) is not a cross-feeding result. [src: ibd_phage_targeting]

NB07c had warned that depleting the pathobiont cluster might incidentally reduce A. caccae, a butyrate producer with potential anti-inflammatory contribution. NB09c weakened that warning: the substrate–product relationship is not detectable at sample level, so phage targeting of pathobionts is unlikely to substantially deplete A. caccae through metabolic coupling. [src: ibd_phage_targeting] The report replaced metabolic-coupling cost with bile-acid coupling cost as the primary Pillar 4 ecological-cost annotation. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

### MIBiG dark matter and the ebf/ecf signature

The other 5 Tier-A core species are M. gnavus, E. lenta, E. bolteae, H. hathewayi and F. plautii. They carry significant non-MIBiG-annotated BGC content. Their CD-association mechanisms are not currently captured by MIBiG-themed BGC analysis. E. lenta has 41 BGCs. M. gnavus has 58 BGCs, of which 31 are lanthipeptides. [src: ibd_phage_targeting] In NB08a Test 3, the CB-ORFs of the other four species (all but E. lenta) are CD-vs-HC RPKM-enriched at the read level. Their CD-up CB-ORF rates exceed the 2.5 % catalog background, within a range of 14–82 % that covers five of the six core species. [src: ibd_phage_targeting]

E. lenta is the exception to that enrichment. Its CB-ORF pattern is 54 % CD-down vs 0 % CD-up. The report calls this consistent with Koppel et al. 2018 (PMID 29760174), which attributed Eggerthella's CD-association to drug-metabolism activity (cardiac glycoside reductase Cgr2 / arginine-2,3-aminomutase) rather than secondary-metabolite biosynthesis. It concludes that E. lenta's CD-association is functional via a non-BGC mechanism. [src: ibd_phage_targeting] See [[entities/eggerthella-lenta]].

The ebf and ecf BGC families produce immunoactive fatty acid amide signaling lipids, similar in structure to host endocannabinoids, and Elmassry et al. implicated them as a CD-defining functional signature. The report found them CD-up across 4 cohorts at p<1e-31 (NB08a §11 Test 4), replicating the Elmassry 2025 headline finding. Its independent cMD-style reanalysis (1,349 samples × HMP2-IBDMDB / MetaHIT / LLDEEP / PRISM) gave meta z = 11.71 for ebf and z = 11.97 for ecf. With no per-species attribution available, ebf/ecf is a sample-level CD biomarker for treatment-response monitoring, not cocktail target selection. [src: ibd_phage_targeting]

### Dropped strain-resolution test

Per plan v1.9, the cMD raw-reads strain-resolution test is dropped as not feasible. The report proposes instead a `kbase_genomes` survey of pks, Yersiniabactin and Enterobactin co-occurrence, cross-referenced with `fact_strain_competition` Kumbhari strain-frequency data. [src: ibd_phage_targeting]

## Metabolic themes in Crohn's disease: iron, choline, bile acids, polyamines and PUFAs

The report's metabolic analyses point to five themes in Crohn's disease (CD): iron/heme acquisition, choline degradation to trimethylamine (TMA), a bile-acid 7α-dehydroxylation deficit, and CD-up polyamine and long-chain polyunsaturated fatty acid (PUFA) metabolite signatures. The evidence is statistical enrichment (odds ratios, OR, with FDR) plus paired-sample correlations. Several mechanistic readings are interpretations, not direct tests. [src: ibd_phage_targeting]

### Iron and heme acquisition

Iron/heme acquisition was the dominant CD-up MetaCyc class-enriched theme (OR=8.1, FDR 7e-6) in the report's NB07 v1.8 analysis. The report calls this causally consistent with the wider IBD-iron literature. It cites work showing that dietary iron variably modulates microbiota assembly in colitis-resistant and colitis-susceptible mice. It also cites a review linking iron acquisition to virulence-factor expression in commensals that become pathobionts in IBD and colorectal cancer. The report states that oral iron supplementation can exacerbate disease activity in a subset of IBD patients. [src: ibd_phage_targeting]

The v1.8 analysis read the iron-theme enrichment and the Escherichia coli siderophore hits as systematic investment of CD pathobionts in iron acquisition (siderophores, heme uptake, heme biosynthesis). [src: ibd_phage_targeting] The later NB07c module analysis narrowed this. It replaced "all CD pathobionts have iron specialization" with the framing that CD's E. coli (AIEC subset) drives the iron-acquisition theme, while other Tier-A pathobionts have non-iron specializations. [src: ibd_phage_targeting] The NB08a genomic analysis confirmed the narrowing: E. coli alone among the actionable Tier-A species carries the iron+genotoxin biosynthetic gene-cluster signature. [src: ibd_phage_targeting] The other targets' mechanisms are non-iron: TMA/choline for H. hathewayi, bile-acid 7α-dehydroxylation for F. plautii, and glucorhamnan/mucin for M. gnavus. [src: ibd_phage_targeting]

The report proposes that per-patient iron-supplementation decisions consider ecotype-specific pathobiont iron-system expression. It also proposes that phages could deplete iron-system-enriched adherent-invasive E. coli (AIEC) while sparing iron-pathway-deficient commensals. [src: ibd_phage_targeting] See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

The NB07b analysis found E. coli per-pathway abundance lower in CD within carriers, although E. coli is elevated at cohort level. The depleted pathways were allantoin degradation, propanediol degradation, octane oxidation, histidine degradation and phospholipid remodeling. The report reads this as consistent with a CD-associated AIEC subset that invested in iron and adherent-invasion machinery at the cost of generalist metabolism. [src: ibd_phage_targeting] This is an interpretation. See [[entities/escherichia-coli]].

### Choline and TMA

Hungatella hathewayi showed TMA/choline theme enrichment (OR=9.33, FDR=0.048). The report calls this consistent with the canonical bacterial choline-degradation pathway. It cites the CutC glycyl radical enzyme as breaking down choline to TMA in human gut microbes, with host conversion of TMA to TMAO carrying cardiovascular and renal disease implications. [src: ibd_phage_targeting] Together with CD-up phosphatidylcholine acyl editing, the v1.8 analysis suggested that H. hathewayi is functionally a TMA-producing pathobiont in CD samples, and it linked this to the systemic-inflammation and cardiovascular-comorbidity axis documented in IBD. [src: ibd_phage_targeting]

This was an initial interpretation, and the later NB09c sample-level analysis qualifies it. In paired HMP2 samples the H. hathewayi–choline correlation was ρ=−0.07 (not significant), while E. coli dominated at +0.25. [src: ibd_phage_targeting] The report says the cMD pathway-level finding does not strongly replicate at HMP2 sample level. [src: ibd_phage_targeting] It narrows the signal to a combined Enterobacteriaceae + Lachnospiraceae signal, not one specific to H. hathewayi. [src: ibd_phage_targeting]

### Bile-acid 7α-dehydroxylation

In 468 paired CSM* HMP2 samples, Flavonifractor plautii, Eggerthella lenta and Enterocloster bolteae showed the predicted bile-acid substrate-product signature. [src: ibd_phage_targeting] The correlations were:

- F. plautii correlated negatively with the substrate cholate (ρ=−0.26). [src: ibd_phage_targeting]
- E. bolteae correlated positively with lithocholate (ρ=+0.18). [src: ibd_phage_targeting]
- F. plautii correlated positively with lithocholate (+0.15). [src: ibd_phage_targeting]
- E. bolteae correlated positively with deoxycholate (+0.17). [src: ibd_phage_targeting]

Mediterraneibacter gnavus and E. coli showed the opposite pattern. The report concluded they are not in the 7α-dehydroxylation network. [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]].

The report treats these NB09c correlations as direct sample-level confirmation of the canonical CD 7α-dehydroxylation deficit. It cites the bai operon mechanism in Clostridium scindens-like bacteria. It identifies F. plautii, E. lenta and E. bolteae as active species in the actionable Tier-A set. It regards this as independent of and stronger than the NB07b within-carrier F. plautii F420-bile-acid pathway differential abundance. In its words, pathway abundance shows genomic capability and the paired correlation shows active in vivo activity. [src: ibd_phage_targeting]

At the metabolite level, the report reads CD-up tauro-α/β-muricholate and free taurine as confirming reduced microbial 7α-dehydroxylation. [src: ibd_phage_targeting] The report's final decision does not take this as support for targeting F. plautii. Its target decision matrix classifies F. plautii as Tier-2 deprioritize, because of its highest bile-acid coupling cost and its phage-evidence gap. Pillar 5 Principle 2 calls it a "leave alone" target. [src: ibd_phage_targeting] The bile-acid evidence therefore supports deprioritizing F. plautii depletion and considering UDCA or bile-acid-binding co-therapy. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]] and [[entities/flavonifractor-plautii]].

### Polyamines and long-chain PUFAs

Polyamines (Fisher OR=14.6, FDR 0.008) and long-chain PUFAs (OR=7.9, FDR 0.009) are the two CD-up theme-level metabolite signatures in HMP2 at the subject level (50 CD vs 26 nonIBD). [src: ibd_phage_targeting]

The report describes polyamines (putrescine, spermine, spermidine, N-acetyl variants, anserine) as products of gut bacterial fermentation of arginine/ornithine and as established IBD biomarkers. It cautions that a higher metabolite pool is not evidence of higher biosynthetic flux. The pool can coexist with CD-down polyamine_urea pathways through greater substrate availability (dietary protein or mucin) and reduced microbial clearance. [src: ibd_phage_targeting] See [[concepts/metabolite-production-versus-utilization-discordance]].

The report describes the PUFAs (arachidonate, adrenate, DHA, DPA, EPA) as an inflammatory eicosanoid precursor pool. Arachidonate is canonical for prostaglandin and leukotriene biosynthesis. In the NB09a lipid-class breakdown, 19 lipids were CD-up: 12 cholesteryl esters (including C20:4, C20:5 and C18:2), 4 sphingomyelins, 1 ceramide and 2 TAGs. The report says the cholesteryl-ester elevation corroborates a storage form of esterified PUFAs. [src: ibd_phage_targeting] The report connects the PUFA signal to the fat-metabolism/glyoxylate theme. That theme was sub-threshold at pathway level (OR=0.88) but significant at metabolite-theme level. [src: ibd_phage_targeting]

## Ecotype framework reproducibility and Tier-A replication limits

The report finds that the IBD (inflammatory bowel disease) ecotype framework is usable but not bit-reproducible across studies. External replication of the operational E1 Tier-A is strong, while E3 Tier-A evidence remains provisional and rests on a single sub-study. The evidence is the report's own stability and replication analyses: leave-one-sub-study-out (LOSO) ARI (adjusted Rand index) across the top 8 sub-studies, an HMP2 external projection, and a pathway-feature refit. [src: ibd_phage_targeting]

### Cross-study stability of the ecotypes

Cross-study variance within cMD is substantial. Bootstrap ARI of 0.13–0.17 understated the instability; LOSO ARI across the top 8 sub-studies has mean 0.113 and range [0.000, 0.282]. Alignment varies by sub-study: LifeLinesDeep (0.21 / 85 % agreement) and HansenLBS (65 %) align well, while AsnicarF (38 %) and VilaAV (17 %) do not. Part of the variance comes from the comparison baseline, since the NB01b consensus has only 48.9 % cross-method agreement. The report still says sub-study variance is real and the "four reproducible ecotypes" framing must be qualified. [src: ibd_phage_targeting]

Ecotype calls are hard assignments of an underlying continuum. They should be treated as operational labels, not biology, and soft probabilities are kept in data/ecotype_assignments.tsv. [src: ibd_phage_targeting]

### External projection and feature-basis checks

The HMP2 projection (NB04h) recovers non-random disease stratification (χ² p=0.016), and 80 % of samples have max posterior > 0.70. The operational E1 Tier-A replicates at 88.2 % sign concordance, so the framework is usable even though its boundaries are not bit-reproducible across studies. [src: ibd_phage_targeting]

Refitting on pathway features (NB04g) recovers ecotypes only partly: ARI is 0.113 between pathway-based K=4 LDA and the taxon-based consensus_ecotype on 3,145 CMD_IBD samples. Among the disease-dominant ecotypes, E1 is the more recoverable (65.3 % agreement) and E3 the weaker (30.7 %), which reinforces E3's provisional flag. The report reads this as mixed ecological and taxonomic structure, recoverable to some degree from a disjoint feature basis but not fully. [src: ibd_phage_targeting]

### Limits on Tier-A replication

E3 Tier-A rests on one sub-study. NB04e's E3 list of 40 candidates derives from HallAB_2017 only. NB04h's HMP2 projection places only 10 of 130 subjects in E3 versus 106 in E1, so HMP2 cannot supply a second-substudy E3 meta-analysis. E3 Tier-A stays provisional until a sub-study with enough E3 samples and both diagnosis groups is available. [src: ibd_phage_targeting]

E0 and E2 have no viable Pillar 2 analysis in cMD. They are the healthy-cohort ecotypes: E0 is 66.8 % of HC, and E2 is the *P. copri* enterotype, almost entirely non-Western healthy. No IBD sub-study populates them with nonIBD controls, so the confound-free CD-vs-nonIBD contrast cannot be computed. If UC Davis has E0 patients (27 % of the cohort), their Tier-A must come from cross-ecotype cohort-level evidence (the 5 engraftment-confirmed pathobionts) or from ecotype-agnostic within-substudy CD-vs-nonIBD evidence. [src: ibd_phage_targeting]

The extended classifier has little within-ecotype disease-vs-HC training data for E0 (3 samples) and E2 (11 samples), so it is effectively an E1-vs-E3 binary. [src: ibd_phage_targeting]

### Evidence independence in differential abundance

The planned multi-method differential-abundance (DA) consensus required ≥ 2 / 3 agreement among ANCOM-BC, MaAsLin2 and LinDA, and the implemented consensus is partial. The report implemented LinDA in pure Python to avoid the R/rpy2 dependency. The NB04c bootstrap-CI and NB04e within-substudy-meta outputs are additional evidence streams, not drop-in ANCOM-BC or MaAsLin2 substitutes. A full three-method R-native consensus is a publication-grade follow-up. [src: ibd_phage_targeting]

CLR-MW (NB04) and LinDA (NB04c) use the same ecotype-defined subsamples and share selection-on-outcome bias, so bootstrap stability does not remove feature leakage. Only the within-substudy CD-vs-nonIBD contrast is an independent evidence source, which is why NB04d Tier-A gating requires within-substudy concordance. [src: ibd_phage_targeting]

### Consequences for the cocktail drafts

Single-study E3 evidence plus marginal ecotype stability means the Tier-A list, particularly E3, is a set of hypotheses for experimental validation, not established targets. UC Davis cocktail drafts inherit this limitation, and the NB15+ notebooks should annotate per-candidate cross-cohort support. The UC Davis cohort has n = 23 patients, so generalizing the Pillar 5 per-patient drafts needs validation in external CD (Crohn's disease) cohorts. The Kaiju vs MetaPhlAn3 classifier mismatch (NB02) limits confidence in UC Davis ecotype calls, and LDA is more trustworthy than GMM here. [src: ibd_phage_targeting]

### Proposed follow-up

E3 replication still requires an additional cohort with enough E3 samples and both diagnosis groups, because the completed HMP2 projection places too few subjects in E3. [src: ibd_phage_targeting] Separately, the report proposes that adding HMP2 to cMD would expand the pool to ≈ 11.5 K samples for a stability-improved ecotype refit. [src: ibd_phage_targeting]

## Cross-feeding and iron-siderophore mechanism tests

Paired sample-level metabolite-metagenomic data (NB09c) did not support the NB07c cross-feeding hypothesis. For iron, NB08a found that [[entities/escherichia-coli]] alone among actionable Tier-A core species carries iron-siderophore MIBiG matches. The report says this qualitative result is robust across comparator choices, but the 44× Fisher odds ratio (OR) is partly inflated, and the strict interaction test was dropped. [src: ibd_phage_targeting]

### Cross-feeding not supported

NB09c yields only 7 strict cross-feeding triangles. Lactate × Anaerostipes caccae (+0.18) has the opposite sign to lactate × Flavonifractor plautii (-0.23) and lactate × Enterocloster bolteae (-0.20). That pattern is inconsistent with a lactate-mediated loop. See [[entities/flavonifractor-plautii]]. The report instead reads the NB07c species coupling as shared-environment co-occurrence in healthy or normobiotic samples. It infers that phage targeting of pathobionts is unlikely to substantially deplete A. caccae through metabolic coupling. [src: ibd_phage_targeting]

The E3_CD module couples more weakly than E1_CD. The two oral Actinomyces anchors of E3_CD module 1 couple only weakly (~ρ=0.17–0.19) to module pathobionts. The report describes this as consistent with E3 being characterized by inflammation-driven oral-gut colonization rather than metabolic structure. It therefore treats the NB07c cocktail-design implication as E1-specific. It suggests that UC Davis E3 patients (6 of 23 patients, per the report's NB15 per-patient profile) may need a different module-anchor framework. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

### Iron theme narrowed to E. coli

The NB07c narrowing of the iron theme to E. coli is correlation-based. It uses species-by-pathway Spearman ρ across CMD_IBD samples. The v1.8 analysis found that 8 of 15 iron pathways are menaquinol biosynthesis, canonical bacterial respiratory quinones that are not strictly E. coli-specific. The strongest signature pathways, ENTBACSYN-PWY and HEMESYN2-PWY, are E. coli-canonical. [src: ibd_phage_targeting]

NB08a adds direct genomic evidence. E. coli alone among actionable Tier-A core species carries iron-siderophore MIBiG matches, with 54 BGCs versus 0 for the other 5 actionable species. HUMAnN3 species-stratified pathway attribution needs raw reads, so it was dropped per plan v1.9. NB08a genomic BGC content is the fine-grained attribution route within the no-raw-reads scope. [src: ibd_phage_targeting] See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

### Limits of the NB08a test

- The strict H3c species-by-BGC interaction test in within-IBD-substudy regression is untested and was dropped per plan v1.9. [src: ibd_phage_targeting] It would need raw-read-dependent species-stratified per-sample BGC abundance. The report calls the drop a structural scope limitation, not a deferred follow-up. [src: ibd_phage_targeting] NB08a's main-effect-only design is the operational test. [src: ibd_phage_targeting]
- Test 3 uses the ref_cborf_enrichment table, a CD-vs-HC main effect. The CB-ORF CD-up enrichment per Tier-A core species is consistent with H3c. It cannot distinguish species-by-BGC interaction from species and BGC main effects. [src: ibd_phage_targeting]
- The Tier-A background comparator is the full catalog of 10,060 BGCs across all species, not a matched comparator. [src: ibd_phage_targeting]
- The iron_siderophore Fisher OR of 44× is partly inflated by catalog-wide rarity of iron MIBiG matches (51 / 9,774 = 0.5 %). It should not be read as a precise effect size. [src: ibd_phage_targeting]
- The report proposes a more conservative matched-niche comparator. It would combine gut Proteobacteria and CD-associated Firmicutes at similar genome-assembly depth. [src: ibd_phage_targeting]
- The report states that the qualitative E. coli-only iron-siderophore signature among actionable Tier-A species is robust across comparator choices. [src: ibd_phage_targeting]

## Phage availability, cocktail design and clinical-translation prerequisites

The report declares all 5 pillars closed and says its central science question is answered within plan v1.9 scope. This section covers what limits clinical use of the cocktail designs: phage availability for the target species, how far the cocktail and dosing results generalize, and which prerequisites remain. Most of the evidence comes from the report's own stated limitations. The dosing rule rests on one patient, and the cohort has 23 patients. [src: ibd_phage_targeting]

### Phage availability

Three of six actionable Tier-A core species have no lytic phage in the KBase Data Lakehouse ref_phage_biology curation. H. hathewayi and F. plautii are gaps, and M. gnavus is temperate-only. Only E. coli appears in phagefoundry_strain_modelling. The other 5 actionable Tier-A species rely on ref_phage_biology literature curation alone. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]] and [[entities/phagefoundry]].

The PhageFoundry collection holds 96 phages × 188 E. coli strains × 17,672 susceptibility pairs. The report calls this sufficient to design a 5-phage cocktail at 95 % strain coverage for E. coli AIEC (adherent-invasive Escherichia coli). That coverage figure applies to the 188 PhageFoundry-tested strains, not to UC Davis patient isolates. Patient applicability needs an AIEC strain-resolution diagnostic on stool isolates, which is queued in the NB17 near-term roadmap. [src: ibd_phage_targeting]

Because of gut-anaerobe phage availability, the E1 patient cocktail draft is a hybrid 3-strategy framework, not a pure phage cocktail. The report calls this a structural property rather than a project limitation per se. [src: ibd_phage_targeting]

External queries of INPHARED (~25K phages) and IMG/VR (~3M UViGs) are the highest-priority external-data extension before clinical translation. They target the 3 coverage gaps: H. hathewayi, M. gnavus lytic alternatives and F. plautii. They are out of scope under plan v1.9, which is KBase Data Lakehouse-internal only. [src: ibd_phage_targeting]

### Phageome signal limits

HMP2 viromics has 80 % "Unknown" family classification, so most phage observations cannot be linked to a target host. The E. coli correlations with Podoviridae (+0.18) and Myoviridae (+0.13) cover only the classifiable 20 %. Better family resolution needs VirMAP/MARVEL re-runs with newer phage reference databases, which is out of scope. [src: ibd_phage_targeting]

NB14 phageome associations with ecotype and diagnosis are modest (max |ρ|≤0.18). The report calls the endogenous phageome a noisier signal channel than species-level taxonomy, where NB04e effect sizes routinely reach |CLR-Δ|>1.0. The 3-layer phage-evidence convergence rests on directional concordance, not effect-size matching across layers. [src: ibd_phage_targeting]

### Cohort size and cocktail strategy

The 23-patient UC Davis cohort is small. Per-patient cocktail recommendations are exemplars or templates, not statistically robust per-patient validation, and generalization needs multi-center validation. See [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]]. The strategy distribution is 12 reserve / 4 E1 hybrid / 4 E0 limited / 1 E1 full / 1 E3 / 1 state-dependent. The report says to revisit it on a larger CD (Crohn's disease) cohort. [src: ibd_phage_targeting]

The cohort has no per-patient AIEC strain-resolution diagnostic. Eight of 23 patients carry detectable E. coli by Kaiju. The 5-phage AIEC recommendation for them assumes AIEC-subset prevalence from Dogan 2014 / Dubinsky 2022. Per-patient AIEC genotyping (pks-island, Yersiniabactin, Enterobactin) is a near-term prerequisite. [src: ibd_phage_targeting]

The cohort also has no per-patient bile-acid measurements. The F. plautii bile-acid-coupling-cost annotation is therefore ecotype-level evidence from paired HMP2 samples, not patient-specific. Clinical translation requires per-patient bile-acid panels for monitoring and dosing. [src: ibd_phage_targeting] See [[entities/flavonifractor-plautii]].

### State-dependent dosing rule

The dosing rule is n=1. Patient 6967 is the only multi-timepoint UC Davis patient with biological-replicate samples. The 5 dosing rules and the clinical workflow are mechanistically interpretable through ecotype biology and per-ecotype module structure. Prospective validation still needs expanded longitudinal sampling. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

- Patient 1112's technical-replicate Spearman ρ=1.000 validates the technical-noise floor for the longitudinal contrast. It is not a biological-replicate trajectory. [src: ibd_phage_targeting]
- Timing between patient 6967's visits is unknown, as is the duration of the E1→E3 drift. The 3-6 month re-test interval is a clinical-convention default, not derived from data. [src: ibd_phage_targeting]
- The M. gnavus qPCR proxy is a hypothesis, not an established assay. The 14× expansion at patient 6967's E3 transition suggests a 5-fold change might trigger full ecotype re-testing, but this comes from a single trajectory. [src: ibd_phage_targeting] Validation needs a prospective cohort with paired qPCR and metagenomics across timepoints. [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]].
- The generalizability of cocktail Jaccard 0.60 (NB16) is unknown. Whether 3-of-5 component overlap warrants clinically meaningful redesign depends on patient response heterogeneity, which is out of project scope. [src: ibd_phage_targeting]
- NB17 splits active from quiescent design categories at calprotectin 250 μg/g. This is a clinical convention, not validated against per-patient response. [src: ibd_phage_targeting] Some patients at 41–248 μg/g, currently C_quiescent, may benefit from an active cocktail. The threshold should be re-evaluated against clinical response in a pilot. [src: ibd_phage_targeting]

## Future directions and clinical-translation prerequisites

The report treats its central science question as fully answered within plan v1.9 scope, which uses no raw reads. It flags the items below, from its NB17 clinical-translation roadmap, as out-of-scope follow-ups needed to move from computational deliverables to a clinical pilot. They are grouped by time horizon. The report words them as proposals, and some rest on a single patient (the 14× M. gnavus expansion, the n=1 dosing rule) or a single cohort (the HMP2 polyamine finding). [src: ibd_phage_targeting]

### Near-term (6–12 months): external-data extensions

The report's highest-priority extension is to query INPHARED and IMG/VR for the 3 gut-anaerobe phage-coverage gaps. INPHARED holds about 25K phages and IMG/VR about 3M UViGs. Both cover gut-anaerobe phage-discovery space that the internal ref_phage_biology literature curation in the KBase Data Lakehouse does not. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

The gaps affect top targets. H. hathewayi (NB05 score 4.0) and F. plautii (NB05 score 3.3) are both Pillar-4 gaps. M. gnavus is temperate-only. The report proposes that closing these gaps would turn the hybrid 3-strategy cocktail framework with non-phage alternatives into a pure-phage framework for at least some E1 patients. [src: ibd_phage_targeting]

For E. coli, the report proposes an AIEC (adherent-invasive Escherichia coli) strain-resolution diagnostic for the 8/23 E. coli-positive UC Davis patients. It attributes the E. coli Crohn's disease (CD) association to strain content in an AIEC subset, citing the NB07b within-carrier signal and the NB08a iron and genotoxin biosynthetic gene clusters. The NB13 5-phage cocktail therefore needs per-patient genotyping for pks-island, Yersiniabactin and Enterobactin genes, by PCR or amplicon panel. [src: ibd_phage_targeting] See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

The 14× M. gnavus expansion in patient 6967's E3 transition suggests the hypothesis that qPCR could replace full metagenomics in clinical follow-up. Testing this needs a prospective cohort with paired qPCR and metagenomics across timepoints. [src: ibd_phage_targeting]

### Mid-term (12–24 months): additional cohorts and assays

- **qPCR ecotype panel.** The report proposes 4–6 species (F. prausnitzii, P. copri, P. vulgatus, B. fragilis, M. gnavus) for rapid ecotype assignment without full metagenomics. [src: ibd_phage_targeting] H1c demonstrated that assignment from clinical covariates alone is not viable. [src: ibd_phage_targeting]
- **Per-patient bile-acid panel.** The F. plautii bile-acid coupling cost is currently ecotype-level (NB09c §13), not per-patient. Clinical translation therefore needs per-patient bile-acid measurements. [src: ibd_phage_targeting]
- **Serology meta-analysis.** H3e remains PARTIAL in NB11, and IBD anti-microbial antibody datasets outside HMP2 are not in the Data Lakehouse. [src: ibd_phage_targeting] A multi-cohort meta-analysis is proposed to resolve the gap between the cohort-aggregate +0.31 and the site-stratified +0.46 (NB11, ANCA × M. gnavus partial r). [src: ibd_phage_targeting]
- **Longitudinal sampling.** The state-dependent dosing rule comes from an n=1 trajectory in patient 6967 and needs expanded sampling. [src: ibd_phage_targeting] Multi-patient longitudinal cohorts would test whether ecotype drift is common. [src: ibd_phage_targeting] They would also test whether the M. gnavus 5× expansion is the right qPCR threshold and whether cocktail Jaccard 0.60 generalizes. [src: ibd_phage_targeting]
- **External cohorts.** Only HallAB_2017 currently qualifies among cMD sub-studies with CD and nonIBD that populate E3. [src: ibd_phage_targeting] The report also proposes non-Western IBD cohorts to test E2 Tier-A. [src: ibd_phage_targeting]

### Long-term (24+ months): clinical pilot territory

The report proposes a clinical pilot of hybrid 3-strategy cocktails in the UC Davis CD cohort. It would be organized by ecotype, per-patient and state-dependent dosing, following the NB17 roadmap. For the NB13 5-phage cocktail, clinical applicability requires per-patient strain genotyping. If natural lytic M. gnavus phages remain unavailable after the INPHARED/IMG-VR query, it proposes lytic-locked phage engineering. For H. hathewayi it proposes GAG-degrading enzyme inhibitor screening as an alternative to phage, following ref_phage_biology therapeutic_targets. [src: ibd_phage_targeting]

### Methodology follow-ups

The report calls the NB04e within-substudy × within-ecotype confound-free meta design its most portable methodological contribution (Novel Contribution #8). It proposes a standalone methods paper for the wider cMD-style multi-cohort microbiome community. [src: ibd_phage_targeting]

NB07d ran a 2-modality CCA on HMP2 because pathway data are not paired with HMP2 metabolomics. The cMD_IBD pathway slice in the mart is paired with cMD_IBD species at sample level. The report therefore proposes a 3-modality MOFA+ on cMD_IBD pathway-aligned subjects as an NB07d follow-up. [src: ibd_phage_targeting]

NB09d found that cohort batch dominates m/z-bridge clustering (Novel Contribution #19). The report proposes ComBat/SVA/RUV harmonization before PCA and K-means to test whether metabolite-feature ecotypes become more portable across cohorts after batch correction. [src: ibd_phage_targeting]

The NB09b m/z bridge fails on polyamines because of a low-mass HILIC-pos gap, so the HMP2 polyamine OR=14.6 (odds ratio) stands as a single-cohort finding. The report proposes that external Franzosa supplementary tables with compound-name annotations would close this gap. [src: ibd_phage_targeting]

## Four reproducible IBD ecotypes and taxonomy harmonization

The report trained four IBD (inflammatory bowel disease) ecotypes on 8,489 curatedMetagenomicData MetaPhlAn3 samples (5,333 HC + 3,156 IBD/other) and projected all 23 UC Davis patients onto them through a taxonomy synonymy layer. K = 4 is the smallest K within 0.02 ARI of the cross-method maximum, and UC Davis patients fall into three ecotypes, never E2. The ecotypes were trained with two independent methods, LDA on pseudo-counts and GMM on CLR + PCA-20. Per-sample cross-method agreement is modest (48.9 % at K = 4). [src: ibd_phage_targeting]

### Choosing K = 4

LDA held-out perplexity and GMM BIC both fell monotonically with K, so neither picked K. Training covered K ∈ {2..8}. Cross-method adjusted Rand index (ARI) between LDA and GMM has a local maximum at K = 4 (0.131) and a second peak at K = 7 (0.140). A parsimony rule selects K = 4. The report regards H1a as directionally supported by ≥ 3 ecotypes. Its later leave-one-substudy-out test (section 5f) qualifies their reproducibility. Mean LOSO ARI is 0.113 (range 0.000–0.282), which fails the > 0.30 stability threshold, and the report labels the ecotypes study-dependent with real cross-study variance. [src: ibd_phage_targeting]

### The four ecotypes

| Ecotype | n | Defining abundances | Diagnosis pattern |
|---|---|---|---|
| E0 diverse commensal | 3,604 | F. prausnitzii 6.8 %, R. bromii 4.5 %, B. uniformis 4.6 %, P. vulgatus 4.4 % | 66.8 % of HC [src: ibd_phage_targeting] |
| E1 Bacteroides2 transitional | 2,601 | P. vulgatus 9.8 %, B. uniformis 7.2 %, Phocaeicola dorei 3.5 % | 48 % CD, 58 % UC, 100 % T1D, 97 % T2D, 67 % nonIBD [src: ibd_phage_targeting] |
| E2 Prevotella copri enterotype | 920 | P. copri 28 %, F. prausnitzii 6 % | 16.9 % HC, ~0 % disease (non-Western healthy) [src: ibd_phage_targeting] |
| E3 severe Bacteroides-expanded | 1,364 | P. vulgatus 14.2 %, B. fragilis 3.6 % | 50 % CD, 40 % UC, 67 % IBD acute, 38 % CDI, donor 2708 [src: ibd_phage_targeting] |

The report maps the ecotypes recognizably onto the Bacteroides / Prevotella / Ruminococcus enterotype framework. It reads E1 and E3 as the Bacteroides2 low-cell-count dysbiosis signature documented in CD (Crohn's disease) by Vandeputte et al. 2017. [src: ibd_phage_targeting]

### UC Davis placement

All 26 Kuehl_WGS samples from 23 unique patients projected onto the K = 4 reference. Here 262 unique Kaiju-classified species normalized to 97 canonical species. See [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]]. Samples fell in E0 (7, 27 %), E1 (11, 42 %), E2 (0) and E3 (8, 31 %). The distribution differs from uniform (χ²(3) = 10.0, p = 0.019). The report calls UC Davis Western-looking, with 73 % in E1 or E3. It regards H1b as directionally supported, since patients spread across ecotypes. [src: ibd_phage_targeting]

Patient 1112 has two resequencing replicates of the same biological sample, and both are E3. That is technical-replicate concordance, not longitudinal stability. The p1/p1reseq pair is also E3 at both samples, and p2 is E1 at both. Patient 1460 (calprotectin 7 μg/g) is E1 and is classed as quiescent in the later per-patient profiling. Patient 6967 is the only multi-timepoint patient with biological replicates. This patient flips E1 ↔ E3 between two samples, which the report calls its first direct observation of intra-patient ecosystem instability, relevant to dosing schedules. [src: ibd_phage_targeting]

A classifier using HC/IBD status, sex and age reached macro AUC 0.80 in pooled cross-validation but agreed with the metagenomic projection for only 41 % of UC Davis patients. It collapses to "IBD → E1" because is_ibd dominates and is constant in the test cohort, so metagenomics remains required for patient-level assignment in an all-CD cohort. [src: ibd_phage_targeting]

### Classifier-mismatch asymmetry

LDA on pseudo-counts is robust to the Kaiju-versus-MetaPhlAn3 mismatch, treating absence as not-detected for the 54 % of Kuehl feature rows outside the training space. GMM on CLR + PCA is fragile: the same sparsity forces all 26 Kuehl samples into a single Gaussian (E3) at confidence > 0.97, an artifact, not biology. LDA is the primary projection call and GMM is advisory. [src: ibd_phage_targeting]

### Taxonomy synonymy layer

The layer maps 2,417 aliases to 1,848 canonical species, using ref_taxonomy_crosswalk NCBI taxid matching plus GTDB r214+ genus renames such as Bacteroides → Phocaeicola. NB00 found three divergent taxon-name formats in fact_taxon_abundance (CMD_IBD short names, CMD_HEALTHY full MetaPhlAn3 lineage, KUEHL_WGS Kaiju). A naive pivot splits one species into zero-overlap rows and produces log₂FC ≈ 28 artifacts. The layer was built once in NB01b and is joined by NB00, NB01, NB02, NB03 and every downstream notebook. The report calls data/species_synonymy.tsv the project-wide reconciliation backbone. It proposes the NCBI taxid plus GTDB-version-aware rename pattern as a generalizable BERIL convention. [src: ibd_phage_targeting] Related: [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]].

### Pooled-cohort statistics

In the pooled protective-species battery, raw Mann-Whitney on relative abundance mis-directed 4+ of 8 protective species, and CLR correction recovered them. The report retracts its original NB04 claim that within-ecotype stratification resolves the pooled-CLR CD↑ C. scindens result. It uses a within-IBD-substudy CD-vs-nonIBD meta-analysis instead, to control HC-study versus IBD-study nesting in cMD. [src: ibd_phage_targeting] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

### Why ecotypes matter for phage targeting

The report argues that if active CD patients separate into E0, E1 and E3, pathobiont targets differ by ecotype. The preliminary report's donor 2708 engraftment analysis gave a pooled top-pathobiont list: R. gnavus, E. bolteae, E. coli, E. lenta, C. difficile and K. oxytoca. A cocktail built on it would mismatch the 7 E0 patients, who may have near-healthy microbiomes. It may be over-aggressive for the 9 E1 patients. Per-ecotype cocktail design is the project's deliverable. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

## Clinical covariates for ecotype assignment

Clinical covariates alone did not assign within-IBD (inflammatory bowel disease) ecotypes in this report. Two LightGBM classifiers trained on the pooled CMD cohort to predict the K = 4 consensus ecotype scored AUCs above the H1c threshold, but they agreed poorly with metagenomic calls in the UC Davis patients (22 patients). The report concludes that metagenomics remains required. [src: ibd_phage_targeting]

### Classifier performance on paper

The minimal classifier uses is_ibd, sex and age. It has n = 8,489 and a macro one-vs-rest (OvR) AUC of 0.799. The extended classifier adds hbi_max, sccai_max and calp_max. It uses an n = 1,675 subset and reaches a macro AUC of 0.810. Both exceed the H1c threshold of 0.70, so H1c nominally passes. [src: ibd_phage_targeting]

### Agreement with metagenomic calls in UC Davis

The minimal classifier agrees with the NB02 metagenomic ecotype calls for 41 % of UC Davis patients (9/22). The extended classifier agrees for 36 % (8/22). Twelve of 22 patients disagree with the metagenomic call under both classifiers. The minimal classifier predicts E1 for 19/22 UC Davis patients. [src: ibd_phage_targeting]

### Why the AUC overstates usefulness

In the training cohort, IBD samples split ~58 % E1 / ~40 % E3 / ~2 % E0 / ~0 % E2. The dominant learned rule is therefore "is_ibd = 1 → E1". UC Davis is an all-CD cohort, so is_ibd is constant. The rule then collapses to the marginal mode. [src: ibd_phage_targeting]

The extended classifier's training subset is 702 E1 / 959 E3 / 3 E0 / 11 E2. This makes it effectively an E1-versus-E3 binary problem. Severity markers do not separate the two reliably. [src: ibd_phage_targeting]

The report revises its H1c interpretation. Clinical covariates distinguish healthy controls from IBD trivially, through is_ibd. They do not separate transitional E1 from severe E3 within IBD. [src: ibd_phage_targeting]

The report calls the gap between "AUC 0.80 on paper" and "41 % patient agreement in practice" a methodologically important finding. OvR-AUC on a pooled cohort with a strong cohort-axis feature overstates per-patient classifier usefulness. The analysis is in notebook NB03_clinical_ecotype_classifier.ipynb. [src: ibd_phage_targeting]

### Consequence for trial screening

A trial that screens patients into phage-cocktail arms by ecotype would ideally use routine data. H1c's nominal AUC passes that bar. The UC Davis translation shows the classifier cannot separate E1 from E3 without metagenomics. [src: ibd_phage_targeting]

Trial design therefore needs stool metagenomics as a screening step. Two alternatives are named. One is a rapid qPCR panel on ecotype-defining species, which is follow-up scope. The other is better training data to boost the within-IBD signal. When this clinical-classifier analysis was written, that option was described as awaiting HMP2 MetaPhlAn3 ingestion and HMP2 + Franzosa medication metadata. Improving within-IBD classifier training therefore remains a possible extension. The report's later Pillar 2 strengthening work (section 5f, NB04h) did obtain HMP2 MetaPhlAn3 profiles for external replication, so HMP2 profiles are no longer unavailable for analysis. [src: ibd_phage_targeting]

See also [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]] and [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]].

## Ecotype-specific target sets and Tier-A candidates in E1 and E3

The report asked whether Crohn's disease (CD) target sets differ between microbiome ecotypes, and which species are ecotype-specific Tier-A candidates in E1 and E3. A permutation test supports ecotype-specific targeting. E1 yields 51 Tier-A candidates from two sub-studies. E3 yields 40 candidates from a single study and stays provisional. [src: ibd_phage_targeting]

### Ecotype-specific targeting (H2b)

H2b is supported at high confidence. Under 200 random-label permutations, Jaccard(top-30 E1, top-30 E3) had a null mean of 0.785 ± 0.054. The observed Jaccard was 0.104, with empirical p = 0.000. The report replaced NB04's earlier Jaccard = 0.14 framing. That value was near the random-overlap baseline of about 0.10 for top-30 of about 300 filtered species, and it had no reference distribution. The conclusion survives, but the old statistic does not. [src: ibd_phage_targeting]

### Design of the NB04e meta-analysis

NB04e stratifies the within-substudy CD-versus-nonIBD contrast by ecotype before meta-analysis. This tests whether the canonical CD signature differs by ecotype. It also gives Tier-A lists that are structurally free of leakage. It uses the 4 IBD sub-studies that carry both CD and nonIBD: HallAB_2017, LiJ_2014, IjazUZ_2017 and NielsenHB_2014. [src: ibd_phage_targeting]

Three substudy-by-ecotype cells meet the bar of at least 10 CD and at least 10 nonIBD samples [src: ibd_phage_targeting]:

| Ecotype | Sub-study | CD | nonIBD |
|---|---|---|---|
| E1 | HallAB_2017 | 67 | 41 [src: ibd_phage_targeting] |
| E1 | NielsenHB_2014 | 15 | 239 [src: ibd_phage_targeting] |
| E3 | HallAB_2017 | 22 | 31 [src: ibd_phage_targeting] |

E0 and E2 are not viable. They are healthy-cohort ecotypes with no nonIBD samples from IBD studies. E1 is meta-viable across two sub-studies, while E3 rests on HallAB_2017 alone. [src: ibd_phage_targeting]

### E1 Tier-A (51 candidates)

E1 Tier-A has 51 candidates from HallAB_2017 and NielsenHB_2014 (82 CD / 280 nonIBD). All are 100 % sign-concordant, with FDR < 0.10 and pooled CLR-Δ > 0.5. The report calls the list classical CD pathobionts. It says the list is not the ecotype-marker commensals that NB04's within-ecotype differential abundance spuriously produced. [src: ibd_phage_targeting] The top ten are:

| Rank | Species | CLR-Δ | FDR |
|---|---|---|---|
| 1 | Mediterraneibacter gnavus | +4.85 | 2e-12 [src: ibd_phage_targeting] |
| 2 | Streptococcus salivarius | +3.26 | 2e-9 [src: ibd_phage_targeting] |
| 3 | Streptococcus thermophilus | +2.69 | 4e-6 [src: ibd_phage_targeting] |
| 4 | Erysipelatoclostridium innocuum | +2.65 | 4e-7 [src: ibd_phage_targeting] |
| 5 | Streptococcus parasanguinis | +2.44 | 2e-6 [src: ibd_phage_targeting] |
| 6 | Enterocloster asparagiformis | +2.41 | 2e-9 [src: ibd_phage_targeting] |
| 7 | Intestinibacter bartlettii | +2.36 | 3e-5 [src: ibd_phage_targeting] |
| 8 | Hungatella symbiosa | +2.23 | 1e-5 [src: ibd_phage_targeting] |
| 9 | Gordonibacter pamelaeae | +2.18 | 2e-5 [src: ibd_phage_targeting] |
| 10 | Erysipelatoclostridium ramosum | +2.16 | 4e-6 [src: ibd_phage_targeting] |

The full list is in data/nb04e_within_ecotype_meta.tsv. [src: ibd_phage_targeting]

### Interpretation of E1 candidates

These readings are the report's own interpretation of the E1 list.

- **Oral streptococci.** S. salivarius, S. thermophilus and S. parasanguinis are oral-cavity species. The report reads their CD-stool enrichment as consistent with the oral-gut ectopic-colonization literature. [src: ibd_phage_targeting] It cites S. salivarius as a salivary biomarker for orofacial granulomatosis co-occurring with CD. [src: ibd_phage_targeting] See also [[entities/streptococcus-salivarius]].
- **S. thermophilus caveat.** It occurs in anti-inflammatory multi-strain probiotics, so its species-level CD enrichment does not establish pathobiont status. NB05 uses strain-level literature and engraftment evidence to disambiguate it. [src: ibd_phage_targeting]
- **E. innocuum.** The report describes it as a vancomycin-resistant IBD pathobiome. It is linked to creeping-fat formation and intestinal strictures in CD, and to reduced UC remission rates, with FMT under evaluation as an intervention. [src: ibd_phage_targeting] Among E1 Tier-A candidates, it has the strongest stand-alone clinical-association evidence independent of this project's data. [src: ibd_phage_targeting]
- **Clostridial candidates.** E. asparagiformis, I. bartlettii, H. symbiosa, E. ramosum and the related E. bolteae, E. clostridioformis and E. citroniae belong to the Lachnospiraceae / Erysipelotrichaceae expansion of the Bacteroides-2 dysbiosis subtype that defines E1. [src: ibd_phage_targeting] The report reads their presence as underlying ecology, not ecotype-marker artifact. Within-substudy meta-analysis controls the selection-on-outcome pattern behind the original NB04 E1 list. [src: ibd_phage_targeting]
- **G. pamelaeae.** It produces urolithins from dietary ellagitannins and increases during microbiome recovery from a dysbiosis-inducing insult. [src: ibd_phage_targeting] The report finds its CD enrichment difficult to interpret as pathobiont activity. At the NB04e stage it flagged the species for Tier-A-A4 protective-analog screening in NB05. [src: ibd_phage_targeting] That was an interim flag. NB05 scoring has since been completed, and its three A4 failures are Anaerostipes hadrus, Clostridium scindens and Roseburia faecis, not G. pamelaeae. [src: ibd_phage_targeting]

### E3 Tier-A (provisional, 40 candidates)

E3 Tier-A has 40 candidates from HallAB_2017 alone (22 CD / 31 nonIBD). [src: ibd_phage_targeting] The top candidates by CLR-Δ are:

- H. symbiosa, +4.64 [src: ibd_phage_targeting]
- M. gnavus, +4.46 [src: ibd_phage_targeting]
- B. coccoides, +4.22 [src: ibd_phage_targeting]
- R. faecis, +4.14 [src: ibd_phage_targeting]
- C. spiroforme, +4.11 [src: ibd_phage_targeting]
- S. salivarius, +4.04 [src: ibd_phage_targeting]
- E. innocuum, +3.68 [src: ibd_phage_targeting]

[[entities/flavonifractor-plautii]] replicates in E3 at +2.26 (FDR 0.02). [src: ibd_phage_targeting]

Blautia wexlerae does not replicate in the stricter E3 × HallAB_2017 test (+0.25, FDR 0.80). It is removed from the NB04d "rock-solid" E3 set, which had relied on cohort-level rather than E3-restricted evidence. [src: ibd_phage_targeting]

The E3 list needs replication in a second cMD-IBD study with both CD and nonIBD in E3. When NB04e was written, that replication was blocked pending ingestion of HMP2 raw data (PENDING_HMP2_RAW). [src: ibd_phage_targeting] NB04h later pulled HMP2 MetaPhlAn3 profiles directly from curatedMetagenomicData. [src: ibd_phage_targeting] Its projection places only 10 of 130 HMP2 subjects in E3, against 106 in E1, so HMP2 cannot provide a second-substudy E3 Tier-A meta-analysis. [src: ibd_phage_targeting] Replication therefore remains blocked by insufficient E3 samples with both diagnosis groups. The E3 list stays provisional until another sub-study supplies at least 10 CD and at least 10 nonIBD E3 samples. [src: ibd_phage_targeting]

## Clostridium scindens paradox, compositional correction and the canonical CD signature

The report asked whether the pooled-analysis call that *Clostridium scindens* is CD-enriched (CD = Crohn's disease) is a real signal or an artifact. In NB00, compositional correction alone did not remove the enrichment. A confound-free within-substudy meta-analysis shows *C. scindens* is CD↑, so the report retracts its earlier "paradox resolved by within-ecotype stratification" claim (H2c). The same meta-analysis recovers the canonical CD signature of pathobionts up and protective commensals down across four IBD (inflammatory bowel disease) sub-studies (242 CD / 369 nonIBD pooled). [src: ibd_phage_targeting]

### The paradox and the compositional test

The preliminary pooled Mann–Whitney analysis called *Clostridium scindens* CD-enriched at log₂FC +2.67. That conflicts with its described protective bile-acid-producing role and its ~79 % prevalence in healthy individuals. The report considered three explanations: compositional artifact, strain heterogeneity, and ecotype mixing in the pooled analysis. [src: ibd_phage_targeting]

NB00 tested the first explanation. It ran a curated battery of 8 protective and 6 reported-pathobiont species under raw relative-abundance Mann–Whitney and under CLR-based Mann–Whitney. [src: ibd_phage_targeting]

- Compositional correction recovered depletion for protective species that raw analysis missed. *F. prausnitzii*, *A. muciniphila*, *R. hominis*, *L. eligens* and *A. rectalis* flipped from nonsignificant (raw) to CD-depleted (CLR). [src: ibd_phage_targeting]
- *Roseburia intestinalis* flipped from raw CD-enriched to CLR CD-depleted, so the proposed artifact pattern reproduced on a second species. [src: ibd_phage_targeting]
- The top reported pathobionts *M. gnavus* (*R. gnavus*), *E. bolteae*, *E. lenta* and *H. hathewayi* were CD-enriched under both methods. [src: ibd_phage_targeting]
- *C. scindens* stayed CD-enriched under both methods (raw log₂FC +5.66; CLR Δ +1.25). NB00 initially concluded that compositional correction alone could not resolve this, leaving strain heterogeneity and ecotype mixing as possible explanations. The later confound-free analysis (see the retraction below) established genuine CD enrichment. [src: ibd_phage_targeting]

The report concludes that pooled relative-abundance Mann–Whitney is systematically under-sensitive for protective-species depletion, because of compositional bias plus pooled-cohort heterogeneity. [src: ibd_phage_targeting]

### Retraction of the within-ecotype resolution

The report first reported *C. scindens* as nonsignificant within ecotypes in NB04. It retracts this: in the NB04c within-IBD-substudy CD-vs-nonIBD meta-analysis, *C. scindens* is CD↑ with pooled CLR-Δ = +1.18, FDR = 1e-8 and 4/4 sign concordance across sub-studies. This result replaces the earlier H2c claim that within-ecotype stratification resolved the paradox. [src: ibd_phage_targeting]

NB04's nonsignificant call came from feature leakage: samples were clustered on taxon abundance, then the same taxon was tested within cluster, which is selection-on-outcome confounding. With leave-one-species-out refitting, *C. scindens* is CD↑ within both E1 and E3 once it is excluded from the clustering input. NB04's nonsignificant *C. scindens* calls in both ecotypes are therefore contradicted. [src: ibd_phage_targeting]

The report no longer treats the enrichment as a paradox. It attributes it to *C. scindens* being more prevalent in the cMD IBD-cohort source studies than in the healthy-cohort source studies. [src: ibd_phage_targeting]

The report also attributes NB04's within-ecotype direction reversals to feature leakage combined with pooled-cohort substudy × diagnosis confounding. Both compositional-bias-aware methods tried on the within-ecotype subsets (CLR-MW and LinDA) share this bias. Agreement between within-ecotype methods alone therefore cannot resolve it. [src: ibd_phage_targeting] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]] and [[entities/clostridium-scindens]].

### The canonical CD signature

Across the four IBD sub-studies (242 CD / 369 nonIBD pooled), the 14-species curated battery gives the expected canonical signature, with strong sign concordance. [src: ibd_phage_targeting] The table below lists 13 of the 14 species; it is partial. Values are pooled CLR-Δ, FDR and sign concordance.

| Species | CLR-Δ | FDR | Sign concordance |
|---|---|---|---|
| *Mediterraneibacter gnavus* | +5.13 | ~0 | 4/4 [src: ibd_phage_targeting] |
| *Eggerthella lenta* | +2.30 | 4e-9 | 4/4 [src: ibd_phage_targeting] |
| *Escherichia coli* | +1.43 | 2e-4 | 3/4 [src: ibd_phage_targeting] |
| *Clostridium scindens* | +1.18 | 1e-8 | 4/4 [src: ibd_phage_targeting] |
| *Enterocloster bolteae* | +1.09 | 3e-6 | 4/4 [src: ibd_phage_targeting] |
| *Hungatella hathewayi* | +0.92 | 5e-4 | 3/4 [src: ibd_phage_targeting] |
| *Bilophila wadsworthia* | +0.07 | n.s. | 3/4 [src: ibd_phage_targeting] |
| *Lachnospira eligens* | −1.01 | 4e-3 | 3/4 [src: ibd_phage_targeting] |
| *Roseburia intestinalis* | −1.14 | 2e-3 | 4/4 [src: ibd_phage_targeting] |
| *Akkermansia muciniphila* | −1.30 | 3e-3 | 3/4 [src: ibd_phage_targeting] |
| *Faecalibacterium prausnitzii* | −1.67 | 9e-8 | 4/4 [src: ibd_phage_targeting] |
| *Roseburia hominis* | −1.77 | 4e-7 | 4/4 [src: ibd_phage_targeting] |
| *Coprococcus eutactus* | −3.09 | 4e-15 | 4/4 [src: ibd_phage_targeting] |

*Bilophila wadsworthia* is a null result: its pooled effect is near zero and not significant. [src: ibd_phage_targeting]

The report also retracts NB04's calls that *F. prausnitzii*, *R. hominis* and *L. eligens* were CD↑ within both E1 and E3 (the "Simpson's paradox" of its original section 5). The confound-free analysis finds them CD↓, consistent with their classical protective-commensal role. [src: ibd_phage_targeting]

## Engraftment-confirmed pathobionts as Crohn's disease drivers

Under the report's confound-free contrast, five of the six donor-2708-engraftment pathobionts are enriched in Crohn's disease (CD), and the earlier within-ecotype reading is retracted. The evidence is one contrast, run within IBD substudies, with FDR < 0.10 and at least 66 % sign concordance as the pass criteria. [src: ibd_phage_targeting]

### Five of six pathobionts pass the CD-up test

Under the within-IBD-substudy contrast, which is not stratified by ecotype, five of the six pathobionts pass as CD↑. The effect sizes are below. [src: ibd_phage_targeting]

| Species | Effect | Detail given |
|---|---|---|
| [[entities/mediterraneibacter-gnavus|M. gnavus]] | +5.13 | FDR 0, 4/4 [src: ibd_phage_targeting] |
| [[entities/eggerthella-lenta|E. lenta]] | +2.30 | FDR 4e-9, 4/4 [src: ibd_phage_targeting] |
| [[entities/escherichia-coli|E. coli]] | +1.43 | FDR 2e-4, 3/4 [src: ibd_phage_targeting] |
| E. bolteae | +1.09 | FDR 3e-6, 4/4 [src: ibd_phage_targeting] |
| H. hathewayi | +0.92 | FDR 5e-4, 3/4 [src: ibd_phage_targeting] |

K. oxytoca is the sixth pathobiont. It fell below the prevalence filter, so the contrast did not test it. [src: ibd_phage_targeting]

### Retraction of the within-ecotype reading

The report states that, under the confound-free design, the classical engraftment pathobionts from donor 2708 → P1 → P2 are unambiguously CD-enriched. This is the opposite of what NB04's within-ecotype analysis suggested. The report replaced NB04's within-ecotype results with this result. The earlier results showed CD↓ in ecotype E1 for all five species, and mixed results in E3: [src: ibd_phage_targeting]

- M. gnavus: E1 CD↓ −2.7, E3 CD↑ +1.6. [src: ibd_phage_targeting]
- E. lenta: E1 CD↓ −2.4, E3 CD↓ −0.8. [src: ibd_phage_targeting]
- E. coli: E1 CD↓ −1.8, E3 CD↓ −0.9. [src: ibd_phage_targeting]
- E. bolteae: E1 CD↓ −1.6, E3 n.s. +0.6. [src: ibd_phage_targeting]
- H. hathewayi: E1 CD↓ −1.4, E3 n.s. −0.1. [src: ibd_phage_targeting]

The report also retracts the NB04 narrative that these pathobionts are ecotype markers and not CD drivers. It now calls them CD drivers under any analysis that controls for study confounding. It attributes the earlier sign reversal to the healthy-control (HC) samples in each ecotype coming from entirely different source studies than the CD samples in the same ecotype. [src: ibd_phage_targeting]

## Confound-free within-substudy design, retraction of NB04 and the stopping rule

The report replaced its original NB04 within-ecotype Crohn's disease (CD) vs healthy-control (HC) analysis with a within-substudy design and retracted two of that analysis's three headline claims. The replacement rests on counts from curatedMetagenomicData, a held-out-species leakage test and a four-criterion stopping rule. The stopping rule had mixed results: two criteria passed and two failed. [src: ibd_phage_targeting]

### Retraction of the original NB04 analysis

The original NB04 analysis (within-ecotype CD-vs-HC CLR Mann–Whitney, committed 2026-04-24 early) is superseded. The report retracts two of its three headline claims. One retracted claim is the NB04 Tier-A list of 33 species (18 in ecotype E1, 15 in E3). [src: ibd_phage_targeting]

The report attributes the retraction to feature leakage. Held-out-species sensitivity Jaccard was E1 = 0.230 and E3 = 0.064, against a > 0.5 leakage-bounded threshold. In an independent confound-free CD-vs-control contrast, 14 of 18 E1 candidates had negative within-substudy effects. The report reads them as ecotype markers, not CD drivers. The report records two generalizable pitfalls from this repair in docs/pitfalls.md: cMD substudy-nesting unidentifiability and feature leakage in cluster-stratified differential abundance (DA). [src: ibd_phage_targeting] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

### Why the pooled design fails

[[entities/curatedmetagenomicdata]] (cMD) pools samples across ≈ 51 source studies. In the ecotype-assigned slice of 8,489 samples, 45 sub-studies have ≥ 10 HC and 5 have ≥ 10 CD. Zero sub-studies contain both HC and CD. Healthy samples come from HC-only studies such as LifeLinesDeep_2016, AsnicarF_2021 and YachidaS_2019. CD samples come from IBD-cohort studies: HallAB_2017, VilaAV_2018, LiJ_2014, IjazUZ_2017 and NielsenHB_2014. [src: ibd_phage_targeting]

A pooled CD-vs-HC linear mixed-effects model with a substudy random effect is therefore structurally unidentifiable, because the random effect perfectly predicts diagnosis. The report verified empirically that `statsmodels.mixedlm` silently failed to converge on every battery species under this design. [src: ibd_phage_targeting]

### The replacement design

The identifiable contrast is CD vs nonIBD within IBD sub-studies. Four cMD studies have ≥ 10 CD and ≥ 10 nonIBD (CD/nonIBD counts):

| Study | CD / nonIBD |
|---|---|
| HallAB_2017 | 89/73 [src: ibd_phage_targeting] |
| LiJ_2014 | 76/10 [src: ibd_phage_targeting] |
| IjazUZ_2017 | 56/38 [src: ibd_phage_targeting] |
| NielsenHB_2014 | 21/248 [src: ibd_phage_targeting] |

Within each sub-study, CLR-Δ is computed on samples processed the same way by the same group. Inverse-variance weighted meta-analysis then combines sub-studies into a cohort-level effect. Stratifying the contrast by ecotype before meta-analysis gives the ecotype-specific effect. The report asserts that this design has no feature-leakage self-reference, because ecotype partitions the samples and CLR-Δ is computed within each partition across sub-studies. [src: ibd_phage_targeting] See [[entities/clr-based-differential-abundance-analysis]].

The rigor-repair pipeline has four steps. NB04b runs bootstrap CIs, leakage-bound sensitivity, leave-one-out (LOO) refit, a Jaccard permutation null and ecotype stability. NB04c is the confound-free within-IBD-substudy CD-vs-nonIBD meta-analysis with LinDA in pure Python. NB04d is the rigor-controlled stopping rule. NB04e is the within-ecotype × within-substudy CD-vs-nonIBD meta-analysis. NB04_within_ecotype_DA.ipynb is superseded by the notebooks NB04b_analytical_rigor_repair, NB04c_rigor_repair_completion, NB04d_stopping_rule and NB04e_option_A_viability. [src: ibd_phage_targeting]

### Stopping rule

Two criteria passed and two failed.

| Criterion | Threshold | Result |
|---|---|---|
| 1. Feature-leakage bound (held-out-species Jaccard) | > 0.5 | 0.230 ✗ (E1), 0.064 ✗ (E3) [src: ibd_phage_targeting] |
| 2. Ecotype-specific Tier-A (NB04e) | ≥ 3 | E1 51 ✓; E3 40 ✓ (single-study) [src: ibd_phage_targeting] |
| 3. Engraftment pathobionts, confound-free contrast | ≥ 3 of 6 | 5/5 tested ✓ (cohort-level) [src: ibd_phage_targeting] |
| 4. Ecotype stability (bootstrap ARI, adjusted Rand index) | > 0.30 | 0.16 ✗ [src: ibd_phage_targeting] |

Criterion 1 fails in both ecotypes. The report concludes that NB04's original within-ecotype Tier-A cannot be trusted directly. It states that the NB04e meta-analysis is structurally immune to this leakage, because its clustering and DA axes are disjoint. [src: ibd_phage_targeting]

Criterion 4 fails. The ecotype framework is marginally stable internally, with ARI 0.13–0.17 across 5 × 80 % subsamples. At this stage the report still treats the framework as usable for downstream stratification, because NB02 projection is deterministic once fit. It is not externally replicated and must be flagged. [src: ibd_phage_targeting]

### Decision for NB05

- **E1:** proceed with the 51-candidate meta-viable Tier-A. It has confound-free, multi-study support, with canonical-pathobiont enrichment at the top. [src: ibd_phage_targeting]
- **E3:** proceed with caveat, using the 40-candidate single-study Tier-A. Replication is the first follow-up, and HMP2 ingestion is the unblock. [src: ibd_phage_targeting]
- **Cross-ecotype:** the 5 engraftment-confirmed pathobionts are cross-ecotype candidates. [src: ibd_phage_targeting]

## External HMP2 replication, NB05 phage target scoring and NB06 pathobiont modules

The report's rigor-controlled input to NB05 phage target scoring was checked in an external cohort, scored down to 6 actionable targets, and placed in co-occurrence modules in NB06. External HMP2 (HMP_2019_ibdmdb) replication supports the Tier-A list at 88.2 % sign-concordance, with two named top-20 failures and a stated cross-study caveat on the ecotype framework itself. [src: ibd_phage_targeting]

### Input set and top candidate

The NB05 input is the deduplicated union of E1 meta-viable Tier-A (51), E3 provisional Tier-A (40) and 5 engraftment-confirmed cross-ecotype pathobionts, which gives 71 unique rigor-controlled candidates. [src: ibd_phage_targeting] M. gnavus is the top candidate across all three categories. [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]].

### External HMP2 replication

The replication data, HMP_2019_ibdmdb, were pulled live using curatedMetagenomicData v3.18 and were not in the cMD_IBD training set. The analysis projected 1,627 samples from 130 subjects onto the K=4 LDA, and 80.4 % of samples had confidence > 0.70. At subject level, ecotype × {CD, UC, nonIBD} gave χ² = 15.61, p = 0.016, so ecotype stratifies disease in HMP2 at significance. [src: ibd_phage_targeting]

E1 Tier-A replicated at 88.2 % sign-concordance, with 45 / 51 candidates CD↑ in both cohorts. The report's summary statement says this includes every top-10 candidate, and lists M. gnavus, S. salivarius, S. thermophilus, E. innocuum, S. parasanguinis, E. asparagiformis, I. bartlettii, H. symbiosa, G. pamelaeae and E. ramosum. [src: ibd_phage_targeting] That summary statement is a slip for S. thermophilus. The report also names two top-20 candidates that failed to replicate: S. thermophilus on effect sign, possibly from cohort-specific dairy exposure, and B. stercoris, which was not significant. S. thermophilus therefore failed sign replication in HMP2. [src: ibd_phage_targeting]

The ecotype framework has real cross-study variance (NB04f LOSO ARI 0.113, where ARI is the adjusted Rand index), although the operational Tier-A is externally validated. [src: ibd_phage_targeting] See [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

### NB05 target scores

Applying the A3–A6 criteria to the 71 unique rigor-controlled candidates gave 6 actionable targets with total_score ≥ 2.5. [src: ibd_phage_targeting]

| Target | Score |
|---|---|
| Hungatella hathewayi (top-scoring) | 4.0 [src: ibd_phage_targeting] |
| Mediterraneibacter gnavus | 3.8 [src: ibd_phage_targeting] |
| Escherichia coli | 3.6 [src: ibd_phage_targeting] |
| Eggerthella lenta | 3.3 [src: ibd_phage_targeting] |
| Flavonifractor plautii | 3.3 [src: ibd_phage_targeting] |
| Enterocloster bolteae | 2.8 [src: ibd_phage_targeting] |

E. coli is associated with MIBiG Colibactin, Yersiniabactin and Enterobactin. Nine Tier-B candidates scored 2.2–2.4. They include S. salivarius (with Salivaricin MIBiG matches), E. asparagiformis, V. parvula and S. parasanguinis. They remain candidates subject to phage-availability promotion in Pillar 4. [src: ibd_phage_targeting]

### NB06 pathobiont modules

CLR+Spearman+Louvain networks on E1_all, E1_CD, E3_all and E3_CD produced 3–7 modules per subnet. In every subnet, 4–5 of the 6 actionable Tier-A candidates co-clustered into a single pathobiont module of 57–84 nodes. The report concludes that multi-target phage cocktails are ecologically appropriate for pathobiont-module members. [src: ibd_phage_targeting]

F. plautii and E. coli show ecotype-specific module membership, relevant to per-patient cocktail specificity in Pillar 5. The report suggests that module-anchor commensals (Butyricicoccus pullicaecorum, Anaerostipes caccae and Lactococcus lactis in E3) may provide functional-driver context for Pillar 3. [src: ibd_phage_targeting]

## Cross-study stability and pathway-feature refit of IBD ecotypes

Three follow-up analyses (NB04f, NB04g, NB04h) tested the ecotype framework and Tier-A claims against cross-study generalization, residual feature leakage and external-cohort replication. This part covers the first two. Leave-one-substudy-out testing failed the report's stability threshold, so the "four reproducible ecotypes" framing needs qualifying. A refit on pathway features recovered the E1 ecotype partly and the others less well. [src: ibd_phage_targeting]

### Leave-one-substudy-out stability (NB04f)

NB04f held out each of the top 8 cMD sub-studies by sample count: LifeLinesDeep_2016, AsnicarF_2021, NielsenHB_2014, VilaAV_2018, LiJ_2014, HallAB_2017, YachidaS_2019 and HansenLBS_2018. For each, it refit K=4 LDA on the remaining samples and projected the held-out samples back. It then Hungarian-aligned the labels and computed the adjusted Rand index (ARI) against the NB01b consensus_ecotype. [src: ibd_phage_targeting]

Mean ARI was 0.113 (range 0.000–0.282), which fails the > 0.30 "stable" threshold. The report calls this more honest than the bootstrap ARI of 0.13–0.17 that NB04b reported. Mean per-sample agreement was 55.0 % (range 16.9 %–85.5 %). The report concludes that the within-cMD ecotype framework is cross-study variable. [src: ibd_phage_targeting]

Sub-studies differed widely:

| Sub-study | Agreement with consensus |
|---|---|
| LifeLinesDeep | 85.5 % (ARI 0.21) [src: ibd_phage_targeting] |
| HansenLBS | 65 % [src: ibd_phage_targeting] |
| AsnicarF | 38 % [src: ibd_phage_targeting] |
| VilaAV | 17 % [src: ibd_phage_targeting] |

The report attributes part of the gap to the consensus itself. The NB01b LDA+GMM consensus had only 48.9 % cross-method agreement, so some of the gap is an LDA–consensus disagreement baseline. [src: ibd_phage_targeting]

### Pathway-feature refit (NB04g)

NB04g refit K=4 LDA on fact_pathway_abundance. It used 3,145 CMD_IBD samples and 2,000 top-variance HUMAnN3 pathways after prevalence and informative filtering. It compared the result with the taxon-based consensus_ecotype on the same samples. Agreement was ARI = 0.113 and 50.6 % per sample. [src: ibd_phage_targeting]

Agreement varied by ecotype:

| Ecotype | Agreement | n |
|---|---|---|
| E1 | 65.3 % | 1,839 [src: ibd_phage_targeting] |
| E2 | 47.4 % | 19 [src: ibd_phage_targeting] |
| E3 | 30.7 % | 1,244 [src: ibd_phage_targeting] |
| E0 | 0 % | 43 [src: ibd_phage_targeting] |

E0 is the healthy-dominant ecotype and is rare in the CMD_IBD pathway cohort. [src: ibd_phage_targeting]

The report reads the E1 result as the meaningful one: the E1 taxon-ecotype is substantially recoverable from a disjoint pathway feature basis. It reads the ecotype structure as mixed ecological and taxonomic, not purely either. E3 is less recoverable, and together with NB04e's single-study E3 evidence this supports a provisional E3 Tier-A framing. [src: ibd_phage_targeting]

The pathway refit is within-disease only. fact_pathway_abundance covers CMD_IBD and has no healthy-control pathway coverage. [src: ibd_phage_targeting]

## External replication of ecotypes and Tier-A candidates in HMP2

The report projected an independent cohort, HMP2, onto its ecotypes and asked whether the ecotypes stratify disease and whether the E1 Tier-A phage-target candidates replicate there. Both held: projected ecotypes stratified diagnosis (χ² = 15.61, p = 0.016), and 45 of 51 E1 Tier-A candidates (88.2 %) were sign-concordant. The report concludes the NB05 Tier-A list is validated and the cross-study-variable ecotype framework is externally usable. [src: ibd_phage_targeting]

### Cohort and projection

HMP2 profiles came from curatedMetagenomicData v3.18 (see [[entities/curatedmetagenomicdata]]). They comprised 1,627 samples, 130 subjects and 582 species, with 255/335 training-feature overlap after synonymy. HMP2 (`HMP_2019_ibdmdb`) was absent from the CMD_IBD training substudy list. It is therefore a held-out cohort that uses the same MetaPhlAn3 classifier namespace as the training data. The report states that this avoids the Kaiju–MetaPhlAn3 fragility that affects the UC Davis GMM projection. [src: ibd_phage_targeting]

Projection confidence was high: the median maximum LDA posterior was 0.861, and 80.4 % of samples had a maximum posterior above 0.70. [src: ibd_phage_targeting]

At subject level (n=130), HMP2 concentrated in E1 (106 subjects, 82 %), with E2 at 11, E3 at 10 and E0 at 3. The report notes that HMP2 skews more toward E1 than cMD, whose distribution is more balanced between E1 and E3. It suggests this likely reflects HMP2's recruitment of newly diagnosed or milder IBD rather than flare-dominated severe disease. [src: ibd_phage_targeting]

Subject-level ecotype stratified CD (Crohn's disease), UC and nonIBD diagnosis (χ² = 15.61, p = 0.016). [src: ibd_phage_targeting]

### Tier-A replication in E1

The test compared CD with nonIBD CLR-Δ per species within HMP2-projected E1 samples (593 CD / 337 nonIBD) and cross-referenced the 51-candidate NB04e E1 Tier-A list. Of these, 45 / 51 (88.2 %) were sign-concordant, with both CD-positive. [src: ibd_phage_targeting]

Top replicators, with HMP2 effect and FDR:

| Species | Effect | FDR |
|---|---|---|
| M. gnavus | +1.08 | 3e-13 [src: ibd_phage_targeting] |
| E. asparagiformis | +0.89 | 1e-21 [src: ibd_phage_targeting] |
| H. symbiosa | +1.18 | 6e-22 [src: ibd_phage_targeting] |
| E. innocuum | +0.28 | 4e-16 [src: ibd_phage_targeting] |
| E. bolteae | +1.27 | 2e-18 [src: ibd_phage_targeting] |
| E. clostridioformis | +1.04 | 2e-21 [src: ibd_phage_targeting] |

See also [[entities/mediterraneibacter-gnavus]].

### Failures to replicate

Only 2 of the top 20 E1 Tier-A candidates failed: S. thermophilus and Bacteroides stercoris. S. thermophilus was sign-discordant, with a slightly negative HMP2 E1 effect. The report suggests this potentially reflects differential dairy exposure in HMP2 versus the HallAB/NielsenHB cohorts. B. stercoris was sign-discordant and not significant. [src: ibd_phage_targeting]

### Caveats

The report calls the ecotype-reproducibility caveat honestly stated but bounded: the framework varies across studies, yet remains externally usable. The dairy-exposure explanation for S. thermophilus and the milder-disease explanation for the E1 skew are the report's suggestions, not tested results. [src: ibd_phage_targeting]

### Methods

The workflow used notebooks NB04f, NB04g and NB04h. HMP2 was pulled with `pull_hmp2_metaphlan3.R` against curatedMetagenomicData v3.18. [src: ibd_phage_targeting]

## NB05 Tier-A scoring and prioritized phage-target list

NB05 scored 71 unique rigor-controlled IBD (inflammatory bowel disease) target candidates on four criteria (A3–A6) and found 6 actionable targets, with Hungatella hathewayi ranked first. For Enterocloster bolteae, the initial NB05 catalog lookup found no BGC hit and flagged this as a potential blind spot. The report's later NB08a section (BGC × pathobiont enrichment, H3c) supersedes that observation with a detected E. bolteae BGC repertoire. [src: ibd_phage_targeting]

### Candidate set and scoring criteria

Total Tier-A score is A3/5 + A4 + A5 + A6, with range 0–4 and an actionable threshold of 2.5. [src: ibd_phage_targeting]

- **A3, literature and cohort CD (Crohn's disease) association (0–5).** It counts five independent signals: the confound-free meta-analysis, HMP2 external replication, the Kumbhari differential reference, UHGG-indexed IBD associations and curated phage-biology targets. [src: ibd_phage_targeting] The Kumbhari signal uses log₂FC > 0.5 and FDR < 0.10. [src: ibd_phage_targeting] A3 scores are 0 for 13 candidates, 1 for 22, 2 for 25, 3 for 5, 4 for 5 and 5 for 1. [src: ibd_phage_targeting]
- **A4, protective-analog exclusion (0 or 1).** A candidate fails if its within-IBD-substudy CD-versus-nonIBD effect is negative or if it is on the curated protective-species list. [src: ibd_phage_targeting] That list holds F. prausnitzii, A. muciniphila, R. intestinalis, R. hominis, L. eligens, A. rectalis, C. scindens, C. eutactus, B. adolescentis and B. longum. [src: ibd_phage_targeting] Three candidates fail: Anaerostipes hadrus with a −0.32 confound-free effect [src: ibd_phage_targeting], Clostridium scindens because it is on the protective list [src: ibd_phage_targeting], and Roseburia faecis with a −2.74 effect. [src: ibd_phage_targeting]
- **A5, engraftment or strain adaptation (0, 0.5 or 1).** The 5 donor-2708-engraftment pathobionts (M. gnavus, E. lenta, E. coli, E. bolteae, H. hathewayi) get 1.0. [src: ibd_phage_targeting] Kumbhari strain-competition disease dominance or an IBD-adapted-strain gene signal gets 0.5. [src: ibd_phage_targeting] Three candidates reach the 0.5 tier: A. hadrus, B. cellulosilyticus and F. plautii. [src: ibd_phage_targeting]
- **A6, BGCs.** BGC counts come from ref_bgc_catalog, with synonymy-inverted matching so that pre-GTDB names such as "Ruminococcus gnavus" match canonical Mediterraneibacter gnavus. [src: ibd_phage_targeting] A candidate scores 1.0 if at least one BGC contains CD-enriched CB-ORFs (effect > 0.5 and FDR < 0.05 in ref_cborf_enrichment). [src: ibd_phage_targeting] Fourteen candidates score 1.0. [src: ibd_phage_targeting]

The A6 examples below are the initial NB05 lookup counts used as scoring inputs. They are not the later genomic repertoire counts the report gives in its NB08a section (BGC × pathobiont enrichment, H3c). [src: ibd_phage_targeting]

| Candidate | BGCs (NB05 lookup) | Detail |
|---|---|---|
| M. gnavus | 39 | 26 CD-enriched CB-ORFs, the largest count at NB05 scoring [src: ibd_phage_targeting] |
| E. coli | 93 | MIBiG matches to Colibactin, Yersiniabactin, Enterobactin [src: ibd_phage_targeting] |
| S. salivarius | 98 | Salivaricin 9, Salivaricin A, Cochonodin I [src: ibd_phage_targeting] |
| S. parasanguinis | 51 | 11 CD-enriched [src: ibd_phage_targeting] |
| H. hathewayi | 6 | 4 CD-enriched [src: ibd_phage_targeting] |

### Actionable targets

Six of the 71 scored candidates pass the 2.5 threshold. [src: ibd_phage_targeting] Candidates with their own pages: [[entities/mediterraneibacter-gnavus]], [[entities/escherichia-coli]], [[entities/eggerthella-lenta]], [[entities/flavonifractor-plautii]]. The BGC figures in the table are NB05 scoring inputs, not the later NB08a repertoire results. [src: ibd_phage_targeting]

| Rank | Candidate | Total | Membership and support |
|---|---|---|---|
| 1 | Hungatella hathewayi | 4.0 | E1 and engraftment; all 5 A3 signals pass; at NB05 scoring, 6 BGCs with 4 CD-enriched CB-ORFs [src: ibd_phage_targeting] |
| 2 | Mediterraneibacter gnavus | 3.8 | E1, E3_prov and engraftment; 4/5 A3; at NB05 scoring, 39 BGCs with 26 CD-enriched CB-ORFs, linked to the inflammatory glucorhamnan mechanism [src: ibd_phage_targeting] |
| 3 | Escherichia coli | 3.6 | E1 and engraftment; at NB05 scoring, MIBiG matches to Colibactin, Yersiniabactin, Enterobactin [src: ibd_phage_targeting] |
| 4 | Eggerthella lenta | 3.3 | E1 and engraftment; 4/5 A3 [src: ibd_phage_targeting] |
| 5 | Flavonifractor plautii | 3.3 | E1 and E3_prov; Kumbhari strain competition and a BGC with CD-enriched CB-ORFs [src: ibd_phage_targeting] |
| 6 | Enterocloster bolteae | 2.8 | E1 and engraftment; supported by engraftment, with no BGC hit in the initial NB05 catalog lookup [src: ibd_phage_targeting] |

The no-hit result for E. bolteae was a gap in the initial NB05 catalog lookup, which NB05 flagged as a potential blind spot. The report's NB08a section supersedes it with a detected BGC repertoire for E. bolteae. [src: ibd_phage_targeting]

### Tier-B candidates

The sub-threshold Tier-B candidates score 2.2–2.4: Enterocloster asparagiformis, Streptococcus salivarius, E. citroniae, E. clostridioformis, Blautia coccoides, Veillonella atypica, S. parasanguinis, Actinomyces oris and V. parvula. They have BGC evidence, pass A4 and have A3 = 1–2 signals, but lack direct engraftment or strain-adaptation evidence. The report allows Pillar 4 phage-targetability scoring to promote any of them on B-tier phage-availability evidence. [src: ibd_phage_targeting]

### Hand-off and status

The scored TSV data/nb05_tier_a_scored.tsv is the authoritative hand-off to NB06 co-occurrence networks and Pillar 4 phage-target scoring. The report declares Pillar 2 fully closed after four steps: rigor-controlled Tier-A analysis, external replication on HMP2, prioritization of 6 actionable targets of 71, and mapping of a single pathobiont co-occurrence module. It treats the scored, module-assigned and hub-ranked Tier-A targets as the complete input package for phage-availability analysis (Pillar 4) and UC Davis per-patient cocktail drafts (Pillar 5). [src: ibd_phage_targeting]

NB05 was run through run_nb05.py rather than nbconvert because of an environment-specific numpy.bool serialization issue when saving the notebook. The report regards the outputs pre-populated in the committed notebook as authoritative. [src: ibd_phage_targeting]

## H3 falsifiability framework and sub-hypothesis verdicts

The report tests its H3 falsifiability framework in twelve Pillar 3 notebooks. They span pathway, BGC, metabolite, strain and serology granularities, plus a multi-omics joint factor pilot. All 8 H3 sub-hypotheses received formal verdicts. The score is 5 SUPPORTED + 1 PARTIALLY SUPPORTED + 2 PARTIAL + 1 NOT SUPPORTED. The two PARTIAL verdicts have different causes. H3e's PARTIAL reflects a structural single-cohort caveat. H3a-new's PARTIAL rests on evidence: NB09c rejected cross-feeding, and the report reframed the coupling as shared-environment co-occurrence. [src: ibd_phage_targeting]

### Verdict table

| Sub-hypothesis | Notebook | Verdict | Key numbers |
|---|---|---|---|
| H3a (a): within-IBD-substudy CD-vs-nonIBD pathway differential abundance | NB07a | SUPPORTED | 52 CD-up MetaCyc pathways, perm-null mean 0.077 [src: ibd_phage_targeting] |
| H3a (b): CD-up pathways concentrate in IBD-mechanism MetaCyc class themes | NB07_v1.8 | SUPPORTED | iron/heme dominant theme OR=8.1 (FDR 7e-6) [src: ibd_phage_targeting] |
| H3a (c): pathway-pathobiont attribution recapitulates known mechanism biology | NB07a | SUPPORTED | 137 pairs at \|ρ_meta\|>0.4 [src: ibd_phage_targeting] |
| H3a-new: module-anchor commensal × pathobiont metabolic coupling | NB07c + NB09c | PARTIAL, reframed as shared-environment | only 7 strict triangles [src: ibd_phage_targeting] |
| H3b: Kumbhari strain-adaptation gene content separates disease- from health-adapted strains | NB10a | SUPPORTED | IBD-biased adaptation OR=1.38 (p=2.4e-6) [src: ibd_phage_targeting] |
| H3c: BGC-encoded inflammatory mediators localize to a minority of Tier-A pathobionts | NB08a | PARTIALLY SUPPORTED | iron-siderophore OR=44, genotoxin OR=234 [src: ibd_phage_targeting] |
| H3d-DA: CD-up metabolite signatures concentrate in IBD-relevant chemical classes | NB09a | SUPPORTED | polyamines OR=14.6, long-chain PUFAs OR=7.9 [src: ibd_phage_targeting] |
| H3d-clust: metabolite clustering is more stable cross-cohort than taxonomy | NB09d | NOT SUPPORTED | cross-cohort LOSO ARI=0.000 [src: ibd_phage_targeting] |
| H3e: antibody titers correlate with Tier-A pathobiont abundance | NB11 | PARTIAL | top \|r\|=0.31 (FDR 0.40) [src: ibd_phage_targeting] |

### Supported sub-hypotheses

Pathway-level and metabolite-level differential-abundance hypotheses held up. NB07a found 52 CD-up MetaCyc pathways against a permutation-null mean of 0.077. Iron/heme was the dominant theme, with OR=8.1 (FDR 7e-6). NB07a reported 137 pathway-pathobiont pairs at |ρ_meta|>0.4, including heme with [[entities/escherichia-coli|Escherichia coli]] at ρ=0.640. [src: ibd_phage_targeting]

For H3b, NB10a reported IBD-biased adaptation enrichment of OR=1.38 (p=2.4e-6) and housekeeping depletion of OR=0.62 (p=6.4e-20). For H3d-DA, NB09a reported polyamines at OR=14.6 and long-chain PUFAs at OR=7.9, in 50 CD vs 26 nonIBD subjects. [src: ibd_phage_targeting]

### Partial and unsupported sub-hypotheses

H3c was only partially supported. The iron-siderophore (OR=44) and genotoxin (OR=234) signals were restricted to E. coli within the Tier-A core. [src: ibd_phage_targeting]

For H3a-new, NB09c rejected cross-feeding. It found only 7 strict triangles, and lactate associations had opposite sign for A. caccae versus the pathobionts. The report therefore reframed the coupling as shared-environment. It concludes that paired sample-level metabolite-metagenomics can disambiguate cross-feeding from shared-environment effects. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

H3d-clust was NOT SUPPORTED. Cross-cohort LOSO ARI (adjusted Rand index) was 0.000, with cohort batch dominating, so taxonomy remains the primary ecotype framework. The report concludes that m/z-bridge metabolite-feature clustering requires batch correction. [src: ibd_phage_targeting] See [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

H3e received a PARTIAL verdict, with top |r|=0.31 at FDR 0.40. The report calls its single-cohort limitation structural under plan v1.7. [src: ibd_phage_targeting]

### Supporting analyses

NB09b provides a cross-cohort metabolomics bridge to FRANZOSA_2019. NB09d tests metabolite-feature ecotype stability. The NB07d multi-omics CCA pilot recapitulates the entire CD-vs-nonIBD signal in a single joint factor. [src: ibd_phage_targeting]

## Cross-corroborated iron and bile-acid mechanism narratives

The Pillar 3 closure synthesis reports two independent six-line cross-corroboration narratives, one on iron acquisition and one on bile-acid 7α-dehydroxylation. The report says each narrative demonstrates one biological claim across multiple analytical granularities. [src: ibd_phage_targeting] The first five lines of each narrative are listed notebook results, and the sixth line is literature. The bile-acid narrative includes a null result and several small correlations, which are noted below.

### Iron and heme narrative centred on Escherichia coli

The six lines point to [[entities/escherichia-coli]] as the carrier of iron biology in Crohn's disease (CD). They span a database match, sample-level and cohort-level pathway results, and genomic content. [src: ibd_phage_targeting]

- Database match: NB05 §5g matches E. coli to Yersiniabactin, Enterobactin and Colibactin in MIBiG. [src: ibd_phage_targeting]
- Sample-level pathway by species: NB07a §c associates heme biosynthesis with E. coli at ρ=0.640. [src: ibd_phage_targeting]
- Cohort-level pathway class: NB07 v1.8 §9 finds the iron/heme MetaCyc-class theme dominant among CD-up pathways (OR=8.1, FDR 7e-6). [src: ibd_phage_targeting]
- Species concentration: NB07c §2 finds iron-pathway covariation concentrated on E. coli, with mean ρ=0.45 versus 0.13 for A. caccae. [src: ibd_phage_targeting]
- Genomic content: NB08a §2 finds iron-siderophore BGCs 44× enriched in the Tier-A core, driven entirely by E. coli's 54 iron MIBiG BGCs. [src: ibd_phage_targeting]
- Literature: the report ties this to Dalmasso 2021 (yersiniabactin), Prudent 2021 (LF82 phagolysosomal survival), Dogan 2014 (adherent-invasive E. coli, AIEC, iron-pathway enrichment), Veziant 2016 (colibactin-CRC) and Dubinsky 2022 (IBD E. coli genomic adaptations). [src: ibd_phage_targeting]

See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]] for the wider question.

### Bile-acid 7α-dehydroxylation narrative

The report names F. plautii, E. lenta and E. bolteae as active 7α-dehydroxylating species in the CD pathobiont module. [src: ibd_phage_targeting] Its lines combine tiering, a pathway result, a substrate-pool result, paired correlations and a null.

- Tiering: NB05 places [[entities/flavonifractor-plautii]], [[entities/eggerthella-lenta]] and E. bolteae in actionable Tier-A. [src: ibd_phage_targeting]
- Pathway: the stratified-pathway analysis (NB07b, "8. NB07b — Stratified-pathway DA per Tier-A-core species") gives F. plautii 0 CD-up and 2 CD-down pathways. The NB07 v1.8 H3a (b) retest also gives F. plautii 0 CD-up pathways. The narrative's pathway line therefore does not rest on a CD-up F420-bile-acid pathway in F. plautii. [src: ibd_phage_targeting]
- Substrate pool: NB09a §12 finds tauro-α/β-muricholate and free taurine CD-up at subject level, which the report reads as substrate-pool elevation. [src: ibd_phage_targeting]
- Paired substrate-product signatures (NB09c §13): F. plautii correlates with cholate at ρ=−0.26 and lithocholate at ρ=+0.15. [src: ibd_phage_targeting] E. bolteae correlates with deoxycholate at ρ=+0.17 and lithocholate at ρ=+0.18. [src: ibd_phage_targeting] E. lenta correlates with ketodeoxycholate at ρ=−0.14. [src: ibd_phage_targeting]
- Null result: NB10a finds 0 FDR-passing strain-adaptation genes for F. plautii. The report reads this as a species-abundance-mediated mechanism, with no within-species escape route through gene-content selection. [src: ibd_phage_targeting]
- Literature: Franzosa 2019 (canonical IBD bile-acid 7α-dehydroxylation deficit) and Devlin & Fischbach 2015 (bai operon mechanism in Clostridium scindens-like bacteria). [src: ibd_phage_targeting]

See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]] for the ecological cost of targeting these species.

## Tier-A pathobiont profiles and phage-target design framework

The report profiles six Tier-A pathobionts (species scored for phage targeting). It also sets out a design framework that turns those profiles into per-ecotype target lists and per-patient cocktails. The profiles come from a closure synthesis of two mechanism narratives. They give each species a Tier-A score, an iron-specialization call, a bile-acid-network status, a mediation mechanism and a phage priority tier. [src: ibd_phage_targeting]

### Tier-A species profiles

Hungatella hathewayi, Mediterraneibacter gnavus and Escherichia coli get Tier-1 priority, and Flavonifractor plautii, Enterocloster bolteae and Eggerthella lenta get Tier-2. The Tier-2 species are active or partial 7α-dehydroxylators, which carries a bile-acid coupling cost. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]] and [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

| Species | Tier-A score | Iron specialization | Bile-acid role | Mediation | Priority |
|---|---|---|---|---|---|
| Hungatella hathewayi | 4.0 | none | not in network | species abundance plus within-carrier biosynthesis-up/sugar-down shift | Tier-1, low bile-acid cost [src: ibd_phage_targeting] |
| Mediterraneibacter gnavus | 3.8 | none | not in network | species abundance | Tier-1, low bile-acid cost [src: ibd_phage_targeting] |
| Escherichia coli | 3.6 | dominant (Yersiniabactin/Enterobactin/Colibactin) | not in network | strain content, AIEC (adherent-invasive Escherichia coli) subset | Tier-1 with strain resolution, low bile-acid cost [src: ibd_phage_targeting] |
| Flavonifractor plautii | 3.3 | weak | active 7α-dehydroxylator | species abundance | Tier-2, highest bile-acid cost [src: ibd_phage_targeting] |
| Eggerthella lenta | 3.3 | none | partial 7α-dehydroxylator | drug metabolism | Tier-2, moderate bile-acid cost [src: ibd_phage_targeting] |
| Enterocloster bolteae | 2.8 | none | active 7α-dehydroxylator | mixed | Tier-2, moderate bile-acid cost [src: ibd_phage_targeting] |

### Species notes

**H. hathewayi** has the highest score, and the report says broad targeting is acceptable. [src: ibd_phage_targeting]

**[[entities/mediterraneibacter-gnavus|M. gnavus]]**: The report calls its mucin-degradation mechanism well characterized and describes it as a mucin-glucorhamnan producer per Henke 2019. The report labels its mechanism species-abundance-mediated. Notebook NB10a (the Kumbhari strain-adaptation gene predictor) did not test it, because M. gnavus is not in the Kumbhari panel; among the six Tier-A species only F. plautii was tested there. [src: ibd_phage_targeting]

**[[entities/escherichia-coli|E. coli]]**: Its strain-content mediation rests on within-carrier Crohn's disease (CD)-down results in NB07b and 54 iron MIBiG clusters in NB08a. The report requires strain-resolved targeting of the pks/Yersiniabactin/Enterobactin-positive AIEC subset. [src: ibd_phage_targeting] See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

**[[entities/flavonifractor-plautii|F. plautii]]**: Its 7α-dehydroxylator status rests on NB09c §13 correlations (ρ × cholate=−0.26, × lithocholate=+0.15). NB10a gives an informative null for its species-abundance mediation. The report says depletion shifts the bile-acid pool toward inflammatory primary tauro-conjugated forms. It suggests considering co-administered UDCA or a bile-acid-binding agent. [src: ibd_phage_targeting]

**E. bolteae**: NB09c correlations are ×deoxycholate=+0.17 and ×lithocholate=+0.18. [src: ibd_phage_targeting]

**[[entities/eggerthella-lenta|E. lenta]]**: Its partial 7α-dehydroxylation rests on NB09c ×ketodeoxycholate=−0.14. Its drug-metabolism mechanism involves Cgr2 (Koppel 2018), with NB08a CB-ORF CD-DOWN 54%. Because its primary CD association is non-BGC drug metabolism, the report suggests strain resolution may not be required. [src: ibd_phage_targeting]

### Design framework

1. **Ecotype assignment.** Stool MetaPhlAn3 data are projected onto the ecotypes (NB02-style) to give E0, E1 or E3. E2 is absent in active CD. [src: ibd_phage_targeting]
2. **Per-ecotype target lists** (NB04e + NB06). The E1_CD module 0 list has H. hathewayi, F. plautii, E. bolteae, E. lenta and M. gnavus. [src: ibd_phage_targeting] The E3_CD module 1 list has E. lenta, H. hathewayi, E. coli and M. gnavus. [src: ibd_phage_targeting] F. plautii is E1-specific and E. coli is E3-specific. [src: ibd_phage_targeting]
3. **Phage availability** (Pillar 4, NB12+). Availability was assessed through literature curation, E. coli susceptibility data in [[entities/phagefoundry|PhageFoundry]] and endogenous phageome evidence. PhageFoundry covers only E. coli among the six targets. Queries of external phage databases (INPHARED, IMG/VR) remain out-of-scope future work, so matching of all Tier-1 and Tier-2 candidates to phages is not complete. E. coli AIEC has direct phage-therapy precedent (Galtier 2017). [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].
4. **Per-patient cocktail draft** (Pillar 5, NB15+). It covers the 23 UC Davis patients, combining ecotype, Tier-A profile, bile-acid coupling cost annotations and medication harmonization. [src: ibd_phage_targeting] Patient 6967's longitudinal E1 ↔ E3 shift is the central per-patient stability test. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]] and [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]].

The report states that the H3 framework and the CC1 integrative pilot give Pillar 5 a mechanistically grounded multi-attribute decision framework, not a single-axis Tier-A score. [src: ibd_phage_targeting]

## Pathway differential abundance and pathobiont attribution in Crohn's disease

NB07a, the first Pillar 3 notebook, tested differential abundance of MetaCyc pathways between Crohn's disease (CD) and non-IBD samples. It also correlated pathways with Tier-A pathobionts. It judged H3a v1.7 partially supported: 2 of 3 clauses passed, and clause (b) was structurally degenerate rather than a fundamental refutation. Pathway attribution was dominated by [[entities/escherichia-coli]]. One actionable species, E. bolteae, had 0 Tier-A pathway pairs above 0.4. [src: ibd_phage_targeting]

### Design and inputs

NB07a ran under RESEARCH_PLAN.md v1.7 norms, set after adversarial review. Its primary contrast was a within-IBD-substudy CD-vs-nonIBD meta-analysis on HUMAnN3 MetaCyc `fact_pathway_abundance`, restricted to CMD_IBD. For the pathway modality, 3 substudies were robust (HallAB_2017, IjazUZ_2017, NielsenHB_2014) and 1 was a boundary case (LiJ_2014, nonIBD = 10). This replaced the "4 meta-viable" framing that v1.6 had inherited from NB04e's taxonomic-modality counts. VilaAV_2018 was excluded (CD = 216, nonIBD = 0). A 10%-prevalence filter kept 409 of 575 unstratified MetaCyc pathways. [src: ibd_phage_targeting]

### Differential abundance (clause a)

Clause (a) passed. Pathways passing FDR < 0.10 with |effect| > 0.5 numbered 52 CD-up and 22 CD-down, 74 in either direction. The permutation-null mean for the CD-up count was 0.077 ± 0.87, with empirical p < 0.001. [src: ibd_phage_targeting]

### Pathway–pathobiont attribution (clause c)

Clause (c) passed with max |ρ_meta| = 0.797, against a null of 0.177 ± 0.019 (empirical p < 0.001). There were 137 pathway-pathobiont pairs with |ρ_meta| > 0.4, all 100% sign-concordant across the 3 robust substudies. The top 25 pairs were all E. coli pathways, and their biology recapitulated known adherent-invasive E. coli (AIEC) biology. [src: ibd_phage_targeting] Selected top pairs:

| Rank | ρ_meta | Pathway | Context given |
|---|---|---|---|
| 1 | 0.797 | GLYOXYLATE-BYPASS | Fat utilization in fasting/inflamed gut; AIEC adaptation to bile-acid environment [src: ibd_phage_targeting] |
| 5 | 0.725 | PWY-6803 phosphatidylcholine acyl editing | Trimethylamine (TMA) precursor pathway; links to NB05 H. hathewayi A6 [src: ibd_phage_targeting] |
| 6 | 0.707 | PWY-7385 1,3-propanediol biosynthesis | eut/pdu pathway, a classical AIEC virulence factor [src: ibd_phage_targeting] |
| 12 | 0.685 | Allantoin degradation to glyoxylate | Purine recycling under inflammation [src: ibd_phage_targeting] |
| 13 | 0.683 | 2-methylcitrate cycle I | Propionate detoxification [src: ibd_phage_targeting] |
| 19 | 0.640 | Heme biosynthesis from glycine | Iron metabolism; ties to NB05 E. coli Yersiniabactin MIBiG match [src: ibd_phage_targeting] |
| 25 | 0.617 | L-arginine degradation II (AST pathway) | AA-decarboxylation, one of the 7 a-priori categories [src: ibd_phage_targeting] |

### Which species carry the signal

E. coli accounted for 105 pairs > 0.4, or 76% of total signal. The other Tier-A counts were H. hathewayi 16, M. gnavus 8, F. plautii 7, E. lenta 1 and E. bolteae 0. The report attributes E. coli's dominance to three factors: a specialized AIEC repertoire well matched to MetaCyc, higher relative-abundance variance, and better HUMAnN3 representation of its genome than of more obligate-anaerobe Tier-A members such as E. lenta and E. bolteae. [src: ibd_phage_targeting]

E. bolteae had zero pathway attribution despite being NB05-actionable. The report hypothesizes that its CD-up signal lies at the BGC level (testable via NB08) or the Kumbhari strain-frequency level (NB10a `fact_strain_competition`) rather than the HUMAnN3-pathway level. [src: ibd_phage_targeting]

### Outputs

The notebook wrote 409 pathways with meta statistics, 2,454 pathway × Tier-A-core species pairs with per-substudy and meta ρ, and the formal H3a v1.7 verdict with all permutation-null statistics. [src: ibd_phage_targeting]

## Category coherence of CD-up pathways (H3a clause b) and iron/heme convergence

The report asked whether CD-up MetaCyc pathways concentrate in a set of seven a-priori IBD-mechanism categories (H3a clause b). Under the v1.7 regex categories the answer was a degenerate failure. The v1.8 retest used a MetaCyc class hierarchy and reversed that verdict. Iron/heme acquisition met the support criteria in the cohort-level test (Fisher's exact test, 12 themes). The report ties the reversal to the category schema, not to new data. [src: ibd_phage_targeting]

### Earlier result: v1.7 regex categories (replaced)

The NB07a clause (b) FAIL came from regex matching: only 44 / 409 background pathways matched the 7 a-priori MetaCyc categories. Only 3 of 52 CD-up pathways fell in those categories, so the test had about zero power, and the null also showed 100% top-3 concentration. The report replaced this verdict with the v1.8 result. At that stage the unstratified CMD_IBD signal did not preferentially load on bile-acid 7α-dehydroxylation, mucin degradation, sulfidogenesis, TMA/TMAO, eut/pdu, polyamine or AA-decarb. Instead it captured broader themes of heme/iron, glyoxylate, fat metabolism and allantoin/purines. [src: ibd_phage_targeting]

NB07b re-tested clause (b) at species resolution, using HUMAnN3 stratified pathways of the form `PWY-XXX|g__species`, which give about 42K pathway-species combinations. It returned NOT SUPPORTED for all 6 Tier-A core species. The report called that verdict structural, because the categories are sparse in per-species repertoires, and not biological. The report replaced this with the v1.8 species-level result, in which *H. hathewayi* has two supported themes across 16 CD-up pathways. Under the v1.7 framing, the combined conclusion was that the 7 categories are too narrow to capture the CD signal at either level. The v1.8 cohort-level retest with 12 themes then supported clause (b). The report described CD-associated pathways as dominated by biosynthesis and niche-shift signals. [src: ibd_phage_targeting]

The report framed these caveats at the time of the v1.7 result, before the v1.8 retest:
- It treated clause (b) as a follow-up question, not a current refutation. [src: ibd_phage_targeting]
- It suggested broadening the categories to alternative-electron-acceptor metabolism, iron acquisition and fat-utilization-in-inflammation. [src: ibd_phage_targeting]
- It proposed that housekeeping pathways shared across genera may dominate the unstratified level, and that species stratification (NB07b) was the appropriate next test. [src: ibd_phage_targeting]
- It limited the refutation to the v1.7 category set and called for a broader schema derived programmatically from MetaCyc taxonomy. [src: ibd_phage_targeting]

### v1.8 retest with MetaCyc classes

The report traced the v1.7 failure to regex-on-pathway-names limits. Pathways such as PWY-5920 (superpathway of heme biosynthesis from glycine) were silently labelled "0_other" because "heme" and "iron" were not in the regex set. The ModelSEED class hierarchy assigns PWY-5920 to HEME-SYN, Heme-b-Biosynthesis, Cofactor-Biosynthesis and Tetrapyrrole-Biosynthesis. v1.8 uses structured MetaCyc class assignments from ModelSEEDDatabase and expands to 12 IBD-relevant themes. Plan norm N17 now prefers class hierarchy over name-pattern regex, and keeps regex as a sensitivity check. [src: ibd_phage_targeting] See [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]] and [[entities/metacyc-pathway-class-hierarchy]].

The cohort-level verdict was SUPPORTED. It used per-theme Fisher exact enrichment of CD-up pathways among the NB07a passing pathways, with BH-FDR across themes. A theme counted as supported if FDR < 0.10 and odds ratio (OR) > 1.5. [src: ibd_phage_targeting]

Iron/heme acquisition met the criteria. Its background was 32 / 409 and CD-up 15 / 52 (29 %), against 4.07 expected, with OR 8.11, p 5.8e-7 and FDR 7.4e-6. The report calls it the dominant CD-up biochemical theme, at 8.1× over background and 29 % of CD-up pathways versus 8 % expected. Seven other themes were unsupported at the cohort level: [src: ibd_phage_targeting]

| Theme | Background | CD-up | Expected | OR | p | FDR |
|---|---|---|---|---|---|---|
| Anaerobic respiration | 50 | 8 | 6.36 | 1.36 | 0.29 | 1.0 [src: ibd_phage_targeting] |
| Mucin/glycan/host | 83 | 11 | 10.55 | 1.06 | 0.50 | 1.0 [src: ibd_phage_targeting] |
| Aromatic AA/chorismate/indole | 22 | 3 | 2.80 | 1.09 | 0.55 | 1.0 [src: ibd_phage_targeting] |
| Fat metabolism/glyoxylate | 111 | 13 | 14.11 | 0.88 | 0.70 | 1.0 [src: ibd_phage_targeting] |
| AA decarboxylation | 62 | 7 | 7.88 | 0.85 | 0.71 | 1.0 [src: ibd_phage_targeting] |
| Purine/pyrimidine recycling | 78 | 7 | 9.92 | 0.63 | 0.91 | 1.0 [src: ibd_phage_targeting] |
| Polyamine/urea | 90 | 6 | 11.44 | 0.42 | 0.99 | 1.0 [src: ibd_phage_targeting] |

### Iron/heme convergence

The 15 CD-up iron/heme pathways include heme biosynthesis (PWY-5920), heme degradation and siderophore-related pathways. PWY-5920 has ρ = 0.64 with *E. coli* in NB07a. [src: ibd_phage_targeting] At the intermediate stage of the report (its section 9), it read its analyses and the adherent-invasive *E. coli* (AIEC) literature as a four-way convergence on iron biology as the dominant CD pathobiont specialization in this dataset. The report's later closure synthesis extends this to a longer iron-acquisition narrative, so the four-way tally is not its final state. [src: ibd_phage_targeting] Two of the strands are:
- NB05 MIBiG matches for *E. coli* include the iron siderophores Yersiniabactin and Enterobactin, plus Colibactin from the same pks pathogenicity island. [src: ibd_phage_targeting]
- Dalmasso 2021, Prudent 2021 and Dogan 2014 all flag iron acquisition as a central AIEC fitness mechanism. [src: ibd_phage_targeting]

See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]] and [[entities/escherichia-coli]].

### Method lesson

The report says ModelSEEDDatabase provides a usable MetaCyc class hierarchy with 90 % coverage of HUMAnN3 outputs, and recommends it over regex as the default for pathway category-enrichment tests. [src: ibd_phage_targeting]

## Species-resolved within-carrier pathway shifts in Tier-A core pathobionts

Within carriers of each Tier-A core species, the report tested Crohn's disease (CD) versus nonIBD pathway shifts. Only Hungatella hathewayi and Escherichia coli showed large within-carrier shifts (33 and 20 passing pathways). The other four species had at most 4 passing pathways each. The 7-category re-test of hypothesis H3a (b) was underpowered or untestable for every species. [src: ibd_phage_targeting] The mechanistic readings below are the report's interpretations.

### Per-species counts

| Species | CD-up | CD-down | H3a (b) status |
|---|---|---|---|
| Hungatella hathewayi | 16 | 17 | underpowered; only 1 of 16 CD-up pathways in the 7-category set [src: ibd_phage_targeting] |
| Mediterraneibacter gnavus | 0 | 0 | untestable; background had only 4 pathways in the 7-category set and no CD-up pathways [src: ibd_phage_targeting] |
| Escherichia coli | 2 | 18 | underpowered; 0 of 2 CD-up in the 7-category set [src: ibd_phage_targeting] |
| Eggerthella lenta | 0 | 0 | untestable; background had 3 pathways in the 7-category set [src: ibd_phage_targeting] |
| Flavonifractor plautii | 0 | 2 | underpowered; 0 of 0 CD-up in the 7-category set [src: ibd_phage_targeting] |
| Enterocloster bolteae | 1 | 3 | untestable; background had 3 pathways in the 7-category set [src: ibd_phage_targeting] |

The NB07b output holds 621 species-pathway × meta rows, with per-species verdicts in a separate JSON file. [src: ibd_phage_targeting]

### Hungatella hathewayi

H. hathewayi showed a coherent within-carrier shift between biosynthesis and degradation in CD versus nonIBD, across 33 passing pathways. [src: ibd_phage_targeting] The effect sizes and FDRs of the leading pathways are below.

| Direction | Pathway | Effect | FDR |
|---|---|---|---|
| CD-up | Pentose phosphate pathway | +1.18 | 1.6e-5 [src: ibd_phage_targeting] |
| CD-up | Glycolysis IV (plant cytosol) | +0.94 | 1.0e-3 [src: ibd_phage_targeting] |
| CD-up | Chorismate biosynthesis I | +0.86 | 1.6e-6 [src: ibd_phage_targeting] |
| CD-up | Purine nucleobases degradation | +0.89 | 2.6e-4 [src: ibd_phage_targeting] |
| CD-down | Pyrimidine deoxyribonucleosides salvage | −1.51 | 2.4e-7 [src: ibd_phage_targeting] |
| CD-down | 1,3-Propanediol biosynthesis | −1.27 | 4.3e-6 [src: ibd_phage_targeting] |
| CD-down | Lactose / galactose degradation | −1.18 | 7.0e-5 [src: ibd_phage_targeting] |
| CD-down | O-antigen biosynthesis (GDP-mannose) | −1.07 | 3.4e-4 [src: ibd_phage_targeting] |

The report interprets this as a shift toward a biosynthetic and catabolic-stress state and away from sugar utilization. It reads the CD-down propanediol-biosynthesis signal as consistent with niche partitioning, in which E. coli may dominate that niche under CD. That fits the cohort-level CD-up propanediol biosynthesis in E. coli from NB07a. [src: ibd_phage_targeting]

The NB07 v1.8 species-level re-test supports two themes for H. hathewayi across its 16 CD-up pathways. Purine/pyrimidine recycling had OR=4.86 and FDR=0.048, with 7/16 CD-up pathways. TMA/choline had OR=9.33 and FDR=0.048, with 4/16 CD-up pathways. The report relates the NB07b CD-up pathways (pentose phosphate, purine nucleobase degradation, PWY-6803 phosphatidylcholine acyl editing) to these themes. It describes H. hathewayi as a known TMA producer with CutC/D activity and calls the choline-metabolism enrichment mechanistically coherent. [src: ibd_phage_targeting]

### Escherichia coli

[[entities/escherichia-coli|E. coli]] had 20 passing pathways. Its per-pathway abundance within carriers was CD-down, the opposite of its cohort-level CD-up direction. [src: ibd_phage_targeting]

| Pathway (CD-down) | Effect | FDR |
|---|---|---|
| CMP-legionaminate biosynthesis | −0.95 | 3.0e-5 [src: ibd_phage_targeting] |
| L-1,2-propanediol degradation | −0.81 | 2.9e-4 [src: ibd_phage_targeting] |
| Allantoin degradation to glyoxylate | −0.81 | 1.8e-6 [src: ibd_phage_targeting] |
| Phospholipid remodeling (PE) | −0.84 | 7.3e-6 [src: ibd_phage_targeting] |
| Octane oxidation | −0.72 | 2.4e-5 [src: ibd_phage_targeting] |
| L-histidine degradation I | −0.62 | 2.8e-3 [src: ibd_phage_targeting] |

At cohort level, E. coli relative abundance is CD-up, so total pathway flux scales up. Within carriers, the report reads the per-cell pathway repertoire as CD-down, meaning less metabolic versatility per cell in CD samples. It offers two interpretations that are not mutually exclusive, and both align with the AIEC (adherent-invasive E. coli) narrative. The first is that CD E. coli are an AIEC-specialized subset that has shed peripheral metabolic capabilities. The report calls this consistent with its earlier Yersiniabactin and Colibactin findings and the Dubinsky 2022 IBD-specific lineage finding. The second is that CD E. coli face metabolic competition from co-abundant Klebsiella or other Enterobacteriaceae, which lowers their per-cell read-mapping share. Deeper strain-level analysis of raw reads was dropped under plan v1.9's no-raw-reads scope. The report discusses a genome-content survey using kbase_genomes and Kumbhari fact_strain_competition as a no-raw-reads alternative in its NB07b section (§8). [src: ibd_phage_targeting]

### The other four core species

[[entities/mediterraneibacter-gnavus|M. gnavus]], [[entities/eggerthella-lenta|E. lenta]], [[entities/flavonifractor-plautii|F. plautii]] and E. bolteae each had at most 4 passing pathways. Their CD signal is dominated by carriage prevalence, not within-carrier metabolic shift. In the v1.8 per-theme test, M. gnavus, E. lenta and F. plautii had 0 CD-up pathways, and E. coli and E. bolteae had 1-2, which is too few for per-theme power. The report concludes that pathway-level mechanism is the wrong resolution for these species. It names BGC-level analysis (NB08, executed) and Kumbhari strain-frequency analysis (NB10a), for species in fact_strain_competition, as no-raw-reads alternatives. [src: ibd_phage_targeting]

The analysis was run in notebook NB07b_stratified_pathway_DA.ipynb via run_nb07b.py. [src: ibd_phage_targeting]

## BGC-encoded iron and genotoxin mechanisms in Tier-A pathobionts

The report asked whether Tier-A pathobiont genomes carry an over-represented iron-siderophore or genotoxin biosynthetic gene cluster (BGC) signature, and whether it is spread across actionable Tier-A species or concentrated in *E. coli*. The answer: the signature sits almost entirely in *E. coli*, and the report judges hypothesis H3c only partially supported. The evidence is a Fisher's exact test with Benjamini–Hochberg FDR across 4 themes, per-species BGC counts, read-level CB-ORF tests and a four-cohort meta-analysis. The strict species × BGC interaction test was not run. [src: ibd_phage_targeting]

### Earlier evidence streams
Earlier notebooks pointed to iron biology in CD. NB05 flagged Yersiniabactin, Enterobactin and Colibactin MIBiG matches in *Escherichia coli*. NB07 found iron/heme acquisition to be the dominant CD-up MetaCyc pathway-class theme (OR=8.1, FDR 7e-6). NB07c found sample-level iron-pathway co-variation concentrated on *E. coli*. NB08a tested genomic content using the Elmassry 2025 ref_bgc_catalog, which holds 10,060 BGCs across 6,221 species-annotated entries. [src: ibd_phage_targeting]

### BGC theme enrichment
Iron-siderophore and genotoxin/microcin BGCs are strongly enriched in the Tier-A core, with a weak NRPS-PKS signal and no bacteriocin signal. [src: ibd_phage_targeting] Each item gives Tier-A core count, background count, Fisher OR and FDR.

- iron_siderophore: 54 / 286 versus 51 / 9,774, OR 44.4, FDR 6.5e-56. [src: ibd_phage_targeting]
- genotoxin_microcin: 25 / 286 versus 4 / 9,774, OR 234.0, FDR 3.3e-35. [src: ibd_phage_targeting]
- NRPS_PKS_hybrid: 32 / 286 versus 739 / 9,774, OR 1.54, FDR 0.042. [src: ibd_phage_targeting]
- bacteriocin_RiPP: 154 / 286 versus 5,217 / 9,774, OR 1.02, FDR 0.90, at background rate. [src: ibd_phage_targeting]

The report reads this as converging with the pathway-level OR of 8.1, from a different evidence stream, and concludes that iron acquisition is a CD pathobiont-defining genomic capability, not only a pathway-level cohort signal. [src: ibd_phage_targeting]

### The signature is E. coli-specific
Within actionable Tier-A core, *E. coli* alone carries the iron+genotoxin BGC signature. It has 146 BGCs, including 54 iron and 25 genotoxin MIBiG matches. The 54 iron BGCs are 19 Yersiniabactin, 16 Enterobactin and 19 of class siderophore, with some redundant per-strain assemblies. The 25 genotoxin BGCs are 8 Colibactin, 15 Microcin B17 and 2 Microcin J25. [src: ibd_phage_targeting] Five other species have no iron or genotoxin MIBiG matches:

- *Eggerthella lenta*: 41 BGCs. [src: ibd_phage_targeting]
- *Mediterraneibacter gnavus*: 58 BGCs. [src: ibd_phage_targeting]
- *Enterocloster bolteae*: 18 BGCs. [src: ibd_phage_targeting]
- *Hungatella hathewayi*: 13 BGCs. [src: ibd_phage_targeting]
- *Flavonifractor plautii*: 10 BGCs. [src: ibd_phage_targeting]

The report calls this the genomic-level confirmation that iron biology in CD pathobionts is essentially an *E. coli* (AIEC, adherent-invasive *E. coli*) phenomenon. It says the other Tier-A pathobionts have non-iron CD-association mechanisms. [src: ibd_phage_targeting]

### Read-level CB-ORF enrichment
Most Tier-A core species have more CD-up CB-ORFs than the catalog background, and *E. lenta* is the exception. The test used ref_cborf_enrichment, with 5,157 CB-ORFs. The background catalog has 5,052 matched CB-ORFs, a 2.5 % CD-up rate and mean effect -0.18. Five of 6 Tier-A core species exceed that rate (range 14–82 %). [src: ibd_phage_targeting] Per species, with CB-ORFs matched, CD-up at FDR<0.10, CD-down and mean effect:

- *E. bolteae*: 11 matched, 9 (82 %) CD-up, 0 CD-down, mean +2.81. [src: ibd_phage_targeting]
- *F. plautii*: 5 matched, 2 (40 %) CD-up, 0 CD-down, mean +0.77. [src: ibd_phage_targeting]
- *E. coli*: 51 matched, 14 (27 %) CD-up, 0 CD-down, mean +1.56. [src: ibd_phage_targeting]
- *M. gnavus*: 19 matched, 5 (26 %) CD-up, 0 CD-down, mean +1.43. [src: ibd_phage_targeting]
- *H. hathewayi*: 7 matched, 1 (14 %) CD-up, 0 CD-down, mean +0.52. [src: ibd_phage_targeting]
- *E. lenta*: 13 matched, 0 CD-up, 7 (54 %) CD-down, mean -0.28. [src: ibd_phage_targeting]

The report links the *E. lenta* CD-down pattern to NB07b's finding that its per-pathway abundance is mostly carriage-prevalence-driven. It also links it to a drug-metabolism mechanism (cardiac glycoside inactivation) rather than BGC-encoded inflammatory mediators. [src: ibd_phage_targeting]

### ebf/ecf cohort meta-analysis
The ebf and ecf RPKM signals are higher in CD than in healthy controls (HC) across all cohorts. The test used ref_ebf_ecf_prevalence (1,349 samples × 4 cohorts), with Mann-Whitney tests per cohort and Stouffer's z-meta. The ebf meta z was 11.71 (p 1.1e-31). The ecf meta z was 11.97 (p 5.1e-33). HMP2-IBDMDB, MetaHIT, LLDEEP-NLIBD and PRISM all show CD > HC for both, with cliff-deltas 0.17–0.73. The report says the Elmassry 2025 immunoactive fatty acid amide BGC family CD-up finding replicates in its cohort-meta design, with the exact p-values above (ebf 1.1e-31, ecf 5.1e-33), and is the largest single effect in the project so far. [src: ibd_phage_targeting]

### Verdict and design implications
The report judges H3c partially supported. The strict species × BGC interaction-term test remains untested. It would need species-stratified per-sample BGC abundance, which the current pre-computed mart slice lacks. At the NB08a stage the report tallied five independent evidence streams converging on AIEC iron acquisition as a central CD-pathobiont specialization. They include heme–*E. coli* ρ=0.640 and sample-level *E. coli*–iron-pathway ρ=0.45. The completed tally in the Pillar 3 closure synthesis has six lines, because it adds the AIEC literature to the five notebook-derived streams. [src: ibd_phage_targeting] Its recommendations are:

- Target Yersiniabactin/Enterobactin/Colibactin-positive AIEC strains in the *E. coli* cocktail component. [src: ibd_phage_targeting]
- Design the *M. gnavus*, *E. lenta*, *E. bolteae*, *H. hathewayi* and *F. plautii* components from Tier-A scoring, NB06 module membership and NB07b within-carrier metabolic signatures, not BGC presence. [src: ibd_phage_targeting]
- Use ebf/ecf RPKM as a sample-level CD biomarker for treatment-response monitoring, not cocktail target selection, because per-species attribution is unavailable. [src: ibd_phage_targeting]

AIEC strain resolution from cMD raw reads is dropped under plan v1.9. The no-raw-reads alternative is a kbase_genomes *pks* plus iron-BGC genome-content query. [src: ibd_phage_targeting]

## Strain-adaptation gene content in Kumbhari strains

The H3b test asked whether strain-adaptation gene content separates disease-dominant from health-dominant Kumbhari strains through interpretable rather than housekeeping genes. The report assigns H3b a SUPPORTED verdict, based on one cohort (Kumbhari/LSS-PRISM) and 59 commensal species. Only one actionable Tier-A species, [[entities/flavonifractor-plautii|Flavonifractor plautii]], is directly tested. [src: ibd_phage_targeting]

### Data and scope

The test is restricted to the Kumbhari/LSS-PRISM cohort, the only project data with strain-level resolution. NB10a uses the precomputed ref_kumbhari_s7_gene_strain_inference table (219,121 gene × species rows; 59 species). It cross-references fact_strain_competition (15,520 strain × sample rows; 100 UHGG genome IDs in 94 LSS-PRISM participants). [src: ibd_phage_targeting] See also [[entities/kumbhari-strain-adaptation-gene-inference-dataset]].

Only F. plautii from the actionable Tier-A core is in the 59-species panel. The other 5 (H. hathewayi, M. gnavus, E. lenta, E. bolteae, E. coli) are absent, because Kumbhari focused on commensal strain heterogeneity rather than pathobiont mechanism. H3b therefore evaluates the methodology of strain-adaptation gene inference on the 59 commensals. [src: ibd_phage_targeting]

### Enrichment result

The IBD-biased set is enriched for adaptation genes and depleted for housekeeping genes. The analysis found 23,579 FDR<0.10 strain-adaptation genes (12,159 IBD-biased and 11,420 health-biased across 59 species). [src: ibd_phage_targeting]

- Adaptation (7 subcategories): 2.13 % of the IBD-biased set versus 1.59 % of background, Fisher OR 1.38, p 2.4e-6. [src: ibd_phage_targeting]
- Housekeeping (6 subcategories): 2.81 % versus 4.36 % of background, Fisher OR 0.62, p 6.4e-20. [src: ibd_phage_targeting]
- Unclassified: 95.06 % versus 94.05 % of background. [src: ibd_phage_targeting]

The report calls this the canonical supported pattern. It rejects the strict housekeeping-domination bound at p=6.4e-20. This enrichment applies to the category-classified subset. 95 % of FDR-passing genes are unclassified by the gene-symbol regex, and the curated 13-category classifier captures only annotated roles. [src: ibd_phage_targeting]

### Which adaptation genes

Mucin/glycan utilization was the dominant IBD-adaptation theme, with 94 genes. The other IBD-biased adaptation subcategories were two-component signaling (52 genes), antibiotic resistance (35), membrane transport specialty (33), virulence/secretion (15), bile acid (15) and oxidative stress response (15). [src: ibd_phage_targeting]

Several gene codes were IBD-biased across many species:

- K03088, a sigma factor (RpoE/RpoS, environmental stress response): 21 species. [src: ibd_phage_targeting]
- K01990, an ABC transporter ATP-binding protein: 20 species. [src: ibd_phage_targeting]
- K06147, an ABC-2 type transport system: 19 species. [src: ibd_phage_targeting]
- K02529, a LacI/GalR family transcriptional regulator: 18 species. [src: ibd_phage_targeting]
- K07240, a TIM44-like protein: 17 species. [src: ibd_phage_targeting]
- K03424, a TatD-related deoxyribonuclease: 17 species. [src: ibd_phage_targeting]
- K08303, SmpB (tmRNA-binding, translation rescue): 16 species. [src: ibd_phage_targeting]
- K03466, a DNA topoisomerase: 15 species. [src: ibd_phage_targeting]

The report reads the cross-species pattern as dominated by transport, regulation, stress response and DNA repair, which it calls classic niche-adaptation signatures. Top gene symbols were corC (Mg²⁺/Co²⁺ efflux), luxQ (autoinducer-2 quorum sensing), pglA and rfbC (capsule polysaccharide/LPS), bepC (efflux pump) and abgB (aminobenzoyl-glutamate utilization). Each was consistent across 9-10 species. The report interprets the shared set as consistent with a biologically real IBD-niche signature across several commensal species. [src: ibd_phage_targeting]

### Flavonifractor plautii null

F. plautii had zero FDR<0.10 strain-adaptation genes among the 3,245 genes tested. The report contrasts this with its confirmed species-level CD (Crohn's disease) association and its NB09c bile-acid associations (ρ × cholate -0.26; ρ × lithocholate +0.15). It interprets the CD association as operating through species-level abundance, not strain-level genomic adaptation. Its reasoning is that core bai-operon genes for 7α-dehydroxylation are presumably present in essentially all F. plautii strains. On that view the CD signal reflects how much F. plautii is present, not which strain dominates. The report treats the null as independent corroboration of NB07b's small within-carrier pathway shifts and carriage-prevalence-dominated CD signal. [src: ibd_phage_targeting]

From this the report infers that phage depletion of F. plautii would reduce bile-acid 7α-dehydroxylation activity in proportion to the abundance reduction. It sees no strain-level escape route through within-species gene-content selection. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]].

### Limits

- The result comes from one cohort, and the cross-cohort sensitivity test was acknowledged-weak. [src: ibd_phage_targeting]
- NB10b, a species-level prevalence-weighted strain-feature analysis on cMD, was sensitivity-only. It was not executed because raw reads were unavailable. [src: ibd_phage_targeting]
- The report considers H3b informative for validating methodology on commensals but not for direct extension to pathobiont mechanisms, since actionable Tier-A coverage is F. plautii only. [src: ibd_phage_targeting]

## HMP2 metabolomics themes in Crohn's disease versus nonIBD

NB09a is the report's first metabolomics analysis. It asks whether the metabolites that separate Crohn's disease (CD) from nonIBD in HMP2 agree with the iron, trimethylamine (TMA), fat, bile-acid and fatty-acid-amide themes from the earlier pathway and BGC analyses. It finds 52 differentially abundant metabolites and two supported themes, polyamines and long-chain PUFAs. Most other themes are null, and the cohort-level SCFA null limits the cross-feeding hypothesis. [src: ibd_phage_targeting]

### Data and design

NB09a uses precomputed HMP2 metabolomics from the KBase Data Lakehouse mart. Diagnosis labels come from cMD R-package metadata, with no raw-FASTQ reprocessing. 468 of 546 metabolomics samples (86 %) match cMD metagenomics samples by sample-ID code, covering 106 subjects (50 CD + 30 UC + 26 nonIBD). It uses one first-occurrence visit sample per subject and excludes UC from the primary contrast. Mann-Whitney tests, cliff_delta and BH-FDR were applied to 592 named (HMDB-annotated) metabolites out of 81,867 total, mostly unnamed, peaks. 579 were testable. Theme tests used Fisher's exact test across 11 IBD-relevant themes, with support defined as FDR < 0.10 and OR > 1.5. [src: ibd_phage_targeting]

### Overall result

52 metabolites pass FDR < 0.10 and |cliff_delta| > 0.20: 50 CD-up and 2 CD-down. The report declares H3d-DA supported, because 52 metabolites pass and 2 themes pass Fisher enrichment. It says polyamines and long-chain PUFAs are new mechanism axes that complement the iron, bile-acid and TMA findings. [src: ibd_phage_targeting]

| Theme | Members | CD-up | OR | FDR | Supported |
|---|---|---|---|---|---|
| polyamines | 9 | 5 | 14.6 | 0.008 | yes [src: ibd_phage_targeting] |
| long_chain_PUFA | 15 | 6 | 7.9 | 0.009 | yes [src: ibd_phage_targeting] |
| acyl_carnitines | 22 | 2 | 1.06 | 1.0 | no [src: ibd_phage_targeting] |
| bile_acids | 21 | 3 | 0.56 | 1.0 | no [src: ibd_phage_targeting] |
| lipid_classes | 163 | 19 | 1.64 | 0.76 | no [src: ibd_phage_targeting] |
| tma_choline | 29 | 2 | 0.78 | 1.0 | no [src: ibd_phage_targeting] |
| urobilin_porphyrin | 5 | 1 (CD-down) | 143 | 0.13 | no [src: ibd_phage_targeting] |

short_chain_fatty_acids has 0 CD-up among 14 and FDR 1.0, and the report notes that LC-MS undersamples SCFAs. The small tryptophan_indole, fatty_acid_amides, aromatic_AA and oxidative themes have 0 CD-up and FDR 1.0. All 3 CD-up bile acids are tauro/taurine forms. The urobilin_porphyrin result is attributed to n=1 being too small. [src: ibd_phage_targeting]

### Polyamines

Five of 9 polyamine-theme metabolites are CD-up: putrescine (cliff=+0.45, FDR=0.08), N1-acetylspermine (+0.56, 0.06), N-acetylputrescine (+0.46, 0.06), anserine (+0.43, 0.08) and diacetylspermine (+0.43, 0.08). The report calls polyamines an established IBD biomarker class (Pegg 2014; Wang 2018; Franzosa 2019). [src: ibd_phage_targeting]

The earlier pathway-level polyamine theme was CD-DOWN (OR=0.42), while the metabolite level here is CD-UP (OR=14.6). The report proposes that pool accumulation can arise from more catabolism of dietary protein or mucin plus reduced microbial polyamine clearance, without higher biosynthesis flux. [src: ibd_phage_targeting]

### Long-chain PUFAs and lipids

Six of 15 long-chain PUFAs are CD-up. The report names five of them (the list is partial): adrenate C22:4 (cliff=+0.55, FDR=0.027), arachidonate C20:4 (+0.48, 0.05), docosapentaenoate C22:5 (+0.45, 0.06), docosahexaenoate C22:6 (+0.41, 0.08) and eicosapentaenoate C20:5 (+0.40, 0.09). The pattern covers n-6 (adrenate, arachidonate) and n-3 (DHA, DPA, EPA) classes. The report offers three possible explanations: impaired host fatty-acid uptake or β-oxidation, increased dietary fat mobilization, or reduced Lactobacillus/Roseburia PUFA biohydrogenation. The fat-metabolism/glyoxylate theme was not significant at pathway level (OR=0.88), but the PUFA pool is theme-significant, which the report calls new at the metabolite level. [src: ibd_phage_targeting]

CD-up lipids are dominated by cholesteryl esters (CEs) of long-chain PUFAs: 12 CEs, 4 SMs, 1 ceramide and 2 TAGs. The report says CE-PUFA elevation mirrors free-PUFA elevation. It attributes the failed lipid-class test to a dilute 163-metabolite background. [src: ibd_phage_targeting]

### Carnitines, TMA, iron and urobilin

Two of 22 acyl-carnitines are CD-up: C16 carnitine (+0.41, FDR=0.08) and C18:1 carnitine (+0.39, 0.09). The report links them to fat metabolism and Hungatella hathewayi TMA/choline metabolism. It attributes the non-significant theme OR=1.06 to a background dominated by short/medium-chain forms. [src: ibd_phage_targeting]

The NB09a convergence table calls the H. hathewayi TMA/choline pathway axis (OR=9.3) partially corroborated, with TMAO not theme-significant. This is an interim reading. The later paired HMP2 analysis (NB09c) did not strongly replicate the H. hathewayi-specific interpretation: H. hathewayi × choline was ρ=−0.07 (NS), and E. coli dominated. The report therefore narrows the signal to a combined Enterobacteriaceae + Lachnospiraceae signal, not specifically H. hathewayi. The pathway enrichment itself (OR=9.3) stands. [src: ibd_phage_targeting]

For the [[entities/escherichia-coli]] iron/heme axis (pathway OR=8.1), siderophores were not adequately measured by LC-MS. The table calls metabolomics neutral and says BGC evidence corroborates the axis. [src: ibd_phage_targeting]

Urobilin, a gut-bacterial bilirubin catabolite, is CD-DOWN (cliff=-0.38, FDR=0.09). The report reads this as consistent with dysbiosis or loss of urobilinoid-producing commensals. [src: ibd_phage_targeting]

### SCFA null and cross-feeding

0 of 14 SCFAs are differentially abundant. Acetate, propionate, butyrate, valerate and hexanoate do not reach FDR<0.10. The report offers three explanations: LC-MS undersampling, masking by the subject-averaged contrast, or small pool differences relative to within-subject variability. [src: ibd_phage_targeting]

The Anaerostipes caccae × pathobiont cross-feeding hypothesis cannot be confirmed through cohort-level butyrate. The NB09a convergence table calls SCFA cross-feeding null at cohort level. It contrasts that null with the NB07c species-level A. caccae × E. bolteae correlation of ρ=+0.39 in E1_CD. The table listed the paired NB09c analysis as pending at that point. [src: ibd_phage_targeting]

NB09c has since been completed. It used 468 paired HMP2 samples and found only 7 strict cross-feeding triangles. Lactate × A. caccae (+0.18) had the opposite sign to lactate × F. plautii (−0.23) and lactate × E. bolteae (−0.20). This is inconsistent with a lactate-mediated loop, so cross-feeding is not supported. The report reframes the NB07c coupling as shared-environment co-occurrence. [src: ibd_phage_targeting]

### Limits on use

The report proposes polyamine and PUFA elevations as sample-level CD biomarkers for treatment-response monitoring, not per-species cocktail targets, because per-species attribution is unavailable. [src: ibd_phage_targeting]

## Cross-cohort replication and bile-acid 7α-dehydroxylation evidence

The report asked whether HMP2 metabolomics signatures, including the bile-acid 7α-dehydroxylation deficit tied to [[entities/flavonifractor-plautii]], replicate in an independent cohort. In FRANZOSA_2019, three of eight testable themes replicate strongly: urobilin, acyl-carnitines and long-chain PUFAs. The bile-acid themes replicate weakly across cohorts (primary bile acids 57 % sign-concordant, secondary 40 %), and the polyamine theme could not be tested because no m/z matches were found. The report therefore rests its bile-acid narrative on paired sample-level evidence within HMP2. [src: ibd_phage_targeting]

### HMP2 bile-acid signal in Crohn's disease (CD)

Only 3 of the 21 HMP2 bile-acid-theme members are elevated in CD, and all three are tauro-conjugated or the conjugating amino acid: free taurine, tauro-α-muricholate and tauro-β-muricholate. Free taurine is CD-up at cliff=+0.47, and tauro-α/β-muricholate is CD-up at +0.40. [src: ibd_phage_targeting]

The report reads this as consistent with reduced microbial bile-acid 7α-dehydroxylation in CD. It says primary tauro-conjugated bile acids accumulate when *F. plautii*, *C. scindens* or Eggerthellaceae dehydroxylation activity is impaired. [src: ibd_phage_targeting]

The interim reading (NB09a) was that the elevation confirmed the mechanistic premise for *F. plautii* targeting, because the deficit appears at the metabolite-pool level and not only in pathway predictions. Its convergence table marked the *F. plautii* 7α-dehydroxylation as "CONFIRMED at metabolite level". That label rests on the metabolite-level evidence (CD-up tauro-α/β-muricholate and taurine). It does not rest on CD-up *F. plautii* pathways: the species-resolved re-test in NB07b found 0 CD-up and 2 CD-down pathways for *F. plautii*, so the table's pairing of CD-up F420-BA pathways with the metabolites is an internal slip in the report. [src: ibd_phage_targeting]

This interim targeting implication did not survive to the end of the report. In the Pillar 5 closure capstone (NB17), the final target decision matrix classifies *F. plautii* as "Tier-2 deprioritize", with UDCA/BA-binding co-therapy. The closure synthesis calls it a leave-alone target, because depleting it would erode the secondary bile-acid pool. The bile-acid evidence therefore ultimately argues for deprioritizing *F. plautii* depletion, not for confirming its targeting premise. [src: ibd_phage_targeting]

### Cross-cohort bridge to FRANZOSA_2019

NB09b tests whether the HMP2 signatures replicate in FRANZOSA_2019. This independent multi-site IBD metabolomics cohort has 220 participants: 88 CD, 76 UC and 56 Control. In HMP2, polyamines are CD-up (OR=14.6, odds ratio), as are long-chain PUFAs (OR=7.9), and urobilin is CD-down. [src: ibd_phage_targeting]

The bridge uses precomputed `fact_metabolomics` only, with no raw reads. DAVE_SAMP_METABOLOMICS was dropped because it holds mouse ileal AKR/J tissue, not human IBD data. Franzosa metabolite IDs use an [m/z]_[RT] format with no compound-name annotations in the mart. HMP2 named metabolites were matched to Franzosa peaks within method by m/z, with ±0.005 Da tolerance. Retention time was not used as a constraint, because the cohorts' runs use different gradients and columns. 122 of 592 named HMP2 metabolites matched a Franzosa peak, and 118 of those 122 passed Franzosa CD-vs-Control differential-abundance filters. [src: ibd_phage_targeting]

Overall sign concordance is 64 % (76 of 118), which the report calls moderately above the 50 % chance baseline. It also reports 9 strict replications (FDR<0.10, |cliff|>0.20 and sign-match), calls them firmly above chance, and calls them the strongest cross-cohort signal in the project's metabolomics analyses. [src: ibd_phage_targeting]

| Theme | Matched | CD-up HMP2 | CD-up Franzosa | Sign-concordant | Median Franzosa cliff |
|---|---|---|---|---|---|
| urobilin_porphyrin | 3 | 0 | 0 | 3 (100 %) | −0.747 (CD-DOWN) [src: ibd_phage_targeting] |
| acyl_carnitines | 5 | 4 | 5 | 4 (80 %) | +0.531 [src: ibd_phage_targeting] |
| long_chain_PUFA | 12 | 12 | 9 | 9 (75 %) | +0.273 [src: ibd_phage_targeting] |
| aromatic_AA_metabolites | 3 | 3 | 2 | 2 (67 %) | +0.181 [src: ibd_phage_targeting] |
| bile_acids_primary | 7 | 5 | 4 | 4 (57 %) | +0.252 [src: ibd_phage_targeting] |
| lipid_classes | 21 | 14 | 4 | 11 (52 %) | −0.069 [src: ibd_phage_targeting] |
| tryptophan_indole | 2 | 1 | 0 | 1 (50 %) | −0.199 [src: ibd_phage_targeting] |
| bile_acids_secondary | 5 | 3 | 2 | 2 (40 %) | −0.159 [src: ibd_phage_targeting] |
| polyamines | 0 | — | — | — | no m/z match [src: ibd_phage_targeting] |

The report calls urobilin CD-down its strongest replicated metabolite-level finding, consistent with loss of bilirubin-reducing commensals in CD across both cohorts. The C16 and C18:1 long-chain acyl-carnitines flagged as CD-up in HMP2 are independently elevated in Franzosa CD samples. The report links them to a fat-metabolism/glyoxylate theme and impaired β-oxidation in inflamed mucosa. Among long-chain PUFAs, adrenate, arachidonate, DHA and DPA replicate cleanly, and the report calls eicosanoid-precursor pool elevation a robust cross-cohort signature. Eicosapentaenoate (EPA) shows the opposite sign in 1 of 3 non-concordant cases, possibly because of cohort-specific fish-oil supplementation. [src: ibd_phage_targeting]

The m/z-only bridge recovered none of the 9 polyamines that drove the HMP2 OR=14.6 enrichment. Polyamines are low-mass HILIC-pos compounds (putrescine 89.11, spermidine 146.17, spermine 203.22), and the m/z tolerance and Franzosa method-library overlap yield no matches. The HMP2 polyamine OR=14.6 therefore stands as a single-cohort finding. Replication would need external Franzosa supplementary tables with compound-name annotations, outside the project's no-raw-reads scope. [src: ibd_phage_targeting]

### Why the bile-acid case rests on paired samples

The report judges the HMP2 paired-sample substrate-product signature for *F. plautii*, *E. lenta* and *E. bolteae* more robust than cohort-aggregate differential abundance. It notes that bile-acid pool sizes are more susceptible to dietary and antibiotic confounding than within-cohort species × metabolite correlation. [src: ibd_phage_targeting]

In paired HMP2 metabolomics–metagenomics samples, *F. plautii* correlates with cholate at ρ = −0.26 and with lithocholate at +0.15. This is a species × metabolite correlation, not a CD-vs-Control aggregate result. The report reads the signature of active 7α-dehydroxylation as preserved within paired samples despite cross-cohort confounding of pool sizes. It anchors its six-line bile-acid narrative on paired sample-level evidence and literature mechanism, not on cohort-aggregate replication. It cautions that the two are different evidence streams, so weakness in one need not invalidate the other. [src: ibd_phage_targeting]

See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]] for the wider question.

## Metabolite-derived ecotype stability and project implications

NB09d tested whether clustering on metabolite features gives ecotypes that hold up across cohorts better than the taxonomic ecotypes. It did not: the hypothesis (H3d-clust) was not supported, and cross-cohort adjusted Rand index (ARI) fell to 0.000 against a taxonomic baseline of 0.113. The result is one analysis on a pooled set of 326 subjects, and the report limits it to raw clustering without batch correction. [src: ibd_phage_targeting]

### Design

NB09d tested H3d-clust: does metabolite-derived clustering achieve higher cross-cohort stability than the taxonomic-derived ecotype framework? It used the NB09b m/z-bridge feature panel and pooled HMP2 and Franzosa metabolomics, with no raw reads. The method pooled 326 subjects (106 HMP2 × 220 Franzosa) on 111 unique m/z-bridge metabolite features. It standardized each metabolite, ran PCA to 15 components, and applied K-means with K=4. The comparators were the NB04f taxonomic-ecotype leave-one-substudy-out (LOSO) ARI baseline (0.113) and the NB04b bootstrap baseline (0.16). [src: ibd_phage_targeting]

### Clusters follow cohort, not diagnosis

The clusters were driven by cohort rather than diagnosis. Each cluster was 100 % from one cohort. [src: ibd_phage_targeting]

| Cluster | Subjects | Cohort | Composition |
|---|---|---|---|
| 0 | 86 | Franzosa 100 % | 46 Control + 30 UC + 10 CD [src: ibd_phage_targeting] |
| 1 | 58 | HMP2 100 % | 29 CD + 23 UC + 6 nonIBD [src: ibd_phage_targeting] |
| 2 | 134 | Franzosa 100 % | 78 CD + 46 UC + 10 Control [src: ibd_phage_targeting] |
| 3 | 48 | HMP2 100 % | 21 CD + 7 UC + 20 nonIBD [src: ibd_phage_targeting] |

PC1 explained 79 % of total variance and cleanly separated HMP2 (PC1 ≈ +12) from Franzosa (PC1 ≈ −5). PCs 2–15 together explained ~10 % of variance and carried the diagnosis information. Within each cohort, clusters did carry diagnosis information (cluster × diagnosis χ²(6)=88.3, p=7e-17), but cluster boundaries mostly aligned with cohort boundaries. [src: ibd_phage_targeting]

### Stability results

Holding out HMP2 gave a cross-cohort LOSO ARI of 0.000, and holding out Franzosa also gave 0.000. Both were substantially lower than the NB04f taxonomic value of 0.113. The mean cross-cohort LOSO ARI was 0.000. [src: ibd_phage_targeting]

The within-pooled bootstrap (80 % × 30) gave an ARI of 0.937, against 0.16 for NB04b taxonomic. The report calls this figure misleading as a stability metric. It measures how reproducibly K-means recovers the cohort-batch structure under subsampling, and it does not show that the clustering is biologically informative. Verdict: H3d-clust is not supported. [src: ibd_phage_targeting]

### Interpretation offered by the report

The report concludes that m/z-bridge metabolomics has unaddressed batch effects that dominate cluster structure. It attributes the natural portability of the taxonomic ecotypes to MetaPhlAn3 relative abundances. These values are unitless and compositionally constrained, which gives a natural normalization of cohort differences. Metabolite clustering instead inherits absolute-intensity differences between LC-MS runs (instruments, ionization tuning, solvent batches). The report says it needs explicit batch correction (ComBat, SVA, RUV or quantile normalization) before clustering. Within-cohort metabolite ecotypes might still be useful for single-laboratory clinical translation. The failure concerns cross-cohort portability. [src: ibd_phage_targeting]

### Implications for the project

- The NB01b consensus K=4 taxonomic ecotypes remain the primary ecotype basis for Pillar 4–5 cocktail design. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].
- Refitting ecotypes on metabolite features is not a drop-in replacement in this project's data scope. It would need external batch-correction infrastructure. [src: ibd_phage_targeting]
- The report treats the NB09c §13 within-HMP2 paired sample-level species–metabolite correlations as the more robust mechanism evidence. Cohort-aggregate cross-cohort metabolite differential abundance is dominated by batch effects (NB09b primary BAs 57 % concord; secondary BAs 40 %). [src: ibd_phage_targeting]
- The report declares the H3 falsifiability framework fully closed. H3a (a/c), H3a (b) v1.8, H3a-new, H3b, H3c, H3d-DA, H3d-clust and H3e all have formal verdicts. [src: ibd_phage_targeting]

For the wider question see [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

### Limits stated by the report

- The m/z-bridge space is small, at 111 unique features. A larger space of 500-1000 name-annotated metabolites across cohorts might give different results. That would need external Franzosa supplementary annotations, which are outside plan v1.9 scope. [src: ibd_phage_targeting]
- No batch correction was applied. The report expects ComBat, SVA or RUV would likely improve cross-cohort LOSO ARI substantially. The verdict covers raw m/z-bridge clustering without batch correction. [src: ibd_phage_targeting]
- K=4 was imposed by the plan to match the taxonomic framework. The natural cluster count on this feature space might be K=2, separating HMP2 from Franzosa. [src: ibd_phage_targeting]

### Outputs

The cluster assignments (cohort, diagnosis and metabolite_cluster for the 326 pooled subjects) are in data/nb09d_metabolite_ecotype_assignments.tsv. The formal verdict (NOT SUPPORTED) is in data/nb09d_h3d_clust_verdict.json. [src: ibd_phage_targeting]

## Pathobiont co-occurrence modules within Crohn's disease ecotypes

The report asked whether Tier-A pathobionts form a coherent co-occurrence module within Crohn's disease (CD) ecotypes (the H2d test). The report's verdict is nominally PARTIAL but biologically SUPPORTED for the pathobiont module. The evidence is four ecotype-specific networks. The raw mean of actionable candidates per module missed the plan's bar, but one module in every network held most of the actionable candidates. [src: ibd_phage_targeting]

### Network construction and size

Four per-subnet correlation networks were built with a CLR transform and rank-based Pearson correlation (equal to Spearman rho). Edges carried per-edge BH-FDR correction and were kept at |rho| > 0.3 AND FDR < 0.05. Louvain community detection was weighted by |rho|. Networkx 3.5's built-in Louvain was sufficient. The report held back FastSpar / SpiecEasi installation as unnecessary for the H2d question, given the clear module structure at CLR-Spearman. The notebook NB06 was run through run_nb06.py with pre-populated committed outputs, as a workaround for the nbconvert numpy.bool issue. [src: ibd_phage_targeting]

| Network | Samples | Nodes | Edges | Modules |
|---|---|---|---|---|
| E1_all | 2,601 | 318 | 28,730 | 6 [src: ibd_phage_targeting] |
| E1_CD | 581 | 255 | 15,354 | 4 [src: ibd_phage_targeting] |
| E3_all | 1,364 | 296 | 30,453 | 3 [src: ibd_phage_targeting] |
| E3_CD | 605 | 252 | 19,909 | 7 [src: ibd_phage_targeting] |

### The pathobiont module and the H2d verdict

The raw mean actionable candidates per module on E1_all + E3_all was 1.38, below the plan's ≥ 2 bar, but the signal is not spread evenly across modules. In every subnet, a single module contained 4-5 of the 6 actionable Tier-A candidates. The report attributes the low mean to the other modules. It describes them as commensal, Prevotella, or diverse-healthy communities with 0 Tier-A hits by construction. The report therefore interprets Tier-A pathobionts as a single ecologically linked co-occurrence module within CD ecotypes. [src: ibd_phage_targeting]

| Network | Pathobiont module | Size | Actionable members |
|---|---|---|---|
| E1_all | module 1 | 84 | E. lenta, E. bolteae, F. plautii, H. hathewayi, M. gnavus [src: ibd_phage_targeting] |
| E1_CD | module 0 | 75 | same set as E1_all [src: ibd_phage_targeting] |
| E3_all | module 1 | 76 | E. lenta, E. bolteae, E. coli, H. hathewayi, M. gnavus [src: ibd_phage_targeting] |
| E3_CD | module 1 | 57 | E. lenta, E. coli, H. hathewayi, M. gnavus [src: ibd_phage_targeting] |

### Implications for cocktails

The report suggests that module members co-favour similar conditions, likely bile-acid dysregulation and low-oxygen inflammation. It therefore judges multi-target cocktails appropriate for them. It hypothesizes that a cocktail hitting 3+ of M. gnavus, E. lenta, E. bolteae, H. hathewayi and E. coli will have compounding effects through ecological coupling. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

Two species differ between ecotypes:
- [[entities/flavonifractor-plautii]] is in the main pathobiont module in E1 but in the generalist module in E3. [src: ibd_phage_targeting] The interim NB06 reading was that co-targeting is ecologically coherent for E1 patients, while F. plautii is less linked in E3 patients and might need a separate phage. [src: ibd_phage_targeting] The report's final target decision matrix (NB17) overrides that design implication. It classifies F. plautii as a phage GAP and a Tier-2 deprioritization target with UDCA/BA-binding co-therapy, because of a triple penalty. [src: ibd_phage_targeting]
- [[entities/escherichia-coli]] is in the pathobiont module in E3 only, not E1. The report calls this consistent with AIEC (adherent-invasive Escherichia coli) being more characteristic of severe-Bacteroides-expanded E3 than transitional E1. [src: ibd_phage_targeting]

### Commensal hubs and cross-feeding

The top-degree non-Tier-A hubs in E1_all module 1 were Firmicutes bacterium CAG 110, Collinsella massiliensis and Phascolarctobacterium sp CAG 266. In E3_all module 1 they were Butyricicoccus pullicaecorum, Anaerostipes caccae and Lactococcus lactis. The report describes B. pullicaecorum as an extensively studied butyrate-producing Clostridial-cluster-IV IBD-probiotic candidate, with published safety data and an anti-inflammatory short-chain-fatty-acid profile. It describes A. caccae as another canonical butyrate producer. [src: ibd_phage_targeting]

Both are top-degree hubs in the E3 pathobiont module, not in a separate healthy-commensal module. The report calls this biologically interesting. These butyrate producers are CD-depleted in most pooled analyses, yet they co-vary with pathobionts within the ecotype. At the NB06 stage the report proposed a metabolic-partner or cross-feeding interpretation, in which pathobiont-produced substrates support the commensal and the commensal's butyrate does not suppress the pathobiont in this context. That was an interim interpretation. [src: ibd_phage_targeting] The report's final interpretation is shared-environment co-occurrence, not cross-feeding. NB09c's paired sample-level test found only 7 strict triangles, and none of them was a butyrogenic cross-feeding intermediate. It also found lactate associations of opposite sign for A. caccae and the pathobionts. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]]. The report still cautions against "preserve butyrate-producers" as a naive phage-targeting goal. These species may track with pathobionts, not against them. [src: ibd_phage_targeting]

## Anaerostipes caccae and iron-pathway coupling with module pathobionts

NB07c asked whether the non-pathobiont anchor commensals of Crohn's disease (CD)-specific co-occurrence modules are metabolically coupled to the pathobionts beside them. Anaerostipes caccae showed clean positive coupling with pathobionts in one ecotype module, and the iron-pathway signal turned out to belong mainly to Escherichia coli. A later analysis (NB09c) replaced the cross-feeding reading of the A. caccae result with a shared-environment reading. [src: ibd_phage_targeting]

### Setting and method

The earlier NB06 analysis found that 4–5 of 6 actionable Tier-A inflammatory bowel disease (IBD) pathobionts co-cluster in a single CD-specific module per ecotype. E1_CD module 0 has 75 nodes. Its anchor commensals are Clostridiales bacterium 1_7_47FAA, Anaerostipes caccae and Bacteroides nordii. It also holds 5 actionable Tier-A pathobionts: H. hathewayi, F. plautii, E. bolteae, E. lenta and M. gnavus. A. caccae is the only genuine butyrate-producer among the module-anchor commensals. E3_CD module 1 has 57 nodes. Its anchors are two oral Actinomyces (oral-taxon-181 and HMSC035G02, both oral ectopic colonizers) and the lactate utilizer Lactonifactor longoviformis. Four pathobionts sit in the module: E. lenta, H. hathewayi, E. coli and M. gnavus. [src: ibd_phage_targeting]

For each anchor–pathobiont pair, NB07c computed Spearman ρ within IBD substudies. It combined three robust substudies (ZellerG_2014, NielsenHB_2014, IjazUZ_2017) by Fisher z-meta-analysis and checked sign concordance. An iron layer added triple correlations (anchor × pathobiont × iron pathway) over 15 iron/heme pathways, to tell a community-wide iron signature from a pathobiont-specific one. The 15 pathways include ENTBACSYN-PWY (enterobactin biosynthesis), HEMESYN2-PWY (heme biosynthesis II) and 8 menaquinol-biosynthesis pathways. [src: ibd_phage_targeting]

### A. caccae coupling in E1_CD

A. caccae coupled positively with all 5 module pathobionts, with sign concordance 1.0 across all 3 substudies. The meta-analytic ρ was +0.39 with E. bolteae (the strongest pair), +0.33 with H. hathewayi, +0.31 with M. gnavus, +0.29 with F. plautii and +0.08 with E. lenta (the weakest). [src: ibd_phage_targeting]

B. nordii coupled negatively with M. gnavus (ρ_meta −0.21) and F. plautii (−0.20). The report reads this as niche competition for similar polysaccharide substrates, with CD selecting one side over the other. [src: ibd_phage_targeting]

### Iron signal belongs mainly to E. coli

Mean correlation with the 15 iron pathways was +0.13 for A. caccae, much weaker than +0.45 for [[entities/escherichia-coli|E. coli]]. NB07c concluded the A. caccae coupling was not iron-mediated and, at that stage, most likely substrate-, sugar- or lactate-mediated. That substrate reading was later superseded (see below): NB09c found sample-level evidence does not support cross-feeding and favors shared-environment co-occurrence. Other pathobionts had mean iron-pathway correlations of +0.20 (H. hathewayi), +0.17 (F. plautii), +0.16 (M. gnavus), +0.09 (E. bolteae) and +0.03 (E. lenta). [src: ibd_phage_targeting]

The report reads the E. coli value (ρ = +0.45 across 2,674 CMD_IBD samples) as showing that E. coli dominantly carries the iron-pathway signal. Only E. coli among the actionable Tier-A species had NB05 iron-siderophore MIBiG matches (yersiniabactin and enterobactin). NB07c therefore narrowed the iron theme. In its framing, CD's E. coli (adherent-invasive E. coli, AIEC, subset) drives iron acquisition, and the other Tier-A pathobionts have non-iron specializations. [src: ibd_phage_targeting] See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

NB07c listed those non-iron specializations as TMA/choline for H. hathewayi, bile-acid 7α-dehydroxylation for F. plautii and glucorhamnan/mucin for M. gnavus. NB09c later replaced the TMA/choline part: the signal is a combined Enterobacteriaceae and Lachnospiraceae signal, not one specific to H. hathewayi. [src: ibd_phage_targeting]

### E3_CD anchors

In E3_CD, only Lactonifactor × E. lenta coupling is strong (ρ_meta = +0.27). The two oral Actinomyces anchors couple weakly, at about ρ=0.17–0.19 with M. gnavus and E. lenta. The report interprets them as co-trafficked ectopic colonizers under CD inflammation. Their module membership reflects shared inflammation-driven colonization, not metabolic coupling. [src: ibd_phage_targeting]

### Cross-feeding reading replaced

NB07c first read the A. caccae pattern as butyrate-producer cross-feeding on pathobiont-released substrates, and judged H3a-new partially supported. The evidence was four strong, sign-concordant A. caccae pairs in E1_CD, and no metabolic-coupling structure among E3_CD anchors. NB07c deferred the separation of cross-feeding from shared-environment co-occurrence to metabolite corroboration in NB09c. NB09c replaced the earlier reading. Sample-level paired evidence does not support cross-feeding, and shared-environment co-occurrence is the more parsimonious explanation. [src: ibd_phage_targeting]

### Consequences for cocktail design

NB07c first warned that phage depletion of M. gnavus, F. plautii, H. hathewayi or E. bolteae might incidentally reduce A. caccae through substrate loss. It added that losing this anti-inflammatory butyrate-producer could partly offset the cocktail's benefit. NB09c replaced that warning. A substrate–product relationship is not detectable at sample level, so phage targeting of pathobionts is unlikely to substantially deplete A. caccae through metabolic coupling. NB07c's proposed "metabolic-coupling cost" annotation for Tier-A targets was likewise replaced. Bile-acid coupling cost is now the primary per-target ecological-cost annotation. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]] and [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

## Paired HMP2 metabolomics, bile-acid 7α-dehydroxylation network and coupling cost

The paired HMP2 analysis (NB09c) asked whether sample-level metabolomics supports cross-feeding between a commensal anchor and pathobionts, and whether it shows a bile-acid 7α-dehydroxylation network. It found almost no support for cross-feeding and clear sample-level support for the bile-acid network. It rests on 468 paired CSM* HMP2 samples that have both metabolomics and cMD MetaPhlAn3 metagenomics, under plan v1.9's no-raw-reads scope. The bile-acid result became the report's primary per-target ecological-cost annotation. [src: ibd_phage_targeting]

### Cross-feeding test: weak and mostly null

The strict triangle test found only 7 triangles across 8 species × 583 named HMP2 metabolites. It required same-sign anchor–pathobiont correlations, both |ρ|>0.20 and both FDR<0.10. The top candidates were caffeine (B. nordii / F. plautii), linoleoylethanolamide (B. nordii / E. lenta; A. caccae / E. lenta), urobilin (A. caccae / E. lenta; B. nordii / E. lenta) and cholate (A. caccae / F. plautii; B. nordii / F. plautii). None of the 7 is a butyrogenic cross-feeding intermediate. The report reads the pattern as shared-niche health-direction co-occurrence. These commensal species correlate negatively with cholate and positively with urobilin (which NB09a found CD-DOWN), so they co-occur in healthy or normobiotic samples rather than CD-dysbiotic ones. [src: ibd_phage_targeting]

Correlations (ρ) for each metabolite, in the order A. caccae, B. nordii, H. hathewayi, F. plautii, E. bolteae, E. lenta, M. gnavus, E. coli:

| Metabolite | Values |
|---|---|
| butyrate | +0.10, +0.13, -0.08, -0.02, -0.04, -0.05, -0.02, +0.04 [src: ibd_phage_targeting] |
| lactate | +0.18, +0.10, +0.03, -0.23, -0.20, -0.07, +0.10, +0.24 [src: ibd_phage_targeting] |
| choline | +0.04, +0.01, -0.07, -0.16, -0.15, -0.13, +0.11, +0.25 [src: ibd_phage_targeting] |
| carnitine | -0.04, -0.02, -0.01, -0.18, -0.06, -0.04, +0.04, +0.19 [src: ibd_phage_targeting] |
| putrescine | -0.04, -0.09, -0.07, -0.02, -0.15, -0.11, +0.13, +0.19 [src: ibd_phage_targeting] |
| tryptophan | -0.09, -0.10, -0.10, -0.13, -0.10, -0.22, +0.14, +0.25 [src: ibd_phage_targeting] |

The butyrate–A. caccae association (+0.10) is significant but very weak. It is consistent with A. caccae producing butyrate at the population level. The report attributes the weak signal partly to HMP2 LC-MS undersampling of SCFAs, since only butyrate and propionate were detected. It attributes the rest to gut butyrate pools dominated by Faecalibacterium and Roseburia. The report calls the opposite-sign lactate associations of A. caccae versus F. plautii and E. bolteae its strongest evidence against cross-feeding. It reads them as different cohort-level metabolic niches. [src: ibd_phage_targeting]

### E. coli dominates the TMA/choline signal

[[entities/escherichia-coli]] dominated the cohort-level correlations. Its cadaverine correlation was +0.45, the strongest in the curated panel. The report links these to canonical E. coli / Enterobacteriaceae metabolism: lysine decarboxylase to cadaverine, arginine decarboxylase to putrescine, and choline and carnitine as substrates. [src: ibd_phage_targeting]

The earlier v1.8 §9 H. hathewayi TMA/choline finding, from cMD pathway-level analysis, did not strongly replicate at HMP2 sample level. H. hathewayi × choline was ρ=−0.07 (not significant). The report narrows that finding to a combined Enterobacteriaceae + Lachnospiraceae signal, not one specific to H. hathewayi. It proposes that H. hathewayi prevalence is lower in HMP2 paired samples (25 %) than in the cMD studies, and that E. coli's high prevalence (50 %) and abundance variance dominate the sample-level signal. [src: ibd_phage_targeting]

### Bile-acid 7α-dehydroxylation network

F. plautii, E. lenta and E. bolteae show the predicted substrate-product signature. They correlate negatively with primary tauro-conjugated bile acids and positively with secondary unconjugated bile acids. The report calls this direct sample-level confirmation of the network in HMP2. M. gnavus and E. coli show the opposite pattern, so the report places them outside the network. [src: ibd_phage_targeting]

Correlations (ρ), same species order as above:

| Bile acid | Values |
|---|---|
| tauro-α/β-muricholate (primary, tauro) | -0.03, -0.15, 0.00, -0.04, -0.04, -0.11, +0.20, +0.06 [src: ibd_phage_targeting] |
| cholate (primary, unconjugated) | -0.13, -0.18, -0.10, -0.26, -0.10, -0.13, +0.11, -0.02 [src: ibd_phage_targeting] |
| deoxycholate (secondary) | -0.07, +0.05, -0.12, +0.06, +0.17, +0.03, -0.10, -0.05 [src: ibd_phage_targeting] |
| lithocholate (secondary) | -0.05, +0.06, -0.12, +0.15, +0.18, +0.07, -0.20, -0.13 [src: ibd_phage_targeting] |
| ketodeoxycholate (secondary, oxidized) | -0.12, -0.15, -0.01, -0.19, -0.05, -0.14, +0.14, +0.24 [src: ibd_phage_targeting] |

### Six-line corroboration

Other lines point the same way:
- NB07b: F. plautii had no within-carrier CD-up pathways; the NB07b results table gives 0 CD-up and 2 CD-down pathways, and the NB07 v1.8 H3a (b) retest also gives 0 CD-up. [src: ibd_phage_targeting]
- NB09a: subject-level CD-up tauro-α/β-muricholate and free taurine, consistent with reduced microbial 7α-dehydroxylation in CD (Crohn's disease). [src: ibd_phage_targeting]
- NB05: F. plautii and E. lenta are actionable Tier-A pathobionts. [src: ibd_phage_targeting]
- Literature: Franzosa 2019 and Devlin & Fischbach 2015 describe a bile-acid 7α-dehydroxylation deficit as a canonical IBD (inflammatory bowel disease) finding. [src: ibd_phage_targeting]

The report calls this a second six-line cross-corroboration narrative alongside iron acquisition, and bile-acid biology a second mechanism axis with multi-line convergence. [src: ibd_phage_targeting]

### Bile-acid coupling cost

The report replaces "metabolic-coupling cost" with bile-acid coupling cost as the primary per-target ecological-cost annotation for the NB05 actionable Tier-A set. [src: ibd_phage_targeting] The costs are:
- F. plautii: highest. Cholate is −0.26 and lithocholate +0.15, indicating 7α-dehydroxylation activity. Phage depletion is predicted to shift the bile-acid pool toward primary inflammatory forms. [src: ibd_phage_targeting]
- E. bolteae: moderate. Deoxycholate +0.17 and lithocholate +0.18 indicate a secondary 7α-dehydroxylation contributor. [src: ibd_phage_targeting]
- E. lenta: moderate. Cholate −0.13 and ketodeoxycholate −0.14 form a partial 7α-dehydroxylation pattern, consistent with Eggerthellaceae bile-acid metabolism. [src: ibd_phage_targeting]
- H. hathewayi, M. gnavus and E. coli: low, because these species are not in the 7α-dehydroxylation network in this dataset. [src: ibd_phage_targeting]

## Serology against Tier-A pathobionts

The NB11 notebook asked whether anti-microbial antibody titers track Tier-A pathobiont abundance within IBD (inflammatory bowel disease) patients (hypothesis H3e). The strict H3e was not supported. The top observed |r| was 0.31 with FDR=0.40, and no assay-by-species pair cleared |r|>0.40 with FDR<0.10. The data come from one cohort of 67 subjects at 3 sites, and the report calls that design structurally low-power. [src: ibd_phage_targeting]

### Hypothesis and design

H3e (plan v1.7) predicted that antibody titers correlate with Tier-A pathobiont abundance in IBD patients. It used n=67 subjects across 3 sites (CCHMC/Harvard/Emory), site as a covariate, and an effect threshold |r|>0.40 calibrated to n=67 power 0.80 at α=0.05. NB11 used cMD-fetched HMP2 MetaPhlAn3 abundance and the mart table `fact_serology`, which holds 2,520 measurements across 12 assays. All 67 serology subjects matched cMD MetaPhlAn3 metagenomics. E-prefix subjects are Emory, H-prefix Harvard, and M-prefix MGH/CCHMC. The report crossed six EU-deduplicated serology axes (ANCA, ASCA, CBir1, IgA-ASCA, IgG-ASCA, OmpC) with 8 species, giving 48 tests. The 8 species were 6 actionable Tier-A core species and 2 NB07c module-anchor commensals. Tests used partial Pearson r residualized on site dummy variables, with BH-FDR. The run used run_nb11.py under plan v1.7 H3e and v1.9 no-raw-reads. [src: ibd_phage_targeting]

### Cohort sanity check

The six serology axes showed canonical IBD direction in n=32 CD (Crohn's disease) + 14 UC + 21 nonIBD subjects, except OmpC, which matched only partly. [src: ibd_phage_targeting] Mean values in CD and UC were:

| Assay | CD | UC | Expected pattern |
|---|---|---|---|
| ANCA | 17.8 | 42.6 | UC-elevated pANCA [src: ibd_phage_targeting] |
| ASCA | 0.28 | 0.0 | CD-elevated [src: ibd_phage_targeting] |
| CBir1 | 29.0 | 13.7 | CD-elevated anti-flagellin [src: ibd_phage_targeting] |
| IgA ASCA | 14.2 | 1.2 | CD-elevated [src: ibd_phage_targeting] |
| IgG ASCA | 15.0 | 3.6 | CD-elevated [src: ibd_phage_targeting] |
| OmpC | 9.3 | 7.6 | slight CD elevation, partial match [src: ibd_phage_targeting] |

The report reads this as validation of standard immunology biology. [src: ibd_phage_targeting]

### Top associations

The report lists six pairs with partial r of +0.22 to +0.31 and FDR of 0.40 to 0.59. [src: ibd_phage_targeting] Site-stratified results follow for each.

- ANCA × Mediterraneibacter gnavus: partial r=+0.31, raw ρ=+0.24, FDR=0.40. Harvard r=+0.456 (p=0.008); CCHMC r=−0.03 NS (not significant). [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]].
- OmpC × Eggerthella lenta: partial r=+0.29, raw ρ=+0.10, FDR=0.40. CCHMC r=−0.02 NS; Harvard r=+0.14 NS. [src: ibd_phage_targeting] See [[entities/eggerthella-lenta]].
- ANCA × Hungatella hathewayi: partial r=+0.23, raw ρ=+0.16, FDR=0.59. Harvard r=+0.345 (p=0.050); CCHMC r=+0.02 NS. [src: ibd_phage_targeting]
- IgA-ASCA × Escherichia coli: partial r=+0.23, raw ρ=+0.22, FDR=0.59. Harvard r=+0.30 (p=0.09); CCHMC r=+0.06 NS. [src: ibd_phage_targeting] See [[entities/escherichia-coli]].
- CBir1 × Enterocloster bolteae: partial r=+0.22, raw ρ=+0.22, FDR=0.59. CCHMC r=+0.381 (p=0.035); Harvard r=+0.04 NS. [src: ibd_phage_targeting]
- ANCA × Flavonifractor plautii: partial r=+0.22, raw ρ=+0.32, FDR=0.59. CCHMC r=+0.443 (p=0.013); Harvard r=+0.25 NS. [src: ibd_phage_targeting] See [[entities/flavonifractor-plautii]].

Most associations concentrated in one of the two productive sites, Harvard or CCHMC, and diluted when the cohort was aggregated. The cohort has Harvard 33 + CCHMC 31 + Emory 3 subjects. Single-site partial r reached |r|≈0.40–0.46 individually. The pull toward null in the pooled cohort kept the strict |r|>0.40 + FDR<0.10 threshold from being met. [src: ibd_phage_targeting]

### Interpretation (the report's proposals)

The report offers these readings as interpretations of the associations above.

- Positive ANCA links with M. gnavus, H. hathewayi and F. plautii are described as consistent with high-pathobiont-burden states triggering a broader anti-microbial humoral response. pANCA is canonically UC-associated. [src: ibd_phage_targeting]
- CBir1 × E. bolteae is called mechanistically coherent, because CBir1 is anti-bacterial-flagellin and E. bolteae is flagellated. [src: ibd_phage_targeting]
- IgA-ASCA × E. coli is called the most mucosal-immunity-relevant axis. IgA is the gut-immunity isotype, and the +0.23 correlation is described as consistent with E. coli outer-antigen recognition. [src: ibd_phage_targeting]

### Verdict and implications

The H3e verdict is PARTIAL, but NOT SUPPORTED at the strict plan threshold. For cocktail design, serology is not yet a quantitative target-prioritization signal at the per-target level in this cohort. The ceiling of |r|≈0.31 means a subject's anti-M. gnavus ANCA titer cannot confidently predict that subject's M. gnavus abundance. The CD-vs-UC axes are intact (ANCA-UC, ASCA-CD, CBir1-CD). Serology can therefore serve as a CD-vs-UC stratifier, but not as a per-target abundance predictor. [src: ibd_phage_targeting] See [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

### Limits

- n=67 across 3 unevenly distributed sites is structurally low-power for |r|>0.40 detection at α=0.05 with 48-test correction. [src: ibd_phage_targeting]
- Subject-level aggregation loses longitudinal information, because each subject contributed multiple serology and metagenomics visits. Mixed-effects regression would have more power, but unbalanced visit counts complicate interpretation. [src: ibd_phage_targeting]
- OmpC and ANCA cross-react with related antigens beyond their named targets. Per-species attributions are therefore correlative rather than exclusive. [src: ibd_phage_targeting]
- The single-cohort caveat is structural, with no project-internal replication path. [src: ibd_phage_targeting] Multi-cohort meta-analysis is the next step but is outside project scope. [src: ibd_phage_targeting]

### Outputs

The 48 tests, with partial Pearson r, raw Spearman ρ and BH-FDR, are in `data/nb11_serology_species_correlations.tsv`. Site-stratified results for the top 10 pairs are in `data/nb11_serology_site_stratified.tsv`. The formal verdict is in `data/nb11_h3e_verdict.json`. [src: ibd_phage_targeting]

## Joint taxonomy–metabolomics axis separating Crohn's disease in HMP2

The NB07d pilot asked whether one joint axis in paired HMP2 taxonomy and metabolomics data separates Crohn's disease (CD) from nonIBD. It found one: canonical component CC1 (r=0.964) separates CD from nonIBD (Mann–Whitney p = 4e-4), and CC2–CC4 do not clearly separate diagnoses. The evidence is one pilot on 106 paired subjects, and the report names limits on it. The report says NB07d is a multi-omics joint-factor pilot, not a formal H3 hypothesis test. [src: ibd_phage_targeting]

### CC1 as a single CD-vs-nonIBD axis

The report calls the pilot successful and names CC1 the unified CD-vs-nonIBD axis in joint species–metabolite space. CC1 had canonical r=0.964, mean CD +0.235, mean UC +0.123, mean nonIBD −0.593, a CD-vs-nonIBD Cliff effect of +0.498 and Mann–Whitney p = 4e-4. The report says CC1 separates CD from nonIBD by ~0.83 SD, with ulcerative colitis (UC) in between. It reads this as UC being a milder dysbiosis state on the same axis. [src: ibd_phage_targeting]

The report states that CC1 jointly captures the species and metabolite signatures of all 8 H3 sub-hypotheses. It says CC1 recapitulates all Pillar 3 mechanism narratives. It also says CCA on jointly PCA-transformed modalities rediscovers the per-modality H3 signals independently. Its interpretation is that the dominant cross-modality structure is CD pathobiont-module dominance at the species level plus its metabolic consequences. The report adopts CC1 as its operational definition of CD biology in HMP2 for cocktail design. For ecotypes, E1-Bact2-transitional and E3-Bacteroides-expanded species loaded positively on CC1, and E0-commensal species loaded negatively. [src: ibd_phage_targeting]

### The other canonical pairs

All four canonical correlations were strong: r = 0.964, 0.928, 0.911 and 0.889. [src: ibd_phage_targeting] Only CC1 discriminated diagnosis clearly. The rest were null or borderline:

| Factor | canon r | Mean CD | Mean UC | Mean nonIBD | Cliff CD-vs-nonIBD | MW p |
|---|---|---|---|---|---|---|
| CC2 | 0.928 | -0.017 | +0.130 | -0.117 | +0.092 | 0.51 [src: ibd_phage_targeting] |
| CC3 | 0.911 | -0.030 | -0.166 | +0.250 | -0.146 | 0.30 [src: ibd_phage_targeting] |
| CC4 | 0.889 | -0.152 | -0.082 | +0.387 | -0.274 | 0.05 [src: ibd_phage_targeting] |

The report calls the CC2–CC4 signal suggestive but not strongly disease-discriminative. [src: ibd_phage_targeting]

### Data and method

The analysis used 106 paired HMP2 CSM* subjects from NB09c. Taxonomy was 130 species at ≥10% prevalence, CLR-transformed. Metabolomics was 582 named metabolites in log10 intensity with ≥30% non-NaN coverage. Each modality was reduced to 30 principal components, and CCA then gave 4 canonical pairs. The pilot used sklearn CCA on per-modality PC scores because mofapy2 was unavailable. The report states that CCA on PC scores captures the same canonical-correlation signal as MOFA+ in the two-modality case. [src: ibd_phage_targeting]

### Caveats

- Pathways are absent. The pathway-abundance table in the mart holds only CMD_IBD_PATHWAYS, and the project disallowed raw-read processing. [src: ibd_phage_targeting] Adding cMD_IBD pathways would need sample-level pairing, because the existing pathway slice is not paired with HMP2 metabolomics. [src: ibd_phage_targeting]
- CCA cannot find modality-specific factors. MOFA+ would add ~5–10 unique factors per modality on top of the joint factors. [src: ibd_phage_targeting]
- The pilot does not replace a full three-modality MOFA+ with factor-relevance gating. [src: ibd_phage_targeting]
- All four canonical correlations exceed 0.88. The report says this suggests over-aligned per-modality PCAs and that a proper MOFA+ would impose sparsity to gate factor count. [src: ibd_phage_targeting]
- The report considers n=106 modest for a 4-factor decomposition. [src: ibd_phage_targeting]
- Proposed extension: regress factor scores on ecotype and diagnosis, to test whether residual factor variance encodes ecotype-specific biology. [src: ibd_phage_targeting]

## Species and metabolite loadings on the Crohn's disease joint axis

In the report's HMP2 joint species–metabolite analysis (NB07d), the first canonical-correlation axis, CC1, separates Crohn's disease (CD) from non-IBD. All 6 actionable Tier-A core species load CD-positive on it, and its metabolite loadings match several earlier CD findings from other notebooks. The report reads this as an independent rediscovery of the NB06 H2d pathobiont module structure. The loadings below come from the HMP2 NB07d pilot, and the report ties several metabolite groups to results from earlier notebooks. [src: ibd_phage_targeting]

### Species loadings

All 6 actionable Tier-A core species load in the CD direction on CC1. [src: ibd_phage_targeting] The values are:

| Species | CC1 loading |
|---|---|
| M. gnavus | +0.195 [src: ibd_phage_targeting] |
| E. coli | +0.173 [src: ibd_phage_targeting] |
| F. plautii | +0.153 [src: ibd_phage_targeting] |
| H. hathewayi | +0.144 [src: ibd_phage_targeting] |
| E. lenta | +0.109 [src: ibd_phage_targeting] |
| E. bolteae | +0.103 [src: ibd_phage_targeting] |

The oral-gut Tier-B candidates also load positive: V. parvula +0.194, A. intestini +0.161 and V. atypica +0.151. [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]], [[entities/escherichia-coli]], [[entities/flavonifractor-plautii]] and [[entities/eggerthella-lenta]].

Negative loadings, the commensal direction, match the NB01b ecotype-defining commensals. These are R. bromii −0.173, R. bicirculans −0.170 and A. putredinis −0.169. L. eligens and B. intestinihominis [src: ibd_phage_targeting] also load negative.

The report says two analytical approaches converge on the same biology: CLR plus Spearman plus Louvain modules, and CCA joint factors. [src: ibd_phage_targeting]

### Metabolite loadings

The report lists CC1 metabolite loadings that include urobilin CD-down, polyamines, PUFAs, cadaverine associated with E. coli, linoleoyl and palmitoyl ethanolamides, and secondary bile-acid depletion. [src: ibd_phage_targeting] Each group below is tied by the report to an earlier result.

**CD-depleted (negative) loadings.** Urobilin had 3 instances, with a maximum of −0.143. Glycodeoxycholate was −0.113, lithocholate −0.080 and caproate −0.113. The report ties these to NB09b 100 % cross-cohort urobilin CD-down and NB09c bile-acid-pool depletion in CD. [src: ibd_phage_targeting]

**Fatty-acid amides.** Linoleoyl ethanolamide loaded +0.110 and +0.106. Palmitoylethanolamide loaded +0.108. The report links these to the NB08a ebf/ecf biosynthetic-gene-cluster family, CD-up at p<1e-31 (Elmassry 2025). [src: ibd_phage_targeting]

**Polyamines.** The loadings were N-acetylputrescine +0.105, diacetylspermine +0.091, cadaverine +0.086 and putrescine +0.084. The report links them to NB09a polyamine enrichment (odds ratio, OR=14.6) and to the NB09c cadaverine–E. coli association (ρ=+0.45). [src: ibd_phage_targeting]

**Long-chain PUFAs.** Docosapentaenoate loaded +0.092 and +0.091, adrenate +0.081 and arachidonate +0.048. The report links these to NB09a enrichment (OR=7.9) and NB09b 75 % cross-cohort concordance. [src: ibd_phage_targeting]

**Other positive loadings.** Sphingosine-isomer1/2 loaded +0.109 and +0.105, which the report links to CD-up lipid classes. 7-methylguanine loaded +0.121, linked to H. hathewayi purine recycling. ADMA/SDMA loaded +0.099. The report describes it as a uremic-toxin marker connected to arginine catabolism and trimethylamine (TMA)/choline. [src: ibd_phage_targeting]

## Per-modality tests of the Crohn's disease mechanism hypotheses

Across the metagenomic, strain-genomic, biosynthetic-gene-cluster, metabolomic and serological modalities, the report tests the Crohn's disease (CD) mechanism hypotheses H3a to H3e. H3a, H3b and H3d-DA are supported, H3c is partially supported, H3e is partial overall but not supported at the strict plan threshold, and H3d-clust is not supported. [src: ibd_phage_targeting] Limits are stated next to each result.

### H3a: pathway differences and pathobiont attribution (NB07a, NB07c)

NB07a supports H3a (a + c). Within-IBD-substudy CD-vs-nonIBD pathway differential abundance yields 52 CD-up MetaCyc pathways (FDR<0.10, |effect|>0.5), with permutation null mean 0.077. It also reports 137 pathway-pathobiont attribution pairs at |ρ_meta|>0.4. One of these hits is heme biosynthesis (PWY-5920) with [[entities/escherichia-coli|Escherichia coli]] at ρ=0.640. The report says this recapitulates adherent-invasive E. coli (AIEC) biology. [src: ibd_phage_targeting]

The v1.7 regex-on-pathway-names test of H3a (b) gave FAIL-degenerate. The report replaced it with the v1.8 test, which uses the ModelSEEDDatabase MetaCyc class hierarchy (90 % coverage of 575 HUMAnN3 pathways). That test supports H3a (b). Its dominant CD-up theme is iron/heme acquisition (OR=8.1, FDR 7e-6; 15 of 52 CD-up pathways). It also finds Hungatella hathewayi purine/pyrimidine recycling (OR=4.9) and TMA/choline (OR=9.3) enrichment. The same data gave the opposite verdict under the other ontology, and the report encoded the lesson as plan norm N17. [src: ibd_phage_targeting] See [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]].

NB07c found Anaerostipes caccae correlated with pathobionts in E1_CD, initially consistent with butyrogenic cross-feeding. Spearman ρ was +0.39 with Enterocloster bolteae, +0.33 with H. hathewayi, +0.31 with Mediterraneibacter gnavus and +0.29 with Flavonifractor plautii. NB09c paired-sample disambiguation rejected cross-feeding: only 7 strict triangles, and lactate associated with A. caccae with the opposite sign to pathobionts. The report reframes the coupling as shared-environment co-occurrence in healthy/normobiotic samples. [src: ibd_phage_targeting]

### H3b: strain adaptation (NB10a)

NB10a supports H3b. Across 23,579 FDR<0.10 Kumbhari strain-adaptation genes from 59 species, IBD-biased genes are 1.38× enriched for adaptation functions (mucin/glycan, two-component signaling, antibiotic resistance, virulence; OR=1.38, p=2.4e-6). They are 0.62× depleted for housekeeping (OR=0.62, p=6.4e-20), and the strict housekeeping-domination bound was rejected. F. plautii had 0 FDR-passing genes, which the report reads as confirming species-abundance-mediated CD association, corroborating NB07b. [src: ibd_phage_targeting]

### H3c: biosynthetic gene clusters (NB08a)

NB08a partially supports H3c. BGC-theme Fisher enrichments are iron_siderophore OR=44.4 (FDR 6e-56), genotoxin_microcin OR=234 (FDR 3e-35) and NRPS-PKS-hybrid OR=1.5 (FDR 0.04). E. coli alone among Tier-A core species carries the iron-plus-genotoxin signature. It has 54 iron MIBiG clusters (19 Yersiniabactin, 16 Enterobactin, 19 siderophore-class) and 25 genotoxin clusters, including 8 Colibactin and 15 Microcin B17. Five of 6 Tier-A core species have CD-up CB-ORF rates above background. ebf/ecf RPKM is CD-up across 4 cohorts at p<1e-31, replicating Elmassry 2025. [src: ibd_phage_targeting]

### H3d: metabolomics (NB09a to NB09d)

NB09a supports H3d-DA. 52 of 579 named HMP2 metabolites pass subject-level differential abundance (50 CD vs 26 nonIBD). Polyamines (OR=14.6) and long-chain PUFAs (OR=7.9) are Fisher-significant themes, with all listed members CD-up. Tauro-α/β-muricholate and free taurine are CD-up, which the report says corroborates the [[entities/flavonifractor-plautii|F. plautii]] 7α-dehydroxylation deficit. [src: ibd_phage_targeting]

NB09c used Spearman ρ on 468 paired CSM* HMP2 samples × 8 species × 583 metabolites. F. plautii, E. lenta and E. bolteae show the predicted negative association with primary tauro-bile-acids and positive with secondary bile acids; M. gnavus and E. coli show the opposite pattern. E. coli dominates cohort-level correlations (cadaverine +0.45, choline +0.25, tryptophan +0.25). [src: ibd_phage_targeting]

NB09b maps 122 of 592 named HMP2 metabolites to FRANZOSA_2019 peaks by m/z bridge (±0.005 Da), with 118 testable. Three themes replicate at ≥75 % sign-concordance, and there are 9 strict cross-cohort replications. [src: ibd_phage_targeting]

| Theme | Sign-concordance | n | Median Franzosa cliff |
|---|---|---|---|
| Urobilin/porphyrin | 100 % | 3 | −0.747 (strongest) [src: ibd_phage_targeting] |
| Acyl-carnitines | 80 % | 5 | +0.531 [src: ibd_phage_targeting] |
| Long-chain PUFAs | 75 % | 12 | +0.273 [src: ibd_phage_targeting] |

Cohort-aggregate bile-acid differential abundance is weaker than the NB09c paired evidence (primary 57 %, secondary 40 % sign-concordance). Polyamines cannot be bridged by m/z because of the low-mass HILIC-pos gap, so the HMP2 polyamine OR=14.6 stands as a single-cohort finding. [src: ibd_phage_targeting]

NB09d does not support H3d-clust. K=4 K-means on pooled HMP2 and Franzosa data (326 subjects × 111 features) gives cohort-driven, not diagnosis-driven, clusters. PC1 explains 79 % of variance and cleanly separates the cohorts. Cross-cohort LOSO ARI (adjusted Rand index) is 0.000, far below the 0.113 taxonomic baseline from NB04f. The within-pooled bootstrap ARI of 0.937 is misleading, because it measures cohort-batch reproducibility rather than biology. The report's lesson is that m/z-bridge metabolomics needs explicit batch correction (ComBat/SVA/RUV) for cross-cohort clustering. The taxonomic-feature NB01b consensus K=4 ecotype framework remains the project's primary ecotype basis for Pillar 4–5 cocktail design. [src: ibd_phage_targeting]

### H3e: serology (NB11)

NB11 ran 48 assay × species tests across 67 HMP2 subjects with site-adjusted partial Pearson r. The overall H3e verdict is partial, but it is not supported at the strict plan threshold. The top pair is ANCA × [[entities/mediterraneibacter-gnavus|M. gnavus]] at +0.31 (FDR 0.40), and no pair clears |r|>0.40 with FDR<0.10. The cohort sanity check passes: ANCA-UC, ASCA-CD and CBir1-CD match the canonical direction. Site-stratified single-site r reaches +0.46 at Harvard, but cohort aggregation pulls toward null. The report treats the single-cohort caveat as structural. It concludes that serology is usable as a CD-vs-UC stratifier but not as a per-target abundance predictor. [src: ibd_phage_targeting]

## Phage targetability and cocktail-design strategy for Tier-A pathobionts

The report asks which of the 6 actionable Tier-A core pathobionts can be targeted with phage, and how that shapes cocktail design. Three notebooks (NB12, NB13, NB14) give a 3-layer evidence stack: curated literature, experimental susceptibility and in-vivo phageome. The 6 targets sort into 4 phage-availability classes and 3 cocktail-design strategies. The literature layer rests on a 12-organism curated synthesis. Several targets have thin or absent phage evidence. [src: ibd_phage_targeting]

### Literature layer (NB12)

NB12 scores phage availability on a 0-3 ordinal scale: 0 is no known phages, 1 temperate or limited, 2 lytic literature, and 3 clinical trial or commercial cocktail. The scores come from `ref_phage_biology`, a literature-curated synthesis covering 12 organisms. The Tier-B phage score is layered on the NB05 actionable Tier-A scoring and the Pillar-3 mechanism profile. Among the 6 actionable targets, the classes are: Class 3 clinical (E. coli, EcoActive); Class 2 lytic literature (E. lenta PMBT5, E. bolteae PMBT24); Class 1 temperate-limited (M. gnavus, 6 temperate phages); Class 0 gap (H. hathewayi, F. plautii). [src: ibd_phage_targeting]

Per-target NB12 rows, given as NB05 score, phage score, lifestyle and bile-acid cost:

| Species | NB05 score | Phage score | Lifestyle | Bile-acid cost | Claim |
|---|---|---|---|---|---|
| H. hathewayi | 4.0 | 0 | none | low | [src: ibd_phage_targeting] |
| M. gnavus | 3.8 | 1 | temperate | low | [src: ibd_phage_targeting] |
| E. coli (AIEC) | 3.6 | 3 | lytic + clinical | low | [src: ibd_phage_targeting] |
| E. lenta | 3.3 | 2 | lytic literature | moderate | [src: ibd_phage_targeting] |
| F. plautii | 3.3 | 0 | unknown (not in ref) | highest | [src: ibd_phage_targeting] |
| E. bolteae | 2.8 | 2 | lytic literature | moderate | [src: ibd_phage_targeting] |

For E. coli, the matrix lists the EcoActive cocktail (7 lytic phages, clinical trials) and HER259, which targets FimH. For E. lenta it notes the characterized siphovirus PMBT5 and a non-BGC drug-metabolism mechanism attributed to Koppel 2018. For E. bolteae it identifies PMBT24 as a virulent, 99,962 bp Kielviridae phage and the best-characterized lytic phage among gut-anaerobe Tier-A targets. [src: ibd_phage_targeting]

The report flags a limit on the ranking. The 2 highest-NB05-scored species, H. hathewayi (4.0) and M. gnavus (3.8), have the weakest phage availability. [src: ibd_phage_targeting]

### Convergence of the three layers

The report treats agreement of three independent evidence types on the same per-target classification as the Pillar-4 rigor signal. [src: ibd_phage_targeting] Its closure synthesis gives these tiers:

- **E. coli AIEC (Tier-1):** EcoActive clinical-trial precedent. In NB13, a greedy minimum-set-cover 5-phage cocktail covers 94.7 % of 188 E. coli strains tested in PhageFoundry. [src: ibd_phage_targeting] Separately, 65 of 94 collection phages (69 %) were isolated against B2/D phylogroup hosts, which the report describes as predominantly AIEC. This counts phages by isolation host and does not measure cocktail coverage. [src: ibd_phage_targeting] Endogenous correlations are +0.18 with Podoviridae and +0.13 with Myoviridae. All 3 layers align. [src: ibd_phage_targeting]
- **E. lenta (Tier-2):** PMBT5 siphovirus literature. It is absent from the [[entities/phagefoundry|PhageFoundry]] collection and has no detectable in-vivo correlation. [src: ibd_phage_targeting]
- **E. bolteae (Tier-2):** virulent Kielviridae phage PMBT24 and a +0.12 Myoviridae correlation. It is absent from PhageFoundry. [src: ibd_phage_targeting]
- **M. gnavus (limited):** 6 temperate siphoviruses, absent from PhageFoundry, weak in-vivo signal. Alternatives are needed. [src: ibd_phage_targeting]
- **H. hathewayi (gap):** no known phages, absent from PhageFoundry, no detectable in-vivo correlation. It is a priority for external-database queries. [src: ibd_phage_targeting]
- **F. plautii (gap):** absent from literature curation and PhageFoundry, with no detectable in-vivo correlation. It also has the highest bile-acid-coupling cost, so the report prefers alternatives. [src: ibd_phage_targeting]

### Cocktail-design strategies (Pillar 4 to Pillar 5 hand-off)

The report defines 3 strategies for the 6 targets. [src: ibd_phage_targeting]

1. **Direct phage targeting (Tier-1).** This covers the E. coli AIEC subset, using EcoActive or the 5-phage NB13-derived cocktail DIJ07_P2 + LF73_P1 + AL505_Ev3 + 55989_P2 + LF110_P2. [src: ibd_phage_targeting] Strain-resolution diagnosis is required, using pks-island, Yersiniabactin and Enterobactin gene presence per NB07b and NB08a. [src: ibd_phage_targeting] The coverage figure applies to the 188 PhageFoundry-tested strains, not to UC Davis patient isolates. [src: ibd_phage_targeting]
2. **Phage targeting with monitoring (Tier-2).** This covers E. lenta with PMBT5 and E. bolteae with PMBT24, with bile-acid pool monitoring per NB09c §13. [src: ibd_phage_targeting] For [[entities/mediterraneibacter-gnavus|M. gnavus]], the report considers phage targeting possible if lytic-locked engineering succeeds. Current evidence is temperate-only, so engineering is one possible route, not the only one. [src: ibd_phage_targeting] If engineering fails, the report proposes biochemical glucorhamnan-synthesis inhibitors (Henke 2019). [src: ibd_phage_targeting]
3. **Alternatives for phage gaps.** H. hathewayi is the highest priority for INPHARED and IMG/VR queries, with GAG-degrading enzyme inhibitors as the fallback if no phages are found. [src: ibd_phage_targeting] [[entities/flavonifractor-plautii|F. plautii]] gets the lowest Pillar-5 priority because of its highest bile-acid-coupling cost. The report suggests deprioritizing it in favor of co-administering UDCA or a bile-acid-binding agent. [src: ibd_phage_targeting]

### Ecotype-specific use in the UC Davis cohort

The report maps the strategies onto ecotypes in the UC Davis cohort:

- **E0 (27 %):** minimal pathobiont burden, so it possibly needs no cocktail. [src: ibd_phage_targeting]
- **E1 (42 %):** the dominant CD (Crohn's disease) ecotype. The report assigns it a hybrid 3-strategy cocktail that is conditional. The NB13 5-phage E. coli cocktail applies only if the patient is AIEC-positive. PMBT24 and PMBT5 cover Tier-2 E. bolteae and E. lenta, and alternatives cover H. hathewayi and F. plautii. [src: ibd_phage_targeting] For E1 patients with active calprotectin and E. coli present, the report lists alternatives for M. gnavus as well. [src: ibd_phage_targeting] Bile-acid monitoring accompanies the Tier-2 targets. [src: ibd_phage_targeting] The E. coli component is also limited by the lack of per-patient AIEC strain-resolution diagnostics in the current cohort. [src: ibd_phage_targeting]
- **E3 (31 %):** severely Bacteroides-expanded, with prominent E. coli and M. gnavus. Cocktail and ecological-cost annotation are more critical because of the higher pathobiont burden. [src: ibd_phage_targeting]

Patient 6967 drifts longitudinally between E1 and E3. The report calls this its first central per-patient stability test for Pillar 5 and says dosing may need to be ecotype-state-aware. [src: ibd_phage_targeting]

### Outputs

NB12 provides a per-pathobiont scoring matrix with NB05, phage and Pillar-5 class (`data/nb12_phage_targetability_matrix.tsv`). It also provides a formal verdict file with the Pillar-4/5 hand-off and limitations (`data/nb12_phage_targetability_verdict.json`). [src: ibd_phage_targeting]

## Escherichia coli AIEC susceptibility data and 5-phage cocktail design

The report's NB13 analysis designs an *Escherichia coli* (AIEC, adherent-invasive *E. coli*) phage cocktail from one experimentally tested susceptibility dataset. A greedy set-cover on that dataset gives a 5-phage cocktail covering 94.7 % of 188 strains. The results come from one dataset, PhageFoundry `phagefoundry_strain_modelling` in the KBase Data Lakehouse, which the report calls the definitive *E. coli* AIEC phage-cocktail design dataset for this project. [src: ibd_phage_targeting] See also [[entities/phagefoundry]] and [[entities/escherichia-coli]].

### The susceptibility dataset

The dataset covers 96 phages and 188 *E. coli* strains, with experimentally tested susceptibility for 17,672 pairs. Of these pairs, 3,929 are susceptible and 13,743 resistant, a 22 % susceptibility rate. NB13 takes this data from Gaborieau, 2025-10-02. [src: ibd_phage_targeting]

### Cocktail design

Greedy minimum-set-cover yields a 5-phage cocktail covering 94.7 % of the 188 strains. Its phages are DIJ07_P2, LF73_P1, AL505_Ev3, 55989_P2 and LF110_P2. The report describes this size as comparable to the EcoActive 7-phage clinical-trial cocktail. [src: ibd_phage_targeting]

### AIEC relevance of the phages and escape candidates

NB13 reports that 65 of 94 phages (69 %) were isolated against B2/D phylogroup hosts. The report describes these hosts as predominantly AIEC, citing Dogan 2014 and Dubinsky 2022. [src: ibd_phage_targeting]

The top phages include isolates against LF82, LF73 and 536. The report's host-phylogroup analysis (section 20, NB13 PhageFoundry quantitative *E. coli* phage-cocktail design) treats these hosts differently. It identifies LF82 as the AIEC reference, and LF73 as a CD-associated AIEC strain. It identifies *E. coli* 536 as a UPEC/B2 archetype, not an AIEC reference. The executive-summary wording that calls all three canonical AIEC references is therefore imprecise. [src: ibd_phage_targeting]

Some strains stay uncovered by most phages. NB13 flags 26 strains (14 %) that are phage-resistant at ≤5 % susceptibility as escape candidates. [src: ibd_phage_targeting]

## In-vivo phageome evidence from HMP2 viromics

The HMP2 viromics data give direct in-vivo phage observations from patient stool. They support depletion of a microvirus in Crohn's disease (CD) and show carriage of *E. coli* phages. They show no observed phages for several gut anaerobes. The in-vivo correlations are modest (|ρ|≤0.18), and 80 % of observations lack a family call. [src: ibd_phage_targeting]

### Data scope

HMP2 fact_viromics holds 3,039 sample-rows of direct phage observations in patient stool. NB14 analyzes 3,039 viromics rows across 630 samples that have NB04h ecotype calls, a 97 % overlap. The quantitative-augmentation data found during NB12 execution were deferred to NB13. NB12 ran as run_nb12.py under plan v1.7 NB12 and v1.9 no-raw-reads. Spark authentication on the KBase Data Lakehouse was restored mid-execution, and PhageFoundry quantitative analysis was promoted to NB13. [src: ibd_phage_targeting]

### Microvirus depletion in CD

The pre-computed table ref_viromics_cd_vs_nonibd holds CD-vs-nonIBD differential abundance for 22 viruses. Its top hit is the microvirus Gokushovirus WZ-2015a, depleted in CD with log2FC=-2.7 and FDR=1e-11. NB14 finds the same virus CD-DOWN across ecotypes. In ecotype E1 the cliff is -0.358 with FDR=5e-7 (n_CD=231 vs n_HC=125). The report calls this consistent with Norman 2015 and Clooney 2019 on Microviridae depletion. [src: ibd_phage_targeting]

### Phage carriage by pathobionts and gaps

The fact_viromics table contains observations of 7 unique *E. coli* phages, as counted in the NB13 HMP2 viromics overlap analysis. The NB12 section of the report gives 16 unique *E. coli* phages for the same table. The report does not reconcile the two counts. The table also contains 13 unique *Klebsiella* phages. [src: ibd_phage_targeting] In HMP2, *E. coli* correlates with Podoviridae (Spearman +0.18) and Myoviridae (+0.13). The report reads these as in-vivo endogenous phage carriage by T7-like and T4-like Caudovirales families. [src: ibd_phage_targeting] See [[entities/escherichia-coli]].

The table has no observations of phages targeting H. hathewayi, M. gnavus, F. plautii, E. lenta or E. bolteae. The report says this confirms the gut-anaerobe phage coverage gap from the literature-curation side. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

H. hathewayi and M. gnavus correlate negatively with the dominant "Unknown" phage family. That family reflects a VirMAP family-classification gap covering 80 % of observations. [src: ibd_phage_targeting]

### Limits

All NB14 in-vivo correlations have |ρ|≤0.18. The report calls this a modest signal relative to the species-level CD axis. [src: ibd_phage_targeting]

## Quantitative E. coli phage-cocktail design

NB13 adds a strain-resolution, quantitative design layer for *Escherichia coli* phage cocktails. It uses the PhageFoundry `phagefoundry_strain_modelling` dataset in the KBase Data Lakehouse: 96 phages × 188 strains, 17,672 experimentally tested susceptibility pairs, AUC=0.88. Greedy set cover finds a 5-phage cocktail covering 94.7 % of strains. The data are binary susceptibility calls, and the report names limits on AIEC (adherent-invasive *E. coli*) relevance and on in-vivo use. [src: ibd_phage_targeting] See [[entities/phagefoundry]] and [[entities/escherichia-coli]].

### Cocktail size versus strain coverage

Across the matrix, 3,929 / 17,672 pairs were susceptible, a 22 % susceptibility rate. NB13 used greedy minimum-set-cover to find the smallest cocktail covering at least a target share of the 188 strains. [src: ibd_phage_targeting] Coverage rises quickly over the first few phages and then slowly:

| Target | Phages | Achieved coverage | Phages added |
|---|---|---|---|
| ≥50 % | 1 | 63.8 % | DIJ07_P2 (Phapecoctavirus) [src: ibd_phage_targeting] |
| ≥75 % | 2 | 81.4 % | + LF73_P1 (Tequatrovirus) [src: ibd_phage_targeting] |
| ≥90 % | 4 | 92.6 % | + AL505_Ev3 + 55989_P2 [src: ibd_phage_targeting] |
| ≥95 % | 5 | 94.7 % | + LF110_P2 [src: ibd_phage_targeting] |
| ≥99 % | 8 | 98.4 % | + NIC06_P2 + LF73_P4 + BCH953_P4 [src: ibd_phage_targeting] |

The report calls the single-phage breadth of DIJ07_P2 remarkable, since it alone lyses 63.8 % of strains. The report describes the 5-phage cocktail as comparable in size to the 7-phage EcoActive clinical-trial cocktail, both being 5-7 phages. The data files include the verdict JSON with compositions at 50/75/90/95/99 % coverage. [src: ibd_phage_targeting]

### Host phylogroup and AIEC relevance

The report cites AIEC strains as predominantly phylogroup B2 (~80 %) and D (~20 %). [src: ibd_phage_targeting] Phage host range by phylogroup of the isolation host:

| Phylogroup | Phages | Median host range | Maximum | Label |
|---|---|---|---|---|
| B2 | 50 | 21.3 % | 63.3 % | primary AIEC [src: ibd_phage_targeting] |
| D | 15 | 13.8 % | 63.8 % | secondary AIEC [src: ibd_phage_targeting] |
| A | 10 | 16.5 % | 39.4 % | predominantly commensal [src: ibd_phage_targeting] |
| B1 | 9 | 20.2 % | 50.5 % | predominantly commensal [src: ibd_phage_targeting] |
| Other (C/0/G) | 10 | varied | varied | rare [src: ibd_phage_targeting] |

The report states that 65 of 94 phages (69 %) were isolated against B2/D hosts and calls them strongly AIEC-relevant. Several broad-host-range B2/D phages came from canonical AIEC or related hosts. LF82_P8 (Mosigvirus, 60.1 %) was isolated against the AIEC reference LF82. LF73_P1 (62.8 %) has a host, LF73, that is a CD-associated AIEC strain. 536_P7 / 536_P9 come from *E. coli* 536, a UPEC/B2 archetype. [src: ibd_phage_targeting]

### Relation to HMP2 viromics

None of the 7 unique *E. coli* phages in HMP2 fact_viromics (D108, EC6, ECML-117, Murica, slur16, vB_EcoM-VpaE1, vB_EcoM_AYO145A) overlaps by name with PhageFoundry phages. The report treats the datasets as complementary. PhageFoundry holds research and clinical isolates with experimental susceptibility, and HMP2 holds natural phages seen in patient stool. It uses PhageFoundry as the primary source for cocktail design. [src: ibd_phage_targeting]

### Recommended cocktails

- Tier-1: 5 phages, stated 95 % strain coverage: DIJ07_P2 + LF73_P1 + AL505_Ev3 + 55989_P2 + LF110_P2. [src: ibd_phage_targeting] The achieved coverage for this set is 94.7 %. [src: ibd_phage_targeting]
- Extended Tier-1+: 8 phages, stated 99 % coverage, adding NIC06_P2 + LF73_P4 + BCH953_P4. The report calls it comparable in size to EcoActive. [src: ibd_phage_targeting] The achieved coverage is 98.4 %. [src: ibd_phage_targeting]

### Caveats

- Broad coverage does not separate AIEC from commensal *E. coli*. The report requires per-patient pks-island / Yersiniabactin / Enterobactin gene-presence detection before cocktail selection. [src: ibd_phage_targeting]
- PhageFoundry has no explicit AIEC-versus-commensal annotation. The 188 strains include LF82, LF73, 536, NIC06 and BCH953 as named isolation hosts, but accurate AIEC coverage needs a cross-reference to literature isolate annotations. [src: ibd_phage_targeting]
- The susceptibility matrix is binary, with no titer or burst size. Dosing also depends on burst size, receptor binding kinetics and gastric passage survival, which the report puts out of project scope. [src: ibd_phage_targeting]
- 26 strains (14 %) are phage-resistant at ≤5 % susceptibility. Their clinical significance needs a cross-reference to AIEC pks-island annotation. [src: ibd_phage_targeting]
- Zero overlap with HMP2 viromics means the project's data do not validate in-vivo gut delivery. That would need in-vivo testing. [src: ibd_phage_targeting]

## Endogenous phageome by ecotype and diagnosis

NB14 asks what the HMP2 endogenous phageome shows when it is split by ecotype and diagnosis. It adds an in-vivo phage-community layer to the report's curated-literature (NB12) and experimental-susceptibility (NB13) layers. The main results are one robust Crohn's disease (CD)-depleted virus, Gokushovirus WZ-2015a, and no strong endogenous phage candidates against Tier-A pathobionts. Power is limited because 80 % of phages are unclassified at family level and the ecotypes differ in size. [src: ibd_phage_targeting]

### Data

HMP2 `fact_viromics` has 3,039 sample-rows × 273 viruses, profiled with VirMAP. Cross-referencing with NB04h ecotype projections gives 630 of 648 viromics samples (97 %) with ecotype calls. These samples number 27 (E0), 484 (E1), 55 (E2) and 50 (E3), and span CD, UC and healthy. The NB14 evidence layer is 630 samples × 21 families. [src: ibd_phage_targeting]

### Differential abundance by ecotype

The per-ecotype, per-virus CD-vs-nonIBD Mann-Whitney analysis ran 85 tests across 4 ecotypes. Three passed a strict FDR<0.10. [src: ibd_phage_targeting] Gokushovirus WZ-2015a is CD-depleted in two ecotypes:

| Ecotype | Virus | Cliff δ | n_CD vs n_HC | FDR |
|---|---|---|---|---|
| E1 | Gokushovirus WZ-2015a | −0.358 | 231 vs 125 | 5e-7 [src: ibd_phage_targeting] |
| E2 | Gokushovirus WZ-2015a | −0.471 | 21 vs 20 | 0.056 [src: ibd_phage_targeting] |
| E2 | Human feces pecovirus | −0.300 | 21 vs 20 | 0.056 [src: ibd_phage_targeting] |

The report calls Gokushovirus WZ-2015a robustly CD-down across multiple ecotypes, strongest in E1. It says this independently rediscovers the precomputed `ref_viromics_cd_vs_nonibd` top hit (log2fc=-2.7, FDR=1e-11). It describes Gokushovirus as a Microviridae member with single-stranded DNA and a ~5 kb genome. It says the Gokushovirinae include a canonical crassphage-like lineage infecting Bacteroides / Prevotella gut commensals. It reads the depletion as consistent with Norman 2015 / Clooney 2019 IBD-Microviridae depletion. [src: ibd_phage_targeting]

A null result limits this. E0 Gokushovirus has cliff=-0.55 but does not pass FDR<0.10, which the report attributes to power. E1 has 231 CD samples, while E0, E2 and E3 have 12-30. [src: ibd_phage_targeting]

The report also describes modest ecotype-specific family variation. Anelloviridae is E1-specific, Parvoviridae is E2-elevated, and the Unknown family is E2-dominant. [src: ibd_phage_targeting]

### Pathobiont–phage-family correlations

NB14 tested Tier-A pathobiont species against phage families by Spearman correlation in 630 paired viromics+metaphlan3 samples. The artifact records 126 such correlations. [src: ibd_phage_targeting] The top correlations are:

| Species | Phage family | Spearman ρ | p |
|---|---|---|---|
| E. coli | Podoviridae | +0.183 | 4e-6 [src: ibd_phage_targeting] |
| H. hathewayi | Unknown | -0.150 | 2e-4 [src: ibd_phage_targeting] |
| M. gnavus | Unknown | -0.134 | 7e-4 [src: ibd_phage_targeting] |
| E. coli | Myoviridae | +0.125 | 0.002 [src: ibd_phage_targeting] |
| E. bolteae | Myoviridae | +0.119 | 0.003 [src: ibd_phage_targeting] |

The maximum absolute correlation is 0.183 (E. coli × Podoviridae). The report finds no strong (|ρ|>0.30) endogenous phage candidates targeting Tier-A pathobionts. [src: ibd_phage_targeting]

The report describes Podoviridae and Myoviridae as Caudovirales families that include T7-like and T4-like E. coli phages. It reads the positive E. coli correlations as plausible endogenous phage-host correlation, through commensal phage carriage or lysogenic-state co-occurrence. It reads the negative H. hathewayi and M. gnavus correlations as pathobiont blooms displacing unclassified phages, consistent with reduced phage diversity in CD dysbiosis. [src: ibd_phage_targeting] Both readings are the report's interpretations.

### Combined three-layer phage evidence

NB12 is the curated-literature layer. It classes E. coli AIEC (adherent-invasive E. coli) as clinical-trial-stage (EcoActive), M. gnavus as temperate-only, and H. hathewayi and F. plautii as phage gaps. NB13 is the PhageFoundry susceptibility layer, with 96 phages × 188 strains × 17,672 pairs. It reports that a 5-phage cocktail covers 94.7 % of the 188 PhageFoundry-tested E. coli strains and that 69 % of phages were isolated against AIEC-relevant B2/D phylogroup hosts. The report's combined verdict is that phage-therapy feasibility for [[entities/escherichia-coli]] is high, because the clinical cocktail, experimental susceptibility and in-vivo correlation all align. [src: ibd_phage_targeting]

For M. gnavus, H. hathewayi and F. plautii, the report confirms the gap across all three layers. These species have no clinical phages, no PhageFoundry coverage and no HMP2 in-vivo Podoviridae/Myoviridae signal. External database queries (INPHARED + IMG/VR) for these 3 gut-anaerobe gaps remain a highest-priority follow-up before clinical translation. The report lists them among the prerequisites outside the completed project, and Pillar 5 cocktail drafts were already delivered. [src: ibd_phage_targeting]

### Limits

- VirMAP leaves 80 % of observations as "Unknown" family. The report calls this the methodological limit rather than biology, and says it limits per-family DA and correlation power. [src: ibd_phage_targeting]
- Unknown-family aggregation hides species-level signal. Per-virus DA is more informative than per-family analysis for IBD-relevant phages. [src: ibd_phage_targeting]
- HMP2 viromics has no CRISPR-spacer-derived phage-host predictions. Finding phages for Tier-A hosts would need an IMG/VR cross-reference. [src: ibd_phage_targeting]

The analysis was run with `run_nb14.py`. [src: ibd_phage_targeting]

## Per-patient phage cocktail drafts for the UC Davis Crohn's cohort

NB15 builds per-patient phage cocktail drafts for all 23 UC Davis Crohn's disease (CD) patients, and NB16 separately tests longitudinal stability and a state-dependent dosing rule. Each patient profile combines ecotype, Montreal classification, calprotectin, medication and Kuehl_WGS Tier-A presence. Concrete phage drafts exist for 14 of 23 patients (61 %), and a pure phage cocktail is not feasible for any E1 patient. The report calls the 23-patient cohort small, so the drafts are exemplars or templates, not statistically robust per-patient validation. [src: ibd_phage_targeting] See also [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]] and [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]].

### Inputs and target carriage

NB15 draws on each patient's NB02 ecotype (E0/E1/E3/mixed), demographics (Montreal, calprotectin, medication), Kuehl_WGS Kaiju Tier-A pathobiont presence (≥0.001 relative abundance), NB05 Tier-A score, Pillar-3 mechanism profile and Pillar-4 phage availability. The drafts carry components and caveats for each patient. [src: ibd_phage_targeting]

Carriage of the target species is near-universal for some species and low for [[entities/escherichia-coli]]:

| Target | Patients | Prescribing rate |
|---|---|---|
| M. gnavus | 21 | 91 % [src: ibd_phage_targeting] |
| H. hathewayi | 19 | 83 % [src: ibd_phage_targeting] |
| E. bolteae | 19 | 83 % [src: ibd_phage_targeting] |
| F. plautii | 18 | 78 % [src: ibd_phage_targeting] |
| E. lenta | 16 | 70 % [src: ibd_phage_targeting] |
| E. coli | 8 | 35 % [src: ibd_phage_targeting] |

The report concludes that the NB13 5-phage AIEC (adherent-invasive E. coli) cocktail applies directly to about 35 % of the cohort. It also concludes that near-universal H. hathewayi and M. gnavus carriage makes their phage gap (NB12) the dominant unmet need. [src: ibd_phage_targeting]

### Results by ecotype

Concrete phage drafts depend strongly on ecotype. E0 patients get none, because their priority targets, H. hathewayi and M. gnavus, are phage gaps or temperate-only. All E1 patients get concrete cocktails. [src: ibd_phage_targeting]

| Ecotype | Patients | Mean targets | With cocktails | With concrete phage |
|---|---|---|---|---|
| E0 | 7 | 1.71 | 7 | 0 [src: ibd_phage_targeting] |
| E1 | 9 | 4.89 | 9 | 9 [src: ibd_phage_targeting] |
| E3 | 6 | 2.33 | 5 | 4 [src: ibd_phage_targeting] |
| Mixed (patient 6967) | 1 | 3.0 | 1 | 1 [src: ibd_phage_targeting] |
| Total | 23 | 4.39 | 22 | 14 [src: ibd_phage_targeting] |

The E1 concrete cocktails comprise PMBT24, PMBT5 and the AIEC 5-phage cocktail if E. coli is present. [src: ibd_phage_targeting]

### Patient stratification

NB15 sorts patients into four cocktail-design categories: Active+many-targets, Active+few-targets, Quiescent and Mixed-ecotype. [src: ibd_phage_targeting]
- Active with multiple targets: patients 3701 (calprotectin 8000), 1835 (3340), 5843 (2150) and 6434 (251, with 6 targets). They receive the highest-priority full hybrid cocktail, with alternatives for gap species. [src: ibd_phage_targeting]
- Active with few targets: E0 patients with limited pathobiont burden get a limited cocktail, and deprioritization is considered. [src: ibd_phage_targeting]
- Quiescent: patients 1112 (41), 2708 (3), 1492 (9) and 1460 (7). The cocktail is reserved for flares, with calprotectin monitored. [src: ibd_phage_targeting]

Recommendations by subgroup:
- E1, active calprotectin, E. coli present (~3 patients): full Tier-1, meaning the NB13 5-phage E. coli cocktail, PMBT24, PMBT5 and alternatives for F. plautii, H. hathewayi and M. gnavus. [src: ibd_phage_targeting]
- E1, active calprotectin, no E. coli (~5): Tier-2, meaning PMBT24, PMBT5 and alternatives. [src: ibd_phage_targeting]
- E1, quiescent (1-2): reserve the cocktail for flares and monitor calprotectin. [src: ibd_phage_targeting]
- E0 (7): limited cocktail, and deprioritization is considered, because priority targets are phage gaps or temperate-only. [src: ibd_phage_targeting]
- E3 with E. coli (~3): NB13 5-phage E. coli cocktail, PMBT5 and alternatives. [src: ibd_phage_targeting]
- E3 without E. coli (~3): limited cocktail targeting E. lenta and H. hathewayi only. [src: ibd_phage_targeting]

### The E1 hybrid framework

NB15 proposes a three-strategy hybrid for E1, because a pure phage cocktail is not feasible. [src: ibd_phage_targeting]
- Direct phage: E. coli if present (NB13 5-phage), E. bolteae (PMBT24) and E. lenta (PMBT5). [src: ibd_phage_targeting]
- Alternative: GAG-degrading enzyme inhibitors for H. hathewayi, and bile-acid-binding co-therapy or deprioritization for F. plautii. [src: ibd_phage_targeting]
- Limited: M. gnavus phages are temperate-only, so the draft proposes lytic-locked engineering or a biochemical glucorhamnan-synthesis target. [src: ibd_phage_targeting]

[[entities/flavonifractor-plautii]] bile-acid coupling cost is the dominant E1 design constraint. All 9 E1 patients carry it, and it is present in 78 % of patients (18/23). The report gives it the highest bile-acid coupling cost, as an active 7α-dehydroxylator. Phage targeting is said to shift the bile-acid pool toward inflammatory primary tauro-conjugated forms. The alternative is to deprioritize F. plautii and co-administer UDCA or a bile-acid-binding agent. F. plautii is also a Pillar-4 phage gap, absent from ref_phage_biology, which makes it a "leave alone" target. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]].

Because three species lack phages and need non-phage strategies, the report ranks INPHARED and IMG/VR queries for new gut-anaerobe phages as the top Pillar-4 follow-up before clinical translation. [src: ibd_phage_targeting]

### Caveats

- The cohort is small, so the drafts are templates, not validated per-patient results. [src: ibd_phage_targeting]
- Kuehl_WGS presence calls come from Kaiju, not MetaPhlAn3, so they are less confident than the CMD analyses. [src: ibd_phage_targeting]
- No per-patient bile-acid measurements exist, so bile-acid cost is assigned at ecotype level. [src: ibd_phage_targeting]
- The 8 E. coli-positive patients have no patient-specific AIEC strain-resolution diagnostic. Recommendations assume AIEC subset prevalence from Dogan 2014. [src: ibd_phage_targeting]
- F. plautii deprioritization is precautionary and rests on mechanism. Clinical validation needs per-patient bile-acid panels. [src: ibd_phage_targeting]

## Longitudinal ecotype drift and state-dependent dosing rules

In the UC Davis Crohn's disease (CD) cohort, patient 6967 shows ecotype drift from E1 to E3 across 2 visits. This patient is the only multi-timepoint UC Davis CD patient with biological-replicate samples. The report also states five state-dependent dosing rules. [src: ibd_phage_targeting]

### Longitudinal drift in patient 6967

Patient 6967 is the only multi-timepoint UC Davis CD patient with biological-replicate samples. The patient shows E1→E3 ecotype drift across 2 visits. The dominant signature is a 14× expansion of Mediterraneibacter gnavus, from 0.53 to 7.45 reads. Other taxa also expand, and the report reads this as general dysbiosis worsening, with M. gnavus still dominant by fold-change: [src: ibd_phage_targeting]

| Taxon | Fold expansion |
|---|---|
| Eggerthella lenta | 3.1× [src: ibd_phage_targeting] |
| Flavonifractor plautii | 1.9× [src: ibd_phage_targeting] |
| Enterocloster bolteae | 2.1× [src: ibd_phage_targeting] |
| Hungatella hathewayi | 1.3× [src: ibd_phage_targeting] |

Patient 1112 has 2 resequencing replicates of the same biological sample, not biological replicates. Their Spearman ρ is 1.000 (p < 0.001) on 6 Tier-A targets. The report treats this as validation of Kaiju reliability for the longitudinal contrast. [src: ibd_phage_targeting]

### Cocktail change between visits

At visit-1 E1, all 5 priority targets are present. At visit-2 E3, 3 priority targets are present. Escherichia coli is absent, and the report describes patient 6967 as not an adherent-invasive E. coli (AIEC) carrier. The cocktail Jaccard between the two visits is 0.60. The report reads this as moderate overlap: drift implies non-trivial cocktail redesign, but not a complete rewrite. The earlier NB15 profile recommended state-dependent dosing for this mixed-ecotype patient and called it the central per-patient stability test for Pillar 5. [src: ibd_phage_targeting]

### State-dependent dosing rules (NB16)

NB16 states five state-dependent dosing rules. [src: ibd_phage_targeting]

- Re-test ecotype every 3-6 months for active CD patients on phage cocktail therapy. [src: ibd_phage_targeting]
- Include F. plautii only for E1. [src: ibd_phage_targeting]
- Include E. coli only for E3, subject to AIEC strain detection. [src: ibd_phage_targeting]
- Use M. gnavus, H. hathewayi and E. lenta as a universal Tier-1 trio that spans both ecotypes. It is the cocktail backbone for any active-disease CD patient. [src: ibd_phage_targeting]
- Use M. gnavus qPCR as a proposed, cheap proxy for ecotype state. Under this proposed monitoring strategy, a 5-fold change might trigger a full ecotype re-test, which could reduce routine metagenomics. This is a hypothesis, not a validated trigger. [src: ibd_phage_targeting]

See also [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]], [[entities/mediterraneibacter-gnavus]] and [[entities/flavonifractor-plautii]].

## Hybrid phage cocktail design and phage-gap targets per ecotype

The report's Pillar 5 closes with 4 per-patient design principles as its clinical-translation deliverable. In the UC Davis cohort, a pure phage cocktail cannot cover the E1 pathobiont module, so the report recommends a hybrid of phages and non-phage alternatives. [src: ibd_phage_targeting] The per-ecotype patient counts and dosing rules in the table below are preliminary interim estimates (from NB15), not the final prescribing breakdown; the report's closing NB17 synthesis gives a final distribution and also places quiescent or unmeasured-calprotectin patients on reserve. See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]] and [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

### Why the cocktail must be hybrid

All 9 E1 patients carry the full 5-species Tier-A pathobiont module. The five module members are H. hathewayi, M. gnavus, E. bolteae, E. lenta and F. plautii. Only two of them, Enterocloster bolteae and Eggerthella lenta, have direct lytic phage options; Escherichia coli is an additional option when present. M. gnavus has temperate phages only, and Hungatella hathewayi and Flavonifractor plautii are phage-gap species. The report therefore says the cocktail must combine phages with non-phage alternatives. [src: ibd_phage_targeting]

### Phage-gap targets

**[[entities/flavonifractor-plautii]]: leave alone.** Despite its NB05 score of 3.3, the report recommends leaving F. plautii alone. It is present in 78 % of UC Davis patients. It has the highest bile-acid coupling cost, as an active 7α-dehydroxylator. It is also a phage gap, absent from ref_phage_biology. The report calls this a triple penalty. It advises avoiding F. plautii and using UDCA or cholestyramine co-therapy to maintain the secondary bile-acid pool that its depletion would erode. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]].

**E. coli covers a minority.** Only 8 of 23 UC Davis patients carry detectable [[entities/escherichia-coli]] (35 %). The report contrasts this with the literature framing of adherent-invasive E. coli (AIEC) as the prototypical Crohn's disease (CD) pathobiont. The NB13 5-phage AIEC cocktail (DIJ07_P2, LF73_P1, AL505_Ev3, 55989_P2, LF110_P2) is potentially applicable to these E. coli-positive patients (35 %). This depends on patient-specific AIEC strain-resolution diagnostics, which the report lacks, and its coverage was measured on PhageFoundry strains, not UC Davis isolates. [src: ibd_phage_targeting]

**Unmet need.** H. hathewayi (universal 83 %) is a phage gap, and [[entities/mediterraneibacter-gnavus]] (universal 91 %) lacks a direct lytic option despite known temperate phages. The report identifies both as the unmet need. It ranks INPHARED and IMG/VR queries for their lytic phages above further refinement of the E. coli cocktail as a clinical-translation priority. [src: ibd_phage_targeting]

### Per-ecotype recommendations (preliminary NB15 estimates)

| Group | Patients | Recommendation |
|---|---|---|
| E1, active calprotectin, E. coli present | ~3 | Full Tier-1 cocktail: NB13 5-phage E. coli + PMBT24 + PMBT5 + alternatives for F. plautii, H. hathewayi and M. gnavus [src: ibd_phage_targeting] |
| E1, active calprotectin, no E. coli | ~5 | Tier-2 hybrid: PMBT24 + PMBT5 + alternatives, with co-administered UDCA/BA-binding for F. plautii [src: ibd_phage_targeting] |
| E1, quiescent | 1-2 | Reserve the cocktail for flares; monitor calprotectin and ecotype state [src: ibd_phage_targeting] |
| E0, any | 7 | Limited cocktail, since priority targets are phage-gap or temperate; consider non-cocktail strategies [src: ibd_phage_targeting] |
| E3, E. coli present | ~3 | NB13 5-phage E. coli + PMBT5 + alternatives [src: ibd_phage_targeting] |
| E3, no E. coli | ~3 | Limited cocktail, E. lenta and H. hathewayi only [src: ibd_phage_targeting] |
| Mixed ecotype (patient 6967) | 1 | State-dependent dosing with per-visit cocktail rebalancing, per Principle 4 [src: ibd_phage_targeting] |

## Patient 6967 ecotype drift, Kaiju reliability and state-dependent dosing workflow

In the report's longitudinal test, UC Davis Crohn's disease (CD) patient 6967 shifted from ecotype E1 to E3 between two visits, with a 14.0× expansion of Mediterraneibacter gnavus as the dominant signature. The report builds a state-dependent dosing workflow from this one trajectory and states that the rule is theoretical and clinically unvalidated. A technical-replicate check on patient 1112 supports Kaiju reliability for the actionable Tier-A pathobionts. [src: ibd_phage_targeting]

### Patient 6967 ecotype drift

Patient 6967 is the only multi-timepoint UC Davis CD patient with documented E1↔E3 ecotype drift across 2 visits. Visit 1 was called E1 (confidence 0.64) and visit 2 E3 (confidence 0.41). The report describes E3 as severe-Bacteroides-expanded with M. gnavus as a dominant expansion axis, and E1 as Bact2-transitional with milder pathobiont burden. [src: ibd_phage_targeting]

| Species | Visit 1 | Visit 2 | Fold change | Claim |
|---|---:|---:|---:|---|
| H. hathewayi | 0.27 | 0.36 | 1.3× | [src: ibd_phage_targeting] |
| M. gnavus | 0.53 | 7.45 | 14.0× | [src: ibd_phage_targeting] |
| E. coli | 0.00 | 0.00 | — | [src: ibd_phage_targeting] |
| E. lenta | 0.40 | 1.24 | 3.1× | [src: ibd_phage_targeting] |
| F. plautii | 0.84 | 1.62 | 1.9× | [src: ibd_phage_targeting] |
| E. bolteae | 0.25 | 0.54 | 2.1× | [src: ibd_phage_targeting] |

The report names the M. gnavus expansion the dominant signature of the transition. It reads the other expansions (1.3–3.1×) as general dysbiosis worsening. Because E. coli stayed absent, it concludes patient 6967 is not an AIEC (adherent-invasive Escherichia coli) carrier. [src: ibd_phage_targeting]

The visit 1 (E1) cocktail has all 5 E1_CD module 0 priority targets: H. hathewayi, M. gnavus, E. bolteae, E. lenta and F. plautii. Visit 2 (E3) has 4 E3_CD module 1 priority targets, 3 present because E. coli is absent, giving E. lenta, H. hathewayi and M. gnavus. The shared three are the universal Tier-1 trio. E. bolteae and F. plautii are visit-1-only, E1-specific targets. The cocktail Jaccard is 0.60, which the report calls moderate overlap implying non-trivial redesign, not a complete rewrite. [src: ibd_phage_targeting]

### Kaiju reliability

Patient 1112 supplies 2 resequencing replicates of one biological sample for Kaiju validation. [src: ibd_phage_targeting]

| Species | Reads_1112-1 | Reads_1112_reseq-1 | Difference | Claim |
|---|---:|---:|---:|---|
| H. hathewayi | 0.445 | 0.436 | 2 % | [src: ibd_phage_targeting] |
| M. gnavus | 7.916 | 7.792 | 1.6 % | [src: ibd_phage_targeting] |
| E. coli | 0.000 | 0.000 | — | [src: ibd_phage_targeting] |
| E. lenta | 0.712 | 0.642 | 10 % | [src: ibd_phage_targeting] |
| F. plautii | 2.019 | 1.994 | 1.2 % | [src: ibd_phage_targeting] |
| E. bolteae | 0.864 | 0.862 | 0.2 % | [src: ibd_phage_targeting] |

Rank concordance across the 6 Tier-A pathobionts was perfect, Spearman ρ = 1.000 (p < 0.001). The report concludes that Kaiju calls are highly reliable for actionable Tier-A pathobionts in UC Davis samples. [src: ibd_phage_targeting]

### State-dependent dosing rules

- **Universal backbone:** M. gnavus, H. hathewayi and E. lenta span both E1 and E3, need no re-evaluation on an ecotype shift, and form the backbone for any active-disease CD patient. [src: ibd_phage_targeting]
- **F. plautii is E1-specific:** drop it on E1→E3. NB07c assigns it to E1_CD module 0, not E3_CD module 1, and dropping it also reduces the bile-acid coupling-cost concern (NB09c). [src: ibd_phage_targeting]
- **E. coli is E3-specific:** drop it on E3→E1, subject to AIEC strain detection. It is in the E3_CD module 1 priority list, not E1_CD. [src: ibd_phage_targeting]

The report recommends re-testing ecotype every 3-6 months for active CD patients on phage cocktail therapy, because patient 6967 shows ecotype is dynamic. It hypothesizes that M. gnavus qPCR could be a cheap proxy for ecotype shift, avoiding full metagenomics at every visit, with a 5-fold change possibly triggering full re-evaluation. [src: ibd_phage_targeting]

### Proposed clinical workflow

The workflow starts with stool metagenomics for ecotype assignment. [src: ibd_phage_targeting] Initial recommendations:
- **E0:** limited cocktail, flare reserve. [src: ibd_phage_targeting]
- **E1:** full hybrid 3-strategy cocktail: NB13 5-phage E. coli cocktail if AIEC-positive, PMBT24, PMBT5, and alternatives for H. hathewayi and F. plautii. [src: ibd_phage_targeting]
- **E3:** focused cocktail with E. coli targeting if present, PMBT5 and alternatives. [src: ibd_phage_targeting]

Follow-up every 3-6 months uses calprotectin for disease activity and M. gnavus qPCR as a cheap ecotype-state indicator. Repeat testing then leads to [src: ibd_phage_targeting]:
- **E1 → E3:** drop F. plautii; consider adding an E. coli cocktail.
- **E3 → E1:** add an F. plautii alternative; reassess E. coli targeting.
- **Stable ecotype:** continue the current cocktail.

### Caveats

- Patient 6967 is the only multi-timepoint patient with biological replicate samples in the UC Davis cohort, so drift conclusions rest on an n=1 trajectory. [src: ibd_phage_targeting]
- Confidences of 0.64 and 0.41 are moderate, so the shift could partly reflect classifier uncertainty. The report says the 14× M. gnavus and 3× E. lenta expansions are quantitative observations independent of the ecotype label. [src: ibd_phage_targeting]
- No timing information exists between the 2 visits, so drift duration is unknown, limiting timing recommendations. [src: ibd_phage_targeting]
- The dosing rule is theoretical and not yet validated in clinical practice. [src: ibd_phage_targeting]
- Whether the 0.60 Jaccard and 3-of-5 overlap require clinically meaningful redesign depends on patient response heterogeneity, outside project scope. [src: ibd_phage_targeting]

## Ecotype structure, cross-study stability and external replication

The report builds K = 4 ecotypes from samples in the CMD data (the report's per-sample tables are labelled CMD), then tests them across studies, across feature types and in an outside cohort. Its answers are mixed. Leave-one-substudy-out testing labels the ecotypes study-dependent, a pathway-feature refit recovers them only partly, and the HMP2 external projection passes its replication test. [src: ibd_phage_targeting] The sample counts and statistics below come from the report's generated-data files and notebooks.

### Ecotype assignment and projection

The K = 4 consensus ecotype assignment file has 8,489 rows, one per CMD sample. It carries LDA and GMM calls plus a flag for whether the two methods agree. The K = 4 refit used cross-method ARI (adjusted Rand index) and parsimony. An earlier scan covered K = 2..8 on CMD MetaPhlAn3. The report preserves the legacy K = 8 fit figures as supporting files for methodology audit. [src: ibd_phage_targeting]

UC Davis Kuehl samples were projected onto K = 4, with LDA as the primary call and GMM as advisory. The projection file has 26 rows, and the per-patient summary merges ecotype calls with clinical covariates in 23 rows. A classifier-only prediction file with 23 rows is used for agreement testing. The H1c classifier, in minimal and extended forms, comes with a UC Davis translation test. [src: ibd_phage_targeting]

### Cross-study stability: study-dependent

Leave-one-substudy-out (LOSO) testing across the top 8 cMD substudies found cross-study ecotype instability, with a mean LOSO ARI of 0.113. The formal verdict calls the ecotypes "study-dependent". The per-substudy ARI and agreement table has 8 rows. [src: ibd_phage_targeting]

### Pathway-feature refit: partial recovery

A K=4 LDA refit on HUMAnN3 pathway features in 3,145 CMD_IBD samples recovered the ecotypes only partly, with ARI 0.113 and E1 65 % agreement. The formal verdict is PARTIAL. The assignment file puts the pathway-ecotype label next to the taxon-ecotype label for each of the 3,145 samples. [src: ibd_phage_targeting]

### External replication in HMP2

HMP_2019_ibdmdb data were pulled with `pull_hmp2_metaphlan3.R` against curatedMetagenomicData v3.18. The 1,627 samples were projected onto the K=4 LDA, and E1 Tier-A taxa showed 88.2 % sign-concordance. The formal external replication verdict is PASS. [src: ibd_phage_targeting] The supporting files give:

- per-sample ecotype with maximum posterior for 1,627 samples [src: ibd_phage_targeting];
- per-subject ecotype mode with disease subtype for 130 subjects [src: ibd_phage_targeting];
- within-E1 CD-vs-nonIBD CLR-Δ per species, 335 rows [src: ibd_phage_targeting];
- NB04e E1 Tier-A taxa cross-referenced with the HMP2 E1 CD-vs-nonIBD results, 51 rows. [src: ibd_phage_targeting]

## Tier-A pathobiont target identification, rigor repair and scoring

This section covers how the report identified Tier-A pathobiont targets, repaired the analytical rigor of its first pass, and scored the candidates. The final NB05 scoring of 71 rigor-controlled candidates yields 6 actionable targets, and NB06 finds that 4–5 of the 6 form a single pathobiont module per subnet. The evidence here is a list of generated tables and notebook descriptions. Several earlier outputs were superseded or retracted and are kept only for audit. [src: ibd_phage_targeting]

### Rigor repair: what was retracted and what replaced it

The report's original within-ecotype Crohn's disease (CD) vs healthy-control (HC) analysis, NB04, was superseded and kept for audit. In the report's retraction box, claims 1 and 3 were retracted. Claim 2's statistic was replaced, and claim 2 survives with a permutation null. [src: ibd_phage_targeting] The original within-ecotype Tier-A table (33 rows) is marked retracted. The full within-ecotype CLR Mann-Whitney differential-abundance tables are marked superseded: 248 rows for E1 and 201 rows for E3, both at FDR < 0.1. The report replaced the retracted Tier-A table and the two superseded tables with the rigor-controlled Tier-A, a per-ecotype meta-analysis across eligible substudies (670 rows). It also replaced NB04 itself with NB04e, which supplies within-ecotype × within-substudy cell counts and differential abundance. [src: ibd_phage_targeting]

The per-species protective battery verdict table (15 rows) is superseded and kept for audit. It gave verdicts across pooled raw, pooled CLR, E1 CLR and E3 CLR. A separate NB04b repair-stage table holds bootstrap confidence intervals for the 14-species battery across pooled, E1 and E3 (45 rows), which carry a TOST (equivalence test) verdict. The report notes that bootstrap-based within-ecotype analyses keep feature-leakage bias, so this table is not the independent corrective evidence. That evidence is the within-substudy contrast. [src: ibd_phage_targeting] A separate table holds the Raw-MW vs CLR-MW calls for the protective-species battery (14 rows). [src: ibd_phage_targeting]

### Stages of the repair

- NB00 audited the data. It profiled the mart, reconciled the dictionary, and ran a compositional differential-abundance proof of concept on the protective-species battery. [src: ibd_phage_targeting]
- NB04b added bootstrap CIs, TOST equivalence verdicts, held-out-species leakage sensitivity, a leave-one-species-out refit, a Jaccard permutation null for H2b, and ecotype bootstrap stability. [src: ibd_phage_targeting] Its outputs include leave-one-out refit verdicts (26 rows) [src: ibd_phage_targeting], held-out sensitivity Jaccards that bound leakage (10 rows) [src: ibd_phage_targeting], and a bootstrap-refined Tier-A (33 rows, marked intermediate). [src: ibd_phage_targeting]
- NB04c resolved substudies properly and ran a confound-free CD-vs-nonIBD meta-analysis within IBD substudies. It also implemented LinDA (a bias-corrected differential-abundance method) in pure Python, documented that mixed-effects modelling is unidentifiable, and refined Tier-A using three lines of evidence. [src: ibd_phage_targeting] The within-substudy tables hold per species × substudy bootstrap CIs (152 rows) [src: ibd_phage_targeting] and a cohort-level inverse-variance-weighted meta-analysis across 4 IBD substudies (38 rows). [src: ibd_phage_targeting] LinDA results cover 1,005 rows across pooled, E1 and E3. [src: ibd_phage_targeting] The refined Tier-A table (bootstrap, LinDA and within-substudy evidence) has 33 rows. [src: ibd_phage_targeting]
- The pooled CD-vs-HC linear mixed-effects output is empty (0 rows). The report states this is because that model is structurally unidentifiable. [src: ibd_phage_targeting]
- NB04d formalized a stopping rule for NB05 with 4 criteria, a per-ecotype verdict and an input candidate set. [src: ibd_phage_targeting]
- NB04e checked whether the within-ecotype × within-substudy design (Option A) was viable. It produced per-cell differential abundance (1,005 rows) and a viability verdict. [src: ibd_phage_targeting] A pooled CLR table (321 rows) is kept for reference. [src: ibd_phage_targeting]

### Scoring and actionable targets

NB05 scored the Tier-A candidates on components A3–A6. The scored table (71 rows) includes the breakdowns, a total score and an actionable flag, and is the authoritative NB05 output. Six of the 71 are actionable for Pillar 4/5: *H. hathewayi*, *M. gnavus*, *E. coli*, *E. lenta*, *F. plautii* and *E. bolteae*. NB05 was run through `run_nb05.py`, which bypasses nbconvert because of an environment numpy.bool issue. [src: ibd_phage_targeting] See also [[entities/mediterraneibacter-gnavus]], [[entities/escherichia-coli]], [[entities/eggerthella-lenta]] and [[entities/flavonifractor-plautii]].

### Co-occurrence networks

NB06 tested H2d with CLR transformation, Spearman correlations and Louvain community detection. It ran on per-ecotype × CD/all subnets. Edges were kept at |rho| > 0.3 and FDR < 0.05. The outputs include a module summary of about 20 rows with actionable and tier-B content, top-3 hub species per module by degree (about 15 rows), and a verdict file with the H2d result. The finding is that 4–5 of the 6 actionable Tier-A species form a single pathobiont module per subnet: five in E1_all, E1_CD and E3_all, and four in E3_CD. The report states that multi-target cocktails are therefore appropriate. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

## Pathway, biosynthetic-cluster, strain-adaptation and serology evidence

The report tested pathway, biosynthetic-gene-cluster (BGC), strain-adaptation and serology hypotheses for inflammatory bowel disease (IBD) pathobionts. Its formal verdicts are SUPPORTED for H3a (b) in v1.8 and for H3b, PARTIALLY SUPPORTED for H3c, PARTIAL for H3a-new and PARTIAL for H3e. [src: ibd_phage_targeting]

### Pathway themes (H3a)

An earlier within-IBD-substudy pathway differential-abundance test (v1.7) passed clauses a and c but gave a FAIL-degenerate verdict for clause b. The report replaced this with the v1.8 retest, which stands. That retest used the ModelSEED MetaCyc class hierarchy, a 12-theme IBD overlay, Fisher per-theme enrichment and BH-FDR. It found iron/heme to be the dominant Crohn's disease (CD)-up theme (OR=8.1, FDR 7e-6), and the formal v1.8 H3a (b) verdict is SUPPORTED. The per-species enrichment supports 2 themes for H. hathewayi. [src: ibd_phage_targeting]

Stratified analysis per Tier-A core species used within-carrier CD-vs-nonIBD meta-analysis, with a single-substudy fallback. It found H. hathewayi biosynthesis up and sugar degradation down. E. coli pathways were CD-DOWN within carriers, which the report describes as adherent-invasive E. coli (AIEC) strain-level specialization. [src: ibd_phage_targeting] See [[entities/escherichia-coli]].

### Anchor–pathobiont coupling (H3a-new)

The H3a-new verdict is PARTIAL. The test used species-level Spearman coupling between CD-specific module-anchor commensals and pathobionts, plus an iron-pathway triple correlation. A. caccae × pathobiont coupling was clean in E1_CD, and E. coli dominated iron-pathway co-variation. The analysis covered 27 anchor–pathobiont pairs and 405 triples (27 pairs × 15 v1.8 iron pathways). [src: ibd_phage_targeting]

### Biosynthetic gene clusters (H3c)

The H3c genomic mechanism layer combined a pooled BGC theme enrichment (Tier-A core BGCs, 286, against background BGCs, 9,774), CB-ORF CD-up enrichment and an ebf/ecf cohort meta-analysis. The formal verdict is PARTIALLY SUPPORTED. [src: ibd_phage_targeting]

- Iron-siderophore enrichment was OR=44, driven by E. coli only. [src: ibd_phage_targeting]
- Genotoxin enrichment was OR=234. [src: ibd_phage_targeting]
- Per-species iron + genotoxin MIBiG counts were 54+25 for E. coli and 0+0 for the other Tier-A core species. [src: ibd_phage_targeting]
- The ebf/ecf meta-analysis used Stouffer's z over 4 cohorts, with p=1.1e-31 for ebf and p=5.1e-33 for ecf. [src: ibd_phage_targeting]
- The CB-ORF CD-up rate was compared with a catalog background of 2.5 % at FDR<0.10. [src: ibd_phage_targeting]

### Strain adaptation (H3b)

The Kumbhari-based test covered 23,579 genes at FDR<0.10 across 59 species. It included a housekeeping-versus-adaptation falsifiability test. The verdict is SUPPORTED, with adaptation enrichment and housekeeping depletion. IBD-biased adaptation had OR=1.38 (p=2.4e-6), and housekeeping genes had OR=0.62 (p=6.4e-20). [src: ibd_phage_targeting]

F. plautii had 0 FDR-passing genes, so its deep-dive file is empty. The report treats this as an informative null. It reads the null as confirming a species-abundance-mediated CD association and as corroborating the NB07b within-carrier analysis. [src: ibd_phage_targeting] See [[entities/flavonifractor-plautii]].

Cross-species outputs list IBD-biased KEGG KOs and gene symbols sorted by n_species. [src: ibd_phage_targeting]

### Serology (H3e)

The test used HMP2 serology against Tier-A pathobionts, with site-adjusted partial Pearson correlations. It comprised 48 assay × species tests across 67 subjects × 3 sites. The cohort sanity check passed on canonical IBD-serology patterns. The verdict is PARTIAL. The top pair, ANCA × M. gnavus, was +0.31 (FDR 0.40), and no pair met the strict |r|>0.40 and FDR<0.10 threshold. Single-site r reached +0.46 at Harvard, but cohort aggregation pulls toward null. The report states that the single-cohort caveat is structural. A site-stratified table covers the top 10 pairs across 3 sites. [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]].

### Provenance

The NB10a script was run under plan v1.7 H3b and v1.9 no-raw-reads. The NB07 v1.8 pathway-class table has 575 rows and serves as the audit trail for the v1.8 schema. [src: ibd_phage_targeting]

The BGC outputs also include a 6-row per-species repertoire table and a 4-row theme-enrichment table. The cohort-level enrichment table has 12 rows. [src: ibd_phage_targeting]

## Metabolomic signatures, cross-feeding and bile-acid coupling

The report's metabolomic analyses support a Crohn's disease (CD) metabolite signature, with polyamines, long-chain PUFAs, acyl-carnitines and urobilin as the main themes. They do not support cross-feeding between commensals and pathobionts, and they identify a bile-acid 7α-dehydroxylation network. The evidence comes from several notebooks (NB07d, NB09a–NB09d) with stated limits, including the loss of polyamine bridging across cohorts and cohort batch dominance in metabolite clustering. [src: ibd_phage_targeting]

### Within-cohort differential abundance (NB09a)
NB09a compared HMP2 subject-level metabolomics for CD against nonIBD (50 vs 26 subjects) and ran Fisher enrichment over 11 themes. It supports H3d-DA with 52 metabolites and 2 themes: polyamines (OR=14.6) and PUFAs (OR=7.9). Tauro-muricholate confirms an [[entities/flavonifractor-plautii|F. plautii]] 7α-dehydroxylation deficit. The theme enrichment table has 22 rows (11 themes × CD-up and CD-down). [src: ibd_phage_targeting]

### Cross-cohort replication (NB09b)
NB09b bridges HMP2 to FRANZOSA_2019 (220 participants: 88 CD, 76 UC, 56 Control). It matched named HMP2 metabolites to Franzosa peaks by m/z within ±0.005 Da, using the same method, which gave 118 testable matched pairs. The concordance table lists 122 matched pairs. The report states strong replication (≥75 % sign concordance) on 3 themes. [src: ibd_phage_targeting]

- Urobilin: 100 % concordance, CD-down, cliff delta −0.75. [src: ibd_phage_targeting]
- Acyl-carnitines: 80 % concordance, CD-up, cliff delta +0.53. [src: ibd_phage_targeting]
- Long-chain PUFAs: 75 % concordance, CD-up, cliff delta +0.27. [src: ibd_phage_targeting]

Two limits apply. The polyamine theme cannot be bridged by m/z because of a low-mass HILIC-pos gap. Secondary bile acids replicate at only 40 %, and the report says cohort-aggregate differential abundance is weaker than the paired sample-level evidence from NB09c. [src: ibd_phage_targeting]

### Cross-feeding not supported; bile-acid network identified
NB09c used 468 paired CSM* samples, 8 species and 583 metabolites to disambiguate the NB07c cross-feeding signal. It does not support cross-feeding. It found only 7 strict triangles (same sign, |ρ|>0.20, FDR<0.10), and lactate associations had opposite signs between A. caccae and pathobionts. [src: ibd_phage_targeting]

It does identify a bile-acid 7α-dehydroxylation network, but the species-level evidence differs by species and is not a uniform substrate-product signature. In the NB09c correlation table, [[entities/flavonifractor-plautii|F. plautii]] correlates negatively with cholate and positively with lithocholate. E. bolteae correlates positively with deoxycholate and lithocholate. [[entities/eggerthella-lenta|E. lenta]] shows only a partial pattern. The report's narrative summary states the full predicted signature (primary tauro-bile acids down, secondary bile acids up) for all three species; the correlation table does not bear that out. [src: ibd_phage_targeting] NB09c reframes the NB07c coupling as shared-environment co-occurrence. It introduces "bile-acid coupling cost" as the primary Pillar 4 annotation. See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]] and [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]]. The analysis builds on NB07c module-anchor × pathobiont coupling and NB09a annotations, without raw reads. [src: ibd_phage_targeting]

### Metabolite ecotypes are cohort-driven (NB09d)
H3d-clust is NOT SUPPORTED. NB09d pooled HMP2 and Franzosa (326 subjects × 111 m/z-bridge features) and ran PCA and K-means with K=4. Cross-cohort LOSO adjusted Rand index (ARI) was 0.000, far below the 0.113 taxonomic baseline from NB04f. Cluster structure follows cohort rather than diagnosis, and PC1 explains 79 % of variance and separates cohorts cleanly. The report concludes that m/z-bridge metabolomics needs explicit batch correction (ComBat/SVA/RUV) for cross-cohort clustering. Taxonomic features remain the primary ecotype basis. [src: ibd_phage_targeting] See [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

### Joint species–metabolite axis (NB07d)
The NB07d pilot is a MOFA+-style joint analysis of 106 paired CSM* subjects with 130 species and 582 metabolites. It uses per-modality PCA followed by CCA to derive 4 canonical pairs. It covers taxonomy and metabolomics only, because pathways were not in the mart under the no-raw-reads constraint. The report calls the pilot successful: CC1 canonical r=0.96, and the CD-vs-nonIBD cliff is +0.50 (p=4e-4). All 6 actionable Tier-A core species load positively on CC1. Metabolite loadings recapitulate urobilin CD-down, polyamines, PUFAs, ebf/ecf fatty-acid amides, cadaverine × [[entities/escherichia-coli|E. coli]] and bile-acid depletion on a single axis. The report describes this as independent rediscovery of the NB06 H2d pathobiont module structure as a principal direction in joint species-metabolite space. [src: ibd_phage_targeting]

### Outputs
The species–metabolite correlation table holds 8 species × 583 metabolites with paired Spearman ρ and per-species FDR (4,664 rows). The panel gives a curated 7-theme direction-of-association profile. [src: ibd_phage_targeting]

## Phage availability, cocktail design and per-patient clinical translation

The report's last pillars turn target prioritization into phage availability, an E. coli cocktail design, an in-vivo phageome check and per-patient cocktail drafts for 23 UC Davis Crohn's disease (CD) patients. Its stated results are concrete cocktail drafts for 14 of 23 patients, a 5-phage E. coli cocktail, and a state-dependent dosing framework; the longitudinal evidence comes from one patient with two visits. [src: ibd_phage_targeting]

### Phage availability and E. coli cocktail design

The phage-targetability notebook (NB12) combines 6 actionable Tier-A core targets with literature curation of phage biology. It sorts phage availability into four classes: clinical-trial, lytic-literature, temperate-only and GAP. It also cross-references therapeutic targets for alternative strategies. [src: ibd_phage_targeting]

NB13 designs an E. coli cocktail from [[entities/phagefoundry]] susceptibility data. The report gives the data as 96 phages × 188 strains and, separately, 17,672 susceptibility pairs (Gaborieau 2025). A greedy minimum-set-cover search yields a 5-phage cocktail of DIJ07_P2, LF73_P1, AL505_Ev3, 55989_P2 and LF110_P2. It covers 94.7 % of strains. [src: ibd_phage_targeting]

### In-vivo phageome check

NB14 examines HMP2 viromics: 3,039 rows, with 97 % ecotype-call coverage. Its differential-abundance output gives cliff δ and FDR (false discovery rate); the Spearman ρ values are separate correlations of E. coli with phage families. Gokushovirus WZ-2015a is lower in CD across ecotypes (E1 cliff=-0.358, FDR=5e-7, n_CD=231 vs n_HC=125). The report describes this as Microviridae depletion consistent with Norman 2015 and Clooney 2019. Endogenous correlations of E. coli with Podoviridae (+0.18) and with Myoviridae (+0.13) are reported as confirming in-vivo carriage. [src: ibd_phage_targeting]

### Per-patient cocktail drafts

NB15 builds drafts for 23 UC Davis CD patients from ecotype, Montreal classification, calprotectin, medication and Tier-A presence. It yields per-target prescribing rates and per-ecotype summaries for E0, E1, E3 and mixed. It sorts patients into 4 design categories: active+many, active+few, quiescent and mixed-ecotype. Concrete phage cocktails exist for 14 of 23 patients (61 %). [src: ibd_phage_targeting]

A pure phage cocktail is not feasible for E1, which needs a 3-strategy hybrid. The report names the bile-acid cost of F. plautii as the dominant E1 design constraint. [src: ibd_phage_targeting] See [[entities/flavonifractor-plautii]].

### Longitudinal case and dosing rules

Patient 6967 is the only multi-timepoint UC Davis CD patient with biological replicates. The patient drifts from E1 to E3 across 2 visits. M. gnavus expands 14× (0.53 → 7.45) as the dominant signature. [src: ibd_phage_targeting]

Between-visit cocktail Jaccard is 0.60. Three targets are shared: H. hathewayi, M. gnavus and E. lenta, the universal Tier-1 trio. Two are visit-1-only: E. bolteae and F. plautii. Technical replicates from patient 1112 show Tier-A Spearman ρ = 1.000, described as Kaiju reliability validation. [src: ibd_phage_targeting]

The report derives 5 state-dependent dosing rules: [src: ibd_phage_targeting]
- Re-test ecotype at 3-6 mo. [src: ibd_phage_targeting]
- F. plautii targeting is E1-specific. [src: ibd_phage_targeting]
- E. coli targeting is E3-specific. [src: ibd_phage_targeting]
- The universal Tier-1 trio is the cocktail backbone. [src: ibd_phage_targeting]
- M. gnavus qPCR is proposed as a cheap clinical proxy, and a 5-fold change is proposed as the trigger for full ecotype re-testing. These are proposals, not an established monitoring rule. [src: ibd_phage_targeting]

NB16 packages these into a clinical workflow of an initial visit, follow-up calprotectin/qPCR and an ecotype-shift decision tree. [src: ibd_phage_targeting]

### Synthesis

NB17 produces a 23-patient master table (design category, cocktail strategy, longitudinal status), a decision matrix of 6 Tier-A targets × 5 attributes mapped to a final priority class, and a 4-phase roadmap (Immediate / Near / Mid / Long term). Its final verdict closes all 5 pillars, with 31 notebooks and 24 Novel Contributions. The thesis describes CD as a single principal-direction phenomenon (NB07d CC1 r=0.96). Within it, 6 actionable Tier-A pathobionts and 2 cross-corroborated mechanisms, iron and bile-acid 7α-dehydroxylation, define a state-dependent hybrid-cocktail framework with drafts for 14 of 23 patients. [src: ibd_phage_targeting]

## Report authorship

The report on metagenome-prioritized phage cocktails for Crohn's disease and inflammatory bowel disease (IBD) lists Adam Arkin as an author. He is affiliated with U.C. Berkeley / Lawrence Berkeley National Laboratory, and his ORCID is 0000-0002-4999-2931. [src: ibd_phage_targeting]

## Data files, notebooks and scripts

The script run_nb17.py integrates NB02, NB05, NB06, NB09c, NB10a, NB12, NB15 and NB16 evidence under the plan v1.9 no-raw-reads constraint. It produces data/nb17_patient_master_table.tsv, which covers 23 patients with master attributes, design category, cocktail strategy and longitudinal status. It also produces data/nb17_target_decision_matrix.tsv, which covers 6 actionable targets with 5 attributes and a final priority class. The third output, data/nb17_final_verdict.json, holds per-pillar verdicts, a 24 NC index, the clinical-translation roadmap and the thesis statement. [src: ibd_phage_targeting]

Formal verdicts are stored as JSON, for example nb08a_h3c_verdict.json for H3c and nb09a_h3d_da_verdict.json, which records a SUPPORTED H3d-DA verdict. The nb08a_bgc_theme_enrichment.tsv table gives 4 themes with Fisher odds ratio (OR) and FDR, of which 3 are supported. The local CrohnsPhage star-schema mart (v10, schema v2.4) supplies the sample and participant metadata, taxonomy, severity markers and UC Davis demographics. [src: ibd_phage_targeting]

## Caveats and Open Work

- Pillar 2 replication differs by ecotype. E1 Tier-A replicates on HMP2: 45 / 51 candidates (88.2 %) are sign-concordant (both CD↑). [src: ibd_phage_targeting] E3 Tier-A stays provisional. Its 40 candidates come from HallAB_2017 only, and HMP2 places only 10 of 130 subjects in E3 (106 in E1), so HMP2 cannot supply a second-substudy E3 meta-analysis. [src: ibd_phage_targeting] The report therefore treats E3 Tier-A candidates as hypotheses for experimental validation rather than established targets, and the UC Davis cocktail drafts inherit this limitation for E3. [src: ibd_phage_targeting]
- The dosing rule comes from patient 6967 alone (n=1), is theoretical, and is not clinically validated. [src: ibd_phage_targeting]
- The 23-patient cohort supports exemplars or templates, not robust per-patient validation. [src: ibd_phage_targeting]
- The report's own proposals are multi-cohort prospective validation of the dosing rule and per-patient AIEC (adherent-invasive E. coli) strain-resolution diagnostics. [src: ibd_phage_targeting] It also proposes expanded longitudinal sampling. [src: ibd_phage_targeting]
- The HMP2 polyamine odds ratio (14.6) remains a single-cohort finding. [src: ibd_phage_targeting]
- The metabolite-clustering null applies only to raw clustering without batch correction. [src: ibd_phage_targeting]
- Remaining items are out-of-scope follow-ups needed for a clinical pilot. [src: ibd_phage_targeting]

## Slots Into

- [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]]: leave-one-substudy-out ARI 0.113 and metabolite-cluster ARI 0.000 show limited cross-cohort stability. [src: ibd_phage_targeting]
- [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]]: leakage Jaccard 0.230 and 0.064 led to retracting the original within-ecotype result. [src: ibd_phage_targeting]
- [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]]: iron-siderophore signature sits in E. coli alone among actionable species. [src: ibd_phage_targeting]
- [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]]: bile-acid coupling cost became the primary ecological annotation. [src: ibd_phage_targeting]
- [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]]: paired data did not support cross-feeding. [src: ibd_phage_targeting]
- [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]]: 71 candidates scored to 6 actionable targets. [src: ibd_phage_targeting]
- [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]]: H. hathewayi and F. plautii are phage gaps. [src: ibd_phage_targeting]
- [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]]: 14 of 23 concrete drafts, hybrid required for E1. [src: ibd_phage_targeting]
