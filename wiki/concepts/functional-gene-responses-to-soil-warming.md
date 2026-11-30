---
type: "Concept"
description: "Whether warming enriches carbon-cycling functions and shifts KO-level profiles in soil metagenomes, including horizon differences and per-gene inference limits; stops at taxonomy."
sources: ["summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/soil_frontier_genomics__REPORT.md"]
---
# Functional gene responses to soil warming

This page covers functional gene responses to soil warming: whether warming enriches carbon-cycling functions and shifts KEGG ortholog (KO) profiles in soil metagenomes. The main evidence is one site, Harvard Forest, from [[summaries/harvard_forest_warming__REPORT]]. There, a curated carbon-cycling KO set is enriched only in DNA from organic soil. No individual RNA KO survives false discovery rate (FDR) correction. [src: harvard_forest_warming] Other reports add cautions about inferring function from taxonomy or reference genomes. [src: enigma_sso_asv_ecology, neon_mag_functional_discovery, soil_frontier_genomics]

## Literature Context

The candidate papers show that warming commonly shifts the functional gene content of soil and cold-region metagenomes, but the direction depends on system, depth and pathway. In a tall grass prairie, a decade of warming was linked to a higher relative abundance of genes for degrading organic materials of varying recalcitrance, including in subsoil [PMID 28430189](https://pubmed.ncbi.nlm.nih.gov/28430189/). Another grassland study compared 12 metagenomes and found enrichment of cellulose degradation (~13%), CO2 production (~10%) and denitrification (~12%) under 2°C warming for 10 years [PMID 24375144](https://pubmed.ncbi.nlm.nih.gov/24375144/). A global survey of surface soils from 196 ecosystems reported that carbohydrate-metabolism and hemicellulose-degradation traits correlate with Q10, the temperature sensitivity of respiration [PMID 42779148](https://pubmed.ncbi.nlm.nih.gov/42779148/). Carbohydrate-utilization genes also rose with warming in a Tibetan alpine grassland [PMID 36191158](https://pubmed.ncbi.nlm.nih.gov/36191158/).

The literature is not uniform. A 30-year warming experiment found fewer genes for labile compounds such as cellulose and more for recalcitrant compounds such as lignin, with differences between aggregate size classes [PMID 38699060](https://pubmed.ncbi.nlm.nih.gov/38699060/). In an alpine wetland, warming plus nitrogen addition did not consistently raise overall C, N and P gene abundance and decreased complex C degradation genes [PMID 42943391](https://pubmed.ncbi.nlm.nih.gov/42943391/). In Alaskan tundra, warming reduced C-decomposing genes in the deep organic layer by functional gene array, but shotgun metagenomics did not show this [PMID 34878672](https://pubmed.ncbi.nlm.nih.gov/34878672/). Depth and habitat also structure function: permafrost gene variation across 133 metagenomes was highest for methanogenesis, fermentation, nitrate reduction and replenishment of citric acid cycle intermediates [PMID 37217592](https://pubmed.ncbi.nlm.nih.gov/37217592/). Genes for carbon and nitrogen degradation were mostly overrepresented in permafrost relative to active-layer soils at two sites [PMID 37328770](https://pubmed.ncbi.nlm.nih.gov/37328770/).

The Harvard Forest finding that a curated C-cycling KO list is enriched among warming-up KOs only in organic-horizon DNA (OR 2.78, one-sided p=0.042), and not in mineral DNA or either RNA pool, is partly consistent with the grassland reports of enriched carbon-degradation genes [PMID 28430189](https://pubmed.ncbi.nlm.nih.gov/28430189/), [PMID 24375144](https://pubmed.ncbi.nlm.nih.gov/24375144/). Its restriction to one horizon fits the literature's emphasis on depth and microenvironment dependence [PMID 38699060](https://pubmed.ncbi.nlm.nih.gov/38699060/), [PMID 34878672](https://pubmed.ncbi.nlm.nih.gov/34878672/). The null results in the other three pools sit alongside studies where warming did not uniformly raise C-cycling genes [PMID 42943391](https://pubmed.ncbi.nlm.nih.gov/42943391/).

The directional methanotrophy signal (pmoA/pmoB RNA up in both horizons, nominal p only, no KO surviving FDR) is consistent with the Tibetan grassland, where increased methanotrophic genes correlated with warming-enhanced CH4 uptake (R2 = .59, p < .001) [PMID 36191158](https://pubmed.ncbi.nlm.nih.gov/36191158/). That study also measured CH4 uptake directly, so it is stronger evidence than the Harvard Forest RNA trend, which is a single-site, uncorrected observation. The glyoxylate-cycle signal (icl and ms, heated mineral soil, p=0.037) has no direct counterpart among these papers. The permafrost study's finding on genes for replenishing citric acid cycle intermediates shows that this functional area varies across sites, but it does not test the Harvard Forest signal [PMID 37217592](https://pubmed.ncbi.nlm.nih.gov/37217592/). The glyoxylate result therefore remains hypothesis-level here. The weak, positive cross-horizon correlations of KO responses extend this literature with a genome-wide quantification of horizon specificity.

## Curated carbon-cycling enrichment

A curated 62-KO carbon-cycling list (CAZymes, peptidases, TCA, β-oxidation, aromatic catabolism, methane, C1) was tested for enrichment among heated-up KOs (q<0.10, log2 FC > 0). Enrichment appears in one of four horizon-by-molecule combinations: DNA from organic soil, with 5 / 57 carbon-cycling hits against 428 / 12,806 other hits, Fisher OR=2.78 and one-sided p=0.042. [src: harvard_forest_warming] The other three combinations show no enrichment:

| Pool | C-cycling hits | Other hits | OR | p |
|---|---|---|---|---|
| DNA × mineral | 0 / 57 | 2 / 12,806 | 0.0 | 1.0 [src: harvard_forest_warming] |
| RNA × organic | 0 / 57 | 0 / 14,245 | NaN | 1.0 [src: harvard_forest_warming] |
| RNA × mineral | 0 / 57 | 0 / 14,245 | NaN | 1.0 [src: harvard_forest_warming] |

In the RNA pools no KO of either kind passed the threshold, so these tests show no enrichment. This fits the finding that no individual RNA KO survives FDR (q<0.10) at n=11+11 across 14K KOs. [src: harvard_forest_warming] See [[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]] for the test.

## Directional RNA signals that fall short of FDR

The report's strongest RNA signals are methanotrophy (pmoA/pmoB) and the glyoxylate cycle (icl + ms), not the canonical CAZymes that the published 5°C-respiration narrative would predict. All values below are nominal p-values that do not survive FDR across 14K KOs. [src: harvard_forest_warming]

| KO | Horizon | log2 FC (heated vs control) | nominal p |
|---|---|---|---|
| K10944 pmoA | organic | +0.730 | 0.009 [src: harvard_forest_warming] |
| K10945 pmoB | organic | +0.669 | 0.012 [src: harvard_forest_warming] |
| K10944 pmoA | mineral | +0.743 | 0.029 [src: harvard_forest_warming] |
| K10945 pmoB | mineral | +0.880 | 0.054 [src: harvard_forest_warming] |
| K01637 aceA/icl | mineral | +0.460 | 0.037 [src: harvard_forest_warming] |
| K01638 aceB/glcB | mineral | +0.268 | 0.037 [src: harvard_forest_warming] |
| K01183 chiA | organic | +0.236 | 0.074 [src: harvard_forest_warming] |
| K00382 lpdA | organic | −0.161 | 0.021 [src: harvard_forest_warming] |

The report calls these signals biologically directional and consistent across horizons, while stating that the multiple-testing burden precludes individual FDR significance. Methanotrophy is directional in both horizons, and both glyoxylate signals have p=0.037 in heated mineral soil. The report calls the methanotrophy-up plus glyoxylate-up RNA signature previously unreported at this site, although both signatures have published precedents elsewhere. The report also describes its chitinase increase as consistent with the upward CAZyme response of Roy Chowdhury et al. [src: harvard_forest_warming]

The report offers interpretations of these signals. They are explanations, not measurements.
- **Methanotrophy:** Zhang et al. (2024) report increased net CH₄ uptake (12-61% across soil depths) and a rise in the relative abundance of high-affinity USCα methanotrophs at 0-10 cm under subtropical forest +4°C warming. [src: harvard_forest_warming] The report reads this as support for the idea that warming-induced moisture decrease raises CH₄ availability to methanotrophs. [src: harvard_forest_warming]
- **Glyoxylate cycle:** Coordinated icl/aceA + aceB/glcB upregulation is a published Actinobacteria signature of stress or C2-substrate use (Aliyu et al. 2016). [src: harvard_forest_warming] The report finds this mechanistically self-consistent with Actinobacteria enrichment at Harvard Forest. [src: harvard_forest_warming] See [[entities/glyoxylate-cycle-isocitrate-lyase-and-malate-synthase]] and [[entities/actinomycetota]].
- **Ruderal subset:** The report proposes as a hypothesis that warming activates a ruderal community fraction of Actinobacteria, glyoxylate-cycle-active organisms and methanotrophs. [src: harvard_forest_warming]

## Horizon differences

Warming responses differ between organic and mineral horizons, and the cross-horizon correlation is weak. For DNA KO responses, Pearson r is 0.075 (p=1.78e-17) and Spearman ρ is 0.216 (p=2e-134). For RNA, Pearson r is 0.034 (p=6e-5) and Spearman ρ is 0.120 (p=4e-47). About 39% of DNA KOs are organic-only, mineral-only or sign-flipping, so most responses are horizon-specific. [src: harvard_forest_warming]

The curated carbon-cycling list is not differentially enriched in any horizon-specific class (OR<1, p>0.87 everywhere). The report concludes that horizon-specificity holds genome-wide, but curated carbon-cycling categories are not the main driver of the horizon × warming interaction. The report notes that DeAngelis et al. (2015) and Pold et al. (2016) document strong genome-content shifts at this site over the same period. [src: harvard_forest_warming]

## Limits of per-gene and inferred function

- In the RNA pool at n=11+11 across 14K KOs, no individual KO survives FDR, and the report says the multiple-testing burden at this sample size precludes individual FDR significance. [src: harvard_forest_warming]
- A neon_mag_functional_discovery report cautions that habitat enrichment of universal cellular machinery usually reflects a taxonomic-abundance shift, such as Cyanobacteria over-represented in water, rather than novel functional capability. [src: neon_mag_functional_discovery] ([[summaries/neon_mag_functional_discovery__REPORT]])
- An enigma_sso_asv_ecology report states that its functional inferences rest on taxonomy-to-trait mapping and proposes shotgun metagenomics at the same spatial resolution to confirm them. [src: enigma_sso_asv_ecology] ([[summaries/enigma_sso_asv_ecology__REPORT]])
- A soil_frontier_genomics report describes forest and cropland soils as diverse but poorly represented at the genomic level. It says this affects any functional inference drawn from genome reference databases in these biomes. [src: soil_frontier_genomics] ([[summaries/soil_frontier_genomics__REPORT]])
- The Harvard Forest report itself proposes a cross-study check against NMDC SPRUCE peatland (nmdc:sty-11-33fbta56) and Alaskan permafrost thaw (nmdc:sty-11-db67n062) to test whether the methanotrophy-up signature is reproducible across sites. [src: harvard_forest_warming] It also proposes tracking which MAGs in the 298-MAG cohort carry upregulated pmoA/pmoB. [src: harvard_forest_warming]

## Open Directions

- Test whether the methanotrophy-up signature reproduces across sites using the NMDC SPRUCE peatland and Alaskan permafrost thaw studies. This addresses the single-site limit.
- Identify which MAGs in the 298-MAG cohort carry upregulated pmoA/pmoB, and whether they are USCα methanotrophs or spread across phyla. This would tie the gene signal to taxa.
- Test the ruderal-subset hypothesis against Choudoir et al. 2025 pangenome data.
- Increase replication, or use gene-set tests, for the RNA pool. Per-KO FDR is not reached at n=11+11, so this would show whether the directional signals hold.
- Add shotgun metagenomics at matched resolution wherever functions were inferred from taxonomy.
