---
type: "Summary"
description: "Summary of the project Lab Fitness Predicts Field Ecology at Oak Ridge."
doc_type: "short"
full_text: "sources/lab_field_ecology__REPORT.md"
---
# Lab Fitness Predicts Field Ecology at Oak Ridge

This report asked whether laboratory fitness measured in the [[entities/fitness-browser]] (FB) predicts which genera are abundant at [[entities/oak-ridge-reservation|Oak Ridge]] field sites, using [[entities/enigma]] CORAL community and geochemistry data. Its main answer is that an aggregate lab metal tolerance score did not significantly predict field abundance, but individual genus abundances did correlate with [[entities/uranium]] for 5 of 11 tested genera. The evidence is correlational and rests on genus-level data. The report also cautions that its 108 overlapping samples may not capture the full range of Oak Ridge geochemistry. It proposes follow-up work: species-level matching, multivariate models, per-metal scores, temporal analysis and adding Rhodanobacter to the Fitness Browser. [src: lab_field_ecology]

## Key Findings

### Which Fitness Browser genera occur at Oak Ridge

Of 26 unique genera in the Fitness Browser, 14 were detected in Oak Ridge groundwater communities by 16S amplicon sequencing. The most prevalent were Sphingomonas (93% of 108 sites), Pseudomonas (91%) and Caulobacter (82%). Desulfovibrio, the primary ENIGMA model organism, was detected at only 34% of sites, with a maximum relative abundance of 0.09%. Of the 14 detected genera, 11 had enough prevalence (at least 10 sites) for correlation analysis. Shewanella, Dechlorosoma and Marinobacter were excluded for low prevalence (<10 sites). [src: lab_field_ecology]

The report states that Rhodanobacter dominates contaminated Oak Ridge wells (Carlson et al. 2019). It also states that Rhodanobacter is not in the Fitness Browser. [src: lab_field_ecology]

### Genus abundance and uranium (H2, partially supported)

After Benjamini-Hochberg false discovery rate (BH-FDR) correction, 5 genera correlated significantly with uranium. Two rose and three fell with uranium. The report reads this as partial support for H2, consistent with geochemistry shaping community structure. [src: lab_field_ecology]

| Genus | Spearman rho | p-value | FDR q | Direction at high uranium |
|---|---|---|---|---|
| Herbaspirillum | +0.336 | 3.8e-4 | 0.001 | More abundant [src: lab_field_ecology] |
| Bacteroides | +0.264 | 0.006 | 0.013 | More abundant [src: lab_field_ecology] |
| Caulobacter | -0.411 | 1.0e-5 | 1.1e-4 | Less abundant [src: lab_field_ecology] |
| Sphingomonas | -0.382 | 4.5e-5 | 2.5e-4 | Less abundant [src: lab_field_ecology] |
| Pedobacter | -0.266 | 0.005 | 0.013 | Less abundant [src: lab_field_ecology] |

Azospirillum was marginal after correction (rho=+0.20, p=0.042, q=0.077). Desulfovibrio (rho=0.022, p=0.82) and Pseudomonas (rho=-0.059, p=0.55) showed no correlation despite being ENIGMA model organisms. The Desulfovibrio null is weak evidence, because its rarity makes correlation analysis unreliable. [src: lab_field_ecology]

The report interprets Caulobacter and Sphingomonas as sensitive indicators of uranium contamination and Herbaspirillum and Bacteroides as possible tolerant colonizers. [src: lab_field_ecology] This is an interpretation, not a tested result.

### Lab tolerance versus field abundance (H1, rejected)

The report defines the lab metal tolerance score as negative mean fitness under stress, where higher means more tolerant. Its correlation with the high-uranium/low-uranium field abundance ratio was suggestive but not significant (Spearman rho=0.503, p=0.095, n=12 genera). The trend ran in the predicted direction, but the small number of genera limits statistical power. The report nonetheless describes H1 as rejected. [src: lab_field_ecology]

### Community shifts (H3, partially supported)

Sites split at the median uranium concentration showed distinct community compositions. Rare-biosphere taxa and subsurface specialists became more prominent at contaminated sites. The report calls H3 partially supported. In its reading the shift is not simply toward more metal-tolerant organisms. It reflects broader restructuring of rare taxa, redox conditions and carbon/energy sources. [src: lab_field_ecology]

### Context from the literature

The report relates its results to earlier work:
- Carlson et al. (2019) showed that low pH with elevated uranium and metals selectively inhibits non-Rhodanobacter taxa at Oak Ridge. The report calls this consistent with its Caulobacter and Sphingomonas depletion. [src: lab_field_ecology]
- Peng et al. (2022) found that Oak Ridge Rhodanobacter strains acquired heavy metal resistance by horizontal gene transfer. [src: lab_field_ecology] The report says this parallels its costly_dispensable_genes finding that metal resistance genes are enriched in the accessory genome. [src: lab_field_ecology]
- Michael et al. (2024) demonstrated reproducible succession after carbon amendments. The report says its uranium correlations support deterministic geochemical responses. [src: lab_field_ecology]
- LaSarre et al. (2020) showed that coculture interactions are not necessarily predictable a priori from single-organism fitness. The report says this parallels its lab-versus-field result. [src: lab_field_ecology]
- Price et al. (2018) generated the Fitness Browser data used here. [src: lab_field_ecology]

### Novelty claims

The report claims the first test of whether FB lab fitness predicts field ecology at sites where many FB organisms were isolated. It also claims to be the first study directly linking FB lab fitness data to ENIGMA CORAL field community composition across a geochemical gradient. It describes the previously undocumented ENIGMA CORAL database as rich in community and geochemistry data suitable for ecological analysis. [src: lab_field_ecology]

## Data and Methods

Geochemistry came from `enigma_coral.ddt_brick0000010` via Spark, with metal concentrations per sample for 108 sites. Community data came from `enigma_coral.ddt_brick0000459`, with amplicon sequence variant (ASV) counts per community in 868K rows. ASV-to-genus mappings came from `enigma_coral.ddt_brick0000454`, with 627K rows. Fitness Browser per-gene fitness covered 43 organisms. Genus-level abundance was a matrix of 1,391 genera by 108 samples. Fourteen FB genera had prevalence and abundance statistics. Multiple communities per sample (different filter sizes, replicates) were aggregated. [src: lab_field_ecology]

## Caveats and Open Work

The report proposes several reasons lab tolerance may not predict field abundance:
- **Multidimensional niche.** Sites vary in pH, redox potential, carbon sources, sulfate, nitrate and other parameters, so a tolerant organism may lack the needed metabolism. [src: lab_field_ecology]
- **Community interactions.** Competition, cross-feeding and syntrophy are absent from single-organism lab fitness. [src: lab_field_ecology]
- **Genus-level resolution.** Amplicon data resolve only to genus, but FB organisms are specific strains, and Pseudomonas contains thousands of species with different ecologies. [src: lab_field_ecology]
- **Temporal dynamics.** Geochemistry is a snapshot, whereas community composition reflects history and colonization. [src: lab_field_ecology]
- **Rare Desulfovibrio.** Its low abundance makes correlation unreliable. [src: lab_field_ecology]

Further limits:
- The 108 samples may not capture the full range of Oak Ridge geochemistry. [src: lab_field_ecology]
- Confounders (pH, dissolved oxygen, carbon sources) were not controlled. [src: lab_field_ecology]
- The tolerance score is a crude aggregate. Condition-specific scores such as uranium-only fitness would be more informative. [src: lab_field_ecology]
- Only 12 genera had enough data for the tolerance correlation. [src: lab_field_ecology]
- Rhodanobacter, the genus that dominates contaminated wells, is absent from the Fitness Browser. [src: lab_field_ecology]

### Next analyses the report proposes

- **Species-level resolution.** Use metagenomic data, if available in the ENIGMA CORAL genome/assembly tables, instead of 16S amplicons to match FB organisms at species or strain level. [src: lab_field_ecology]
- **Multivariate analysis.** Use canonical correlation analysis (CCA) or RDA to model community composition against several geochemical variables at once, controlling for pH, redox and carbon sources. [src: lab_field_ecology]
- **Condition-specific fitness.** Compute per-metal fitness scores, such as uranium-specific and chromium-specific, instead of the aggregate. Correlate each with the matching metal concentration at each site. [src: lab_field_ecology]
- **Temporal analysis.** The ENIGMA samples span multiple dates, so test whether community changes over time track geochemical changes. [src: lab_field_ecology]
- **Rhodanobacter analysis.** Adding Rhodanobacter to the Fitness Browser would be a high-impact target. [src: lab_field_ecology]

## Slots Into

- [[concepts/laboratory-fitness-as-a-predictor-of-field-abundance]]: the tolerance score showed only a non-significant trend (rho=0.503, p=0.095, n=12). [src: lab_field_ecology]
- [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure]]: 5 of 11 tested genera correlated with uranium after FDR correction. [src: lab_field_ecology]
- [[concepts/genus-level-amplicon-resolution-and-rare-taxon-limits-in-matching-reference-organisms-to-field-data]]: genus-level amplicon data prevent species/strain-level matching to FB organisms. [src: lab_field_ecology] Separately, Desulfovibrio's rarity makes correlation analysis unreliable. [src: lab_field_ecology] The report proposes metagenomic data as a route to species or strain level. [src: lab_field_ecology]
- [[concepts/accessory-conservation-of-metal-and-antibiotic-resistance-genes]]: the report says its earlier finding of accessory enrichment of metal resistance genes parallels Peng et al. [src: lab_field_ecology]
- [[entities/rhodanobacter]]: the report says Rhodanobacter dominates contaminated Oak Ridge wells but is not in the Fitness Browser. [src: lab_field_ecology]
