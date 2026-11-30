---
type: "Method"
description: "Centered log-ratio transformation with Wilcoxon-type tests, ALDEx2-style, for OTU differential abundance between groups."
sources: ["summaries/ibd_phage_targeting__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md"]
aliases: ["ALDEx2-style CLR differential abundance"]
---
# CLR-based differential abundance analysis

CLR-based differential abundance analysis is the page topic: centered log-ratio transformation with Wilcoxon-type tests, ALDEx2-style, for OTU (operational taxonomic unit) differential abundance between groups. In ibd_phage_targeting, CLR correction recovered depletion that raw tests missed. [src: ibd_phage_targeting] In lignin_community_enrichment, n=3 per group left no individual OTU significant. [src: lignin_community_enrichment]

## Key facts

- The ibd_phage_targeting report cites Gloor et al. (2017), Lin & Peddada (2020) and Tsilimigras & Fodor (2016) for the point that raw Mann-Whitney on relative abundance is systematically biased by the sum-to-constant constraint. [src: ibd_phage_targeting]
- The lignin_community_enrichment report lists NB05_differential_abundance.ipynb as ALDEx2-style CLR + Wilcoxon differential abundance with 5 planned contrasts. [src: lignin_community_enrichment]
- That report expresses effect sizes as CLR differences. [src: lignin_community_enrichment]

See [[summaries/ibd_phage_targeting__REPORT]] and [[summaries/lignin_community_enrichment__REPORT]] for context.

## Compositional-bias test in Crohn's disease data

NB00 of ibd_phage_targeting ran a curated battery of 8 protective and 6 reported-pathobiont species under two methods. One was raw Mann-Whitney on relative abundance. The other was CLR-based Mann-Whitney. The report states that NB00 reproduces the compositional bias directly. [src: ibd_phage_targeting]

CLR correction recovered depletion that the raw test missed. F. prausnitzii, A. muciniphila, R. hominis, L. eligens and A. rectalis each flipped from "n.s." (raw) to "CD↓" (CLR), where CD is Crohn's disease. Roseburia intestinalis showed a sign flip, from raw CD↑ to CLR CD↓. The report says this reproduces the C. scindens artifact pattern on a second species. [src: ibd_phage_targeting]

Reported pathobionts did not change with the method. M. gnavus (R. gnavus), E. bolteae, E. lenta and H. hathewayi were all CD-enriched under both raw and CLR tests. [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]] and [[entities/eggerthella-lenta]].

The report concludes that raw Mann-Whitney mis-directs 4+ of 8 protective species and that CLR correction recovers them. It attributes the under-sensitivity of pooled Mann-Whitney for protective-species depletion to compositional bias plus pooled-cohort heterogeneity. [src: ibd_phage_targeting] For the cohort-pooling side, see [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

As a second-method check, the report uses LinDA (Zhou et al. 2022), which is linear CLR regression with bias correction. It ran this check in NB04c §4. [src: ibd_phage_targeting]

## Small-sample limit in lignin enrichment

With n=3 per group, pairwise Mann-Whitney U tests have a minimum achievable p-value of 0.10. Only 10 permutations are possible for 3 vs 3, so FDR (false discovery rate) corrected significance is impossible for individual OTUs. No individual OTUs reached FDR significance in that analysis. [src: lignin_community_enrichment] See [[concepts/small-sample-limits-in-community-amplicon-statistics]].
