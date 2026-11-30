---
type: "Concept"
description: "How matrix decomposition yields cofitness gene groups, how thresholds, experiment counts, adjacency and missing-data or operon handling affect their validity; stops at conservation."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/discoveries.md", "summaries/fitness_modules__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pitfalls.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Construction and validity of cofitness gene groups

This page covers how matrix decomposition yields cofitness gene groups and what affects their validity. Independent component analysis (ICA) applied to Fitness Browser (FB) data across 32 bacteria found 17-52 stable modules per organism. [src: discoveries] The fitness_modules report gives 1,116 stable modules across 32 organisms. [src: fitness_modules] The antimicrobial resistance (AMR) analysis handles operons with a heuristic that its report flags as possibly unreliable. It also approximates missing-data handling. [src: amr_cofitness_networks] See [[entities/independent-component-analysis-fitness-modules]] and [[entities/cofitness-analysis]] for background.

## How the groups are built

The fitness ICA decomposition yielded 1,116 stable modules across 32 organisms, all with >=100 experiments. [src: fitness_modules] Robust ICA, using 30-50 FastICA runs plus DBSCAN clustering, finds 17-52 stable modules per organism. [src: discoveries] The report extends transcriptomic ICA to fitness data and reports biologically coherent co-regulation structure. It builds on Sastry et al. (2019), who showed that the Escherichia coli transcriptome consists largely of independently regulated modules recoverable by ICA. Its use of cofitness (within-module correlation) as the main validation metric builds on the finding that genes with correlated fitness profiles share biological function. Price et al. (2018) showed that mutant fitness data across thousands of conditions reveals gene function at scale. [src: fitness_modules]

Two numerical details matter in practice. The report recommends n_components ≤ 40% of n_experiments, because higher ratios cause frequent FastICA convergence failures and each failed run reaches max_iter. [src: pitfalls, discoveries] For an organism with 150 experiments, that means at most 60 components. Pairwise cosine distances defined as 1 - |cosine_similarity| can become slightly negative through floating-point error, and DBSCAN with metric="precomputed" rejects them. The recommended fix is np.clip(cos_dist, 0, 1, out=cos_dist) before clustering. [src: pitfalls]

## Membership threshold

The choice of membership rule was the decisive step. The initial D'Agostino K² normality-based thresholding gave 100-280 genes per module, which the report calls biologically meaningless. [src: discoveries] Those modules had weak cofitness signal: 59% enriched and 1-17x correlation. [src: fitness_modules] The report attributes the problem to membership selection, not to the ICA components. [src: discoveries] ICA weights are intentionally heavy-tailed and non-Gaussian, so the normality test always rejects and falls back to a permissive z-threshold of 2.5. [src: pitfalls]

Switching to an absolute threshold (|Pearson r| ≥ 0.3 with the module profile, max 50 genes) reduced modules to 5-50 genes. [src: discoveries, fitness_modules] Cofitness enrichment rose from 59% to 94.2%. Within-module |r| rose from 0.047 to 0.34, averaged across 32 organisms. [src: discoveries] The pitfalls digest calls this the single most impactful parameter in the pipeline. [src: pitfalls] Median module sizes were 7-50 genes, which the report describes as a biologically correct range. [src: fitness_modules]

Validity checks on the final modules:
- 94.2% of modules show significantly elevated within-module cofitness (Mann-Whitney U, p < 0.05). [src: discoveries, fitness_modules]
- Within-module mean |r| was 0.34 against a background of 0.12, a 2.8x enrichment. [src: discoveries, fitness_modules]
- Genomic adjacency enrichment averages 22.7× across organisms, which the report reads as modules capturing operon-like co-regulated groups. [src: discoveries, fitness_modules]

The downstream module-conservation analysis notes that the |Pearson r| >= 0.3, max 50 genes criterion affects which genes are in a module and could influence conservation composition. [src: module_conservation]

## Experiment counts

Group quality depends on how many experiments an organism has. Organisms with fewer than ~100 experiments produce weaker modules. The report cites Caulo, with 198 experiments and only 2.9x correlation enrichment. [src: fitness_modules] The discoveries digest gives the same case against 31x for DvH. Even so, organisms down to 104 experiments (Ponti) still produced stable modules. [src: discoveries] The 40% component cap is needed to avoid convergence failures but may miss some modules in low-experiment organisms. [src: fitness_modules] A related caveat applies to metal data: organisms range from 3 to 112 metal experiments, which affects the reliability of per-organism matrices. [src: metal_cross_resistance] In a separate analysis, fitness significance depends on the chosen |fitness| threshold and experiment count, with less power for organisms with fewer carbon source experiments. [src: annotation_gap_discovery]

## Which genes can enter

ICA modules contain 0 essential genes. They capture only non-essential genes with measurable fitness variation and transposon insertions, so essential genes are invisible because they have no fitness data. [src: module_conservation] See [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

## Adjacency, operons and missing data

In the AMR analysis the 5-ORF exclusion removes only 0.6% of pairs. That analysis has 180,370 total cofitness partners and 179,375 extra-operon partners. The heuristic uses matrix row index as a proxy for genomic proximity, which may not reliably reflect chromosomal gene order. Genomic coordinate columns (begin, end, strand) are loaded and could support proper coordinate-based exclusion. [src: amr_cofitness_networks] Among truly dark genes in ICA organisms, 25.9% show operon-like cofitness (|r| ≥ 0.3) with adjacent genes. [src: truly_dark_genes]

The AMR cofitness computation also treats missing fitness values as zero in z-score space (np.nan_to_num). This approximates but does not equal pairwise-complete Pearson correlation. The report considers this unlikely to affect conclusions because the FB matrices are relatively dense. [src: amr_cofitness_networks]

## Correlation thresholds for networks

Mean AMR support-network size falls steeply with the correlation cutoff: 233 genes at |r|>0.3, 110 at |r|>0.4 and 71 at |r|>0.5. At |r| > 0.3 the networks include many weak associations, so confirmation at |r| > 0.4 is needed. [src: amr_cofitness_networks]

## Independent support from operon pairs

In the dark gene study, 32,075 non-essential operon pairs were tested against the FB cofit table (top-20 partners, 13.6M rows). Of these, 2,899 pairs show co-fitness evidence at rank ≤ 20. Among them, 1,129 are mutual top-5 cofit pairs, which the report calls the strongest possible co-expression signal from the FB. [src: functional_dark_matter]

## Annotation of modules

Annotation settings change how many modules look functionally coherent. With min_annotated=3 and KEGG KOs (KEGG orthologs, ~1.2 genes per KO), only 8% of modules got any enrichment. Lowering to min_annotated=2 with FDR (false discovery rate) correction and adding PFam domains (814 terms with 2+ genes) alongside TIGRFam (88 terms) raises module annotation from 8% to 80%. [src: pitfalls]

## Open Directions

- Replace the row-index operon exclusion in the AMR analysis with an exclusion based on the begin, end and strand columns. Then check whether the 0.6% excluded share changes.
- Recompute AMR cofitness with pairwise-complete Pearson correlation for a few sparse organisms. Compare the results with the zero-fill approach to test the density assumption.
- Rerun the AMR support networks at |r| > 0.4 and compare their membership with the |r| > 0.3 networks.
- Plot module quality (correlation enrichment) against experiment count, including organisms near 100 experiments. Test whether the 40% component cap, not data size, explains weak cases such as Caulo.
- Vary the 0.3 weight cutoff and 50-gene cap, and measure the effect on conservation composition.
