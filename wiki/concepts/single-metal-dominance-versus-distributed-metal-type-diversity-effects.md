---
type: "Concept"
description: "Whether a metal-diversity association is driven by one metal, by within-genus outlier species, or is spread across metal types; covers leave-one-metal-out and within-genus variance tests."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Single-metal dominance versus distributed metal-type diversity effects

Two reports test whether a metal-diversity association with niche breadth rests on one metal, on outlier species within genera, or on many metal types together. In the genus-level MicrobeAtlas analysis, no single-metal exclusion retains significance, but every exclusion keeps a positive coefficient, and within-genus variance does not explain the result. [src: microbeatlas_metal_ecology] The bacterial MAG (metagenome assembled genomes) analysis in comprehensive_metal_ecology shows negative associations for all 9 metals tested. [src: comprehensive_metal_ecology] The evidence is consistent with a distributed effect, but the report says it cannot fully rule out a near-threshold result. [src: microbeatlas_metal_ecology]

## Literature Context

The one candidate paper is only indirectly relevant. It is a survey of aluminum-tolerant bacterial communities in rice paddy soils, with soil pH from 3.6 to 8.7 [PMID 35166564](https://pubmed.ncbi.nlm.nih.gov/35166564/). The abstract reports that soluble Al3+ increased significantly in acidic soil with pH <5.1. Acidic soils held abundant and diverse Al-tolerant microorganisms, including Clostridium, Bacillus, Paenibacillus, Desulfitobacterium and Desulfosporosinus. Their association network was more complex than in neutral and alkaline soils [PMID 35166564](https://pubmed.ncbi.nlm.nih.gov/35166564/).

The paper also says that the influential taxa in the network had a broader niche and contained more antioxidant functional genes to resist Al stress [PMID 35166564](https://pubmed.ncbi.nlm.nih.gov/35166564/). This is a statement about network-influential taxa. It is not a general finding that all taxa carrying Al resistance genes have broader niches. The evidence available here is the abstract only, and it gives no test of niche breadth against metal-gene content across lineages.

The paper does not test the question on this hub page, which is whether a metal-diversity association is driven by one metal, by within-genus outlier species, or is spread across metal types. It has no leave-one-metal-out analysis, no within-genus variance test and no phylogenetic regression. It studies one metal, aluminum, in one habitat type, so it cannot speak to a distributed effect across metals.

The corpus findings therefore extend the literature rather than conflict with it. The MicrobeAtlas genus-level analysis found no leave-one-out model significant, with every p > 0.10, but every model kept a positive coefficient. The report reads this as a distributed effect and also concedes that it cannot exclude a near-threshold result that lost power. The MAG analysis found all nine metal-specific gene sets negatively associated with niche breadth after FDR correction. The paddy-soil paper is loosely compatible with the general idea that metal-linked genes relate to niche breadth. It adds an aluminum-specific, pH-dependent context, and the Al-gene sets in the MAG analysis are a possible bridge to it. It does not support or weaken the distributed-effect reading. The corpus claims about single-metal dominance, within-genus outliers and uniformity across metals have no direct counterpart in the candidate evidence, so they remain novel within this evidence set.

## Leave-one-metal-out tests in genera

The genus-level result is positive when all 7 metals are included, and it weakens when any one metal is removed. The original PGLS (phylogenetic generalized least squares) with all 7 metals gave β = +0.0215, SE = 0.0056, p = 1.5×10⁻⁴. For each of Hg, As, Cu, Zn, Cd, Cr and Ni, the report recomputed species-level metal-type counts without that metal, aggregated to genus and reran PGLS. None of the 7 models stayed significant; all had p > 0.10. The direction stayed positive in all 7. [src: microbeatlas_metal_ecology]

| Metal excluded | β | SE | p | BH-FDR q (Benjamini-Hochberg false discovery rate) |
|---|---|---|---|---|
| Hg | +0.0082 | 0.0069 | 0.233 | 0.313 [src: microbeatlas_metal_ecology] |
| As | +0.0039 | 0.0061 | 0.518 | 0.572 [src: microbeatlas_metal_ecology] |
| Cu | +0.0102 | 0.0065 | 0.115 | 0.187 [src: microbeatlas_metal_ecology] |
| Zn | +0.0095 | 0.0064 | 0.140 | 0.212 [src: microbeatlas_metal_ecology] |
| Cd | +0.0084 | 0.0064 | 0.186 | 0.258 [src: microbeatlas_metal_ecology] |
| Cr | +0.0088 | 0.0064 | 0.173 | 0.255 [src: microbeatlas_metal_ecology] |
| Ni | +0.0095 | 0.0064 | 0.140 | 0.212 [src: microbeatlas_metal_ecology] |

The report reads this as an effect spread across the range of metal-type diversity, not driven by one dominant metal. It also reads it as showing that a single category's spurious annotations would not explain the result. These models do not survive FDR correction, and the report attributes this to reduced predictor variance. Excluding one metal lowers the maximum diversity score from 7 to 6, which compresses predictor variance and costs power. [src: microbeatlas_metal_ecology]

### Limit on the interpretation

Loss of significance fits two readings. One is a distributed signal in which each metal type contributes. The other is an original finding near the threshold, pushed below it by the compressed range. The consistently positive β favours the first reading, but the report says the two cannot be definitively separated without a larger metal-type vocabulary. [src: microbeatlas_metal_ecology]

The "other" metal category covers 17% of annotated clusters and may include weaker hits. Excluding it would give a 6-metal analysis with Hg, As, Cu, Zn, Cd, Cr and Ni only. [src: microbeatlas_metal_ecology] See [[concepts/validity-of-curated-metal-gene-annotation]] for annotation validity.

## Within-genus outlier species

Outlier species do not appear to inflate the genus-level association. The report computed the within-genus standard deviation of metal-type counts across species, z-scored it, and added it to the main PGLS. With that covariate, z-scored mean metal types stayed associated with niche breadth (β = +0.0189, SE = 0.0060, p = 0.0016). In the report's table this model has BH-FDR q = 0.007 and is marked significant. The within-genus SD was not a significant predictor (β = +0.0074, SE = 0.0055, p = 0.181). [src: microbeatlas_metal_ecology]

The report concludes that a few outlier species are not pushing genera into the high-diversity category in a way that inflates the association. It also concludes that genus aggregation does not hide a species-level confound. [src: microbeatlas_metal_ecology]

## Uniformity across metals in MAGs

In the bacterial global MGnify MAG niche-breadth analysis, metal-specific KO (KEGG ortholog) sets all show significant negative associations. This is a different dataset and a different outcome from the genus PGLS, so the two sets of numbers should not be compared directly. The report finds the effect uniform across 9 chemically diverse metals, all FDR-significant, and says this argues against any single element driving the signal. [src: comprehensive_metal_ecology]

| Metal | KOs | β | BH-FDR p |
|---|---|---|---|
| Tl | 45 | −0.027 | 1.1×10⁻⁸ [src: comprehensive_metal_ecology] |
| Fe | 98 | −0.025 | 1.2×10⁻⁷ [src: comprehensive_metal_ecology] |
| Ni | 84 | −0.025 | 1.9×10⁻⁷ [src: comprehensive_metal_ecology] |
| Zn | 67 | −0.023 | 1.1×10⁻⁶ [src: comprehensive_metal_ecology] |
| Al | 34 | −0.023 | 8.8×10⁻⁶ [src: comprehensive_metal_ecology] |
| Co | 101 | −0.022 | 3.9×10⁻⁶ [src: comprehensive_metal_ecology] |
| S | 74 | −0.021 | 4.9×10⁻⁵ [src: comprehensive_metal_ecology] |
| Cu | 71 | −0.019 | 7.7×10⁻⁵ [src: comprehensive_metal_ecology] |
| Mn | 34 | −0.017 | 3.8×10⁻⁴ [src: comprehensive_metal_ecology] |

## Related single-driver checks in other reports

Other reports ran similar single-driver checks. Excluding SynE reduced metal–NaCl overlap from 39.8% to 36.7% (3,739/10,183), which the report reads as showing the finding was not driven by SynE. [src: counter_ion_effects] See [[entities/synechococcus-elongatus]]. In gc_ecotype_ecology, the within-species GC signal is broadly distributed across taxa and habitats, not concentrated in one clade. [src: gc_ecotype_ecology] In metal_fitness_atlas, core enrichment held after duplicate-strain removal (OR (odds ratio) = 2.065, p = 5.9e-141, against OR = 2.083, p = 4.3e-162 with all organisms), and the report concludes it is not driven by Pseudomonas overrepresentation. [src: metal_fitness_atlas]

## Tensions

- The leave-one-out genus results lose significance in every case [src: microbeatlas_metal_ecology], yet the report reads them as support for a distributed effect. [src: microbeatlas_metal_ecology] It also allows that they may reflect a near-threshold result under compressed range. [src: microbeatlas_metal_ecology]
- Soil data leave open whether COG-metal associations are metal-specific or a generic stress response to multi-metal contamination. [src: soil_metal_functional_genomics] This is an unresolved question, not a result.
- A categorical phylum control is described as coarse in the phage-defense report. A full phylogenetic mixed model would test whether a pattern is independent of ancestry or partly within-genus. [src: phage_defense_arsenal]

## Open Directions

- Rebuild the metal-type vocabulary with more than 7 categories and repeat leave-one-out PGLS. This would separate a distributed signal from a near-threshold result.
- Run leave-one-out on the MAG KO sets and on the genus data with the same metals. This would test whether the MAG uniformity matches the genus pattern.
- Compare leave-one-out models with permutation-matched random predictor compression. This would show how much of the lost significance is pure power loss.
- Fit a phylogenetic mixed model that includes within-genus structure for other arms-race-style associations. This would address the ancestry question the phage-defense report left open.
