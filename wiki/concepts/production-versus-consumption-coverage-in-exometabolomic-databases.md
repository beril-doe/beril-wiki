---
type: "Concept"
description: "How exometabolomic action codes distinguish de novo production, amplification, detection and no change, what the 2018 snapshot lacks (consumption), and what that blocks; stops short of gene-level interpretation."
sources: ["summaries/discoveries.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pitfalls.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Production versus consumption coverage in exometabolomic databases

Exometabolomic action codes in Web of Microbes (WoM) separate de novo production (Emerged), amplification (Increased), no change and, for the control, detection. The 2018 snapshot has no organism consumption action, so it records production but not consumption, and that blocks consumption-based analyses. [src: discoveries, webofmicrobes_explorer] The same action-code and missing-consumption findings appear in the discoveries digest, the pitfalls digest and the webofmicrobes_explorer report. See [[entities/web-of-microbes]].

## How the action codes work

Codes mean different things for the control and for organisms, so the actor must be known before a code is read. [src: pitfalls, webofmicrobes_explorer]

- Organism E (Emerged): the metabolite was absent from the control medium and is now detected, read as de novo biosynthesis. [src: discoveries] The snapshot has 1,155 such observations. [src: webofmicrobes_explorer]
- Organism I (Increased): the metabolite was present in the control and its level rose. [src: discoveries] There are 1,338 such observations. [src: webofmicrobes_explorer]
- Organism N: no significant change, 7,509 observations. [src: webofmicrobes_explorer]
- Control ("The Environment") D means Detected in medium, with 742 observations. [src: discoveries, webofmicrobes_explorer] Control N means Not detected, with 1,023 observations. [src: discoveries, webofmicrobes_explorer]

E and I never overlap, with zero overlap across 10,744 observations. [src: discoveries, pitfalls, webofmicrobes_explorer] The E/I distinction was not prominently documented and had to be decoded by exploring the data. [src: webofmicrobes_explorer] A raw `SELECT action` returns these codes, not a binary produced/consumed label. [src: pitfalls]

## Defining "produced"

Two analyses (NB02 and NB08 in genotype_to_phenotype_enigma) used `produced = action IN ('I', 'E')`. A compound counts as produced if it increased in supernatant or emerged from below the detection limit. Adding N to the produced set makes every strain look like a production generalist and collapses the signal. Dropping E misses genuinely novel production. [src: pitfalls]

## What the E/I split measures

The E/I split gives a "metabolic novelty rate", the share of metabolite changes that are de novo. The report describes a 15–32% range across ENIGMA isolates as a new measure. The fraction varies 2-fold across isolates in R2A medium. [src: webofmicrobes_explorer] See [[entities/r2a-medium]].

| Isolate | I | E | Novelty rate |
|---|---|---|---|
| Pseudomonas GW456-L13 | 49 | 34 | 32.4% [src: webofmicrobes_explorer] |
| Pseudomonas FW507-14TSA | 44 | 33 | 31.4% [src: webofmicrobes_explorer] |
| Pseudomonas FW300-N2A2 | 26 | 32 | 30.5% [src: webofmicrobes_explorer] |
| Acidovorax GW101-3E06 | 48 | 30 | 28.6% [src: webofmicrobes_explorer] |
| Bacillus FW507-8R2A | 39 | 16 | 15.2% [src: webofmicrobes_explorer] |

GW456-L13 is highest and FW507-8R2A lowest. [src: webofmicrobes_explorer] See [[entities/pseudomonas-sp-gw456-l13]].

In FW300-N2E3, Emerged metabolites had slightly more fitness-important genes than Increased ones, with high variance. Only tryptophan reached high confidence as a production-versus-utilization discordance there. [src: fw300_metabolic_consistency] See [[concepts/metabolite-production-versus-utilization-discordance]].

## What the 2018 snapshot lacks

The snapshot has no organism Decreased action. All 742 D observations belong to the control. [src: discoveries, webofmicrobes_explorer] The pitfalls digest says this absence is by design, not a query bug. The same digest lists D as an occasional "decreased" code in the observation field. [src: pitfalls] The 742 D observations are all control rows, though, so this does not supply organism consumption data. [src: discoveries]

The snapshot records only what organisms produce. That prevents testing whether consumed metabolites predict gene essentiality. [src: webofmicrobes_explorer]

Consumption is part of the schema. The Kosina et al. paper describes "decrease" as a valid action, so the export omits it. [src: webofmicrobes_explorer] The dataset is a 2018 frozen snapshot, and newer data live in GNPS2. [src: pitfalls] The Wayback Machine snapshot may not reflect current WoM, and the report expects the GNPS2 version or Northen lab internal datasets to be substantially richer. [src: webofmicrobes_explorer]

### Possible sources of consumption data

The report states that the de Raad et al. (2022) NLDM study tested 110 soil bacteria with full consumption and production tracking. It suggests NLDM likely contains consumption data and may be in the current GNPS2 version of WoM. It predicts that ingesting NLDM would resolve the missing consumption data and increase the organism count 3–5×. This is a prediction, not a result. The report proposes re-running the ingestion pipeline (`data/wom_ingest/`) when newer WoM data are available. That would update `kescience_webofmicrobes` and enable the blocked consumption analyses. [src: webofmicrobes_explorer]

### A contrast: associations drawn from WoM

In genotype_to_phenotype_enigma, univariate per-metabolite correlation recovered 940 gene-metabolite associations across all 62 variable metabolites. Of these, 454 were production and 486 were consumption. These are associations between KEGG orthologs (KOs) and metabolites. The 486 "consumption" associations are KO presence accompanying metabolite consumption or degradation. [src: genotype_to_phenotype_enigma] That differs from the snapshot's action field, which has no organism consumption action. [src: discoveries] The supplied claims do not explain how the two fit together. See [[concepts/gene-metabolite-association-discovery-in-small-exometabolomic-datasets]].

A related caveat from another project: a metabolite pool reflects production minus consumption plus dietary and host inputs. Pool and flux measurements are not interchangeable. [src: ibd_phage_targeting]

## Tensions

- The snapshot has no organism consumption action. [src: discoveries, webofmicrobes_explorer] Yet the genotype_to_phenotype_enigma analysis reports 486 consumption associations. [src: genotype_to_phenotype_enigma]

## Open Directions

- Re-run the WoM ingestion pipeline once newer data exist, then check for organism Decreased actions. This closes the missing-consumption gap.
- Ingest the NLDM dataset, or check GNPS2 for it, and recompute E/I novelty rates on a larger organism set.
- Once consumption exists, test whether consumed metabolites predict gene essentiality.
- Trace how the 486 consumption associations were derived from a snapshot without a consumption action. This would settle the tension above.
