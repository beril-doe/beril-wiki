---
type: "Method"
description: "Phylogeny-aware regression proposed to remove phylogenetic signal before testing phenotype–metal associations."
sources: ["summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
aliases: ["PGLS", "Pagel's lambda", "Pagel's λ", "phylogenetic signal λ"]
---
# Phylogenetic generalized least squares

PGLS (phylogenetic generalized least squares) is a phylogeny-aware regression proposed to remove phylogenetic signal before testing phenotype–metal associations. [src: bacdive_phenotype_metal_tolerance] Two reports applied it to niche breadth. One tested metal-gene density and one tested metal type diversity, and each found a significant association after phylogenetic correction. [src: comprehensive_metal_ecology, microbeatlas_metal_ecology] The other uses are proposals or preliminary results. [src: metal_cross_resistance, pseudomonas_carbon_ecology, soil_metal_functional_genomics]

## Key facts

- PGLS is fitted jointly with λ by maximum likelihood, using ape::gls and nlme::corPagel. Data are sorted to tree$tip.label order before fitting. [src: microbeatlas_metal_ecology]
- λ = 0 means no phylogenetic signal (environmentally structured). λ = 1 means Brownian motion evolution (fully phylogenetically structured). [src: microbeatlas_metal_ecology]
- Pagel's λ was computed with phytools::phylosig(method='lambda', test=TRUE) against GTDB r214 genus-representative trees. [src: microbeatlas_metal_ecology]
- A unit test with synthetic data (λ = 0.8, β = 0.05) and scrambled rows passes. Sorted PGLS recovers the correct λ and β within tolerance, and unsorted PGLS fails. [src: microbeatlas_metal_ecology]

## Metal-gene density and niche breadth

In 1,574 bacterial genera matched across the GTDB phylogeny and global MGnify MAG (metagenome assembled genome) data, per-Mb Tier 1+2 metal-gene KO (KEGG ortholog) density was negatively associated with standardised Levins' niche breadth. The estimates were β = −0.021, SE = 0.0037, t = −5.63, p = 2.1×10⁻⁸, FDR (false discovery rate) joint p = 6.4×10⁻⁸, Pagel's λ = 0.757, ΔAIC = −29.4 and r² = 0.046. The baseline conditional model gave β = −0.0207 and p = 2.1×10⁻⁸. [src: comprehensive_metal_ecology]

The association persisted under λ = 0 ordinary least squares (OLS; β = −0.032, p ≈ 0). It also persisted under λ = 1 Brownian motion (β = −0.018, p = 3.7×10⁻⁶). The report reads this as showing the result is not an artefact of one phylogenetic correction assumption. [src: comprehensive_metal_ecology]

The same report found lower λ for pH niche (0.11–0.20) than for Levins' B_std (0.757). It interprets this as environmental-axis niches being shaped mostly by ecology rather than phylogeny. [src: comprehensive_metal_ecology] See [[concepts/metal-gene-density-and-ecological-niche-breadth]].

## MicrobeAtlas bacterial genera

In the MicrobeAtlas analysis, the PGLS subset was 606 bacterial genera with ≥ 3 OTUs (operational taxonomic units). They were present in the GTDB r214 bacterial genus tree and had metal AMR (antimicrobial resistance) data from kbase_ke_pangenome. Predictors were z-scored, with a Bonferroni threshold of p < 0.0083 for 6 simple models. Metal type diversity is an integer count from 1 to 7. The report uses it as a continuous z-scored predictor in a Gaussian PGLS. [src: microbeatlas_metal_ecology]

The simple model of Levins' B_std on metal types gave λ_PGLS = 0.708, β = +0.021, SE = 0.0056, p = 1.5×10⁻⁴ and ΔAIC = −12.4, which meets Bonferroni significance. The PGLS β is the additional covariation left after removing shared ancestry, as estimated by the λ-transformed variance-covariance matrix. Metal type diversity was the only metal AMR predictor to survive Bonferroni correction in the simple models. [src: microbeatlas_metal_ecology]

After BH-FDR (Benjamini-Hochberg false discovery rate) adjustment, both models stayed significant. Simple PGLS gave β = +0.0215 (SE = 0.0056, p = 1.5×10⁻⁴, q = 0.003). Multi-predictor PGLS gave β = +0.0231 (SE = 0.0067, p = 5.5×10⁻⁴, q = 0.004). Both used n = 606 genera. The report states that its pangenome-bias analyses R1 and S4 both use gls() + corPagel PGLS, not OLS. [src: microbeatlas_metal_ecology]

### Standalone versus PGLS λ

Standalone λ for bacterial B_std was 0.787 (NB04). The PGLS-estimated λ was 0.708 (NB05). The report calls the difference, Δλ = 0.079, expected and informative. [src: microbeatlas_metal_ecology]

- Standalone λ is the phylogenetic signal in B_std with no predictor. It measures how much of the total variance Brownian-motion phylogenetic covariance explains. [src: microbeatlas_metal_ecology]
- PGLS λ is the residual signal after removing the variance the predictor explains. [src: microbeatlas_metal_ecology]
- The predictor has its own signal (λ_metal_types = 0.335), so including it removes some phylogenetically structured variance from the residuals. This lowers PGLS λ. [src: microbeatlas_metal_ecology]
- The report reads the drop from 0.787 to 0.708 (a 10% reduction) as metal type diversity accounting for approximately 10% of B_std's phylogenetic covariance. [src: microbeatlas_metal_ecology]
- It reads the residual λ = 0.708 (p ≪ 0.001) as strong remaining signal, which supports the PGLS architecture. [src: microbeatlas_metal_ecology]
- It finds no evidence of model misspecification from the difference. [src: microbeatlas_metal_ecology]

The report calls continuous PGLS on a count predictor standard. It proposes MCMCglmm as future work. [src: microbeatlas_metal_ecology] See [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].

## Other uses and proposals

- A preliminary soil metal report completed its Spearman correlation, db-RDA and PGLS analyses (NB01–NB04). Its NB05 effect size and spatial validation and its NB06 figures are pending. [src: soil_metal_functional_genomics] Its biome-stratified PGLS shows distinct metal-COG relationships in soil, marine and wastewater. The report reads this as environment-specific functional responses rather than a universal resistance programme. [src: soil_metal_functional_genomics]
- The BacDive phenotype report proposes PGLS or phylogenetic PCA (principal component analysis) to formally remove phylogenetic signal before testing phenotype–metal associations. [src: bacdive_phenotype_metal_tolerance] It cites Van Assche & Álvarez for signal values up to λ = 0.98 for chemical sensitivity traits in *Acinetobacter*. [src: bacdive_phenotype_metal_tolerance] See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].
- The metal cross-resistance report proposes PGLS or phylogenetic PCA to control for phylogenetic non-independence in its conservation analysis. [src: metal_cross_resistance] It states that its 28 organisms are not phylogenetically independent. Formal methods such as PGLS or independent contrasts would strengthen the conservation claim. [src: metal_cross_resistance]
- The Pseudomonas carbon report states that its analyses do not explicitly control for phylogenetic non-independence among species. Lifestyle differences within Pseudomonas_E are subtle. [src: pseudomonas_carbon_ecology] It proposes PGLS or phylogenetic logistic regression with the GTDB species tree to test whether lifestyle-pathway associations persist. [src: pseudomonas_carbon_ecology]
