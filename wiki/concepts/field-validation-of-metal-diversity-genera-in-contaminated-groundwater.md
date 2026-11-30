---
type: "Concept"
description: "Observational tests of whether genera with diverse metal resistance are more prevalent or selected in groundwater and the contaminated, carbon-amended Oak Ridge subsurface; stops at global comparative analyses."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md"]
---
# Field validation of metal-diversity genera in contaminated groundwater

The report states that its two field tracks, A (groundwater prevalence) and B (the Oak Ridge time series), independently confirm the phylogenetic generalized least squares (PGLS) prediction in field data. [src: microbeatlas_metal_ecology]
It also finds higher community metal diversity in plume wells and a rise after carbon amendment. It finds no groundwater-specific enrichment, and it says the data do not uniquely support a metal-contamination mechanism. [src: microbeatlas_metal_ecology]

## Literature Context

The candidate papers mostly show that metal contamination restructures microbial communities and enriches resistance functions. They do not test whether genera with diverse metal resistance are more prevalent in groundwater. In a metagenomic study of a heavy-metal-contaminated groundwater community exposed for about 50 years to metals, nitric acid and organic solvents, species, allelic and metabolic diversity fell sharply [PMID 20182523](https://pubmed.ncbi.nlm.nih.gov/20182523/). The surviving community was simple and mainly clonal denitrifying gamma- and beta-proteobacteria. It was overabundant in genes conferring resistance to nitrate, heavy metals and acetone, and lateral gene transfer was proposed as important for adaptation [PMID 20182523](https://pubmed.ncbi.nlm.nih.gov/20182523/). A study of an abandoned sewage reservoir found metal-resistant species abundant in the most contaminated zone and metal-sensitive species prevailing in the least contaminated zone. Homogeneous selection dominated assembly there [PMID 32683027](https://pubmed.ncbi.nlm.nih.gov/32683027/). Other surveys point the same way. Functional predictions for mercury and arsenic resistance genes increased with pollution at a brownfield [PMID 36804142](https://pubmed.ncbi.nlm.nih.gov/36804142/). Estuarine sediment was enriched in metal-resistant genera [PMID 42575174](https://pubmed.ncbi.nlm.nih.gov/42575174/). In North China industrial groundwater, heavy metals became the key driver of community composition and explained 50.80% of the change [PMID 38754488](https://pubmed.ncbi.nlm.nih.gov/38754488/).

The literature is not uniform on selection. In antimony-contaminated groundwater, Sb drove deterministic heterogeneous selection of bacterial communities. Assembly of Sb-resistant bacteria and archaea was instead dominated by stochastic processes [PMID 37714340](https://pubmed.ncbi.nlm.nih.gov/37714340/). In an alkaline vanadium tailing pond, stochastic processes governed water communities and deterministic processes governed sediment communities [PMID 38181847](https://pubmed.ncbi.nlm.nih.gov/38181847/). Analysis of 242 samples from the NCBI database on nitrate and Cr(VI) contamination also stressed that energy substances and pollutant species shape communities. It named Azoarcus, Pseudomonas and Thauera as candidates for simultaneous reduction, and its resistance gene results (such as chrA) came from PICRUSt2 predictions [PMID 34634272](https://pubmed.ncbi.nlm.nih.gov/34634272/).

The corpus's Oak Ridge time-series result is consistent with this literature. Community weighted mean metal-type diversity was higher in the plume wells FW215/FW216 and rose after carbon amendment (ρ = +0.383, n = 133). This parallels the contaminated-versus-less-contaminated contrasts in the reservoir and groundwater studies [PMID 32683027](https://pubmed.ncbi.nlm.nih.gov/32683027/) [PMID 38754488](https://pubmed.ncbi.nlm.nih.gov/38754488/). It also fits the picture of resistance-enriched survivors under long-term stress [PMID 20182523](https://pubmed.ncbi.nlm.nih.gov/20182523/). The corpus's own caveat applies: only 16.8% of reads could be joined to metal data, and robustness to coverage was not tested. The candidate studies are also mostly amplicon or functional-prediction surveys at single sites, so the agreement is qualitative.

The corpus's groundwater-wide analysis is novel relative to these candidates. Across 1,624 groundwater samples, genus metal-type count correlated with prevalence (ρ = +0.112, p = 0.0019). It did not correlate with fold enrichment (ρ = +0.042, p = 0.242), and that null stays null. None of the candidate papers tests a genus-level trait such as metal-type breadth against prevalence across many samples, so this extends the site-level evidence to a trait-based, cross-site test. The mixed deterministic and stochastic findings in antimony and vanadium systems [PMID 37714340](https://pubmed.ncbi.nlm.nih.gov/37714340/) [PMID 38181847](https://pubmed.ncbi.nlm.nih.gov/38181847/) are a reminder that the modest prevalence effect need not indicate metal selection. This agrees with the report's own caution that it does not uniquely support a contamination mechanism.

The Sulfurimonas counterexample, which declined after amendment, matches the view in [PMID 34634272](https://pubmed.ncbi.nlm.nih.gov/34634272/) that energy substances, not only metals, structure groundwater communities.

## Track A: groundwater prevalence

The report predicted that genera with broader metal-type resistance repertoires, if ecological generalists, should be more prevalent in groundwater samples. Track A used 1,624 groundwater samples from the KBase Data Lakehouse. Prevalence supported the prediction, but fold enrichment did not. Top-quartile metal-diversity genera were 31% more prevalent in groundwater (Mann-Whitney p=0.007). [src: microbeatlas_metal_ecology]

| Test (767 genera unless noted) | Prevalence | Fold enrichment |
|---|---|---|
| Spearman, metal types | ρ = +0.112, p = 0.0019 [src: microbeatlas_metal_ecology] | ρ = +0.042, p = 0.242 [src: microbeatlas_metal_ecology] |
| Mann-Whitney, top-Q4 vs bottom-Q1 (213 vs 429 genera) | p = 0.007 [src: microbeatlas_metal_ecology] | p = 0.181 [src: microbeatlas_metal_ecology] |

Median groundwater prevalence was 0.81% for top-Q4 genera and 0.62% for bottom-Q1 genera, a ratio of 1.31×. The report calls the effect modest. It reads it as consistent with the global PGLS effect being partial after removing phylogenetic structure. [src: microbeatlas_metal_ecology]

The report treats the lack of fold-enrichment signal as a meaningful null. Track A confirms the prevalence association but not groundwater-specific enrichment beyond the global baseline. It offers two explanations. The prevalence advantage may be a general breadth effect. The 1,624-sample subset may also be underpowered. Track A is consistent with the PGLS finding but does not uniquely support a metal-contamination mechanism. The report still describes it as independent field cross-validation of the PGLS finding, from a different data source. [src: microbeatlas_metal_ecology]

### Candidate genera

The candidate table gives groundwater prevalence, fold enrichment versus non-groundwater samples, and metal types for each genus. [src: microbeatlas_metal_ecology]

| Genus | Prevalence (%) | Fold enrichment | Metal types |
|---|---|---|---|
| Azospira | 5.21 [src: microbeatlas_metal_ecology] | 2.3× [src: microbeatlas_metal_ecology] | 3.0 [src: microbeatlas_metal_ecology] |
| Enterobacter | 4.80 [src: microbeatlas_metal_ecology] | 1.1× [src: microbeatlas_metal_ecology] | 3.1 [src: microbeatlas_metal_ecology] |
| Citrobacter | 0.89 [src: microbeatlas_metal_ecology] | 2.8× [src: microbeatlas_metal_ecology] | 3.7 [src: microbeatlas_metal_ecology] |
| Enterococcus | 0.71 [src: microbeatlas_metal_ecology] | 2.8× [src: microbeatlas_metal_ecology] | 3.3 [src: microbeatlas_metal_ecology] |
| Noviherbaspirillum | 1.01 [src: microbeatlas_metal_ecology] | 1.4× [src: microbeatlas_metal_ecology] | 3.0 [src: microbeatlas_metal_ecology] |
| Franconibacter | 0.39 [src: microbeatlas_metal_ecology] | 1.6× [src: microbeatlas_metal_ecology] | 3.5 [src: microbeatlas_metal_ecology] |

Pseudomonas has 2.1 metal types and is not in the top 15, so it has no prevalence or enrichment estimate. The report calls Azospira a denitrifier with the highest prevalence among high-metal-diversity genera. It reads the 2.8× enrichment of Citrobacter and Enterococcus as consistent with its ENIGMA experimental predictions. [src: microbeatlas_metal_ecology] See also [[entities/citrobacter]], [[entities/enterobacter]] and [[entities/pseudomonas]].

## Track B: the Oak Ridge field time series

The report's Track B processed PRJNA1084851, an ENIGMA Oak Ridge Field Research Center (ORFRC) dataset of 133 samples and 24,295 operational taxonomic units (OTUs). The full amplicon pipeline ran for all 133 samples, and all 133 passed quality control (QC). Of these OTUs, 14,021 had genus-level SILVA 138 taxonomy. Only 1,637 OTUs, 16.8% of reads, could be joined to genus metal-diversity data. The community weighted mean (CWM) of metal-type diversity ranged from 1.01 to 1.83, with mean 1.28 ± 0.19. [src: microbeatlas_metal_ecology]

### Coverage limit

The CWM excludes about 83% of reads, from genera without taxonomy matches. It would be biased upward if the uncovered genera were systematically more metal-sensitive. The report calls the variation and its link to plume status consistent with real biology, but robustness to coverage fraction has not been formally tested. It recommends correlating per-sample CWM with covered-read fraction before further use. [src: microbeatlas_metal_ecology] See [[concepts/robustness-of-exploratory-associations-to-coverage-fraction-and-site-covariate-specification]] and [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits]].

### Wells, plume status and time

CWM differed across the 8 wells (Kruskal-Wallis H = 29.10, n = 133, p = 0.0001). CWM was significantly higher in the contamination-plume wells FW215 and FW216 (Kruskal-Wallis p = 0.0001), and in contaminated FW wells generally. The two wells the report places in the uranium/nitrate plume had the highest medians. [src: microbeatlas_metal_ecology]

| Well | Median CWM |
|---|---|
| FW215 | 1.37 [src: microbeatlas_metal_ecology] |
| FW216 | 1.36 [src: microbeatlas_metal_ecology] |
| GP01 | 1.23 [src: microbeatlas_metal_ecology] |
| GP03 | 1.22 [src: microbeatlas_metal_ecology] |
| MLSB3 | 1.14 [src: microbeatlas_metal_ecology] |
| MLSA3 | 1.09 [src: microbeatlas_metal_ecology] |
| FW202 | 1.08 [src: microbeatlas_metal_ecology] |
| MLSG4 | 1.08 [src: microbeatlas_metal_ecology] |

The report reads the higher plume-well CWM as consistent with metal-contaminated subsurface environments selecting genera with broader repertoires. [src: microbeatlas_metal_ecology]

CWM rose with time after carbon amendment across all wells (Spearman ρ = +0.383, n = 133, p < 0.0001). Within FW216 the correlation was ρ = +0.576 (n = 40, p = 0.0001). CWM also differed between EVO09 and EVO17 (n = 52 vs 81, p = 0.0012). The report suggests that carbon amendment progressively selects metal-diverse communities, possibly through reducing conditions that change the speciation of redox-active U, Fe and S. It also says the temporal rise points to active ecological selection. The report words the mechanism as a possibility. It interprets Track B as within-study support for the PGLS finding. [src: microbeatlas_metal_ecology]

### Genus-level observations

Sulfurimonas decreased with time (ρ = −0.323, n = 133, p = 0.0002). The report proposes that amendment depletes its preferred electron acceptors, nitrate and oxygen. It presents Sulfurimonas as a counterexample: a prevalent generalist driven by electron-acceptor availability, so not all dominant groundwater taxa are metal-diverse. Nitrospira (25 OTUs, 88.7% prevalence) was most abundant in plume well FW215. Candidatus Jorgensenbacteria (Patescibacteria/CPR, candidate phyla radiation; 122 OTUs, 99.2% prevalence) was ubiquitous. Citrobacter and Thermodesulfovibrio were not detected, either because they were below detection or because genus names did not match SILVA nomenclature. The report states that Tracks A and B are complete and produced a candidate OTU list and shortlist. [src: microbeatlas_metal_ecology]

## Other related evidence

Other reports give related evidence. Two come from isolate comparisons and are not Oak Ridge field tests.
- Bacteria isolated from metal-contaminated environments carry more metal tolerance gene content than bacteria from uncontaminated environments. Species with larger core genomes encoding more metal tolerance functions score higher and are more likely to occur in contaminated environments. [src: bacdive_metal_validation] See [[concepts/isolation-environment-validation-of-genome-predicted-metal-tolerance]].
- A within-site Spearman analysis of 29 metagenome-assembled genomes (MAGs) from 3 wells gave burden ρ = −0.41 (p = 0.029). The report classes it as uninformative because of a data coverage failure. [src: comprehensive_metal_ecology]
- At SSO, the report finds significant meter-scale community turnover. It reads this as plumes structuring communities at sub-decameter resolution. [src: enigma_sso_asv_ecology] Groundwater there is enriched in Rhodanobacter, Gallionella and Sideroxydans, which the report describes as thriving in flowing, metal-rich plume water. [src: enigma_sso_asv_ecology] See [[concepts/meter-scale-spatial-structure-and-distance-decay-of-subsurface-communities]].
- One report interprets genus co-occurrence as a global pH-driven niche partition that mirrors nitric acid leachate lowering pH in plume wells. [src: genotype_to_phenotype_enigma] See [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities]].
- Another report cites Michael et al. (2024) for reproducible succession after carbon amendment at Oak Ridge. It reads its own uranium-abundance correlations as supporting a deterministic response. [src: lab_field_ecology]
- A cultivation-gap report states that enrichment of conjugation/mobile genetic element (MGE) markers in cultured genomes contradicts the prediction from Goff et al. (2024). That study found MGEs from the contaminated Oak Ridge subsurface enriched in heavy metal resistance gene clusters, suggesting MGE-borne adaptation. [src: oak_ridge_cultivation_gap] See [[concepts/mobile-genetic-element-retention-in-cultured-isolates-versus-episomal-loss]].

## Open Directions

- Correlate per-sample CWM with covered-read fraction in PRJNA1084851, as the report recommends. This tests whether the plume and time trends survive the 16.8% read coverage.
- Repeat Track A with a larger groundwater set or a matched non-metal-impacted control. This would show whether the null fold enrichment reflects low power or a general breadth effect.
- Add well-level uranium, nitrate and pH covariates to the Track B models. This would separate metal selection from electron-acceptor effects such as the Sulfurimonas decline.
- Check the SILVA-to-GTDB name matching for Citrobacter and Thermodesulfovibrio. This would show whether their absence is real.
