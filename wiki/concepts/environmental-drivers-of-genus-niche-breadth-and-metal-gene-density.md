---
type: "Concept"
description: "How metal-gene density relates to genus niche breadth along geochemical, climatic, pH and organic-matter axes, and how well environment predicts community metal-gene content."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Environmental drivers of genus niche breadth and metal-gene density

This page covers how metal-gene density relates to genus niche breadth along geochemical, climatic, pH and organic-matter axes, and how well environment predicts community metal-gene content. Most evidence comes from one report, comprehensive_metal_ecology, using phylogenetic generalized least squares (PGLS). Its primary negative association between metal-gene density and niche breadth survives every covariate tested. [src: comprehensive_metal_ecology] Several of the finer results are exploratory. A second report reads its niche-breadth result as one of several phylogenetically structured predictors, not the sole driver. [src: microbeatlas_metal_ecology]

## Literature Context

The candidate papers are site-scale studies of contaminated or amended soils and sediments. They do not address genus niche breadth. They show that measured metals, pH and other local variables are often associated with community and metal-resistance-gene (MRG) composition, but the drivers differ by site.

In a decommissioned uranium-containing polymetallic mine in southwest China, redundancy analysis (RDA) identified arsenic, lithium and moisture as key drivers of community assembly, and lithium specifically as a driver of MRGs in soil [PMID 41016211](https://pubmed.ncbi.nlm.nih.gov/41016211/). In industrial soils of East Kazakhstan, long-read metagenomics found that heavy metals, particularly Zn, shaped community structure and ARG and MRG composition, and RDA identified Zn and soil pH as the principal drivers [PMID 42182018](https://pubmed.ncbi.nlm.nih.gov/42182018/). In Brazilian Cerrado soils receiving composted manure, pH and phosphorus shaped the resistome at uncontaminated sites, while Cu was the dominant driver at the one naturally metal-rich site [PMID 40934669](https://pubmed.ncbi.nlm.nih.gov/40934669/). In a Pb-Zn mine restoration, available lead and cadmium influenced archaea diversity and functional genes, pH affected phosphorus dynamics through bacterial diversity, and vegetation directly influenced metal dynamics [PMID 40054196](https://pubmed.ncbi.nlm.nih.gov/40054196/). In farmland around gold tailings, the microbial community was the most influential driver of soil ARGs, and heavy metals had direct and partially indirect effects [PMID 34030239](https://pubmed.ncbi.nlm.nih.gov/34030239/). A microcosm experiment after 16 years of biosolids application indicated heavy metals as the primary selective pressure, potentially driving simultaneous enrichment of metal and antibiotic resistance genes [PMID 40834540](https://pubmed.ncbi.nlm.nih.gov/40834540/). Along a heavy-metal contamination gradient in sediments, functional composition was more tightly linked to environmental drivers than taxonomic composition, and many resistance genes derived from Geobacter [PMID 27301322](https://pubmed.ncbi.nlm.nih.gov/27301322/). In river sediments, effective sulfur drove metal bioavailability [PMID 39608434](https://pubmed.ncbi.nlm.nih.gov/39608434/).

The corpus's per-KO and community-level results are broadly consistent with this picture, in that metals and pH relate to metal-gene content. The report's NB28 partitioning found a metal-unique fraction (R²=0.064) larger than the pH+climate fraction (R²=0.041). These values are unadjusted and descriptive. This fits the contaminated-site finding that metals matter, but it comes from a global survey of mostly uncontaminated samples, so it does not directly replicate those studies. The report's pH signal, which became non-significant (p = 0.39) once soil organic matter was added, parallels the site studies in which pH matters in some settings and metals in others [PMID 40934669](https://pubmed.ncbi.nlm.nih.gov/40934669/) [PMID 42182018](https://pubmed.ncbi.nlm.nih.gov/42182018/). The candidates did not test organic matter as a mediator of pH, so that result is not confirmed or contradicted by them.

The corpus's main claims are novel relative to these candidates. These claims are that metal-gene density predicts narrower genus pH and composite niches but not temperature range, that the coefficient survives geochemical and climate covariates, that bedrock chromium predicts niche breadth while contemporary soil metal measures do not, and that environment poorly predicts community metal-gene content in held-out regions. None of the candidate papers measured genus-level niche breadth, bedrock geochemistry or spatially blocked prediction. They extend the context only at the level of environmental drivers of MRGs. The report's exploratory, genus-level results should be read as hypotheses beside this site-scale evidence.

## Metal-gene density and niche breadth

Metal-gene density predicts narrower niches, and this holds across covariate models. The coefficient β_metal ranged from −0.019 to −0.023 across all nine latitude mechanism models. It was also stable (−0.019 to −0.022) across the J–M models. In exploratory PGLS, per-Mb metal-gene density predicts a narrower composite environmental gradient (β = −0.064, p < 0.001). The composite gradient had n = 1,172 genera and SE 0.017. Temperature range showed no association (n = 1,195, β = +0.079, SE = 0.886, p = 0.929). The report attributes pH specificity to pH-dependent metal speciation, and notes that the temperature null contrasts with its primary thermal-stability framework. It says temperature tolerance is set mainly by membrane composition and chaperone repertoire, not metal processing. [src: comprehensive_metal_ecology]

The microbeatlas_metal_ecology report reads a reduction in phylogenetic signal λ as consistent with metal resistance breadth being one of several phylogenetically structured predictors of niche breadth, not its sole driver. It considers its bacterial niche breadth λ = 0.787 consistent with Malfertheiner et al. (2026), who reported community conservatism widespread across phyla. It reads the log-genome-count result as a log-linear relationship with niche breadth, with well-sampled genera slightly broader, possibly because they include more ecologically diverse isolates. Dense sampling of soil, marine and plant environments can inflate apparent niche breadth relative to deep subsurface, brine and ice taxa. [src: microbeatlas_metal_ecology]

In a separate report, an AlphaEarth correlation (rho=0.466) between environmental diversity and antimicrobial resistance (AMR) gene count suggests the hypothesis that niche breadth enables resistance accumulation by horizontal transfer. [src: amr_pangenome_atlas] See [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance]]. That points to broader niches carrying more resistance genes, while the metal result above links more metal genes to narrower niches. These two results come from different gene sets and are not directly compared here. Another report names ecological niche as a strong predictor of AMR gene content across 14,723 bacterial species. [src: amr_environmental_resistome]

In the phb_granule_ecology report, controlling for genome size changed the polyhydroxybutyrate (PHB)–niche breadth Spearman association from rho = 0.106 (p = 1.77e-06) to rho = -0.047 (p = 0.037), a 56.3% reduction with sign reversal, indicating genome size as the primary driver of that apparent association. [src: phb_granule_ecology] This is a different trait from metal-gene density.

## Latitude

Adding mean latitude amplified the metal coefficient (0.021 → 0.031; −51.8% attenuation, p <10⁻⁴). The report reads this as metal-gene-rich genera being disproportionately found at lower latitudes, where genera are also more specialised. It reads latitude control as removing a between-latitude composition effect and revealing a stronger within-latitude association. [src: comprehensive_metal_ecology]

## Geochemistry and climate

The report counts H4a (bedrock geochemistry) as supported by two proxies: the GeoROC total metal index and the Ecotapestry mafic/felsic score (β = +0.009, p = 0.013, n = 975). It counts H4b (climate stability) as supported by two temperature metrics, ERA5 temperature range and SoilTemp soil temperature range. ERA5 temperature gave β=+0.014 (p=9.6×10⁻⁵). [src: comprehensive_metal_ecology]

| Model (added covariate) | n | β_metal | p_metal | Added-term result |
|---|---|---|---|---|
| B: GeoROC bedrock metals | 1,221 | −0.0193 | 4.6×10⁻⁷ | β = +0.0120, p = 2.2×10⁻⁴ [src: comprehensive_metal_ecology] |
| D: CMMI proximity | 1,161 | −0.0213 | 5.9×10⁻⁸ | β = −0.0030, p = 0.375 [src: comprehensive_metal_ecology] |
| G: SoilTemp range −10cm | 207 | −0.0194 | 0.074 | β = +0.0238, p = 0.0085; n small [src: comprehensive_metal_ecology] |
| I: USGS REE deposit proximity | 1,224 | −0.0208 | 5.6×10⁻⁸ | β = +0.0031, p = 0.318 [src: comprehensive_metal_ecology] |

Latitude was not significant in these models. Several contemporary or ore-based measures were null. CSU PF1 bioavailable mobility fractions (Model E, p = 0.227) and CMMI ore deposit proximity (p = 0.375) did not predict niche breadth. The Science 2025 hazard quotient was also not significant. Exploratory cross-referencing of metal KO density against zinc ore-deposit proximity (n = 18–19 regions, CMMI database) gave r = 0.34 (p = 0.17). [src: comprehensive_metal_ecology]

### Individual bedrock metals

Genus-scale bedrock metals are near-independent, with all variance inflation factors under 2 (for example Zn 1.14, Pb 1.12). Chromium dominates the composite GeoROC signal (β = +0.019, BH p = 6.7×10⁻⁹). Benjamini-Hochberg (BH) is a false-discovery-rate correction. The report reads chromium enrichment as mafic/ultramafic bedrock, consistent with the mafic-score model; see [[entities/chromium]]. Cu, Ni, Zn and Pb were not significant in FDR-corrected J models, so common ore-forming metals do not drive the signal. [src: comprehensive_metal_ecology] Other single-metal results:

- J_Zn: bedrock Zn β = −0.0034, p_raw = 0.278. [src: comprehensive_metal_ecology]
- J_Pb: bedrock Pb β = +0.0042, p_raw = 0.181. [src: comprehensive_metal_ecology]
- K_Ni with pH control: bedrock Ni β = +0.0017, p = 0.557; pH β = +0.0117. [src: comprehensive_metal_ecology]
- K_Co with pH control: bedrock Co β = +0.0072, p = 0.020; pH β = +0.0100. [src: comprehensive_metal_ecology]
- K_Cr with pH control: bedrock Cr β = +0.0176, p = 1.0×10⁻⁸; pH β = +0.0095. [src: comprehensive_metal_ecology]
- Joint M model: Ni reverses sign (β = −0.0164, p = 5.5×10⁻⁵), described as a suppressor versus Cr. [src: comprehensive_metal_ecology] Co (p = 0.171) and Zn (p = 0.630) are not significant. [src: comprehensive_metal_ecology]

The report suggests the pH and mafic-geology signals may share a soil-chemistry axis. Serpentine/ultramafic soils are Mg/Ca-rich, Ca-dominated and often alkaline. [src: comprehensive_metal_ecology] Related pages: [[entities/nickel]], [[entities/cobalt]], [[entities/zinc]].

## pH and soil organic matter

pH is positive in all K models (p < 0.001). Soil moisture is not significantly correlated with bedrock Cr (r = −0.050, p = 0.083). SOM (0 cm) is also not correlated (r = −0.015, p = 0.597). In the N models, Cr and Co are unattenuated by soil moisture. With moisture added, bedrock Cr has β = +0.0175 (p = 1.2×10⁻⁸) and moisture has p = 0.44. [src: comprehensive_metal_ecology]

Adding SOM changes the pH result but not Cr. In the K_Cr model, bedrock Cr had β = +0.0176 and pH β = +0.0095 (p = 3.0×10⁻³). With SOM added, Cr stays strong (β = +0.0187, p = 1.3×10⁻⁹), pH drops to β = +0.003 (p = 0.39), and SOM is independently negative (β = −0.0155, p = 6.8×10⁻⁵). The summary line of the results file gives the SOM coefficient as β=−0.016 (p=6.8×10⁻⁵). The report calls this an incidental finding outside the original model set. It interprets the pH signal as largely mediated through or confounded with SOM, noting that high-SOM boreal and peatland environments tend to be acidic, and proposes that SOM may affect metal speciation through DOM chelation more directly than pH. [src: comprehensive_metal_ecology] This is an interpretation, not a tested mechanism. See also [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities]].

A different report found the Oak Ridge contamination-gradient co-occurrence pattern recapitulated across 464K global samples as a pH-driven niche partition (pH 5.4 vs 6.8). [src: genotype_to_phenotype_enigma]

## Predicting community metal-gene content

In MicrobeAtlas community variance partitioning (NB28), all environmental variables together explain R²=0.110 of centered log-ratio (CLR) community variance. Metals alone uniquely explain R²=0.064, pH plus climate uniquely R²=0.041, and the shared fraction is R²=0.005. The metal-unique fraction is 58% larger than the pH+climate-unique fraction. The report calls this a reversal of the expectation that pH dominates. [src: comprehensive_metal_ecology]

For prediction (NB29), spatial block cross-validation gave mean RMSE=11.89 (range 6.20–19.37). Cu+Zn+Pb+Ni contribute 45.9% of mean |SHAP|, and log_Ni_ppm is the top predictor (mean |SHAP|=2.23). The NB29 summary notes that spatial generalisation was poor. [src: comprehensive_metal_ecology]

In soil_metal_functional_genomics, a conditional db-RDA gave R² = 0.799. The report cautions that, because the model conditions on project accession, this may describe metals' explanation of residual rather than total community COG variance if project effects account for most of the variance. [src: soil_metal_functional_genomics]

In the PRJNA1084851 time series, the report interprets the temporal CWM increase after carbon amendment as pointing to active ecological selection for metal-diverse communities under geochemical stress. [src: microbeatlas_metal_ecology]

## Per-gene drivers

In the exploratory per-KO analysis, response counts differ by gene. emrB (K03446) has 11 significant responses, strongest for Ni (GeoROC; β = 8.45, p = 6.0×10⁻⁷). nrsD (K07785) has 3, strongest for Cr (NGSA-MMI; p = 1.4×10⁻⁵). ACR3 (K03325) has 1. gesB (K19594) has 0. KO–metal pairs matching the annotated target metal have higher t-statistics (mean 0.263) than mismatched pairs (−0.253; p = 0.035), a modest metal-specific signal. Six TIER1 KOs are missing from the pangenome database, including core Cu efflux and Hg sensing components (cusB, merR, czcC, czcB, czcD, cueR). This limits interpretation of per-KO specificity. [src: comprehensive_metal_ecology]

## Caveats

Without genome-size normalization, environmental signals could partly reflect genome size, not metal gene content. [src: bacdive_metal_validation] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]]. Model G has only n = 207. The temperature and per-KO results are exploratory. [src: comprehensive_metal_ecology] Uneven sampling across environments can inflate apparent niche breadth. [src: microbeatlas_metal_ecology]

## Open Directions

- Refit the SOM-augmented models with pH and SOM jointly to test whether pH is mediated by SOM, closing the confounding gap in the pH signal.
- Test the ultramafic-soil reading directly by comparing niche breadth in genera from serpentine sites with genera from non-ultramafic sites.
- Repeat the latitude, bedrock and SOM models with genome size as a covariate to see whether the niche-breadth association is independent of genome size.
- Add the six missing TIER1 KOs through another annotation source and recompute per-KO environmental specificity.
- Extend the SoilTemp model beyond n = 207 genera to firm up the climate-stability test.
- Refit the db-RDA without conditioning on project, or partition project and metal variance, to see how much total COG variance metals explain.
