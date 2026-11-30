---
type: "Concept"
description: "Whether gene-level fitness effects of different metals correlate across bacteria, how strongly by metal pair, and how conserved this is across organisms; stops at gene-tier and pangenome questions."
sources: ["summaries/counter_ion_effects__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Universal positivity and chemistry-specific magnitude of metal cross-resistance

Across organism-metal pair observations, gene-level fitness effects of different metals correlate positively in almost every case, while the strength of the correlation depends on the metal pair. The main evidence is one cross-organism report ([[summaries/metal_cross_resistance__REPORT]]). Conservation of the magnitude across organisms is only moderate. [src: metal_cross_resistance]

## Universal positivity

Across 317 organism-metal pair observations (28 organisms, 85 unique metal pairs), 98.1% of gene-level fitness correlations were positive (311/317). Also, 99.1% were statistically significant (p < 0.05). No metal pair showed systematic negative cross-resistance in any organism. All 15 metal pairs tested in at least 5 organisms had over 90% sign consistency. The report calls universal positivity the dominant signal. [src: metal_cross_resistance]

The metal-label permutation test was non-significant (p = 0.42). The report says this is because all metal pairs are positive, so shuffling labels does not change the mean. It reads the result as showing that the signal lies in universal positivity, not in specific pair identities. [src: metal_cross_resistance]

The report interprets this positive layer as shared tolerance machinery that repairs metal disruption of protein stability, DNA (deoxyribonucleic acid) integrity, membrane function and cofactor insertion. [src: metal_cross_resistance] This is an interpretation, not a tested mechanism.

## Chemistry-specific magnitude

Magnitude varies by pair. Cobalt-nickel was the strongest pair (median r ≈ 0.58) across 28 organisms spanning Proteobacteria, Bacteroidetes, Firmicutes and Actinobacteria. Aluminum-cobalt and aluminum-nickel were the weakest (median r ≈ 0.30), which fits aluminum's distinct toxicity mechanism. The report reads the pattern as strongest for competing divalent cations (Co, Ni, Zn) and weakest for metals with unique toxicity mechanisms (Al, Mo). Aluminum was the most independent metal in the consensus analysis (mean r = 0.34). In [[entities/desulfovibrio-vulgaris-hildenborough|DvH]], the richest single-organism view with 13 metals, molybdenum was the most independent. Individual organism heatmaps were positive throughout, with the Ni-Co/Co-Zn block consistently among the strongest. [src: metal_cross_resistance]

The consensus matrix gives mean Pearson r, number of organisms and sign consistency per pair:

| Pair | Mean r | Organisms | Sign consistency |
|---|---|---|---|
| Fe-Zn | 0.61 | 6 | 100% [src: metal_cross_resistance] |
| Co-Ni | 0.56 | 28 | 100% [src: metal_cross_resistance] |
| Co-Zn | 0.52 | 18 | 100% [src: metal_cross_resistance] |
| Ni-Zn | 0.51 | 18 | 100% [src: metal_cross_resistance] |
| Cu-Zn | 0.48 | 16 | 100% [src: metal_cross_resistance] |
| Cu-Fe | 0.45 | 7 | 100% [src: metal_cross_resistance] |
| Co-Fe | 0.45 | 7 | 100% [src: metal_cross_resistance] |
| Al-Zn | 0.44 | 13 | 100% [src: metal_cross_resistance] |
| Co-Cu | 0.43 | 24 | 96% [src: metal_cross_resistance] |
| Cu-Ni | 0.43 | 24 | 96% [src: metal_cross_resistance] |
| Al-Fe | 0.38 | 5 | 100% [src: metal_cross_resistance] |
| Fe-Ni | 0.38 | 7 | 100% [src: metal_cross_resistance] |
| Al-Cu | 0.34 | 17 | 94% [src: metal_cross_resistance] |
| Al-Ni | 0.34 | 20 | 95% [src: metal_cross_resistance] |
| Al-Co | 0.30 | 20 | 95% [src: metal_cross_resistance] |

The Fe-Zn value (n = 6) was unexpectedly strong. The report suggests it likely reflects shared disruption of iron-sulfur cluster proteins. Copper-uranium had r = 0.51 (n = 5), and the report says both cause membrane/oxidative damage. [src: metal_cross_resistance]

The report ties Co-Ni to earlier work. Nies (1999, 2003) described Co-Ni-Zn cross-resistance mediated by CzcCBA efflux systems. The report says its gene-level data confirm the Co-Ni pair and show that the entire genome responds similarly, not only efflux genes. It also says its metal-metal correlations reproduce the mechanistic grouping from the counter_ion_effects project. [src: metal_cross_resistance]

## Conservation across organisms

The direction is universal, but the magnitude is only moderately conserved (leave-one-out consensus prediction r = 0.41, Mantel mean r = 0.23). Mantel tests across 351 organism pairs gave mean r = 0.23, with 62% positive. A Spearman comparison of pair rankings (10 common pairs, 12 organisms with at least 5 metals) showed mostly positive agreement. [src: metal_cross_resistance]

The leave-one-out consensus (mean r = 0.41) makes a universal map a useful predictor. However, only 2/28 organisms reached individual significance, so individual organisms deviate meaningfully from the average. [src: metal_cross_resistance]

## Related evidence and caveats

- The report presents its work as the first gene-resolution cross-resistance analysis. It contrasts this with binary MIC studies on 1-5 model organisms and claims a 100× resolution increase and 5× taxonomic breadth increase. [src: metal_cross_resistance]
- Without non-metal stress controls, the report cannot separate universal cross-resistance from general stress caused by all metals. It says this is partially addressed by counter_ion_effects. [src: metal_cross_resistance]
- That project found 4,304 of 10,821 metal-important gene records (39.8%) also important under sodium chloride (NaCl) stress, across 19 organisms and 14 metals. [src: counter_ion_effects] It interprets the overlap as genuine shared biology, not counter-ion contamination. [src: counter_ion_effects] The overlap was uncorrelated with effective chloride concentration across 86 organism × metal pairs. [src: counter_ion_effects] See [[concepts/shared-metal-and-osmotic-stress-fitness-determinants]].
- Metal concentrations differed between experiments, so dose-response effects could influence the estimates. [src: metal_cross_resistance] The metal fitness atlas reports the same limit, for example nickel at 0.01-2.0 mM. [src: metal_fitness_atlas]
- Organisms have 3 to 112 metal experiments, which affects the reliability of per-organism matrices. [src: metal_cross_resistance]
- The 28 organisms are not phylogenetically independent. The report says formal methods such as PGLS (phylogenetic generalized least squares) or independent contrasts would strengthen the conservation claim. [src: metal_cross_resistance]
- A soil study leaves open whether individual COG-metal associations are metal-specific or a generic response to multi-metal contamination. [src: soil_metal_functional_genomics]

## Open Directions

- Rerun the pair correlations with PGLS or independent contrasts, so the Mantel and leave-one-out conservation estimates account for shared ancestry.
- Add non-metal stress experiments as negative controls in the same organisms, to test whether the positive correlations exceed those between any two stresses.
- Normalize experiments by concentration relative to each organism's tolerance threshold, then check whether the Al and Mo independence and the Fe-Zn strength persist.
- Recompute the small-n pairs (Fe-Zn, n = 6; Cu-U, n = 5; Al-Fe, n = 5) once more organisms have data on them.
- Examine why only 2/28 organisms are individually predicted by the consensus, by finding the genes behind each organism's deviations.
