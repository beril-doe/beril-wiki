---
type: "Concept"
description: "Whether prior enrichment history, rather than current carbon source, determines community composition after sequential passaging; stops at the mechanisms behind memory."
sources: ["summaries/lab_field_ecology__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md"]
---
# Ecological memory and historical contingency in serially passaged communities

This page covers whether prior enrichment history, rather than current carbon source, determines community composition after sequential passaging. One controlled lignin enrichment experiment addresses it. Its bacterial data show a strong history effect, and PERMANOVA (permutational multivariate analysis of variance) is significant for both history and current carbon source. Its fungal data show no detectable memory. The evidence comes from 12 Round 2 samples in a single study. [src: lignin_community_enrichment] See [[summaries/lignin_community_enrichment__REPORT]] and [[entities/permanova]].

## Evidence for memory in bacterial communities

The report states that communities with different Round 1 (R1) histories do not converge under identical Round 2 (R2) conditions, and it presents this as direct, quantitative evidence for ecological memory. It describes the study as controlled experimental evidence for ecological memory in lignin-degrading communities using sequential passaging. [src: lignin_community_enrichment]

### Distances

Mean Bray-Curtis distances were larger between communities with different histories than between communities with the same history. [src: lignin_community_enrichment]

| Comparison | Mean Bray-Curtis distance | Report's reading |
|---|---|---|
| L-L vs LC-L (different history, same R2=L) | 0.507 | history signal persists [src: lignin_community_enrichment] |
| L-LC vs LC-LC (different history, same R2=LC) | 0.486 | history signal persists [src: lignin_community_enrichment] |
| L-L vs L-LC (same history=L, different R2) | 0.441 | R2 condition effect [src: lignin_community_enrichment] |
| LC-L vs LC-LC (same history=LC, different R2) | 0.306 | R2 condition effect [src: lignin_community_enrichment] |

The history/R2 ratios were 1.15 for R2=L and 1.59 for R2=LC. The report reads values above 1 as history affecting composition more than current carbon source. The memory index was about 0.50. Communities with different R1 histories kept roughly half of the maximum possible divergence under identical R2 conditions. [src: lignin_community_enrichment]

### PERMANOVA

In the factorial PERMANOVA on the 12 Round 2 bacterial samples, R1 history explained 58.9% of variance (F=14.31, R²=0.589, p=0.002). Current R2 carbon source explained 32.7% (F=4.85, R²=0.327, p=0.018). Both factors are significant, but history explains more. The report calls this design its most statistically powered test. The combined group factor gave F=41.12, R²=0.939, p=0.001. [src: lignin_community_enrichment]

### Retention of taxa

Most Round 1 operational taxonomic units (OTUs) carried into Round 2: 81% in L → L-L and 91% in LC → LC-LC. Core taxa were maintained throughout the passage series. [src: lignin_community_enrichment]

## Null result in fungi

Memory was not statistically detectable in fungal ITS (internal transcribed spacer) communities. R1 history gave F=1.49, R²=0.142, p=0.090, and R2 labile carbon gave F=1.71, R²=0.160, p=0.090. The report says this limits statistical inference for ITS. [src: lignin_community_enrichment] The bacterial finding therefore does not extend to fungi. Related limits on small samples are in [[concepts/small-sample-limits-in-community-amplicon-statistics]].

## Interpretation

The report reads the non-convergence as consistent with priority effects and historical contingency. In its account, a copiotrophic community established by labile carbon in Round 1 resists convergence with lignin-only histories. It relates the result to Hawkes & Keitt (2015), who showed that composition depends on the order and timing of environmental changes. [src: lignin_community_enrichment]

## Tensions

- Deterministic versus history-dependent. The lab_field_ecology report cites Michael et al. (2024), who showed reproducible succession after carbon amendments at Oak Ridge. It reads its uranium-abundance correlations as supporting deterministic geochemical control of composition. [src: lab_field_ecology] The lignin passaging result instead finds that history outweighs current carbon source in bacteria. [src: lignin_community_enrichment] The two reports use different designs: Oak Ridge carbon amendments with uranium-abundance correlations [src: lab_field_ecology], and a controlled sequential-passaging experiment. [src: lignin_community_enrichment] This page does not treat them as directly comparable. Field context is in [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure]].
- Snapshot limits. The lab_field_ecology report notes that snapshot geochemistry may not capture the historical conditions and colonization history reflected in composition. [src: lab_field_ecology] See also [[concepts/temporal-stability-of-groundwater-communities]].

## Open Directions

- Add replicates and more passage rounds to the bacterial design. This would test whether the memory index of about 0.50 decays and whether the n=12 PERMANOVA result is stable.
- Increase fungal sampling or sequencing depth. This would show whether the non-significant ITS result (p=0.090) reflects a lack of power or a lack of memory.
- Track strain-level or functional composition of the retained core taxa. This would test the proposed priority-effect mechanism, in which copiotrophs resist convergence.
- Compare time-resolved field sampling with the geochemical snapshots. This would test whether colonization history explains composition beyond the geochemistry measured at one time.
