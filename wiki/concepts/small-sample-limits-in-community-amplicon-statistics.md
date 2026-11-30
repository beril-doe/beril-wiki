---
type: "Concept"
description: "How n=3 per group caps pairwise PERMANOVA and rank-test significance, how pooled and factorial designs recover power, and how replicate variability, low diversity and shallow depth limit ITS amplicon inference."
sources: ["summaries/clay_confined_subsurface__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Small-sample limits in community amplicon statistics

Small groups limit what community amplicon statistics can show. In the lignin-enrichment study, n=3 per group sets a permutation floor that blocks pairwise significance, while pooled and factorial designs still reach significance. Fungal ITS (internal transcribed spacer) data add limits from replicate variability, low diversity and shallow depth. [src: lignin_community_enrichment] The evidence comes mostly from one study. Other reports describe different power limits, such as a small cohort, a small effect size or uneven group sizes. See [[summaries/lignin_community_enrichment__REPORT]].

## The n=3 permutation floor

With n=3 per group, pairwise Mann-Whitney U tests have a minimum achievable p-value of 0.10, because only 10 permutations are possible for 3 vs 3. This makes false discovery rate (FDR)-corrected significance impossible for individual operational taxonomic units (OTUs). Pairwise PERMANOVA (permutational multivariate analysis of variance) with 3 vs 3 samples has the same floor of p~0.10. See [[entities/permanova]]. The report calls this floor its primary statistical limitation and recommends n>=5 per group for pairwise testing. Consistently, no individual OTU reached FDR significance (minimum p=0.10 for Mann-Whitney with 3 vs 3). [src: lignin_community_enrichment]

## Pooled and factorial designs recover power

Global tests pool more samples and so reach significance: Kruskal-Wallis across all 7 groups and global PERMANOVA. The factorial PERMANOVA (M2, n=12 for Round 2) is the most powerful test available. It gave significant results for R1 history (p=0.002) and R2 carbon source (p=0.018). Effect sizes (CLR differences, R² values) stay interpretable when p-values are constrained. [src: lignin_community_enrichment] CLR means centered log-ratio. See [[entities/clr-based-differential-abundance-analysis]].

Bacterial and fungal communities differ sharply under the same M2 design:
- 16S, factor group: F=41.12, R²=0.939, p=0.001. [src: lignin_community_enrichment]
- ITS, factor group: F=1.72, R²=0.424, p=0.011. [src: lignin_community_enrichment]
- ITS, factor R1 history: F=1.49, R²=0.142, p=0.090. [src: lignin_community_enrichment]
- ITS, factor R2 labile C: F=1.71, R²=0.160, p=0.090. [src: lignin_community_enrichment]

PERMDISP (permutational analysis of multivariate dispersions) was significant for both markers (16S: p=0.0004; ITS: p=0.0001), so dispersions differ between groups. PERMANOVA therefore captures both location and dispersion effects. The group separation is real, but dispersion differences contribute to the signal. [src: lignin_community_enrichment] A separate report likewise treated PERMANOVA R² as an upper bound because PERMDISP was significant. [src: plant_microbiome_ecotypes]

## ITS replicate variability, diversity and depth

Bacterial communities had excellent replicate consistency (within-group BC = 0.09), while ITS communities showed extreme variability (within-group BC = 0.65, reaching 0.99–1.00 for Round 2 groups). BC means Bray-Curtis. This limits ITS inference: the PERMANOVA R² is lower than for bacteria (0.582 vs 0.979), and ecological memory is not statistically detectable in ITS (R1 history p=0.090). See [[concepts/ecological-memory-and-historical-contingency-in-serially-passaged-communities]]. ITS findings should be treated as preliminary. [src: lignin_community_enrichment]

The report lists likely contributors:
- Low depth: ITS was rarefied to 5,900 reads versus 24,000 for 16S. [src: lignin_community_enrichment]
- Depth varied from 6,953–200,902 reads per sample, which adds variability even after rarefaction. [src: lignin_community_enrichment]
- Very low diversity in enriched groups (3–8 OTUs) makes composition sensitive to stochastic variation. [src: lignin_community_enrichment]
- Excluding sample LL_1 (74 reads after filtering) reduces L-L to n=2. [src: lignin_community_enrichment]

The pre-registered Procrustes analysis was not completed. Near-random ITS points would give poor fit regardless of biological concordance. At this sample size and depth, fungal communities are dominated by stochastic variation, so formal concordance testing is uninformative. The report suggests that bacterial reproducibility against fungal stochasticity at the same sample size points to different assembly mechanisms. This is a proposal, not a tested result. See [[concepts/fungal-community-responses-to-lignin-and-labile-carbon]]. Missing extraction and library-preparation batch metadata also prevents formal batch-effect assessment. The report recommends re-sequencing ITS libraries at higher depth to improve Round 2 replicate consistency. [src: lignin_community_enrichment]

## Other power limits in other reports

These reports describe power limits with different causes, not one shared small-n problem.
- Clay-confined deep anchor cohort: n=9 genomes is power-limited, and only large effects (Cohen's d > 0.7) are reliably detectable in unfiltered comparisons. [src: clay_confined_subsurface]
- Archaeal replication in comprehensive_metal_ecology: non-significant, likely from low power at n = 95 combined with a small effect size. This is the report's suggestion. [src: comprehensive_metal_ecology]
- Harvard Forest omics: n=28 metagenome and n=39 metatranscriptome samples limit per-KO (KEGG ortholog) FDR power across 12-14K KOs. [src: harvard_forest_warming]
- HMP2 ecotypes: power is asymmetric. E1 has 231 CD (Crohn's disease) samples but E0/E2/E3 have 12-30. Gokushovirus E0 (cliff=-0.55) does not pass FDR<0.10 because of power. [src: ibd_phage_targeting]

## Detection limits and design for a planned experiment

The microbeatlas_metal_ecology report gives an OTU detection limit of ≥ 0.1% relative abundance (≥ 10 reads at 10,000 reads/sample). OTUs at 1% abundance are quantified with CV ≈ 10%. With 3 replicates at 10,000 reads, power to detect a 2-fold increase is >99%, so multiple testing, not sensitivity, is the binding constraint. It recommends sequencing the ENIGMA inoculum before treatment (5 replicates, ≥ 50,000 reads/sample). It would then restrict the experiment to 3–5 confirmed OTUs and apply FDR correction within that set only. [src: microbeatlas_metal_ecology]

## Open Directions

- Repeat the lignin enrichment with n>=5 per group to test whether pairwise PERMANOVA and OTU-level tests can pass FDR. This addresses the permutation floor.
- Re-sequence the ITS libraries at higher depth. This would show whether depth or true stochasticity drives Round 2 within-group BC near 1.0.
- Record extraction and library-prep batch metadata so batch effects can be tested.
- Run a dispersion-aware analysis to separate location from dispersion effects in PERMANOVA.
- Complete the Procrustes bacterial–fungal concordance test once ITS replicate variability falls.
