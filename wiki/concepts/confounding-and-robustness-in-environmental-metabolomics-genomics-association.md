---
type: "Concept"
description: "How study structure, ecosystem stratification, missing abiotic covariates, compound-mapping errors and sample size limit inference when pairing community pathway completeness with metabolomics."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Confounding and robustness in environmental metabolomics–genomics association

This page covers how study structure, ecosystem mix, missing environmental covariates, compound-mapping errors and small samples limit inference when community pathway completeness is paired with metabolomics. The best-tested case is the NMDC leucine signal, which survives soil-only stratification (q = 0.022 unchanged) but rests on a dataset that is 95% single-study. [src: discoveries] Other reports add parallel limits on sample size, missing abiotic data and genome-size confounding. [src: harvard_forest_warming, comprehensive_metal_ecology] Most evidence comes from one NMDC analysis, so it is one case, not a general result.

## Literature Context

The only candidate paper is a human clinical multiomics study, not an environmental one, so it bears on the hub only loosely. It studied metabolic dysfunction-associated fatty liver disease (MAFLD) in 56 heterogeneous patients. It combined oral and gut metagenomics with plasma metabolomics and inflammatory proteomics [PMID 35128832](https://pubmed.ncbi.nlm.nih.gov/35128832/). The abstract says the aim was to decipher hepatic steatosis pathogenesis by excluding critical confounding factors, namely genetic variants and diabetes. The authors integrated the data in a biological network, identified key features and used them to predict steatosis. They then report validating the findings in a follow-up cohort of 22 subjects with varying degrees of steatosis [PMID 35128832](https://pubmed.ncbi.nlm.nih.gov/35128832/). The abstract does not say whether that cohort was independent of the first. It also gives no effect sizes or robustness statistics, so it cannot be used to benchmark any specific result here.

The shared methodological point is that pairing microbiome or genomic data with metabolomics needs explicit handling of confounders and some form of validation, and the study's design reflects this. The hub's findings are consistent with that general stance. The NMDC leucine signal was checked by soil-only stratification and study-level blocking, and the arginine signal was re-tested after excluding the minor second study. The paper's confounders are host genetics and diabetes, which are clinical variables. The hub's confounders are study structure, ecosystem type, missing abiotic covariates (pH, temperature, total organic carbon) and compound-name collisions. The paper does not address any of these, so the hub's treatment of them is novel relative to this candidate. The candidate neither supports nor contradicts the hub's specific results, including the leucine signal and the weaker arginine signal under stratification.

The two studies also differ in scale and in how they handled confounding. The clinical study restricted its cohort by design and used a validation cohort of 22 subjects. The NMDC analysis could not restrict or adjust for abiotic gradients because those covariates were all missing. Its leucine result rests on a dataset that is 95% single-study. The hub's open directions are replication on further NMDC studies, abiotic partial correlation or mixed models, freshwater metabolomics, PC1-residualized tests and a substring-collision audit. These come from the corpus's own limitations, and this paper does not support them. The literature evidence available here is therefore too thin to place the hub's claims, and the hub's findings stand largely on the corpus's own checks. See [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]] for the biological context.

## Study structure

The NMDC H1 dataset is effectively single-study. 125 of 131 samples (95%) come from nmdc:sty-11-r2h77870, and the other 6 come from a second study, nmdc:sty-11-547rwq94. [src: discoveries, nmdc_community_metabolic_ecology] This leaves cross-study LC-MS (liquid chromatography-mass spectrometry) protocol heterogeneity largely absent as a confounder for leucine, because all 62 leucine samples came from one study with consistent analytical methods. [src: nmdc_community_metabolic_ecology] The report also says the leucine signal is internally consistent within one analytical protocol, and it concludes that cross-study protocol heterogeneity is effectively absent as a confounder. [src: discoveries]

The same fact limits generality. The report notes that replication across more NMDC studies with paired taxonomy and metabolomics would test whether the leucine and arginine signals generalise. [src: nmdc_community_metabolic_ecology] It recommends counting study-level sample representation before treating aggregate NMDC metabolomics as cross-study data. [src: discoveries] For broader multi-study coverage, it suggests modelling study-level random effects to improve power. [src: nmdc_community_metabolic_ecology] A separate report makes the same point about a per-sample rank test. It calls the current environmental contrast an exploratory ranking and recommends a study-aware mixed model or a sample-level permutation that respects study structure. [src: enigma_carbon_census_1]

The minor study does not drive the results. Excluding the 6-sample second study gave arginine r = −0.264, p = 0.019 (n = 78), which the report reads as showing the signal is not driven by that study. [src: nmdc_community_metabolic_ecology]

## Ecosystem stratification

Ecosystem type is a strong source of variation. 17/18 amino acid pathways differ across ecosystem types (q < 0.05, Kruskal-Wallis). The report attributes this mainly to carbon substrate availability, not biosynthesis capacity. It warns that carbon substrate range is the dominant ecological axis of community metabolic potential and can confound amino acid pathway analyses. It recommends PC1-residualized or ecosystem-stratified Black Queen Hypothesis tests. [src: discoveries] See [[concepts/ecosystem-differentiation-of-community-metabolic-potential]] and [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]].

The soil-only sensitivity analysis used the 125 Soil samples and excluded the 6 Unknown-ecosystem samples. [src: nmdc_community_metabolic_ecology] Results were mixed:

- Leucine stayed FDR-significant (r = −0.390, q = 0.022, n = 62). This is identical to the full cohort because all leucine samples were Soil. [src: nmdc_community_metabolic_ecology, discoveries]
- Arginine lost FDR significance (r = −0.264, q = 0.117, n = 78) but stayed directionally consistent. This is a null result that limits the arginine finding. [src: nmdc_community_metabolic_ecology]
- The binomial sign test was unchanged, with 11/13 pathways negative and p = 0.011. The report takes this as showing the majority-negative direction is robust to ecosystem stratification. [src: nmdc_community_metabolic_ecology]

All 33 Freshwater samples lacked paired NMDC metabolomics. They were excluded from H1 and kept for the principal component analysis in H2 using pathway completeness alone. H1 is therefore effectively soil-only, and freshwater Black Queen dynamics are untested. [src: nmdc_community_metabolic_ecology]

## Missing abiotic covariates

Environmental covariates were missing in several analyses. In the 174-sample NMDC matrix, abiotic features were all NaN (not a number). That prevented partial correlations controlling for environmental gradients that could confound H1 and H2. [src: nmdc_community_metabolic_ecology] In Harvard Forest, abiotic_features are all zeros because of a study-specific NMDC parsing artifact. There are no in-lakehouse soil temperature, pH or nitrogen measurements, so the +5°C treatment label is the only environmental contrast. [src: harvard_forest_warming] The ENIGMA SSO analysis has the same gap. Its geochemistry (221 sample tubes registered in CORAL) is not loaded into the KBase Data Lakehouse, so inferences rely on community composition alone and the plume model awaits geochemical confirmation. [src: enigma_sso_asv_ecology] See [[concepts/annotation-and-environmental-metadata-table-gaps-in-the-data-lakehouse]].

For NMDC, the report proposes adding pH, temperature and total organic carbon in a partial correlation or mixed-effects model once abiotic data are populated. This would strengthen the H1 signal or identify confounders. [src: nmdc_community_metabolic_ecology] A separate NMDC metagenome ecosystem breakdown was limited, with only 2 samples matching the API (application programming interface) query format. [src: snipe_defense_system]

## Compound-mapping errors and detection gaps

A mapping error changed the headline result. Isoleucine compounds matched the "leucine" substring, which automated review found. It was corrected with first-match-wins in NB04 cell-14, and the reported results reflect the corrected run. Three misassigned isoleucine compounds had near-zero completeness-versus-metabolite correlation and diluted the true leucine signal. The fix strengthened the signal from r −0.326 to −0.390 and q 0.045 to 0.022. [src: nmdc_community_metabolic_ecology] Here the error biased toward the null, but it shows how sensitive these tests are to compound assignment. See [[concepts/compound-identifier-ambiguity-in-linking-metabolites-to-metabolic-models]].

Detection also limits which pathways can be tested:

- Glutamine (n = 4) and proline (n = 9) were skipped in the H1 correlation analysis for insufficient metabolomics coverage. [src: nmdc_community_metabolic_ecology]
- Three pathways (cys, his, lys) remain untestable in the 175-sample overlap cohort because compounds were not detected. [src: discoveries]
- Chorismate is rarely detected. Shikimic acid and 3-dehydroshikimic acid stand in as upstream proxies, but they reflect precursor availability, not chorismate pool size. [src: discoveries]

## Genome size, pathway-call limits and sample size

Genome size is a recurrent confounder in other reports. Adding it as a covariate changed a metal-gene coefficient from 0.021 to 0.011, a 46.7% attenuation (p = 0.006). The report classed this as robust, below its 50% threshold. [src: comprehensive_metal_ecology] The PHB (polyhydroxybutyrate) association with niche breadth is largely explained by genome size (partial rho = −0.047). [src: phb_granule_ecology] GapMind trp and tyr completeness scores are proxies for overall pathway completeness. Isolating specific coupling would need control for genome size or total pathway count. [src: pgp_pangenome_ecology] One analysis used only GapMind complete and likely_complete categories and may miss partial pathways. [src: essential_metabolome] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]] and [[entities/gapmind]].

Small samples limit power. Harvard Forest omics samples (n=28 metagenome, n=39 metatranscriptome) limit per-KO (KEGG ortholog) FDR power across 12-14K KOs. [src: harvard_forest_warming] In the gene-function agora report, sample-size effect inflation, especially PSII (photosystem II) n=21, remains an acknowledged limit. [src: gene_function_ecological_agora]

Pairing can also fail. In the IBD work, adding cMD_IBD pathways to the HMP2 multi-omics analysis would need sample-level pairing, because that pathway slice is not paired with HMP2 metabolomics. In the same work, the report interprets the within-paired-sample substrate-product signature for 7α-dehydroxylation as preserved despite dietary and antibiotic confounding of bile-acid pool sizes across cohorts. [src: ibd_phage_targeting]

## Open Directions

- Replicate the NMDC H1 analysis in additional studies with paired taxonomy and metabolomics. This would test whether the leucine and arginine signals generalise beyond a single-study cohort.
- Refit H1 with study-level random effects or a sample-level permutation that respects study structure. This would replace exploratory rankings with defensible statistics.
- Populate abiotic variables (pH, temperature, total organic carbon) for the metabolomics-overlap samples and rerun H1 as a partial correlation or mixed model. This would test the environmental confounding that could not be assessed here.
- Pair freshwater samples with metabolomics, or find freshwater studies that have it. That would test Black Queen dynamics outside soil.
- Rerun the pathway-completeness association with genome size or total pathway count as covariates, and with PC1-residualized carbon substrate range. This would separate specific coupling from general metabolic breadth.
