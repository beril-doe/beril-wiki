---
type: "Concept"
description: "Whether strains and conditions in an exometabolomics database can be matched to Fitness Browser organisms and carbon/nitrogen-source experiments, and how strong the match is; covers strain-level versus genus-level matches and coverage caveats."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/discoveries.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Matching exometabolite profiles to gene-fitness experiments

This page asks whether strains and conditions in the exometabolomics database Web of Microbes (WoM) can be matched to Fitness Browser (FB) organisms and carbon/nitrogen-source experiments. Direct strain matches exist for a few organisms and are strong where they exist. Metabolite-to-condition matching is feasible but partial, and the evidence comes mainly from one organism, FW300-N2E3. [src: webofmicrobes_explorer]

## Strain-level matches

Two WoM Pseudomonas strains match FB organisms exactly. FW300-N2E3 matches pseudo3_N2E3 (5,854 genes, 211 experiments), and GW456-L13 matches pseudo13_GW456_L13 (5,243 genes, 106 experiments). [src: discoveries, webofmicrobes_explorer] Both are ENIGMA groundwater isolates. [src: webofmicrobes_explorer] E. coli BW25113 is the same strain as FB Keio (4,610 genes, 168 experiments). [src: discoveries, webofmicrobes_explorer] The webofmicrobes_explorer report rates the WoM–FB link as strong for 3 organisms and calls its H1 hypothesis partially supported. [src: webofmicrobes_explorer] See [[entities/web-of-microbes]], [[entities/fitness-browser]] and [[entities/pseudomonas-fluorescens-fw300-n2e3]].

Limits on strain matching:
- The Keio match is thin on the WoM side. WoM has only 12 observations for BW25113, in ZMMG medium with a sulfur/cysteine focus, even though Keio is among the richest FB organisms. [src: webofmicrobes_explorer]
- WoM Synechococcus PCC7002 matches FB SynE (PCC 7942) only at genus level (2,722 genes, 129 experiments). [src: webofmicrobes_explorer]
- A connection scan of the KBase Data Lakehouse found 0 FB matches for the 1 ADP1 entry. [src: acinetobacter_adp1_explorer]
- Only 7 of the 48 FB organisms have matching GapMind genome data. This is a separate coverage limit on linking FB organisms to other resources. [src: pathway_capability_dependency]
- BacDive matching by genus+species substring is imprecise for genus-only names such as "Acidovorax sp.", so those fuzzy matches need caution. [src: metal_cross_resistance]

## Genus-level limits from field data

Oak Ridge 16S amplicon data resolve only to genus. Species- or strain-level matching to FB organisms is therefore not possible with them. The lab_field_ecology report proposes metagenomic data, if present in ENIGMA CORAL genome/assembly tables, to reach species or strain level. [src: lab_field_ecology]

## Condition-level matching for FW300-N2E3

Curated matching for FW300-N2E3 (pseudo3_N2E3) found 19 metabolites that WoM records as produced and that FB tests as carbon or nitrogen sources. Of these, 5 are de novo products (E) and 14 are amplified metabolites (I). [src: webofmicrobes_explorer] Across the matched organisms, there are 109 metabolite-condition name overlaps. [src: discoveries]

Examples from the crosswalk, with WoM action and FB condition:

| WoM metabolite | Action | FB condition | Source type |
|---|---|---|---|
| alanine | I | L-Alanine, D-Alanine | carbon/nitrogen [src: webofmicrobes_explorer] |
| arginine | I | L-Arginine | nitrogen [src: webofmicrobes_explorer] |
| glycine | I | Glycine | nitrogen [src: webofmicrobes_explorer] |
| lactate | E | Sodium D-Lactate | carbon [src: webofmicrobes_explorer] |
| proline | I | L-Proline | carbon [src: webofmicrobes_explorer] |
| phenylalanine | I | L-Phenylalanine | carbon [src: webofmicrobes_explorer] |
| tryptophan | I | L-Tryptophan | nitrogen [src: webofmicrobes_explorer] |
| valine | E | L-Valine | carbon [src: webofmicrobes_explorer] |
| lysine | E | L-Lysine | nitrogen [src: webofmicrobes_explorer] |
| threonine | I | L-Threonine | nitrogen [src: webofmicrobes_explorer] |
| trehalose | I | D-Trehalose dihydrate | carbon [src: webofmicrobes_explorer] |
| adenine | I | Adenine hydrochloride | nitrogen [src: webofmicrobes_explorer] |
| adenosine | I | Adenosine | nitrogen [src: webofmicrobes_explorer] |
| inosine | I | Inosine | nitrogen [src: webofmicrobes_explorer] |
| thymine | E | Thymine | nitrogen [src: webofmicrobes_explorer] |
| malate | I | L-Malic acid | carbon [src: webofmicrobes_explorer] |
| nicotinamide | I | Nicotinamide | unspecified [src: webofmicrobes_explorer] |
| carnitine | E | Carnitine hydrochloride | unspecified [src: webofmicrobes_explorer] |

The fw300_metabolic_consistency report gives a coverage figure of its own. It matched 28/58 (48%) of WoM metabolites to FB carbon/nitrogen source conditions. Manual curation found 28 WoM–FB and 8 WoM–BacDive matches. [src: fw300_metabolic_consistency]

Caveats on match quality and coverage:
- Of 31 mapped FB conditions, 7 had no FW300-N2E3 experiments: 4-aminobutanoate, 5-oxo-proline, Betaine, Guanine, Nicotinamide, Sarcosine and trans-Aconitate. [src: fw300_metabolic_consistency] The downstream analysis uses only the 24 conditions with fitness data. [src: fw300_metabolic_consistency]
- Two FB matches are approximate base-to-nucleoside mappings, Cytosine→Cytidine and Uracil→Uridine, flagged fb_match_quality=approximate. [src: fw300_metabolic_consistency]
- Excluding them reduced testable metabolites from 21 to 19 and moved mean concordance from 0.937 to 0.930. The report calls this negligible because both were fully concordant. [src: fw300_metabolic_consistency]
- The 2018 WoM snapshot records production but not consumption. It therefore cannot test whether consumed metabolites predict gene essentiality. [src: webofmicrobes_explorer] See [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]].

## How strong the integration claim is

The fw300_metabolic_consistency report says no published study has systematically compared WoM exometabolomic profiles with FB gene fitness, despite their shared ENIGMA/Arkin Lab origin. It also says its analysis shows such integration is feasible and biologically meaningful. [src: fw300_metabolic_consistency] The webofmicrobes_explorer report likewise concludes metabolite-to-gene integration is technically feasible. [src: webofmicrobes_explorer] Both statements are the reports' own claims, and both rest mainly on FW300-N2E3 and a few other organisms.

A related integration, ENIGMA growth curves with FB gene fitness, is reported as the first at condition-matched scale (486 pairs). Condition-matched FB concordance there was 18.7% against a 16.3% random baseline, or 1.19x enrichment. The report reads this as a weak positive, with model features barely more fitness-significant than random genes. [src: genotype_to_phenotype_enigma] See [[concepts/concordance-between-cross-genus-predictive-genes-and-within-strain-gene-fitness]].

## Proposed extensions

The reports propose two ways to extend the matching. The webofmicrobes_explorer report proposes identifying fitness-important genes on self-produced carbon sources in pseudo3_N2E3 and pseudo13_GW456_L13, to test whether metabolic output predicts gene essentiality. [src: webofmicrobes_explorer] The genotype_to_phenotype_enigma report proposes that programmatic ChEBI ID resolution could expand its 42 string-normalized molecular matches to 60–80, enlarging the anchor frame for FB concordance checks. [src: genotype_to_phenotype_enigma]

## Open Directions

- Run the proposed gene-fitness versus metabolite-production analysis in pseudo3_N2E3 and pseudo13_GW456_L13, to test whether metabolic output predicts essentiality.
- Resolve conditions programmatically by ChEBI ID to enlarge the anchor frame for FB concordance checks.
- Use metagenomes instead of 16S amplicons to reach species or strain level for field-to-FB matching.
- Obtain consumption data beyond the 2018 WoM snapshot to test whether consumed metabolites predict essentiality.
- Add WoM data for E. coli BW25113 beyond the 12 sulfur-focused observations, so the Keio strain match can be used.
