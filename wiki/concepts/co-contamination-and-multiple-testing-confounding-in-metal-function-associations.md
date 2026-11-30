---
type: "Concept"
description: "Covers how correlated metal exposures, non-independent tests, conditioning on project effects and unreported effect sizes limit interpretation of metal-COG association counts and db-RDA variance explained; stops at the statistical remedies proposed."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Co-contamination and multiple-testing confounding in metal-function associations

This page covers how correlated metal exposures, non-independent tests, conditioning on project effects and unreported effect sizes limit the reading of metal-COG (clusters of orthologous groups) association counts and db-RDA variance explained. The main evidence is one soil report. It states these limits itself, and its proposed remedies are still pending. [src: soil_metal_functional_genomics] Other reports add parallel confounding cautions from other settings. [src: bacdive_metal_validation, comprehensive_metal_ecology, gene_function_ecological_agora, metal_cross_resistance, pangenome_openness]

## Literature Context

The two candidate papers are laboratory soil studies of metal stress. Neither tests the statistical problems this page raises: correlated metal exposures, non-independent tests, project conditioning and unreported effect sizes. They give only indirect context.

One study sampled millet rhizosphere soil before Cr stress and at 6 h and 6 days after it [PMID 36910173](https://pubmed.ncbi.nlm.nih.gov/36910173/). Bacterial community composition changed considerably and α-diversity fell (p < 0.05). Nitrogen-cycle genes responded, with AOA-amoA and AOB-amoA abundance first decreasing and then increasing. In redundancy analysis (RDA) and PERMANOVA, soil physicochemical parameters were significantly correlated with the nitrogen-cycle functional genes (r: 0.4195, p < 0.01). The authors concluded that physicochemical parameters influenced these genes more than the bacterial community did. This is a single-metal, controlled laboratory design, so co-contamination is not an issue. It does show that soil properties such as pH and available N, P and K are a second source of variation next to the metal. That is consistent with the hub's caution that variance explained depends on what else is modelled.

The second study amended soil with copper and zinc, as sulfate or nitrate salts at 20 mM, in microcosms [PMID 33773246](https://pubmed.ncbi.nlm.nih.gov/33773246/). The abstract does not say whether the two metals were applied together or separately, so it does not separate their individual contributions. Metal amendment was associated with a significant decrease in bacterial community diversity and richness. A carbapenem-resistant Pseudomonas aeruginosa isolate and its acquired genes stayed quantifiable for up to one month, in both amended and non-amended soil. The authors used descriptive statistics and multivariate analysis. Because the metal identity and the counter-ion (sulfate or nitrate) are varied together in the design, this study illustrates how exposure factors can be entangled.

The corpus claims sit alongside this literature as consistent but not directly tested by it. The soil_metal_functional_genomics report describes 2,355 significant metal-COG associations at FDR < 0.05, among 3,915 tests. It argues that Benjamini-Hochberg correction is anti-conservative when co-varying metals (Cr, Cu, Pb and Zn) make tests dependent. It also reports a conditional db-RDA R² of 0.799 and cautions that the unconditional R² is unreported. The candidate papers support the general expectation that metals reduce diversity and shift community and functional gene profiles. They do not address the 60% discovery rate, the partial-correlation remedy or the unconditional R². Those points are novel relative to these two papers, and they remain the corpus's own untested caveats. Neither paper offers a null result or an effect-size audit to compare against.

## Co-contamination and non-independent tests

The soil report found 2,355 significant associations at FDR (false discovery rate) < 0.05 in 51,748 samples, from 9 metals × 435 COGs = 3,915 tests, and calls the resulting 60% discovery rate high. All of these associations are observational. Cr, Cu, Pb and Zn co-vary in many industrial soils, so co-contamination is a significant confound. [src: soil_metal_functional_genomics]

The report argues that this makes the tests non-independent. Benjamini-Hochberg FDR correction assumes independent tests and is anti-conservative under positive correlation, so the true FDR is likely higher than reported. Whether individual COG-metal associations are metal-specific or a generic response to multi-metal contamination is unresolved, because the partial correlation models are pending. [src: soil_metal_functional_genomics]

## Project conditioning and the db-RDA R²

The soil db-RDA gave R² = 0.799, p = 0.005 (999 permutations). It was reported as metals explaining 80% of variance in community COG profiles after conditioning on batch/project effects. The report reads this as showing the association is not a statistical artefact of batch effects. [src: soil_metal_functional_genomics]

The same report cautions that this R² needs careful interpretation. If project effects account for most of the community COG variance, the R² describes how well metals explain the residual variance, not the total. The unconditional R² for metals alone is unreported and may be substantially lower. [src: soil_metal_functional_genomics]

## Effect sizes and descriptive statistics

Spearman ρ effect sizes have not been systematically reported across all 2,355 associations. Many may be statistically significant but biologically small. [src: soil_metal_functional_genomics] A related caution from another report: its variance-partitioning R² values are unadjusted, come from a linear model without permutation testing, and are interpreted descriptively. [src: comprehensive_metal_ecology]

## Similar confounding in other reports

- In the BacDive validation, normalizing metal clusters by annotated clusters reduces but does not eliminate genome-size effects, because metal tolerance functions correlate with total metabolic complexity. [src: bacdive_metal_validation] The heavy-metal group has n=10 after matching, at the detection limit for d=1.0, so its effect size is imprecise. [src: bacdive_metal_validation]
- A separate report on metal cross-resistance found that after matching and collapsing, its BacDive validation had an effective sample size of 20 independent species. It considers this far too small for a meaningful correlation test. [src: metal_cross_resistance]
- In the PHB (polyhydroxybutyrate)–niche breadth analysis, partial Spearman correlation controlling for genome size left partial rho = -0.047 (p = 0.037). That is a 56.3% reduction in effect size with a sign reversal from raw rho = 0.106, p = 1.77e-06. [src: phb_granule_ecology]
- In the MicrobeAtlas analysis, genome count alone does not explain away the metal-type effect, and sampling depth contributes modestly (p ≈ 0.07). [src: microbeatlas_metal_ecology]
- In the pangenome openness report, environment and phylogeny effects come from partial correlations that may not fully disentangle confounded variables. [src: pangenome_openness]
- In the gene-function analysis, a residual concern at GTDB scale is UniRef-cluster non-independence: UniRef50 clusters within a Pfam family inherit related phylogenetic distributions, so Mann-Whitney tests across UniRefs treat them as iid and inflate the effective N. [src: gene_function_ecological_agora]
- In pooled HMP2–Franzosa metabolomics, PC1 (principal component 1) explained 79 % of variance and was essentially a cohort batch effect. [src: ibd_phage_targeting]

## Proposed remedies

The soil report names the NB05 item 3 partial correlation model as the correct remedy for metal co-contamination. That model is COG ~ Cr | Cu + Zn + Pb, intended to separate metal-specific from general responses. Two other pending items are an effect size audit of the ρ distribution across 2,355 associations that flags ρ < 0.05, and reporting the unconditional db-RDA R² for metals only. [src: soil_metal_functional_genomics]

Other reports propose similar fixes. One proposes sequential/partial [[entities/permanova]] to quantify unique environmental variance after controlling for phylogeny and genome size together, instead of testing each predictor independently. [src: prophage_ecology] The ENIGMA contamination report proposes mixed-effects or hierarchical site models with well/location-level random effects, to test whether defense associations persist under richer structure control. [src: enigma_contamination_functional_potential]

## Open Directions

- Run the partial correlation model for each COG against all four co-varying metals, then recount the associations that survive. This would show how many of the 2,355 are metal-specific.
- Fit the metals-only db-RDA without project conditioning and report it next to R² = 0.799. This would show how much of the variance is residual after project removal.
- Report the ρ distribution for all associations, and rerun the FDR correction with a method that allows for correlated tests, such as permutation across metals.
- Apply partial PERMANOVA and site-level random effects to the other datasets that now test predictors one at a time.
