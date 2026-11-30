---
type: "Concept"
description: "Whether per-megabase density of metal-processing genes predicts how broad a genus's habitat range is, across domains, datasets and sensitivity analyses; stops at mechanism and at the streamlining baseline discussed elsewhere."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
---
# Metal-gene density and ecological niche breadth

Across 1,574 bacterial genera, per-megabase density of metal-processing genes is negatively associated with genus niche breadth, and the pre-registered hypothesis H1 (β < 0) is confirmed. Density explains only a small fraction of niche-breadth variance (r² = 0.046). Replication is uneven: archaea and an Australia-only panel are not significant. [src: comprehensive_metal_ecology] A second report uses a different predictor, metal type diversity, rather than gene density. [src: microbeatlas_metal_ecology] This page stops at mechanism and at the streamlining baseline (see [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]]).

## Primary result in bacteria

In 1,574 genera matched across the GTDB phylogeny and global MGnify MAG (metagenome assembled genomes) data, Tier 1+2 metal-gene KO (KEGG ortholog) density per Mb was negatively associated with standardised Levins' niche breadth. The fit was β = −0.021, SE (standard error) = 0.0037, t = −5.63, p = 2.1×10⁻⁸, FDR (false discovery rate) joint p = 6.4×10⁻⁸, Pagel's λ = 0.757, ΔAIC = −29.4 and r² = 0.046. The confirmatory table lists the same test as significant, with 140 KOs. The result survived correction for genome size, GC content, isolation source and dominant biome. [src: comprehensive_metal_ecology] See [[entities/levins-niche-breadth]] and [[entities/phylogenetic-generalized-least-squares]].

The report reads λ = 0.757 as meaning shared ancestry partly, but not entirely, explains the relationship. It also stresses that r² = 0.046 is small, and that ecological breadth is multidimensionally determined. [src: comprehensive_metal_ecology]

## Sensitivity analyses

Most sensitivity checks keep the negative sign. The report states that 6/7 of 8 pre-specified sensitivity analyses directionally confirm H1 (all β < 0, 5 significant at p < 0.05). Its p-values are raw, with one test per check and no within-family multiplicity correction. [src: comprehensive_metal_ecology]

| Check | β | raw p | Note |
|---|---|---|---|
| Primary Tier 1+2, 140 KOs, 1,574 genera | −0.021 | 2.1×10⁻⁸ | significant [src: comprehensive_metal_ecology] |
| All non-ambiguous KOs (T1.4), 444 KOs, 1,073 genera | −0.027 | 5.0×10⁻⁸ | significant [src: comprehensive_metal_ecology] |
| BacMet-only KOs (T1.5), 188 KOs, 1,073 genera | −0.011 | 0.050 | borderline [src: comprehensive_metal_ecology] |
| λ = 0 (OLS, ordinary least squares) | −0.032 | ≈0 | stronger [src: comprehensive_metal_ecology] |
| λ = 1 (Brownian) | −0.018 | 3.7×10⁻⁶ | consistent [src: comprehensive_metal_ecology] |
| min n = 50/150 | −0.021 | 2.1×10⁻⁸ | the two checks are identical [src: comprehensive_metal_ecology] |
| Raw Levins' B | −0.286 | 1.1×10⁻¹¹ | stronger [src: comprehensive_metal_ecology] |
| Northern hemisphere | −0.030 | 3.2×10⁻⁶ | stronger [src: comprehensive_metal_ecology] |
| Soil-restricted | −0.033 | 0.007 | stronger [src: comprehensive_metal_ecology] |
| Archaea, min n = 5 | −0.018 | 0.084 | underpowered [src: comprehensive_metal_ecology] |
| Australia only | −0.002 | 0.755 | directionally yes, null [src: comprehensive_metal_ecology] |

The report concludes that the λ = 0 and λ = 1 results show the signal is not an artefact of one phylogenetic correction assumption. The BacMet-only set is only borderline, so the signal depends partly on which KO set defines metal genes. [src: comprehensive_metal_ecology]

## Replication limits

Replication outside the primary bacterial set is weak. See also [[concepts/robustness-and-replication-of-niche-breadth-associations]].

- **Archaea (P2):** n = 95, λ = 0.726, β = −0.014, raw p = 0.119, joint-FDR p = 0.178. This is non-significant but directionally consistent. [src: comprehensive_metal_ecology] The report suggests low power with a small effect size is the likely cause. [src: comprehensive_metal_ecology] See [[concepts/statistical-power-and-database-coverage-gap-for-archaeal-trait-analyses]].
- **Australia (NGSA, P3):** n = 482, λ = 0.346, β = −0.002, p = 0.755. [src: comprehensive_metal_ecology] The report says this reduces confidence in universality of the soil-concentration predictor. [src: comprehensive_metal_ecology]
- **Australia density analysis (P5):** n = 482, β = −0.052, p = 2.2×10⁻¹⁵, partial R² = 0.194, λ = 0.734. [src: comprehensive_metal_ecology] It is not an independent replication, because the 482 genera are a subset of P1 and the predictor is identical. [src: comprehensive_metal_ecology] The larger β reflects the Proteobacteria-enriched genus panel. [src: comprehensive_metal_ecology]
- **EMP (Earth Microbiome Project) 16S, EMPO-2 niche breadth:** n = 539, β = −0.019, p = 0.099. This is non-significant but directionally consistent. [src: comprehensive_metal_ecology]
- **ENIGMA FRC:** 29 MAGs from 3 wells gave ρ = −0.41 (burden), p = 0.029. The report classes it as uninformative because of a data coverage failure. [src: comprehensive_metal_ecology] See [[entities/enigma]].
- **BacDive:** the culture-based geographic niche breadth replication is still pending execution. [src: comprehensive_metal_ecology]

## Direction of causation

An exploratory inverse PGLS (NB27) reversed the prediction. Niche-range breadth positively predicted per-Mb metal-gene density; n_biomes had β = 0.215, p ≈ 0. All niche-range predictors were positive. The summary also lists temperature and metal range as positive, mean concentrations as weak, and multi R² = 0.063. The report says this needs confirmatory pre-registration before further inference. [src: comprehensive_metal_ecology] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

## Pre-registration status

Findings 1–8 and 10–11 were fully pre-specified with directional hypotheses and decision rules before data inspection. Finding 9 and all NB17–NB24 exploratory analyses were designed after P1 was seen. They inform mechanism only and cannot shift the H1 classification. [src: comprehensive_metal_ecology]

## Novelty and a related predictor

The report's literature search found no paper that correlates per-Mb metal-gene KO density across prokaryotic genera with standardised Levins' B using phylogenetic control. The closest work, Leu et al. (2022), examined transporter presence/absence by ocean lifestyle without per-Mb densities or PGLS. The report says earlier studies focused on contaminated sites or within-species strains. [src: comprehensive_metal_ecology]

A separate report used metal type diversity from AMRFinderPlus pangenome annotations across 6,789 GTDB species, against MicrobeAtlas niche breadth. There, metal type diversity, not gene count or core fraction, predicted niche breadth. The report reads this as breadth rather than depth of the repertoire being linked to versatility, which it compares with other stress domains. Niche breadth and habitat range were more phylogenetically conserved than metal AMR (antimicrobial resistance) traits (λ_niche ≈ 0.79–0.91 vs λ_AMR ≈ 0.26–0.44). Genus-level aggregation is a proxy, since a genus can look broad because its species occupy different habitats. [src: microbeatlas_metal_ecology] See [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].

## Tensions

- Density and type diversity are different predictors. Density per Mb is negatively associated with breadth [src: comprehensive_metal_ecology], while the other report finds that metal type diversity predicts breadth and that gene count does not. [src: microbeatlas_metal_ecology]
- The primary density result is significant [src: comprehensive_metal_ecology], while the Australia-only NGSA test is near zero [src: comprehensive_metal_ecology], and the P5 density analysis on the same genera is strongly significant. [src: comprehensive_metal_ecology] P5 is not independent of P1. [src: comprehensive_metal_ecology]

## Open Directions

- Pre-register and run the inverse PGLS (niche breadth predicting metal density) on a held-out genus set, to settle the direction of the association.
- Re-test archaea with more genera, or with a pooled power calculation, to see whether β ≈ −0.014 is real or underpowered.
- Compare the BacMet-only and all-non-ambiguous KO sets with explicit multiplicity control, to explain why the sets differ in strength.
- Complete the BacDive culture-based niche breadth replication, which is still pending.
- Test density and metal type diversity together in one PGLS on the same genera, to separate the two predictors.
