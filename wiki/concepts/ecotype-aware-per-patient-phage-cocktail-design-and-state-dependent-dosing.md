---
type: "Concept"
description: "How target lists are turned into per-patient cocktail drafts for a small Crohn's cohort, including hybrid phage plus non-phage strategies, longitudinal ecotype drift and dosing rules; covers the limits of an n=1 trajectory and untested clinical thresholds."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md"]
---
# Ecotype-aware per-patient phage cocktail design and state-dependent dosing

This page covers how target lists become per-patient phage cocktail drafts for the small UC Davis Crohn's disease (CD) cohort. It also covers how the report handles ecotype drift and dosing rules. The evidence is a single cohort of 23 patients and one longitudinal patient (n=1), so the results are templates, not validated clinical rules. The one longitudinal patient shows ecotype drift (E1 → E3), which the report calls its first direct signal of intra-patient ecosystem instability. [src: ibd_phage_targeting] See [[summaries/ibd_phage_targeting__REPORT]] and [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]].

## Literature Context

The candidate papers establish AIEC (adherent-invasive E. coli) as the best-developed phage target in Crohn's disease (CD). Reviews describe AIEC adhesion to epithelial cells via FimH and CEACAM6, survival in macrophages, and links between AIEC and disease location, activity and postoperative recurrence [PMID 29141957](https://pubmed.ncbi.nlm.nih.gov/29141957/) [PMID 36405271](https://pubmed.ncbi.nlm.nih.gov/36405271/). They list phage therapy among several strategies, alongside antibiotics, anti-adhesive molecules and ecological restoration [PMID 42472818](https://pubmed.ncbi.nlm.nih.gov/42472818/). Broader reviews describe phage therapy in gastroenterology as having a favourable safety profile, with trials in CD described as ongoing [PMID 31696976](https://pubmed.ncbi.nlm.nih.gov/31696976/) [PMID 37770177](https://pubmed.ncbi.nlm.nih.gov/37770177/) [PMID 32947790](https://pubmed.ncbi.nlm.nih.gov/32947790/).

The primary studies are preclinical. A three-phage cocktail reduced LF82 AIEC in CEABAC10 transgenic mice and reduced DSS-induced colitis symptoms in conventional LF82-colonised mice. It also targeted LF82 in ileal biopsy homogenates from CD patients [PMID 28130329](https://pubmed.ncbi.nlm.nih.gov/28130329/). A seven-phage cocktail (EcoActive) was effective in vitro against 95% of 210 clinical AIEC strains and lysed none of 43 non-E. coli commensal strains. In mice, a single administration failed to alleviate inflammation, while dosing twice a day for 15 days protected against it [PMID 35997152](https://pubmed.ncbi.nlm.nih.gov/35997152/). Phage HER259 improved colitis in gnotobiotic and CD-microbiota models by switching off FimH through fimS promoter inversion. Colitis reactivated when treatment was withdrawn, and the phage enhanced the effect of subtherapeutic budesonide [PMID 42418560](https://pubmed.ncbi.nlm.nih.gov/42418560/). These findings are from animal and ex vivo work.

The corpus's E. coli component is consistent with this literature. Its NB13 5-phage E. coli cocktail for AIEC matches the multi-phage cocktail approach, and its hybrid strategy fits the reviews' framing of phage as one pillar among several [PMID 42472818](https://pubmed.ncbi.nlm.nih.gov/42472818/). The preclinical dose-dependence (single versus repeated dosing) and the reversion after withdrawal [PMID 35997152](https://pubmed.ncbi.nlm.nih.gov/35997152/) [PMID 42418560](https://pubmed.ncbi.nlm.nih.gov/42418560/) give indirect support to the idea of state-dependent, repeated dosing. They do not test the corpus's ecotype-drift rule, which rests on one patient (6967) and an untested 5-fold M. gnavus qPCR trigger.

Several corpus claims extend or sit outside the candidate papers. The papers frame AIEC as a prominent CD pathobiont. The corpus finds E. coli in only 8 of 23 patients (35%), so the E. coli cocktail applies to a minority. It also finds no patient-specific AIEC strain diagnostic, and the candidate papers do not address this. They contain nothing on the other parts of the hub: the H. hathewayi and F. plautii phage gaps, bile-acid-coupled design, M. gnavus, the calprotectin threshold of 250 μg/g, and ecotype-based per-patient drafts. These remain novel and exploratory, with no support or contradiction from the retrieved literature. The one adjunct finding, HER259 with budesonide [PMID 42418560](https://pubmed.ncbi.nlm.nih.gov/42418560/), suggests that combining phage with non-phage therapy is plausible, but it is a mouse result.

## From ecotypes to per-patient drafts

The NB01b consensus K=4 taxonomic ecotypes remain the primary basis for cocktail design. The report argues that a cocktail built from the pooled-cohort top-pathobiont list would mismatch the ~27 % of patients in E0, who may have near-healthy microbiomes. It adds that the list may be over-aggressive for the 42 % in E1, whose pathobiont burden differs from the severe E3 cluster. E1 is the dominant CD ecotype, and the report judges a full Tier-1 cocktail appropriate for it: E. coli AIEC (adherent-invasive Escherichia coli), Tier-2 E. bolteae and E. lenta, and bile-acid monitoring. The report presents 4 per-patient design principles as the clinical-translation deliverable. It describes the framework as multi-attribute rather than a single-axis Tier-A score. [src: ibd_phage_targeting]

Per-ecotype summary: E0 (n=7) has mean 1.71 targets and 0 patients with concrete phage. E1 (n=9) has mean 4.89 targets and 9 concrete cocktails. E3 (n=6) has mean 2.33 targets and 4 concrete phage drafts. Mixed patient 6967 has 3 targets. The report states that 14 of 23 patients receive concrete drafts. [src: ibd_phage_targeting]

Per-target prescribing rates are M. gnavus 91 %, H. hathewayi 83 %, E. bolteae 83 %, F. plautii 78 %, E. lenta 70 % and E. coli only 35 %. The report says the phage gap for near-universally carried H. hathewayi and M. gnavus is the dominant unmet need. It ranks external database queries (INPHARED and IMG/VR) for their lytic phages above further refinement of the E. coli cocktail. [src: ibd_phage_targeting]

## Hybrid strategies for E1

All 9 E1 patients carry the full 5-species Tier-A module. The report states that a pure phage cocktail is not feasible for any E1 patient. F. plautii bile-acid cost is the dominant E1 design constraint. The proposed hybrid has three parts [src: ibd_phage_targeting]:
- direct phage for E. coli, E. bolteae and E. lenta;
- alternatives for H. hathewayi (enzyme inhibitors) and F. plautii (bile-acid binding);
- limited engineering or biochemical approaches for M. gnavus.

For M. gnavus, the report proposes glucorhamnan-synthesis targets if lytic-locked engineering fails. F. plautii is also a phage-evidence gap, so the report treats it as a "leave alone" target for phage. The report considers F. plautii and main-pathobiont co-targeting ecologically coherent for E1 patients. It suggests that in E3 patients, where F. plautii is less linked, it may need a separate phage. See [[entities/flavonifractor-plautii]]. Direct phage targeting of E. coli AIEC requires strain-resolution diagnosis. The cohort has no such per-patient diagnostic. The 5-phage AIEC recommendation for the 8 of 23 Kaiju E. coli-positive patients assumes AIEC-subset prevalence from the literature. [src: ibd_phage_targeting] See [[entities/escherichia-coli]] and [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

Patient groups and recommendations:

| Group | Patients | Recommendation |
|---|---|---|
| E1 + active calprotectin + no E. coli | ~5 | Tier-2 hybrid with PMBT24, PMBT5, alternatives and UDCA (ursodeoxycholic acid)/BA-binding for F. plautii [src: ibd_phage_targeting] |
| E1 hybrid 3-strategy (no E. coli) | 4 | PMBT24 + PMBT5 + alternatives for H. hathewayi, F. plautii, M. gnavus + UDCA/BA-binding [src: ibd_phage_targeting] |
| E1 + quiescent | 1-2 | Reserve cocktail for flares; monitor calprotectin [src: ibd_phage_targeting] |
| E3 + no E. coli | ~3 | Limited cocktail, E. lenta + H. hathewayi only [src: ibd_phage_targeting] |
| E0 with few targets, active disease | — | Limited cocktail; consider deprioritizing [src: ibd_phage_targeting] |
| Patient 6967 | 1 | State-dependent dosing draft [src: ibd_phage_targeting] |

## Longitudinal drift in patient 6967

Patient 6967 is the only multi-timepoint patient with biological replicates, and the drift conclusions rest on this one trajectory. The patient moved from E1 (confidence 0.64) to E3 (confidence 0.41). M. gnavus rose 14.0×, from 0.53 to 7.45. Other Tier-A pathobionts rose 1.3–3.1×, which the report reads as general dysbiosis worsening [src: ibd_phage_targeting]:
- H. hathewayi: 0.27 to 0.36, a 1.3× change. [src: ibd_phage_targeting]
- E. bolteae: 0.25 to 0.54, a 2.1× change. [src: ibd_phage_targeting]
- E. lenta: 3.1×. [src: ibd_phage_targeting]

E. coli was absent at both visits, so the patient is not an AIEC carrier. Because the ecotype calls have only moderate confidence, the report notes the shift could partly reflect classifier uncertainty. It adds that the 14× M. gnavus and 3× E. lenta expansions are quantitative observations independent of the label. [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]] and [[entities/eggerthella-lenta]].

As a technical check, patient 1112's two resequencing replicates gave Tier-A Spearman ρ = 1.000. M. gnavus values were 7.916 and 7.792, a 1.6 % difference. E. coli was 0.000 in both. [src: ibd_phage_targeting]

The visit cocktails share H. hathewayi, M. gnavus and E. lenta, the "universal Tier-1 trio". E. bolteae and F. plautii appear only at visit 1. The cocktail Jaccard is 0.60, read as moderate overlap needing non-trivial redesign but not a complete rewrite. [src: ibd_phage_targeting]

## State-dependent dosing rules

The five rules are [src: ibd_phage_targeting]:
- re-test the ecotype at 3-6 months;
- F. plautii is E1-specific;
- E. coli is E3-specific;
- the Tier-1 trio is the cocktail backbone;
- M. gnavus qPCR serves as a cheap clinical proxy.

F. plautii should be deprioritized on an E1→E3 transition, because NB07c places it in E1_CD module 0. E. coli inclusion is E3-specific and is dropped on E3→E1, subject to AIEC strain detection. At the initial visit, an E1 patient gets the hybrid cocktail, with the NB13 5-phage E. coli cocktail only if AIEC-positive. Follow-up visits at 3-6 months use calprotectin for disease activity and M. gnavus qPCR as an ecotype-state indicator. A 5-fold M. gnavus change might trigger full ecotype re-evaluation. F. plautii was present in 18 patients (78 %). [src: ibd_phage_targeting]

## Limits

- The cohort is small, so drafts are exemplars rather than statistically robust per-patient validation. [src: ibd_phage_targeting]
- Whether a Jaccard of 0.60 means clinically meaningful redesign depends on patient response heterogeneity, which is outside the project's scope. [src: ibd_phage_targeting]
- Prospective validation of the dosing rules needs expanded longitudinal sampling. [src: ibd_phage_targeting]
- The qPCR proxy needs a prospective cohort with paired qPCR and metagenomics. [src: ibd_phage_targeting]
- Multi-patient longitudinal cohorts must test whether drift is common, whether 5× is the right threshold and whether Jaccard 0.60 generalizes. [src: ibd_phage_targeting]
- The E1-versus-E3 split for F. plautii co-targeting is a suggestion from the report, and the single drifting patient is the only longitudinal case. [src: ibd_phage_targeting]
- In the related cystic fibrosis formulation work, one untested antagonistic interaction could invalidate a design. Additive scoring stays provisional until the full interaction matrix is measured. [src: cf_formulation_design] See [[concepts/multi-criterion-design-of-protective-microbiome-formulations]].
- The atlas report treats the IBD and cystic fibrosis formulation projects as bridge patterns whose scaling is a coordination problem. [src: berdl_data_atlas]

## Open Directions

- Collect multi-patient longitudinal metagenomes to test whether E1→E3 drift is common and whether the Jaccard of 0.60 recurs.
- Test in E3 patients whether F. plautii co-occurs less with the main pathobionts and needs a separate phage.
- Run a prospective cohort with paired M. gnavus qPCR and metagenomics to calibrate the 5-fold threshold.
- Add AIEC strain-resolution diagnostics (pks-island, Yersiniabactin, Enterobactin genes) so E. coli phage inclusion can be assigned per patient.
- Query INPHARED and IMG/VR for H. hathewayi and M. gnavus lytic phages to close the main phage gap.
- Measure the full pairwise interaction matrix for formulation members to test the additive scoring.
