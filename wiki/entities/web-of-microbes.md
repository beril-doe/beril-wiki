---
type: "Dataset"
description: "Curated growth observations across organisms, held as kescience_webofmicrobes."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/discoveries.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/pitfalls.md", "summaries/webofmicrobes_explorer__REPORT.md"]
aliases: ["WoM", "kescience_webofmicrobes"]
---
# Web of Microbes

Web of Microbes (WoM; held as kescience_webofmicrobes) is a curated collection of growth and exometabolomic observations. It holds 10,744 observations across 37 organisms. [src: berdl_data_atlas, webofmicrobes_explorer] It is a small, single-laboratory, 2018 snapshot that records production but not consumption. [src: webofmicrobes_explorer, pitfalls]

## Key facts

- Tables used: observation and organism supply the curated growth observations. [src: berdl_data_atlas] Other analyses also use compound, environment and project. [src: fw300_metabolic_consistency]
- The explorer report uses the kescience_webofmicrobes tables compound, environment, organism, project and observation for metabolite production/excretion profiles, described as exometabolomics data. [src: webofmicrobes_explorer]
- For curated phenotype work, one report recommends kescience_bacdive ([[entities/bacdive]]) for organismal traits and kescience_webofmicrobes for carbon utilization, joined via ncbi_taxon_id. [src: berdl_data_atlas]
- Kosina et al. (2018) introduced WoM with the same data analyzed in the explorer report. [src: webofmicrobes_explorer]
- The explorer report claims the first characterization of WoM in a multi-collection lakehouse context. [src: webofmicrobes_explorer] See [[entities/kbase-data-lakehouse]].
- The snapshot is frozen in 2018, and newer data lives in GNPS2, not here. [src: pitfalls]

## Contents

The 37 organisms come from 5 ENIGMA-funded projects. See [[entities/enigma]]. The generated file data/wom_organisms.csv lists these 37 WoM organisms with observation counts and category labels. [src: webofmicrobes_explorer] The groups are:

- 6 biocrust isolates, with 5,604 observations in BG11 media, the largest data block. [src: webofmicrobes_explorer]
- 4 other isolates: Escherichia coli, Zymomonas, Synechococcus and Microcoleus. [src: webofmicrobes_explorer]
- 10 triculture time-series entries and 2 native microbiome entries. [src: webofmicrobes_explorer]
- 4 theoretical auxotroph predictions and 1 control. [src: webofmicrobes_explorer]

WoM tracks 589 metabolites, of which 332 (56.4%) are unidentified and carry the Unk_ prefix. [src: webofmicrobes_explorer] The pitfalls digest gives ~56% and advises filtering these out for named-metabolite analyses. [src: pitfalls] The report states that 408 metabolites (69.3% of all 589) show at least one change, in a sentence that refers to 257 identified metabolites. The most active compounds are amino acids (glutamine, proline, phenylalanine) and nucleotides (adenine, adenosine, guanine). [src: webofmicrobes_explorer]

Generated tables: wom_compounds.csv has 589 rows, wom_environments.csv has 10 rows, and wom_projects.csv has 5 rows with DOIs. [src: webofmicrobes_explorer]

## Action encoding

WoM uses a 4-action system whose meaning differs between the control and organism entries. [src: webofmicrobes_explorer, pitfalls] Interpreting a code needs the actor, and mixing the two meanings is wrong. [src: pitfalls] The E/I distinction was not prominently documented and had to be decoded from the data. [src: webofmicrobes_explorer]

| Actor | Action | Meaning | Observations |
|---|---|---|---|
| Control ("The Environment") | D | Detected in starting medium [src: discoveries] | 742 [src: webofmicrobes_explorer] |
| Control | N | Not detected [src: discoveries] | 1,023 [src: webofmicrobes_explorer] |
| Organisms | I | Increased (present in control, level went up) [src: discoveries] | 1,338 [src: webofmicrobes_explorer] |
| Organisms | E | Emerged (absent from medium, now detected, de novo production) [src: discoveries] | 1,155 [src: webofmicrobes_explorer] |
| Organisms | N | No significant change | 7,509 [src: webofmicrobes_explorer] |

E and I are mutually exclusive, with zero overlap across all 10,744 observations. [src: discoveries, webofmicrobes_explorer, pitfalls]

### Producing a binary label

A raw action selection does not give a binary produced/consumed label. The genotype_to_phenotype_enigma notebooks NB02 and NB08 define produced as action IN ('I', 'E'). That counts compounds that increased in supernatant or emerged from below the detection limit to reach detection. Including N makes every strain look like a production generalist and collapses the signal. Excluding E misses genuinely novel production. [src: pitfalls]

## Production without consumption

The 2018 snapshot has no Decreased (consumption) action for any organism. All 742 D observations belong to the control, so the database records production but not consumption. [src: discoveries, webofmicrobes_explorer] This is by design, not a query bug. The pitfalls digest also lists D as occasionally meaning decreased in the observation.action field. [src: pitfalls] The explorer report and the discoveries digest state that no organism has such an action. [src: webofmicrobes_explorer, discoveries] See [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]].

## Links to Fitness Browser and ModelSEED

Two WoM organisms are exact strain matches to Fitness Browser (FB) organisms. Pseudomonas sp. FW300-N2E3 matches pseudo3_N2E3, with 5,854 genes and 211 experiments. Pseudomonas sp. GW456-L13 matches pseudo13_GW456_L13, with 5,243 genes and 106 experiments. E. coli BW25113 is the same strain as Keio, which enables direct metabolite-to-gene-fitness linking. [src: discoveries] See [[entities/pseudomonas-fluorescens-fw300-n2e3]], [[entities/pseudomonas-sp-gw456-l13]], [[entities/escherichia-coli]] and [[concepts/matching-exometabolite-profiles-to-gene-fitness-experiments]].

For the matched organisms, FB carbon-source experiments test metabolites that WoM detects as produced, with 109 metabolite-condition name overlaps. [src: discoveries]

Of 257 identified (non-unknown) WoM compounds, 69 match ModelSEED molecules by exact name and 107 by formula. That totals 176 (68.5%), which enables reaction-level annotation for the majority of metabolites. [src: discoveries] See [[concepts/compound-identifier-ambiguity-in-linking-metabolites-to-metabolic-models]].

## Use in downstream projects

### FW300-N2E3 consistency

The full WoM profile for FW300-N2E3 has 105 rows in data/wom_profile.tsv. Cross-database matching started from 58 WoM metabolites, 27 Emerged and 31 Increased. Of these, 21 could be cross-referenced against at least one other database. Among these 21, 17 (81%) were fully concordant, 4 (19%) were partially concordant, and none were fully discordant, with a mean concordance score of 0.94. [src: fw300_metabolic_consistency] See [[concepts/cross-database-concordance-of-metabolite-evidence]].

The WoM measurements used R2A rich medium, whereas FB used minimal medium with single C/N sources. Some WoM metabolites may therefore only be produced on rich media. [src: fw300_metabolic_consistency] See [[entities/r2a-medium]].

### Gene-metabolite association in ENIGMA

The ENIGMA study uses WoM exometabolomics for 6 strains. The data are 630 metabolite observations, with 105 compounds per strain. Multivariate GBDT (gradient boosted decision tree) prediction fails on this set. Univariate per-metabolite correlation succeeds. It recovers 940 mechanistic gene-metabolite associations (454 production, 486 consumption) across all 62 variable metabolites. The features are an FB-cognate set of 156 KOs (KEGG orthologs). These are KOs with significant rich-media fitness in Pseudomonas FB anchors that are also variable across the 6 WoM strains. [src: genotype_to_phenotype_enigma] See [[concepts/gene-metabolite-association-discovery-in-small-exometabolomic-datasets]].

## Limits

The data are small (37 organisms, 5 projects) and come from a single laboratory. See [[concepts/taxonomic-and-single-laboratory-coverage-limits-of-exometabolomic-data]]. The 37 organisms (20 experimental) are too few for statistical analyses across organism groups. [src: webofmicrobes_explorer]
