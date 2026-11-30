---
type: "Organism"
description: "Bile-acid 7α-dehydroxylating gut bacterium whose Crohn's disease enrichment was falsely called in pooled analysis."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pitfalls.md"]
aliases: ["C. scindens"]
---
# Clostridium scindens

*Clostridium scindens* (also *C. scindens*) is a bile-acid 7α-dehydroxylating gut bacterium. In the ibd_phage_targeting project, its Crohn's disease (CD) enrichment was first called from pooled analysis. The project then retracted H2c, the claim that within-ecotype stratification resolved the resulting paradox. A confound-free within-substudy analysis confirmed the CD enrichment. [src: discoveries, ibd_phage_targeting] The evidence comes from one project and its digests, not from independent reports.

## Key facts

- The digest describes *C. scindens* as a protective species. It makes secondary bile acids by 7α-dehydroxylation, activates TGR5, has ~79 % prevalence in healthy individuals and inhibits *C. difficile*. [src: discoveries]
- The *bai* operon mechanism of 7α-dehydroxylation is established in *Clostridium scindens*-like bacteria. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]].
- *C. scindens* fails the NB05 protective-analog exclusion because it is on the curated protective list. [src: ibd_phage_targeting]

## The pooled enrichment call

A preliminary pooled Mann-Whitney differential-abundance analysis called *C. scindens* CD-enriched at log₂FC +2.67. This contradicted its protective role. [src: discoveries, ibd_phage_targeting]

The report considered three explanations: a compositional artifact, strain heterogeneity and ecotype mixing in the pooled analysis. [src: ibd_phage_targeting] The digest gives these mechanisms:
- Loss of Ruminococcaceae in severe patients inflates the relative abundance of surviving *C. scindens*. [src: discoveries]
- Not all strains carry the *bai* operon, so species presence does not mean functional presence. [src: discoveries]
- Pooled analysis averages across patient subgroups with different microbiomes. [src: discoveries]

The digest proposed compositional-aware differential abundance (ANCOM-BC, MaAsLin2 or LinDA) within patient ecotypes as the fix. [src: discoveries]

In NB00, *C. scindens* stayed CD-enriched under both methods tested (raw log₂FC +5.66; CLR Δ +1.25). The report concluded that compositional correction alone is insufficient and that strain heterogeneity and ecotype mixing remained possible. CLR is the centered log-ratio. [src: ibd_phage_targeting]

## Retraction of the paradox resolution

NB04 had called *C. scindens* nonsignificant within both ecotypes. This was the basis of its "paradox resolved" claim (H2c). [src: pitfalls] The report retracts H2c. The nonsignificant call came from feature leakage: samples were clustered on taxon abundances, then the same taxa were tested within clusters. [src: ibd_phage_targeting] The pitfalls digest calls it a self-selection effect. [src: pitfalls] See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

Two analyses replaced it:
- **Within-substudy meta-analysis (NB04c).** In the confound-free within-IBD-substudy CD-vs-nonIBD meta-analysis, *C. scindens* is CD↑ with pooled CLR-Δ +1.18, FDR 1e-8 and 4/4 sign concordance across sub-studies. [src: ibd_phage_targeting] The digest says this directly contradicted H2c. [src: discoveries] FDR is the false discovery rate.
- **Leave-one-species-out refit.** *C. scindens* is CD↑ within both E1 and E3 once it is excluded from the clustering input. [src: discoveries, ibd_phage_targeting] The intervals are E1 CI +0.68, +0.87 and E3 CI +1.13, +1.71. [src: pitfalls] The report states that NB04's nonsignificant result within both ecotypes is contradicted. [src: ibd_phage_targeting]

The report's reading is that this is not a paradox. It attributes the enrichment to *C. scindens* being more prevalent in the IBD-cohort source studies than in the healthy-cohort source studies in cMD. This is the report's explanation, not a separately tested result. The within-substudy design controls the nesting of healthy-cohort versus IBD-cohort studies in cMD. [src: ibd_phage_targeting]

## Open Directions

- Test whether *bai*-operon carriage differs between CD and non-IBD strains, using strain-level genomes. This would address the strain-heterogeneity explanation.
- Run ANCOM-BC, MaAsLin2 or LinDA within substudies to check that the +1.18 CLR-Δ holds under compositional-aware methods.
- Compare *C. scindens* prevalence by source study to test the report's prevalence explanation directly.
