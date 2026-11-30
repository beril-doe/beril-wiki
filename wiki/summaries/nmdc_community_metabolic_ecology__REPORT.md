---
type: "Summary"
description: "Summary of the project Community Metabolic Ecology via NMDC × Pangenome Integration."
doc_type: "short"
full_text: "sources/nmdc_community_metabolic_ecology__REPORT.md"
---
# Community Metabolic Ecology via NMDC × Pangenome Integration

This report asked whether community-scale Black Queen Hypothesis (BQH) dynamics and ecosystem structure show up when NMDC community profiles are linked to GapMind pathway predictions for pangenome species. It finds weak but consistent support for BQH dynamics in soil microbiomes, and strong ecosystem differences in pathway completeness. In NMDC soil microbiomes, 11 of 13 tested pathways trend in the BQH-predicted direction (p = 0.011 binomial test). The BQH signal is a sign-test result across mostly non-significant individual pathways, so the evidence is modest. The current H1 dataset is effectively single-study. [src: nmdc_community_metabolic_ecology] See [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]] and [[concepts/ecosystem-differentiation-of-community-metabolic-potential]].

## Key Findings

### Black Queen signal in amino acid pathways (H1)

Across 13 testable amino acid pathways, 11 (85%) had negative Spearman correlations between community pathway completeness and ambient amino acid metabolite intensity, the direction BQH predicts. A binomial sign test gave p = 0.011, which the report reads as a weak but consistent community-scale BQH signal. Only two pathways were significant after Benjamini-Hochberg (BH) false discovery rate (FDR) correction [src: nmdc_community_metabolic_ecology]:

| Pathway | n | Spearman r | p | q (BH) |
|---|---|---|---|---|
| Leucine | 62 | −0.390 | 0.002 | 0.022 [src: nmdc_community_metabolic_ecology] |
| Arginine | 80 | −0.297 | 0.007 | 0.049 [src: nmdc_community_metabolic_ecology] |

The report calls both pathways energetically expensive to synthesise: leucine at 37 ATP (adenosine triphosphate) equivalents and arginine at 26 ATP equivalents. It reads this as consistent with the BQH prediction that costly functions are most likely to be lost when environmental supply is reliable. [src: nmdc_community_metabolic_ecology]

The other tested pathways were not significant after correction:

| Pathway | n | r | q (BH) |
|---|---|---|---|
| Methionine | 18 | −0.496 | 0.117 [src: nmdc_community_metabolic_ecology] |
| Tryptophan | 44 | −0.294 | 0.136 [src: nmdc_community_metabolic_ecology] |
| Threonine | 23 | −0.271 | 0.393 [src: nmdc_community_metabolic_ecology] |
| Phenylalanine | 88 | −0.159 | 0.303 [src: nmdc_community_metabolic_ecology] |
| Valine | 54 | −0.151 | 0.446 [src: nmdc_community_metabolic_ecology] |
| Serine | 59 | −0.061 | 0.762 [src: nmdc_community_metabolic_ecology] |
| Asparagine | 73 | −0.061 | 0.762 [src: nmdc_community_metabolic_ecology] |
| Isoleucine | 18 | −0.057 | 0.823 [src: nmdc_community_metabolic_ecology] |
| Chorismate | 65 | −0.038 | 0.823 [src: nmdc_community_metabolic_ecology] |
| Glycine | 114 | +0.081 | 0.562 [src: nmdc_community_metabolic_ecology] |
| Tyrosine | 26 | +0.419 | 0.117 [src: nmdc_community_metabolic_ecology] |

Methionine had the largest effect, but its small sample (n = 18) limited significance. The report gives its effect size as r = −0.50 with q = 0.117 and predicts a larger metabolomics dataset would likely reach significance. Isoleucine is included as a 13th testable pathway but is nonsignificant (r = −0.057). Tyrosine was an outlier in the anti-BQH direction. The report hypothesizes that alternative tyrosine sources, such as phenylalanine hydroxylation, may explain this. It cautions that the tyrosine outlier (r = +0.42) may reflect production from phenylalanine by non-biosynthetic hydroxylation. Phenylalanine biosynthesis completeness is not captured by the tyr completeness score, so communities with high phenylalanine completeness may still supply tyrosine and decouple biosynthesis from the tyrosine pool. Glutamine (n = 4) and proline (n = 9) were skipped, because of insufficient metabolomics coverage. [src: nmdc_community_metabolic_ecology]

A compound-mapping bug fix strengthened the leucine signal. Three isoleucine compounds misassigned to leucine had near-zero completeness-versus-metabolite correlation and had diluted the signal. Fixing the bug moved leucine from r −0.326 to −0.390 and q from 0.045 to 0.022. [src: nmdc_community_metabolic_ecology]

### Robustness of the H1 result

Re-running H1 on 125 Soil samples, which excluded 6 Unknown-ecosystem samples, left the sign test unchanged (11/13 negative, p = 0.011). The report states the same for Soil-ecosystem samples, with leucine q = 0.022. Leucine stayed FDR-significant (r = −0.390, q = 0.022, n = 62), identical to the full cohort because all leucine samples were Soil. Arginine lost FDR significance (r = −0.264, q = 0.117, n = 78) but stayed directionally consistent. [src: nmdc_community_metabolic_ecology]

Study structure is a further limit. In the H1 dataset, 95% of samples (125/131) came from one NMDC study (nmdc:sty-11-r2h77870), and the other 6 came from nmdc:sty-11-547rwq94. The dataset is effectively single-study, so the report rules out cross-study liquid chromatography-mass spectrometry (LC-MS) protocol heterogeneity as a confounder for leucine. All leucine samples (n = 62) came from one study with consistent analytical methods. The 175 metabolomics samples come from multiple studies, and the report says heterogeneity is largely absent as a confounder for leucine and arginine. The second study (n = 6) does not materially affect the results. Excluding the 6-sample study gave arginine r = −0.264, p = 0.019 (n = 78). The report reads this as showing the arginine signal is not driven by the minor study. For future analyses with broader multi-study coverage, it suggests modelling study-level random effects to improve power. [src: nmdc_community_metabolic_ecology] See [[concepts/confounding-and-robustness-in-environmental-metabolomics-genomics-association]].

### Ecosystem differentiation of pathway completeness (H2)

Soil and Freshwater communities occupied nearly non-overlapping regions of principal component analysis (PCA) space. Kruskal-Wallis tests across three ecosystem types were highly significant on principal component 1 (PC1; H = 52.98, p < 0.0001) and PC2 (H = 123.74, p < 0.0001). The PCA used a 220-sample × 80-pathway completeness matrix. PC1 explained 49.4% of variance and PC2 16.6%. PC3, PC4 and PC5 explained 7.9%, 5.2% and 3.9%, and PC1–5 together explained 83.0%. The Soil versus Freshwater PC1 separation had Mann-Whitney U = 3,674, p < 0.0001, with median PC1 of +3.86 for Soil and −6.28 for Freshwater. [src: nmdc_community_metabolic_ecology]

PC1 loaded almost entirely on carbon utilization pathways with near-uniform positive loadings. This indicates broadly higher carbon substrate completeness in Soil than in Freshwater. [src: nmdc_community_metabolic_ecology] The top Soil-direction loadings were:

- glucuronate 0.146 [src: nmdc_community_metabolic_ecology]
- fumarate 0.144 [src: nmdc_community_metabolic_ecology]
- succinate 0.143 [src: nmdc_community_metabolic_ecology]
- lysine 0.140 [src: nmdc_community_metabolic_ecology]
- cellobiose 0.139 [src: nmdc_community_metabolic_ecology]

The report interprets the uniformly high positive loadings of the carbon-utilization pathways as substantially higher predicted carbon metabolic diversity in Soil than Freshwater communities. It suggests carbon substrate availability is the primary axis differentiating community ecosystem metabolic type, with amino acid biosynthesis secondary at PC2. Amino acid pathways loaded more strongly on PC2, which separated communities within the Soil cluster. [src: nmdc_community_metabolic_ecology] See [[concepts/carbon-pathway-profiles-as-predictors-of-environment-and-lifestyle]].

Per-pathway Kruskal-Wallis tests with BH-FDR correction found ecosystem differences for 17 of 18 amino acid pathways (q < 0.05). The largest were glycine (H = 92.98, q = 1.2×10⁻¹⁹), asparagine (H = 66.19, q = 3.8×10⁻¹⁴) and cysteine (H = 62.66, q = 1.5×10⁻¹³). Tyrosine was the only pathway without significant differentiation (q = 0.71). [src: nmdc_community_metabolic_ecology]

The report interprets the strong separation as consistent with a metabolic niche hypothesis: aquatic versus terrestrial physicochemistry selects different community metabolic configurations, not just different taxa. It suggests freshwater taxa may face different selective pressures on retaining amino acid biosynthesis than soil taxa. [src: nmdc_community_metabolic_ecology]

### Relation to the literature

- The report cites Morris et al. (2012) as proposing that biosynthetic gene loss is favoured when the environment reliably supplies the metabolite (the Black Queen hypothesis). [src: nmdc_community_metabolic_ecology] It says its data extend this to community-weighted scores at landscape scale across diverse soil samples. [src: nmdc_community_metabolic_ecology]
- It cites Mallick et al. (2019) and Noecker et al. (2016) as showing community metabolomics is partially predictable from genomic or metagenomic functional profiles. [src: nmdc_community_metabolic_ecology] Its GapMind pathway-completeness predictor differs from flux-based or PICRUSt-style models but reaches comparable conclusions. [src: nmdc_community_metabolic_ecology]
- It cites Danczak et al. (2020) as establishing a meta-metabolome ecology framework in which assembly processes govern metabolite accumulation. [src: nmdc_community_metabolic_ecology] It says its PCA extends this to genome-predicted metabolic potential, which clusters strongly by ecosystem. [src: nmdc_community_metabolic_ecology]
- It cites Ramoneda et al. (2023) as finding amino acid auxotrophy rates taxonomically structured and environmentally distributed [src: nmdc_community_metabolic_ecology], and as using GapMind to show non-random auxotrophy distributions across phyla and environments. [src: nmdc_community_metabolic_ecology] It says its community-weighted extension shows these patterns aggregate into ecosystem-level signals. [src: nmdc_community_metabolic_ecology]
- It cites Gowda et al. (2022) as showing that gene content predicts metabolite dynamics in model communities. [src: nmdc_community_metabolic_ecology] Its leucine (r = −0.33) and arginine (r = −0.30) results at environmental scale are weaker but directionally consistent. [src: nmdc_community_metabolic_ecology]

### Overall claims

The report states that community-level amino acid biosynthesis completeness negatively predicts ambient amino acid concentrations even in noisy cross-study environmental data. It suggests community metabolic potential predicts ecosystem chemistry beyond taxonomic composition alone. It describes the work, to its knowledge, as the first application of GapMind community-weighted pathway completeness scores to predict environmental metabolomics across a large cross-habitat NMDC dataset. It presents the integration as a scalable approach for testing metabolic ecological hypotheses from public data lakehouses. [src: nmdc_community_metabolic_ecology]

## Data and Methods

The report integrates 305M GapMind pathway records (27,690 GTDB species × 80 pathways) with NMDC multi-omics for 220 samples spanning two habitat types. The community pathway matrix held 220 samples and 80 GapMind pathways (18 amino acid, 62 carbon). [src: nmdc_community_metabolic_ecology] Other sample sets were:

- 175 samples with at least one metabolomics file [src: nmdc_community_metabolic_ecology]
- 131 samples in the H1 analysis matrix, with both amino acid pathway completeness and metabolomics [src: nmdc_community_metabolic_ecology]
- 174 samples in the full merged analysis-ready matrix [src: nmdc_community_metabolic_ecology]

The 220-sample cohort had 126 Soil, 33 Freshwater and 61 samples with unrecorded ecosystem type. Taxonomy bridge coverage averaged 94.6%. All 220 samples passed the 30% quality control (QC) threshold, and 92% of samples mapped ≥85% of community abundance to GTDB pangenome species. Community completeness used `frac_complete`, the fraction of taxa with GapMind score ≥ 5 and no missing steps. The report chose this over `frac_likely_complete` (score ≥ 4) because an unambiguous complete call matches the BQH prediction. It computed `frac_likely_complete` in NB03 for sensitivity comparisons. [src: nmdc_community_metabolic_ecology]

Data came from three KBase Data Lakehouse sources:

- The nmdc_arkin collection supplied centrifuge_gold, omics_files_table, study_table and abiotic_features, for species-level community taxonomy, sample-to-file bridging, study metadata and environmental measurements. [src: nmdc_community_metabolic_ecology]
- The nmdc_arkin metabolomics_gold table supplied per-sample LC-MS metabolomics, 3.1M records across 48 studies. [src: nmdc_community_metabolic_ecology]
- The kbase_ke_pangenome collection supplied gapmind_pathways, gtdb_species_clade and pangenome, for GapMind completeness scores (305M rows), the GTDB taxonomy bridge and per-species statistics. [src: nmdc_community_metabolic_ecology]

Metabolites were matched to pathways by string-based compound names. Shikimic acid and 3-dehydroshikimic acid served as metabolomics proxies for chorismate pathway activity. [src: nmdc_community_metabolic_ecology]

The report's data tables hold these sizes and contents:

- The long-format community pathway matrix has ~17,600 rows. [src: nmdc_community_metabolic_ecology]
- The metabolomics matrix has 175 rows of normalised metabolite intensities (175 samples × 476 compounds). [src: nmdc_community_metabolic_ecology]
- The amino acid metabolite table has 737 rows of sample-by-pathway log-intensities for 15 matched amino acid pathways. [src: nmdc_community_metabolic_ecology]
- The analysis-ready matrix has 174 rows merging pathway completeness, metabolomics and abiotic features. [src: nmdc_community_metabolic_ecology]
- The H1 correlation table has 15 rows of Spearman r, p and BH-FDR q per pathway, with 13 testable and 2 skipped (gln n=4, pro n=9). [src: nmdc_community_metabolic_ecology]
- The PCA scores table has 220 rows (PC1–5 and ecosystem label), and the loadings table has 80 rows for all pathways on PC1 and PC2. [src: nmdc_community_metabolic_ecology]

The analysis ran in five notebooks. They covered NMDC schema exploration, sample inventory, taxonomy classifier comparison and metabolomics annotation rates. They mapped NMDC Centrifuge taxa to GTDB pangenome species and computed per-sample bridge coverage. They extracted GapMind species-level completeness and computed community-weighted scores for 220 samples × 80 pathways. They extracted and normalised metabolomics, matched compounds to amino acid pathways, and merged the pathway matrix with abiotic features. The last ran H1 Spearman/BH-FDR tests, H2 PCA with Kruskal-Wallis ecosystem separation, and per-pathway boxplots. [src: nmdc_community_metabolic_ecology]

## Caveats and Open Work

- All 33 Freshwater samples lacked paired metabolomics. They were excluded from H1 and used only in the pathway-based PCA. [src: nmdc_community_metabolic_ecology] H1 is effectively a soil-only test, and freshwater community-scale BQH dynamics are untested. [src: nmdc_community_metabolic_ecology] In addition, 95% of H1 samples came from one study. [src: nmdc_community_metabolic_ecology] The report proposes obtaining or generating metabolomics for the 33 Freshwater NMDC samples to test whether BQH dynamics differ between aquatic and terrestrial communities, which it calls a key open question given their strikingly different pathway completeness profiles. [src: nmdc_community_metabolic_ecology]
- The H1 dataset is effectively single-study. The report proposes replication in additional NMDC studies with paired taxonomy and metabolomics to test whether the leucine and arginine signals generalise beyond the current cohort. [src: nmdc_community_metabolic_ecology]
- Most individual pathway correlations were not significant after FDR correction, and arginine lost significance in the Soil-only analysis. [src: nmdc_community_metabolic_ecology] Methionine's effect was limited by sample size. [src: nmdc_community_metabolic_ecology]
- The tyrosine explanation is a hypothesis, not a tested result. [src: nmdc_community_metabolic_ecology]
- Abiotic features (such as pH, temperature and total organic carbon) were all NaN (not a number) in the 174-sample analysis matrix. This prevented partial correlations controlling environmental gradients that could confound H1 and H2. [src: nmdc_community_metabolic_ecology] The report proposes including pH, temperature and total organic carbon in a partial correlation or mixed-effects model once NMDC abiotic data are populated for the metabolomics-overlap samples, to strengthen the H1 signal or identify confounders. [src: nmdc_community_metabolic_ecology]
- GapMind completeness indicates gene presence, not expression. Transcriptomics would be needed to test whether expressed biosynthesis correlates more strongly with metabolite pools. [src: nmdc_community_metabolic_ecology] The report proposes pairing metatranscriptomics with metabolomics in a subset of NMDC samples to compare expressed pathway completeness, genomic potential and metabolite abundance, testing whether expression rather than gene presence drives the BQH signal. [src: nmdc_community_metabolic_ecology]
- An isoleucine/leucine substring collision was found by automated review and corrected in NB04 cell-14 with first-match-wins. Reported results reflect the corrected run. [src: nmdc_community_metabolic_ecology]
- NMDC KEGG compound IDs (identifiers) have a 2% annotation rate, limiting KEGG-based matching. [src: nmdc_community_metabolic_ecology] Cysteine, histidine and lysine remain untestable because their compounds were not detected. [src: nmdc_community_metabolic_ecology] metabolomics_gold currently lacks KEGG compound annotations for these three pathways. [src: nmdc_community_metabolic_ecology] The report proposes improving those annotations to expand the H1 test set from 13 to 16 testable pathways and improve statistical power. [src: nmdc_community_metabolic_ecology]
- The 61 samples with Unknown ecosystem likely represent a mix of soil subtypes or sediment environments. [src: nmdc_community_metabolic_ecology] The report proposes resolving their habitat identity via NMDC ENVO (Environment Ontology) annotations or study-level metadata, which could improve H2 power and reveal finer-scale metabolic niche structure. [src: nmdc_community_metabolic_ecology]
- The chorismate correlation (r = −0.038) should be read cautiously. Its proxies are upstream intermediates that reflect precursor availability rather than chorismate pool size. [src: nmdc_community_metabolic_ecology]
- For ~1,352 Centrifuge taxa matching multiple GTDB clades, one representative clade was chosen by alphabetical tiebreaking on gtdb_species_clade_id, documented in NB03 cell-17. [src: nmdc_community_metabolic_ecology] Genus-proxy-ambiguous taxa account for ~6.5% of mapped abundance, which bounds sensitivity to this choice. [src: nmdc_community_metabolic_ecology]
- The report suggests study-level random effects for future multi-study analyses. [src: nmdc_community_metabolic_ecology]

## Slots Into

- [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]]: 11 of 13 negative correlations with sign test p = 0.011, and leucine and arginine significant after FDR correction. [src: nmdc_community_metabolic_ecology]
- [[concepts/ecosystem-differentiation-of-community-metabolic-potential]]: Soil and Freshwater separate on PC1 and PC2, and 17 of 18 amino acid pathways differ by ecosystem. [src: nmdc_community_metabolic_ecology]
- [[concepts/confounding-and-robustness-in-environmental-metabolomics-genomics-association]]: the Soil-only rerun and the single-study dominance check. [src: nmdc_community_metabolic_ecology]
- [[concepts/carbon-pathway-profiles-as-predictors-of-environment-and-lifestyle]]: PC1 is dominated by carbon utilization pathways. [src: nmdc_community_metabolic_ecology]
- [[concepts/compound-identifier-ambiguity-in-linking-metabolites-to-metabolic-models]]: the isoleucine/leucine mapping bug diluted the leucine signal until fixed. [src: nmdc_community_metabolic_ecology]
