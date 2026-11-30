---
type: "Concept"
description: "Covers short-term temporal versus spatial and filter-size variation in groundwater communities, and the lack of temporal replication in sediments."
sources: ["summaries/discoveries.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/lab_field_ecology__REPORT.md"]
---
# Temporal stability of groundwater communities

Short-term temporal variation in Subsurface Observatory (SSO) groundwater communities is small next to spatial variation. Over 9 days, well identity explained far more community variation than sampling date. [src: discoveries, enigma_sso_asv_ecology] The evidence is one 5-well, two-date comparison. Sediments have no temporal replication at all. [src: enigma_sso_asv_ecology] See the [[summaries/enigma_sso_asv_ecology__REPORT|enigma_sso_asv_ecology summary]] and the [[summaries/discoveries|discoveries digest]].

## Literature Context

The candidate papers come from other habitats: geothermal springs, rivers and the hyporheic zone. None of them studies groundwater communities at a contaminated subsurface site. They give indirect context on how temporal and spatial structure trade off in aquatic microbial communities.

A 34-month study of 115 water column samples from 31 geothermal ecosystems found that community abundances changed more readily than composition. A substantial physicochemical disturbance was needed to shift community structure at the phylum level, and communities returned to their pre-disturbance state once conditions re-established [PMID 37020721](https://pubmed.ncbi.nlm.nih.gov/37020721/). In the Dunk River watershed, a metagenomic study of four tributaries found no significant spatial variation in taxonomic composition, and temporal factors were the main identifiable driver. Even so, a substantial majority of the variance was unexplained, which the authors attribute to stochasticity in open riverine systems. The authors suggest that mass effects from water dispersal may override local selection [PMID 42971771](https://pubmed.ncbi.nlm.nih.gov/42971771/). In the Ciliwung River, dry-season groundwater was tightly coupled to the river. Contamination hotspots were more active in the wet season, when hydrological connectivity was higher, so contaminant pathways and microbial source signals varied with season [PMID 31125752](https://pubmed.ncbi.nlm.nih.gov/31125752/). In the hyporheic zone, groundwater-surface water mixing shifted ecological assembly from stochastic to deterministic processes [PMID 27052662](https://pubmed.ncbi.nlm.nih.gov/27052662/).

The corpus finding is that well identity explained R² = 49.9% (p = 0.001) of groundwater community variation at the Subsurface Observatory, while date explained R² = 0.8% (p = 0.998). This rests on one two-date comparison, 9 days apart, at 5 wells. The result is consistent with the geothermal finding that communities are resilient and stable when conditions persist [PMID 37020721](https://pubmed.ncbi.nlm.nih.gov/37020721/). It is also consistent with the idea that persistent environmental conditions drive deterministic structure [PMID 27052662](https://pubmed.ncbi.nlm.nih.gov/27052662/). It differs from the Dunk River results, where space was weak and time was the main identifiable driver [PMID 42971771](https://pubmed.ncbi.nlm.nih.gov/42971771/). That contrast may reflect the open, mixed nature of rivers compared with isolated wells, but this is a hypothesis and the corpus did not test it.

The corpus's reading of the stability as persistent plume-maintained geochemistry is an interpretation, not a direct test. The geothermal study covered 34 months, and the Ciliwung study found seasonal shifts in contamination pathways [PMID 31125752](https://pubmed.ncbi.nlm.nih.gov/31125752/). Both suggest that a 9-day window may miss seasonal change. The corpus's lack of temporal replication in sediments, and its 18-month offset between sediment and groundwater sampling, has no counterpart in these papers. That gap is novel to this corpus and is not addressed by the candidate literature.

## Groundwater stability over 9 days

Groundwater communities at 5 wells sampled 9 days apart (Sep 9 vs Sep 18, 2024) showed short-term stability. [src: enigma_sso_asv_ecology] Well explained R² = 49.9% and date explained R² = 0.8% over 9 days. The discoveries digest gives the same figures as the enigma_sso_asv_ecology report. [src: discoveries, enigma_sso_asv_ecology]

| Term | R² | p | Reading |
|---|---|---|---|
| Well | 49.9% | 0.001 | Spatial identity dominates [src: enigma_sso_asv_ecology] |
| Depth (SZ) | 2.5% | 0.430 | SZ1 vs SZ2 minor effect in groundwater [src: enigma_sso_asv_ecology] |
| Date | 0.8% | 0.998 | No detectable temporal change [src: enigma_sso_asv_ecology] |

The variation hierarchy ran temporal (median Bray-Curtis, BC, = 0.351) < filter (0.750) < spatial (0.917). The report says this confirms that spatial patterns are stable at the 9-day scale. [src: enigma_sso_asv_ecology] See [[concepts/attached-versus-planktonic-communities-in-groundwater-and-sediment]] for the attached versus planktonic contrast.

A [[entities/mantel-test]] between the date-1 and date-2 distance matrices gave ρ = 0.867 (p = 0.001). Which wells resemble each other was nearly identical on both dates. [src: enigma_sso_asv_ecology]

## Interpretation

The report reads the stability as consistent with long-term monitoring at contaminated aquifers, where communities varied over time but stayed distinctive from well to well. It takes the result to support persistent geochemical conditions over stochastic assembly. It also says the stability strengthens the plume model, because the spatial patterns reflect persistent environmental structure and not transient fluctuations. This is the report's interpretation, not a separate test. [src: enigma_sso_asv_ecology] See [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure]] and [[concepts/meter-scale-spatial-structure-and-distance-decay-of-subsurface-communities]].

## Limits: sediments and time

Sediment cores were collected once per well (Feb-Mar 2023), so sediment has no within-well temporal replication. A single core event cannot show plume dynamics or the community response over time. [src: enigma_sso_asv_ecology]

Sediment cores and groundwater (Sep 2024) were collected 18 months apart. Seasonal or plume dynamics could confound the comparison. This offset confounds material type with time, so cross-material temporal comparisons need this caveat. [src: enigma_sso_asv_ecology]

The [[summaries/lab_field_ecology__REPORT|lab_field_ecology]] report adds two caveats. Geochemistry measurements are snapshots, while community composition reflects historical conditions and colonization history. Its community data also aggregated multiple communities per sample, including different filter sizes and replicates. [src: lab_field_ecology] Compare [[concepts/ecological-memory-and-historical-contingency-in-serially-passaged-communities]].

## Open Directions

- Resample the same wells over months to years. This would show whether the 9-day stability, from only 5 wells and two dates, holds across seasons and plume movement.
- Collect repeated sediment cores from the same wells. This would give the within-well temporal replication that is currently missing.
- Sample sediment and groundwater in the same campaign. This would separate material type from the 18-month time offset.
- Pair each sampling date with fresh geochemistry. This would test whether snapshot chemistry explains composition or whether historical colonization matters.
