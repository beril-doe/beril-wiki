---
type: "Concept"
description: "Using abundance-weighted genus-level trait prevalence to infer community traits in metagenomes and correlating them with abiotic variables; stops at inference-level evidence."
sources: ["summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Metagenome-based cross-validation of genomic trait predictions

This page covers using abundance-weighted genus-level trait prevalence to infer community traits in metagenomes and correlating them with abiotic variables. The evidence is at the inference level. Several projects find the expected directions, but the reports say shared taxa inflate the signal [src: functional_dark_matter] and that trait assignments are not direct genomic measurements. [src: enigma_sso_asv_ecology] The PHB abiotic correlations have modest effect sizes [src: phb_granule_ecology], and the approach has not been independently validated for prophage genes. [src: prophage_ecology] See also [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance]].

## Literature Context

The candidate papers show that linking taxonomy or marker genes to community function in environmental samples is common, but they offer only indirect support for the hub's specific method. That method infers a community trait from abundance-weighted genus-level prevalence and correlates it with abiotic variables in metagenomes. A global soil metagenomic study reports that taxonomic composition varies widely with climate and soil physicochemical gradients, while functional potentials based on metagenomic gene abundances are redundant [PMID 35586865](https://pubmed.ncbi.nlm.nih.gov/35586865/). If function is more conserved than taxonomy, a trait inferred from genus identity may not track community function evenly across sites. That bears on the genus-level conservation assumption the prophage_ecology report flags.

Several papers support the broader idea that environmental gradients shape traits at the genus or community level. In a Southern California reciprocal transplant experiment, site significantly affected Sphingomonas functional composition (R2 = 0.465) and clade composition (R2 = 0.400) (PERMANOVA, P < 0.001) [PMID 38572990](https://pubmed.ncbi.nlm.nih.gov/38572990/). A 25-site grassland nutrient-addition experiment found that N and P additions shifted bacterial life-history strategies, decreasing average genome size and raising copiotroph abundance. The metagenomes came from only a subset of sites [PMID 26283343](https://pubmed.ncbi.nlm.nih.gov/26283343/). Along an elevation gradient, phosphorus-cycling gene composition tracked pH, organic carbon and phosphate [PMID 41334926](https://pubmed.ncbi.nlm.nih.gov/41334926/). A study of Indian solar salterns reported salinity as a dominant filter on taxonomic and functional composition across four sites [PMID 42321634](https://pubmed.ncbi.nlm.nih.gov/42321634/). A SAR324 metapangenome showed depth-dependent differences in metabolic potential among ecotypes [PMID 34389059](https://pubmed.ncbi.nlm.nih.gov/34389059/). The depth result is the closest analogue to the PHB depth correlation (rho = -0.119) in the hub, though it concerns one marine lineage and not an abundance-weighted trait score.

The mining-stream study is a caution about inference. It predicted function from amplicon data with PICRUSt2, and it found that metal concentration structured bacteria, archaea and fungi [PMID 41539526](https://pubmed.ncbi.nlm.nih.gov/41539526/). Its authors read the greater stability of archaeal and fungal communities as indicating potential functional redundancy. Trait inference from taxonomy is also used outside the hub's setting. A bioreactor study used genome-resolved metagenomics to assign life-history strategies to communities under disturbance [PMID 42023670](https://pubmed.ncbi.nlm.nih.gov/42023670/).

The corpus findings are consistent with this literature in direction. Taxonomy and environment covary, and genomic traits shift along gradients. The hub's PHB and prophage correlations fit that pattern, with the modest PHB effects (|rho| < 0.12) and the pH and temperature predictors for prophage burden. They extend the literature by testing pre-registered predictions in NMDC, where all 4 testable abiotic predictions were confirmed. None of the candidates tested compositional coupling directly. The functional_dark_matter report's caution that coupling inflates its NMDC signal is therefore novel relative to these papers and remains unresolved by them. The redundancy finding in [PMID 35586865](https://pubmed.ncbi.nlm.nih.gov/35586865/) is a mild tension. It suggests that genus-level inference could overstate functional differences. None of these papers validates genus-level prophage inference, so the hub's caveat stands.

## Pre-registered abiotic predictions in NMDC

The functional_dark_matter report found that all 4 testable pre-registered abiotic predictions held in NMDC metagenomes. The report calls these independent confirmations because the NMDC samples are entirely separate from the pangenome-based carrier analysis. [src: functional_dark_matter] The four tests were:

| Carrier class | Abiotic variable | rho | n | FDR |
|---|---|---|---|---|
| nitrogen source | total nitrogen content | +0.109 | 1,231 | 2.3e-4 [src: functional_dark_matter] |
| nitrogen source | ammonium nitrogen | +0.231 | 1,230 | 8.0e-16 [src: functional_dark_matter] |
| pH | pH | +0.157 | 4,366 | 7.4e-25 [src: functional_dark_matter] |
| anaerobic | dissolved oxygen | -0.298 | 272 | 1.5e-6 [src: functional_dark_matter] |

Beyond these, 76 of 105 total Spearman tests reached FDR < 0.05 (72.4%). The report attributes this high rate likely to confounding. The carrier genera Pseudomonas, Klebsiella and Bacteroides are abundant and ubiquitous, so they correlate with many abiotic variables regardless of condition class. The report treats the 4/4 pre-registered rate as the more meaningful metric because it tests specific directional hypotheses. The report also describes the NMDC correlations as community-level corroboration across 6,365 metagenomic samples. [src: functional_dark_matter]

## Trait–condition predictions

All 7 pre-registered trait-condition predictions were confirmed at FDR < 10⁻²¹. [src: functional_dark_matter] The reported correlations were:
- Nitrogen-source carriers with nitrogen_fixation: ρ=0.60. [src: functional_dark_matter]
- Nitrogen-source carriers with nitrate_denitrification: ρ=0.52. [src: functional_dark_matter]
- Carbon-source carriers with aerobic_chemoheterotrophy: ρ=0.73. [src: functional_dark_matter]
- Carbon-source carriers with fermentation: ρ=0.59. [src: functional_dark_matter]
- Anaerobic carriers with fermentation: ρ=0.59. [src: functional_dark_matter]
- Anaerobic carriers with iron_respiration: ρ=0.45. [src: functional_dark_matter]

An additional 441/449 exploratory tests reached FDR < 0.05. [src: functional_dark_matter]

**Limit:** the report says these correlations likely reflect compositional coupling, not independent gene-phenotype validation. Genera abundant in a sample contribute to both the carrier abundance and the community trait score. They demonstrate ecological co-occurrence rather than causal gene-phenotype links. The report states that compositional coupling inflates the NMDC signal. It still argues that directional concordance across independent datasets supports the inference that lab fitness phenotypes reflect real ecological function. [src: functional_dark_matter]

### Partial null approximations

NB10 offers partial null approximations. A sign test gives p = 0.0078 for 7/7 trait directions and p = 0.0625 for 4/4 abiotic directions. Fisher's combined probability across all 11 pre-registered tests gives p ≈ 0. The inflation factor for exploratory tests is ~20× (441/449 significant vs. 22.5 expected), which quantifies the coupling. A full permutation test that shuffles sample labels remains future work. It needs Spark access to raw per-sample matrices. [src: functional_dark_matter]

## Other projects using the same approach

### PHB granule ecology

The phb_granule_ecology report scored polyhydroxybutyrate (PHB) capacity in NMDC samples. It mapped 3,014/3,492 (86.3%) NMDC taxon columns to GTDB genera with known PHB status. Tier 1 used a gtdb_metadata NCBI taxid-to-GTDB-genus bridge for 2,336 columns, and tier 2 used direct genus matching through taxonomy_dim for 678 more. Scores for 6,365 samples were abundance-weighted sums of genus-level phaC prevalence, with a median 87.2% of abundance matched to pangenome genera. [src: phb_granule_ecology]

Inferred PHB capacity correlates negatively with sample depth (rho = -0.12, p = 1.1e-21). It correlates positively with temperature (rho = 0.09, p = 1.9e-12). The report calls these effects statistically significant but small (|rho| < 0.12). [src: phb_granule_ecology] Other reported Spearman correlations were:

| Variable | rho | p |
|---|---|---|
| Depth | -0.119 | 1.14 x 10^-21 [src: phb_granule_ecology] |
| Temperature | +0.088 | 1.86 x 10^-12 [src: phb_granule_ecology] |
| Maximum depth | +0.076 | 1.15 x 10^-9 [src: phb_granule_ecology] |
| Minimum depth | -0.055 | 1.05 x 10^-5 [src: phb_granule_ecology] |
| pH | +0.049 | 7.95 x 10^-5 [src: phb_granule_ecology] |
| Ammonium nitrogen | +0.044 | 4.49 x 10^-4 [src: phb_granule_ecology] |

The report reads the depth result as consistent with the feast/famine hypothesis, because surface environments have greater temporal variability in carbon inputs. It reads the temperature result as consistent with higher metabolic turnover in warmer environments. It says the modest effects likely reflect point-in-time snapshots rather than measures of temporal variability. NMDC abiotic values are point-in-time, which limits direct tests of the feast/famine hypothesis. [src: phb_granule_ecology]

A genus-level cross-validation matched 693 genera between pangenomes and NMDC metagenomes. PHB-high genera (>=50% phaC prevalence) had higher NMDC abundance than PHB-low genera (Mann-Whitney p = 8.41 x 10^-22). Top PHB-high genera by NMDC abundance were Mycobacterium, Pseudomonas, Cupriavidus, Burkholderia and Methylobacterium, which the report describes as well-characterized PHB producers. [src: phb_granule_ecology]

Two caveats limit this work. NMDC studies are biased toward terrestrial/soil environments and underrepresent the full environmental gradient. The pangenome includes both complete genomes and MAGs (metagenome assembled genomes), which may have variable gene detection rates. [src: phb_granule_ecology]

### Prophage burden

The prophage_ecology report applied taxonomy-based inference of prophage burden to 6,365 NMDC samples, with 87.2% median matching coverage. It found 57 significant module-abiotic correlations (FDR < 0.05). It judged hypothesis H1d supported, with pH and temperature the strongest predictors. Cross-validation with pangenome results confirmed concordance for modules B, C and G. Two caveats apply. The approach assumes genus-level conservation of prophage content, which may fail for recently acquired or lost prophages. It was validated for the PHB granule ecology project but not independently for prophage genes. [src: prophage_ecology]

### Metal diversity

The microbeatlas_metal_ecology report computed a community-weighted mean (CWM) metal-type diversity. For PRJNA1084851 this was the abundance-weighted mean of genus-level mean_n_metal_types across OTUs with AMR data, covering 16.8% of reads per sample on average. CWM rose with time point (Spearman ρ = +0.383, n = 133, p < 0.0001). Within well FW216 it rose with time point (ρ = +0.576, n = 40, p = 0.0001). The report reads this as within-study support for the core phylogenetic generalized least squares (PGLS) finding. CWM was also higher in plume wells FW215/FW216 (Kruskal-Wallis p = 0.0001). [src: microbeatlas_metal_ecology]

### Missing abiotic data

The nmdc_community_metabolic_ecology report could not control for environment. Abiotic features were all NaN in its 174-sample matrix, so partial correlations were impossible, and these variables could confound H1 and H2. The report proposes adding pH, temperature and total organic carbon in a partial correlation or mixed-effects model once abiotic data are populated. [src: nmdc_community_metabolic_ecology]

### Plant isolates

The plant_microbiome_ecotypes report attributes low MGnify classification concordance to isolation metadata versus metagenomic detection rather than classification error. It says the low concordance still limits the strength of cross-validation conclusions. [src: plant_microbiome_ecotypes]

## Limits of the inference

The enigma_sso_asv_ecology report notes that functional inference relies on literature-based trait assignments, not direct genomic evidence. Its phylum/class-level trait scores are consensus estimates, not empirical measurements for the sampled populations. It recommends checking sensitivity to the genus-annotation coverage gap by comparing with class-level traits, which have 78% coverage and show consistent redox patterns. It proposes shotgun metagenomics at the same spatial resolution to confirm taxonomy-based inferences. That would also capture the 56% of reads without genus-level classification. [src: enigma_sso_asv_ecology] Likewise, genotype_to_phenotype_enigma reports that growth prediction (AUC 0.78 for amino acids) works through combinations of prevalence-variable KOs acting as genus-level proxies, not individually causal genes. [src: genotype_to_phenotype_enigma] The lab_field_ecology report proposes using metagenomic data, if available in ENIGMA CORAL genome/assembly tables, instead of 16S amplicons to match Fitness Browser organisms at species or strain level. [src: lab_field_ecology]

## Open Directions

- Run the full NMDC permutation test that shuffles sample labels, using Spark access to raw per-sample matrices. This would replace the partial null approximations with a proper null for the coupling inflation.
- Populate NMDC abiotic data for the metabolomics-overlap samples. Then rerun H1 with partial correlation or mixed-effects models on pH, temperature and total organic carbon.
- Test the taxonomy-based inference independently for prophage genes, for example by comparing inferred burden with directly measured prophage content in samples that have assemblies.
- Repeat the PHB and prophage correlations on a subset of NMDC samples balanced across environment types, to check the terrestrial/soil bias.
- Compare genus-level SSO patterns with the 78%-coverage class-level traits, to test sensitivity to the genus-annotation coverage gap.
- Run shotgun metagenomics at the same spatial resolution in the SSO study, to test taxonomy-based inferences and capture reads lacking genus-level classification.
- Use metagenomic data, if present in ENIGMA CORAL genome/assembly tables, to match Fitness Browser organisms at species or strain level.
