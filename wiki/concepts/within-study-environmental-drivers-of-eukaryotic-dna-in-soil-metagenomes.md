---
type: "Concept"
description: "Batch-controlled variation of eukaryotic read fraction with vegetation and geography inside a single soil study; stops at one study and does not extend to aquatic or host-associated collections."
sources: ["summaries/env_embedding_explorer__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/harvard_forest_warming__REPORT.md"]
---
# Within-study environmental drivers of eukaryotic DNA in soil metagenomes

Inside one batch-controlled soil study, the share of eukaryotic reads in metagenomes varies strongly with local vegetation and with site. The evidence comes from a single report ([[summaries/euk_in_prok_correlates__REPORT]]) on one NEON soil study, so it does not extend to aquatic or host-associated collections. [src: euk_in_prok_correlates] See also [[entities/nmdc-neon-metagenome-studies]] and [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]].

## Design: restricting to one study

The analysis restricts to the single dominant study, a NEON soil metagenome study with 1,186 runs, one sampling program and constant protocol/batch. Within it, local environment and geography predict eukaryotic fraction with 5-fold R² = +0.17 ± 0.06. The report contrasts this with the cross-study out-of-study R² = −0.30. It reads the +0.17 as a genuine fine-scale environment effect. [src: euk_in_prok_correlates]

## Vegetation

Eukaryotic fraction varies with local vegetation across 11 levels of env_local_scale (Kruskal H=119.1, p=7.6×10⁻²¹). Median fractions are highest in sedge/forb herbaceous soil (23%), then emergent wetland (14%) and dwarf scrub (13%). Evergreen forest has a median of 2%. The fraction is ≈0 in deciduous forest, cropland and pasture. [src: euk_in_prok_correlates]

## Geography

Eukaryotic fraction also varies across 47 sites (Kruskal H=310.4, p=2.4×10⁻⁴⁶). Arctic tundra sites are highest, including Utqiaġvik at 30%. Caribou-Poker Creeks is at 22% and Toolik at 17%. Temperate forests sit at 2–8%. This agrees with the report's own summary that Arctic tundra and herbaceous/wetland soils far exceed temperate forest and cropland. The report interprets this as aboveground photosynthetic input largely setting eukaryotic contamination of soil metagenomes. [src: euk_in_prok_correlates] That is an interpretation, not a tested mechanism.

## Limits

- Depth is not measured in this NEON study (zero non-null depth values). The report's depth association is therefore cross-study and not part of this batch-controlled result. [src: euk_in_prok_correlates]
- Within-study control is not randomized. env_local_scale and geography may track sampling-campaign sub-batches. [src: euk_in_prok_correlates]
- Only one soil study is shown. [src: euk_in_prok_correlates]
- A different soil study, Harvard Forest, offers little environmental contrast. Its abiotic_features are all zeros from an NMDC parsing artifact. Only the +5°C treatment label is available as a contrast. [src: harvard_forest_warming]
- The report proposes extending the within-study design to aquatic and plant-associated NMDC studies, to test whether the vegetation/geography effect generalizes beyond soil. [src: euk_in_prok_correlates]
- In a separate report on environmental embeddings, the distance relationship is strongest below 2,000 km and plateaus above 5,000 km. The report suggests the embeddings capture spatially autocorrelated local climate, vegetation and land use. [src: env_embedding_explorer]

## Open Directions

- Extend the within-study design to the aquatic and plant-associated NMDC studies. This would test whether the vegetation/geography effect generalizes beyond soil.
- Check whether the algal-plastid versus root-fungal source split holds within batch-controlled cohorts.
- Split the NEON study by sampling campaign and re-test vegetation and site effects. This would address the sub-batch confounding.
- Relate site effects to geographic distance using environmental embeddings. This would show at what spatial scale the vegetation effect decays.
