---
type: "Concept"
description: "Whether gene-content ecotypes and lifestyle-pathway profiles reflect niche adaptation or phylogenetic/demographic substructure, including intra-species phylogenetic control, permutation nulls and clustering limits."
sources: ["summaries/amr_strain_variation__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Phylogenetic structure versus ecological adaptation in gene-content patterns

Gene-content ecotypes and lifestyle-pathway profiles can reflect niche adaptation or phylogenetic and demographic substructure. A broad correlation analysis finds phylogeny usually dominates gene content [src: ecotype_analysis], while within-species GC-content tests survive several phylogenetic, permutation and geographic controls. [src: gc_ecotype_ecology] Other reports are mixed. In plant association, an ecological signal persists after phylogenetic control but is attenuated. [src: plant_microbiome_ecotypes] For Pseudomonas pathways and Salmonella and Phenylobacterium metabolic ecotypes, explicit phylogenetic control is missing, so those results stay open. [src: pseudomonas_carbon_ecology, metabolic_capability_dependency]

## Literature Context

The candidate papers mostly address whether gene-content differences track habitat once lineage is accounted for. Several describe independent shifts into the same habitat, which gives a form of phylogenetic replication. In bee-associated lactic acid bacteria, phylogenomic analysis of 369 species found seven independent ecological shifts toward the bee environment. These species showed reduced genome size, gene repertoire and GC content, and a machine-learning classifier separated bee-associated from non-bee-associated species with 94% accuracy. The most important genes appeared to have been lost independently in multiple lineages [PMID 39440949](https://pubmed.ncbi.nlm.nih.gov/39440949/). In Methylophilaceae, a freshwater-to-marine transition was inferred in which the BS01 clade colonized the pelagic ocean independently of OM43 through convergent evolution [PMID 34154421](https://pubmed.ncbi.nlm.nih.gov/34154421/). Nectar-dwelling Acinetobacter arose from one evolutionary origin of floral adaptation, with genome reduction and gains such as pectin degradation. The authors only hypothesize that this was a key adaptive trait [PMID 39723821](https://pubmed.ncbi.nlm.nih.gov/39723821/). A review of phylogenetic reconciliation presents it as a framework for separating gene gain, loss and transfer along a species tree, and it calls for integrating habitat metadata [PMID 39001714](https://pubmed.ncbi.nlm.nih.gov/39001714/).

Two further papers bear on the lineage confound directly. In permafrost isolates, the genome-predicted sugar-acid preference explained over 50% of the variance in observed preference. It was inversely correlated with GC content, and the authors state that this coarse preference covaries with phylogeny [PMID 42505143](https://pubmed.ncbi.nlm.nih.gov/42505143/). That study used 48 isolates. In Australian soils, strain-level Bradyrhizobium community composition varied with temperature, pH, nitrate and metals, and most of the 181 strains had restricted distributions [PMID 41060304](https://pubmed.ncbi.nlm.nih.gov/41060304/). That is environment-associated structure within one genus, although it concerns strain distributions, not gene-content ecotypes.

The corpus finding that phylogeny predicts gene content better than environment across 172 species (60.5% of species phylogeny-dominated) is consistent with the permafrost observation that metabolic strategy covaries with phylogeny [PMID 42505143](https://pubmed.ncbi.nlm.nih.gov/42505143/). The Pseudomonas result is similar: the deep subgenus split dominates, and lifestyle signal is subtle and not phylogenetically controlled. The corpus's call for PGLS (phylogenetic generalized least squares) in that case matches the literature's use of independent origins and reconciliation to separate adaptation from ancestry [PMID 39440949](https://pubmed.ncbi.nlm.nih.gov/39440949/), [PMID 39001714](https://pubmed.ncbi.nlm.nih.gov/39001714/).

The corpus's GC–isolation-source results, in which 32 of 39 testable species (82%) stayed significant under continuous phylogenetic control, are compatible with the convergent GC reductions seen in bee-associated bacteria. They do not duplicate that work, because they use within-species ANI-cluster and PCoA controls instead of cross-species shifts. The corpus's open question about ecotypes versus demographic substructure, with a mean silhouette of 0.215, is not tested by any candidate paper, so that part stays novel and unresolved. The remaining candidates (Helicobacter prophages, Mycobacterium abscessus, Weissella, microcystin degraders) are only loosely related and give no direct evidence on this question.

## Phylogeny dominates gene content across species

Across 172 species with environmental and phylogenetic data, phylogeny usually outweighed environment as a predictor of gene content. The median partial correlation was 0.0143 for phylogeny and 0.0025 for environment. Phylogeny dominated in 60.5% of species and environment in 39.5%. Only 12 species (7.0%) showed a significant positive environment effect (p<0.05), 4 (2.3%) a significant negative one, and 156 (90.7%) none. Free-living environmental bacteria did not show stronger environment effects than host-associated bacteria (p=0.66). [src: ecotype_analysis]

The report reads this as vertical inheritance dominating the gene-content signal. It calls the result consistent with Garud et al. (2019) and Shapiro et al. (2012), described as showing that clonal ancestry shapes genome-wide variation more than ecological niche. Partial correlations assume linear relationships between distance matrices and may miss nonlinear ecological effects. [src: ecotype_analysis] See [[entities/partial-correlation-of-environment-and-gene-content-distance]].

The pathway_capability_dependency report cites this 60.5% finding as the reason it checked all correlations within GTDB genera. It also notes that metabolic ecotypes may partially reflect intra-species phylogenetic structure. [src: pathway_capability_dependency]

## Ecotypes: adaptation or substructure?

Gene-content ecotypes may reflect within-species phylogenetic substructure rather than ecological specialization. Without within-species phylogenetic controls such as core-genome trees, the ecotype report cannot separate adaptive ecotypes from demographic subpopulations. It proposes overlaying core-genome phylogenetic trees on ecotype assignments to do so. Its effect sizes are small. The largest mean effects (S: 0.039, L: 0.034) are about 3-4 percentage points in COG (clusters of orthologous groups) category proportions, which is biologically modest despite statistical significance. The moderate mean silhouette of 0.215 indicates overlapping ecotype boundaries rather than discrete populations. The ecotypes are statistical gene-content tendencies, not sharply defined lineages. [src: ecotype_functional_differentiation]

Clustering and sampling limit these conclusions:
- KMeans was used because HDBSCAN was unavailable on the cluster. [src: ecotype_functional_differentiation] The report proposes re-running with HDBSCAN to test sensitivity to clustering method. [src: ecotype_functional_differentiation]
- KMeans assumes spherical clusters and needs a prespecified k (searched 2-6). HDBSCAN would better handle variable-density subpopulations. [src: ecotype_functional_differentiation]
- The analysis retained 12 species from 15 sampled (80%), out of 456 eligible. The pangenome-size-stratified sample may not capture phylogenetic or ecological breadth. [src: ecotype_functional_differentiation] Spark cluster load constrained the sample, and the report proposes scaling to all 456 species off-peak or with optimized queries. [src: ecotype_functional_differentiation]
- Only ~38% of gene clusters have COG annotations. [src: ecotype_functional_differentiation] The other 62% may hold ecotype-specific adaptive genes, which could bias results toward well-annotated housekeeping functions. [src: ecotype_functional_differentiation]
- The report proposes testing whether ecotype-defining COG categories correlate with environmental source in species with soil, host-associated or aquatic metadata. [src: ecotype_functional_differentiation]

A separate report calls the ecotype structure in its data mixed ecological and taxonomic, not purely either. [src: ibd_phage_targeting] For AMR (antimicrobial resistance) genes, variation tracks phylogenetic structure and is organized into resistance islands. In some species it segregates into ecotypes tied to ecological niche. [src: amr_strain_variation] See [[concepts/within-species-variation-of-antimicrobial-resistance-gene-content]]. For pathway profiles, whether pathway gaps cluster by phylogeny or ecology is listed as an open question. [src: essential_metabolome]

### Metabolic ecotypes and environment

Metabolic clusters correlated significantly with isolation environment in Salmonella enterica (χ²=1570.2, df=25, p<0.0001) and in Phenylobacterium sp. (χ²=12.2, df=1, p=0.0005). They did not correlate significantly in the marine organisms Stutzerimonas and Alteromonas. The report calls this analysis observational. The Salmonella and Phenylobacterium correlations suggest ecological selection, but phylogenetic confounding is possible without explicit correction. [src: metabolic_capability_dependency]

### Plant association

After phylogenetic control by phylum-level logistic regression, 50 novel ortholog groups retained significance for plant association (all p<0.05, OR>1). The attenuation from Fisher OR to phylogenetically controlled OR (for example COG3569: 8.92→6.01) indicates partial phylogenetic confounding, because plant-associated species cluster taxonomically. The report states that a substantial ecological signal persists after correction. It therefore partially rejects the phylogenetic null that plant-associated versus non-plant functional differences are explained by phylogeny alone. [src: plant_microbiome_ecotypes]

### Pseudomonas lifestyle pathways

In Pseudomonas, the deep phylogenetic divide outweighs lifestyle. The primary PCA (principal component analysis) axis of species pathway profiles separates Pseudomonas s.s. from Pseudomonas_E, driven by sugar pathway loss. The report states that the dominant signal separates subgenera rather than lifestyles. Within Pseudomonas_E, free-living, host-associated and plant-associated categories overlap substantially. Lifestyle differences there are subtle, and the analyses do not explicitly control phylogenetic non-independence among species. The report proposes PGLS (phylogenetic generalized least squares) or phylogenetic logistic regression with the GTDB species tree to test whether lifestyle-pathway associations persist. [src: pseudomonas_carbon_ecology]

For P. aeruginosa, the report finds sugar pathway losses conserved at the species level rather than strain-specific. It suggests that much of the metabolic loss attributed to infection reflects ancestral lineage streamlining, since the pathways were already absent across thousands of isolates. [src: pseudomonas_carbon_ecology] See [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism]].

### Phage targeting and arms-race limits

In the ibd_phage_targeting report, randomized ecotype labels gave a Jaccard(top-30 E1, top-30 E3) null mean of 0.785 ± 0.054, against an observed Jaccard of 0.104 (empirical p = 0.000 over 200 permutations). The report supports ecotype-specific targeting (H2b) at high confidence. [src: ibd_phage_targeting] In the phage defense report, phylum is controlled only categorically in the partial-correlation analysis, which the report calls a coarse-grained analog. It leaves unresolved whether the arms race is independent of shared ancestry or partly a within-genus pattern amplified to appear cross-phylum. [src: phage_defense_arsenal]

### Granularity limits

Genus-level pruning in the microbeatlas_metal_ecology report discards within-genus phylogenetic structure. A taxon detected in both a marine coastal and a freshwater lake sample counts as broad-niched, though this could reflect closely related but ecologically distinct ecotypes rather than one generalist population. [src: microbeatlas_metal_ecology]

### Pangenome openness

The pangenome_openness report interprets its null result as suggesting that the open/closed distinction describes gene content variability but does not predict its ecological versus phylogenetic drivers. [src: pangenome_openness]

## Within-species GC-content tests with phylogenetic control

In the GC-content analysis, ecological signal largely survives intra-species phylogenetic control. This is a different dataset, test and response variable from the cross-species correlations above, so the two are not directly comparable. ANI (average nucleotide identity) clusters were built as connected components of the ANI ≥ 99% graph, from within-species pairs in kbase_ke_pangenome.genome_ani. The report calls this a tractable, pragmatic intra-species control on pangenomes in the KBase Data Lakehouse. A nested OLS (ordinary least squares) partial F-test compared `gc ~ C(ani_cluster)` with the same model plus `C(iso_category)`. Seven species collapsed to a single ANI cluster and were dropped, and 108 species produced valid p-values. [src: gc_ecotype_ecology]

Three robustness checks followed for the 40 species significant at FDR (false discovery rate) < 0.05:
- **Label permutation.** Isolation-category labels were shuffled 200 times within species with ANI clusters held fixed. [src: gc_ecotype_ecology] 39 of 40 species (98%) had empirical p < 0.05 and 29 (73%) had p < 0.01. [src: gc_ecotype_ecology] The report reads this as ruling out a confound in which the F-statistic exploits random label/cluster co-occurrence. [src: gc_ecotype_ecology] The null rules out only that class of confounders. [src: gc_ecotype_ecology]
- **Continuous phylogenetic regression.** The top-10 PCoA (principal coordinates analysis) axes of pairwise branch_distance replaced the ANI-cluster dummies. [src: gc_ecotype_ecology] 32 of 39 testable species (82%) stayed significant. [src: gc_ecotype_ecology] One species had insufficient phylogenetic coverage. [src: gc_ecotype_ecology] The report concludes the original ANI cluster choice was not driving the result. [src: gc_ecotype_ecology]
- **Geographic covariates.** Adding latitude and longitude kept 12 of 16 species (75%) significant. [src: gc_ecotype_ecology] The report concludes the isolation-category effect is not just a proxy for geographic structure. [src: gc_ecotype_ecology] Only 16 of 40 species could be tested, because the other 24 had fewer than 30 genomes with parseable lat_lon. Residual geographic confounding in the untested species cannot be ruled out. [src: gc_ecotype_ecology]

Limits on the ANI control:
- Some species have very few ANI clusters. Enterococcus faecium has 2 clusters among 1,633 genomes, and Streptococcus thermophilus has 5. [src: gc_ecotype_ecology]
- For these species the connected-components control is thin and could partly reflect cluster-level confounds. The PCoA control mitigates this only for those that stay significant. [src: gc_ecotype_ecology]
- E. faecium-like cases need a stricter or alternative control before strong claims are made. [src: gc_ecotype_ecology]
- The largest partial R² values come from species with many small ANI clusters, such as Aeromonas veronii (87 clusters of 122 genomes). There the control uses up most degrees of freedom and leaves a small but well-determined residual variance. [src: gc_ecotype_ecology]
- BH (Benjamini-Hochberg) correction suits discovery, but per-species effect estimates are subject to selection bias if cherry-picked from the top. [src: gc_ecotype_ecology]

See [[concepts/genome-gc-content-as-an-ecological-signal]].

## Metal-related signals

The metal reports differ in how much phylogeny explains. For BacDive, the phylum-stratified results are read as showing a metal-adaptation signal beyond phylogenetic structure, at least in the two most-sampled phyla. [src: bacdive_metal_validation] A separate BacDive phenotype report concludes that its phenotype signal is entirely captured by phylogenetic structure. [src: bacdive_phenotype_metal_tolerance] In the comprehensive metal-ecology report, 1,000 predictor-permutations (empirical p < 0.001) confirm that the primary signal is not a phylogenetic artefact. The same report finds HGT-mobile resistance genes decoupled from ecological specialisation, both at the category level (niche breadth) and at the individual KO (KEGG ortholog) level (phylogenetic randomness). [src: comprehensive_metal_ecology] See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].

## Tensions

- Cross-species partial correlations find phylogeny dominant in 60.5% of species and environment effects significant in few. [src: ecotype_analysis] Within-species GC tests find ecological effects surviving phylogenetic control in 82% of testable species. [src: gc_ecotype_ecology] The two use different data, tests and response variables, so they are not directly comparable.
- BacDive metal tolerance shows signal beyond phylogeny in two phyla [src: bacdive_metal_validation], yet another BacDive phenotype report finds the signal entirely phylogenetic. [src: bacdive_phenotype_metal_tolerance]
- Plant-association signal survives phylum-level control [src: plant_microbiome_ecotypes], whereas Pseudomonas lifestyle signal is dwarfed by the subgenus divide and untested by explicit phylogenetic control. [src: pseudomonas_carbon_ecology]

## Open Directions

- Overlay core-genome phylogenetic trees on ecotype assignments to separate ecological adaptation from demographic substructure.
- Test whether ecotype-defining COG categories correlate with environmental source in species with soil, host-associated or aquatic metadata.
- Re-run ecotype clustering with HDBSCAN to test sensitivity to clustering method.
- Scale the ecotype analysis to all 456 eligible species.
- Apply stricter phylogenetic control to species with few ANI clusters but many genomes, and extend geographic tests to species with sparse lat_lon.
- Use nonlinear methods in place of linear partial correlations to look for ecological effects they may miss.
- Test whether pathway gaps cluster by phylogeny or by ecology.
- Run PGLS or phylogenetic logistic regression on Pseudomonas lifestyle-pathway associations with the GTDB species tree.
- Replace categorical phylum control in the phage-defense analysis with a phylogenetic mixed model.
- Add explicit phylogenetic correction to the Salmonella and Phenylobacterium metabolic cluster–environment tests.
