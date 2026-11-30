---
type: "Concept"
description: "How uranium, co-varying geochemistry and a contamination plume model explain spatial and vertical community patterns in contaminated groundwater; correlational, one site."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Geochemical and contamination-plume control of subsurface community structure

This page covers how uranium, co-varying geochemistry and a contamination plume model are used to explain spatial and vertical community patterns in contaminated groundwater. The evidence is correlational and comes from one site (Oak Ridge). The plume model is an interpretation that fits community data. Its geochemical predictions have not yet been tested. [src: enigma_sso_asv_ecology]

## Literature Context

Two candidate papers address the question this page raises: whether groundwater community structure can be linked to contamination geochemistry, uranium in particular. At the Shiprock uranium mill tailings site, which is contaminated mainly by uranium, sulfate and nitrate, feedforward neural networks predicted phospholipid fatty acid (PLFA) classes from geochemistry much better than generalized linear models did [PMID 16435170](https://pubmed.ncbi.nlm.nih.gov/16435170/). Tritium, an indicator of riverine influence, and uranium were important predictors. Nitrate and inorganic carbon were least important. Less contaminated wells were associated with Gram-negative bacterial and eukaryotic PLFA indicators. More contaminated wells held communities dominated by terminally branched saturates and branched monounsaturates, which the authors read as indicating metal reducers, actinomycetes and Gram-positive bacteria [PMID 16435170](https://pubmed.ncbi.nlm.nih.gov/16435170/). The authors conclude that the community is coupled to geochemistry. This is a lipid-biomarker result from a single site. It is not a 16S survey.

A second study used 16S rRNA gene sequence data to predict 26 geochemical features across 93 wells. It could identify contaminants including uranium and nitrate at a nuclear waste site [PMID 25968645](https://pubmed.ncbi.nlm.nih.gov/25968645/). Its most informative taxa were strains known to interact with uranium and oil. The authors also found that communities at oil-contaminated sites retained a memory of prior contamination after the contaminants had degraded. They stress that geographic generalizability still needs evaluation [PMID 25968645](https://pubmed.ncbi.nlm.nih.gov/25968645/).

The corpus is consistent with this literature in its main premise. The Oak Ridge analysis found distinct community compositions in sites split at median uranium. It also found 5 Fitness Browser genera that correlated significantly with uranium after BH-FDR correction, and it called its uranium hypotheses only partially supported, since 5 of 11 tested genera passed. These results agree with the view that composition tracks contamination and can serve as a readout of geochemistry [PMID 25968645](https://pubmed.ncbi.nlm.nih.gov/25968645/). The Shiprock finding that more contaminated wells held different groups of taxa than less contaminated wells parallels the corpus pattern. There, Caulobacter and Sphingomonas fell at high uranium, while Herbaspirillum and Bacteroides rose [PMID 16435170](https://pubmed.ncbi.nlm.nih.gov/16435170/). That comparison is loose, because the two studies use different markers and different sites.

The SSO plume model goes beyond these papers in two ways. It uses 16S similarity to infer flow paths and a NE→SW plume at meter scale, and it makes specific predictions at named wells. The candidate papers do not test either idea. Its geochemical predictions are untested, so the plume model is still a hypothesis. The prior work does support the approach of testing it. Community data have predicted geochemistry elsewhere [PMID 25968645](https://pubmed.ncbi.nlm.nih.gov/25968645/), and loading the registered SSO geochemistry would allow the same kind of test. Neither paper challenges the corpus. The corpus's uranium-specific taxa and its meter-scale plume interpretation are not covered by the candidates.

## Uranium-associated shifts in community composition

At Oak Ridge, communities differ between sites split at the median uranium concentration. Top genera at high-uranium sites differ from those at low-uranium sites. Rare-biosphere taxa and subsurface specialists become more prominent at contaminated sites. [src: lab_field_ecology] See [[entities/uranium]] and [[entities/oak-ridge-reservation]].

After BH-FDR (Benjamini-Hochberg false discovery rate) correction, 5 Fitness Browser (FB) genera showed significant correlations with uranium. The correlations run in both directions. [src: lab_field_ecology]

| Genus | Spearman rho | FDR q | Direction |
|---|---|---|---|
| Caulobacter | -0.411 | 1.1e-4 | less abundant at high U [src: lab_field_ecology] |
| Sphingomonas | -0.382 | 2.5e-4 | less abundant at high U [src: lab_field_ecology] |
| Pedobacter | -0.266 | 0.013 | less abundant at high U [src: lab_field_ecology] |
| Herbaspirillum | +0.336 | 0.001 | more abundant at high U [src: lab_field_ecology] |
| Bacteroides | +0.264 | 0.013 | more abundant at high U [src: lab_field_ecology] |

Azospirillum (rho=+0.20, p=0.042) was marginal after FDR correction (q=0.077). [src: lab_field_ecology]

The report reads this as partial support for geochemistry shaping community structure. Five of 11 tested FB genera had abundance correlated with uranium after FDR correction (q<0.05). It also says the shift is not simply "more metal-tolerant organisms". It reflects broader restructuring of rare taxa, redox conditions and carbon/energy sources. It proposes Caulobacter and Sphingomonas as sensitive indicators of uranium contamination. It proposes Herbaspirillum and Bacteroides as possible tolerant colonizers. Carlson et al. (2019) is cited as showing that low pH with elevated uranium and metals selectively inhibits non-Rhodanobacter taxa. The report calls its Caulobacter and Sphingomonas depletion consistent with that. It also cites Michael et al. (2024) on reproducible succession after carbon amendments and reads its own correlations as supporting a deterministic geochemical response. Rhodanobacter dominates contaminated Oak Ridge wells [src: lab_field_ecology]; see [[entities/rhodanobacter]].

A related report finds metals dominate SHAP (Shapley additive explanations) values. Its spatial-block RMSE (root mean square error) is poor. The report reads this as consistent with metals structuring community composition. Environment-to-CWM (community weighted mean) prediction transfers poorly across regions because of spatial heterogeneity. [src: comprehensive_metal_ecology] In a separate dataset, CWM variation correlates with known plume status (FW215/FW216 in plume). The report considers this consistent with real biology, but it has not formally tested robustness to coverage fraction variation. [src: microbeatlas_metal_ecology]

The microbeatlas_metal_ecology report adds an interpretation of the same pattern. It reads the higher CWM in plume wells FW215 and FW216 at ORFRC (Oak Ridge Field Research Center) as consistent with the hypothesis that metal-contaminated subsurface environments select genera with broader metal resistance repertoires. It also reads the temporal CWM increase after carbon amendment in PRJNA1084851 as pointing to active ecological selection for metal-diverse communities under geochemical stress. [src: microbeatlas_metal_ecology] Both readings are interpretations, not tests of selection.

For ENIGMA contamination gradients, genus-aggregated confirmatory Spearman results were null. The report regards them as consistent with contamination effects that do not collapse into one robust monotonic community-wide proxy. [src: enigma_contamination_functional_potential] See [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential]].

## A pH-driven pattern beyond the site

The Oak Ridge contamination-gradient co-occurrence pattern is recapitulated across 464K global samples as a pH-driven niche partition (pH 5.4 vs 6.8). The report says this mirrors nitric acid leachate lowering pH in plume wells, so the pattern is not site-specific. Cluster B organisms are acid-tolerant generalists enriched in contamination sites, peatlands and acidic soils. [src: genotype_to_phenotype_enigma] See [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities]].

## The SSO contamination plume model

The report proposes that SSO microbial spatial structure is governed by a contamination plume entering from the northeast and flowing southwest through the saturated zone. It places the SSO downhill and southwest of an Oak Ridge Reservation Area 3 source. That source delivers high-nitrate, low-pH water containing uranium, chromium and nickel. [src: enigma_sso_asv_ecology] See [[entities/subsurface-observatory-well-grid]].

The model's explanations are listed below. All are interpretations.

- **Corridor.** The wells U3-M6-L7 share community composition along the NE→SW flow path. [src: discoveries] The model has the plume entering near upper-east U3 and flowing diagonally toward lower-west L7, which gives the Column 3 corridor. [src: enigma_sso_asv_ecology] The report says shared exposure homogenizes these communities despite different rows. [src: enigma_sso_asv_ecology] The corridor was identified purely from Bray-Curtis dissimilarity. The report concludes that 16S community data can delineate flow paths at sub-decameter resolution, and describes this as meter-scale mapping. [src: discoveries, enigma_sso_asv_ecology]
- **East-west turnover.** East-west turnover exceeds uphill-downhill turnover. The report explains this by a plume edge running laterally across the grid, with communities tracking contamination rather than topography. [src: enigma_sso_asv_ecology]
- **Depth.** Depth dominates over well identity. The report explains this by the plume traveling through SZ1/SZ2, so deep samples are affected and shallow samples are background. [src: enigma_sso_asv_ecology] It reads the vertical zonation (PERMANOVA R² = 27.5%) as plume confinement to the saturated zone, not just generic depth gradients. [src: enigma_sso_asv_ecology] PERMANOVA is permutational multivariate analysis of variance. See [[concepts/depth-and-hydrogeological-zonation-of-subsurface-microbial-communities]].
- **M5 and M6.** M5 is a denitrification hotspot because it sits at a mixing zone where nitrate-rich plume water meets native organic carbon. [src: enigma_sso_asv_ecology] The report says the Rhodanobacter peak (7.7%) at M5 locates this mixing zone, a prediction awaiting CORAL geochemistry validation. [src: enigma_sso_asv_ecology] M6 lies in the plume core downstream. There denitrification has consumed nitrate and only fermentative metabolism persists. [src: enigma_sso_asv_ecology] The report reads 7.7% Rhodanobacter at M5 as moderate plume influence. It is lower than the most contaminated Area 2 wells but elevated above background. [src: enigma_sso_asv_ecology]
- **Groundwater taxa.** Groundwater is enriched in Rhodanobacter, Gallionella and Sideroxydans. The report attributes this to transport of plume-adapted denitrifiers and iron oxidizers, while sediment-attached anaerobes remain in biofilms. [src: enigma_sso_asv_ecology]
- **Temporal stability.** The report says groundwater temporal stability strengthens the model. It reads the stability as persistent environmental structure, not transient fluctuation. [src: enigma_sso_asv_ecology] See [[concepts/temporal-stability-of-groundwater-communities]].

## Limits and testable predictions

The model has no direct geochemical support yet. SSO geochemistry (221 sample tubes registered in CORAL) has not been loaded into the KBase Data Lakehouse. All environmental inferences come from community composition alone. [src: enigma_sso_asv_ecology] The missing geochemistry is the key validation dataset for the model. [src: discoveries] In another report, well-level uranium, nitrate and metal concentrations exist in CORAL bricks 10/80, but sample-to-location name resolution is incomplete. [src: genotype_to_phenotype_enigma]

A separate soil metal report calls co-contamination a significant confound, because Cr, Cu, Pb and Zn co-vary in many industrial soils. [src: soil_metal_functional_genomics] That finding comes from industrial soils, not Oak Ridge groundwater. See [[concepts/co-contamination-and-multiple-testing-confounding-in-metal-function-associations]].

Only 5 of 9 wells have groundwater ASV (amplicon sequence variant) data (L7, L9, M4, M6, U2). That excludes M5 and U3, the denitrification hotspot and plume entry wells. The hotspot interpretations rest on sediment data. The report says groundwater validation would substantially strengthen the model. [src: enigma_sso_asv_ecology]

For Oak Ridge uranium correlations, the report lists these limits:
- 108 overlapping samples may not capture the full geochemical range. [src: lab_field_ecology]
- Multiple communities per sample (filter sizes, replicates) were aggregated. [src: lab_field_ecology]
- pH, dissolved oxygen and carbon sources were not controlled. [src: lab_field_ecology]
- Snapshot geochemistry may not match the historical conditions reflected in community composition. [src: lab_field_ecology]

The ENIGMA contamination analysis represents site structure with coarse location_prefix effects, not full hierarchical or random-effects modeling. [src: enigma_contamination_functional_potential]

The report makes four predictions for the plume model:
- SSO nitrate, pH and metals should show a NE→SW gradient, with highest contamination at U3/M6 and lowest at M4/U1. [src: enigma_sso_asv_ecology]
- Metals in nearby EU/ED wells (100WS/27WS bricks, 90–120 m NE of SSO) should confirm a plume approaching from the northeast, decreasing toward SSO. [src: enigma_sso_asv_ecology]
- Pump test groundwater (Brick 460-462, wells L8/M5/U2) should have Rhodanobacter highest at M5. [src: enigma_sso_asv_ecology]
- The 18 SSO isolate genomes from M6-C2 should encode anaerobic metabolisms such as fermentation and sulfate reduction. [src: enigma_sso_asv_ecology]

### Analyses the reports propose

The report identifies the 221 registered SSO geochemistry samples (metals, IC/TOC, isotopes, NH₃/NO₂) as data to load into CORAL for direct correlation with community composition. It proposes extracting pump test ASV data from Brick 460-462 as a third snapshot (Mar 2024) from L8, M5 and U2. It proposes repeating SSO 16S profiling across seasons to see whether communities track plume fluctuations. [src: enigma_sso_asv_ecology] The Oak Ridge uranium report proposes CCA (canonical correlation analysis) or RDA to model composition with multiple geochemical variables while controlling for pH, redox and carbon sources. It also proposes testing whether community change over time tracks geochemical change across the ENIGMA sampling dates. [src: lab_field_ecology] The ENIGMA contamination report proposes adjusted models with depth, location cluster and sampling date covariates and compositional controls. [src: enigma_contamination_functional_potential]

## Open Directions

- Load the SSO geochemistry into CORAL and test directly for the predicted NE→SW gradient. This closes the gap that all environmental inferences now rest on community composition alone.
- Extract the Brick 460-462 pump test ASV data and test whether Rhodanobacter peaks at M5. This addresses the missing M5 groundwater coverage.
- Fit CCA or RDA models with pH, redox and carbon covariates, and with co-varying metals, to test whether uranium effects separate from co-varying geochemistry.
- Refit ENIGMA models with depth, location cluster and date covariates to test whether the null genus-level result persists.
- Repeat 16S profiling across seasons to test whether the plume corridor is persistent.
- Test the metal-diversity selection hypothesis in plume wells against geochemistry, once available, rather than plume status alone.
