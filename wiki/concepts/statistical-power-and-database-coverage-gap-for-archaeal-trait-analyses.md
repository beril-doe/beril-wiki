---
type: "Concept"
description: "What can and cannot be concluded about archaea from phylogenetic comparative analyses given few archaeal genera with annotation data; covers power analysis and sampling bias toward cultured lineages."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Statistical power and database coverage gap for archaeal trait analyses

Archaeal trait analyses in this corpus are limited by few genera with annotation data. For the MicrobeAtlas metal-resistance and niche-breadth test, only 48 archaeal genera had the needed data, and the power is 11%. The report warns that this non-significant result is not evidence against an association. [src: microbeatlas_metal_ecology] A second archaeal test, with 95 genera, was also non-significant, and its report suggests low power with a small effect likely explains this. [src: comprehensive_metal_ecology] Evidence is strong for the power problem in the 48-genus test. It is weaker for what archaea would show with more data. For the related bacterial question, see [[concepts/metal-gene-density-and-ecological-niche-breadth]].

## The archaeal tests that were run

The archaeal metal-type PGLS (phylogenetic generalized least squares) used 48 genera with AMR data and gave β = +0.0145, SE = 0.0198, p = 0.467, with BH-FDR (Benjamini-Hochberg false discovery rate) q = 0.548. Its direction matches the bacterial coefficient (+0.0215), but the SE is nearly as large as the estimate (t = 0.73). AMR (antimicrobial resistance) clusters (β = +0.0146, p = 0.488) and core fraction (β = +0.0002, p = 0.991) were also non-significant. [src: microbeatlas_metal_ecology]

The report presents this analysis as a measure of the data gap and not as evidence for or against the hypothesis. It says readers may treat it as a power-analysis appendix and not as a replication. It states that the result is severely underpowered, not negative. [src: microbeatlas_metal_ecology]

A separate report ran an archaeal confirmatory test on the GTDB archaeal tree with 95 genera and 140 KOs (KEGG orthologs). It gave β = −0.014, raw p = 0.119 and joint-FDR p = 0.178, which is non-significant but directionally consistent. Its min n=5 sensitivity check gave β = −0.018 and raw p = 0.084, described as underpowered. That report suggests that low power plus a small effect likely explains the result. [src: comprehensive_metal_ecology] These two archaeal tests differ in data and design, so I do not compare their coefficients.

## Power analysis

The analytical power calculation used a non-central t-distribution. It scaled SE as SE_obs × √(n_obs/n), with β_true = +0.0145 and λ fixed at 0.567. Current power is 11% at α = 0.05. [src: microbeatlas_metal_ecology] The report gives these values, as expected SE, expected t, power at α = 0.05, and power at Bonferroni α = 0.0083:

- n = 48 (current): 0.0198, 0.73, 11%, 3% [src: microbeatlas_metal_ecology]
- n = 100: 0.0137, 1.06, 18%, 6% [src: microbeatlas_metal_ecology]
- n = 200: 0.0097, 1.50, 32%, 12% [src: microbeatlas_metal_ecology]
- n = 300: 0.0079, 1.83, 45%, 21% [src: microbeatlas_metal_ecology]
- n = 400: 0.0069, 2.12, 56%, 30% [src: microbeatlas_metal_ecology]
- n = 600: 0.0056, 2.59, 74%, 48% [src: microbeatlas_metal_ecology]
- n = 800: 0.0048, 3.00, 85%, 64% [src: microbeatlas_metal_ecology]
- n = 1,000: 0.0043, 3.35, 92%, 76% [src: microbeatlas_metal_ecology]

For 80% power, the report requires n ≥ 702 at α = 0.05, or n ≥ 1,084 with Bonferroni correction. The report's own table gives 32% power at n = 200. The report proposes adding environmental metagenome-assembled genomes, particularly Thaumarchaeota, and repeating the PGLS once ≥ 100 archaeal genera have AMR data. [src: microbeatlas_metal_ecology]

## What the data can support

Archaeal phylogenetic signal could be estimated in a larger set of 132 genera. Pagel's λ (tested by likelihood ratio test, LRT) was 0.197 for Levins' B_std (p = 1.1×10⁻⁵) and 0.898 for number of environments (p = 4.6×10⁻¹⁴). Nitrification had λ = 1.000 (p = 2.5×10⁻⁵¹). AMR cluster count, across only 48 genera, had λ ≈ 0 with p = 1.0. The archaeal B_std λ is lower than the bacterial value of 0.787. The report reads this as consistent with phylogenetically sparse, ecologically distinct archaeal genera in 16S amplicon surveys. It cites Jiao et al. (2021) on soil archaeal niche conservatism as support that the signal is real. See [[concepts/phylogenetic-signal-of-gene-content-and-traits]]. The archaeal PGLS remained non-significant after FDR correction (q = 0.55). [src: microbeatlas_metal_ecology]

## Sampling bias toward cultured lineages

The 48 archaeal genera lean toward cultured methanogens, halophiles and thermoacidophiles. They miss environmentally dominant MicrobeAtlas archaea such as Thaumarchaeota and Woesearchaeota. [src: microbeatlas_metal_ecology]

Archaea are also under-represented in other projects. One report acknowledges CPR (candidate phyla radiation) and DPANN under-representation as a substrate constraint. [src: gene_function_ecological_agora] Another has only 40 soil archaeal MAGs (metagenome assembled genomes), too few for its main analysis but enough for a focused per-MAG contrast. [src: neon_mag_functional_discovery] Archaea contribute 55% of truly dark genes, and one report argues that archaeal novelty is underestimated even by the annotation-lag category. [src: truly_dark_genes]

The same bias affects bacteria. UniProt over-represents well-studied organisms such as E. coli, Pseudomonas and Bacillus. [src: alphafold_msa_annotation] BacDive has a culture-collection bias toward Pseudomonadota, so rare Bacillota and Bacteroidota isolates limit power. [src: bacdive_metal_validation] The 48 Fitness Browser organisms are biased toward culturable Proteobacteria. [src: essential_genome] Requiring ≥5 genomes per species cuts a bacterial analysis to 7,323 of 27,690 pangenome species and favors well-sampled, culturable organisms. [src: phage_defense_arsenal] A small number of genera also limits power in the Oak Ridge lab-field comparison. [src: lab_field_ecology] Missing phylogenetic-tree coverage bounds power for plant-association subclades. [src: plant_microbiome_ecotypes] SSO genus-level annotation covers only 21% of reads (65 of 1,038 genera), so process abundances are lower bounds. [src: enigma_sso_asv_ecology] See also [[concepts/cultivation-bias-in-genome-collections-versus-uncultivated-lineages]].

## Open Directions

- Rerun the archaeal PGLS once ≥100 archaeal genera have AMR data, after adding environmental MAGs, especially Thaumarchaeota, to [[entities/kbase-ke-pangenome]]. This would test whether the positive direction holds with less cultured-lineage bias.
- Compare the 95-genus GTDB-tree archaeal test with the 48-genus PGLS on a shared genus set. This would show whether the differences come from the data or the model.
- Report power and effective sample size for each archaeal analysis, so that non-significant results are labelled underpowered rather than negative.
- Quantify how much of MicrobeAtlas archaeal abundance falls in lineages absent from the 48 genera, to size the cultured-lineage bias.
