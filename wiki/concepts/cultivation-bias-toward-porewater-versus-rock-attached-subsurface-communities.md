---
type: "Concept"
description: "Whether cultured isolate genomes from clay-confined subsurface sites represent porewater or rock-attached communities, tested against published community profiles; stops at the clay cohort and does not cover uncultivated MAG-based surveys."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/discoveries.md", "summaries/oak_ridge_cultivation_gap__REPORT.md"]
---
# Cultivation bias toward porewater versus rock-attached subsurface communities

Cultured isolate genomes from clay-confined subsurface sites look like a porewater sample, not a rock-attached one. The SR (sulfate reduction) evidence is strong and survived a later check. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] The IR (iron reduction) side is weaker. [src: bacillota_b_subsurface_accessory] The evidence covers one small cultured cohort and says nothing about uncultivated lineages. [src: clay_confined_subsurface] See also [[concepts/iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities]] and [[entities/clay-confined-cultured-genome-cohort]].

## The two reference paradigms

At Mont Terri Opalinus clay, porewater is dominated by sulfate reducers and rock surfaces by Geobacter/Geothrix iron reducers. [src: discoveries] The report describes the Bagnoud (2016) porewater paradigm as SR-rich and the Mitzscherling (2023) rock-attached paradigm as IR-rich. Bagnoud's food web had Desulfobulbaceae c16a expressing the complete Wood–Ljungdahl pathway, group 1 [NiFe]-hydrogenase, and Sat–AprAB–DsrAB. Three MAGs (metagenome assembled genomes) recurred across seven boreholes. Bagnoud (2016) also reported protein-level expression of the toolkit modules. Mitzscherling et al. (2023) reported a rock-attached profile with SRB <0.2% and IRB 4.3–10.2%, dominated by Geobacter and Geothrix. The report's null used SRB ~0.2% and IRB ~7%. [src: clay_confined_subsurface] See [[entities/bagnoud-et-al-2016-opalinus-porewater-food-web]] and [[entities/mitzscherling-et-al-2023-rock-attached-community-profile]].

## Evidence that the cultured cohort is porewater-like

All 8 Opalinus genomes in the KBase Data Lakehouse come from the BRC-3 / BIC-A1 boreholes. The report treats this as a direct, quantitative diagnostic that cultivation captures the porewater fraction. The Desulfosporosinus and BRH-c8a (Peptococcaceae c8a) lineages match the three MAGs Bagnoud detected, which the report reads as cross-platform validation of indigeneity. The Data Lakehouse has no genomes from rock-attached MAGs at Mont Terri. [src: clay_confined_subsurface]

The deep cohort of 9 genomes (8 Mont Terri Opalinus, 1 bentonite) is enriched for SR markers (5/9 = 56%) and depleted for IR markers (1/9 = 11%). Five of nine carry the Sat, AprAB, DsrAB module. Seven carry group 1 [NiFe]-hydrogenase markers, including hits on BRH-c8a and Desulfosporosinus. [src: clay_confined_subsurface]

| Test | n | Observed | Expected | Result |
|---|---|---|---|---|
| SR enrichment vs rock-attached null | 9 | 5 | 0.018 | p=4.0×10⁻¹² [src: clay_confined_subsurface] |
| IR depletion vs rock-attached null | 9 | 1 | 0.63 | p=0.87, not significant [src: clay_confined_subsurface] |

The IR depletion test is a null result, so the signal rests on SR. The marker-class counts (IR_only, SR_only, both, neither) were as follows, labeled CheckM-filtered in the report. [src: clay_confined_subsurface]

| Cohort | IR_only | SR_only | both | neither |
|---|---|---|---|---|
| anchor_deep | 1 | 5 | 0 | 3 [src: clay_confined_subsurface] |
| anchor_shallow | 15 | 0 | 0 | 15 [src: clay_confined_subsurface] |
| soil_baseline | 29 | 4 | 1 | 106 [src: clay_confined_subsurface] |

The shallow cultured cohort (n=30; Coalvale, Cerrado and agricultural soils) is a mirror image of the deep one. Fisher's exact test for SR_complete gave OR (odds ratio) = ∞, p=2×10⁻⁴ for deep versus shallow. Deep versus soil baseline gave OR=33.8, p=5×10⁻⁵. Shallow versus soil baseline gave OR=0.0, p=0.59, which is not significant. The report says H3 compartment results held under two stricter compartment definitions. [src: clay_confined_subsurface]

The report reads this as replicating the Bagnoud paradigm at population-genome level. It also reads it as diverging from the Mitzscherling profile, which shows what cultivation-accessible cohorts miss. It claims this is the first quantitative test of the dichotomy in cultured pangenome data. It says the dichotomy is preserved at genome-content level among cultured isolates and that the cohort sits on the porewater side. [src: clay_confined_subsurface] The proposed diagnostic compares cohort SR (dsrAB-aprAB-sat) and IR (omcS / mtrC / mtrA) marker prevalences with Mitzscherling frequencies by binomial test. [src: discoveries, clay_confined_subsurface] See [[entities/cultivation-bias-diagnostic]]. The digest restates the 5/9 result at p=4×10⁻¹². [src: discoveries]

## Status of the IR side

The SR-side finding stands, because the markers K11180/K11181/K00394/K00395/K00958 were correctly identified and p=4×10⁻¹² is robust. [src: clay_confined_subsurface, discoveries, bacillota_b_subsurface_accessory] The report calls the IR-side H3 finding artefactual and proposes a correction notebook and report amendment; the quotes do not show that amendment as completed. It attributes the "rock-attached signature in shallow clay" to mismatched gene IDs (identifiers) combined with an eggNOG-mapper threshold that filters sequence similarity, not KO (KEGG ortholog) identity. The porewater-bias headline still holds via SR alone. The Mitzscherling-versus-Bagnoud framing is half-supported (SR) and half-unsupported (IR). The Phase 1 correction is robust for the multi-heme cytochrome signal but does not settle whether the original narrative is fully recovered or partly undercut. [src: bacillota_b_subsurface_accessory] See [[concepts/reliability-of-kegg-ortholog-markers-for-multi-heme-cytochrome-iron-reduction]].

## Generality

The Oak Ridge cultivation-gap report found that ENIGMA cultured genomes are enriched for aerobic respiration (log2 = +7.3), motility/chemotaxis (log2 = +7.2) and denitrification (log2 = +2.1). It says this recapitulates the clay porewater-bias signature. It suggests porewater bias appears to be a general property of cultivation-based genome collections, not of one lithology. [src: oak_ridge_cultivation_gap] That is a suggestion, not a tested result. See [[concepts/porewater-bias-as-a-general-signature-of-cultivation-based-subsurface-collections]].

## Tensions

- The report calls the porewater-pattern headline supported via SR alone. [src: bacillota_b_subsurface_accessory] The same report says the IR-side comparison loses force and that recovery of the original narrative is unresolved. [src: bacillota_b_subsurface_accessory]
- The cohort is called "unambiguously" porewater. [src: clay_confined_subsurface] Yet the compartment label is keyword-inferred from isolation_source strings, so some bentonite or "rock" entries could be either. [src: clay_confined_subsurface]

## Limits

The cohort is cultured-only. Conclusions apply to cultivable porewater-cultured deep-clay isolates, not the full Mont Terri / bentonite community. CPR (candidate phyla radiation) / DPANN episymbionts and rock-attached Geobacter / Geothrix lineages are essentially absent. [src: clay_confined_subsurface] The Bacillota_B anchor cohort is borehole/porewater-dominated by construction. The comparison cannot test whether rock-attached Bacillota_B differs in gene content. [src: bacillota_b_subsurface_accessory] MAG-augmented work is needed to test the genuine community against the literature. The report proposes ANI (average nucleotide identity) matching of Opalinus genomes to Bagnoud's MAGs, to ask whether observed gene presence matches expression-validated activity. [src: clay_confined_subsurface]

## Open Directions

- Re-run the IR-side comparison with corrected multi-heme cytochrome markers against the Mitzscherling null. This would show whether the porewater narrative is recovered or undercut.
- Match Opalinus genomes to Bagnoud's MAGs by ANI. Then test whether gene presence corresponds to expression-validated activity.
- Re-infer compartments with a stricter isolation_source scheme. Check whether bentonite and "rock" entries change the SR result.
- Apply the binomial diagnostic to other lithologies' cultured cohorts. This would test whether porewater bias is general.
- Add rock-attached MAGs to the comparison to fill the gap in cultured data.
