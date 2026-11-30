---
type: "Concept"
description: "What literature, experimental host-range and in-vivo viromic evidence exists for phages against Crohn's-disease-associated pathobionts, how a cocktail is designed from it for E. coli, and where coverage gaps remain; stops at per-patient assignment."
sources: ["summaries/ibd_phage_targeting__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Phage availability for gut pathobionts and the gut-anaerobe phage gap

Phage options for Crohn's disease (CD) pathobionts are rich for adherent-invasive Escherichia coli (AIEC) and thin for the dominant gut anaerobes. One project, ibd_phage_targeting (see [[summaries/ibd_phage_targeting__REPORT]]), combined literature curation, experimental host-range data and in-vivo viromics. It designed a 5-phage E. coli cocktail from [[entities/phagefoundry]] data and found the anaerobe gap confirmed in all three layers. The evidence comes from a single project. Its 95 % cocktail coverage figure concerns 188 PhageFoundry-tested strains, not patient isolates. [src: ibd_phage_targeting] A second project, snipe_defense_system (see [[summaries/snipe_defense_system__REPORT]]), adds phage-family host-range rates in an E. coli phage-host dataset, which bear on how broad a cocktail member can be. [src: snipe_defense_system]

## Literature layer: which targets have phages

The literature layer sorts actionable targets into four classes: clinical-trial-stage (E. coli, EcoActive), lytic-literature (E. lenta PMBT5, E. bolteae PMBT24), temperate-only (M. gnavus, 6 temperate phages) and gap (H. hathewayi, F. plautii). Galtier 2017 (PubMed identifier 28130329) showed that AIEC-specific phages targeting CEACAM6-bound E. coli can reduce AIEC-associated intestinal mucosal signal in CD models. [src: ibd_phage_targeting]

| Species | NB05 score | Phage evidence |
|---|---|---|
| H. hathewayi | 4.0 | No known phages, not in PhageFoundry, no detectable in-vivo phage correlation; external-database query priority [src: ibd_phage_targeting] |
| M. gnavus | 3.8 | Phage score 1; all 6 known phages temperate; lytic-locked engineering or a glucorhamnan-synthesis target proposed [src: ibd_phage_targeting] |
| E. lenta | 3.3 | Phage score 2; PMBT5 siphovirus characterized; Tier-2 [src: ibd_phage_targeting] |
| E. bolteae | 2.8 | Phage score 2; PMBT24 virulent, 99,962 bp Kielviridae phage, best-characterized lytic phage among gut-anaerobe Tier-A targets; Tier-2 [src: ibd_phage_targeting] |

E. bolteae is absent from PhageFoundry but shows a +0.12 Myoviridae correlation in vivo. F. plautii is also a gap target absent from ref_phage_biology; see [[entities/flavonifractor-plautii]]. The report states that only 3 of the 5 E1 module species have direct lytic phage options: E. lenta PMBT5, E. bolteae PMBT24 and E. coli AIEC if present. M. gnavus is near-universal in the UC Davis cohort but has only temperate options [src: ibd_phage_targeting]; see [[entities/mediterraneibacter-gnavus]].

The gap falls on the highest-priority targets. The two highest-NB05-scored species, H. hathewayi at 4.0 and M. gnavus at 3.8, have the weakest phage availability. Another passage names H. hathewayi 4.0 and F. plautii 3.3 as the two gap species and notes M. gnavus is temperate-only. [src: ibd_phage_targeting]

## Experimental host range: PhageFoundry and the E. coli cocktail

PhageFoundry holds 96 phages × 188 E. coli strains × 17,672 susceptibility pairs, which the report judges sufficient for a 5-phage AIEC cocktail at 95 % strain coverage. The susceptibility rate is 22 %. Of the phages, 65 / 94 (69 %) were isolated against B2/D phylogroup hosts, predominantly AIEC per Dogan 2014 and Dubinsky 2022. [src: ibd_phage_targeting]

A single phage covers much of the panel. DIJ07_P2 (Phapecoctavirus) alone lyses 63.8 % of strains. LF82_P8 (Mosigvirus), isolated against the AIEC reference LF82, has a 60.1 % host range. By phylogroup, A had 10 phages with median host range 16.5 % and maximum 39.4 %, and was labeled predominantly commensal. The Other (C/0/G) group had 10 phages and was labeled rare. [src: ibd_phage_targeting]

### Host range by phage family

In the snipe_defense_system phage-host dataset, host range differs sharply by family. Myoviridae infect 43.4% (2,531/5,828) of tested pairs, read as broad host range using tail fibers rather than ManYZ dependence. Podoviridae infect 13.0% (978/7,520), read as moderate. Siphoviridae infect 9.7% (420/4,324), read as narrow. The extreme narrow case is Lambdavirus 411_P1, which infects only 1 of 188 Escherichia coli strains (NILS06), a 0.5% infection rate and the lowest of any phage in that dataset; see [[entities/bacteriophage-lambda]]. That report cites the Gaborieau paper as identifying adsorption factors (surface receptors), not antiphage defense systems, as the primary predictors of phage-host interaction [src: snipe_defense_system]; see [[concepts/adsorption-receptors-versus-defense-systems-as-determinants-of-phage-host-range]]. These are separate analyses from the cocktail design, so the rates are not directly comparable with the per-phage coverage figures above.

### Cocktail design

Greedy minimum-set-cover gives the 5-phage cocktail DIJ07_P2 + LF73_P1 + AL505_Ev3 + 55989_P2 + LF110_P2. The detailed output states 94.7 % strain coverage, which the headline rounds to 95 %. The report also records a formal cocktail design verdict with AIEC phylogroup B2/D coverage. [src: ibd_phage_targeting]

| Coverage target | Phages | Strains covered | Added phages |
|---|---|---|---|
| ≥50 % | 1 | 63.8 % | DIJ07_P2 [src: ibd_phage_targeting] |
| ≥90 % | 4 | 92.6 % | + AL505_Ev3 + 55989_P2 [src: ibd_phage_targeting] |
| ≥99 % | 8 | 98.4 % | + NIC06_P2 + LF73_P4 + BCH953_P4 [src: ibd_phage_targeting] |

The report recommends the 8-phage Extended Tier-1+ cocktail, stated as 99 % strain coverage and comparable in size to EcoActive. [src: ibd_phage_targeting] For the receptor and defense factors behind host range, see [[concepts/adsorption-receptors-versus-defense-systems-as-determinants-of-phage-host-range]]. For the iron-acquisition traits of AIEC, see [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

## In-vivo viromics

HMP2 viromic data are consistent with E. coli phage carriage and with the anaerobe gap. The phage-host correlations are modest, while the Gokushovirus CD-down association is strong in ecotype E1. HMP2 fact_viromics has no observations of phages targeting H. hathewayi, M. gnavus, F. plautii, E. lenta or E. bolteae, which the report says confirms the literature gap. The ecotype-called samples number 27 (E0), 484 (E1), 55 (E2) and 50 (E3). [src: ibd_phage_targeting]

- E. coli correlates with Podoviridae (Spearman ρ +0.183, p 4e-6). [src: ibd_phage_targeting] The report reads this as endogenous phage carriage or lysogenic co-occurrence, confirming in-vivo carriage. [src: ibd_phage_targeting]
- M. gnavus correlates with the Unknown phage family (ρ -0.134, p 7e-4). [src: ibd_phage_targeting] The report reads negative H. hathewayi and M. gnavus correlations as pathobiont blooms displacing unclassified phages, consistent with reduced phage diversity in CD. [src: ibd_phage_targeting]
- Gokushovirus WZ-2015a is CD-down across ecotypes; in E1 the cliff δ is -0.358, FDR 5e-7, n_CD=231 vs n_HC=125, consistent with Norman 2015 and Clooney 2019. [src: ibd_phage_targeting]
- In E2, human feces pecovirus is CD-depleted (cliff δ −0.300, 21 vs 20, FDR 0.056). [src: ibd_phage_targeting]

The report treats agreement of the three layers on the same per-target classes as its rigor signal and gives a high feasibility verdict for E. coli. It also says the gap is the structural ceiling on cocktail completeness. Pure cocktails suit Enterobacteriaceae-dominated dysbiosis, and H. hathewayi, M. gnavus and F. plautii need alternative or hybrid strategies. The 3 gap species require non-phage strategies. [src: ibd_phage_targeting]

## Caveats

- The 95 % coverage applies to 188 PhageFoundry-tested strains, not UC Davis patient isolates. Patient applicability needs an AIEC strain-resolution diagnostic on stool isolates. [src: ibd_phage_targeting] Clinical use also needs per-patient genotyping for pks-island, Yersiniabactin and Enterobactin genes by PCR or amplicon panel. [src: ibd_phage_targeting]
- PhageFoundry has no explicit AIEC-versus-commensal annotation. The 188 strains include LF82, LF73, 536, NIC06 and BCH953 as named isolation hosts, but literature cross-reference is needed for accurate AIEC coverage. [src: ibd_phage_targeting]
- HMP2 viromics and PhageFoundry share no phage names. The 7 unique E. coli phages in HMP2 are D108, EC6, ECML-117, Murica, slur16, vB_EcoM-VpaE1 and vB_EcoM_AYO145A. [src: ibd_phage_targeting] In-vivo gut delivery of the cocktail is therefore not validated and would need in-vivo testing. [src: ibd_phage_targeting]
- Correlations are modest, with |ρ|≤0.18. [src: ibd_phage_targeting] The E. coli correlations with Podoviridae (+0.18) and Myoviridae (+0.13) cover only the classifiable 20 % of phage observations. [src: ibd_phage_targeting] The VirMAP family-level gap leaves 80 % of observations Unknown, which the report calls a methodological limit, not biology. [src: ibd_phage_targeting]
- The 3-layer convergence rests on directional concordance, not matched effect sizes. [src: ibd_phage_targeting]
- Per-ecotype power is asymmetric: E1 has 231 CD samples, while E0, E2 and E3 have 12-30. Gokushovirus in E0 (cliff δ -0.55) misses FDR<0.10 for that reason. [src: ibd_phage_targeting] See [[concepts/small-sample-limits-in-community-amplicon-statistics]].
- HMP2 viromics has no CRISPR-spacer host predictions, so finding phages for Tier-A hosts would need IMG/VR cross-reference. [src: ibd_phage_targeting] INPHARED and IMG/VR queries are the report's highest-priority extension, but they were out of scope because the project was limited to data inside the KBase Data Lakehouse. [src: ibd_phage_targeting]

## Open Directions

- Query INPHARED and IMG/VR for phages of H. hathewayi, F. plautii and lytic M. gnavus, to test whether the gap is real or reflects curation (see also [[concepts/literature-coverage-bias-and-text-mining-limits]]).
- Screen the 5- and 8-phage cocktails against AIEC isolates from patient stool, to replace PhageFoundry strain coverage with patient coverage.
- Check whether the cocktail members are tail-fiber-driven Myoviridae or narrow Siphoviridae, using the family host-range rates, to judge how robust coverage is to receptor variation.
- Add CRISPR-spacer host prediction to the HMP2 viromes, to assign the 80 % Unknown fraction to hosts.
- Test the cocktail in vivo, since no HMP2 phage name matches PhageFoundry.
- Evaluate lytic-locked engineering of M. gnavus phages or the glucorhamnan-synthesis target as non-cocktail routes.
