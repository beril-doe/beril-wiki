---
type: "Concept"
description: "Whether gene growth requirements across conditions form discrete phenotypic modules or a continuum, and how many independent dimensions a condition panel provides; stops at gene-level clustering of deletion or fitness profiles."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md"]
---
# Continuous versus discrete structure of condition-dependent gene essentiality

In Acinetobacter baylyi ADP1, condition-dependent gene requirements look like a continuum, not a set of discrete modules, with one exception: a 24-gene quinate module. The evidence comes almost entirely from one organism and one deletion collection with 8 carbon sources, so it does not show that other organisms behave the same way. [src: adp1_deletion_phenotypes] See [[entities/acinetobacter-baylyi-adp1]] and [[summaries/adp1_deletion_phenotypes__REPORT]].

## Evidence for a continuum

Clustering finds no natural boundaries. Hierarchical clustering of genes by their 8-condition growth profiles gives an optimal K = 3 with a low silhouette score of 0.24. The report says the score stays low across all tested k values from 2 to 25, so the landscape lacks natural cluster boundaries. The two large modules hold 1,160 and 850 genes. They are broad "generally sensitive" and "generally tolerant" groups, and neither has functional enrichment that survives false discovery rate (FDR) correction. [src: adp1_deletion_phenotypes] The report reads this failure to find modules as evidence for a continuum. [src: adp1_deletion_phenotypes, discoveries] It concludes that essentiality varies continuously across conditions. [src: adp1_deletion_phenotypes] A separate report says growth importance is condition-dependent and continuous. [src: adp1_triple_essentiality]

Most genes vary gradually in condition sensitivity. The report calls this consistent with Guzman et al. (2018)'s proposal that essentiality is continuous. [src: adp1_deletion_phenotypes] It reads the result as support for their "adaptive flexibility" framework, which holds that binary essential/non-essential calls miss condition-dependent effects. [src: adp1_deletion_phenotypes, discoveries]

Condition-specific defects are common. The original study reports that 70% of genes show condition-specific growth defects, and the second report states that its analysis supports this. Among 478 genes, 333 (70%) had defects on some but not all conditions. Ten (2%) had defects on all 8, and 135 (28%) had none. Mean pairwise defect correlation was 0.38, with a range of -0.03 to 1.0. The original study also gives a mean inter-condition correlation of 0.38. [src: adp1_triple_essentiality]

A caveat applies to "any defect" aggregation. A Q25 threshold flags about 25% of genes per condition, so aggregating any defect over 8 conditions gives a high background rate by design. Independence would predict 90%, against 72% observed. [src: adp1_triple_essentiality] The report does not state that this caveat applies to the 333/478 count.

Growth importance is not captured by flux balance analysis (FBA) class or by transposon sequencing (TnSeq) essentiality. [src: adp1_triple_essentiality] Related work: [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]].

## The quinate exception

The only discrete module is 24 aromatic-degradation genes with extreme quinate-specific defects. Their mean z-score is -7.28 on quinate and near zero on other conditions. [src: adp1_deletion_phenotypes, discoveries] The report finds no other discrete modules. [src: adp1_deletion_phenotypes] See [[entities/ketoadipate-pathway]].

## How many independent dimensions

The 8 conditions give about 5 independent dimensions, which is more than a 2-group demanding-versus-robust model would suggest. [src: adp1_deletion_phenotypes, aromatic_catabolism_network] Principal component analysis (PCA) of the 2,034×8 growth matrix needs 5 components to capture 82% of variance. No single component captures more than 37%. PC1 (principal component 1) explains 36.7% and reflects general growth sensitivity, with all conditions loading positively. PC2 explains 12.7% and isolates urea with loading +0.75, which separates nitrogen from carbon metabolism. The remaining components distinguish specific carbon-source pairs. [src: adp1_deletion_phenotypes] See [[entities/principal-component-analysis]].

Pairwise correlations are moderate at best. The highest is acetate–butanediol at r = 0.58, and the median over 28 pairs is r = 0.25. [src: adp1_deletion_phenotypes]

The conditions also fall into demanding, moderate and robust tiers, and these are consistent across multiple thresholds. The conditions span a 3.3-fold range in mean growth ratio, from 0.41 for urea to 1.36 for quinate. [src: adp1_deletion_phenotypes]

- Demanding (urea, acetate, butanediol): mean growth ratio 0.41–0.65, with defects at ratio < 0.8 in 95–100% of genes. [src: adp1_deletion_phenotypes]
- Moderate (asparagine, lactate): mean growth ratio 0.80–0.82, with defects in 37–45% of genes. [src: adp1_deletion_phenotypes]
- Robust (glucarate, glucose, quinate): mean growth ratio 1.25–1.36, with defects in 0.5–2.4% of genes. [src: adp1_deletion_phenotypes]

Urea is the most demanding, with 97.9% of genes showing severe defects at ratio < 0.5. Quinate is the most robust, with 1.6% defective. The report says the tiers are coarser than the panel's information, which has about 5 dimensions. [src: adp1_deletion_phenotypes]

Related: [[concepts/condition-specific-fitness-correlation-across-carbon-sources]].

## Medium-level essentiality

Essentiality also shifts with medium. In ADP1, 499 genes are essential on minimal media against 346 on LB, which the report attributes to the extra biosynthetic burden. Also, 20% of genes (177/866) change FBA flux class between rich and minimal media. [src: acinetobacter_adp1_explorer]

## Tensions

- Nichols et al. (2011) found that *E. coli* chemical-genetic profiles define phenotypic modules extending beyond operon boundaries. The ADP1 report finds only a gradient plus the quinate module. [src: adp1_deletion_phenotypes] It also contrasts independent ADP1 carbon-source requirements with correlated fitness profiles across many *E. coli* conditions. [src: adp1_deletion_phenotypes]
- The report's explanations are untested. One is that the carbon sources enter central metabolism at different points. [src: adp1_deletion_phenotypes] Another is that deletion differs from chemical perturbation, or that ADP1 metabolism is more interconnected. [src: adp1_deletion_phenotypes]
- Some genes are significant in every condition. For FW300-N2E3, the top 18 fitness genes are essential amino acid biosynthesis genes, not substrate-specific catabolism genes. [src: fw300_metabolic_consistency]

## Scope limits and proposed work

Only 8 carbon sources were tested, so the ~5 dimensions may increase with more conditions. The report suggests that additional carbon sources, nitrogen sources or stress conditions would substantially increase phenotypic resolution. It also proposes independent component analysis (ICA) instead of hierarchical clustering, which may find latent factors that clustering misses. [src: adp1_deletion_phenotypes] RB-TnSeq (random barcode transposon sequencing) essentiality is defined under library-construction conditions, typically rich media, and misses genes essential only under stress. [src: essential_genome] Lee et al. (2015) identified 352 general and 199 condition-specific essential genes in *Pseudomonas aeruginosa* across six growth media. [src: field_vs_lab_fitness]

## Open Directions

- Apply ICA to the ADP1 growth matrix, to test whether latent condition-specific factors exist that clustering misses.
- Add carbon sources, nitrogen sources and stress conditions, and test whether the ~5 independent dimensions grow.
- Run the same silhouette and PCA analysis on an *E. coli* chemical-genomics panel and on ADP1 chemical perturbations. This would separate the effect of method from the effect of organism.
- Compare module structure with the same gene sets in other organisms, using the pages on [[concepts/fitness-modules-essential-genes-and-condition-specific-gene-function]] and [[concepts/universal-versus-variable-gene-essentiality-across-bacteria]].
