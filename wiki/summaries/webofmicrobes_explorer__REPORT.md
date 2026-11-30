---
type: "Summary"
description: "Summary of the project Web of Microbes Data Explorer."
doc_type: "short"
full_text: "sources/webofmicrobes_explorer__REPORT.md"
---
# Web of Microbes Data Explorer

This page summarises the Web of Microbes (WoM) Data Explorer report. The report links WoM exometabolite observations to Fitness Browser (FB) experiments, ModelSEED compounds and pangenome context. The 2018 WoM snapshot has 37 organisms across 5 ENIGMA-funded projects. The report concludes that WoM-to-FB metabolite-to-gene integration is technically feasible and rates its first hypothesis (H1) as partially supported. The data are small, come from a single laboratory and lack consumption records. The report gives table counts and match rates. It states the novelty-rate and pangenome idea as a proposal. [src: webofmicrobes_explorer] See [[entities/web-of-microbes]] and [[entities/fitness-browser]].

## Key Findings

### What the snapshot contains

The WoM snapshot has 6 biocrust isolates with 5,604 observations in BG11 media, its largest data block. It has 10 ENIGMA groundwater isolates with 1,050 observations in R2A medium. It has 4 other isolates: E. coli, Zymomonas, Synechococcus and Microcoleus. It also holds 10 triculture time-series entries and 2 native microbiome entries. It adds 4 theoretical auxotroph predictions and 1 control. WoM tracks 589 metabolites, of which 332 (56.4%) are unidentified and carry the Unk_ prefix. The report states that 408 metabolites (69.3% of all 589) show at least one change across the database, in a sentence that refers to 257 identified metabolites. The most metabolically active compounds are amino acids (glutamine, proline, phenylalanine) and nucleotides (adenine, adenosine, guanine). Kosina et al. (2018) introduced WoM with the same data the report analyzed. [src: webofmicrobes_explorer]

### Action system and what the 2018 snapshot lacks

WoM encodes metabolite observations with a 4-action system whose meaning differs between control and organism entries. In controls, D means detected in starting medium (742 observations) and N means not detected (1,023). In organisms, I means increased (1,338), E means emerged, read as de novo production (1,155), and N means no significant change (7,509). E and I have zero overlap across all 10,744 observations. The emerged/increased distinction was not prominently documented and required data exploration to decode. [src: webofmicrobes_explorer]

The snapshot has no organism consumption ("decrease") action. All 742 D observations belong to the control. The original Kosina et al. (2018) paper describes decrease as a valid action, so the newer GNPS2 version may hold consumption data. The paper confirms that consumption is part of the WoM schema but absent from this export. Because the snapshot records only production, the report could not test whether consumed metabolites predict gene essentiality. [src: webofmicrobes_explorer] See [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]].

### Matching WoM organisms to Fitness Browser

The report rates the WoM–FB link as strong for 3 organisms. It states that these 3 organisms have direct connections with substantial fitness data. Two WoM Pseudomonas strains match FB organisms directly. FW300-N2E3 matches pseudo3_N2E3 (5,854 genes, 211 experiments), and GW456-L13 matches pseudo13_GW456_L13 (5,243 genes, 106 experiments). Both are ENIGMA groundwater isolates. E. coli BW25113 matches the same strain, Keio (4,610 genes, 168 experiments). Its WoM data are limited to 12 observations in ZMMG medium, with a sulfur-metabolism focus only. The report notes this is minimal even though Keio is among the richest FB organisms. Synechococcus PCC7002 matches only at genus level, to SynE (PCC 7942; 2,722 genes, 129 experiments). [src: webofmicrobes_explorer] See [[concepts/matching-exometabolite-profiles-to-gene-fitness-experiments]].

### Metabolite matches for Pseudomonas FW300-N2E3

Curated matching for pseudo3_N2E3 identified 19 metabolites that WoM shows the organism producing and that FB tests as carbon or nitrogen sources. Of the 19, 5 are de novo products (E) and 14 are amplified metabolites (I). [src: webofmicrobes_explorer] The table below lists 18 of the 19 links; the list is partial.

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

### ModelSEED compound linking

Linking is incomplete and often ambiguous. The report rates WoM–ModelSEED linkage as moderate. Of 257 identified (non-unknown) WoM compounds, 69 (26.8%) have definitive ModelSEED links by exact name match, with high-confidence 1:1 mapping. An additional 41.6% match by formula only, which the report calls ambiguous. The report puts the ambiguous formula-only expansion ratio at ~8:1. Each formula expands to an average of 8.4 ModelSEED molecules, 900 in total. In all, 176 compounds (68.5%) have a link of mixed confidence, and 81 (31.5%) are unmatched. For example, C5H11NO2 matches valine, norvaline, betaine, 5-aminopentanoate and others. Formula matches give candidate sets for manual curation, not definitive identifications. [src: webofmicrobes_explorer] See [[concepts/compound-identifier-ambiguity-in-linking-metabolites-to-metabolic-models]].

### GapMind linkage failed

WoM–GapMind linkage is blocked because GapMind internal pathway names do not contain simple metabolite names. Simple name matching failed. The report states that a dedicated pathway-to-metabolite mapping table would enable this link. [src: webofmicrobes_explorer]

### Metabolic novelty across ENIGMA isolates

The report states that the fraction of changes that are de novo production (E) rather than amplification (I) varies 2-fold across ENIGMA isolates in R2A medium. It describes the 15–32% range as a new phenotypic measure enabled by the E/I distinction. [src: webofmicrobes_explorer]

| Isolate | I | E | Novelty rate |
|---|---|---|---|
| Pseudomonas GW456-L13 | 49 | 34 | 32.4% [src: webofmicrobes_explorer] |
| Pseudomonas FW507-14TSA | 44 | 33 | 31.4% [src: webofmicrobes_explorer] |
| Pseudomonas FW300-N2A2 | 26 | 32 | 30.5% [src: webofmicrobes_explorer] |
| Acidovorax GW101-3E06 | 48 | 30 | 28.6% [src: webofmicrobes_explorer] |
| Bacillus FW507-8R2A | 39 | 16 | 15.2% [src: webofmicrobes_explorer] |

GW456-L13 has the highest reported novelty rate and FW507-8R2A the lowest. The report proposes this "metabolic novelty rate" as a potential phenotype for cross-referencing with pangenome gene content. [src: webofmicrobes_explorer] That is a proposal, not a tested result.

### Pangenome context

Pangenome context (gene clusters, conservation, functional annotations) is available for all WoM organism genera. Species-level matching requires strain-to-genome mapping, which the project did not attempt. [src: webofmicrobes_explorer] The context table has these entries, with pangenome species and total genomes:

| Entry | Pangenome species | Total genomes |
|---|---|---|
| Bacillus | 5 | 2,557 [src: webofmicrobes_explorer] |
| Rhizobium | 5 | 449 [src: webofmicrobes_explorer] |
| Pseudomonas fluorescens | 5 | 139 [src: webofmicrobes_explorer] |
| Synechococcus | 5 | 88 [src: webofmicrobes_explorer] |
| Phenylobacterium | 5 | 80 [src: webofmicrobes_explorer] |
| Acidovorax | 5 | 79 [src: webofmicrobes_explorer] |
| Zymomonas mobilis | 1 | 26 [src: webofmicrobes_explorer] |
| Escherichia coli | 1 | 2 [src: webofmicrobes_explorer] |

See [[concepts/linking-exometabolic-phenotypes-to-pangenome-gene-content]].

### Overall assessment and context

The report finds H1 partially supported: cross-collection links are real and actionable. It states that 19 metabolites bridge directly to FB carbon/nitrogen source experiments and 3 organisms span both collections. It claims the first characterization of WoM within a multi-collection lakehouse context. It places the work beside three studies. de Raad et al. (2022) developed the Northen Lab Defined Medium (NLDM), which supports growth of 108/110 phylogenetically diverse soil bacteria, with all metabolites trackable via LC-MS/MS (liquid chromatography-mass spectrometry). Jacoby & Kopriva (2019) reviewed exometabolomics for cross-feeding and resource competition and noted its complementarity with genomics. Douglas (2020) framed the exometabolome as an ecological resource and architect of microbial communities, and called for databases linking exometabolomics to genomics. [src: webofmicrobes_explorer]

### Data sources

The report draws on four collections in the [[entities/kbase-data-lakehouse|KBase Data Lakehouse]]:

- kescience_webofmicrobes: tables compound, environment, organism, project and observation, holding metabolite production/excretion profiles. [src: webofmicrobes_explorer]
- kescience_fitnessbrowser: tables organism, gene and experiment, used for organism overlap and condition matching. [src: webofmicrobes_explorer]
- kbase_msd_biochemistry: the molecule table, used for compound name/formula matching. [src: webofmicrobes_explorer]
- kbase_ke_pangenome: tables pangenome and gapmind_pathways, used for species clade counts and pathway predictions. [src: webofmicrobes_explorer]

The report's generated tables hold 37 WoM organisms, 589 metabolites, 10 growth media and 5 ENIGMA projects. They also hold 2 direct WoM–FB strain matches, 75 ModelSEED exact name matches and 900 formula matches. [src: webofmicrobes_explorer]

## Caveats and Open Work

- The snapshot has no consumption data, and the GNPS2 version may have it. [src: webofmicrobes_explorer]
- The data are small (37 organisms, 5 projects) and from a single laboratory. [src: webofmicrobes_explorer] 37 organisms (20 experimental) is too few for statistical analyses across organism groups. [src: webofmicrobes_explorer]
- The 2018 Wayback Machine snapshot may not reflect current WoM. The report expects the GNPS2 version or Northen lab internal datasets to be substantially richer. [src: webofmicrobes_explorer]
- The E. coli BW25113 data are only 12 observations in one medium. [src: webofmicrobes_explorer]
- The Synechococcus match is genus-level only. [src: webofmicrobes_explorer]
- Formula-only ModelSEED matches are ambiguous, and 81 compounds are unmatched. [src: webofmicrobes_explorer]
- The GapMind link is blocked and needs a lookup table. [src: webofmicrobes_explorer]
- The report proposes using novelty rate as a phenotype against pangenome content. [src: webofmicrobes_explorer]
- The report suggests the NLDM dataset likely contains consumption data and may be available in the GNPS2 version of WoM. [src: webofmicrobes_explorer] It states that the NLDM study tested 110 soil bacteria with full consumption and production tracking. [src: webofmicrobes_explorer] It predicts that ingesting it would resolve the no-consumption limitation and increase the organism count 3–5×. [src: webofmicrobes_explorer]
- Proposed next steps: obtain the current WoM dataset from GNPS2 or the Northen lab. [src: webofmicrobes_explorer] Build a GapMind pathway-to-metabolite lookup table from the GapMind documentation. [src: webofmicrobes_explorer] Test whether metabolic output predicts gene essentiality in pseudo3_N2E3 and pseudo13_GW456_L13. [src: webofmicrobes_explorer] Test whether higher E/(E+I) ratios associate with more open pangenomes or more accessory genes. [src: webofmicrobes_explorer] Re-run data/wom_ingest/ when newer WoM data arrive. [src: webofmicrobes_explorer]

## Slots Into

- [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]]: the 2018 snapshot has no organism consumption action. [src: webofmicrobes_explorer]
- [[concepts/compound-identifier-ambiguity-in-linking-metabolites-to-metabolic-models]]: formula matches expand 1:8.4 on average, and 31.5% of compounds are unmatched. [src: webofmicrobes_explorer]
- [[concepts/matching-exometabolite-profiles-to-gene-fitness-experiments]]: 19 metabolites of FW300-N2E3 link to FB conditions. [src: webofmicrobes_explorer]
- [[concepts/linking-exometabolic-phenotypes-to-pangenome-gene-content]]: novelty rate is proposed as a phenotype, and pangenome context exists for all genera. [src: webofmicrobes_explorer]
- [[concepts/taxonomic-and-single-laboratory-coverage-limits-of-exometabolomic-data]]: the data are small and from a single laboratory. [src: webofmicrobes_explorer]
