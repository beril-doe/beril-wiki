---
type: "Summary"
description: "Summary of the project Global Biogeography of Environmental Bacterial Metal Resistance."
doc_type: "short"
full_text: "sources/metal_resistance_global_biogeography__REPORT.md"
---
# Global Biogeography of Environmental Bacterial Metal Resistance

This report asks where metal-resistant bacteria occur across the globe, using environmental metagenome-assembled genomes (MAGs, metagenome assembled genomes) from MGnify. Its main answer is that metal resistance is rare overall (2.8% of georeferenced MAGs) but spatially and biome-wise uneven. The report labels its status preliminary: data extraction and coordinate retrieval are complete, while the spatial analysis and figures were pending at the first stage. Its later spatial analysis reports hotspots and biome differences. The sampling-effort checks that would firm them up are still open. [src: metal_resistance_global_biogeography] See [[entities/kescience-mgnify]] and [[entities/amrfinderplus]] for the data source and annotation tool, and [[concepts/geographic-and-biome-distribution-of-environmental-metal-resistance]] for the wider topic.

## Key Findings

### Dataset and coordinate coverage

The report extracted 260,652 environmental MAGs from MGnify, and 30,497 remained after filtering host-associated biomes. Of these, 22,356 MAGs have usable geospatial coordinates, which is 73.3% coordinate coverage of the environmental MAG set. Retrieval through the ENA batch application programming interface (API) returned 24,511 sample records, of which 16,964 (69.2%) have valid latitude/longitude pairs, leaving a 30.8% spatial data gap. [src: metal_resistance_global_biogeography]

The report first read the 30.8% gap as a data-quality finding. It said the gap implies substantial geographic blind spots for any public-archive global map of metal resistance. The later spatial analysis corrects this reading. The gap is per-sample, not geographic: it reflects samples without coordinates, not grid cells with no samples. None of the 532 MAG grid cells lacks ENA coordinate coverage, so the ENA coordinate file already covers every area in the MAG coordinate dataset. The report still lists as open which biomes are most underrepresented in geospatial metadata. [src: metal_resistance_global_biogeography] See [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]].

### Global prevalence

Metal resistance is rare in the global environmental MAG pool. Only 2.8% of the 22,356 MAGs with coordinates carry at least one metal resistance type. The report states this is substantially lower than implied by reporting on the 30,497 filtered MAG set. It contrasts this with a 21.8% prevalence of type IV secretion system (T4SS). From the contrast it concludes that AMRFinderPlus metal-resistance genes and T4SS horizontal-gene-transfer (HGT) machinery are distinct features that are not uniformly co-distributed. [src: metal_resistance_global_biogeography] See [[concepts/metal-resistance-co-occurrence-with-mobile-gene-transfer-hubs]].

### Spatial hotspots

Metal-resistant genomes are not uniformly distributed among the 22,356 georeferenced MAGs. The hotspot analysis uses a 5° grid with 289 cells holding at least 5 MAGs. It applies Fisher's exact test with Benjamini–Hochberg (BH) false discovery rate (FDR) correction. It finds 11 significant hotspots (odds ratio, OR, >2 and q<0.05) and 3 coldspots (OR<0.5 and q<0.05). [src: metal_resistance_global_biogeography]

- The top hotspot is the Atacama/Andean region of Chile (lat=-25°, lon=-70°). It has 21.8% prevalence, OR=9.83, q=7.6e-12 and n=101 MAGs. [src: metal_resistance_global_biogeography]
- Eastern and central USA clusters (lat=40°, lon=-80° and -90°) have OR=7.9 and 6.3. [src: metal_resistance_global_biogeography]
- An East/Southeast Asia cluster (lat=25-30°, lon=105-120°) has OR=4.4–5.9. [src: metal_resistance_global_biogeography]

These patterns cannot yet be read as regional signals. The report requires hotspot identification and sampling-effort correction before regional patterns can be interpreted. [src: metal_resistance_global_biogeography]

### Biome differences

Biome-stratified prevalence was tested against the global baseline with Fisher's exact test and BH FDR correction. [src: metal_resistance_global_biogeography] Soil is significantly enriched, and marine is significantly depleted. Rhizosphere is not distinguishable from the baseline.

| Biome | MAGs (n) | Prevalence | OR | q |
|---|---|---|---|---|
| Soil | 7,939 | 5.8% | 5.05 | 1.8e-82 [src: metal_resistance_global_biogeography] |
| Rhizosphere | 422 | 1.9% | 0.66 | 0.30, not significant (NS) [src: metal_resistance_global_biogeography] |
| Marine | 13,995 | 1.2% | 0.20 | 9.2e-80 [src: metal_resistance_global_biogeography] |

## Caveats and Open Work

- The report's status is preliminary. [src: metal_resistance_global_biogeography]
- The drafted global map shows metal-resistant MAGs (n_metal_types > 0) against susceptible MAGs, coloured by metal diversity. [src: metal_resistance_global_biogeography] Its cell has a NameError from a missing `import matplotlib.pyplot`, which must be fixed before the spatial analysis. [src: metal_resistance_global_biogeography] Fixing the import in the map cell for the production figure remains pending. [src: metal_resistance_global_biogeography]
- Expedition-level clustering checks for the Atacama and USA clusters are pending. [src: metal_resistance_global_biogeography] The report plans to test whether the Atacama hotspot (OR=9.8) and the USA clusters are single-study artefacts, by checking distinct sample_accession prefixes per hotspot. [src: metal_resistance_global_biogeography]
- It has not yet confirmed that hotspots persist after sampling-effort correction, which would normalise by log(n_MAGs). [src: metal_resistance_global_biogeography]
- The open question of which biomes are most underrepresented in geospatial metadata remains. [src: metal_resistance_global_biogeography]
