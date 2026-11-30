---
type: "Concept"
description: "Whether genus-level niche-breadth associations survive permutation, within-clade tests, alternative metrics, detection thresholds, environment categories, MAG filters and geographic-subset replication; stops at genome-side confounders."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md"]
---
# Robustness and replication of niche-breadth associations

Genus-level niche-breadth associations, mainly the link between metal-gene density and niche breadth, mostly survive robustness checks. The primary association holds under predictor permutation, a bootstrap niche-breadth metric, detection thresholds and a high-quality MAG (metagenome assembled genomes) filter. It also holds when isolation source or dominant biome is added as a covariate. [src: comprehensive_metal_ecology] A second line of evidence, the MicrobeAtlas metal diversity–niche breadth PGLS (phylogenetic generalized least squares), stays significant when any one of 13 environment categories is left out, although the aquatic exclusion loses significance after false-discovery correction. [src: microbeatlas_metal_ecology] The exceptions are a coreness-matched permutation the signal does not clear [src: comprehensive_metal_ecology], a strict 5% prevalence threshold that removes significance in the MicrobeAtlas analysis [src: microbeatlas_metal_ecology], and weaker or null results in some subsets and metrics. [src: comprehensive_metal_ecology] A separate PHB (polyhydroxybutyrate) report shows the limit of such checks: its niche-breadth association is substantially confounded by genome size. [src: phb_granule_ecology] One environment-threshold check comes from amr_environmental_resistome. [src: amr_environmental_resistome] See [[concepts/metal-gene-density-and-ecological-niche-breadth]] for the association itself. Genome-side confounders are covered in [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Literature Context

The candidate papers address bacterial niche breadth broadly, and none tests metal-gene density or the robustness checks on it. A comparative study across 25,785 species found a positive correlation between the proportion of genes for cooperation and niche breadth. It also found that a decreased proportion of such genes promoted niche contraction as the predominant evolutionary direction [PMID 41774808](https://pubmed.ncbi.nlm.nih.gov/41774808/). Its authors say the relationship is consistent with a simple model, but that more complex causal scenarios are possible, including factors that influence both cooperation and breadth. A large soil survey across China found that regional species pools were the primary factor affecting the transition rate from generalists to specialists. Transitions from specialists to generalists depended on soil pH in agricultural fields, standardised phylogenetic diversity in forests and wetlands, and soil moisture in grasslands [PMID 41054278](https://pubmed.ncbi.nlm.nih.gov/41054278/). In river sediments, specialists showed a stronger phylogenetic signal in ecological preferences (p < 0.05), and generalists showed higher phylogenetic species variability (p < 0.001) [PMID 42498700](https://pubmed.ncbi.nlm.nih.gov/42498700/). Work on Chloroflexus strains along a geothermal gradient found that a lineage with a wide thermal niche was made up of strains that had diverged in temperature range for growth. Apparent generalism at the 16S level can therefore hide cryptic specialists [PMID 23263946](https://pubmed.ncbi.nlm.nih.gov/23263946/). A seaweed epiphyte study classified 39% of ASVs as phylum specialists and 13% as generalists, using niche breadth indices [PMID 39128929](https://pubmed.ncbi.nlm.nih.gov/39128929/).

The corpus's findings are consistent with this literature in three ways. First, a genome-encoded trait is linked to niche breadth: higher per-Mb metal-gene density goes with narrower Levins' B_std. This parallels the gene-content association reported for cooperation genes [PMID 41774808](https://pubmed.ncbi.nlm.nih.gov/41774808/). Second, the clade-level conservation of B_std (Pagel's λ of 0.750 to 0.787 in the MicrobeAtlas analysis) fits the phylogenetic signal reported for specialist preferences [PMID 42498700](https://pubmed.ncbi.nlm.nih.gov/42498700/). Third, the 16S-resolution caveat in the corpus is that a genus may look broad because different species occupy different habitats. This matches the cryptic-specialist concern in Chloroflexus [PMID 23263946](https://pubmed.ncbi.nlm.nih.gov/23263946/). That Chloroflexus result is a single lineage, so it supports the concern only as an example.

The corpus extends the literature by stress-testing a niche-breadth association. It runs permutation, within-phylum PGLS, bootstrap, detection-threshold, leave-one-environment-out and MAG-quality checks. None of the candidate papers reports comparable checks. The corpus also keeps its weaker results as weaker. The association lost significance with the EMP metric (p = 0.099). Within phyla it was significant in only two of four. The MicrobeAtlas association lost significance at a 5% prevalence threshold (p = 0.092). The Australia-only soil-concentration replication was near zero (β = −0.002, n = 482). The candidates cannot confirm or contradict these results. They do bear on interpretation. Regional species pools and environment-specific drivers of transition rates [PMID 41054278](https://pubmed.ncbi.nlm.nih.gov/41054278/) suggest that composition of the geographic panel could shape effect sizes. This fits the corpus's own, untested explanation for the larger β in the Australian subset. The metal-density link to breadth is novel relative to these papers. Whether it replicates in an independent genus panel remains open.

## Permutation and null tests

Permuting the predictor supports the primary signal, but a gene-set-matched null does not. In 1,000 predictor permutations the null β had mean ≈ 0 and SD = 0.0029. The observed β = −0.0207 lay 7.14 SD below the null mean, with empirical p = 0/1000 (< 0.001). The report reads this as confirming that the signal is not a phylogenetic artefact. [src: comprehensive_metal_ecology]

A stricter null limits that conclusion. The coreness-matched permutation used 1,000 KO (KEGG ortholog) sets matched on KO count and pan-genome prevalence decile distribution. It gave emp_p = 0.298, and 29.8% of null sets produced β ≤ −0.021. The metal-gene set is therefore not distinguishable from randomly selected conserved gene sets of equal coreness structure in overall magnitude. [src: comprehensive_metal_ecology]

## Within-clade and phylogeny-parameter tests

Within phyla the direction is consistent, but significance is not. All four within-phylum β estimates are negative. The report reads this as a signal not confined to one clade and consistent with a common underlying effect. [src: comprehensive_metal_ecology]

- Proteobacteria: n = 677, λ = 0.778, β = −0.021, 95% CI [−0.031, −0.011], q_BH = 0.00018, significant. [src: comprehensive_metal_ecology]
- Firmicutes: n = 334, λ = 0.629, β = −0.015, CI [−0.031, +0.000], q_BH = 0.073, borderline and nonsignificant. [src: comprehensive_metal_ecology]
- Bacteroidetes: n = 183, λ = 0.917, β = −0.009, CI [−0.029, +0.011], q_BH = 0.397, nonsignificant. [src: comprehensive_metal_ecology]

Changing the phylogenetic parameter keeps the direction. With λ = 0 (OLS, ordinary least squares), β = −0.032. With λ = 1 (Brownian), β = −0.018 and raw p = 3.7×10⁻⁶. The archaea check with min n=5 gave β = −0.018 and raw p = 0.084, directionally consistent but underpowered. [src: comprehensive_metal_ecology]

## Alternative niche-breadth metrics and detection thresholds

Bootstrapping niche breadth changes little. The bootstrap mean correlated with the original estimate at Pearson r = 0.99869, with a maximum per-genus |Δ| of 0.064, driven by boundary effects in extreme-valued genera. The PGLS on the bootstrap mean gave β = −0.01987 (SE = 0.00365, p = 6.1×10⁻⁸, λ = 0.756, n = 1,574), a 4.0% change from P1. Raw Levins' B gave β = −0.286 and raw p = 1.1×10⁻¹¹. [src: comprehensive_metal_ecology] See [[entities/levins-niche-breadth]].

Genera detected in few [[entities/microbeatlas]] samples may have less reliable estimates. Restricting to ≥10 samples left n = 1,572, β = −0.021, p = 1.38×10⁻⁸. Restricting to ≥20 samples left n = 1,570, β = −0.021, p = 1.69×10⁻⁸. The report concludes that sparse detection does not drive the association. [src: comprehensive_metal_ecology]

An independent metric gives the same effect size without significance. The Earth Microbiome Project (EMP) 16S EMPO level-2 niche breadth gave β = −0.019 (SE = 0.012, p = 0.099, λ = 0.055, n = 539 genera), not significant at α = 0.05. The report calls the effect size virtually identical to P1 (−0.019 vs −0.021). EMP and MicrobeAtlas B_std correlated modestly across the 539 overlapping genera (Spearman ρ = 0.211, p = 7.7×10⁻⁷). The near-zero λ suggests limited phylogenetic signal in EMPO-2 breadth at this coarse resolution. [src: comprehensive_metal_ecology]

A MAG-based biome-diversity check agrees weakly. Specialists by Levins B_std tended to have lower MAG biome Shannon entropy (Spearman ρ = +0.063, p = 0.046, n = 1,006). The report attributes the weakness to imprecise mapping between a 16S survey and metagenome-assembled genomes. Levins' B_std from 16S OTUs may also carry noise from coarse OTU–genus matching. [src: comprehensive_metal_ecology]

## MicrobeAtlas abundance and prevalence filters

The MicrobeAtlas metal-resistance analysis tests two filters on the OTU (operational taxonomic unit) data. The relative-abundance filter leaves bacterial phylogenetic conservation of niche breadth intact. The strict prevalence filter keeps the effect's direction but loses significance of the metal-types effect. [src: microbeatlas_metal_ecology] These are separate outcomes: one concerns conservation of niche breadth, the other the metal-types association.

Low-abundance OTUs could be spurious detections that inflate niche breadth and bias Pagel's λ for B_std. The abundance filter excluded OTUs with mean relative abundance < 0.01%, removing 66% of OTUs and keeping 34% = 33,676 OTUs. Bacterial non-organellar OTUs passing the filter numbered 23,759, covering 576 of 606 PGLS genera, and genus-level B_std was recomputed on them. Bacterial B_std Pagel's λ was 0.787 for all OTUs, 0.763 for unfiltered OTUs in the same 576 genera, and 0.750 after filtering. The likelihood ratio test (LRT) p-values were 7.9×10⁻¹⁰² for the original analysis, 5.9×10⁻⁴⁰ for the matched unfiltered subset and 2.8×10⁻⁴⁰ for the filtered subset. The report gives the λ change as −0.013 (−1.7%) and concludes that niche-breadth conservation is not an artefact of rare transient OTU detections. [src: microbeatlas_metal_ecology]

The strict within-environment prevalence threshold of 5% is a harsher test. It cut the OTUs passing the filter from 98,919 to 10,433. Genera with B_std estimates fell from 3,160 to 1,120, and the PGLS sample with AMR (antimicrobial resistance) data fell from 606 to 379 genera. Original and strict B_std estimates correlated at Pearson r = 0.680. The metal-types coefficient went from +0.0215 to +0.0166, and the p-value went from 1.5×10⁻⁴ to 0.092 (SE = 0.0099). PGLS λ fell from 0.708 to 0.526. The report attributes the lost significance mainly to the 37% sample-size drop, not to a change in direction. It notes β shrank by 23%. A separate report line gives β = +0.017 against +0.022 original for the 5% threshold, with 37% fewer genera passing. [src: microbeatlas_metal_ecology] This page states both figures as given, because the claims give different original values (+0.022 and +0.0215).

The report calls this 5% threshold quite conservative, because it excludes 89% of OTUs, many of which are genuinely distributed across environments but uncommon within any one. It reads the strict analysis as suggesting that the bacterial metal-type signal is not driven entirely by spurious rare detections, while strict prevalence-based niche breadth needs substantially higher power. [src: microbeatlas_metal_ecology]

## Genome size as a confounder of a niche-breadth association

A different report shows that a niche-breadth association can fail a confounder check. In the PHB analysis, genome size correlated with niche breadth (rho = 0.302, p = 1.5e-43), and it also correlates with metabolic pathway repertoire. The report therefore tested whether the PHB–niche breadth association (H1b) survives control for genome size. It concluded that H1b is substantially confounded by genome size and cannot be independent evidence for the feast/famine hypothesis. [src: phb_granule_ecology]

## Leave-one-environment-out tests

Leaving out any single MicrobeAtlas environment category keeps the metal diversity–niche breadth association positive and nominally significant. All 13 leave-one-out PGLS models were significant at p < 0.05, so the association is not contingent on any single category. After BH-FDR (Benjamini-Hochberg false discovery rate) adjustment, 12 of 13 stay at q < 0.05. The exception is aquatic, with q = 0.061. [src: microbeatlas_metal_ecology]

| Environment excluded | β | SE | p | λ | BH-FDR q |
|---|---|---|---|---|---|
| agricultural | +0.0107 | 0.0040 | 0.0073 | 0.883 | 0.016 [src: microbeatlas_metal_ecology] |
| aquatic | +0.0085 | 0.0039 | 0.031 | 0.880 | 0.061 [src: microbeatlas_metal_ecology] |
| desert | +0.0120 | 0.0042 | 0.0040 | 0.913 | not given [src: microbeatlas_metal_ecology] |
| farm | +0.0115 | 0.0042 | 0.0061 | 0.873 | 0.015 [src: microbeatlas_metal_ecology] |
| field | +0.0118 | 0.0040 | 0.0030 | 0.868 | 0.010 [src: microbeatlas_metal_ecology] |
| flower | +0.0118 | 0.0044 | 0.0077 | not given | 0.017 [src: microbeatlas_metal_ecology] |
| forest | +0.0142 | 0.0042 | 0.0007 | 0.874 | 0.004 [src: microbeatlas_metal_ecology] |
| leaf | +0.0130 | 0.0043 | 0.0025 | 0.893 | 0.010 [src: microbeatlas_metal_ecology] |
| paddy | +0.0123 | 0.0042 | 0.0036 | 0.898 | not given [src: microbeatlas_metal_ecology] |
| peatland | +0.0131 | 0.0044 | 0.0027 | 0.890 | 0.010 [src: microbeatlas_metal_ecology] |
| plant | +0.0105 | 0.0039 | 0.0069 | 0.882 | 0.016 [src: microbeatlas_metal_ecology] |
| shrub | +0.0126 | 0.0043 | 0.0034 | not given | 0.010 [src: microbeatlas_metal_ecology] |
| soil | +0.0113 | 0.0039 | 0.0035 | 0.889 | 0.010 [src: microbeatlas_metal_ecology] |

Aquatic is the weakest case. It is the most heterogeneous and most over-represented category (40,353 OTUs; 40.8% of the dataset). Excluding it cut β from +0.021 (main) to +0.0085 (−59%), with p = 0.031. Excluding any other environment gave p < 0.01, and the report states the result is not contingent on the aquatic category. The report reads the weaker β as a sign that aquatic OTUs contribute disproportionately to the association. It describes the aquatic-exclusion estimate as a conservative lower bound on the true association. It also names aquatic over-representation as a potential source of downward bias when included. [src: microbeatlas_metal_ecology]

The λ values are higher in these analyses (0.87–0.91) than in the main analysis (0.71). The report attributes this to fewer categories raising the relative weight of shared environments and amplifying phylogenetic covariation in the rescaled B_std. [src: microbeatlas_metal_ecology]

### Limits of the environment categories

MicrobeAtlas uses 13 broad categories that lump heterogeneous habitats. Aquatic combines marine, freshwater, estuarine, hydrothermal vent and pond environments. A taxon found in both a marine coastal and a freshwater lake sample counts as broad-niched, though this could reflect related but ecologically distinct ecotypes. The data have no finer classification, so within-category heterogeneity cannot be tested without recomputing niche breadth with a revised taxonomy. The report rates the ecological-meaning question as partially addressed by leave-one-out, with sub-category splitting needing new metadata. [src: microbeatlas_metal_ecology]

Detection across the 13 categories also confounds habitat use with sampling intensity, V3–V4 or V4 primer bias, and uneven SRA/ENA contributions in space and time. Dense sampling of soil, marine and plant environments can inflate apparent niche breadth relative to deep subsurface, brine and ice taxa. Levins' B_std corrects for unequal environment sizes but not for missing environments or differing detection probabilities. Genus-aggregated niche breadth is a proxy, since a genus can look broad because its species occupy different habitats. Primer bias and missing environments need a multi-primer, multi-region survey design, and primer bias and sequencing depth cannot be corrected with the available data. [src: microbeatlas_metal_ecology]

## Metal sets, environment categories and covariates

The result depends on which KO set defines metal genes. The all-non-ambiguous set (444 KOs, 1,073 genera) gave β = −0.027 and raw p = 5.0×10⁻⁸. The BacMet-only set (188 KOs) gave β = −0.011 and raw p = 0.050, borderline. [src: comprehensive_metal_ecology]

Environment covariates barely change the coefficient. Adding isolation source moved it from 0.021 to 0.018 (14.5% attenuation, p = 3×10⁻⁶). Adding dominant biome moved it from 0.021 to 0.020 (5.8%, p <10⁻⁴). [src: comprehensive_metal_ecology] Both were classed as robust. In the separate AMR report, the environment effect on AMR diversity held at 50%, 60%, 75% and 90% majority-vote classification thresholds (η² = 0.044–0.056). [src: amr_environmental_resistome] The soil-restricted check gave β = −0.033 and raw p = 0.007, a stronger result. [src: comprehensive_metal_ecology]

## MAG quality filters

The specific MAG-quality checks leave the metal-density association intact. Completeness had β = −0.003 (p = 0.43, NS, not significant). Contamination gave β(density) = −0.023 (p = 5.4×10⁻⁸) with <1.2% change in β. Contamination itself had β = +0.007 (p = 0.042), a slight positive association with broader niches. NB22 reports the same result. In the high-quality subset (≥90%/≤5%, n = 511), β = −0.018 and p = 0.005. The comprehensive_metal_ecology report states that this sensitivity analysis addresses the MAG quality concern. The report still notes that per-Mb density may be affected by MAG incompleteness that is not random across taxa. [src: comprehensive_metal_ecology]

A separate report extracted 260,652 environmental MAGs from MGnify, leaving 30,497 after filtering out host-associated biomes. [src: metal_resistance_global_biogeography]

## Geographic-subset replication

The AusMicrobiome subset gives a stronger association but is not independent replication. P5 (n = 482) gave β = −0.052 (SE = 0.0063, t = −8.20, p = 2.2×10⁻¹⁵, partial R² = 0.194, ΔAIC = −61.2, λ = 0.734). That is 2.5× P1 (z ≈ 4.1, p < 0.001). Restricting P1 to the same 482 genera gave an identical β = −0.052, so the report attributes the larger β entirely to the subset's phylogenetic composition. It proposes that reduced phylogenetic diversity concentrates the signal among closely related specialist/generalist pairs. It reads the lower λ (0.734 vs 0.757 in P1) as slightly less residual phylogenetic structure. A z-test gave P5 > P1-full (z = −4.24, p = 2.2×10⁻⁵). P5 also differs from P3-soil (z = −2.29, p = 0.022). The report classes P5 as consistent within-dataset, not independent, because all 482 genera are a subset of P1 with the same predictor. [src: comprehensive_metal_ecology]

Soil metal concentrations give partial replication in the same 482 genera. Copper (β = −0.011, p = 0.016, q=0.041, λ = 0.319) and zinc (β = −0.011, p = 0.016, q=0.041, λ = 0.318) were significant. Nickel (β = −0.009, p = 0.049, q=0.061) was not. Cobalt (β = +0.001, p = 0.776) was null and in the wrong direction. The report classes P4 as partial replication, with λ = 0.32–0.35, substantially lower than P1. The soil result is consistent with the predecessor MicrobeAtlas association (β = −0.023, n = 603, p = 0.0002). The report suggests soil's chemical complexity and metal heterogeneity explain the stronger soil effect. [src: comprehensive_metal_ecology]

The Australia-only check was null (β = −0.002, raw p = 0.755), though directionally consistent. The report proposes geological stability lowering cross-biome variation and a narrower NGSA soil chemical gradient. It also notes that all P3 genera appear in P1, reducing independent information. [src: comprehensive_metal_ecology]

## Open Directions

- Rerun the coreness-matched permutation with other matching variables, such as genome size or functional category, to see which feature of the null sets matches the observed β.
- Test the Firmicutes and Bacteroidetes within-phylum results with more genera or a pooled model with phylum interactions, to separate low power from true absence of effect.
- Find a genus set outside the 1,073 primary genera and a niche-breadth metric with phylogenetic signal, to give a truly independent replication.
- Compare KO sets that differ in BacMet-only versus broader curation, to explain why the BacMet-only set is borderline.
- Fit the AusMicrobiome subset with phylogenetic-diversity-matched subsamples of P1, to test the proposal that reduced diversity inflates β.
- Sweep the MicrobeAtlas prevalence threshold between the original and the strict 5% level, and compare β and its standard error at matched genus numbers, to separate sample-size loss from a real change in effect.
- Recompute MicrobeAtlas niche breadth with a finer aquatic taxonomy (marine, freshwater and others) to test whether the aquatic category's outsized contribution reflects real habitat diversity.
- Add genome size as a covariate in the metal-density and metal-types niche-breadth models, as the PHB analysis did, to test whether those associations are confounded in the same way.
