---
type: "Dataset"
description: "Kaiju-classified shotgun metagenomes from 23 UC Davis Crohn's patients used for ecotype projection and per-patient cocktail drafting."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md"]
aliases: ["Kuehl_WGS", "UC Davis cohort"]
---
# UC Davis Kuehl_WGS Crohn's disease cohort

The UC Davis Kuehl_WGS cohort (also "Kuehl_WGS", "UC Davis cohort") is a set of Kaiju-classified shotgun metagenomes from 23 UC Davis Crohn's disease (CD) patients. The ibd_phage_targeting project used it to project ecotypes and to draft per-patient phage cocktails. The cohort is small, so the report treats the NB15 per-patient cocktail results as exemplars or templates, not validation. Kaiju was used instead of MetaPhlAn3, so Tier-A presence calls are less confident than in the CMD analyses. Projection method matters: linear discriminant analysis (LDA) on pseudo-counts is robust to this mismatch, while the Gaussian mixture model (GMM) is not. [src: ibd_phage_targeting]

## Key facts

- All 26 Kuehl_WGS samples, from 23 unique patients, were projected onto the K = 4 reference through the synonymy layer. [src: ibd_phage_targeting]
- 262 unique Kaiju-classified species were normalized to 97 canonical species in the training feature space. [src: ibd_phage_targeting]
- The cohort is 100 % inflammatory bowel disease (IBD), with is_ibd = 1 constant. [src: discoveries]
- The project lists three data tables for it. `data/ucdavis_kuehl_ecotype_projection.tsv` has 26 rows. `data/ucdavis_patient_ecotype_summary.tsv` has 23 rows. `data/ucdavis_clinical_ecotype_prediction.tsv` has 23 rows. [src: ibd_phage_targeting]

## Ecotype projection

Under the LDA projection, samples fall in E0, E1 and E3 in proportions the report calls biologically plausible. [src: discoveries] The split by sample is below.

| Ecotype | Samples | Share | Source |
|---|---|---|---|
| E0, diverse commensal | 7 | 27 % | [src: ibd_phage_targeting] |
| E1, Bacteroides2 transitional | 11 | 42 % | [src: ibd_phage_targeting] |
| E2, Prevotella copri enterotype | 0 | none | [src: ibd_phage_targeting] |
| E3, severe Bacteroides-expanded | 8 | 31 % | [src: ibd_phage_targeting] |

The distribution differs from uniform, with χ²(3) = 10.0 and p = 0.019. The report describes it as non-random and consistent with an active-disease Western cohort. It calls the cohort Western-looking, with no E2 patients and 73 % in E1 or E3. It regards H1b as directionally supported, because patients spread across several ecotypes. The report says this validates the stratified-targeting premise of the project. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

### Method robustness

LDA on pseudo-counts handles the projection mismatch: 54 % of Kuehl feature rows lie outside the training feature space, and treating them as not-detected works. [src: ibd_phage_targeting] GMM on centered log-ratio (CLR) plus principal component analysis (PCA) is fragile. Under the same sparsity it forced all 26 samples into one Gaussian, E3, at confidence > 0.97, which the report calls an artifact, not biology. [src: ibd_phage_targeting, discoveries] The report contrasts this with HMP2 projection, which avoids the Kaiju–MetaPhlAn3 fragility because HMP2 and the training data use the same MetaPhlAn3 pipeline. [src: ibd_phage_targeting]

Another approach also gave poor results. The ibd_phage_targeting classifier agreed with the metagenomic projection for only 41 % of patients. It predicted E1 for 19/22 patients, because its dominant learned rule was "IBD → E1 most of the time", the marginal mode among IBD training samples. [src: discoveries]

The report limits confidence in UC Davis ecotype calls because of the Kaiju versus MetaPhlAn3 mismatch. LDA is more trustworthy than GMM here. [src: ibd_phage_targeting] For cross-cohort context see [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

Ecotype-specific readings from the report:
- E0 (27 %) has minimal pathobiont burden and possibly needs no cocktail. [src: ibd_phage_targeting] If E0 patients need a cocktail, the Tier-A targets must come from cross-ecotype cohort-level evidence, the 5 engraftment-confirmed pathobionts, or ecotype-agnostic within-substudy CD-vs-nonIBD evidence. [src: ibd_phage_targeting]
- E1 (42 %) is the dominant CD ecotype. It is assigned Escherichia coli adherent-invasive E. coli (AIEC) plus Tier-2 Enterocloster bolteae/Eggerthella lenta targeting, with bile-acid monitoring. [src: ibd_phage_targeting]
- E3 (31 %) is severely Bacteroides-expanded, with prominent E. coli and M. gnavus. The report considers cocktail ecological-cost annotation more critical there because of the higher pathobiont burden. [src: ibd_phage_targeting]

## Tier-A pathobiont carriage

Presence is called at ≥0.001 relative abundance in Kaiju. [src: ibd_phage_targeting] Carriage by patient:

| Species | Patients | Share | Source |
|---|---|---|---|
| M. gnavus | 21 | 91 % | [src: ibd_phage_targeting] |
| H. hathewayi | 19 | 83 % | [src: ibd_phage_targeting] |
| E. bolteae | 19 | 83 % | [src: ibd_phage_targeting] |
| F. plautii | 18 | 78 % | [src: ibd_phage_targeting] |
| E. lenta | 16 | 70 % | [src: ibd_phage_targeting] |
| E. coli | 8 | 35 % | [src: ibd_phage_targeting] |

- All 9 E1 patients carry the full 5-species Tier-A module: H. hathewayi, F. plautii, E. bolteae, E. lenta and M. gnavus. [src: ibd_phage_targeting]
- F. plautii is present in 78 % of patients, including all 9 E1 patients. [src: ibd_phage_targeting] See [[entities/flavonifractor-plautii]].
- E. coli is present in only 35 % of patients, much lower carriage than expected for an AIEC-canonical species. [src: ibd_phage_targeting] See [[entities/escherichia-coli]] and [[entities/mediterraneibacter-gnavus]].

## Per-patient cocktail drafting (NB15)

NB15 builds per-patient profiles for the 23 patients and produces cocktail drafts with components and caveats. The profile uses ecotype, Montreal classification, calprotectin, medication and Kuehl_WGS Tier-A presence. The inputs also include the Tier-A score, the Pillar-3 mechanism profile and Pillar-4 phage availability. The framework adds bile-acid coupling cost annotations and medication harmonization. [src: ibd_phage_targeting]

- The summary reports 23 patients, a mean of 4.39 targets per patient, 22 patients with cocktails and 14 with concrete phage. [src: ibd_phage_targeting]
- Concrete phage cocktail drafts were produced for 14 of 23 patients (61 %). [src: ibd_phage_targeting]
- The operational strategy distribution is 12 reserve / 4 E1 hybrid / 4 E0 limited / 1 E1 full / 1 E3 / 1 state-dependent. The report says to revisit it in a larger CD cohort. [src: ibd_phage_targeting]
- Patient 1460 (calprotectin 7,280 μg/g) is assigned E1. [src: ibd_phage_targeting]

See also [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

## Longitudinal samples (NB16)

Patient 6967 is the only multi-timepoint patient with biological-replicate samples. NB16 uses this patient as its central stability test. [src: ibd_phage_targeting]

- Patient 6967 shows E1→E3 drift across 2 visits. [src: ibd_phage_targeting] M. gnavus expanded 14× (0.53 → 7.45). [src: ibd_phage_targeting] The report also lists E. lenta 3.1×, F. plautii 1.9×, E. bolteae 2.1× and H. hathewayi 1.3×. It says the M. gnavus fold-change dominates. [src: ibd_phage_targeting]
- Between visits, cocktail Jaccard was 0.60, with 3 shared targets and 2 visit-1-only targets. [src: ibd_phage_targeting]
- The report calls this its first direct observation of intra-patient ecosystem instability, relevant to dosing schedules (Pillar 5 H5d). [src: ibd_phage_targeting]
- Other longitudinal patients were stable. Patient 1112 is E3 at both timepoints, p1/p1reseq is E3 at both, and p2 is E1 at both. [src: ibd_phage_targeting]

Patient 1112 has 2 resequencing replicates of the same biological sample. NB16 uses them to validate Kaiju reliability. Tier-A rank concordance was perfect across 6 species, Spearman ρ = 1.000 (p < 0.001). Per-species differences ran from 0.2 % (E. bolteae) to 10 % (E. lenta). The report concludes that Kaiju calls for actionable Tier-A pathobionts in UC Davis samples are highly reliable. It also says this validates the technical-noise floor for the longitudinal contrast. [src: ibd_phage_targeting] This is a technical-replicate test on one patient, with 6 species.

## Caveats

- With 23 patients, NB15 results are exemplars or templates, not statistically robust per-patient validation. [src: ibd_phage_targeting] Generalizing the Pillar 5 drafts needs validation in external CD cohorts. [src: ibd_phage_targeting] The report says this needs multi-center validation. [src: ibd_phage_targeting]
- Kaiju was used instead of MetaPhlAn3, so Tier-A presence calls are less confident than in the CMD analyses. [src: ibd_phage_targeting]
- GMM projection of this cohort is an artifact of classifier-mismatch sparsity and should not be read as biology. [src: ibd_phage_targeting]
- The cohort has no per-patient AIEC strain-resolution diagnostic. The 8 / 23 Kaiju E. coli-positive patients carry detectable E. coli. The NB13 5-phage AIEC recommendation assumes AIEC-subset prevalence from Dogan 2014 / Dubinsky 2022. [src: ibd_phage_targeting]

See the [[summaries/ibd_phage_targeting__REPORT|project summary]] and [[summaries/discoveries]].
