---
type: "Concept"
description: "Whether genome GC content differs among isolation environments within and across species after phylogenetic control, and how it contrasts with phylogeny-dominated gene content; stops at mechanisms."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Genome GC content as an ecological signal

Genome GC content carries an ecological signal inside many bacterial species, even after phylogeny is controlled. In the project that tested it directly, about 40% of well-sampled species showed this signal. [src: gc_ecotype_ecology] Gene content behaves differently: the ecotype_analysis project reports that phylogeny dominates it. [src: gc_ecotype_ecology, ecotype_analysis] The GC evidence is observational. [src: gc_ecotype_ecology] See [[summaries/gc_ecotype_ecology__REPORT]].

## Literature Context

The candidate papers give background on GC content and habitat, mostly from comparative genomics of single taxa or genera. They do not test the within-species, phylogeny-controlled question this page asks. A broad analysis of eubacteria argues that mutator genes, especially polC and dnaE2, play dominant roles in determining GC variability [PMID 22230424](https://pubmed.ncbi.nlm.nih.gov/22230424/). That paper treats genome size, temperature, oxygen requirement and habitat as subsidiary factors, or as acting indirectly through the mutator genes. It also reports that most terrestrial, plant-associated and nitrogen-fixing bacteria are members of the dnaE1|dnaE2 group, while most aquatic bacteria are largely dnaE1|polV. It says it is unclear whether GC changes relate directly to environmental pressure [PMID 22230424](https://pubmed.ncbi.nlm.nih.gov/22230424/). Mechanisms are left to [[concepts/mechanisms-of-ecology-linked-gc-shifts]].

Habitat-linked GC differences also appear in more focused studies. Human-specific *Anaerobutyricum hallii* and *A. soehngenii* are reported to have longer genomes and lower GC content than the rest of the genus, in an analysis of 84 genomes [PMID 41109491](https://pubmed.ncbi.nlm.nih.gov/41109491/). In a metagenomic study of 44 European freshwater lakes, nutrient availability was linked to genome size, %GC and functional properties, consistent with genome streamlining under low nutrients [PMID 38881319](https://pubmed.ncbi.nlm.nih.gov/38881319/). In 1020 *Lactobacillus* genomes, the *L. delbrueckii* clade showed GC variation fivefold greater than that seen in other bacterial genera. Individual gene analyses found no consistent link between habitat adaptation and phylogenetic proximity [PMID 39900839](https://pubmed.ncbi.nlm.nih.gov/39900839/). Within one genome, the *Rhizobium leguminosarum* core is higher in G+C than the accessory component on plasmids and chromosomal islands [PMID 16640791](https://pubmed.ncbi.nlm.nih.gov/16640791/). That is a within-genome contrast, not a between-environment one. These papers are based on abstracts, and none controls for intra-species phylogeny.

The corpus's pooled comparison, which puts soil and plant categories above aquatic and host/gut categories, is consistent with this across-lineage background. It is also consistent with the mutator-gene report that terrestrial and plant-associated bacteria sit in a distinct group [PMID 22230424](https://pubmed.ncbi.nlm.nih.gov/22230424/). The corpus's pooled comparison does not control for phylogeny, so it cannot separate habitat from ancestry. The lake and *Anaerobutyricum* findings are compatible with environment-linked GC, but they operate at genus or community level [PMID 38881319](https://pubmed.ncbi.nlm.nih.gov/38881319/) [PMID 41109491](https://pubmed.ncbi.nlm.nih.gov/41109491/).

The central corpus claim extends this literature. In 108 well-sampled species, 40 (37%) show an association between GC and isolation source after ANI cluster control, with small effects (median max-minus-min 0.15%). I found no candidate paper that tests this within species with phylogenetic control, so the result is novel relative to these candidates. The *Lactobacillus* finding of no consistent habitat–phylogeny correlation in individual genes [PMID 39900839](https://pubmed.ncbi.nlm.nih.gov/39900839/) fits the corpus contrast with gene content, which is phylogeny-dominant in 60.5% of 172 species. The mutator-gene account [PMID 22230424](https://pubmed.ncbi.nlm.nih.gov/22230424/) offers a candidate mechanism for the small shifts. The corpus has not tested it, and the observational design cannot exclude hidden confounders.

## Within-species GC and isolation source

Across 108 bacterial species in the KBase Data Lakehouse pangenome, 40 species (37%) had GC variation tied to isolation source after controlling for intra-species ANI (average nucleotide identity) cluster at FDR (false discovery rate) < 0.05. Each species had at least 50 quality-filtered genomes. A second environment definition, an independent AlphaEarth PC, gave 53 significant species of 131 tested (40%). Of 17 species testable under both definitions, 10 (59%) were significant in both. The report concludes that within-species GC carries an ecological signal in about 40% of well-sampled species. [src: gc_ecotype_ecology]

The effects are small. Typical max-minus-min mean GC across categories is 0.1–0.9%, reproducible across two environment definitions and three phylogenetic-control definitions. Across significant species, the max-minus-min mean GC across categories had median 0.15% (IQR 0.09 – 0.30%, max 0.88%). This is well below the roughly 30% across-species GC range, but the report calls it biologically meaningful. It describes the effects as small in absolute terms compared with that range, yet statistically robust and reproducible. Across the 40 significant species, the partial R² of isolation category given ANI cluster has median 12.3% (IQR 4.3–22.7%). [src: gc_ecotype_ecology]

The report says the signal is spread across taxa and habitats, not concentrated in one clade. It is clearest in ecotype-spanning species such as Vibrio parahaemolyticus, Burkholderia vietnamiensis, Klebsiella quasipneumoniae, Lactiplantibacillus plantarum and Bacillus anthracis. [src: gc_ecotype_ecology]

### Pooled GC by environment

Pooled across species, mean GC falls from soil and plant environments to aquatic ones to host and gut ones. The report calls this the expected pattern and treats it as a positive control for its environment categories. [src: gc_ecotype_ecology]

| Environment | Mean GC (%) | Genomes |
|---|---|---|
| plant_microbiome | 60.9 | 384 [src: gc_ecotype_ecology] |
| plant_host | 56.2 | 5,919 [src: gc_ecotype_ecology] |
| soil | 55.0 | 9,087 [src: gc_ecotype_ecology] |
| freshwater | 53.3 | 9,315 [src: gc_ecotype_ecology] |
| wastewater | 52.2 | 3,648 [src: gc_ecotype_ecology] |
| extreme | 50.2 | 724 [src: gc_ecotype_ecology] |
| marine | 48.7 | 4,974 [src: gc_ecotype_ecology] |
| human_clinical | 48.1 | 57,950 [src: gc_ecotype_ecology] |
| animal_host | 46.9 | 9,718 [src: gc_ecotype_ecology] |
| gut_environmental | 46.0 | 17,152 [src: gc_ecotype_ecology] |
| food | 41.8 | 6,679 [src: gc_ecotype_ecology] |

### Strongest species effects

The table gives, for the species with the strongest isolation-category effects, n genomes, ANI clusters, categories, mean GC, partial R² of isolation category given ANI cluster, max-min GC (%) and q-value. [src: gc_ecotype_ecology]

| Species | n | ANI clusters | Categories | Mean GC | Partial R² | Max-min GC | q |
|---|---|---|---|---|---|---|---|
| Aeromonas veronii | 122 | 87 | gut, clinical, freshwater, animal | 58.7 | 64% | 0.28 | 5.4e-08 [src: gc_ecotype_ecology] |
| Citrobacter braakii | 84 | 22 | wastewater, clinical, food, plant | 52.1 | 59% | 0.43 | 2.1e-10 [src: gc_ecotype_ecology] |
| Mediterraneibacter faecis | 67 | 37 | gut, clinical | 40.7 | 30% | 0.06 | 5.8e-03 [src: gc_ecotype_ecology] |
| Sarcina perfringens | 104 | 44 | gut, clinical, animal, food | 28.2 | 28% | 0.21 | 1.2e-03 [src: gc_ecotype_ecology] |
| Escherichia fergusonii | 93 | 28 | animal, gut | 49.8 | 27% | 0.13 | 5.6e-05 [src: gc_ecotype_ecology] |
| Enterococcus B hirae | 50 | 12 | gut, clinical, food | 36.8 | 27% | 0.11 | 1.3e-02 [src: gc_ecotype_ecology] |
| Listeria monocytogenes_C | 72 | 36 | soil, animal | 38.0 | 26% | 0.09 | 5.8e-03 [src: gc_ecotype_ecology] |
| Burkholderia vietnamiensis | 101 | 12 | clinical, soil, plant | 67.0 | 23% | 0.36 | 6.1e-05 [src: gc_ecotype_ecology] |
| Enterococcus B faecium | 1633 | 2 | clinical, gut, animal, food, ww, fw | 37.8 | 23% | 0.35 | 3.1e-89 [src: gc_ecotype_ecology] |
| Vibrio parahaemolyticus | 999 | 346 | clinical, animal, gut, food, fw, marine | 45.3 | 23% | 0.36 | 1.3e-32 [src: gc_ecotype_ecology] |
| Klebsiella quasipneumoniae | 400 | 6 | clinical, gut, food, ww, marine | 57.7 | 23% | 0.88 | 1.7e-19 [src: gc_ecotype_ecology] |
| Streptococcus thermophilus | 135 | 5 | food, clinical | 39.0 | 22% | 0.30 | 1.4e-07 [src: gc_ecotype_ecology] |
| Dorea formicigenerans | 63 | 35 | gut, clinical | 40.8 | 20% | 0.13 | 4.5e-02 [src: gc_ecotype_ecology] |
| Cronobacter sakazakii | 181 | 38 | food, clinical, gut | 56.9 | 19% | 0.18 | 2.7e-06 [src: gc_ecotype_ecology] |
| Leuconostoc mesenteroides | 66 | 6 | food, marine | 37.8 | 17% | 0.02 | 4.7e-03 [src: gc_ecotype_ecology] |

### Two case studies

The report identifies Vibrio parahaemolyticus as its cleanest case: 999 genomes across 6 categories, 346 ANI clusters, partial R² = 22.8%, max-min GC = 0.36%, q = 1.3e-32. [src: gc_ecotype_ecology]

The Burkholderia vietnamiensis dataset has 101 quality-passing genomes across human_clinical, soil, and plant_host, with at least 10 in each category. It has 12 ANI clusters, which the report describes as meaningful phylogenetic resolution. Isolation category given ANI cluster gives partial R² = 23.4%, q = 6.1e-05, and max-min mean GC = 0.36%. The independent AlphaEarth analysis gives r = -0.60, p = 3.2e-07, FDR < 0.05. [src: gc_ecotype_ecology]

## Robustness checks

The signal survives several controls, according to the report. Shuffling isolation labels within species 200 times retained 39 of 40 species at empirical p < 0.05 and 29 of 40 at p < 0.01. Replacing the ANI cluster with continuous PCoA (principal coordinates analysis) axes of branch distances kept 32 of 39 testable species (82%) significant. The report reads this as showing the cluster definition did not drive the result. Adding latitude and longitude kept 12 of 16 testable species (75%) significant, so the effect is not just geographic structure. [src: gc_ecotype_ecology]

## Contrast with gene content

Gene content gives a different picture. The `ecotype_analysis` project found phylogeny dominant for gene-content similarity in 60.5% of 172 species. [src: gc_ecotype_ecology] Another report cites this finding and, because of it, checks all correlations within GTDB genera. [src: pathway_capability_dependency] The ecotype_analysis project interpreted this as vertical inheritance dominating the gene-content signal. It also saw this as consistent with work showing that clonal ancestry shapes genome-wide variation more than niche. It related weak environmental gene-content effects to the argument that horizontal gene transfer shapes population structure at specific loci, not genome-wide. [src: ecotype_analysis] The AMR (antimicrobial resistance) report finds that 20 of 141 families show within-family environment effects, which it reads as ecology acting independently of phylogeny. [src: amr_environmental_resistome] In plant-associated gene enrichment, attenuation from Fisher OR (odds ratio) to phylogenetically controlled OR (e.g., COG3569: 8.92→6.01) indicates partial phylogenetic confounding, because plant-associated species cluster taxonomically. The report states that substantial ecological signal persists after correction. [src: plant_microbiome_ecotypes] At genus level, metal-gene KO (KEGG ortholog) density negatively predicts niche breadth across 1,574 genera, surviving correction for GC content, with PGLS (phylogenetic generalized least squares) λ = 0.757. [src: comprehensive_metal_ecology] The pangenome openness report's null result suggests that the open/closed distinction describes gene content variability but does not predict its ecological versus phylogenetic drivers. [src: pangenome_openness] See [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]] and [[concepts/phylogenetic-signal-of-gene-content-and-traits]].

The GC report says nucleotide composition tells a partly different story. In a non-trivial fraction of species, environment leaves a residual GC signature once phylogeny is removed. Nucleotide composition therefore looks more environment-responsive within species than gene presence/absence. The report offers a hypothesis for the difference. Gene presence/absence may be a "loud" event with a large fitness cost or gain. GC may be a "quiet" continuous trait that responds to ongoing micro-selection. It reads the small shifts as consistent with fine-grained selective or mutational pressure, not ancestral inheritance. [src: gc_ecotype_ecology] For mechanisms, see [[concepts/mechanisms-of-ecology-linked-gc-shifts]].

## Tensions

- The GC analysis finds an environment signal after phylogenetic control in about 40% of species. [src: gc_ecotype_ecology] The gene-content analysis finds phylogeny dominant in 60.5% of 172 species. [src: gc_ecotype_ecology] The GC report treats these as a partly different story, not a direct contradiction. [src: gc_ecotype_ecology]
- The report sees the species with the largest GC effects as spanning niches that differ in recombination rate and likely oxidative environment. These are soil/plant (high recombination, aerobic) versus gut/clinical (lower recombination, partly anaerobic). [src: gc_ecotype_ecology] Separately, a gene-content report warns that ecotypes may be within-species phylogenetic substructure. Without core-genome-tree controls, it cannot separate adaptive ecotypes from demographic subpopulations. [src: ecotype_functional_differentiation]

## Caveats

- The GC result is associational and observational. Without strain-replicate transplant experiments, hidden confounders such as geographic sampling bias correlated with isolation source cannot be excluded. [src: gc_ecotype_ecology]
- The permutation null rules out random label associations within species, but not all confounders. [src: gc_ecotype_ecology]
- The geographic check covered only the 16 species with at least 30 geo-bearing genomes. [src: gc_ecotype_ecology]

## Open Directions

- Rerun the GC test with core-genome-tree controls inside species, as the gene-content ecotype caveat suggests. This would show whether GC ecotypes are demographic substructure.
- Test GC and gene-content ecotypes on the same species and genomes. This would show whether the ~40% of species with a GC signal overlap the species where gene content is phylogeny-dominated.
- Repeat the geographic sensitivity analysis for the species too sparsely georeferenced to be tested. This would address the sampling-bias confounder.
- Check whether species with large GC effects differ in recombination rate between soil/plant and gut/clinical genomes. This would test the recombination-and-oxidation hypothesis.
