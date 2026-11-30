---
type: "Organism"
description: "Heavily sampled species excluded from ANI and ecotype analyses due to genome-count caps."
sources: ["summaries/amr_strain_variation__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/discoveries.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/snipe_defense_system__REPORT.md", "summaries/thermodynamic_impact__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
aliases: ["AIEC", "BW25113", "E. coli", "E. coli BW25113", "E. coli K-12", "E. coli Keio", "Escherichia coli K-12", "Keio", "adherent-invasive Escherichia coli"]
---
# Escherichia coli

This page covers Escherichia coli (also E. coli, K-12, BW25113, Keio; adherent-invasive E. coli is AIEC). Pangenome and ANI (average nucleotide identity) analyses left it out because it has too many genomes. [src: amr_strain_variation, conservation_vs_fitness] Reports also propose essential-gene work in E. coli K-12 and rank it as an actionable Tier-A phage target in Crohn's disease (CD) work. [src: functional_dark_matter, ibd_phage_targeting] Other reports use it as a reference organism: for Fitness Browser data, thermodynamic models and plant-marker negative controls. Most statements below come from single reports.

## Key facts

- Keio (E. coli BW25113) in the Fitness Browser is the same strain as E. coli BW25113 in Web of Microbes (WoM), which allows direct metabolite-to-gene-fitness linking. [src: discoveries] The WoM–Fitness Browser match lists 4,610 genes and 168 experiments. [src: webofmicrobes_explorer]
- The WoM data for E. coli BW25113 are limited to 12 observations in ZMMG medium, focused only on sulfur metabolism. [src: webofmicrobes_explorer] The report calls this minimal, although Keio is among the richest Fitness Browser organisms. [src: webofmicrobes_explorer]
- The Keio genome, E. coli K-12 GCF_000005845.2, has 0 GapMind predictions and is missing from the collection. [src: essential_metabolome]
- E. coli K-12 has 8,860 papers in PaperBLAST. [src: paperblast_explorer]

## Exclusion from genome-count-limited analyses

Several reports exclude E. coli from pangenome-scale analyses, and each gives genome count as the reason. [src: amr_strain_variation, conservation_vs_fitness, essential_metabolome]

- The AMR (antimicrobial resistance) ecotype case studies excluded it because it exceeds the 500-genome computational cap. [src: amr_strain_variation]
- ANI extraction for the phylogenetic signal analysis was limited to species with <=500 genomes, so E. coli (15,388 genomes) and Klebsiella pneumoniae (14,240 genomes) were left out. [src: amr_strain_variation]
- The same report notes that the GTDB/NCBI genome collection is heavily biased toward clinical and human-associated isolates, particularly K. pneumoniae, S. aureus and E. coli. Environmental species are underrepresented. [src: amr_strain_variation]
- In the conservation-versus-fitness analysis, the main E. coli clade was absent from the pangenome because of too many genomes. Keio mapped to the small s__Escherichia_coli_E clade at only 26.1% coverage. [src: conservation_vs_fitness]
- E. coli genomes are completely absent from GapMind in the KBase pangenome collection. [src: essential_metabolome] The essential-metabolome report attributes this to exclusion from GTDB pangenome construction because there were too many genomes for species-level analysis. [src: essential_metabolome]

## Fitness data: ManXYZ in Keio

The SNIPE report takes phage lambda phenotypes from Burmeister et al. 2021 (PMID 34032565), measured in the Keio collection (E. coli BW25113). It describes direct RB-TnSeq (random barcode transposon sequencing) ManXYZ fitness measurements in E. coli K-12 (Keio, 168 experiments; Price et al. 2018). Among the 48 Fitness Browser organisms, ManXYZ was present only in E. coli K-12. [src: snipe_defense_system] See [[entities/manxyz-mannose-phosphotransferase-system]].

| Gene | Experiments | Worst fitness | Avg fitness | Conditions fit < -1 | Conditions fit < -2 |
|---|---|---|---|---|---|
| manX | 168 | -3.93 | -0.249 | 6 [src: snipe_defense_system] | 4 |
| manY | 168 | -3.82 | -0.171 | 10 [src: snipe_defense_system] | 4 |
| manZ | 168 | -4.14 | -0.082 | 7 [src: snipe_defense_system] | 4 |

The E. coli SNIPE protein A0A0A1A5Z2 is 558 aa. InterPro annotates PF13250 at positions 232–333 and PF13455 at positions 443–520. [src: snipe_defense_system]

## Essential dark genes in Keio

In the functional-dark-matter report, E. coli K-12 (Keio) has the highest tractability (0.9) of the Route A organisms. It has 368 genes, including 259 immediately testable hypothesis-bearing genes and 205 essential genes ideal for CRISPRi (CRISPR interference). [src: functional_dark_matter] The report ranks Keio genes among its top essential dark candidates:

| Rank | Keio locus | Score | Domain | Operon context |
|---|---|---|---|---|
| 1 | 14796 | 0.875 | YbeY, TIGR00043 | ion transport + NTP hydrolase [src: functional_dark_matter] |
| 6 | 14768 | 0.833 | DUF493 | lipoate biosynthesis + PBP5 [src: functional_dark_matter] |
| 10 | 11474 | 0.825 | DUF4109 | tRNA-Met + translation [src: functional_dark_matter] |

The #1 candidate, Keio:14796, is predicted to mediate ion transport. The prediction rests on its operon with an annotated ion transport gene. The report also describes it as conserved in 5+ phyla and in a synteny-confirmed operon. The report proposes testing it by CRISPRi knockdown in Keio grown on varied carbon/nitrogen sources, monitoring OD600 for growth defects. Its proposed E. coli K-12 CRISPRi experiment would knock down the top 20 essential dark genes with growth curves. Keio:14796 is listed among the highest-priority targets. For the darkest genes, the report recommends broad RB-TnSeq screens across the standard Fitness Browser protocol of ~50-100 conditions. E. coli K-12 alone has 109 genes in this category. [src: functional_dark_matter]

## Thermodynamic constraints in the E. coli K-12 MG1655 model

The reference model is listed as Proteobacteria with GramNeg template, 1,317 genes, 1,765 reactions and growth 0.5625. [src: thermodynamic_impact] See [[concepts/thermodynamic-constraint-formulation-in-flux-balance-models]].

- With hard cutoffs, flux variability analysis (FVA) reported 1,732 Marvin-blocked reactions and 1,731 OPAM2-blocked reactions. It found 2 newly blocked and 3 newly unblocked reactions. [src: thermodynamic_impact]
- rxn01545 went from forward to blocked (Marvin dG = 3.8, OPAM2 dG = -159.8 kJ/mol). [src: thermodynamic_impact] rxn01649 went from reverse to blocked (Marvin dG = 11.6, OPAM2 dG = -152.4 kJ/mol). [src: thermodynamic_impact]
- rxn10052, rxn00097 and rxn00104 each went from blocked to variable when constraints were relaxed. [src: thermodynamic_impact]
- Carbon-source phenotype predictions: Unconstrained gave CP 8, CN 2, FP 1, FN 1 and accuracy 83.3%. [src: thermodynamic_impact] Marvin gave CP 0, CN 3, FP 0, FN 9 and accuracy 25.0%. [src: thermodynamic_impact] OPAM2 gave the same counts and accuracy 25.0%. [src: thermodynamic_impact]
- Under TMFA (thermodynamics-based metabolic flux analysis), growth is 0.5625 unconstrained, with TMFA+Marvin and with TMFA+OPAM2, with 1,210 constrained reactions. [src: thermodynamic_impact] TMFA constrains more reactions than hard cutoffs (1,210 vs 928) while preserving full growth. [src: thermodynamic_impact]
- Under TMFA, 25 reactions show flux differences between Marvin and OPAM2 dG values. [src: thermodynamic_impact] The impact table lists 18 flux-changed reactions (percentage column 1.02), 4 newly blocked, 12 newly active and 2 reversed. [src: thermodynamic_impact]

## Negative control in plant-microbiome marker cohorts

In the plant-microbiome ecotype work, E. coli K-12 was a neutral control that the refined marker cohorts misclassified as dual-nature. The Phase 1 91-marker panel included ubiquitous bacterial functions and classified Escherichia and Salmonella as 100% dual-nature. NB08 negative controls likewise classed Escherichia, Salmonella and Clostridioides as 100% dual-nature. In the refined analysis Escherichia was 25% PGP-only, improved from ubiquitous dual-nature in Phase 1. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

## AIEC as a phage target in Crohn's disease

The ibd_phage_targeting report treats E. coli, specifically AIEC, as a Tier-1 phage target. It reaches this with a strain-resolution requirement and an unusually low carriage rate in the cohort. [src: ibd_phage_targeting] See [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]] and [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

### Priority and phage precedent

- NB05 identifies E. coli as an actionable Tier-A target with score 3.6. [src: ibd_phage_targeting] It ranks 3 with total 3.6, E1 and engraftment membership, supported by engraftment and MIBiG matches to Colibactin, Yersiniabactin and Enterobactin. [src: ibd_phage_targeting]
- The report classifies E. coli AIEC as Tier-1: it has EcoActive clinical-trial precedent, a 5-phage cocktail at 95% strain coverage, 65/94 AIEC-relevant phylogroup, and endogenous correlations of +0.18 with Podoviridae and +0.13 with Myoviridae. It calls this "phage-feasible at high confidence, all 3 layers aligned". [src: ibd_phage_targeting]
- The cocktail is DIJ07_P2 + LF73_P1 + AL505_Ev3 + 55989_P2 + LF110_P2. It covers 95% of 188 PhageFoundry-tested strains. [src: ibd_phage_targeting]
- NB13 top phages include isolates against the canonical AIEC reference strains LF82, LF73 and 536. [src: ibd_phage_targeting]
- The report notes that E. coli has the most complete phage precedent but is the rarest target in UC Davis, at 35% carriage. [src: ibd_phage_targeting]

### Virulence gene clusters

E. coli alone among the 6 actionable Tier-A core species carries the canonical AIEC virulence BGC (biosynthetic gene cluster) repertoire. The counts are 19 Yersiniabactin, 16 Enterobactin, 19 siderophore-class, 8 Colibactin and 15 Microcin B17 BGCs. NB08a groups these as 54 iron MIBiG hits (19 Yersiniabactin, 16 Enterobactin, 19 siderophore-class, with some redundant per-strain assemblies) and 25 genotoxin hits (8 Colibactin, 15 Microcin B17, 2 Microcin J25). Tier-A core E. coli has 146 BGCs in NB08a. NB05 MIBiG matches include the iron siderophores Yersiniabactin and Enterobactin plus Colibactin from the same pks pathogenicity island. [src: ibd_phage_targeting]

The report links these to known AIEC biology. Yersiniabactin is the iron-capture siderophore AIEC LF82 uses to survive in macrophage phagolysosomes. Colibactin is the pks+ genotoxin implicated in AIEC-associated colorectal carcinogenesis. Enterobactin is another AIEC siderophore active in mucosal-associated IBD (inflammatory bowel disease) settings. [src: ibd_phage_targeting]

NB07c reports a mean correlation of +0.45 between E. coli and the iron-pathway set. The report reads ρ = +0.45 across 2,674 CMD_IBD samples as showing that E. coli dominantly carries the iron-pathway signal. NB07a attributed 105 pairs > 0.4 to E. coli, 76% of total signal. [src: ibd_phage_targeting]

In NB08a, 51 E. coli CB-ORFs matched. Of these, 14 (27 %) were CD-up at FDR<0.10 and 0 were CD-down, with mean effect +1.56. [src: ibd_phage_targeting]

### Abundance and correlations

- In the NB04c within-substudy CD-versus-nonIBD meta-analysis, E. coli has pooled CLR-Δ +1.43, FDR (false discovery rate) 2e-4, and sign concordance 3/4. [src: ibd_phage_targeting] The report says it passes the non-ecotype-stratified contrast with FDR < 0.10 and ≥ 66 % sign concordance. [src: ibd_phage_targeting] The same report row lists the NB04 within-ecotype values for E. coli as E1 CD↓ −1.8 and E3 CD↓ −0.9. [src: ibd_phage_targeting]
- E. coli belonged to the pathobiont module only in E3, not E1, which the report considers consistent with AIEC being more characteristic of severe-Bacteroides-expanded E3 than transitional E1. [src: ibd_phage_targeting]
- NB07b found per-pathway abundance lower in CD within carriers, opposite to the cohort-level elevation. The pathways affected are allantoin degradation, propanediol degradation, octane oxidation, histidine degradation and phospholipid remodeling. [src: ibd_phage_targeting] The report describes this as AIEC strain-level specialization. [src: ibd_phage_targeting] E. coli had 20 passing pathways. [src: ibd_phage_targeting]

| Within-carrier CD-down pathway | Effect | FDR |
|---|---|---|
| CMP-legionaminate biosynthesis | −0.95 [src: ibd_phage_targeting] | 3.0e-5 |
| L-1,2-propanediol degradation | −0.81 [src: ibd_phage_targeting] | 2.9e-4 |
| Allantoin degradation to glyoxylate | −0.81 [src: ibd_phage_targeting] | 1.8e-6 |
| Phospholipid remodeling (PE) | −0.84 [src: ibd_phage_targeting] | 7.3e-6 |
| Octane oxidation | −0.72 [src: ibd_phage_targeting] | 2.4e-5 |
| L-histidine degradation I | −0.62 [src: ibd_phage_targeting] | 2.8e-3 |

- The report explains that cohort-level CD-up E. coli abundance scales up total pathway flux. [src: ibd_phage_targeting] It reads the within-carrier pattern as less metabolic versatility per cell in CD samples. [src: ibd_phage_targeting]
- The report offers two non-mutually-exclusive interpretations, both aligned with the AIEC narrative. [src: ibd_phage_targeting] One is an AIEC-specialized subset that has shed peripheral metabolic capabilities, consistent with Yersiniabactin, Colibactin and IBD-specific lineage findings. [src: ibd_phage_targeting] The other is metabolic competition from co-abundant Klebsiella or other Enterobacteriaceae, lowering per-cell read-mapping share. [src: ibd_phage_targeting]
- Deeper strain-level analysis of cMD raw reads was dropped under plan v1.9's no-raw-reads scope. A genome-content survey using kbase_genomes and Kumbhari fact_strain_competition is Future Direction #9. [src: ibd_phage_targeting]
- In paired HMP2 data, E. coli correlates with Podoviridae (Spearman ρ +0.183, p 4e-6) and Myoviridae (ρ +0.125, p 0.002). [src: ibd_phage_targeting] The report reads these as plausible endogenous phage-host correlations, reflecting commensal phage carriage or lysogenic-state co-occurrence. [src: ibd_phage_targeting] NB14 interprets them as in-vivo carriage involving T7-like and T4-like Caudovirales families. [src: ibd_phage_targeting]
- E. coli dominates cohort-level correlations in NB09c: cadaverine +0.45, choline +0.25, tryptophan +0.25. [src: ibd_phage_targeting] Cadaverine is the strongest correlation in the curated cross-feeding panel. [src: ibd_phage_targeting] The report links these to canonical E. coli/Enterobacteriaceae metabolism: lysine decarboxylase to cadaverine, arginine decarboxylase to putrescine, and choline and carnitine substrates. [src: ibd_phage_targeting]
- NB07a associates heme biosynthesis with E. coli at ρ=0.640 at the sample level. [src: ibd_phage_targeting]

### Low carriage and strain-resolved targeting

The main limit is carriage. E. coli was present in only 8 of 23 UC Davis patients (35%). The report calls this much lower than expected for an AIEC-canonical species. It contrasts it with the literature framing of AIEC as the prototypical CD pathobiont. The NB15 per-target prescribing rate for E. coli is 35%. The NB13 cocktail is therefore directly applicable to ~35% of patients. [src: ibd_phage_targeting] See [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]].

Targeting also needs strain resolution. The report places E. coli in a Tier-1 category with no bile-acid-network membership and low bile-acid cost. It requires targeting the pks/Yersiniabactin/Enterobactin-positive AIEC subset. The direct-phage strategy uses EcoActive precedent or the 5-phage NB13 cocktail. It needs a strain-resolution AIEC diagnostic based on pks-island, Yersiniabactin and Enterobactin gene presence. The NB17 matrix summarizes this as score 3.6, E3-specific, no BA cost, clinical-trial tier, 35% prevalence, and an AIEC diagnostic requirement. [src: ibd_phage_targeting]

### Ecotype-specific dosing

E. coli is E3-specific, while Flavonifractor plautii is E1-specific. NB16's state-dependent dosing rules make E. coli inclusion E3-specific and subject to AIEC strain detection. They recommend dropping it on an E3→E1 transition. As an example, E. coli was absent at visit 2 (E3) for patient 6967, whom the report describes as not an AIEC carrier. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

The report also notes that E. coli is present in only 35% of the cohort. It associates E. coli with MIBiG Colibactin, Yersiniabactin and Enterobactin in NB05 target scoring. [src: ibd_phage_targeting]
