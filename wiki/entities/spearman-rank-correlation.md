---
type: "Method"
description: "Rank-based correlation (including partial correlation controlling covariates and BH-FDR-corrected testing) used to relate continuous variables; stops at Pearson-based and distance-matrix correlation methods."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/alphafold_msa_annotation__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md"]
aliases: ["Spearman", "Spearman BH-FDR", "Spearman correlation", "Spearman correlation with Benjamini–Hochberg FDR", "Spearman partial correlation", "Spearman ρ"]
---
# Spearman rank correlation

This page is about Spearman rank correlation, including partial correlation and Benjamini-Hochberg false discovery rate (BH-FDR) corrected testing. Across the projects below, it relates continuous variables. One large-n correlation is strong: multiple sequence alignment (MSA) depth versus domain hits, ρ = 0.756 across 38,051,842 pairs. [src: alphafold_msa_annotation] In the CAZyme–pangenome analysis, a partial correlation controlling for genome size and genome count dropped the correlation to ρ = 0.101. [src: cazyme_pangenome_ecology]

## Key facts

- The original Acinetobacter baylyi ADP1 analysis uses Spearman correlations for condition-specific flux balance analysis (FBA) flux versus growth rate. [src: adp1_triple_essentiality] See [[summaries/adp1_triple_essentiality__REPORT]].

## Large-scale correlations

The report gives the value as 0.7563. It computed this on the full dataset without subgroup stratification. A one-row file records it. [src: alphafold_msa_annotation] See [[concepts/shallow-alphafold-msa-depth-and-annotation-of-conserved-core-genes]] and [[summaries/alphafold_msa_annotation__REPORT]].

Across n=4,770 species, prophage marker density correlates with antimicrobial resistance (AMR) repertoire breadth (Spearman rho=0.572, p<10^-300). The association persists after controlling for genome count (partial Spearman rho=0.464, p=1.0×10^-253). [src: prophage_amr_comobilization] See [[concepts/prophage-density-and-amr-repertoire-breadth-across-species]].

The ibd_phage_targeting report tests Tier-A pathobiont species against phage families with Spearman ρ in n=630 paired viromics and metaphlan3 samples. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

## Partial correlation and confounding in the CAZyme–pangenome analysis

Controlling for covariates shrank the bacterial CAZyme–openness correlation, and within-phylum results were mixed. [src: cazyme_pangenome_ecology] See [[concepts/pangenome-openness-and-its-correlates]] and [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

Across n = 9,347 species with ≥3 genomes, carbohydrate-active enzyme (CAZyme) density has a modest positive correlation with pangenome cloud fraction (ρ = 0.153, p < 10^-50). Genome count strongly confounds cloud fraction (ρ = 0.913), so much apparent openness reflects sampling effort rather than biology. After partial correlation controlling for genome size and genome count, the CAZyme–cloud-fraction correlation drops to ρ = 0.101. [src: cazyme_pangenome_ecology]

A file holds 10 rows of within-phylum Spearman correlations between total_cazy and cloud_fraction. The per-phylum results give BH-adjusted p-values, and three phyla were significant and seven were not. [src: cazyme_pangenome_ecology]

| Phylum | Species | ρ | BH p | Significant |
|---|---|---|---|---|
| Bacillota_A | 939 | 0.288 | 2.2 × 10^-18 | Yes [src: cazyme_pangenome_ecology] |
| Bacteroidota | 1,618 | 0.147 | 1.3 × 10^-8 | Yes [src: cazyme_pangenome_ecology] |
| Firmicutes_A | 1,625 | 0.105 | 7.8 × 10^-5 | Yes [src: cazyme_pangenome_ecology] |
| Pseudomonadota | 1,689 | −0.013 | 0.74 | No [src: cazyme_pangenome_ecology] |
| Actinomycetota | 385 | −0.094 | 0.13 | No [src: cazyme_pangenome_ecology] |
| Firmicutes | 364 | 0.065 | 0.30 | No [src: cazyme_pangenome_ecology] |
| Actinobacteriota | 335 | 0.071 | 0.30 | No [src: cazyme_pangenome_ecology] |
| Thermoplasmatota | 289 | 0.112 | 0.13 | No [src: cazyme_pangenome_ecology] |
| Bacillota | 238 | 0.022 | 0.74 | No [src: cazyme_pangenome_ecology] |
| Verrucomicrobiota | 215 | −0.024 | 0.74 | No [src: cazyme_pangenome_ecology] |

See [[summaries/cazyme_pangenome_ecology__REPORT]], [[entities/bacillota-a]], [[entities/bacteroidota]] and [[entities/pseudomonadota]].

## BH-FDR across amino acid pathways (NMDC)

In the NMDC community analysis, 11 of 13 testable amino acid biosynthesis pathways (85%) had negative Spearman correlations between community pathway completeness and ambient amino acid metabolite intensity. The report says this is the direction predicted by the Black Queen Hypothesis. A results file holds Spearman r, p and BH-FDR q for 15 pathways, 13 testable and 2 skipped (gln n=4, pro n=9). [src: nmdc_community_metabolic_ecology] See [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]], [[concepts/gene-loss-and-black-queen-hypothesis-tests]] and [[summaries/nmdc_community_metabolic_ecology__REPORT]].

| Pathway | n | r | p | q (BH) | Significant after FDR |
|---|---|---|---|---|---|
| leu | 62 | −0.390 | 0.002 | 0.022 | Yes [src: nmdc_community_metabolic_ecology] |
| arg | 80 | −0.297 | 0.007 | 0.049 | Yes [src: nmdc_community_metabolic_ecology] |
| met | 18 | −0.496 | 0.036 | 0.117 | No [src: nmdc_community_metabolic_ecology] |
| trp | 44 | −0.294 | 0.052 | 0.136 | No [src: nmdc_community_metabolic_ecology] |
| thr | 23 | −0.271 | 0.211 | 0.393 | No [src: nmdc_community_metabolic_ecology] |
| phe | 88 | −0.159 | 0.140 | 0.303 | No [src: nmdc_community_metabolic_ecology] |
| val | 54 | −0.151 | 0.275 | 0.446 | No [src: nmdc_community_metabolic_ecology] |
| ser | 59 | −0.061 | 0.645 | 0.762 | No [src: nmdc_community_metabolic_ecology] |
| asn | 73 | −0.061 | 0.610 | 0.762 | No [src: nmdc_community_metabolic_ecology] |
| ile | 18 | −0.057 | 0.823 | 0.823 | No [src: nmdc_community_metabolic_ecology] |
| chorismate | 65 | −0.038 | 0.765 | 0.823 | No [src: nmdc_community_metabolic_ecology] |
| gly | 114 | +0.081 | 0.389 | 0.562 | No [src: nmdc_community_metabolic_ecology] |
| tyr | 26 | +0.419 | 0.033 | 0.117 | No [src: nmdc_community_metabolic_ecology] |

Related pages: [[entities/leucine-biosynthesis]], [[entities/arginine]], [[entities/tyrosine-biosynthesis]].

## Exploratory and null results (ENIGMA)

The ENIGMA contamination analysis reports several Spearman tests, some nominally significant in subsets and several non-significant. [src: enigma_contamination_functional_potential] See [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential]] and [[concepts/robustness-of-exploratory-associations-to-coverage-fraction-and-site-covariate-specification]].

- In the high-coverage subset (mapped_abundance_fraction >= 0.25), site_defense_score had Spearman p = 0.0207 (relaxed) and 0.00980 (strict). [src: enigma_contamination_functional_potential]
- The exploratory strict_single_clade high-coverage site_stress_score test gave rho = 0.2489, p = 0.0407. [src: enigma_contamination_functional_potential]
- Within-fraction defense tests were non-significant in relaxed_all_clades (p = 0.767 at 0.2 micron, p = 0.898 at 10 micron). [src: enigma_contamination_functional_potential] They were also non-significant in strict_single_clade (p = 0.780 at 0.2 micron, p = 0.793 at 10 micron). [src: enigma_contamination_functional_potential]
- The species-proxy site_defense_score trend was positive but non-significant (rho = 0.169, Spearman p = 0.081). [src: enigma_contamination_functional_potential]
- The predeclared relaxed_all_clades test stayed non-significant (rho = 0.0587, 95% bootstrap confidence interval [-0.128, 0.250], p = 0.546, FDR q = 0.862). [src: enigma_contamination_functional_potential]
- The predeclared strict_single_clade test also stayed non-significant (rho = 0.0682, 95% bootstrap CI [-0.111, 0.253], p = 0.483, FDR q = 0.849). [src: enigma_contamination_functional_potential]

See [[summaries/enigma_contamination_functional_potential__REPORT]].

## Confounded cross-study correlation (NMDC eukaryotic fraction)

Across NMDC studies, measured depth correlates negatively with eukaryotic fraction (ρ = −0.29, p=5.2×10⁻⁷, n=292 runs with measured depth). Shallower samples carry more eukaryotic DNA. The report calls this suggestive only. It is not batch-controlled, the measured-depth runs come from a handful of non-soil studies, and the dominant NEON soil study records no depth. [src: euk_in_prok_correlates] See [[concepts/sources-and-prevalence-of-eukaryotic-contamination-in-prokaryote-targeted-metagenomes]] and [[summaries/euk_in_prok_correlates__REPORT]].

## Open Directions

- Run partial Spearman controlling for genome count in other pangenome associations, since the CAZyme result shows large apparent correlations can mostly reflect sampling effort.
- Re-estimate the NMDC depth–eukaryote association within individual studies, where batch is fixed.
- Test whether the two FDR-significant NMDC pathways (leucine, arginine) hold with more samples for low-n pathways such as methionine.
