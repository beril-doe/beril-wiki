---
type: "Concept"
description: "How CAZyme class counts and the glycosyl transferase to glycoside hydrolase balance in bacterial genomes differ across biomes, and which lineages drive it; stops short of family-level substrate specificity."
sources: ["summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/t4ss_cazy_environmental_hgt__REPORT.md"]
---
# Biome-level carbohydrate-active enzyme repertoire differentiation

Bacterial genomes differ strongly in carbohydrate-active enzyme (CAZyme) content across biomes. The evidence is one genome-resolved survey of 18 biomes, so it shows association and cannot show cause. [src: cazyme_pangenome_ecology] All six non-zero CAZy classes differ across biomes, and the balance of glycosyl transferases (GT) to glycoside hydrolases (GH) separates degradation-oriented biomes such as rumen from biosynthesis-oriented ones such as marine. Bacteroidota drive the strongest soil GH signal. A second report's environmental MAG results support the hypothesis that type IV secretion system (T4SS) machinery spreads CAZyme diversity across distant bacteria. [src: t4ss_cazy_environmental_hgt] See also [[summaries/cazyme_pangenome_ecology__REPORT]], [[summaries/t4ss_cazy_environmental_hgt__REPORT]], [[entities/glycoside-hydrolases]], [[entities/glycosyl-transferases]] and [[entities/bacteroidota]].

## Literature Context

The candidate papers show that CAZyme repertoires are structured by habitat and lineage, mostly at family resolution and in narrower settings than a pan-biome survey. A curated resource of 43,972 human gut bacterial genomes yielded 475 CAZyme families, with a conserved core of 73 families (15.4%). Taxa fell into four functional clusters, and growth assays on representative strains were consistent with the cluster assignments [PMID 41794458](https://pubmed.ncbi.nlm.nih.gov/41794458/). In piglet gut collections, glycoside hydrolases were the dominant CAZyme category among 266 cultured genomes and 482 MAGs (metagenome-assembled genomes) [PMID 35171009](https://pubmed.ncbi.nlm.nih.gov/35171009/). A separate post-weaning study tracked 294 carbohydrate-active enzymes across porcine gut MAGs and assigned them to taxa [PMID 34370660](https://pubmed.ncbi.nlm.nih.gov/34370660/). Antarctic krill gut isolates and metagenomes were rich in hydrolases, and Flavobacteriaceae and Pseudoalteromonadaceae dominated the carbohydrate-active enzyme capacity [PMID 38466097](https://pubmed.ncbi.nlm.nih.gov/38466097/). In a small comparison of mangrove and terrestrial forest soils, only 15 MAGs were recovered. Carbohydrate-processing differences were organized at the lineage level, and several MAG-reference pairs stayed comparatively conserved [PMID 42785187](https://pubmed.ncbi.nlm.nih.gov/42785187/). Bacteroidetes glycosidases from the human gut have also been reported as a source of cell-penetrating fragments, which shows that GH-rich Bacteroidetes matter beyond digestion. That was a functional screen, not a repertoire comparison [PMID 42425523](https://pubmed.ncbi.nlm.nih.gov/42425523/).

The corpus's central measured claim is that all 6 non-zero CAZy classes differ across 18 biomes. The effect survived genome-size correction and held within all 5 top phyla. Its GT/GH ratio, which it proposes as an ecological metric separating consumers from producers, is an interpretation and was not tested as a separation. The biome-level result is consistent with the literature in direction. The papers above agree that CAZyme content varies with environment and lineage, and that GHs are prominent in the guts of animals. Partial support comes from piglet gut genomes with GH dominance [PMID 35171009](https://pubmed.ncbi.nlm.nih.gov/35171009/). The corpus table shows GH above GT in pig-gut (16.8 versus 10.8) and rumen genomes, but not in every gut biome. Honeybee-gut has GT 18.4 against GH 14.8. The comparison is therefore partial, not a general gut-wide agreement. The Bacteroidota emphasis, with soil Bacteroidota at a mean of 65.3 GH genes, fits the importance of Bacteroidetes glycosidases in gut and marine-animal microbiota [PMID 42425523](https://pubmed.ncbi.nlm.nih.gov/42425523/), [PMID 38466097](https://pubmed.ncbi.nlm.nih.gov/38466097/). The lineage-level organization in forest MAGs also resembles the corpus's lineage-driven pattern, though that study is small [PMID 42785187](https://pubmed.ncbi.nlm.nih.gov/42785187/).

The corpus extends this work by comparing biomes at one class-level resolution across a very large genome set, where the candidates are single-habitat or family-resolved. It does not resolve substrate specificity. Family-level work such as the human gut atlas, with its enrichment of GH30/GH30_9/GH79 in Bifidobacterium [PMID 41794458](https://pubmed.ncbi.nlm.nih.gov/41794458/), shows what the corpus's proposed family-level follow-up could reveal. None of the candidates tests the GT/GH ratio as a predictor of biome or of EPS production, so those claims stay novel and untested. No candidate contradicts the corpus. Its cross-sectional, associational design remains a limit that these studies do not address.

## Class-level differences across biomes

All 6 non-zero CAZy classes differ across 18 biomes by Kruskal-Wallis (KW) test, with all p < 10^-150 after Benjamini-Hochberg false discovery rate (BH-FDR) correction. Class CL contained only zeros and was excluded. The effect survives genome-size correction (KW on per-Mbp residuals). It is also significant within each of the 5 top phyla: Pseudomonadota, Firmicutes_A, Bacteroidota, Bacillota_A and Actinomycetota. The data come from [[entities/kescience-mgnify]], which gives only 7 top-level classes (GH, GT, PL, CE, AA, CB, CL) and no individual families. [src: cazyme_pangenome_ecology]

| Class | KW H | BH-adjusted p |
|---|---|---|
| GT | 12,524 | ≈ 0 [src: cazyme_pangenome_ecology] |
| GH | 7,793 | ≈ 0 [src: cazyme_pangenome_ecology] |
| CB | 7,527 | ≈ 0 [src: cazyme_pangenome_ecology] |
| CE | 2,584 | ≈ 0 [src: cazyme_pangenome_ecology] |
| PL | 893 | 1.1 × 10^-180 [src: cazyme_pangenome_ecology] |
| AA | 767 | 8.3 × 10^-154 [src: cazyme_pangenome_ecology] |

## Biome profiles

Total CAZyme load spans 3.5× across biomes, from barley-rhizosphere (68.5) to marine (21.9). GH genes are 3–4× more abundant in fiber-rich environments than in marine: sheep-rumen 28.9 mean genes, tomato-rhizosphere 31.9, barley-rhizosphere 37.7 and soil 23.5, against 9.0 for marine. GT genes are enriched in soil (22.8) and rhizosphere (20–25) relative to gut biomes (~11–13). [src: cazyme_pangenome_ecology]

Per-biome means (genomes, total CAZy, GH, GT, genome length in Mbp, MAG % where MAG means metagenome assembled genomes):

| Biome | Genomes | Total | GH | GT | Mbp | MAG % |
|---|---|---|---|---|---|---|
| barley-rhizo. | 74 | 68.5 | 37.7 | 24.6 | 4.4 | 67.6 [src: cazyme_pangenome_ecology] |
| tomato-rhizo. | 471 | 60.2 | 31.9 | 22.0 | 4.1 | 95.1 [src: cazyme_pangenome_ecology] |
| soil | 16,628 | 50.7 | 23.5 | 22.8 | 3.9 | 99.1 [src: cazyme_pangenome_ecology] |
| maize-rhizo. | 265 | 50.4 | 25.4 | 19.9 | 3.9 | 94.3 [src: cazyme_pangenome_ecology] |
| sheep-rumen | 1,871 | 49.4 | 28.9 | 15.8 | 2.2 | 99.9 [src: cazyme_pangenome_ecology] |
| zebrafish-fecal | 67 | 41.5 | 19.3 | 18.2 | 4.0 | 100.0 [src: cazyme_pangenome_ecology] |
| cow-rumen | 2,729 | 39.1 | 23.7 | 11.7 | 2.3 | 100.0 [src: cazyme_pangenome_ecology] |
| mouse-gut | 2,847 | 36.2 | 20.0 | 12.9 | 2.5 | 95.4 [src: cazyme_pangenome_ecology] |
| honeybee-gut | 128 | 35.1 | 14.8 | 18.4 | 2.7 | 74.2 [src: cazyme_pangenome_ecology] |
| human-skin | 476 | 32.8 | 14.0 | 15.0 | 2.6 | 88.7 [src: cazyme_pangenome_ecology] |
| marine-sed. | 5,169 | 32.5 | 14.6 | 15.6 | 2.9 | 95.1 [src: cazyme_pangenome_ecology] |
| human-gut | 4,158 | 31.4 | 16.6 | 12.2 | 2.4 | 80.3 [src: cazyme_pangenome_ecology] |
| chicken-gut | 1,286 | 30.5 | 16.4 | 11.4 | 2.3 | 100.0 [src: cazyme_pangenome_ecology] |
| pig-gut | 1,263 | 30.1 | 16.8 | 10.8 | 2.1 | 100.0 [src: cazyme_pangenome_ecology] |
| non-model-fish | 152 | 30.0 | 15.0 | 12.4 | 2.3 | 100.0 [src: cazyme_pangenome_ecology] |
| human-oral | 408 | 25.2 | 11.3 | 11.5 | 1.8 | 100.0 [src: cazyme_pangenome_ecology] |
| marine | 11,132 | 21.9 | 9.0 | 11.0 | 2.4 | 99.5 [src: cazyme_pangenome_ecology] |
| human-vaginal | 249 | 20.5 | 8.9 | 9.0 | 1.7 | 100.0 [src: cazyme_pangenome_ecology] |

## The GT/GH balance

The report proposes the GT/GH ratio as an ecological metric. It separates primarily carbohydrate-consuming (GH-dominant) genomes from carbohydrate-producing (GT-dominant) ones. In rumen genomes, 74% have GH > GT, which the report reads as a response to fiber-rich substrate. In marine genomes, 71% have GT > GH, which the report reads as investment in capsules, biofilms and cell-surface structures in oligotrophic waters. Soil genomes are balanced (GT ≈ GH). The report attributes this to dual demands: degrading plant polysaccharides and making exopolysaccharide for biofilms and soil particle adhesion. The report says the marine and rumen proportions had not been reported before. [src: cazyme_pangenome_ecology]

The report's overall interpretation is that carbohydrate substrate availability constrains genomes. It says fiber-rich rumen, soil and rhizosphere select for large GH repertoires, and oligotrophic marine environments yield relatively more GT. This is an interpretation. The design is cross-sectional, with profiles compared across biomes and not tracked in lineages entering new environments. Whether environment shapes repertoires or repertoires determine environment cannot be told from these data. [src: cazyme_pangenome_ecology]

## Lineages driving the pattern

Bacteroidota in soil carry a mean of 65.3 GH genes. This is the highest phylum–biome combination and 2.8× the Bacteroidota average across biomes. Bacteroidota have the most GH-skewed CAZy profiles, and Pseudomonadota are relatively GT-enriched. The report calls the soil magnitude newly quantified at genome-resolved scale. [src: cazyme_pangenome_ecology] A separate report's digest also describes Bacteroidota as saccharolytic and glycoside-hydrolase-rich (n=577). [src: gene_function_ecological_agora] See [[entities/pseudomonadota]] too.

A separate report on clade-level enrichment found biome enrichments of Mycobacteriaceae (7.88× in host-pathogen), Cyanobacteriia (2.77× in photic aquatic) and Bacteroidota (1.40× in gut/rumen). That report states these show statistical association between focal clades and expected biomes, not causal mechanisms. It leaves open whether environment drives function-class innovation, innovation drives niche occupancy, or a third factor drives both. [src: gene_function_ecological_agora] This **agrees** with the caveat above that cross-sectional biome differences cannot give direction of cause. [src: cazyme_pangenome_ecology, gene_function_ecological_agora]

## Mobile CAZyme content and secretion machinery

The T4SS report's environmental MAG results support the hypothesis that T4SS machinery mediates environmental dissemination of carbohydrate-active enzyme diversity across phylogenetically distant bacteria. [src: t4ss_cazy_environmental_hgt] This is stated as a hypothesis the results support. See [[concepts/horizontal-transfer-of-carbohydrate-active-enzymes-via-conjugative-machinery]].

## Relation to earlier literature

The report cites López-Sánchez et al. (2024). That work found more abundant and diverse CAZymes in soil MAGs than in marine sediment MAGs within Bacteroidia, Gammaproteobacteria and Alphaproteobacteria. The report says its analysis extends this from 37 sediment sites to 18 biomes at 49K-genome scale. It also claims the first genome-resolved CAZyme class-composition analysis at this scale. [src: cazyme_pangenome_ecology]

Sun et al. (2023) showed that CAZyme gene composition differs between free-living and particle-associated marine bacteria. The report says its analysis extends this within-marine observation to a pan-environmental framework. [src: cazyme_pangenome_ecology] Leu et al. (2022), cited in another report, found that marine generalists carry 2–5-fold more CAZymes and 8+ substrate-class transporters per genome. [src: comprehensive_metal_ecology] Andrade et al. (2017) found environment-specific differences between freshwater and soil CAZyme metagenomes in the Caatinga biome. [src: cazyme_pangenome_ecology]

## Limits and proposed follow-up

Family-level substrate specificity is outside what these data resolve. It would need arkinlab_dbcan, which holds only 1,161 MGnify genomes, or 2.3% of the catalog. The report proposes repeating the analysis at CAZy family level (GH1, GH2, etc.) as arkinlab_dbcan grows, to find the substrate degradation pathways enriched in each biome. It also proposes testing whether the GT/GH ratio predicts biome of origin in a held-out set. It further proposes testing whether the ratio correlates with measured EPS production or polysaccharide degradation phenotypes. [src: cazyme_pangenome_ecology]

## Open Directions

- Run the family-level repeat once arkinlab_dbcan coverage grows. It would close the class-level resolution gap.
- Fit the GT/GH ratio as a predictor of biome in a held-out genome set. It would check whether the ratio is a usable ecological metric.
- Compare the ratio with measured exopolysaccharide production or degradation phenotypes. It would test the biological reading of the ratio.
- Track CAZyme profiles within lineages that colonize new environments. It would address the cross-sectional design and the causal-direction gap.
- Test whether T4SS-linked CAZyme genes are over-represented in the biomes with extreme GH or GT loads. It would connect the transfer hypothesis to the class-level differences.
