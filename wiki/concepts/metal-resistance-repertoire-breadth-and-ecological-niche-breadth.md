---
type: "Concept"
description: "Whether genera with more diverse metal-resistance gene repertoires occupy broader ecological ranges after phylogenetic control, and which direction of causation the data allow; stops at robustness checks, which have their own pages."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/t4ss_cazy_environmental_hgt__REPORT.md"]
---
# Metal resistance repertoire breadth and ecological niche breadth

Genera with more diverse metal-resistance repertoires tend to occupy broader ecological ranges after phylogenetic control, but the data cannot say which way causation runs. The main evidence is one analysis of 606 bacterial genera. A separate analysis of 1,574 genera finds a negative sign for a related density metric. [src: comprehensive_metal_ecology] Every association here is correlational. [src: microbeatlas_metal_ecology]

## The positive association with repertoire breadth

The MicrobeAtlas analysis links genus-level metal type diversity, inferred from pangenome AMR (antimicrobial resistance) annotations across 6,789 species, to niche breadth from a 464K-sample 16S atlas. It uses PGLS (phylogenetic generalized least squares) for phylogenetic control. The report states that genera with broader metal type repertoires have broader ranges beyond phylogeny. It also states that the result is robust to genome size, species richness, prevalence filtering, OTU (operational taxonomic unit) abundance filtering, and all 13 environment categories. [src: microbeatlas_metal_ecology]

The raw OLS (ordinary least squares) correlation is modest (r ≈ 0.21). The report attributes this to baseline phylogenetic structure in both variables. The PGLS coefficient is the covariation left after removing shared ancestry. [src: microbeatlas_metal_ecology]

In the simple model, Levins' B_std against z-scored metal types gives n = 606, λ_PGLS = 0.708, β = +0.021, SE = 0.0056, p = 1.5×10⁻⁴ and ΔAIC = −12.4. This meets Bonferroni significance. Under BH-FDR (Benjamini-Hochberg false discovery rate) the simple model gives β = +0.0215 with q = 0.003. The multi-predictor model gives β = +0.0231 with q = 0.004. In that model, metal types give β = +0.023, SE = 0.0067, p = 5.5×10⁻⁴. Adding genome size as a covariate leaves metal type diversity significant (β = +0.022, p = 3.6×10⁻⁴). The report reads this as ruling out genome size as the primary confounder. [src: microbeatlas_metal_ecology]

## Breadth, not depth

Metal type diversity is the only bacterial metal AMR predictor that survives Bonferroni correction in the simple models. [src: microbeatlas_metal_ecology] Its competitors are null:

- AMR cluster count against Levins' B_std: β = +0.010, p = 0.090. [src: microbeatlas_metal_ecology]
- Core fraction against Levins' B_std: β = +0.003, p = 0.523. [src: microbeatlas_metal_ecology]
- In the multi-predictor model, AMR clusters (β = −0.002, p = 0.789) and core fraction (β = +0.006, p = 0.288) are non-significant. [src: microbeatlas_metal_ecology]

The report concludes that breadth of repertoire, not depth (many genes for few metals), is associated with versatility. Genera with many genes for one metal type are not generalists, but genera spanning several resistance families are. It compares this to other stress domains, where breadth of response predicts range. It also says the non-significant cluster count slightly disfavours a simple genome-size-only explanation. [src: microbeatlas_metal_ecology]

One limit applies. Number of environments as the outcome shows no Bonferroni-significant association with any predictor. Metal types give β = −0.007, p = 0.923. AMR clusters give p = 0.290. Core fraction gives p = 0.038, which is not Bonferroni-significant. [src: microbeatlas_metal_ecology]

## A conflicting sign in a related analysis

A different analysis measured metal-gene KO (KEGG ortholog) density per Mb across 1,574 genera. That density negatively predicts standardised Levins' niche breadth (β = −0.021, FDR p = 6.4×10⁻⁸, PGLS λ = 0.757), after correction for genome size, GC content, isolation source and dominant biome. Resistance and detoxification genes (106 KOs) show no association (p = 0.66) in that analysis. [src: comprehensive_metal_ecology] This differs in sign and metric from the diversity result above. The two reports measure different things (density per Mb versus count of distinct metal types), and the claims do not reconcile them. See [[concepts/metal-gene-density-and-ecological-niche-breadth]].

## What direction of causation is possible

The report offers three scenarios and cannot choose among them [src: microbeatlas_metal_ecology]:

1. Metal tolerance enables habitat expansion into chemically diverse environments. [src: microbeatlas_metal_ecology]
2. Ecological generalism enables gene acquisition, through more environments, HGT (horizontal gene transfer) donors and metal concentrations. [src: microbeatlas_metal_ecology]
3. A shared driver, such as genome size, metabolic versatility or biofilm capacity, promotes both. [src: microbeatlas_metal_ecology]

The report names two ways to distinguish these scenarios: time-series genomic data tracking metal resistance and range shifts, or longitudinal metal-enrichment experiments in defined communities. [src: microbeatlas_metal_ecology]

A related AMR atlas suggests, as a hypothesis, that niche breadth enables resistance accumulation. It rests on an AlphaEarth correlation of rho=0.466 between environmental diversity and AMR count. [src: amr_pangenome_atlas] A separate family-level analysis finds within-family environment effects in 20/141 families. That report reads this as ecology acting independently of phylogeny, but it also stresses correlation, not causation. [src: amr_environmental_resistome] Two other reports bear on this. A CAZyme (carbohydrate-active enzyme) study says its data cannot separate environment shaping repertoire from repertoire determining environment. [src: cazyme_pangenome_ecology] A PHB (polyhydroxybutyrate) study found a niche-breadth association that was largely explained by genome size (partial rho = −0.047), with genome size correlating with niche breadth at rho = 0.302. [src: phb_granule_ecology] That is a warning about genome-size confounding, though the metal analysis reports surviving it. [src: microbeatlas_metal_ecology]

The report adds that the association is plausibly a proxy. Environments with multi-metal stress are also complex in redox, salinity and organic carbon, so metal tolerance may mark overall tolerance. It describes the result as consistent with a metabolic versatility hypothesis. It also cites two site-specific studies as consistent: Qi et al. (2022) on generalists as keystones under metal contamination, and Ma et al. (2025) on coastal sediment. Those studies could not tell which variable mattered, gene burden, core resistance or type breadth. [src: microbeatlas_metal_ecology] A separate report links metal resistance enrichment in GT2 (glycosyltransferase family 2) transfer hubs to this hypothesis. [src: t4ss_cazy_environmental_hgt]

## Limits

- The PGLS coefficient is a partial correlation, not a causal estimate. [src: microbeatlas_metal_ecology]
- It reflects inferred niche breadth and inferred tolerance capacity, not confirmed physiology. [src: microbeatlas_metal_ecology]
- Genome-size adjustment does not remove the correlational limit. [src: microbeatlas_metal_ecology]
- A separate report found that simple gene presence/absence does not predict metal tolerance. [src: metal_fitness_atlas]

## Open Directions

- Analyse time-series genomes of metal resistance alongside range shifts, or run longitudinal metal-enrichment experiments on defined communities. This would separate expansion-driven from acquisition-driven scenarios.
- Reconcile the positive type-diversity result with the negative per-Mb KO density result. Compute both metrics on the same genera and tree.
- Test shared-driver candidates such as metabolic versatility and biofilm capacity as explicit covariates in PGLS.
- Test whether measured metal tolerance phenotypes track repertoire breadth. Gene presence alone failed validation elsewhere.
