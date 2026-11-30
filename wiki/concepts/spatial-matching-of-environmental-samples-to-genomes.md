---
type: "Concept"
description: "Covers how proximity thresholds linking environmental measurements to genomes and spatial autocorrelation affect attribution of gene-content associations to measured sites; stops at the sensitivity analyses needed."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/soil_frontier_genomics__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Spatial matching of environmental samples to genomes

This page covers spatial matching of environmental samples to genomes. The evidence is thin and mostly caveats: one report fixed a 10 km proximity threshold and has not yet tested others [src: soil_metal_functional_genomics], and other reports point to spatial autocorrelation as a limit on transfer across regions. [src: comprehensive_metal_ecology, soil_frontier_genomics] No sensitivity result exists yet.

## Literature Context

The candidate papers do not test proximity thresholds for linking environmental samples to genomes. They show that soil microbial functional genes are spatially structured and tied to local conditions, which is why the matching distance matters.

At a smelting-affected site in Yunnan, heavy metals and metalloids including copper accumulated with depth. Concentrations were significantly lower at upstream and downstream locations. Resistance and virulence genes were co-enriched at the contaminated sites, which suggests co-selection under prolonged stress [PMID 41011342](https://pubmed.ncbi.nlm.nih.gov/41011342/). At a creosote-contaminated site, microbial diversity and PAH catabolic genotypes were patchily distributed. Their hot and cold spots coincided with those of PAH concentration, and gene abundances correlated positively with PAH concentration [PMID 22940734](https://pubmed.ncbi.nlm.nih.gov/22940734/). Gene content can therefore track contaminant levels at fine spatial scales within a single site. Under that kind of patchiness, a genome found several kilometres from a measurement point may not represent the measured conditions.

Larger-scale studies show that climate and soil chemistry also shape functional gene patterns. In 429 low-arsenic paddy soil samples from 39 fields across four climatic zones in China, arsenic detoxification gene abundance was directly affected by average annual temperature (r = 0.21), pH (r = -0.20) and arsenic content (r = -0.11) [PMID 34186083](https://pubmed.ncbi.nlm.nih.gov/34186083/). A New South Wales β-diversity map was driven mainly by pH, effective cation exchange capacity and land surface temperature cycles, and microbial patterns followed soil classes beyond spatial distance and rainfall [PMID 36862079](https://pubmed.ncbi.nlm.nih.gov/36862079/). Nifh-gene diazotroph communities across six North American forests followed taxa-area relationships and latitudinal gradients [PMID 27085668](https://pubmed.ncbi.nlm.nih.gov/27085668/). These results show that spatial structure and covarying environmental factors can confound a single-metal association. They also support checking residual spatial autocorrelation. Field-scale variation matters even for fluxes: composite diversity metrics explained 19-20% of the spatial variation of H2 flux in a cover crop trial [PMID 35092770](https://pubmed.ncbi.nlm.nih.gov/35092770/).

The corpus's copper analysis matched soil samples to KBase genomes within 10 km. It found 116 COGs at FDR below 0.05 across 7,566 samples. The report itself flags that many nearby genomes may not be co-located with the measurements. This caveat is consistent with the literature above, which shows contaminant-linked gene content varying across depth, across a site about 2 km wide, and within a single site. The papers do not set a threshold, and none tests 5 km or 20 km. The sensitivity analysis the corpus calls for is therefore novel relative to these candidates, and they do not settle it. The pending Moran's I check on residuals, with SEVM if significant, is likewise supported only indirectly. The papers show that spatial structure exists but do not evaluate that remedy. The corpus's copper associations stay unattributed to the measured sites until the reruns are done. See [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential]].

## Proximity thresholds in the copper analysis

The copper-specific analysis of [[summaries/soil_metal_functional_genomics__REPORT]] matched soil samples to KBase genomes within 10 km. It identified 116 COGs (clusters of orthologous groups) at FDR (false discovery rate) < 0.05, using 7,566 samples with nearby KBase genomes at 10 km. The report cautions that at 10 km many "nearby" genomes may not be co-located with the copper measurements. It therefore states that sensitivity analyses at 5 km and 20 km are needed before COG-copper associations can be attributed to the measured sites. That rerun is still pending. [src: soil_metal_functional_genomics] See also [[entities/copper]].

## Spatial autocorrelation

The same report plans a spatial autocorrelation test: Moran's I on model residuals, with SEVM if the result is significant. It cannot run these validations without Spark access, because no local CSV of Spearman ρ values or model residuals exists. [src: soil_metal_functional_genomics]

Other reports raise the same issue. In soil_frontier_genomics, train/test distributional shift from spatial autocorrelation within GroupKFold folds is one of three possible causes of negative cross-validated (CV) R² that remain undistinguished. That report is preliminary, and its NB05 spatial validation is pending. [src: soil_frontier_genomics] See [[concepts/interpreting-negative-out-of-sample-r-in-environmental-predictive-models]].

In env_embedding_explorer, the AlphaEarth embedding distance relationship is strongest below 2,000 km and plateaus above 5,000 km. The report suggests the embeddings capture spatially autocorrelated local climate, vegetation and land use. [src: env_embedding_explorer] See [[concepts/distance-decay-of-environmental-embeddings-with-geographic-distance]].

In comprehensive_metal_ecology, metal features dominate SHAP (Shapley additive explanations) values, but spatial-block RMSE (root mean square error) is poor. The report reads this as metals structuring community composition while spatial heterogeneity limits transfer of environment-to-CWM (community weighted mean) predictions across regions. [src: comprehensive_metal_ecology]

## Open Directions

- Rerun the copper COG analysis at 5 km and 20 km and compare the 116 COGs from the 10 km run. This tests whether the associations depend on the threshold.
- Run Moran's I on the model residuals, and fit SEVM if it is significant. This needs Spark access to regenerate the Spearman ρ values and residuals.
- Compare random folds with spatially blocked folds for the soil model. This would separate train/test shift from outliers or genuine unpredictability.
