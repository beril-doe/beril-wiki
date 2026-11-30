---
type: "Concept"
description: "Methodological choices in PGLS and Pagel's lambda analyses: reference tree, genus pruning, count-trait distribution, row ordering; stops at specific biological findings."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Genus-level aggregation, tree choice and trait distribution assumptions in phylogenetic comparative analyses

This page covers methodological choices in PGLS (phylogenetic generalized least squares) and Pagel's λ analyses: reference tree, genus pruning, count-trait distribution and row ordering.

## Literature Context

The candidate papers speak to the general behaviour of phylogenetic comparative methods. They do not address microbial genus-level trees or integer count traits. Simulation work found that most comparative methods, including phylogenetic generalized least squares (PGLS), performed well even when their Brownian-motion assumptions were violated. Felsenstein's independent contrasts did best in many cases. They were biased when strong constraints opposed the variance-generating forces. Estimates from different methods were occasionally very different from one another, so the choice among them should depend on the trait and the evolutionary process [PMID 11913655](https://pubmed.ncbi.nlm.nih.gov/11913655/). Ignoring phylogeny gave poor correlation estimates that were never substantially better than the other methods [PMID 11913655](https://pubmed.ncbi.nlm.nih.gov/11913655/).

The papers also show that tree and signal assumptions can change conclusions. In mammalian metabolic scaling, assuming no phylogenetic signal or a strong one gave allometric slopes that were erroneous in 30% and 50% of cases, respectively. The authors conclude that estimating the signal is essential [PMID 20957970](https://pubmed.ncbi.nlm.nih.gov/20957970/). A study of flight-initiation distance in 41 bird species ran PGLS on five phylogenetic hypotheses. Analyses that assumed strong signal differed substantially between trees, whereas the estimated signal was absent and gave results equivalent to ordinary least squares [PMID 24637884](https://pubmed.ncbi.nlm.nih.gov/24637884/). A gorilla pelvic-shape study found no significant elevation relationship under any phylogenetic assumption. It suggested that the covariation depends on those assumptions [PMID 31669913](https://pubmed.ncbi.nlm.nih.gov/31669913/). A Bayesian extension of PGLS can carry uncertainty about the tree, evolutionary regimes and other parameters into the inference. Its abstract reports good inferential properties and predictive performance [PMID 31849034](https://pubmed.ncbi.nlm.nih.gov/31849034/). Work on non-independence among populations within species argues that mixed models can incorporate both shared ancestry and gene flow [PMID 21444315](https://pubmed.ncbi.nlm.nih.gov/21444315/).

The metal-ecology report's single-tree design, which uses the GTDB r214 genus-representative tree, is consistent with the cautions in this literature. The report itself flags the lack of tree-sensitivity testing as a gap. The bird and gorilla studies suggest that this gap could matter, because conclusions can shift with the tree. Those studies are on vertebrates, though, so this is a hypothesis for the microbial data and not a demonstrated result. The report's Gaussian treatment of an integer predictor is not covered by any candidate paper. The same is true of its synthetic-data finding that unsorted row order breaks PGLS, which we regard as novel to this corpus. Its Brownian-motion λ for metal_types is likewise unaddressed. The simulation evidence that PGLS is fairly robust to violated assumptions [PMID 11913655](https://pubmed.ncbi.nlm.nih.gov/11913655/) gives only indirect support, since it concerned continuous traits.

The gene-function report's argument that per-leaf Sankoff parsimony already encodes tree structure, and its replacement of PIC with a UniRef cluster bootstrap, are not tested by any candidate. The related point that PIC may be a poor fit when its assumptions fail is loosely consistent with the reported bias of independent contrasts under strong constraints [PMID 11913655](https://pubmed.ncbi.nlm.nih.gov/11913655/). Those corpus choices therefore extend the literature and have no direct external validation here.

## Reference tree and genus pruning

The microbeatlas_metal_ecology report ran all PGLS and Pagel's λ analyses on the GTDB r214 genus-representative tree, built from 120 concatenated marker genes. It calls this the current field standard for bacterial phylogenetics and the best available reconciliation of phylogenomic signal with 16S taxonomy. [src: microbeatlas_metal_ecology] See [[entities/gtdb]] and [[entities/phylogenetic-generalized-least-squares]].

Pruning kept one tip per genus, chosen as the GTDB species cluster representative. The cost is that within-genus phylogenetic structure is discarded. The PGLS subset was 606 bacterial genera. Each had at least 3 OTUs (operational taxonomic units), was present in the GTDB r214 bacterial genus tree, and had metal AMR (antimicrobial resistance) data from kbase_ke_pangenome. Predictors were z-scored, and the Bonferroni threshold was p < 0.0083 for 6 simple models. [src: microbeatlas_metal_ecology]

The report did not test sensitivity to NCBI trees, SILVA-based 16S trees or a different GTDB release, and it names this as a known gap. A 16S tree would match the 16S-derived niche breadth values more directly, but it has lower resolution at genus level. [src: microbeatlas_metal_ecology]

Other projects handled phylogeny differently, each with a stated limit:
- The CAZyme report used non-parametric within-phylum stratification. A formal PGLS would need a resolved tree for 9,347 species. [src: cazyme_pangenome_ecology]
- The pathway-capability report used genus-level grouping from GTDB species clade names as a conservative control. Full phylum stratification would need a join to the GTDB taxonomy table in the KBase Data Lakehouse. [src: pathway_capability_dependency]
- In the plant microbiome study, 47/65 candidate species lack phylogenetic-tree coverage in the Lakehouse. The report calls this a database limitation, not a methodology issue. [src: plant_microbiome_ecotypes]
- The Bacillota_B subsurface comparison has a cohort spanning four orders: Desulfotomaculales, Desulfitobacteriales, Ammonifexales and Thermacetogeniales. This partly mitigates genus-level confounding but does not eliminate it. [src: bacillota_b_subsurface_accessory]
- The metal cross-resistance report says its 28 organisms are not phylogenetically independent. It says PGLS or independent contrasts would strengthen its conservation claim. [src: metal_cross_resistance]
- The PHB granule report says phylogenetic logistic regression would strengthen an enrichment finding that is already robust to genome size stratification. [src: phb_granule_ecology]

## Alternatives to full tree-based models

The plant microbiome study replaced a genus-level logit that failed to converge for 0/14 markers. A full PGLMM with GTDB-tree covariance remains theoretically stronger, but its 25K x 25K dense covariance matrix is intractable. A genus-level cluster-robust GLM (generalized linear model) is the practical analogue. Phase 2b closed one question this way, with Wald inference and no L1 shrinkage. It found 8/14 markers significant, and 3/15 markers at species level in a within-genus permutation. [src: plant_microbiome_ecotypes]

The GC ecotype report used a stricter, continuous phylogenetic control. 32 of 39 testable species (82%) kept significant associations, which the report reads as showing that the ANI (average nucleotide identity) cluster choice was not driving the result. [src: gc_ecotype_ecology]

### Independent contrasts in the gene-function report

The gene_function_ecological_agora report did not implement PIC (phylogenetic independent contrasts). It argues that classical Felsenstein PIC controls per-species taxon non-independence. It says per-leaf Sankoff parsimony is already tree-aware, because it encodes tree topology. The report names the real residual concern as UniRef-cluster non-independence. Several UniRef50s within a Pfam family share related phylogenetic distributions, so Mann-Whitney tests across UniRefs treat them as independent and inflate effective N. [src: gene_function_ecological_agora]

The report retired M9 (PIC) in favor of M19. M19 is a cluster bootstrap of UniRefs at Pfam-family granularity, with B = 200 resamples per function class. It recomputes per-leaf Sankoff Cohen's d each time and reports a 95% CI (confidence interval). Non-independence is only partly addressed. KO (KEGG ortholog) aggregation and M19 handle function-class-level effects, and tuple-level confidence intervals are deferred. [src: gene_function_ecological_agora]

## Trait distribution assumptions

Metal type diversity is an integer count from 1 to 7. The report used it as a continuous z-scored predictor in a Gaussian PGLS. It calls this standard practice when the count is the predictor. The Gaussian assumption applies to the residuals of B_std, not to the metal-types distribution, so the report says PGLS residuals should be checked for normality. A Poisson or negative binomial PGLS would be needed only if the count were the response, using phylolm with Poisson family or MCMCglmm. The report proposes MCMCglmm as future work to test the reverse direction. [src: microbeatlas_metal_ecology]

Pagel's λ was computed with phytools::phylosig(method='lambda', test=TRUE) on the GTDB r214 genus-representative trees. For metal_types it assumes Brownian motion with Gaussian increments, which approximates an integer trait. Mk or threshold models are alternatives, but they are not standard for this continuous-trait PGLS analysis. The report explains a PGLS λ discrepancy of Δλ = 0.079 as expected given the predictor's own phylogenetic signal. [src: microbeatlas_metal_ecology]

A different count problem arises in copy-number work. Binary any-multi-copy flags underestimate the bacterial copy-number class effect by ~6× at pilot scale. [src: gene_copy_number_variation]

The comprehensive_metal_ecology report combined genome-level Fritz & Purvis D with genus-level Pagel's λ across 275 overlapping KOs (KEGG orthologs). In this exploratory framework, 13 double-signal genes (D > 0.2, λ < 0.3) are the most likely HGT-mobile subset. [src: comprehensive_metal_ecology]

## Row ordering and model specification

PGLS was fit jointly with λ by maximum likelihood using ape::gls and nlme::corPagel. Data were sorted to tree$tip.label order before fitting. A unit test generates synthetic data with λ = 0.8 and β = 0.05 and scrambles the row order. Sorted PGLS recovers the correct λ and β within tolerance, and unsorted PGLS fails. The test passes. The report also states that its pangenome-bias analyses R1 and S4 use gls() with corPagel, not OLS (ordinary least squares). [src: microbeatlas_metal_ecology]

## Open Directions

- Rerun the genus-level PGLS and Pagel's λ on an NCBI tree, a SILVA 16S tree and another GTDB release. This would close the untested tree-sensitivity gap.
- Check PGLS residual normality for the metal-types models. Fit the reverse direction, with metal type count as the response, using MCMCglmm with Poisson or negative binomial families.
- Compare genus-representative pruning with a within-genus analysis that keeps species tips. This would show how much structure the pruning discards.
- Add per-(clade × KO) tuple-level bootstrap confidence intervals to the gene-function analysis. This would close the deferred part of the non-independence caveat.
- Apply PGLS or independent contrasts to the 28-organism cross-resistance set, and phylogenetic logistic regression to the PHB enrichment, to test whether those results survive.
