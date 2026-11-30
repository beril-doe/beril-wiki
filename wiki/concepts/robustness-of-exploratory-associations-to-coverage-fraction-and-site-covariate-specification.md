---
type: "Concept"
description: "How coverage-aware, fraction-aware, within-fraction and high-coverage sensitivity models change the apparent contamination–defense association and its multiple-testing standing."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Robustness of exploratory associations to coverage, fraction and site covariate specification

This page covers how coverage-aware, fraction-aware, within-fraction and high-coverage models change the apparent contamination–defense association and its multiple-testing standing. In [[entities/enigma]] communities the confirmatory evidence is null, and the strongest positive exploratory signal is conditional on mapping coverage and model specification. [src: discoveries, enigma_contamination_functional_potential] Under global correction one exploratory model keeps q=0.046. [src: discoveries] Other reports run covariate or sensitivity checks of their own, summarised at the end.

## Literature Context

None of the candidate papers tests how mapped-coverage, community-fraction or site covariates change a contamination–defense association. They do give biological context for why a link between contamination and functional potential might be expected, and for why it may be weak or inconsistent.

Several candidates report metagenomic functional responses to metal stress. In a groundwater study of 66 samples near Baiyangdian Lake, 160 metal(loid) resistance genes showed significant seasonal variation. Dissolved metal(loid)s, particularly Ba, promoted their proliferation even at relatively low concentrations, and 27.4% of MRG-carrying metagenome-assembled genomes (MAGs, genomes reconstructed from metagenomes) also carried antibiotic resistance genes [PMID 39271075](https://pubmed.ncbi.nlm.nih.gov/39271075/). Vanadium-impacted systems show a similar pattern. Vanadium was among the factors shaping community structure in a polluted stream, and metagenomes there highlighted electron-transfer and resistance genes [PMID 35810633](https://pubmed.ncbi.nlm.nih.gov/35810633/). In a vanadium-titanium tailings chronosequence, vanadium-associated genes such as napA, narG and nirS increased 1.5- to 2-fold over time [PMID 42102564](https://pubmed.ncbi.nlm.nih.gov/42102564/). In a soil–plant system, vanadium and other environmental variables significantly influenced community composition [PMID 39486340](https://pubmed.ncbi.nlm.nih.gov/39486340/). These studies are consistent with the hub's positive effect estimates for defense in contaminated sites. They are mostly designed around a single metal and a single system, and their abstracts report associations without the global multiple-testing control the hub applies.

Other candidates suggest that responses to contamination are not uniform. At a molybdenum plume, community diversity was not reduced, unlike trends at other metal-impacted industrial sites. Burkholderiales were more abundant where Mo exceeded 0.3 mg/L, and sulfate reducers were less abundant but not absent [PMID 41347789](https://pubmed.ncbi.nlm.nih.gov/41347789/). Arsenic studies find that mobilization capacity is spread across broad phylogenetic lineages, with 194 MAGs analyzed in Ohio groundwater [PMID 31490939](https://pubmed.ncbi.nlm.nih.gov/31490939/). Arsenic cycling also varies with geochemical zonation and depth [PMID 41819657](https://pubmed.ncbi.nlm.nih.gov/41819657/), [PMID 29184025](https://pubmed.ncbi.nlm.nih.gov/29184025/). This heterogeneity supports the hub's caution that site structure, such as depth and location, matters. It also fits the report's statement that the signal is not broad across outcomes. Pilot or laboratory papers on Cr(VI) reduction under different initial pHs and on lead immobilization by Penicillium oxalicum are about remediation mechanisms. They add little to this question [PMID 32135365](https://pubmed.ncbi.nlm.nih.gov/32135365/), [PMID 36584858](https://pubmed.ncbi.nlm.nih.gov/36584858/).

Against this background, the corpus's findings are consistent with the literature in direction but not in strength. The primary and confirmatory defense tests were null across the four contamination indices. Only the relaxed coverage-adjusted model kept q=0.046 after global correction, and the within-fraction tests were null. The candidates do not contradict this attenuated picture. They also cannot confirm it, because none examines mapped-abundance fraction, 0.2 micron versus 10 micron fractions, or high-coverage subsets. The sensitivity analysis of coverage and fraction specification is therefore novel relative to these papers. It remains a single-project, exploratory result.

The hub's proposed mixed-effects site models would address a gap that the heterogeneity above makes plausible.

## ENIGMA: primary null, then coverage-aware signal

In the ENIGMA contamination-functional project (108 overlap samples), primary univariate associations were non-significant for defense, stress, metabolism and mobilome outcomes in both mapping modes. Adding mapped-coverage-aware sensitivity models made the contamination–defense association significant. The coverage-adjusted [[entities/ordinary-least-squares-sensitivity-models|OLS]] (ordinary least squares) contamination p-values were 3.98e-4 relaxed and 3.54e-3 strict. The high-coverage subset Spearman p-values were 0.0207 relaxed and 0.0098 strict. [src: discoveries] The coverage-adjusted model includes contamination, depth, latitude, longitude and mapped_abundance_fraction. [src: enigma_contamination_functional_potential]

The relaxed_all_clades model gave beta = 0.000751, 95% bootstrap CI (confidence interval) [0.000224, 0.001779], p = 0.000398, FDR (false discovery rate) q = 0.0462. The strict_single_clade model gave beta = 0.000640, 95% bootstrap CI [0.000169, 0.001538], p = 0.00354, FDR q = 0.130. [src: enigma_contamination_functional_potential]

## Fraction-aware and high-coverage models

The fraction-aware model includes contamination, mapped_abundance_fraction and categorical community_fraction_type. The notebook keeps community_fraction_type, parsed from sdt_community_name, to address possible confounding from collapsing community fractions. These models use n = 212 sample-fraction rows, 106 for 0.2_micron_filter and 106 for 10_micron_filter. [src: enigma_contamination_functional_potential]

Fraction-aware results were as follows:
- relaxed_all_clades: beta = 0.000607, 95% bootstrap CI [0.000213, 0.001221], p = 0.00144, FDR q = 0.0838. [src: enigma_contamination_functional_potential]
- strict_single_clade: beta = 0.000566, 95% bootstrap CI [0.000214, 0.001113], p = 0.00548, FDR q = 0.130. [src: enigma_contamination_functional_potential]

The high-coverage subset (mapped_abundance_fraction >= 0.25) gave site_defense_score [[entities/spearman-rank-correlation|Spearman]] p = 0.0207 relaxed and 0.00980 strict. After global FDR these became non-significant, with q = 0.301 relaxed and 0.189 strict. [src: enigma_contamination_functional_potential] This **limits** the high-coverage result as support for the defense signal.

Sample sizes differ by model. For relaxed_all_clades and strict_single_clade, the base Spearman test and the coverage-adjusted model each used n = 108, the fraction-adjusted model used 212 sample-fraction rows, and the high-coverage subset used n = 68. For species_proxy_unique_genus the high-coverage subset had n = 1, so those tests are underpowered. [src: enigma_contamination_functional_potential]

Within individual fractions the defense tests were non-significant. Relaxed_all_clades Spearman p was 0.767 (0.2 micron) and 0.898 (10 micron). Strict_single_clade p was 0.780 and 0.793. The report concludes that a strong monotonic defense signal is not robustly reproducible within individual fraction strata. [src: enigma_contamination_functional_potential]

## Standing under multiple-testing control

Confirmatory evidence stayed null after global Benjamini-Hochberg FDR (BH-FDR) across all reported p-values. The genus-level defense Spearman tests had p=0.546/0.483 and q=0.862/0.849. Four contamination-index constructions (all-metals composite, uranium-only, top-3 variance metals, PCA-PC1) also gave no significant confirmatory associations, with all q=0.546 across 8 tests. The report concludes the null is not an artifact of one index formulation. [src: discoveries]

The strongest surviving signal was exploratory: the relaxed coverage-adjusted defense model kept q=0.046. Strict and other sensitivity signals attenuated above q<0.1. [src: discoveries] Overall, the exploratory coverage-aware associations keep positive effect estimates but are attenuated under global control. The strongest positive exploratory associations are in the coverage-aware adjustments. [src: enigma_contamination_functional_potential] See also [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline|multiple-testing discipline]].

The diagnostics table records confirmatory/exploratory labels, bootstrap CIs, coordinate/depth and coverage adjustment, location_prefix site structure, fraction adjustment, within-fraction and high-coverage correlations, and global q-values. [src: enigma_contamination_functional_potential] One pitfall concerns correction coverage. If correction targets only columns ending in `_p`, it misses columns such as `adj_cov_p_contamination` and `adj_frac_p_contamination`. The recommended fix is substring detection that excludes q-value columns, or an explicit allowlist. [src: pitfalls]

## What the ENIGMA evidence supports

The strongest signal is conditional on mapping coverage and model specification and is not broad across outcomes. [src: discoveries] The significance is concentrated in defense. [src: enigma_contamination_functional_potential] The report recommends prioritizing null confirmatory evidence and framing positive results as exploratory. [src: discoveries] Site structure is only coarse location_prefix effects, not full hierarchical or random-effects modeling. The report proposes fitting adjusted models with explicit depth, location cluster and sampling date covariates plus compositional controls. It also proposes mixed-effects or hierarchical site models with well/location random effects, to test whether defense associations persist under richer structure control. [src: enigma_contamination_functional_potential]

## Other reports with covariate checks

- In comprehensive_metal_ecology, adding dominant biome moved the metal-gene coefficient from 0.021 to 0.020, a 5.8% attenuation with p <10⁻⁴, classed as robust. [src: comprehensive_metal_ecology] A MAG-quality analysis found a slight positive contamination association (p = 0.042), with metal-density β unchanged (<1.2% change). [src: comprehensive_metal_ecology] The report concludes the primary finding is robust to all geochemical and climate covariates tested. [src: comprehensive_metal_ecology]
- In phb_granule_ecology, controlling for genome size moved the PHB (polyhydroxybutyrate)–niche breadth Spearman rho from 0.106 (p = 1.77e-06) to -0.047 (p = 0.037). That is a 56.3% reduction with sign reversal, so genome size is the primary driver of the apparent association. [src: phb_granule_ecology]
- In harvard_forest_warming, a sensitivity check indicates the apparent DNA-versus-RNA imbalance is largely a horizon × incubation artifact. [src: harvard_forest_warming]
- In ibd_phage_targeting, most NB11 serology associations concentrate in 1 of 2 productive sites (Harvard or CCHMC, Cincinnati Children's Hospital Medical Center) and dilute on cohort aggregation. [src: ibd_phage_targeting] The n=67 across 3 uneven sites is structurally low-power for |r|>0.40 at α=0.05 with 48-test correction. [src: ibd_phage_targeting]
- In microbeatlas_metal_ecology, the multi-predictor PGLS (phylogenetic generalized least squares), R1–R4, S1–S4, archaeal PGLS and all post-hoc analyses are labelled exploratory. [src: microbeatlas_metal_ecology] The primary confirmatory result (metal types → B_std, p = 1.5×10⁻⁴, Bonferroni-corrected) stands regardless of them. [src: microbeatlas_metal_ecology] Robustness of the PRJNA1084851 CWM (community weighted mean) signal to coverage fraction variation has not been formally tested. [src: microbeatlas_metal_ecology]
- In gene_function_ecological_agora, atlas-wide testing across 13.7M scores is exploratory by design under its H0-atlas fallback. [src: gene_function_ecological_agora]
- In soil_metal_functional_genomics, whether COG-metal associations are metal-specific or a generic multi-metal stress response is unresolved, with NB05 partial correlation models pending. [src: soil_metal_functional_genomics] Copper sensitivity analyses at 5 km and 20 km are needed before attributing COG-copper associations to measured sites. [src: soil_metal_functional_genomics]
- In enigma_carbon_census_1, the report treats the current environmental contrast as an exploratory ranking. It recommends a study-aware mixed model or sample-level permutation. [src: enigma_carbon_census_1]

## Open Directions

- Fit mixed-effects ENIGMA site models with well/location random effects, to close the gap left by coarse location_prefix terms.
- Add depth, location cluster and sampling date covariates with compositional controls to the ENIGMA adjusted models.
- Collect more high-coverage samples, especially for the species-proxy mode where n=1, to test whether the q=0.046 result holds.
- Apply the allowlist p-column correction to every model table so no adjusted p-values escape BH-FDR.
- Run the CWM coverage-fraction robustness check for PRJNA1084851 and the 5 km and 20 km copper sensitivity analyses.
