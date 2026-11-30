---
type: "Summary"
description: "Summary of the project SSO Subsurface Community Ecology — Spatial Structure, Functional Gradients, and Hydrogeological Drivers."
doc_type: "short"
full_text: "sources/enigma_sso_asv_ecology__REPORT.md"
---
# SSO Subsurface Community Ecology — Spatial Structure, Functional Gradients, and Hydrogeological Drivers

This page summarises a report on spatial, depth, functional and temporal structure of microbial communities in the Subsurface Observatory (SSO) well grid. Sediment communities show significant distance-decay across the grid (Mantel ρ = 0.323, p = 0.029). Hydrogeological zone explains 27.5% of variance in a PERMANOVA of core segments, while well identity is not significant. In groundwater, well identity dominates and sampling date explains almost nothing over 9 days. The report reads this as depth controlling plume intersection, with horizontal position secondary. It also interprets inferred processes as following a contamination-plume redox ladder, and proposes that one plume model explains all of its findings. The report calls this its explanatory model. Its M5 prediction awaits geochemistry validation, because SSO geochemistry has not been loaded into the KBase Data Lakehouse and all environmental inferences come from community composition alone. [src: enigma_sso_asv_ecology] See [[entities/subsurface-observatory-well-grid]] and [[concepts/depth-and-hydrogeological-zonation-of-subsurface-microbial-communities]].

## Key Findings

### Spatial structure across the grid

Sediment communities show significant distance-decay over a short span, and the turnover does not follow the hillslope. [src: enigma_sso_asv_ecology] See [[entities/distance-decay]] and [[entities/mantel-test]].

- Across the 9 wells on a 3×3 grid spanning ~6 m, similarity decays with distance (Mantel test: Spearman ρ = 0.323, p = 0.029, 9,999 permutations). [src: enigma_sso_asv_ecology]
- Mean Bray-Curtis (BC) dissimilarity is 0.747. It ranges from 0.558 for U3–M6 to 0.872 for U3–L9. [src: enigma_sso_asv_ecology]
- NMDS ordination achieves low stress (0.067). [src: enigma_sso_asv_ecology]
- Procrustes analysis shows only marginal correspondence between the ordination and the physical grid (m² = 0.379, p = 0.080). [src: enigma_sso_asv_ecology]
- Turnover is not aligned with the hillslope (uphill-downhill Mantel ρ = −0.049, p = 0.580). [src: enigma_sso_asv_ecology]
- The report reads turnover as aligned instead with the east-west axis (column Mantel ρ = 0.227, p = 0.092). It says this points to a lateral structuring force rather than topography-driven hydrology. [src: enigma_sso_asv_ecology]
- The report calls significant meter-scale turnover noteworthy, because most subsurface distance-decay studies operate at kilometer scales (Fierer & Jackson 2006). It concludes that contamination plumes can structure communities at sub-decameter resolution. [src: enigma_sso_asv_ecology]

### A plume corridor

Wells U3, M6 and L7 are far more similar to one another than their geographic distances predict. [src: enigma_sso_asv_ecology]

- U3–M6: BC = 0.558, residual = −0.170, the most similar pair in the grid. [src: enigma_sso_asv_ecology]
- M6–L7: BC = 0.615, residual = −0.154. [src: enigma_sso_asv_ecology]
- U3–L7: BC = 0.646, residual = −0.133. [src: enigma_sso_asv_ecology]
- The U3-M6-L7 corridor holds the 3 most negative residuals, meaning these pairs are more similar than expected. [src: enigma_sso_asv_ecology]
- U3-M4 and U3-L9 have the most positive residuals, meaning they are more different than expected. [src: enigma_sso_asv_ecology]
- The report says these wells trace a diagonal corridor from northeast (U3) to southwest (L7). It aligns this corridor with the expected flow path of the plume from the Area 3 source, which is uphill and northeast of the SSO and has high nitrate, low pH and heavy metals. [src: enigma_sso_asv_ecology]
- The report says the corridor, identified purely from Bray-Curtis dissimilarity, aligns with the expected NE→SW plume trajectory. It concludes that 16S community similarity can map subsurface hydrology at meter scale. [src: enigma_sso_asv_ecology]
- The report gives two different pairs as the largest dissimilarity. One passage gives U3–L9 at BC = 0.872 as the most dissimilar pair. [src: enigma_sso_asv_ecology] Another describes U3–M4 (BC = 0.871, residual = +0.105) as the largest dissimilarity, spanning the plume entry point to the well farthest from the plume core. [src: enigma_sso_asv_ecology] The two values differ by 0.001, and the report text given here does not reconcile the pair names.

See [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure]] and [[concepts/meter-scale-spatial-structure-and-distance-decay-of-subsurface-communities]].

### Depth and hydrogeological zone

In a [[entities/permanova]] (permutational multivariate analysis of variance) of 37 sediment core segments, hydrogeological zone is significant and well identity is not. [src: enigma_sso_asv_ecology]

- The report describes the 37 samples as classified by depth and description into VZ (33), VSZ (25), SZ1 (54) and SZ2 (45). [src: enigma_sso_asv_ecology]
- Hydrogeological zone (VZ/VSZ/SZ1/SZ2) explains 27.5% of variance (F = 4.05, p = 0.0001). [src: enigma_sso_asv_ecology]
- Well identity explains 19.2% but is not significant (F = 0.80, p = 0.979, NS). [src: enigma_sso_asv_ecology]
- Samples from the same well at different depths are nearly maximally dissimilar (median BC = 0.977). Samples from the same depth zone in different wells are more similar (median BC = 0.835). [src: enigma_sso_asv_ecology]
- The report calls this consistent with the plume travelling through the saturated zone. Depth controls whether a sample intersects the plume, and horizontal position is secondary. [src: enigma_sso_asv_ecology]
- The report reads the 27.5% as reflecting the plume's confinement to the saturated zone, not just generic depth gradients. It asserts that communities above the water table are unaffected by contamination. [src: enigma_sso_asv_ecology]
- Ten of 12 dominant phyla show significant depth associations (p < 0.05). [src: enigma_sso_asv_ecology]

Phylum depth correlations (Spearman ρ with depth):

| Group | Phylum | ρ |
|---|---|---|
| Shallow-enriched (vadose, oxic) | Chloroflexi | −0.73 [src: enigma_sso_asv_ecology] |
| | Patescibacteria | −0.70 [src: enigma_sso_asv_ecology] |
| | Myxococcota | −0.54 [src: enigma_sso_asv_ecology] |
| | Spirochaetota | −0.53 [src: enigma_sso_asv_ecology] |
| Deep-enriched (saturated, anoxic) | Firmicutes | +0.76 [src: enigma_sso_asv_ecology] |
| | WPS-2 | +0.52 [src: enigma_sso_asv_ecology] |
| | Bacteroidota | +0.50 [src: enigma_sso_asv_ecology] |
| | Proteobacteria | +0.49 [src: enigma_sso_asv_ecology] |

### Functional inference and the redox ladder

The report maps processes onto the grid using class-level inference (22 classes, 78% coverage) and genus-level inference (65 annotated genera, 21% coverage; 12 biogeochemical process categories). The class-level redox index ranges from 0.047 at M6 to 0.227 at U3. The report interprets the spatial distribution as the thermodynamic redox ladder O₂ → NO₃⁻ → Fe(III) → SO₄²⁻ → fermentation. It runs from oxidative processes at plume entry U3, through denitrification at the M5 mixing zone, to fermentation at the L9 plume terminus. The report claims this is the first spatially explicit mapping of biogeochemical process distributions across the SSO 3×3 grid, inferred from 16S composition at phylum, class and genus resolution. [src: enigma_sso_asv_ecology] See [[concepts/taxonomy-based-functional-inference-of-biogeochemical-processes-and-the-redox-ladder]].

The report limits these results. Genus-level annotation covers only 21% of total reads (65 of 1,038 genera), so process abundance estimates are lower bounds. The unclassified 56% of reads could harbor additional functional capacity. The report recommends checking this gap against the class-level traits (78% coverage), which show consistent redox patterns. Trait assignments come from the literature rather than direct genomic evidence, and phylum/class-level trait scores are consensus estimates, not measurements for these populations. [src: enigma_sso_asv_ecology]

| Process | Peak well (share) | Genera | Interpretation |
|---|---|---|---|
| Denitrification | M5 (7.7%) | Rhodanobacter | Plume mixing zone, NO₃⁻ meets organic C [src: enigma_sso_asv_ecology] |
| Iron oxidation | U3 (2.8%) | Sideroxydans | Plume entry, Fe²⁺ meets O₂ [src: enigma_sso_asv_ecology] |
| Nitrification | U3 (2.3%) | Ca. Nitrosotalea | Plume entry, NH₄⁺ meets O₂ [src: enigma_sso_asv_ecology] |
| Iron reduction | U1 (2.3%) | Anaeromyxobacter | Available Fe(III), suboxic [src: enigma_sso_asv_ecology] |
| Sulfur oxidation | M4 (1.9%) | Arcobacter, Thiobacillus | Sulfide meets oxygen [src: enigma_sso_asv_ecology] |
| Methanotrophy | M4 (1.9%) | Ca. Methanoperedens | Methane flux from deep zones [src: enigma_sso_asv_ecology] |
| Fermentation | L9 (5.3%) | Spirochaeta, Paenisporosarcina | Terminal reduction, electron acceptors depleted [src: enigma_sso_asv_ecology] |

- Inferred denitrification ranges from 1.9–7.7% (M5 peak), and inferred fermentation from 2.0–5.3% (L9 peak). [src: enigma_sso_asv_ecology]
- The report links the central well M5's highest denitrification potential to nitrate-rich groundwater meeting native organic carbon. [src: enigma_sso_asv_ecology] It calls [[entities/rhodanobacter]] the hallmark denitrifier of the ORR contaminated subsurface, citing Green et al. 2012. [src: enigma_sso_asv_ecology]
- The report states that Rhodanobacter denitrificans reaches 7.7% relative abundance at M5 and calls it the dominant denitrifier at ORR contaminated sites. [src: enigma_sso_asv_ecology] It cites Green et al. (2012) for Rhodanobacter accounting for up to 45% of 16S sequences in low-pH, high-nitrate wells, and reads 7.7% at M5 as moderate plume influence, below the most contaminated Area 2 wells but above background. [src: enigma_sso_asv_ecology]
- M6 is consistently lowest for iron oxidation, sulfur oxidation and nitrification. The report calls it the anaerobic dead zone, where the plume core has consumed all terminal electron acceptors. [src: enigma_sso_asv_ecology] It adds that M6 lies downstream of M5, where denitrification used up nitrate and only fermentative metabolism persists. [src: enigma_sso_asv_ecology]
- The report notes Anaeromyxobacter dehalogenans at 1.3% mean abundance in SSO sediments, and calls it a model ENIGMA organism for iron and uranium reduction in the ORR subsurface (Thomas et al. 2010). [src: enigma_sso_asv_ecology]

## Groundwater versus sediment

Groundwater and sediment communities at the same well differ substantially (median BC = 0.424). Across the 5 wells with both materials, within-well BC ranges from 0.364 to 0.450. [src: enigma_sso_asv_ecology] See [[concepts/attached-versus-planktonic-communities-in-groundwater-and-sediment]].

| Genus | Process | Sediment % | Groundwater % | GW enrichment |
|---|---|---|---|---|
| Rhodanobacter | Denitrification | 1.23 | 3.62 | 2.9× [src: enigma_sso_asv_ecology] |
| Gallionella | Iron oxidation | 0.01 | 0.14 | 8.9× [src: enigma_sso_asv_ecology] |
| [[entities/sideroxydans]] | Iron oxidation | 0.01 | 0.06 | 7.0× [src: enigma_sso_asv_ecology] |
| Geobacter | Iron reduction | 0.00 | 0.01 | 5.5× [src: enigma_sso_asv_ecology] |
| Anaeromyxobacter | Iron/U reduction | 1.24 | 0.03 | 0.02× [src: enigma_sso_asv_ecology] |
| Arcobacter | Sulfur oxidation | 0.54 | 0.00 | 0× [src: enigma_sso_asv_ecology] |
| Ca. Methanoperedens | Methane oxidation | 0.42 | 0.00 | 0× [src: enigma_sso_asv_ecology] |

- The report reads groundwater enrichment of Rhodanobacter, Gallionella and Sideroxydans as organisms thriving in flowing, metal-rich plume water. [src: enigma_sso_asv_ecology] In its plume model, flowing water carries plume-adapted denitrifiers and iron oxidizers while sediment-attached anaerobes remain in biofilms. [src: enigma_sso_asv_ecology]
- It reads depletion of sediment-attached anaerobes in groundwater as distinct attached and planktonic communities, not simple detachment. [src: enigma_sso_asv_ecology]
- The report reads Anaeromyxobacter dehalogenans being 41× higher in sediment than groundwater as consistent with its biofilm-forming, surface-attached lifestyle. [src: enigma_sso_asv_ecology]
- The report cites MRA 2025 work generating 77 sediment and 33 groundwater metagenomes from the ORR. It says its 16S findings give complementary amplicon-level evidence for distinct sediment and groundwater assemblages. [src: enigma_sso_asv_ecology]
- Only 5 of 9 wells have groundwater ASV data (L7, L9, M4, M6, U2), so the critical wells M5 (denitrification hotspot) and U3 (plume entry) are missing. [src: enigma_sso_asv_ecology] The denitrification and iron oxidation hotspot interpretations are based on sediment, and the report says groundwater validation at these wells would substantially strengthen the plume model. [src: enigma_sso_asv_ecology]

## Temporal stability of groundwater

Groundwater communities at 5 wells sampled 9 days apart (Sep 9 versus Sep 18, 2024) show short-term stability, and spatial identity dominates over date. [src: enigma_sso_asv_ecology] See [[concepts/temporal-stability-of-groundwater-communities]].

| Factor | R² | p | Report's reading |
|---|---|---|---|
| Well | 49.9% | 0.001 | Spatial identity dominates [src: enigma_sso_asv_ecology] |
| Filter size | 10.1% | 0.001 | Free-living and particle-associated communities are distinct [src: enigma_sso_asv_ecology] |
| Depth (SZ) | 2.5% | 0.430 | Minor SZ1 versus SZ2 effect [src: enigma_sso_asv_ecology] |
| Date | 0.8% | 0.998 | No detectable temporal change [src: enigma_sso_asv_ecology] |

- The variation hierarchy is temporal (median BC = 0.351) < filter (0.750) < spatial (0.917). The report says this confirms that spatial patterns are temporally stable at the 9-day scale. [src: enigma_sso_asv_ecology]
- Mantel correlation between date-1 and date-2 distance matrices is ρ = 0.867 (p = 0.001), so which wells resemble each other is nearly identical across dates. [src: enigma_sso_asv_ecology]
- The report says this stability strengthens the plume model, because the spatial patterns reflect persistent environmental structure rather than transient fluctuation. It reads the result as supporting persistent geochemical conditions rather than stochastic assembly, and cites Shi et al. 2021. [src: enigma_sso_asv_ecology]

## Guild co-occurrence

Assigning 65 annotated genera to 11 metabolic guilds reveals distinct functional assemblages at each well. [src: enigma_sso_asv_ecology] See [[concepts/metabolic-guild-co-occurrence-and-redox-driven-segregation]]. Guild correlations across the 9 wells:

- Nitrifiers and iron oxidizers co-occur strongly (ρ = +0.95), both concentrated at U3. [src: enigma_sso_asv_ecology] The report describes both as chemolithotrophs exploiting plume-borne NH₄⁺ and Fe²⁺. [src: enigma_sso_asv_ecology]
- Syntrophs and fermenters co-occur (ρ = +0.55), read as anaerobic food web coupling. [src: enigma_sso_asv_ecology] Fermenters produce organic acids and H₂ that syntrophs consume in obligate partnerships with sulfate reducers or methanogens. [src: enigma_sso_asv_ecology] The report says syntrophic fatty acid degradation requires H₂, acetate and formate to stay at low concentrations (McInerney et al. 2009), creating obligate partnerships. [src: enigma_sso_asv_ecology]
- Fermenters and Bdellovibrio predators co-occur (ρ = +0.85). The report reads this as predators tracking prey biomass. [src: enigma_sso_asv_ecology]
- Denitrifiers and syntrophs show ρ = −0.67, read as mutual exclusion across the redox gradient. [src: enigma_sso_asv_ecology] Denitrifiers thrive where nitrate is available under oxidizing conditions, while syntrophs require strictly anaerobic conditions. [src: enigma_sso_asv_ecology] The report says this maps onto canonical redox zonation of contaminated aquifers (Chapelle 2001). [src: enigma_sso_asv_ecology]
- Sulfate reducers and aerobic heterotrophs show ρ = −0.75, which the report calls redox separation at opposite ends of the electron acceptor hierarchy. [src: enigma_sso_asv_ecology]
- The report says the nitrifier–iron oxidizer (ρ = +0.95) and denitrifier–syntroph (ρ = −0.67) correlations give a functional network that overlays the spatial redox gradient. [src: enigma_sso_asv_ecology]

## The plume model

The report says all findings converge on one explanatory model: SSO spatial structure is governed by a contamination plume entering from the northeast and flowing southwest through the saturated zone. It places the SSO downhill and southwest of a source at Oak Ridge Reservation Area 3, which delivers high nitrate, low pH water with uranium, chromium and nickel. [src: enigma_sso_asv_ecology] The explanations it gives for each pattern are:

- Plume entry near upper-east U3, with diagonal flow toward lower-west L7, creates the Column 3 corridor. [src: enigma_sso_asv_ecology]
- East-west turnover exceeds uphill-downhill turnover because the plume edge runs laterally across the grid, so communities track contamination rather than topography. [src: enigma_sso_asv_ecology]
- U3, M6 and L7 share composition because they intercept the flow path and share geochemical exposure despite different rows. [src: enigma_sso_asv_ecology]
- Depth dominates well identity because the plume travels through SZ1/SZ2: deep samples are affected and shallow samples are background. [src: enigma_sso_asv_ecology]
- M5 is the denitrification hotspot, and the report proposes it locates the precise mixing zone where plume nitrate meets background organic carbon. It calls this a prediction to be validated once SSO geochemistry is loaded into CORAL. [src: enigma_sso_asv_ecology]

### Testable predictions

The report lists predictions that data not yet analysed could test:

- SSO nitrate concentration, pH and metal levels, once loaded into CORAL, should show a NE→SW gradient, with highest contamination at U3/M6 and lowest at M4/U1. [src: enigma_sso_asv_ecology]
- Metals in nearby EU/ED wells (100WS/27WS bricks, 90–120 m NE of SSO) should confirm a plume approaching from the northeast, with concentrations decreasing toward the SSO. [src: enigma_sso_asv_ecology]
- In pump test groundwater (Brick 460-462, wells L8/M5/U2), Rhodanobacter should be highest at M5 (mixing zone) and lower at L8 and U2. [src: enigma_sso_asv_ecology]
- The 18 SSO isolate genomes from M6-C2 should encode anaerobic metabolisms (fermentation, sulfate reduction), consistent with M6's position in the plume core. [src: enigma_sso_asv_ecology]

## Data and Methods

The data are 9 wells on a 3×3 grid, 23,458 ASVs (amplicon sequence variants) and 37 sediment core samples aggregated per well. The 16S ASV data, sample metadata and well coordinates come from the enigma_coral collection (sdt_sample, sdt_location, sdt_community, ddt_ndarray, and bricks ddt_brick0000457-459 and ddt_brick0000477-479). A comparison of groundwater and sediment communities at the same well is also reported. The temporal analysis uses groundwater from 5 wells on two dates in 2024. Tests include Mantel, Procrustes, PERMANOVA, Spearman correlation and Bray-Curtis dissimilarity. Functional calls come from multi-resolution functional inference at class and genus level. [src: enigma_sso_asv_ecology]

## Caveats and Open Work

- Distance-decay is significant (ρ = 0.323, p = 0.029), while the Procrustes grid correspondence (p = 0.080) and east-west alignment (p = 0.092) are marginal. [src: enigma_sso_asv_ecology]
- Genus-level functional inference covers 21% of the data, so the process map rests on partial coverage. [src: enigma_sso_asv_ecology] The report puts this as 21% of total reads (65 of 1,038 genera), which makes process abundances lower bounds. [src: enigma_sso_asv_ecology]
- Functional inference relies on literature-based trait assignments, and class-level trait scores are consensus estimates. [src: enigma_sso_asv_ecology]
- Species-level classification is ~0%, and genus-level classification covers only 44% of sediment reads. [src: enigma_sso_asv_ecology]
- The plume corridor, plume model and redox-ladder reading are the report's interpretations of the patterns. [src: enigma_sso_asv_ecology]
- SSO geochemistry (221 sample tubes registered in CORAL) has not been loaded, so the plume model awaits geochemical confirmation. [src: enigma_sso_asv_ecology] The M5 mixing-zone prediction awaits the same validation. [src: enigma_sso_asv_ecology]
- The largest-dissimilarity pair is given as U3–L9 in one place and U3–M4 in another. [src: enigma_sso_asv_ecology]
- Sediment cores were collected once per well (Feb-Mar 2023), with no within-well temporal replication. [src: enigma_sso_asv_ecology] One core sampling event cannot show temporal plume dynamics or community response. [src: enigma_sso_asv_ecology]
- Sediment cores (Feb-Mar 2023) and groundwater (Sep 2024) were collected 18 months apart, so seasonal or plume dynamics could confound the comparison. [src: enigma_sso_asv_ecology]
- Groundwater ASV data exist for only 5 of 9 wells, missing M5 and U3. [src: enigma_sso_asv_ecology]
- The temporal result covers only a 9-day window at 5 wells. Depth (p = 0.430) and date (p = 0.998) were not significant there. [src: enigma_sso_asv_ecology]
- The zone counts in the depth description (VZ 33, VSZ 25, SZ1 54, SZ2 45) are given for 37 samples as the report writes them. [src: enigma_sso_asv_ecology]

The report proposes these next steps:

- Load the 221 registered geochemistry samples (metals, IC/TOC, isotopes, NH₃/NO₂) into CORAL to correlate community composition directly with environmental measurements and validate or refute the plume model. [src: enigma_sso_asv_ecology]
- Extract the pump test ASV data (Brick 460-462, wells L8/M5/U2) as a third temporal snapshot (Mar 2024) to test the M5 denitrification hotspot prediction and add temporal resolution. [src: enigma_sso_asv_ecology]
- Use the 16S sequences in Bricks 457/460/477 for weighted UniFrac, which may be more sensitive to plume effects than Bray-Curtis on ASV counts. [src: enigma_sso_asv_ecology]
- Run shotgun metagenomics at the same spatial resolution to confirm functional inferences now based on taxonomy-to-trait mapping and to capture the 56% of reads without genus-level classification. [src: enigma_sso_asv_ecology]
- Repeat 16S profiling across seasons and plume dynamics to reveal whether community structure tracks plume fluctuations in real time. [src: enigma_sso_asv_ecology]

## Slots Into

- [[concepts/meter-scale-spatial-structure-and-distance-decay-of-subsurface-communities]]: significant distance-decay over ~6 m, with no hillslope alignment, and plume structuring at sub-decameter resolution. [src: enigma_sso_asv_ecology]
- [[concepts/depth-and-hydrogeological-zonation-of-subsurface-microbial-communities]]: hydrogeological zone explains 27.5% of variance, and well identity is not significant. [src: enigma_sso_asv_ecology]
- [[concepts/taxonomy-based-functional-inference-of-biogeochemical-processes-and-the-redox-ladder]]: the report reads process peaks as following a redox ladder across wells, with annotation covering 21% of reads. [src: enigma_sso_asv_ecology]
- [[concepts/attached-versus-planktonic-communities-in-groundwater-and-sediment]]: same-well groundwater and sediment differ (median BC = 0.424). [src: enigma_sso_asv_ecology]
- [[concepts/metabolic-guild-co-occurrence-and-redox-driven-segregation]]: guild correlations from ρ = +0.95 to −0.75. [src: enigma_sso_asv_ecology]
- [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure]]: the U3–M6–L7 corridor aligned with the plume path, with geochemical predictions still untested. [src: enigma_sso_asv_ecology]
- [[concepts/temporal-stability-of-groundwater-communities]]: well R² = 49.9% against date R² = 0.8% over 9 days. [src: enigma_sso_asv_ecology]
