---
type: "Method"
description: "Nonparametric multi-group test across environments or categories, reported with eta-squared effect sizes; does not cover two-group tests or multiple-testing corrections."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md"]
aliases: ["BH-FDR", "KW", "Kruskal-Wallis", "Mann–Whitney"]
---
# Kruskal-Wallis test with eta-squared effect size

This page covers the Kruskal-Wallis test with eta-squared effect size, a nonparametric multi-group test across environments or categories. Five projects use it. Every environment-based test below is highly significant, so effect size and confounding limit the interpretation more than p-values do. The one null result is in the ADP1 study. [src: amr_environmental_resistome, euk_in_prok_correlates, adp1_triple_essentiality]

## Key facts

- The NMDC analysis uses nonparametric tests (Kruskal–Wallis, and Mann–Whitney with Benjamini-Hochberg false discovery rate, BH-FDR) or cross-validated gradient boosting with GroupKFold by study, because of zero inflation and batch structure. [src: euk_in_prok_correlates]
- The CAZyme report keeps its Kruskal-Wallis (KW) results for biome effects in a table of 7 rows, one per CAZy class. [src: cazyme_pangenome_ecology]

## Environment and AMR gene content

KW tests found that every AMR measure differs by environment, but the effects are modest. η² ranged from 0.02 to 0.13, so environment explains 2-13% of variance in AMR composition. The report suggests that phylogeny likely explains much more. [src: amr_environmental_resistome] See [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance]], [[concepts/environment-dependent-resistance-mechanism-composition]] and [[concepts/phylogenetic-confounding-of-environment-amr-associations]].

Clinical species have a median of 5 AMR gene clusters, against 2 for soil, aquatic and host-associated species. Clinical species have 68% accessory (acquired) AMR, against 43% for soil species. [src: amr_environmental_resistome]

| Measure by environment | H | p | η² |
|---|---|---|---|
| AMR count | 781.9 | 9.4×10⁻¹⁶⁷ | 0.056 [src: amr_environmental_resistome] |
| Core AMR % | 506.0 | 4×10⁻¹⁰⁷ | 0.036 [src: amr_environmental_resistome] |
| Metal resistance | 1498.4 | ~0 | 0.107 [src: amr_environmental_resistome] |
| Target modification | 1394.9 | 1.7×10⁻²⁹⁹ | 0.100 [src: amr_environmental_resistome] |
| Efflux | 768.0 | 9.8×10⁻¹⁶⁴ | 0.055 [src: amr_environmental_resistome] |
| Enzymatic inactivation | 266.0 | 2.0×10⁻⁵⁵ | 0.019 [src: amr_environmental_resistome] |

## CAZyme classes across biomes

All 6 non-zero CAZy classes differ across 18 biomes in bacteria (KW, all p < 10^-150 after BH-FDR correction). The effect survives genome-size correction (KW on per-Mbp residuals). It is also significant within all 5 top phyla: Pseudomonadota, Firmicutes_A, Bacteroidota, Bacillota_A and Actinomycetota. CAZy class CL was all zeros and was excluded. [src: cazyme_pangenome_ecology] See [[concepts/biome-level-carbohydrate-active-enzyme-repertoire-differentiation]].

| CAZy class | H | BH-adjusted p |
|---|---|---|
| GT | 12,524 | ≈ 0 [src: cazyme_pangenome_ecology] |
| GH | 7,793 | ≈ 0 [src: cazyme_pangenome_ecology] |
| CB | 7,527 | ≈ 0 [src: cazyme_pangenome_ecology] |
| CE | 2,584 | ≈ 0 [src: cazyme_pangenome_ecology] |
| PL | 893 | 1.1 × 10^-180 [src: cazyme_pangenome_ecology] |
| AA | 767 | 8.3 × 10^-154 [src: cazyme_pangenome_ecology] |

## Eukaryotic fraction in NMDC metagenomes

The eukaryotic fraction differs across sample matrices (KW H=77.8, p=1.3×10⁻¹⁷). All pairwise matrix contrasts are significant after BH-FDR. The report calls this association strong but confounded. [src: euk_in_prok_correlates] See [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]].

Within the NEON soil study, the eukaryotic fraction varies with local vegetation across 11 levels of env_local_scale (H=119.1, p=7.6×10⁻²¹). It also varies across 47 sites (H=310.4, p=2.4×10⁻⁴⁶). [src: euk_in_prok_correlates] See [[concepts/within-study-environmental-drivers-of-eukaryotic-dna-in-soil-metagenomes]].

## Community metabolic completeness across ecosystems

BH-FDR-corrected KW tests found that 17 of 18 amino acid pathways differ in community completeness across ecosystem types (q < 0.05). The largest differences were in glycine (H = 92.98, q = 1.2×10⁻¹⁹), asparagine (H = 66.19, q = 3.8×10⁻¹⁴) and cysteine (H = 62.66, q = 1.5×10⁻¹³). Tyrosine was the only pathway without significant differentiation (q = 0.71). In the ecosystem PCA (principal component analysis), PC1 explained 49.4% of variance (H = 52.98, p < 0.0001). PC2 explained 16.6% (H = 123.74, p < 0.0001). [src: nmdc_community_metabolic_ecology] See [[concepts/ecosystem-differentiation-of-community-metabolic-potential]].

## Null result in ADP1

The Acinetobacter baylyi ADP1 analysis tested flux balance analysis (FBA) class against growth defects with chi-squared and KW tests. The original study used KW to compare growth rate by FBA class. That test was non-significant (H = 1.67, p = 0.43). [src: adp1_triple_essentiality] See [[concepts/metabolic-model-prediction-of-growth-defects-among-dispensable-genes]].
