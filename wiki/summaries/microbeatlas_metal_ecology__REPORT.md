---
type: "Summary"
description: "Summary of the project Metal Resistance Ecology — Phylogenetic Conservation vs. Environmental Selection."
doc_type: "short"
full_text: "sources/microbeatlas_metal_ecology__REPORT.md"
---
# Metal Resistance Ecology — Phylogenetic Conservation vs. Environmental Selection

This report asks whether the number of metal types a bacterial genus can resist predicts how broad its ecological niche is, beyond what shared ancestry explains. Its main answer is yes for bacteria. Metal type diversity is the only metal AMR predictor that survives Bonferroni correction in the simple PGLS (phylogenetic generalized least squares) models, with β = +0.021, p = 1.5×10⁻⁴ and n = 606 genera. The result survives Bonferroni and Benjamini-Hochberg FDR correction across the 47 tests the report tabulates. The evidence is observational and exploratory in part, and the report states that the direction of the association cannot be established. [src: microbeatlas_metal_ecology]

## Key Findings

### Niche breadth is phylogenetically conserved; metal diversity adds to it
Niche breadth is strongly conserved across 1,264 bacterial genera (Pagel's λ = 0.787). Metal AMR traits carry weaker signal, with bacterial AMR cluster count at λ = 0.260. The report reads this ordering as mixed vertical inheritance and horizontal transfer, which is an interpretation. Nitrification has near-maximal signal and serves as a contrast. Against this background, metal type diversity still predicts niche breadth after phylogenetic correction. Total gene cluster count and core fraction do not. The report reads this as breadth rather than depth of resistance being linked to versatility. The raw correlation is modest (r ≈ 0.21). [src: microbeatlas_metal_ecology] See [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]] and [[concepts/phylogenetic-signal-of-gene-content-and-traits]].

### The bacterial effect survives most confounder checks, but not every one
Adjusting for genome count, rarefying to one species per genus, and controlling for genome size and species richness together all leave the effect in place. The three-covariate model gives β = +0.0218, BH-FDR q = 0.003, n = 527. Excluding any one of 13 environment categories leaves p < 0.05. But excluding aquatic gives q = 0.061, which fails BH-FDR. Other checks also lose significance. All seven leave-one-metal-out models drop to p > 0.10 with positive β preserved. The strict prevalence threshold gives p = 0.092, which the report attributes mainly to a 37% drop in sample size. The report cannot separate a distributed signal from a near-threshold result losing power. The abundance filter leaves conservation of niche breadth intact. [src: microbeatlas_metal_ecology] Overall the effect is robust to adjustment for sampling and genome size and weaker under data-reducing exclusions. See [[concepts/robustness-and-replication-of-niche-breadth-associations]] and [[concepts/single-metal-dominance-versus-distributed-metal-type-diversity-effects]].

### Groundwater and time-series data are consistent with the finding
In 1,624 groundwater samples, broader metal repertoires go with modestly higher prevalence. Groundwater-specific enrichment shows no detectable signal. In the ENIGMA ORFRC carbon-amendment time series (PRJNA1084851), community weighted mean metal-type diversity is higher in plume wells (Kruskal-Wallis p = 0.0001) and rises with time after amendment (Spearman ρ = +0.383). The report reads this as within-study support. [src: microbeatlas_metal_ecology] See [[concepts/field-validation-of-metal-diversity-genera-in-contaminated-groundwater]].

### Archaea are uninformative
The archaeal PGLS (48 genera) is positive but non-significant (β = +0.0145, p = 0.467), with 11% power. The report says it is not evidence against an association. [src: microbeatlas_metal_ecology]

### Causal interpretation
The PGLS coefficient is a partial correlation, not a causal estimate. The report's biological explanations, metabolic versatility and metal tolerance as a proxy for general environmental tolerance, are hypotheses. It also designs microcosm experiments, with eight shortlisted OTUs, to test the finding. [src: microbeatlas_metal_ecology]

## Metal type diversity as a predictor of bacterial niche breadth

Across bacterial genera, the number of distinct metal types a genus can resist is associated with broader ecological niche breadth, beyond what shared ancestry predicts. In phylogenetic generalized least squares (PGLS) models, metal type diversity is the only metal antimicrobial resistance (AMR) predictor that survives Bonferroni correction. Total AMR gene cluster count and core fraction do not. The evidence is a statistical association from joined pangenome and atlas data, not a demonstration of cause. The report's explanations are hypotheses. [src: microbeatlas_metal_ecology]

### Question and data

The report says it presents the first analysis linking genus-level metal type diversity, from AMRFinderPlus pangenome annotations across 6,789 GTDB species, to global niche breadth from a 464,000-sample 16S amplicon atlas (MicrobeAtlas). It partitions phylogenetic signal with Pagel's λ and PGLS. Elsewhere the report describes the atlas as 98,919 OTUs (operational taxonomic units) × 463,972 samples. The report thus gives the sample count as 464,000 in one place and 463,972 in another. The niche-breadth analysis covers 1,264 genera with ≥ 3 OTUs. The PGLS subset is 606 bacterial genera with ≥ 3 OTUs, present in the GTDB r214 genus tree, and with metal AMR data from `kbase_ke_pangenome`. Predictors were z-scored, and the Bonferroni threshold was p < 0.0083 for 6 simple models. PGLS was fitted jointly with λ by maximum likelihood (`ape::gls + nlme::corPagel`), with data sorted to tree tip order. A unit test on synthetic data (λ = 0.8, β = 0.05, scrambled rows) passes. Sorted PGLS recovers λ and β within tolerance, and unsorted PGLS fails. [src: microbeatlas_metal_ecology]

### Simple PGLS models

Only one of six simple models passes Bonferroni: Levins' B_std against metal types. The report reads this as metal type diversity associating with niche breadth beyond phylogeny. The raw ordinary least squares (OLS) correlation between mean metal type diversity and Levins' B_std is modest (r ≈ 0.21). The report attributes this to baseline phylogenetic structure in both variables. The PGLS β of +0.021 per SD (standard deviation) increase is the additional covariation after removing shared ancestry estimated by the λ-transformed variance-covariance matrix. [src: microbeatlas_metal_ecology]

| Response | Predictor | λ_PGLS | β | SE | p | ΔAIC | Bonferroni |
|---|---|---|---|---|---|---|---|
| Levins' B_std | Metal types | 0.708 | +0.021 | 0.0056 | 1.5×10⁻⁴ | −12.4 | yes [src: microbeatlas_metal_ecology] |
| Levins' B_std | AMR clusters | 0.700 | +0.010 | 0.0056 | 0.090 | −0.9 | no [src: microbeatlas_metal_ecology] |
| Levins' B_std | Core fraction | 0.701 | +0.003 | 0.0054 | 0.523 | +1.6 | no [src: microbeatlas_metal_ecology] |
| # environments | Core fraction | 0.839 | +0.142 | 0.069 | 0.038 | −2.3 | no [src: microbeatlas_metal_ecology] |
| # environments | AMR clusters | 0.847 | −0.071 | 0.067 | 0.290 | +0.9 | no [src: microbeatlas_metal_ecology] |
| # environments | Metal types | 0.848 | −0.007 | 0.071 | 0.923 | +2.0 | no [src: microbeatlas_metal_ecology] |

For the number-of-environments response, the metal types model is not statistically significant (β = −0.007, p = 0.923). The Bonferroni-significant result is for Levins' B_std only. [src: microbeatlas_metal_ecology]

### Multi-predictor model

Metal types stay significant (β = +0.023, SE = 0.0067, p = 5.5×10⁻⁴). AMR clusters (β = −0.002, SE = 0.0065, p = 0.789) and core fraction (β = +0.006, SE = 0.0054, p = 0.288) are not significant. The report concludes that breadth of the repertoire, not depth (many genes for few metals), is associated with ecological versatility. It states that genera with many AMR genes for one metal type are not generalists, but genera spanning several metal resistance families are. It concludes that genera with diverse metal resistance repertoires are, on average, broader ecological generalists in the global microbiome. [src: microbeatlas_metal_ecology]

### Proposed interpretations (hypotheses)

The report calls the positive association (β = +0.021 B_std units per SD increase in metal type diversity, Bonferroni-corrected) consistent with a metabolic versatility hypothesis. Under it, genera with diverse tolerance repertoires, for example Hg detoxification, As efflux and Cu oxidation, have broader ranges. It also suggests that broad metal tolerance may proxy overall environmental tolerance. Its reason is that multi-metal-stress environments are also chemically complex in redox gradients, salinity and organic carbon. It cites Qi et al. (2022) as independently finding that multiple heavy metal contamination favours generalists as soil network keystones. It says the result parallels other stress domains where breadth, not depth, of response predicts range. It says earlier site-specific studies could not tell whether total gene burden, core resistance or metal type breadth was the relevant variable. It says total gene burden and core fraction lack the niche-breadth effect that metal diversity shows. [src: microbeatlas_metal_ecology]

The report also asserts that the horizontally transferred (HGT, horizontal gene transfer)-labile diversity component is what covaries with ecological range. It frames Pagel's λ partitioning (λ = 0.26–0.44 for AMR metrics versus 0.79–0.91 for niche breadth) as a way to separate vertically inherited repertoires from HGT-driven accessory acquisition. It claims novelty for the phylogenetic partitioning of core versus type diversity and for the global pangenome × atlas × PGLS integration. [src: microbeatlas_metal_ecology]

### Next steps the report proposes

The report proposes estimating genus-level pangenome openness, the proportion of genes in the accessory genome. It would be used alongside metal type diversity to predict niche breadth. It hypothesizes that a broader accessory genome may drive both traits. [src: microbeatlas_metal_ecology] For related work, see [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].

## Phylogenetic signal of niche breadth and metal resistance traits

Niche breadth and habitat range are strongly phylogenetically conserved in bacteria, while metal antimicrobial resistance (AMR) traits show intermediate signal, and nitrification is a near-maximal positive control. The results are Pagel's λ estimates with likelihood ratio test (LRT) p-values for each trait and domain. Archaeal estimates rest on fewer genera. [src: microbeatlas_metal_ecology]

### Pagel's λ by trait and domain

The report defines λ = 0 as no phylogenetic signal (environmentally structured) and λ = 1 as Brownian motion evolution (fully phylogenetically structured). It computed λ with phytools::phylosig(method='lambda', test=TRUE) against GTDB r214 genus-representative trees. [src: microbeatlas_metal_ecology]

| Domain | Trait | Genera | λ | p (LRT) |
|---|---|---|---|---|
| Bacteria | Levins' B_std | 1,264 | 0.787 | 7.9×10⁻¹⁰² [src: microbeatlas_metal_ecology] |
| Archaea | Levins' B_std | 132 | 0.197 | 1.1×10⁻⁵ [src: microbeatlas_metal_ecology] |
| Bacteria | number of environments | 1,264 | 0.909 | 1.4×10⁻¹⁵⁷ [src: microbeatlas_metal_ecology] |
| Archaea | number of environments | 132 | 0.898 | 4.6×10⁻¹⁴ [src: microbeatlas_metal_ecology] |
| Bacteria | nitrification | 2,286 | 0.939 | 2.5×10⁻¹⁰² [src: microbeatlas_metal_ecology] |
| Archaea | nitrification | 132 | 1.000 | 2.5×10⁻⁵¹ [src: microbeatlas_metal_ecology] |
| Bacteria | AMR cluster count | 606 | 0.260 | 6.1×10⁻²⁸ [src: microbeatlas_metal_ecology] |
| Bacteria | core AMR fraction | 606 | 0.441 | 1.8×10⁻⁸ [src: microbeatlas_metal_ecology] |
| Bacteria | metal type diversity | 606 | 0.335 | 1.1×10⁻²³ [src: microbeatlas_metal_ecology] |
| Archaea | AMR cluster count | 48 | ≈0 | 1.0 [src: microbeatlas_metal_ecology] |

In bacteria, niche breadth and habitat range are more conserved than metal AMR traits (λ_niche ≈ 0.79–0.91 vs λ_AMR ≈ 0.26–0.44). The report reads this gradient as lineage-constrained ecological range and more labile metal AMR, likely because AMR genes sit on mobile genetic elements (MGE) exchanged among distant taxa. It cites Hemme et al. (2016) for recombinational hotspots of metal resistance gene acquisition in contaminated groundwater. It cites Gillieatt & Coleman (2024) for a review of AMR gene transfer by MGEs under metal co-selection. [src: microbeatlas_metal_ecology]

Within the AMR traits, the order is core fraction λ > type diversity λ > cluster count λ. The report interprets this as mainly vertical inheritance of constitutive (core) resistance, with horizontal transfer and local metal exposure shaping accessory accumulation and type expansion. The archaeal AMR cluster-count result is a null: λ ≈ 0 with p = 1.0 across 48 genera. [src: microbeatlas_metal_ecology]

### Nitrification as a positive control

Nitrification has near-maximal signal (λ = 0.939 in bacteria, λ = 1.000 in archaea). The report reads this as ancient, vertically inherited metabolic entrenchment. It treats nitrification (λ = 0.94–1.00 in both domains) as a metabolic positive control that contrasts sharply with the intermediate metal AMR signal. It describes ammonia- and nitrite-oxidation genes as deep, vertically inherited innovations defining major lineages, including Nitrospirota and Thaumarchaeota. [src: microbeatlas_metal_ecology]

### Archaeal niche breadth

Archaeal niche breadth shows significant signal for both B_std (λ = 0.197, p = 1.1×10⁻⁵) and number of environments (λ = 0.898, p = 4.6×10⁻¹⁴). Archaeal B_std λ is notably lower than bacterial B_std λ (0.787). The report considers this consistent with the phylogenetically sparse and ecologically distinct archaeal genera captured by short-read 16S amplicon surveys. It cites Jiao et al. (2021), who found phylogenetic niche conservatism in soil archaea, particularly for moisture niche, as support that the signal is real rather than artefactual. [src: microbeatlas_metal_ecology]

### Standalone λ versus PGLS λ

Standalone bacterial B_std λ is 0.787 (NB04), while the λ estimated within phylogenetic generalized least squares (PGLS) is 0.708 (NB05). The difference is Δλ = 0.079, which the report calls expected and informative. [src: microbeatlas_metal_ecology] See [[entities/phylogenetic-generalized-least-squares]].

- Standalone λ estimates signal in B_std without a predictor, as the share of total variance explained by Brownian-motion phylogenetic covariance. [src: microbeatlas_metal_ecology]
- PGLS λ estimates the residual signal after removing variance explained by the predictor, metal type diversity. [src: microbeatlas_metal_ecology]

The report explains the lower PGLS λ by the predictor's own signal (λ_metal_types = 0.335). Including it as a covariate removes some phylogenetically structured variance. It reads the drop from 0.787 to 0.708 (a 10% reduction) as metal type diversity accounting for approximately 10% of B_std's phylogenetic covariance. It says this fits metal resistance breadth being one of several phylogenetically structured predictors of niche breadth, not the sole driver. [src: microbeatlas_metal_ecology]

The report treats the residual λ = 0.708 (p ≪ 0.001) as strong residual signal beyond explained variance, supporting the PGLS architecture. It finds no evidence of model misspecification from the difference. It also reads the significant metal-type PGLS β, despite controlling for the intermediate signal in metal types, as showing that HGT-driven metal type expansion covaries with niche breadth beyond phylogenetic relatedness. [src: microbeatlas_metal_ecology]

### Literature context

The report judges each of the following consistent with its results:

- Bacterial niche breadth λ = 0.787 matches Malfertheiner et al. (2026), who reported community conservatism widespread across phyla. [src: microbeatlas_metal_ecology]
- Conserved soil prokaryote niche breadth matches Hernandez et al. (2023), who reported conserved multidimensional specialization. [src: microbeatlas_metal_ecology]
- Metal type diversity associated with broader niches in PGLS matches Qi et al. (2022), who found that heavy metal contamination favors generalists. The report calls this orthogonal evidence. [src: microbeatlas_metal_ecology]
- Intermediate metal AMR λ (0.26–0.44) matches Hemme et al. (2016) on lateral-gene-transfer hotspots for metal resistance in contaminated communities. [src: microbeatlas_metal_ecology]
- Core fraction λ above total cluster count λ matches Gillieatt & Coleman (2024), who described different MGE associations for core and accessory metal AMR. [src: microbeatlas_metal_ecology]
- The significant metal-diversity PGLS β matches Ma et al. (2025), who reported broader metal tolerance repertoires in coastal-sediment generalists. [src: microbeatlas_metal_ecology]

See also [[concepts/phylogenetic-signal-of-gene-content-and-traits]] and [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].

## Causal direction and interpretation of the metal–niche association

The report's data cannot show which way the metal–niche association runs. Its PGLS (phylogenetic generalized least squares) coefficient is a partial correlation after phylogenetic correction, not a causal estimate. The cross-sectional design compares genera at a single snapshot in evolutionary time, using observational global survey data, so the direction of the association cannot be established. The report lists three causal scenarios, none of which it can distinguish. [src: microbeatlas_metal_ecology] Its genome-size control narrows the options a little. See [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]] for the association itself.

### Three candidate scenarios

The report proposes three scenarios.

1. Metal tolerance enables habitat expansion. Taxa with diverse metal resistance can colonise chemically diverse environments, such as polymetallic soils and estuarine sediments. These environments are also broad in other dimensions, which increases ecological range. [src: microbeatlas_metal_ecology]
2. Ecological generalism enables gene acquisition. Broad-niche genera meet more environments, more horizontal gene transfer (HGT) donors and higher average metal concentrations. This drives preferential acquisition of diverse metal AMR genes. [src: microbeatlas_metal_ecology]
3. A shared driver, such as genome size, metabolic versatility or biofilm capacity, independently promotes both broad niches and diverse metal tolerance repertoires. [src: microbeatlas_metal_ecology]

### What the genome-size control does and does not rule out

Total AMR cluster count is non-significant, while metal type diversity is significant. The report reads this as slightly favouring scenario 1 or 3 over a simple genome-size-only model. A sole genome-size driver would predict a significant cluster count, because cluster count scales more directly with genome size. In the report's R5 PGLS analysis, metal type diversity stayed independently significant after genome-size adjustment (β = +0.022, p = 3.6×10⁻⁴). The report takes this to rule out genome size as the primary confounder. It still states that the association remains correlational. Its direction cannot be established without time-series data or a natural experiment. The peer-review index records that causal phrasing was removed from Key Findings and Interpretation. [src: microbeatlas_metal_ecology] For genome size as a confounder more broadly, see [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

### Proposed ways to separate the scenarios

The report names time-series genomic data that track metal resistance evolution alongside range shifts. It also names longitudinal metal-enrichment experiments in defined microbial communities. [src: microbeatlas_metal_ecology] It proposes three further analyses:

- Site-level validation: test whether MicrobeAtlas genera with high metal type diversity are enriched in mining-impacted, biosolid-amended and estuarine samples, compared with clean references. The report says this would directly validate the environmental co-selection hypothesis. [src: microbeatlas_metal_ecology]
- Multi-metal co-resistance clustering: group metal types by genetic co-occurrence, such as Cu-Zn versus Hg-As. Then test whether specific combinations predict niche breadth better than the raw count. [src: microbeatlas_metal_ecology]
- Reverse-direction models: apply MCMCglmm with a Poisson or negative binomial family. These models test whether niche breadth predicts metal type count, with phylogenetic structure accounted for. [src: microbeatlas_metal_ecology]

## Groundwater enrichment of metal-diverse genera (ENIGMA Track A)

Track A asked whether genera with broader metal-type resistance repertoires are also more prevalent in groundwater. The result is a modest positive association with groundwater prevalence and a null for groundwater-specific fold enrichment. The evidence is an observational, field-based cross-validation drawn from one dataset, `arkinlab_microbeatlas`. [src: microbeatlas_metal_ecology] See also [[concepts/field-validation-of-metal-diversity-genera-in-contaminated-groundwater]].

### Rationale and data

The report treats this as an independent observational validation of its core phylogenetic generalized least squares (PGLS) finding. It uses 1,624 groundwater samples (Env_Level_2 = "groundwater") already in the KBase Data Lakehouse collection `arkinlab_microbeatlas`. The prediction was that generalist genera with broader metal-type repertoires should be more prevalent across chemically challenging, often metal-impacted groundwater. [src: microbeatlas_metal_ecology]

OTU × sample counts were queried through the Lakehouse REST API. The query joined `otu_counts_long` and `sample_metadata`. The analysis subset is 767 genera with at least one OTU detected in groundwater and non-null mean_n_metal_types in `genus_trait_table.csv`. Genus-level groundwater prevalence is the mean fraction of the 1,624 samples in which at least one OTU from the genus was detected with count > 0. Fold enrichment is groundwater prevalence % divided by non-groundwater prevalence % across 462,348 samples. Quartile thresholds among genera with AMR data are Q1 ≤ 1.0 and Q4 ≥ 1.5 metal types. [src: microbeatlas_metal_ecology]

### Prevalence association, but no enrichment signal

Metal-type count correlates with groundwater prevalence but not with fold enrichment. The report's own summary is that Track A confirms the prevalence association but not groundwater-specific enrichment. [src: microbeatlas_metal_ecology]

| Test | Outcome | Result |
|---|---|---|
| Spearman, metal types vs. groundwater prevalence (767 genera) | ρ = +0.112 | p = 0.0019 [src: microbeatlas_metal_ecology] |
| Spearman, metal types vs. fold enrichment (767 genera) | ρ = +0.042 | p = 0.242 [src: microbeatlas_metal_ecology] |
| Mann-Whitney, Q4 vs. Q1 (213 vs 429 genera), prevalence | significant | p = 0.007 [src: microbeatlas_metal_ecology] |
| Mann-Whitney, Q4 vs. Q1 (213 vs 429 genera), fold enrichment | not significant | p = 0.181 [src: microbeatlas_metal_ecology] |

Median groundwater prevalence is 0.81% for top-Q4 genera and 0.62% for bottom-Q1 genera. That is a ratio of 1.31×, with one-sided greater Mann-Whitney p = 0.007. The report words this as top-quartile genera being 31% more prevalent in groundwater. It calls the effect modest and consistent with the global PGLS β being a partial correlation after removing phylogenetic structure. [src: microbeatlas_metal_ecology]

### Candidate genera

The ENIGMA candidate table gives each genus's groundwater prevalence, fold enrichment versus non-groundwater, and mean metal types, as listed below. [src: microbeatlas_metal_ecology]

| Genus | Groundwater prevalence (%) | Fold enrichment | Metal types |
|---|---|---|---|
| Azospira | 5.21 [src: microbeatlas_metal_ecology] | 2.3× [src: microbeatlas_metal_ecology] | 3.0 [src: microbeatlas_metal_ecology] |
| Enterobacter | 4.80 [src: microbeatlas_metal_ecology] | 1.1× [src: microbeatlas_metal_ecology] | 3.1 [src: microbeatlas_metal_ecology] |
| Citrobacter | 0.89 [src: microbeatlas_metal_ecology] | 2.8× [src: microbeatlas_metal_ecology] | 3.7 [src: microbeatlas_metal_ecology] |
| Enterococcus | 0.71 [src: microbeatlas_metal_ecology] | 2.8× [src: microbeatlas_metal_ecology] | 3.3 [src: microbeatlas_metal_ecology] |
| Noviherbaspirillum | 1.01 [src: microbeatlas_metal_ecology] | 1.4× [src: microbeatlas_metal_ecology] | 3.0 [src: microbeatlas_metal_ecology] |
| Franconibacter | 0.39 [src: microbeatlas_metal_ecology] | 1.6× [src: microbeatlas_metal_ecology] | 3.5 [src: microbeatlas_metal_ecology] |
| Pseudomonas | not in top-15 [src: microbeatlas_metal_ecology] | not given [src: microbeatlas_metal_ecology] | 2.1 [src: microbeatlas_metal_ecology] |

The report reads the 2.8× enrichment of Citrobacter and Enterococcus as consistent with its ENIGMA experimental predictions. It describes Azospira as a denitrifier detected in 5.2% of groundwater samples. Azospira has the highest prevalence among high-metal-diversity genera and an established role in groundwater nitrogen cycling. [src: microbeatlas_metal_ecology]

### Interpretation and limits

The report calls the lack of enrichment beyond the global baseline a meaningful null. It offers two possible explanations. The prevalence advantage may be a general breadth effect rather than groundwater specificity. Alternatively, the 1,624-sample subset may be underpowered for a specificity signal of the observed size. Track A is consistent with the PGLS finding but does not uniquely support a metal-contamination mechanism. The report still presents it as an independent, field-observation cross-validation using a different data source, consistent with diverse metal resistance being associated with greater ecological range in chemically challenging subsurface environments. [src: microbeatlas_metal_ecology]

The report states that ENIGMA field-validation Tracks A and B are complete and that a candidate OTU list and shortlist were produced. Its future-directions summary repeats the Track A result. [src: microbeatlas_metal_ecology]

## ORFRC time series under carbon amendment (ENIGMA Track B)

The report ran a full 16S amplicon pipeline on PRJNA1084851, the ENIGMA ORFRC carbon-amendment time series in Tennessee. CWM (community weighted mean) metal-type diversity was higher in plume wells and rose with time after amendment. The report reads this as within-study support for its phylogenetic generalized least squares (PGLS) finding. The evidence is correlational. CWM covers only a minority of reads, and the report has not tested robustness to that coverage. [src: microbeatlas_metal_ecology] See [[entities/enigma]] and [[concepts/field-validation-of-metal-diversity-genera-in-contaminated-groundwater]].

### Data and pipeline

The pipeline processed 133 of 133 samples and yielded 24,295 OTUs. PRJNA1084851 holds 133 MiSeq 16S amplicon runs, SRR28246018–SRR28246150, from a 2024 Water Research study of responses to carbon source amendment (doi:10.1016/j.watres.2024.121460). The pipeline used cutadapt 5.2 primer trimming, vsearch 2.30.6 paired-end merging and 97% OTU clustering, and SILVA 138 taxonomy. Eighty-one samples came from ENA FTP. Fifty-two came from NCBI fasterq-dump v3.4.1 because they were not yet mirrored to ENA. [src: microbeatlas_metal_ecology]

The final table had 133 samples × 24,295 OTUs, with median 56,908 reads/sample. Of these, 14,021 OTUs had genus-level taxonomy. 1,637 OTUs, representing 16.8% of reads, could be joined to genus metal diversity data. [src: microbeatlas_metal_ecology]

BioSample attributes describe two experiments: EVO09 (52 samples, Jan 2009) and EVO17 (81 samples, 2017–2018). They sampled 8 groundwater wells (FW202, FW215, FW216, GP01, GP03, MLSA3, MLSB3, MLSG4) at ENIGMA ORFRC in Oak Ridge, Tennessee. All samples were collected at 0.2 µm filtration. Replicate codes R0–R20 are successive time points before and after ethanol carbon amendment. [src: microbeatlas_metal_ecology]

CWM was the abundance-weighted mean of genus-level mean_n_metal_types across OTUs with AMR data, covering 16.8% of reads per sample on average. Sample CWM ranged from 1.01–1.83, with mean 1.28 ± 0.19. [src: microbeatlas_metal_ecology]

### Statistical results

CWM differed across wells, rose with time, and differed between experiments. Plume wells had the highest values. Together the results support higher metal-type diversity under contamination and after amendment. [src: microbeatlas_metal_ecology]

- Kruskal-Wallis across 8 wells: H = 29.10, n = 133, p = 0.0001. [src: microbeatlas_metal_ecology]
- Spearman CWM vs. time point, all wells: ρ = +0.383, n = 133, p < 0.0001. [src: microbeatlas_metal_ecology]
- Spearman CWM vs. time point within FW216: ρ = +0.576, n = 40, p = 0.0001. [src: microbeatlas_metal_ecology]
- Mann-Whitney EVO09 vs. EVO17: n = 52 vs 81, p = 0.0012. No U statistic is given. [src: microbeatlas_metal_ecology]

Median CWM by well, high to low, was FW215 1.37, FW216 1.36, GP01 1.23, GP03 1.22, MLSB3 1.14, MLSA3 1.09, FW202 1.08 and MLSG4 1.08. FW215 and FW216 are known to lie in the U/NO₃ contamination plume. The report reads their higher CWM as consistent with the hypothesis that metal-contaminated subsurface environments select genera with broader metal resistance repertoires. It suggests that carbon amendment progressively selects metal-diverse communities, possibly by creating reducing conditions that shift speciation of redox-active U, Fe and S. This mechanism is a suggestion, not a measured result. The report concludes that the temporal increase points to active ecological selection under geochemical stress. It states that Tracks A and B independently confirm the PGLS prediction in field data. [src: microbeatlas_metal_ecology] See [[entities/phylogenetic-generalized-least-squares]] and [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential]].

### Candidate genera

Sulfurimonas is a sulfur-oxidizing chemolithotroph and the dominant flagged genus, with 80 OTUs and 96.2% prevalence. Its relative abundance fell with time (Spearman ρ = −0.323, n = 133, p = 0.0002). The report proposes that amendment depletes its preferred electron acceptors, nitrate and oxygen. It presents Sulfurimonas as a counterexample: an environmental generalist driven by electron-acceptor availability rather than metal resistance, so not all dominant groundwater taxa are metal-diverse. [src: microbeatlas_metal_ecology]

Nitrospira (25 OTUs, 88.7% prevalence) was most abundant in plume well FW215. Candidatus Jorgensenbacteria (Patescibacteria/CPR; 122 OTUs, 99.2% prevalence) was ubiquitous. [[entities/citrobacter]] and Thermodesulfovibrio were not detected, either because they were below detection or because their genus names mismatched SILVA nomenclature. [src: microbeatlas_metal_ecology]

### Caveats

CWM excludes the remaining ~83% of reads, from genera without SILVA-to-GTDB AMR taxonomy matches. If uncovered genera were systematically more metal-sensitive, CWM would be biased upward. The report considers the between-sample variance and the correlation with plume status consistent with real biology. It has not formally tested robustness to coverage fraction variation. It recommends correlating per-sample CWM with covered-read fraction before using the metric further. [src: microbeatlas_metal_ecology] See [[concepts/robustness-of-exploratory-associations-to-coverage-fraction-and-site-covariate-specification]].

## Candidate OTUs and the microcosm validation framework

The report turns its core finding, that multi-metal resistance breadth predicts ecological generalism, into a concrete design for controlled microcosm experiments. It selects candidate OTUs from [[entities/microbeatlas]], shortlists eight for follow-up, and states falsifiable predictions and a feasibility plan. [src: microbeatlas_metal_ecology] The claims in this section describe this selection, these predictions and this plan.

### Candidate OTU selection

The report identifies 435 candidates for experimental tracking from 98,919 MicrobeAtlas OTUs. Of these, 215 OTUs sit in the top 10% by both standardised niche breadth (Levins' B_std ≥ 0.718) and mean metal-type diversity (n_metal_types ≥ 2.0). They represent the frontier of the niche breadth × metal diversity distribution. [src: microbeatlas_metal_ecology] See [[entities/levins-niche-breadth]].

The report also retains 220 nitrifier OTUs as positive controls. They come from Nitrosomonas, Nitrosopumilus, Nitrososphaera, Nitrospira, Nitrobacter, Nitrococcus, Nitrosospira and Nitrospina. The metal AMR–niche breadth link is not expected to apply to them, because nitrification is phylogenetically entrenched (λ = 0.94). [src: microbeatlas_metal_ecology]

Sample counts confirm that the candidate OTUs span 13 environment types globally. The full list is in `data/candidate_otu_list.csv`. [src: microbeatlas_metal_ecology]

### Top-priority shortlist

Eight OTUs were prioritised by a composite score (Levins' B_std × n_metal_types). Each represents a distinct metal-type signature. [src: microbeatlas_metal_ecology] The table gives each OTU's Levins' B, its metal-type count and the recommended stress.

| Priority | OTU | Genus | Levins' B | Metal types | Recommended stress |
|---|---|---|---|---|---|
| 1 | `97_56843` | Klebsiella | 0.947 | 3.5 | Ag or Te [src: microbeatlas_metal_ecology] |
| 2 | `97_51587` | Enterococcus | 0.948 | 3.3 | Cu or Cd [src: microbeatlas_metal_ecology] |
| 3 | `97_14443` | Citrobacter | 0.854 | 3.7 | As or Hg [src: microbeatlas_metal_ecology] |
| 4 | `97_3668` | Franconibacter | 0.785 | 3.5 | Ag or As [src: microbeatlas_metal_ecology] |
| 5 | `97_12431` | Noviherbaspirillum | 0.770 | 3.0 | As [src: microbeatlas_metal_ecology] |
| 6 | `97_66129` | Serratia | 0.923 | 2.4 | Hg [src: microbeatlas_metal_ecology] |
| 7 | `97_80244` | Aeromonas | 0.981 | 2.2 | As + Hg co-stress [src: microbeatlas_metal_ecology] |
| 8 | `97_39338` | Pseudomonas | 0.999 | 2.1 | Cu [src: microbeatlas_metal_ecology] |

Citrobacter tops metal-type diversity (3.7 types). It is linked to `silP/A, arsC/D, chrA, merA/P`; see [[entities/citrobacter]]. Enterococcus (Ag, As, Cd, Cu, Hg, Te) and Klebsiella (Ag, As, Hg, Te) are the broadest multi-metal resisters. [src: microbeatlas_metal_ecology]

Pseudomonas ranks eighth by composite score. It has the highest niche breadth of all candidate genera (B_std = 0.999) and carries a complete `copA/pco` Cu-resistance operon. [src: microbeatlas_metal_ecology] See [[entities/pseudomonas]].

### Testable hypotheses

Each of the 8 shortlisted OTUs has a specific, falsifiable prediction in `data/hypotheses_refined.md`. The consolidated document is `ENIGMA_PREDICTIONS.md`. The template hypothesis is that, under a given metal stress, an OTU carrying the relevant resistance determinants should increase in relative abundance by ≥2-fold versus metal-free controls after 7–14 days. The reasoning is that susceptible competitors are inhibited. [src: microbeatlas_metal_ecology]

The report also gives falsification criteria. If an OTU does not increase, the candidate explanations are that its resistance genes sit on accessory elements absent from the soil ecotype, or that the metal concentration exceeds the allele-specific MIC. [src: microbeatlas_metal_ecology]

### Experimental feasibility

The planned detection limit is ≥ 0.1% relative abundance, which is ≥ 10 reads at 10,000 reads/sample. OTUs initially at 1% abundance are quantified with CV ≈ 10%. For such OTUs, power to detect a 2-fold increase is >99% with 3 replicates at 10,000 reads. The binding constraint is multiple testing, not sensitivity. [src: microbeatlas_metal_ecology]

The recommended design has these parts:
- Sequence the [[entities/enigma]] inoculum before treatment, with 5 replicates at ≥ 50,000 reads/sample. This confirms which priority OTUs are detectable at ≥ 0.1%. [src: microbeatlas_metal_ecology]
- Restrict the experiment to the 3–5 confirmed OTUs. Apply FDR correction within that set only. [src: microbeatlas_metal_ecology]
- Use 4–6 metal-stress treatments × 5 replicates × 7- and 14-day time points. The primary endpoint is relative abundance fold-change versus the metal-free control. [src: microbeatlas_metal_ecology]

If OTU-level tracking fails, the backup options are genus-specific 16S qPCR (Pseudomonas, Citrobacter, Enterococcus) or a defined synthetic community of 8–12 priority taxa. [src: microbeatlas_metal_ecology]

### Literature context

The report cites three studies to support its design. Farkas et al. (2023, Geomicrobiology Journal) tracked communities by 16S rRNA amplicon sequencing in As(III) microcosms. They saw composition shifts detectable at community level within 7 days, consistent with the 7–14-day design. Kou et al. (2018, Frontiers in Microbiology) showed selective OTU-level enrichment under Pb/Zn/Cu in a field trial. The report reads this as support for the premise that metal-tolerant taxa reliably increase in relative abundance. Yuan et al. (2020, Current Microbiology) found that copper reduces OTU richness in freshwater microcosms. The report interprets this as reducing competition and amplifying the advantage of Cu-resistant taxa such as Pseudomonas OTU `97_39338`. [src: microbeatlas_metal_ecology]

### Supporting scripts

The framework is supported by make_candidate_otu_list.py, refine_metal_resistance.py, feasibility_assessment.py, package_enigma_predictions.py and interactive_dashboard.py. [src: microbeatlas_metal_ecology]

## Pangenome sampling depth and species-richness covariates

The report asked whether uneven genome sampling (how many species per genus have genomes in the antimicrobial resistance, AMR, database) explains the bacterial link between metal-type diversity and niche breadth. Three adjustments agree: the metal-type effect survives a linear genome-count covariate, a log genome-count covariate and rarefaction to one species per genus. The evidence comes from phylogenetic generalized least squares (PGLS) fits on bacterial genera. Sampling depth has a modest effect of its own, and the report says a fuller rarefaction curve is still needed. [src: microbeatlas_metal_ecology]

### Why coverage is a concern

Genome count per genus tracks inferred metal type diversity (Spearman r = 0.35, p = 2.6×10⁻¹⁹). Single-genome genera have detectably lower metal type counts than multi-genome genera (Mann-Whitney p = 5.1×10⁻¹⁰). [src: microbeatlas_metal_ecology] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]] for the wider confounder question.

### Linear genome-count covariate (R1)

The R1 analysis added z-scored n_species_with_amr as a fourth predictor. The report states that R1 used gls() with corPagel, the same phylogenetically corrected estimator as the main analysis, and not OLS (ordinary least squares). [src: microbeatlas_metal_ecology]

| Model | Term | β | SE | p |
|---|---|---|---|---|
| B_std ~ types + n_species | Metal types (z) | +0.0204 | 0.0057 | 3.4×10⁻⁴ [src: microbeatlas_metal_ecology] |
| B_std ~ types + n_species | n_species (z) | +0.0093 | 0.0051 | 0.068 [src: microbeatlas_metal_ecology] |
| B_std ~ all 3 + n_species | Metal types (z) | +0.0224 | 0.0067 | 8.3×10⁻⁴ [src: microbeatlas_metal_ecology] |
| B_std ~ all 3 + n_species | n_species (z) | +0.0092 | 0.0051 | 0.070 [src: microbeatlas_metal_ecology] |

The covariate is borderline (p ≈ 0.07). The report reads this as a modest but non-dominant sampling effect, and it concludes that genome count alone does not explain away the metal-type effect. The report states that the metal-type β remains significant after PGLS covariate adjustment. [src: microbeatlas_metal_ecology]

### Rarefaction to one species per genus (R2)

The report rarefied by sampling one species per genus at random from species_metal_amr.csv, over 200 PGLS iterations. Of 606 bacterial PGLS genera, 383 had more than one species in the AMR database. The other 223 were singletons, which rarefaction leaves unchanged. All 200 iterations completed. [src: microbeatlas_metal_ecology]

- Median β for metal types on B_std was +0.0147, with an interquartile range of +0.0126 to +0.0166. [src: microbeatlas_metal_ecology]
- Median p was 0.0054. [src: microbeatlas_metal_ecology]
- 89.5% of iterations had p < 0.05, and 57.5% were Bonferroni-significant at p < 0.0083. [src: microbeatlas_metal_ecology]
- Median λ was 0.704. [src: microbeatlas_metal_ecology]
- The effect direction was consistent across all 200 iterations. [src: microbeatlas_metal_ecology]

The median β is smaller than the full-data estimate (+0.0215). The report calls this expected when multi-species genera, which have higher inferred metal types, are reduced to one representative. It concludes the signal is not artefactual and that pangenome sampling depth does not explain the association. The explanation of the smaller β is the report's interpretation. The supplementary sensitivity table lists the same rarefied fit: β = +0.0147, n = 606 genera, SE ≈ 0.011, p = 0.005. [src: microbeatlas_metal_ecology]

### Log genome-count covariate (S4)

A possible limit of R1 was that a linear covariate could underpower the adjustment if the genome-count effect is log-linear. S4 therefore added z-scored log1p(n_species_with_amr) beside metal types in PGLS. [src: microbeatlas_metal_ecology]

- Metal types (z): β = +0.0195, SE = 0.0057, p = 6.4×10⁻⁴. [src: microbeatlas_metal_ecology] The supplementary table also gives a BH-FDR (Benjamini-Hochberg false discovery rate) q of 0.004, significant after adjustment, with n = 606 genera. [src: microbeatlas_metal_ecology]
- log(n_species) (z): β = +0.0127, SE = 0.0053, p = 0.016. [src: microbeatlas_metal_ecology]
- Without the covariate, metal types had p = 1.5×10⁻⁴. [src: microbeatlas_metal_ecology]

Log genome count is significant, whereas the linear covariate in R1 was borderline (p = 0.07). The report reads this as a log-linear relationship, with well-sampled genera slightly broader-niched, possibly because they include more ecologically diverse isolates. The metal-type β drops only from +0.021 to +0.020. The report treats this as a small confound with independent effects, and as independent signal beyond sequencing depth. Metal types also keep a ΔAIC of about −10 beyond a log(n_species)-only model. The report notes that partial R² decomposition would need a likelihood-ratio test. [src: microbeatlas_metal_ecology]

### Caveats and open work

- The report says a formal rarefaction curve over several species-per-genus thresholds would quantify the depth-of-coverage effect more precisely. [src: microbeatlas_metal_ecology]
- It proposes resampling genera to equal genome coverage (for example n = 1 or 2 species) and repeating PGLS. This needs a species-level AMR table stratified by genome count. [src: microbeatlas_metal_ecology]
- Under rarefaction, 57.5% of iterations pass the Bonferroni threshold, against 89.5% at nominal significance. [src: microbeatlas_metal_ecology]
- The R1 covariate is borderline. [src: microbeatlas_metal_ecology]

The analyses sit in scripts/pgls_robustness.R (R1 and R2) and scripts/pgls_sensitivity.R (S4). [src: microbeatlas_metal_ecology] Related pages: [[concepts/robustness-and-replication-of-niche-breadth-associations]], [[entities/phylogenetic-generalized-least-squares]].

## Genome size as a covariate of the metal type effect

Adding genome size as a covariate did not remove the metal-type effect on niche breadth in bacterial genera. The report ran this as Robustness Analysis R5, then added species richness in R6. In R5 the report concludes the effect is not a genome-size artefact. In R6 metal-type diversity stayed significant after simultaneous control for species richness and genome size. The evidence is a phylogenetic generalized least squares (PGLS) fit on 527 of 606 genera. [src: microbeatlas_metal_ecology]

### Genome size data and models

The report took genus-level mean genome size (bp) from `kbase_ke_pangenome.gtdb_metadata` through the KBase Data Lakehouse REST API. It used one representative species per genus and covered 527 of 606 PGLS genera. It z-scored log(genome_size) and added it as a covariate next to metal-type diversity. At query time 79 of 606 genera (13%) had no genome-size data, so n fell from 606 to 527. The report says direction and significance agree with the full-data models. [src: microbeatlas_metal_ecology]

### R5: metal types plus genome size

In the genome-size-adjusted PGLS, metal types had β = +0.0218, SE (standard error) = 0.0061, p = 3.6×10⁻⁴ and λ = 0.629. z-scored log(genome size) had β = +0.0263, SE = 0.0069 and p = 1.5×10⁻⁴. The genome-size-only baseline had β = +0.029, p = 2.7×10⁻⁵ and AIC = −630.3. Adding metal types gave AIC = −641.1, a ΔAIC of 10.8 in favour of including them. In the sensitivity table, the R5 metal-type effect (n = 527, p = 3.6×10⁻⁴) has a Benjamini-Hochberg FDR (BH-FDR) q of 0.003 and stays significant. [src: microbeatlas_metal_ecology]

The report draws three conclusions. Genome size is independently and positively associated with niche breadth. The metal-type β changed only marginally, from +0.022 with the covariate to +0.021 without it. The metal-type effect therefore keeps predictive power beyond total genomic complexity. [src: microbeatlas_metal_ecology]

### R6: metal types, species richness and genome size

The three-covariate model merged species counts per genus from GTDB r214 taxonomy with mean genome size. It fit B_std ~ metal_types_z + log_n_species_z + log_genome_size_z in 527 genera. The bacterial fit had λ = 0.628. [src: microbeatlas_metal_ecology]

| Term | β | SE | p |
|---|---|---|---|
| Metal types (z) | +0.0218 | 0.0061 | 3.5×10⁻⁴ (t = 3.60) [src: microbeatlas_metal_ecology] |
| log(n_species) (z) | +0.0052 | 0.0057 | 0.366 (t = 0.90) [src: microbeatlas_metal_ecology] |
| log(genome size) (z) | +0.0255 | 0.0069 | 2.6×10⁻⁴ (t = 3.68) [src: microbeatlas_metal_ecology] |

The metal-type effect stayed significant after both controls, with β = +0.022, p = 3.5×10⁻⁴ and q = 0.003 BH-FDR. The report concludes it is not an artefact of genome complexity or sequencing depth. [src: microbeatlas_metal_ecology]

Species richness is a null result here. log(n_species) lost significance (p = 0.37) once genome size entered the model. The report reads this as the earlier species-richness effect being partly mediated by genome size, since larger genera tend to have larger genomes. [src: microbeatlas_metal_ecology] That is the report's interpretation.

### Status in the report's limitations

The report marks the genome-size covariate limitation as addressed by R5. It repeats the R5 result in its future-directions and peer-review sections: metal types β = +0.022 (p = 3.6×10⁻⁴), independent of genome size, ΔAIC = 10.8. The three-covariate result file is data/pgls_3covariate_result.csv. [src: microbeatlas_metal_ecology] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]] and [[concepts/robustness-and-replication-of-niche-breadth-associations]].

## Leave-one-metal-out sensitivity of the metal type effect

Removing any one of the seven metals (Hg, As, Cu, Zn, Cd, Cr, Ni) from the genus-level metal-type count left a positive but nonsignificant PGLS (phylogenetic generalized least squares) association with niche breadth. The report reads this as a distributed effect, but it says the data cannot rule out a near-threshold original result that lost power. [src: microbeatlas_metal_ecology]

### Design and result

For each of the seven metals, the report recomputed the species-level number of metal types without that metal, aggregated the counts to genus and reran PGLS. The original model with all 7 metals gave β = +0.0215, SE (standard error) = 0.0056, p = 1.5×10⁻⁴. Every exclusion model had p > 0.10. All seven kept a positive β. [src: microbeatlas_metal_ecology]

Each exclusion model used n = 606 genera, and q below is the BH-FDR (Benjamini-Hochberg false discovery rate) value. [src: microbeatlas_metal_ecology]

| Excluded metal | β | SE | p | BH-FDR q | Claims |
|---|---|---|---|---|---|
| Hg | +0.0082 | 0.0069 | 0.233 | 0.313 | [src: microbeatlas_metal_ecology] |
| As | +0.0039 | 0.0061 | 0.518 | 0.572 | [src: microbeatlas_metal_ecology] |
| Cu | +0.0102 | 0.0065 | 0.115 | 0.187 | [src: microbeatlas_metal_ecology] |
| Zn | +0.0095 | 0.0064 | 0.140 | 0.212 | [src: microbeatlas_metal_ecology] |
| Cd | +0.0084 | 0.0064 | 0.186 | 0.258 | [src: microbeatlas_metal_ecology] |
| Cr | +0.0088 | 0.0064 | 0.173 | 0.255 | [src: microbeatlas_metal_ecology] |
| Ni | +0.0095 | 0.0064 | 0.140 | 0.212 | [src: microbeatlas_metal_ecology] |

None of the seven was significant after BH-FDR adjustment. [src: microbeatlas_metal_ecology]

### Interpretation and caveat

The report concludes that no single metal drives the result. It describes the effect as distributed across the metal-type diversity spectrum. It also argues that even if one metal category had elevated false-positive annotations, the result needs contributions from several metal types. So one category's spurious annotations would not explain it. [src: microbeatlas_metal_ecology]

Loss of significance is expected here. Each exclusion cuts the maximum possible diversity score from 7 to 6, which compresses predictor variance and costs power. [src: microbeatlas_metal_ecology]

The report names two readings of the lost significance. One is a truly distributed signal in which each metal type contributes independently. The other is an original result near the threshold that the compressed predictor range pushed below it. The consistently positive β supports the first reading. The report says the two cannot be definitively separated without a larger metal-type vocabulary. [src: microbeatlas_metal_ecology]

The analysis is in the report's script scripts/pgls_sensitivity.R. [src: microbeatlas_metal_ecology] See also [[concepts/single-metal-dominance-versus-distributed-metal-type-diversity-effects]].

## Leave-one-environment-out sensitivity and environment category heterogeneity

Excluding any one of the 13 MicrobeAtlas environment categories left the genus-level metal diversity–niche breadth association significant at nominal p < 0.05. Excluding aquatic gave the weakest model, and that model did not survive Benjamini-Hochberg false discovery rate (BH-FDR) adjustment. The report cannot test within-category heterogeneity, because MicrobeAtlas gives no finer environment classification. [src: microbeatlas_metal_ecology] See [[entities/microbeatlas]] and [[entities/phylogenetic-generalized-least-squares]].

### Leave-one-environment-out design and results

The analysis excluded each of 13 MicrobeAtlas categories in turn. It row-normalised prevalences over the remaining 12 environments, recomputed B_std with J=12, and reran phylogenetic generalized least squares (PGLS). All 13 models were significant at p < 0.05, so the association did not depend on any single category. The script was scripts/pgls_sensitivity.R. [src: microbeatlas_metal_ecology]

| Excluded | β | SE | p | λ | BH-FDR q |
|---|---|---|---|---|---|
| agricultural | +0.0107 | 0.0040 | 0.0073 | 0.883 | 0.016 [src: microbeatlas_metal_ecology] |
| aquatic | +0.0085 | 0.0039 | 0.031 | 0.880 | 0.061 [src: microbeatlas_metal_ecology] |
| desert | +0.0120 | 0.0042 | 0.0040 | 0.913 | 0.011 [src: microbeatlas_metal_ecology] |
| farm | +0.0115 | 0.0042 | 0.0061 | 0.873 | 0.015 [src: microbeatlas_metal_ecology] |
| field | +0.0118 | 0.0040 | 0.0030 | 0.868 | 0.010 [src: microbeatlas_metal_ecology] |
| flower | +0.0118 | 0.0044 | 0.0077 | 0.898 | 0.017 [src: microbeatlas_metal_ecology] |
| forest | +0.0142 | 0.0042 | 0.0007 | 0.874 | 0.004 [src: microbeatlas_metal_ecology] |
| leaf | +0.0130 | 0.0043 | 0.0025 | 0.893 | 0.010 [src: microbeatlas_metal_ecology] |
| paddy | +0.0123 | 0.0042 | 0.0036 | 0.898 | 0.010 [src: microbeatlas_metal_ecology] |
| peatland | +0.0131 | 0.0044 | 0.0027 | 0.890 | 0.010 [src: microbeatlas_metal_ecology] |
| plant | +0.0105 | 0.0039 | 0.0069 | 0.882 | 0.016 [src: microbeatlas_metal_ecology] |
| shrub | +0.0126 | 0.0043 | 0.0034 | 0.887 | 0.010 [src: microbeatlas_metal_ecology] |
| soil | +0.0113 | 0.0039 | 0.0035 | 0.889 | 0.010 [src: microbeatlas_metal_ecology] |

The supplementary table gives n = 606 genera for every exclusion. Every exclusion except aquatic is significant after BH-FDR adjustment. Aquatic was nominally significant at p=0.031 but had q=0.061. [src: microbeatlas_metal_ecology] This limits the headline robustness statement, which rests on nominal p-values.

The report states that excluding any environment other than aquatic gives p < 0.01. The three least-sampled environments were flower (898 OTUs, 0.9%), leaf (1,298 OTUs, 1.3%) and plant (2,647 OTUs, 2.7%). Excluding them gave β = +0.012, +0.013 and +0.010, all p < 0.008. [src: microbeatlas_metal_ecology]

The report attributes the higher λ in this analysis (0.87–0.91 versus 0.71 in the main analysis) to a change in the rescaled B_std. Dropping a category reduces the number of categories. That raises the relative weight of shared environments across genera and amplifies phylogenetic covariation. [src: microbeatlas_metal_ecology] This is the report's explanation.

### The aquatic category

Aquatic is the most heterogeneous and most over-represented category, with 40,353 OTUs (operational taxonomic units) and 40.8% of the dataset. Excluding it cut β from +0.021 to +0.0085 (−59%). The report reads this as aquatic OTUs contributing disproportionately to the association. It calls the over-representation a potential source of downward bias when aquatic is included. It also calls the aquatic-exclusion estimate a conservative lower bound on the true association. The report suggests this fits metal-contaminated coastal, estuarine and hydrothermal environments supplying many broad-niche metal-tolerant genera. [src: microbeatlas_metal_ecology]

### Environment category heterogeneity

MicrobeAtlas uses 13 broad categories that lump heterogeneous habitats. Aquatic combines marine, freshwater, estuarine, hydrothermal vent and pond environments. A taxon found in both a marine coastal and a freshwater lake sample counts as broad-niched. That could reflect closely related but ecologically distinct ecotypes rather than one generalist population. The report argues the result is not contingent on this heterogeneous category. [src: microbeatlas_metal_ecology]

The report cannot test sub-category heterogeneity, because MicrobeAtlas gives no finer environment classification. Splitting aquatic into marine, freshwater and saline parts needs sample metadata that the current KBase Data Lakehouse extraction lacks. The report rates the question of whether the categories are ecologically meaningful as partially addressed. Leave-one-out is done, and sub-category splitting needs new metadata. [src: microbeatlas_metal_ecology]

### Proposed next step

The report proposes rerunning the niche breadth computation with a finer environment taxonomy, for example splitting aquatic into marine, freshwater and estuarine. It would use MicrobeAtlas sample metadata to test whether category heterogeneity inflates B_std for certain genera. [src: microbeatlas_metal_ecology]

## Prevalence and abundance filtering of niche breadth estimates

Two sensitivity analyses asked whether rare or spurious OTU detections drive the bacterial niche-breadth results. The abundance filter left Pagel's λ essentially unchanged, so phylogenetic conservation of niche breadth is not an artefact of rare detections. The strict prevalence filter kept the positive metal-types effect but lost significance, which the report attributes mainly to lost sample size. [src: microbeatlas_metal_ecology] Both are single-dataset sensitivity checks on MicrobeAtlas bacterial data. See also [[concepts/robustness-and-replication-of-niche-breadth-associations]].

### Strict prevalence threshold (R4)

The strict analysis counts an OTU as present in an environment only if it appears in ≥5% of samples in that category. This is meant to reduce detections from contamination, cross-sample bleed-through or rare transient events. The filter is severe: OTUs passing fell from 98,919 to 10,433, and the report says it excludes 89% of OTUs, many genuinely distributed across environments but uncommon within any one. Genera with a B_std estimate fell from 3,160 to 1,120. The PGLS (phylogenetic generalized least squares) sample with AMR data fell from 606 to 379 genera. Original and strict B_std estimates correlated at Pearson r = 0.680. [src: microbeatlas_metal_ecology]

Original versus strict values for the metal-types effect on B_std:

- β: +0.0215 originally, +0.0166 under the strict threshold. [src: microbeatlas_metal_ecology]
- SE (standard error): 0.0056 originally, 0.0099 strict. [src: microbeatlas_metal_ecology]
- p: 1.5×10⁻⁴ originally, 0.092 strict. [src: microbeatlas_metal_ecology]
- λ: 0.708 originally, 0.526 strict. [src: microbeatlas_metal_ecology]

The effect loses statistical significance under the strict threshold. The report attributes this primarily to the 37% drop in sample size (606 → 379), and notes that β changed by 23% (+0.0215 to +0.0166) rather than reversing direction. The supplementary sensitivity table gives the same strict-prevalence row: n = 379, β = +0.0166, SE = 0.0099, p = 0.092. The report concludes the signal is not driven entirely by spurious rare detections, but that strict prevalence-based niche breadth needs substantially higher power. This attribution to sample size is the report's interpretation. It proposes a 1–2% threshold as a reasonable middle ground for future work. [src: microbeatlas_metal_ecology]

### OTU abundance filtering (S5)

The concern was that low-abundance OTUs, potentially spurious detections, may inflate niche breadth and bias Pagel's λ for B_std. The report estimated per-OTU mean relative abundance as total_counts / (n_detected_samples × mean_library_size). Mean library size was 87,595 reads/sample across 463,972 samples. OTUs below 0.01% mean relative abundance were excluded. That removed 66% of OTUs and left 33,676 (34%). Of these, 23,759 were bacterial non-organellar OTUs covering 576 of 606 PGLS genera, and genus-level B_std was recomputed on them. The full Pagel's λ analysis used 1,264 genera, against 576 in the filtered subset. [src: microbeatlas_metal_ecology]

Bacterial B_std Pagel's λ was 0.787 for all OTUs, 0.763 for unfiltered OTUs in the same 576 genera, and 0.750 after abundance filtering. The LRT (likelihood ratio test) p-values were 7.9×10⁻¹⁰² for the original analysis, 5.9×10⁻⁴⁰ for the matched unfiltered subset, and 2.8×10⁻⁴⁰ for the filtered subset. The change in λ was −0.013 (−1.7%). The supplementary table repeats the filtered result: λ = 0.750, n = 576, p = 2.8×10⁻⁴⁰. The report concludes that phylogenetic conservation of niche breadth is not an artefact of rare transient OTU detections. The analysis was run as inline Python with output data/pgls_subset_filtered_otus.csv. [src: microbeatlas_metal_ecology]

### Limits that neither filter addresses

MicrobeAtlas detection across 13 environment categories conflates habitat use with sampling intensity, V3–V4 or V4 primer bias, and uneven geographic and temporal SRA/ENA contributions. Dense sampling of soil, marine and plant environments can inflate apparent niche breadth relative to deep subsurface, brine and ice taxa. Levins' B_std corrects unequal environment sizes but not missing environments or differing detection probabilities. Genus-level aggregation is a proxy, since a genus may look broad-niched because its species occupy different habitats. The PGLS β reflects covariation between inferred niche breadth and inferred metal tolerance capacity, not confirmed physiology. Primer bias and missing environments cannot be corrected without a multi-primer, multi-region survey design. The report records primer bias and differential sequencing depth as not quantitatively correctable with the available data. [src: microbeatlas_metal_ecology]

## Archaeal analyses and statistical power

The report's exploratory archaeal analysis found a positive but non-significant link between metal-type count and niche breadth. The report calls it severely underpowered, so it neither supports nor refutes the association in archaea. The evidence is an archaeal phylogenetic generalized least squares (PGLS) fit on 48 genera plus an analytical power calculation. [src: microbeatlas_metal_ecology]

### The archaeal PGLS result

Only 48 archaeal genera had both MicrobeAtlas representation (≥ 3 OTUs) and AMR data in `kbase_ke_pangenome`. The PGLS gave a metal-types coefficient of β = +0.0145 (p = 0.467). After Benjamini-Hochberg FDR adjustment, the result had q = 0.548 and was not significant. The report says the standard errors exceed the coefficient. It attributes this to severe underpowering rather than a true null. [src: microbeatlas_metal_ecology]

The report's full archaeal results give three standardized-predictor fits, and none is significant. The fitted λ differs between fits:

| Predictor (z) | β | SE | t | p | λ | Claim |
|---|---|---|---|---|---|---|
| Metal types | +0.0145 | 0.0198 | 0.73 | 0.467 | 0.567 | [src: microbeatlas_metal_ecology] |
| AMR clusters | +0.0146 | 0.0209 | 0.70 | 0.488 | 0.567 | [src: microbeatlas_metal_ecology] |
| Core fraction | +0.0002 | 0.0211 | 0.01 | 0.991 | 0.553 | [src: microbeatlas_metal_ecology] |

The archaeal metal-types β has the same positive direction as the bacterial estimate (+0.0215). Its standard error is larger than the estimate, which the report reads as severe underpowering. [src: microbeatlas_metal_ecology]

### Statistical power

The power analysis is analytical. It uses a non-central t-distribution, scales the standard error as SE_obs × √(n_obs/n), fixes β_true at +0.0145 and fixes λ at 0.567. The report therefore says the non-significant result should not be read as evidence against the association. It calls the analysis severely underpowered rather than negative. [src: microbeatlas_metal_ecology] The predicted values by number of genera (n) are below. Each gives expected SE, expected t, power at α = 0.05 and power at Bonferroni α = 0.0083.

- n = 48 (current): SE 0.0198, t 0.73, power 11% and 3%. [src: microbeatlas_metal_ecology]
- n = 100: SE 0.0137, t 1.06, power 18% and 6%. [src: microbeatlas_metal_ecology]
- n = 200: SE 0.0097, t 1.50, power 32% and 12%. [src: microbeatlas_metal_ecology]
- n = 300: SE 0.0079, t 1.83, power 45% and 21%. [src: microbeatlas_metal_ecology]
- n = 400: SE 0.0069, t 2.12, power 56% and 30%. [src: microbeatlas_metal_ecology]
- n = 600: SE 0.0056, t 2.59, power 74% and 48%. [src: microbeatlas_metal_ecology]
- n = 800: SE 0.0048, t 3.00, power 85% and 64%. [src: microbeatlas_metal_ecology]
- n = 1,000: SE 0.0043, t 3.35, power 92% and 76%. [src: microbeatlas_metal_ecology]

Reaching 80% power requires n ≥ 702 at α = 0.05, or n ≥ 1,084 with Bonferroni correction. [src: microbeatlas_metal_ecology] Limitation 2 of the report says ≥200 archaeal genera with AMR data are needed for adequate power. That figure is a slip: the formal power analysis gives only 32% power at n = 200, so the n ≥ 702 and n ≥ 1,084 requirements are the valid guidance. [src: microbeatlas_metal_ecology] Reaching them would need expanded archaeal pangenome sequencing and annotation in `kbase_ke_pangenome`. [src: microbeatlas_metal_ecology]

### Sampling bias and how the report frames the result

The 48 genera are biased toward cultured, well-studied lineages: methanogens, halophiles and thermoacidophiles. They miss the environmentally dominant MicrobeAtlas archaea, Thaumarchaeota and Woesearchaeota. [src: microbeatlas_metal_ecology]

The report includes the archaeal PGLS only to quantify the statistical gap between current data and what is needed. It is not offered as evidence for or against the hypothesis. Stricter readers may treat it as a power-analysis appendix, not an attempted replication of the bacterial finding. The report moves the full results to a supplementary archaeal section and leaves only a summary pointer in the main robustness section. [src: microbeatlas_metal_ecology]

### Proposed next steps

The report proposes expanding archaeal coverage in `kbase_ke_pangenome` with environmental metagenome-assembled genomes (MAGs), particularly Thaumarchaeota. It would repeat the PGLS once ≥ 100 archaeal genera with AMR data are available. The power list gives only 18% power at n = 100 (α = 0.05), so a repeat at that size would still be underpowered. [src: microbeatlas_metal_ecology]

## Confirmatory versus exploratory tests and multiple-testing correction

The report separates a small confirmatory core from a larger set of exploratory analyses, and it applies false-discovery-rate correction across all 47 tests it tabulates. Its primary result survives both Bonferroni and Benjamini-Hochberg false discovery rate (BH-FDR) correction. The report says its robustness analyses should be read as reassurance rather than confirmatory evidence, and it notes that the plan was not preregistered. It labels its sensitivity analyses exploratory. [src: microbeatlas_metal_ecology]

### What counts as confirmatory

The primary confirmatory hypothesis asks whether metal AMR trait diversity predicts bacterial niche breadth after phylogenetic correction. The report says this was tested before it examined residuals and interaction effects. The confirmatory analysis is the 6 simple phylogenetic generalized least squares (PGLS) models in NB05 with Bonferroni correction. The Pagel's λ analyses of niche and AMR traits in NB04 are also designated confirmatory. [src: microbeatlas_metal_ecology]

The report labels the following as exploratory:
- multi-predictor PGLS;
- robustness analyses R1–R4;
- sensitivity analyses S1–S4;
- archaeal PGLS;
- all analyses added in response to post-hoc review. [src: microbeatlas_metal_ecology]

Robustness analyses were run after the main analysis, in response to anticipated reviewer concerns. The report says they do not invalidate the findings, but readers should treat them as reassurance rather than confirmatory evidence. Six robustness analyses were run (R1–R6), and they only partly address the main caveats. Five sensitivity analyses (S1–S5) addressed specific methodological concerns. [src: microbeatlas_metal_ecology]

The primary confirmatory result (metal types → B_std, p = 1.5×10⁻⁴, Bonferroni-corrected) stands on its own, regardless of the robustness analyses. The analysis plan was not preregistered, and the confirmatory/exploratory distinction was documented post-hoc. The report recommends that future studies preregister the primary hypothesis, analysis plan and sample size before data collection. [src: microbeatlas_metal_ecology]

### Test inventory

The report's multiple-testing inventory lists these test families:
- Simple PGLS (confirmatory): 6 tests, Bonferroni (α/6 = 0.0083). [src: microbeatlas_metal_ecology]
- Pagel's λ (confirmatory): 6 tests, likelihood ratio test (LRT), no additional correction. [src: microbeatlas_metal_ecology]
- Multi-predictor PGLS: 3 predictors in 1 model, not corrected beyond the model. [src: microbeatlas_metal_ecology]
- Robustness R1–R2, R4–R6: 9 coefficients, exploratory only. [src: microbeatlas_metal_ecology]
- Archaeal PGLS R3 (supplementary): 3 coefficients, exploratory only. [src: microbeatlas_metal_ecology]
- Sensitivity S1–S4: 24 coefficients, exploratory only. [src: microbeatlas_metal_ecology]
- OTU abundance filter S5 (Pagel's λ): 1 test, exploratory only. [src: microbeatlas_metal_ecology]

### Family-wide correction

The primary result (p = 1.5×10⁻⁴) survives a Bonferroni correction for the full 47-test family (threshold = 0.05/47 ≈ 0.0011). This was not the stated correction method. The report treats it as an upper bound: the main finding holds under the most conservative family-wise correction across all analyses. [src: microbeatlas_metal_ecology]

BH-FDR correction across all 47 tests leaves 23 of 47 significant at q < 0.05. [src: microbeatlas_metal_ecology] The main and covariate-adjusted bacterial metal type diversity effects listed below survive FDR correction, but not every bacterial metal-type effect does: the S1 models and the S2 model excluding aquatic environments fail (see the next section). Its values are:
- simple PGLS B_std, q = 0.0028 [src: microbeatlas_metal_ecology];
- multi-predictor PGLS, q = 0.0037 [src: microbeatlas_metal_ecology];
- R1 covariate models, q < 0.004 [src: microbeatlas_metal_ecology];
- R5 genome size covariate, q = 0.0028 [src: microbeatlas_metal_ecology];
- 3-covariate PGLS, q = 0.0028 [src: microbeatlas_metal_ecology];
- S3 within-genus SD (standard deviation), q = 0.007 [src: microbeatlas_metal_ecology];
- S4 log(n_species), q = 0.0037. [src: microbeatlas_metal_ecology]

The supplementary sensitivity table gives the metal-types coefficients for 606 bacterial genera. Each is significant after BH-FDR.
- Simple PGLS (B_std ~ metal_types_z): β = +0.0215, SE (standard error) 0.0056, p = 1.5×10⁻⁴, q = 0.003. [src: microbeatlas_metal_ecology]
- Multi-predictor PGLS: β = +0.0231, SE 0.0067, p = 5.5×10⁻⁴, q = 0.004. [src: microbeatlas_metal_ecology]
- R1 with n_species covariate (simple): β = +0.0204, SE 0.0057, p = 3.4×10⁻⁴, q = 0.003. [src: microbeatlas_metal_ecology]
- R1 with n_species covariate (multi): β = +0.0224, SE 0.0067, p = 8.3×10⁻⁴, q = 0.004. [src: microbeatlas_metal_ecology]

### Results that do not survive correction

- The S2 leave-one-environment-out models are significant at q < 0.05 for 12 of 13 environments. [src: microbeatlas_metal_ecology] The exception is the model excluding aquatic environments: q = 0.061, although it is nominally significant at p = 0.031. [src: microbeatlas_metal_ecology]
- The S1 leave-one-metal-out models do not survive FDR correction. The report attributes this to reduced predictor variance when one metal is excluded. [src: microbeatlas_metal_ecology]
- The archaeal PGLS remains non-significant (q = 0.55). [src: microbeatlas_metal_ecology]

The complete FDR table is saved to data/all_tests_fdr.csv. [src: microbeatlas_metal_ecology]

The related concept [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]] covers this topic across projects.

Scripts for the robustness analyses are named in the report. [src: microbeatlas_metal_ecology]

## Tree choice, genus aggregation, annotation quality and model assumptions

The report's results rest on a single GTDB genus-representative tree, genus-level aggregation, HMM-based annotations and a Gaussian PGLS (phylogenetic generalized least squares) model. One sensitivity analysis (S3) tests the aggregation choice directly and supports it. The tree choice and annotation quality were not tested formally, and the report names both as gaps. [src: microbeatlas_metal_ecology]

### Tree choice and genus aggregation

All PGLS and Pagel's λ analyses use the GTDB r214 genus-representative tree, built from 120 concatenated marker genes. The report calls this the current field standard for bacterial phylogenetics and the best available reconciliation of phylogenomic signal with 16S taxonomy. It did not test NCBI trees, SILVA-based 16S trees or a different GTDB release, and it lists this as a known gap. A 16S-based tree would align more directly with the 16S-derived niche breadth values but would resolve genera less well. [src: microbeatlas_metal_ecology]

Each genus is pruned to one tip, the GTDB species cluster representative. The report calls this standard in macro-ecological PGLS studies of this scale. The cost is that within-genus phylogenetic structure is discarded. [src: microbeatlas_metal_ecology]

### Within-genus variance (S3)

S3 asks whether genus aggregation hides a species-level confound. It computed the within-genus standard deviation (SD) of n_metal_types across species from species_metal_amr.csv. It z-scored this SD and added it as a covariate to the main PGLS. [src: microbeatlas_metal_ecology]

The within-genus SD was not a significant predictor of niche breadth (β = +0.0074, SE = 0.0055, p = 0.181). Mean metal types stayed associated with niche breadth (z-scored β = +0.0189, SE = 0.0060, p = 0.0016). In the supplementary sensitivity table this result covers 606 genera, with Benjamini-Hochberg FDR correction q = 0.007, and it stays significant after adjustment. [src: microbeatlas_metal_ecology]

The report concludes that a few outlier species are not pushing genera into the high-diversity category in a way that inflates the niche breadth association. It treats S3 as only a partial compensation for the lost within-genus structure. [src: microbeatlas_metal_ecology]

### AMRFinderPlus annotation quality

Metal AMR annotations use AMRFinderPlus HMM-based detection against the NCBI Bacterial AMR Reference Gene Database. For metals, it uses curated Hidden Markov Models built from experimentally validated sequences, such as merA/merB for mercury, arsABCDR for arsenate and copABCD for copper. Gathering thresholds are set during model calibration to balance sensitivity and specificity. No extra identity threshold is applied, because HMM scores are not identity values. [src: microbeatlas_metal_ecology]

The report states several limits:
- Structurally similar metalloproteases or ABC transporters could be misclassified as metal resistance proteins. AMRFinderPlus applies taxon-specific cutoffs to reduce this risk. [src: microbeatlas_metal_ecology]
- The "other" metal category makes up 17% of annotated clusters and captures metal-associated genes outside the 7 primary types. It may include weaker hits. [src: microbeatlas_metal_ecology]
- Excluding "other" would leave an analysis of Hg, As, Cu, Zn, Cd, Cr and Ni only. [src: microbeatlas_metal_ecology]
- No manual validation of a subset was performed, and formal AMRFinderPlus validation was not done. Only spot checks were run. [src: microbeatlas_metal_ecology]
- The spot checks of the prevalent arsD and merP families gave biologically expected distributions. These were high in genera from contaminated environments and lower in strict aerobes. The report counts this as informal support only. [src: microbeatlas_metal_ecology]

The report recommends randomly sampling 100 annotated gene clusters for manual BLAST verification against the original protein sequences, which would quantify the false positive rate. A related proposal samples 100 annotated metal AMR gene clusters for BLAST verification against reference sequences, to quantify the HMM-based false positive rate for each metal type category. [src: microbeatlas_metal_ecology]

### Model assumptions

At the species level, metal type diversity is an integer count from 1 to 7. The genus-level mean used as the PGLS predictor need not be an integer. The report uses the z-scored predictor as continuous in a Gaussian PGLS and calls this standard practice when the count is the predictor rather than the response. The Gaussian assumption applies to the residuals of B_std, not to the metal-types distribution, and the report says PGLS residual normality should be inspected. [src: microbeatlas_metal_ecology]

A Poisson or negative binomial PGLS (phylolm with Poisson family, or MCMCglmm) would be appropriate if metal type count were the response. The Pagel's λ analysis of metal_types assumes Brownian motion with Gaussian increments, which approximates an integer trait. Discrete-state (Mk) or threshold models are alternatives, but they are not standard for this continuous-trait PGLS analysis. The report proposes MCMCglmm as future work. [src: microbeatlas_metal_ecology]

### Data availability

No public Zenodo archive with a citable DOI exists yet, and only an institutional repository is available. The report proposes depositing notebooks, derived CSVs and a conda environment lockfile in Zenodo. It would also archive the KBase Data Lakehouse-resident data/*.csv and figures/*.png under a citable DOI before manuscript submission. [src: microbeatlas_metal_ecology]

Related concept pages: [[concepts/genus-level-aggregation-tree-choice-and-trait-distribution-assumptions-in-phylogenetic-comparative-analyses]] and [[concepts/validity-of-curated-metal-gene-annotation]].

## Data files, notebooks and scripts

The report provides derived CSV tables, analysis notebooks and scripts committed to the BERIL Research Observatory institutional repository. Raw source data stay in the KBase Data Lakehouse, in `arkinlab_microbeatlas` and `kbase_ke_pangenome`, and are accessible to KBase users. The GTDB r214 reference tree is publicly available at https://gtdb.ecogenomic.org/. The R environment specification is in `projects/microbeatlas_metal_ecology/requirements.txt`. [src: microbeatlas_metal_ecology]

Results depend on a few outputs:

- `data/otu_niche_breadth.csv` holds Levins' B_std and n_envs for 98,919 OTUs (operational taxonomic units). [src: microbeatlas_metal_ecology]
- `data/genus_trait_table.csv` is the genus-level table of niche, antimicrobial resistance (AMR) and taxonomy, with 3,160 rows. [src: microbeatlas_metal_ecology]
- `data/pgls_results.csv` holds the simple phylogenetic generalized least squares (PGLS) model results. [src: microbeatlas_metal_ecology]
- `scripts/pgls_robustness.R` runs the covariate, 200-iteration rarefaction and archaeal PGLS analyses. [src: microbeatlas_metal_ecology]
- `scripts/pgls_sensitivity.R` runs the leave-one-metal-out, leave-one-environment-out, within-genus standard deviation and log(n_species) analyses. [src: microbeatlas_metal_ecology]
- `data/all_tests_fdr.csv` lists 47 hypothesis tests with Benjamini-Hochberg false discovery rate (BH-FDR) q-values. [src: microbeatlas_metal_ecology]
- `data/candidate_otu_list.csv` has 435 rows, made by `scripts/make_candidate_otu_list.py`. [src: microbeatlas_metal_ecology]
- `scripts/enigma_validation.py` produces `data/groundwater_enrichment.csv` for the groundwater track. [src: microbeatlas_metal_ecology]
- `scripts/prjna1084851_pipeline.py` and `scripts/prjna1084851_recover.py` build the PRJNA1084851 OTU table, `data/enigma_otu_table.csv`. [src: microbeatlas_metal_ecology]

## Caveats and Open Work

- Levins' B_std corrects for unequal environment sizes but not for missing environments or detection-probability differences. [src: microbeatlas_metal_ecology]
- MicrobeAtlas uses 13 broad environment categories, and "aquatic" lumps very different habitats. The report cannot test within-category heterogeneity without recomputing niche breadth with a revised taxonomy. [src: microbeatlas_metal_ecology]
- The report calls its robustness analyses partial. It ran them after the main analysis and says they should be read as reassurance rather than confirmatory evidence. The plan was not preregistered. [src: microbeatlas_metal_ecology]
- Leave-one-metal-out models do not survive FDR, which the report attributes to compressed predictor variance. [src: microbeatlas_metal_ecology]
- The Track B community weighted mean excludes about 83% of reads, and robustness to coverage has not been tested. [src: microbeatlas_metal_ecology]
- The groundwater null for fold enrichment may reflect a general breadth effect or low power. [src: microbeatlas_metal_ecology]
- Sensitivity to alternative trees was not tested. [src: microbeatlas_metal_ecology] Only spot checks of AMRFinderPlus annotations were done, and the "other" metal category may include weaker hits. [src: microbeatlas_metal_ecology]
- A formal rarefaction curve across species-per-genus thresholds is still needed. [src: microbeatlas_metal_ecology] The report suggests a 1–2% prevalence threshold for future work. [src: microbeatlas_metal_ecology]

## Slots Into

- [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]]: metal type diversity, not gene burden, predicts bacterial niche breadth after phylogenetic correction. [src: microbeatlas_metal_ecology]
- [[concepts/robustness-and-replication-of-niche-breadth-associations]]: the covariate, rarefaction and filtering checks, with the aquatic and strict-prevalence exceptions. [src: microbeatlas_metal_ecology]
- [[concepts/single-metal-dominance-versus-distributed-metal-type-diversity-effects]]: no single metal exclusion leaves significance, and β stays positive. [src: microbeatlas_metal_ecology]
- [[concepts/statistical-power-and-database-coverage-gap-for-archaeal-trait-analyses]]: the archaeal fit has 11% power. [src: microbeatlas_metal_ecology]
- [[concepts/field-validation-of-metal-diversity-genera-in-contaminated-groundwater]]: the groundwater prevalence association and the ENIGMA ORFRC time series. [src: microbeatlas_metal_ecology]
- [[concepts/phylogenetic-signal-of-gene-content-and-traits]]: Pagel's λ is 0.787 for niche breadth against 0.260 for AMR cluster count. [src: microbeatlas_metal_ecology]
- [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]]: 47 tests were tabulated, and the analysis was not preregistered. [src: microbeatlas_metal_ecology]
