---
type: "Concept"
description: "How KO-level functional profiles partition by habitat and soil pH/horizon in metagenome workflows, and how much of the enrichment reflects taxonomic abundance shifts; stops at single-study NEON evidence."
sources: ["summaries/clay_confined_subsurface__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Habitat and soil-chemistry structuring of metagenomic functional gene content

This page covers how KEGG ortholog (KO) functional profiles in metagenome workflows partition by habitat and by soil pH or horizon. The strongest direct evidence is one study, the NEON metagenome analysis. It finds a strong habitat partition and a pH effect that clears its pre-registered threshold. It also warns that habitat enrichment of universal modules usually reflects taxonomic abundance shifts. [src: neon_mag_functional_discovery] Other reports give related interpretations, but those are single-study readings. [src: clay_confined_subsurface, oak_ridge_cultivation_gap]

## Literature Context

The candidate literature gives indirect support for the hub's main themes: habitat and soil chemistry shape metagenomic functional content, and taxonomy tracks function closely. None of it tests KO-level habitat partitioning in a workflow collection like NEON.

The closest study is a cross-biome metagenomic survey of 16 soil communities from cold deserts, hot deserts, forests, grasslands and tundra [PMID 23236140](https://pubmed.ncbi.nlm.nih.gov/23236140/). It found that functional beta diversity was strongly correlated with taxonomic and phylogenetic beta diversity, and that desert communities were distinct from nondesert ones under every metric. Desert soils had higher relative abundances of osmoregulation and dormancy genes and lower relative abundances of nutrient-cycling and plant-derived-carbon catabolism genes. Because functional and taxonomic turnover were coupled, that survey does not separate a habitat-specific functional signal from a taxonomic one. This is consistent with the NEON report's caution that enrichment of universal modules usually reflects taxonomic abundance shifts. The NEON report's pointer to niche-specific modules, such as photosystems in water and benthic samples, is not tested in that survey.

Soil pH has direct metagenomic support. One study combined a published global dataset of 1012 sampling sites with microcosm acidification of three soils [PMID 42703041](https://pubmed.ncbi.nlm.nih.gov/42703041/). It found a negative correlation between soil pH and the richness and relative abundance of antibiotic resistance genes. In the microcosms, acidification to pH 6, 5 and 4 increased resistance-gene richness and abundance. The authors associated the change mainly with bacterial community traits (composition, acidification-enriched metabolic functions and genome size), and only secondarily with toxic-metal availability. This supports the idea that pH acts on functional content partly through community composition. It is consistent with the NEON pH effect (R² = 5.4%, passing the 5% threshold) and with the hub's pH-correlated prophage burden, though those measure different gene classes. A study of bacterial wilt reported that healthy soils had higher pH and different microbial composition, but it used 16S and 18S amplicon data and not functional profiles [PMID 28336973](https://pubmed.ncbi.nlm.nih.gov/28336973/).

Horizon structure is also documented, though only for taxa. In a Picea abies forest, bacteria and especially fungi were often associated with particular soil horizons, and the litter and organic horizons differed in cellobiohydrolase (cbhI) gene diversity [PMID 21776033](https://pubmed.ncbi.nlm.nih.gov/21776033/). That fits horizon being a real but modest factor, as in NEON (R² = 2.2%). Horizon was not tested against pH there.

Other candidates are loosely related. Rhizosphere studies report shifts in plant-growth-promotion genes with plant and nutrient status [PMID 28747705](https://pubmed.ncbi.nlm.nih.gov/28747705/), land-use history [PMID 30368524](https://pubmed.ncbi.nlm.nih.gov/30368524/) and soil chemistry in a review [PMID 38643524](https://pubmed.ncbi.nlm.nih.gov/38643524/). Perturbation experiments with microplastics and cadmium [PMID 38493845](https://pubmed.ncbi.nlm.nih.gov/38493845/) and with sound and temperature in loess [PMID 41466385](https://pubmed.ncbi.nlm.nih.gov/41466385/) show that treatments change gene abundances. None of these addresses habitat partitioning of KO profiles.

Overall, the corpus's habitat partition (pseudo-F of 137 across soil, benthic and water) is consistent with the literature, as is its pH-over-horizon result and its taxonomic caveat. The pre-registered effect-size framing, the horizon-versus-pH comparison and the NEON-scale KO analysis have no direct counterpart in these candidates, so they extend the literature. The corpus's single-study status remains a limit.

## Habitat partition in NEON

NEON functional gene content partitions strongly by habitat. The analysis used Aitchison-distance principal coordinates analysis (PCoA) on 2,506 MetagenomeAnnotation workflows and 9,584 prevalence-filtered KOs. Habitat gave a PERMANOVA (permutational multivariate analysis of variance) pseudo-F of 137, p = 0.001, across soil (n=1,800), benthic (n=618) and water (n=88) workflows. Principal component 1 (PC1) captured 43.8% of variance and cleanly separated cyanobacterial/water samples from soil. [src: neon_mag_functional_discovery] See [[entities/permanova]] for the method.

### What the enriched modules show

At Benjamini-Hochberg false discovery rate (BH-FDR) < 0.05, soil had 3 enriched KEGG modules, benthic 23 and water 16. The list was dominated by central or housekeeping modules: M00178 ribosome, M00184 RNA polymerase, M00155 cytochrome c oxidase and M00159 ATPase. [src: neon_mag_functional_discovery]

The report cautions that enrichment of such universal machinery usually reflects a taxonomic-abundance shift, for example Cyanobacteria over-represented in water. It does not usually mean a novel functional capability was acquired. The report sees the interpretable signal in niche-specific modules. These are photosystems M00161 and M00163 in water and benthic samples, anaerobic-respiration markers and transport systems in benthic samples, and substrate-degradation modules in soil. [src: neon_mag_functional_discovery]

One data limit applies. The table nmdc_arkin.kegg_module_terms in the KBase Data Lakehouse has 370 rows with only module_id. Its name and category fields are empty, so labels for the top hits came from external KEGG references. [src: neon_mag_functional_discovery] See [[entities/kegg]] and [[concepts/module-level-enrichment-artifacts-from-broad-substrate-enzymes]].

## Soil pH versus horizon

Within NEON soil, the report tested pH and horizon as separate factors, and only pH cleared the pre-registered 5% effect-size threshold. The two tests used different workflow counts, so the figures below are stated per test. Both factors reached p = 0.001, the smallest permutation p-value attainable with 999 permutations. [src: neon_mag_functional_discovery]

- pH bin (4 levels): n = 1,700, pseudo-F = 32.5, p = 0.001, R² = 5.4%, passes the 5% threshold. [src: neon_mag_functional_discovery]
- Soil horizon (O / M): n = 1,800, pseudo-F = 40.5, p = 0.001, R² = 2.2%, fails the 5% threshold. [src: neon_mag_functional_discovery]

The report reads horizon's weak per-factor R² as consistent with pH absorbing much of the horizon signal. Organic-horizon samples tend toward lower pH and mineral samples toward neutral pH. A nested model would probably show a pH × horizon interaction that picks up more variance. That test was not pre-registered and is left for follow-up. [src: neon_mag_functional_discovery]

## Related pH and soil-chemistry signals from other reports

Each item below is a single-report result, and each concerns pH or soil chemistry. [src: comprehensive_metal_ecology, genotype_to_phenotype_enigma, prophage_ecology]

- In the NMDC metagenomic analysis, packaging prophage burden correlated with pH (Spearman rho 0.519). [src: prophage_ecology] All-module prophage burden correlated with pH (Spearman rho 0.474). [src: prophage_ecology] See [[concepts/abiotic-correlates-of-prophage-burden-in-metagenomes]].
- The metal ecology report suggests that pH and mafic-geology signals may reflect a shared soil-chemistry axis. It notes that serpentine/ultramafic soils are Mg/Ca-rich, Ca-dominated and often alkaline. On this view the axis independently structures genus-level niche breadth. [src: comprehensive_metal_ecology]
- A genotype-to-phenotype report interprets a co-occurrence pattern as a global pH-driven niche partition, not a site-specific one. It says the pattern mirrors nitric acid leachate lowering pH in Oak Ridge plume wells. [src: genotype_to_phenotype_enigma] See [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities]].

## Taxonomy versus habitat-specific function

Two reports attribute apparent functional differences to taxonomic composition or sampling, not to adaptation. This matches the NEON caution about taxonomic abundance. [src: clay_confined_subsurface, neon_mag_functional_discovery, oak_ridge_cultivation_gap]

- The clay-confined subsurface report reads the apparent depth signal as oversampling of toolkit-carrying Bacillota_B Desulfotomaculales and Desulfitobacteriales in clay-confined habitats. [src: clay_confined_subsurface] It calls the anaerobic-toolkit pattern a phylum-level signature picked up by habitat sampling. It does not see an in-situ adaptation beyond what phylum congeners already encode. [src: clay_confined_subsurface] See [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]].
- The Oak Ridge cultivation-gap report attributes much of the cultured-versus-MAG functional asymmetry to genome-size disparity. It does not attribute it to specific functional selection. Cultured genomes average 5.8 Mbp and 2,046 KOs, and MAGs average 1.5 Mbp and 319 KOs. The difference is driven substantially by the MAG cohort's taxonomic composition. [src: oak_ridge_cultivation_gap] See [[concepts/genome-size-and-taxonomic-composition-confounding-of-cultured-versus-mag-functional-comparisons]].

## Scope limits

The NEON cohort has 1,609 MQ+HQ MAGs (metagenome assembled genomes). Only 40 are archaeal, all from soil, including 4 HQ. Another 14 are credibly eukaryotic by the eukaryotic_evaluation_completeness ≥ 50% criterion. A clean cross-domain functional comparison was not feasible at this sample size, so archaea remain a soil-only side panel for future work. The report judges 40 soil archaeal MAGs too few for the main analysis but enough for a focused per-MAG contrast. Methanobacterium, Methanosarcina and Nitrososphaera are all present. [src: neon_mag_functional_discovery]

An exploratory enrichment result from another report shows the same inferential risk. In the enigma_carbon_census_1 soil-versus-freshwater test, rank tests treated each metagenome as independent. All 83 genera reached q<0.05, many at q~1e-70, so the report calls the p/q-values exploratory and uncalibrated. [src: enigma_carbon_census_1] This is a different dataset from NEON.

## Open Directions

- Fit a nested NEON soil PERMANOVA with pH × horizon interaction to test whether horizon's 2.2% R² is absorbed by pH. This closes the gap left by the unregistered test.
- Repeat the habitat and pH PERMANOVA after stratifying by taxonomic composition, or on taxon-adjusted KO profiles. This would show how much of the habitat signal is abundance shift in universal modules.
- Fill or replace the empty kegg_module_terms labels so module interpretation does not depend on external references.
- Test whether the NMDC prophage-burden correlations with pH hold after controlling for habitat and taxonomy.
- Add more archaeal MAGs beyond the 40 soil ones for a cross-domain functional comparison.
