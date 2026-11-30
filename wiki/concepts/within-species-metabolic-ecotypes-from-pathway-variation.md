---
type: "Concept"
description: "Whether genomes of one species cluster by pathway completeness into metabolic ecotypes, how their number relates to pangenome openness, and whether they track environment."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Within-species metabolic ecotypes from pathway variation

Genomes of one species do cluster by pathway completeness into metabolic ecotypes, and the number of ecotypes tracks pangenome openness. Whether those clusters track environment is mixed: strong in *Salmonella enterica* and *Phenylobacterium*, absent in the marine species tested. [src: metabolic_capability_dependency, pathway_capability_dependency] The evidence is observational. It comes from a 225-species survey and a 10-species follow-up. [src: pathway_capability_dependency, metabolic_capability_dependency] The reports flag two limits: genome-count-adjusted partial correlations do not fully remove sampling bias, and ecotypes may partly reflect intra-species phylogeny. The ecotype–openness link holds in raw and partial correlations, and the pathway_capability_dependency report reads it as support for hypothesis H2, that the variation is biological and not only a sampling artifact. [src: pathway_capability_dependency]

## Literature Context

The one candidate paper is a study of twelve strains of the marine bacterium *Alteromonas macleodii*. It combines pangenomic, exometabolomic and physiological evidence to link genotype to ecological niche [PMID 31964928](https://pubmed.ncbi.nlm.nih.gov/31964928/). It reports strain-specific differences in carbon metabolism, microbial interactions, cellular communication and iron acquisition. Examples include amino acid secretion and phenol degradation in strain MIT1002, which may promote association with *Prochlorococcus*. They also include algal polysaccharide utilization in strain 83-1 and three novel Pacific isolates. Toluene and xylene degradation, mediated by a plasmid, was unique to strain EZ55. Benzoate degradation in strain EC673 related to a chromosomal gene cluster shared with a plasmid of *A. mediterranea* EC615. The authors conclude that mobile genetic elements drive some of these adaptations [PMID 31964928](https://pubmed.ncbi.nlm.nih.gov/31964928/). Phenotypic variability corresponded to different competitiveness in co-culture and to geographic distribution. The authors call this "ecological microdiversity" and take it to indicate links between intraspecific diversity, microbial interactions and biogeography [PMID 31964928](https://pubmed.ncbi.nlm.nih.gov/31964928/). The evidence comes from only twelve strains, and the abstract is the only text available here.

The corpus finding that sits closest to this paper concerns *Alteromonas macleodii*. The targeted analysis of 56 genomes gave 2 pathway clusters with a silhouette of 0.738. Those clusters did not correlate with isolation environment. The twelve-strain study is consistent with the corpus's broader claim that a single species can contain meaningful metabolic and ecological variation. It also extends the corpus, because it shows strain-level niche differences in this very species. Its strain-level differences were in phenol, toluene, xylene and benzoate degradation, siderophore production and polysaccharide use, and they were linked to geography and co-culture competitiveness. The paper therefore gives a plausible reason for the corpus's marine null result. Niche-relevant variation may sit in accessory gene content, including plasmids, which pathway-completeness clustering of 80 pathways may not capture. This fits the hypothesis the hub already raises, that GapMind pathway annotations miss gene-content differences. It remains a hypothesis, because the paper did not test pathway-completeness clustering or NCBI isolation-source categories.

The paper does not address the corpus's survey-level claims. These are the median of 4 ecotypes per species across 225 species, the partial rho of 0.322 between ecotype count and pangenome openness, and the phylogenetic and sampling-depth confounders. It cannot test them with twelve strains. The paper does not contradict any corpus claim. Its evidence is a small, mechanistic strain comparison, whereas the corpus evidence is observational and correlational. Its findings also support the hub's proposed follow-up of comparing gene-content clustering with pathway clustering in marine species.

## How ecotypes are defined and how many there are

In the survey, 225 species with 50+ genomes and at least 3 variable pathways had binary pathway profiles (complete or incomplete across 80 pathways) clustered hierarchically with Jaccard distance. Each dendrogram was cut at 50% of maximum distance to set the ecotype count. [src: pathway_capability_dependency] The result was a median of 4 ecotypes per species and a maximum of 8. [src: pathway_capability_dependency, discoveries] The report states the range as 2-8 ecotypes per species. [src: pathway_capability_dependency]

Alistipes onderdonkii and Barnesiella intestinihominis had the most ecotypes, 8 each. Both are gut commensals with substantial intraspecific metabolic diversity. [src: pathway_capability_dependency, discoveries] See [[entities/alistipes-onderdonkii]], [[entities/barnesiella-intestinihominis]] and [[entities/metabolic-ecotype-clustering]].

The idea itself was proposed in the pseudomonas_carbon_ecology report, which suggested that analyzing within-species *Pseudomonas* pathway variation could reveal metabolic ecotypes, defined as subpopulations adapted to different niches. [src: pseudomonas_carbon_ecology]

The count depends on the method. A fixed 50% threshold is a simplification, and other thresholds would give other counts. The report therefore treats the median of 4 as an order-of-magnitude estimate. [src: pathway_capability_dependency]

A separate 10-species analysis used species with 50+ genomes and 15+ variable pathways. All 10 showed meaningful clustering, with silhouette scores above 0.2. The report reads this as evidence that within-species pathway heterogeneity is general. Silhouette scores ranged from 0.35 (PALSA-747 sp.) to 0.89 (*Salmonella enterica*). Some species therefore have near-perfect metabolic separation and others have softer boundaries. [src: metabolic_capability_dependency]

| Species | Genomes | Clusters | Silhouette |
|---|---|---|---|
| Salmonella enterica | 11,396 | 6 | 0.894 [src: metabolic_capability_dependency] |
| Stutzerimonas stutzeri | 149 | 2 | 0.780 [src: metabolic_capability_dependency] |
| Alteromonas macleodii | 56 | 2 | 0.738 [src: metabolic_capability_dependency] |
| Acetatifactor intestinalis | 59 | 6 | 0.657 [src: metabolic_capability_dependency] |
| Ruminococcus E sp. | 53 | 2 | 0.609 [src: metabolic_capability_dependency] |
| Phenylobacterium sp. | 51 | 2 | 0.544 [src: metabolic_capability_dependency] |
| Limivicinus sp. | 50 | 2 | 0.528 [src: metabolic_capability_dependency] |
| Pelagibacter sp. | 79 | 2 | 0.430 [src: metabolic_capability_dependency] |
| Prochlorococcus A sp. | 74 | 2 | 0.429 [src: metabolic_capability_dependency] |
| PALSA-747 sp. | 51 | 2 | 0.349 [src: metabolic_capability_dependency] |

The pathways that vary most across species are all amino acid biosynthesis pathways: valine/leucine (heterogeneity 0.60), tryptophan (0.51) and lysine/threonine (0.49). The report reads these as pathways that some populations kept and others lost. It calls this consistent with the ecological partitioning of amino acid dependencies seen by Ramoneda et al. (2023). [src: metabolic_capability_dependency] See also [[concepts/conservation-of-amino-acid-biosynthesis-pathways-across-bacteria]].

## Relation to pangenome openness

Ecotype count correlates with pangenome openness (partial rho=0.322, p=8.0e-07). [src: discoveries, pathway_capability_dependency] The raw Spearman correlation is rho=0.262 (p=6.8e-05). After controlling for genome count, which addresses the bias that more-sequenced species may yield more clusters, the partial correlation stays significant at rho=0.322 (p=8.0e-07). The report says this supports H2, that within-species metabolic variation is a real biological phenomenon linked to genome fluidity. The report interprets this to mean that species with genuinely more metabolic diversity, not just more sampled genomes, tend to have more open pangenomes. Two limits apply. Species with more genomes are more likely to show pathway variation and more ecotypes, and partial correlations mitigate this bias but do not fully remove it. [src: pathway_capability_dependency] The openness analysis also covers only species that have both pangenome statistics and ecotype results. [src: pangenome_openness] See [[concepts/pangenome-openness-and-its-correlates]] and [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

A different openness test, within-species pangenome openness against recent acquisition in the gene_function_ecological_agora project, is catalogued as an informative null. [src: gene_function_ecological_agora]

## Do ecotypes track environment?

The answer depends on the species. In *Salmonella enterica*, clusters correlated with isolation environment (χ²=1570.2, df=25, p<0.0001). Its clusters correlated strongly with clinical, food and environmental sources. The report notes that this mirrors established epidemiological serovars and is consistent with Van Rossum et al. (2020). See [[entities/salmonella-enterica]]. *Phenylobacterium* sp. also showed a significant association (χ²=12.2, df=1, p=0.0005). [src: metabolic_capability_dependency]

This **limits** any general claim. Clusters did not correlate significantly with environment in the marine *Stutzerimonas* and *Alteromonas*. The same was true for *Pelagibacter* and *Prochlorococcus*. [src: metabolic_capability_dependency] The report offers three possible explanations, none tested:
- NCBI isolation-source fields may be too coarse for marine isolates. [src: metabolic_capability_dependency]
- Clusters may track depth or nutrient zone rather than discrete source categories. [src: metabolic_capability_dependency]
- The differences may lie in gene content that GapMind pathway annotations do not capture at the relevant resolution. [src: metabolic_capability_dependency]

The third explanation fits Nowinski et al. (2023), who found that marine ecological divergence is shaped by gene content and expression, a signal pathway-level clustering may partly miss. The report also cites Tschoeke et al. (2020) and Nowinski et al. (2023) as describing marine metabolic ecotypes defined by gene-content differences. To improve the resolution of the ecotype-environment test, the report proposes supplementing NCBI isolation source with BacDive or GTDB environmental labels. [src: metabolic_capability_dependency]

A planned test of ecotypes against AlphaEarth environmental niche breadth was not executed. AlphaEarth embeddings cover only 28% of genomes (83K/293K), which would limit its sample size significantly. [src: pathway_capability_dependency]

## Tensions

- **Phylogeny versus environment.** The ecotype_analysis project found that phylogeny dominates gene content in 60.5% of species. Metabolic ecotypes may therefore partly reflect intra-species phylogeny. [src: pathway_capability_dependency] The *Salmonella* and *Phenylobacterium* environment links suggest ecological selection, but the report says phylogenetic confounding is possible without explicit correction. [src: metabolic_capability_dependency] The essential_metabolome report lists as an open question whether pathway gaps cluster by phylogeny or ecology. [src: essential_metabolome] Nucleotide composition gives a partly different picture. In 40 of 108 species (37%), GC content varied with isolation source after controlling for intra-species ANI (average nucleotide identity) clusters at FDR (false discovery rate) < 0.05. [src: gc_ecotype_ecology] Two independent definitions of environment converged on similar species sets, with 59% overlap. [src: gc_ecotype_ecology] See [[concepts/genome-gc-content-as-an-ecological-signal]] and [[concepts/phylogenetic-structure-versus-ecological-adaptation-in-gene-content-patterns]].
- **Environment labels.** Majority-vote species-level environment labels collapse within-species variation, so a "clinical" species may include environmental strains. A sensitivity analysis at 60-90% thresholds mitigates this. [src: amr_environmental_resistome] The ecotype_env_reanalysis project was framed as the first test of whether genome-level environment classification, rather than species-level manual assignment, changes the ecotype conclusion. [src: ecotype_env_reanalysis]
- **AMR (antimicrobial resistance) ecotypes.** In some species, AMR variation segregates into distinct ecotypes tied to ecological niche. [src: amr_strain_variation] See [[concepts/amr-ecotypes-and-environmental-association]].

## Open Directions

- Test whether ecotype assignments survive controlling for intra-species ANI clusters. The 60.5% phylogeny-dominance result leaves this open.
- Repeat the clustering at several dendrogram cut heights and report how ecotype counts and the openness correlation change.
- Run the unexecuted AlphaEarth niche-breadth analysis on the 28% of genomes that have embeddings.
- Re-test the marine null with BacDive or GTDB environmental labels, depth or nutrient-zone variables, and gene-content clustering alongside GapMind pathways.
- Repeat the ecotype-openness correlation with genome counts downsampled to equal depth, to separate real diversity from sampling.
- Run the proposed ecotype search on within-species *Pseudomonas* pathway variation and test whether the clusters match niche.
