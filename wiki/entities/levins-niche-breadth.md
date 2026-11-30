---
type: "Method"
description: "A standardised index (B_std) of how evenly a taxon is distributed across habitat categories, here computed per genus from MicrobeAtlas habitat categories."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
aliases: ["B_std", "Levins' B", "Levins' B_std"]
---
# Levins' niche breadth

This page covers Levins' niche breadth, a standardised index (B_std) of how evenly a taxon is distributed across habitat categories, computed per genus from [[entities/microbeatlas|MicrobeAtlas]] habitat categories. The evidence comes from two reports. In one, the primary association with B_std did not change when the analysis was restricted to better-sampled genera. [src: comprehensive_metal_ecology] Both reports also state caveats about what the index measures. [src: microbeatlas_metal_ecology]

## Key facts

- The comprehensive_metal_ecology report computed Levins' B_std from MicrobeAtlas Env_Level_1 habitat categories, not from soil chemistry. This keeps the niche-breadth and metal-concentration axes independent. [src: comprehensive_metal_ecology]
- The microbeatlas_metal_ecology report provides data/otu_niche_breadth.csv with 98,919 rows, holding Levins' B_std and n_envs per OTU (operational taxonomic unit). [src: microbeatlas_metal_ecology]
- Its notebook 02_niche_breadth.ipynb computes both from 260M OTU × sample observations. [src: microbeatlas_metal_ecology]
- Exploratory diagnostics found B_std identical in the two datasets P1 and P5, because both use the same MicrobeAtlas Env_Level_1 computation. The report says this rules out a response-variable artefact. [src: comprehensive_metal_ecology]

## Phylogenetic signal

B_std is strongly phylogenetically structured in bacteria and weakly so in archaea. Pagel's λ for bacterial B_std is 0.787 (p = 7.9×10⁻¹⁰² by likelihood ratio test, 1,264 genera). For archaea it is 0.197 (p = 1.1×10⁻⁵ by likelihood ratio test, 132 genera). The raw ordinary least squares correlation between mean metal type diversity and B_std is modest (r ≈ 0.21). The report says this reflects baseline phylogenetic structure in both variables. [src: microbeatlas_metal_ecology] See [[concepts/phylogenetic-signal-of-gene-content-and-traits]].

## Robustness checks

### Sample depth

Genera detected in fewer MicrobeAtlas samples may have less reliable niche-breadth estimates. The comprehensive_metal_ecology report reran the primary bacterial phylogenetic generalized least squares (PGLS) analysis restricted to genera with at least 10, 20 and 50 MicrobeAtlas samples. The estimate stayed at β = −0.021 at every threshold. [src: comprehensive_metal_ecology]

| Minimum samples | Genera | β | SE | p |
|---|---|---|---|---|
| ≥10 | 1,572 | −0.021 | 0.00368 | 1.38×10⁻⁸ [src: comprehensive_metal_ecology] |
| ≥20 | 1,570 | −0.021 | 0.00368 | 1.69×10⁻⁸ [src: comprehensive_metal_ecology] |
| ≥50 | 1,559 | −0.021 | 0.00370 | 2.22×10⁻⁸ [src: comprehensive_metal_ecology] |

The report concludes that sparse MicrobeAtlas detection does not drive the primary association. [src: comprehensive_metal_ecology]

### Bootstrap

The report bootstrapped genus-level mean B_std 100 times. Each resampling drew n_otus values from N(mean, SD) and clipped them to [0, 1]. Genera with a single OTU were held at a fixed point estimate. The bootstrap mean correlated almost perfectly with the original estimate (Pearson r = 0.99869). The maximum |Δ| per genus was 0.064, driven by boundary effects in extreme-valued genera. [src: comprehensive_metal_ecology]

### Leave-one-environment-out and strict prevalence

The microbeatlas_metal_ecology report excluded each of 13 MicrobeAtlas categories in turn. It row-normalised prevalences over the remaining 12 environments, recomputed B_std with J=12 and reran PGLS. It also recomputed niche breadth with a strict threshold: an OTU counted as present in an environment only if it appeared in ≥5% of samples in that category. This reduces detections from contamination, cross-sample bleed-through or rare transient events. [src: microbeatlas_metal_ecology] See [[concepts/robustness-and-replication-of-niche-breadth-associations]].

## Caveats

- B_std corrects for unequal environment sizes. It cannot correct for missing environments or for differences in detection probability. [src: microbeatlas_metal_ecology]
- B_std from 16S OTUs may contain noise from coarse OTU–genus matching and MicrobeAtlas annotations. [src: comprehensive_metal_ecology]
- Genus-level aggregation of OTU niche scores is a proxy. A genus may look broad-niched because different species occupy different habitats, not because any one organism is a true generalist. [src: microbeatlas_metal_ecology]

Related: [[summaries/comprehensive_metal_ecology__REPORT]], [[summaries/microbeatlas_metal_ecology__REPORT]].
