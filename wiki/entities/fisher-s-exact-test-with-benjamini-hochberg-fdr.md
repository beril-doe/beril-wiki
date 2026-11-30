---
type: "Method"
description: "Per-feature (marker, KO, orthogroup, COG, metabolite) Fisher's exact or chi-square contingency tests with Benjamini–Hochberg false-discovery-rate correction for comparing cohorts; stops at other tests such as Wilcoxon, Mann-Whitney or Cochran-Mantel-Haenszel."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
aliases: ["BH FDR", "BH FDR-corrected Fisher test", "BH-FDR", "BH-FDR differential enrichment", "Chi-square and Fisher's exact tests with Benjamini-Hochberg FDR correction", "FDR", "Fisher exact enrichment", "Fisher exact test", "Fisher's exact test", "Fisher's exact test per-orthogroup enrichment", "OG enrichment", "paired Wilcoxon"]
---
# Fisher's exact test with Benjamini–Hochberg FDR

Fisher's exact test with Benjamini–Hochberg false discovery rate (BH-FDR) correction is a per-feature cohort comparison. One project applied it per ortholog group [src: bacillota_b_subsurface_accessory], and another per marker. [src: clay_confined_subsurface] Other reports used it per KEGG ortholog [src: oak_ridge_cultivation_gap], per plant-growth-promoting gene pair [src: pgp_pangenome_ecology] and per plant-associated OG. [src: plant_microbiome_ecotypes] [src: bacillota_b_subsurface_accessory, clay_confined_subsurface]

The page also notes Wilcoxon results that sit beside the Fisher tests. [src: gene_copy_number_variation]

## Key facts

- Typical use: one test per feature, then BH-FDR across features or themes. [src: bacillota_b_subsurface_accessory, ecotype_functional_differentiation, ibd_phage_targeting]
- Small cohorts: in one report the test was judged adequate for large effects, and marginal effects were read descriptively (see Caveats). [src: bacillota_b_subsurface_accessory]
- Large feature sets can give very high significant fractions: 78.2% of KOs in one report [src: oak_ridge_cultivation_gap] and 94.2% of OGs in another. [src: plant_microbiome_ecotypes] The plant-microbiome report qualifies its rate (see Caveats). [src: plant_microbiome_ecotypes]

## Uses across projects

### Gene-content enrichment in genome cohorts

In deep-clay Bacillota_B, per-OG Fisher tests found 547 enriched eggNOG OGs. The test covered 14,109 Firmicutes-level OGs, with anchor n=10 versus baseline n=62. Filters were q<0.05, fold-difference≥3 and ≥3 anchor genomes positive. The analysis used Firmicutes-level eggNOG orthology (tax 1239) where present, and fell back to Bacteria/root. [src: bacillota_b_subsurface_accessory] See [[concepts/accessory-gene-content-enrichment-in-subsurface-lineages-relative-to-soil-congeners]] and [[entities/eggnog-orthologous-groups]].

In the clay-confined subsurface project, per-marker Fisher tests compared anchor_deep with soil_baseline genomes, with BH-FDR adjustment. [src: clay_confined_subsurface] The table below gives the genome counts (anchor_deep / soil_baseline), odds ratio and BH-adjusted p.

| Marker | anchor_deep | soil_baseline | OR | p_BH |
|---|---|---|---|---|
| WL_complete | 5 of 9 | 15 of 140 | 10.4 | 0.004 [src: clay_confined_subsurface] |
| NiFe_complete | 7 of 9 | 35 of 140 | 10.5 | 0.004 [src: clay_confined_subsurface] |
| Nif_complete | 4 of 9 | 18 of 140 | 5.4 | 0.035 [src: clay_confined_subsurface] |

Sulfate-reduction markers gave OR=33.8, p_BH=2×10⁻⁴. Within Bacillota_B alone, SR_complete was in 5 of 5 deep genomes versus 4 of 19 baseline genomes, with OR=∞, p=0.003 and BH-adjusted p=0.044. After the iron-reduction-marker correction, no cohort comparison was significant (all Fisher p ≥ 0.46). [src: clay_confined_subsurface] See [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]] and [[entities/wood-ljungdahl-pathway]].

In the Oak Ridge cultivation-gap project, a per-KO Fisher's exact test (with a volcano plot and marker analysis) compared cultured and uncultured cohorts. It tested 10,845 KOs, the union of both cohorts. Of these, 8,482 (78.2%) differed significantly in prevalence between 3,102 cultured ENIGMA Genome Depot isolates and 2,279 subsurface/groundwater MAGs (metagenome assembled genomes) from the KBase Data Lakehouse pangenome (Fisher's exact, BH-FDR < 0.05). [src: oak_ridge_cultivation_gap] See [[concepts/cultivation-bias-in-genome-collections-versus-uncultivated-lineages]].

In the plant-microbiome ecotype project, NB03 Fisher's exact tests with BH-FDR associated 94.2% of tested OGs (5,341/5,671) significantly with plant status. The report says this reflects genome-wide compositional differences rather than plant-specific functional enrichment. Only the 50 OGs surviving phylogenetic control are candidate plant-interaction genes, and the raw Fisher test effectively captures taxonomic divergence. For compartment profiling, Fisher's exact tests found 69 significant marker×compartment combinations out of 96 tested (q<0.05). The report says these tests still support the compartment effect, but the PERMANOVA (permutational multivariate analysis of variance) effect size should be treated as an upper bound. [src: plant_microbiome_ecotypes] See [[concepts/compartment-specific-functional-differentiation-of-plant-associated-bacteria]].

### Plant-growth-promoting genes and prophage-proximal AMR

In the PGP pangenome project, pairwise Fisher's exact tests (notebook 02) covered 5 focal PGP genes and wrote 10 rows to data/pgp_cooccurrence.csv. Across 11,272 species with at least one PGP gene, 8 of 10 focal-gene pairs were significantly associated after BH-FDR correction. Notebook 03 tested soil enrichment, phylum stratification and logit fixed effects, with results in a 66-row file. Comparing 1,039 soil/rhizosphere species with 10,233 species from other environments, three of five focal genes were enriched in soil at BH-FDR q < 0.05. The report describes ACC deaminase as 7× more prevalent in soil/rhizosphere species, with the effect surviving phylum-level fixed effects in logistic regression (OR = 6.98, p = 4.8e-61). For ipdC, a tryptophan-only logistic model gave OR = 2.81 (95% CI 1.97–4.01, p = 1.4e-08, n = 11,272). [src: pgp_pangenome_ecology] See [[concepts/environmental-enrichment-of-plant-growth-promoting-genes-in-soil-and-rhizosphere]].

In the prophage–AMR project, AMR genes within 10 genes of a prophage marker were 67.6% accessory versus 65.5% for distal AMR genes. This was a modest association (Fisher's exact OR=1.10, p=0.005, bootstrap 95% CI [1.024, 1.185]). The report used a one-sided Fisher's exact test with a bootstrap confidence interval; the cited claims do not mention BH-FDR for this test. [src: prophage_amr_comobilization] See [[concepts/prophage-proximity-and-amr-gene-conservation]].

### Functional categories and themes

In Acinetobacter baylyi ADP1, Fisher's exact test with BH-FDR tested functional-category enrichment among discordant genes. With RAST annotations (100% gene coverage), it tested 157 discordant genes. [src: adp1_triple_essentiality]

The ecotype study ran 257 chi-square/Fisher tests across 12 species × 23 COG categories, with BH-FDR at alpha = 0.05. Of these, 170 (66.1%) were significant at q < 0.05. A separate one-sided Mann-Whitney U test found adaptive-category differentiation 2.1x larger than housekeeping, p = 2.53 x 10^-6. [src: ecotype_functional_differentiation] See [[concepts/functional-differentiation-of-gene-content-ecotypes-across-cog-categories]].

In the inflammatory bowel disease (IBD) phage-targeting project, theme-level Fisher tests used BH-FDR across themes:
- NB08a tested 4 biosynthetic gene cluster themes. [src: ibd_phage_targeting] It found iron_siderophore OR=44.4 (FDR 6e-56) [src: ibd_phage_targeting] and genotoxin_microcin OR=234 (FDR 3e-35). [src: ibd_phage_targeting]
- NB09a tested 11 chemical-class themes, with support defined as FDR < 0.10 and OR > 1.5. [src: ibd_phage_targeting] Polyamines gave OR=14.6. [src: ibd_phage_targeting] Long-chain polyunsaturated fatty acids gave OR=7.9. [src: ibd_phage_targeting]
- NB07 v1.8 tested 12 IBD themes with the same support thresholds. [src: ibd_phage_targeting]

See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

The metal-specificity project used plain Fisher tests. Metal-specific genes matched metal-resistance keywords more often than general sick genes (12.2% vs 7.8%, OR=1.64, p=2.4e-8). Novel metal candidate families were less often metal-specific than annotated ones (45.6% vs 58.2%, OR=0.60, p=0.003). [src: metal_specificity] The gene_function_ecological_agora project (NB23) ran one-sided Fisher tests of clade enrichment in expected biomes against the atlas distribution. [src: gene_function_ecological_agora]

### Metal association tests with BH-FDR

The microbeatlas_metal_ecology report tabulated 47 tests and applied BH-FDR across all of them. The full table has 47 rows with BH-FDR q-values and is saved to data/all_tests_fdr.csv. Across the 47 tests, 23 were significant at q < 0.05. The primary result survived both Bonferroni (α/47=0.0011) and FDR (q=0.003). All bacterial metal type diversity effects survived FDR correction, including the simple PGLS (phylogenetic generalized least squares) B_std model at q = 0.0028. [src: microbeatlas_metal_ecology]

The soil metal functional genomics report found 2,355 significant COG-metal associations at FDR < 0.05 across 9 metals (Cu, Co, Cr, Ni, Zn, Pb, As, Cd, Hg) in 51,748 soil samples. The report calls the 60% discovery rate, from 9 metals × 435 COGs = 3,915 tests, high. It adds that co-contaminating metals make tests non-independent, that BH-FDR assumes independent tests and is anti-conservative under positive correlation, and that true FDR is likely higher than reported. [src: soil_metal_functional_genomics] See [[concepts/co-contamination-and-multiple-testing-confounding-in-metal-function-associations]].

### Soil warming (Harvard Forest)

A curated 62-KO carbon-cycling list was tested for enrichment among heated-up KOs (q<0.10, log2 FC > 0). Only DNA × organic was significant: 5 / 57 C-cycling hits versus 428 / 12,806 other hits, OR=2.78, one-sided p=0.042. [src: harvard_forest_warming] The other three strata gave no signal:
- DNA × mineral: 0 / 57 versus 2 / 12,806, OR=0.0, p=1.0. [src: harvard_forest_warming]
- RNA × organic: 0 / 57 versus 0 / 14,245, OR=NaN, p=1.0. [src: harvard_forest_warming]
- RNA × mineral: 0 / 57 versus 0 / 14,245, OR=NaN, p=1.0. [src: harvard_forest_warming]

Per-phylum Welch t-tests with BH-FDR across phyla × horizon found Actinobacteria in organic soil rose from 0.249 to 0.315 (log2 FC +0.341, q 0.049). [src: harvard_forest_warming] See [[concepts/functional-gene-responses-to-soil-warming]] and [[concepts/warming-response-of-soil-microbial-community-composition]].

### Copy-number and paired tests

The gene copy-number project paired adaptive COG categories (L, V, M, K) against housekeeping (F, H) across 24 species. Adaptive rates were higher in 24 of 24 species, median ratio 8.14× (paired Wilcoxon, p = 5.96 × 10⁻⁸). All 8 pairwise tests were significant at BH-FDR < 0.01, with smallest adjusted p 4.8 × 10⁻⁷ for F–L and H–L. All four one-sided Wilcoxon tests in the core-versus-accessory analysis were significant. [src: gene_copy_number_variation] See [[concepts/paralog-expansion-and-gene-copy-number-constraint]].

## Null results after FDR

- ENIGMA high-coverage defense associations were non-significant after global FDR: q = 0.301 (relaxed) and 0.189 (strict). [src: enigma_contamination_functional_potential] All contamination-index variants, including uranium-only, stayed non-significant (q = 0.546 across 8 confirmatory tests). [src: enigma_contamination_functional_potential] Exploratory coverage-aware associations kept positive effects but were attenuated under global control. [src: enigma_contamination_functional_potential] The model diagnostics included global BH-FDR q-values across all reported p-values. [src: enigma_contamination_functional_potential] See [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential]].
- Harvard Forest RNA-pool KOs: none survived FDR (q<0.10) at n=11+11 across 14K KOs. [src: harvard_forest_warming] The carbon-cycling RNA signals were nominal only. [src: harvard_forest_warming] No individual metabolite passed BH-FDR [src: harvard_forest_warming], though several had nominal Fisher p<0.10: ChEBI:71028 heated-only (11/11 vs 6/11, p=0.035) [src: harvard_forest_warming], ChEBI:30918 control-only (0/11 vs 6/11, p=0.012) [src: harvard_forest_warming], and ChEBI:27967 heated-enriched (OR=12, 10/11 vs 5/11, p=0.063). [src: harvard_forest_warming] See [[concepts/soil-metabolite-richness-under-warming-and-substrate-depletion]].
- In the Oak Ridge lab-field study, Azospirillum and uranium were marginal after FDR (rho=+0.20, p=0.042, q=0.077). [src: lab_field_ecology] Of 14 Fitness Browser (FB) genera detected, 11 met the ≥10-site prevalence threshold. [src: lab_field_ecology] After BH-FDR, 5 genera correlated significantly with uranium. [src: lab_field_ecology] Lab metal tolerance and the field abundance ratio were suggestive but not significant (Spearman rho=0.503, p=0.095, n=12 genera). [src: lab_field_ecology] See [[entities/uranium]].

## Caveats

In the Bacillota_B comparison (10 anchor vs 62 baseline genomes), Fisher's exact test was judged adequate for large effects, so the 547 enriched OGs are considered robust. Marginal effects with anchor counts of 3–5 should be treated descriptively. [src: bacillota_b_subsurface_accessory] Harvard Forest omics sample sizes (n=28 metagenome, n=39 metatranscriptome) limit per-KO FDR power across 12-14K KOs. [src: harvard_forest_warming] High significant fractions need care: the 94.2% of OGs in the plant-microbiome report reflects taxonomic divergence rather than plant-specific function [src: plant_microbiome_ecotypes], and the soil metal report states that true FDR is likely higher than reported because tests are correlated. [src: soil_metal_functional_genomics] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].
