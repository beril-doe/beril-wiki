---
type: "Concept"
description: "Which COG categories, including defense (V) and replication/repair or mobile-element (L), differ between within-species gene-content ecotypes; stops at hypotheses on phage and gene transfer."
sources: ["summaries/cog_analysis__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
aliases: ["Defense and mobile-element gene content as drivers of ecotype differences", "Functional differentiation of gene-content ecotypes across COG categories"]
---
# Functional category differences between gene-content ecotypes

Within species, gene-content ecotypes differ in many COG (clusters of orthologous groups) categories, and adaptive categories shift more than housekeeping ones. The evidence comes mostly from one report, ecotype_functional_differentiation, which covers 12 species. It is statistically strong but biologically modest in size. Defense (V) and replication/repair or mobile-element (L) categories stand out, and the phage and gene-transfer explanations are hypotheses. [src: ecotype_functional_differentiation] A separate ENIGMA report also finds guild-specific COG profiles, with the largest differences in L and M (cell wall/membrane biogenesis). [src: genotype_to_phenotype_enigma] See [[summaries/ecotype_functional_differentiation__REPORT]] and [[entities/clusters-of-orthologous-groups-functional-categories]].

## Literature Context

The candidate papers show that functional differences between related bacterial populations are often concentrated in categories tied to environmental interaction. In marine Actinobacteria, 75% of the species-specific genes of Salinispora tropica and Salinispora arenicola sit in 21 genomic islands. Secondary metabolism is the major functional category separating the two species, at 8.8% and 10.9% of genes [PMID 19474814](https://pubmed.ncbi.nlm.nih.gov/19474814/). In Rhizobium leguminosarum, a pangenome analysis found transport, metabolism and regulatory categories over-represented on extrachromosomal replicons. Transcriptomic stress responses involved those replicons substantially, and the differentially expressed genes were enriched in amino acid and carbohydrate metabolism [PMID 39519284](https://pubmed.ncbi.nlm.nih.gov/39519284/). In 595 Salmonella Typhimurium genomes, accessory genome size differed across host sources, and so did the functional categories targeted by positive selection in the core genome [PMID 42971789](https://pubmed.ncbi.nlm.nih.gov/42971789/).

Across community-level studies, functional categories also differ in how much they vary. Among bacterial communities and 28,000 randomly sampled GTDB genomes, categories mediating environmental and microbe-to-microbe interactions showed the highest dissimilarity. Genetic information processing showed the lowest [PMID 42260652](https://pubmed.ncbi.nlm.nih.gov/42260652/). In soils, gene abundances shifted coherently with pH, for example cation efflux pumps in acidic soils and transporters in high-pH soils [PMID 28679747](https://pubmed.ncbi.nlm.nih.gov/28679747/). The Loktak Phumdi metagenome study reported 12 functional categories exclusive to that habitat compared with other freshwater habitats [PMID 27842027](https://pubmed.ncbi.nlm.nih.gov/27842027/). These are metagenomic or interspecies contrasts, not within-species gene-content ecotypes.

The corpus's main pattern is that adaptive COG categories shift about 2.1x more in magnitude than housekeeping ones, and that housekeeping categories also differ in most species. This is consistent with the literature. The prominence of E, G, P, M and V matches the environmental-interaction categories that vary most in [PMID 42260652](https://pubmed.ncbi.nlm.nih.gov/42260652/). It also matches the metabolism and transport enrichment in [PMID 39519284](https://pubmed.ncbi.nlm.nih.gov/39519284/) and the pH-linked transport and efflux signals in [PMID 28679747](https://pubmed.ncbi.nlm.nih.gov/28679747/). The low differentiation of information-processing categories such as J agrees directionally with the low dissimilarity of genetic information processing in [PMID 42260652](https://pubmed.ncbi.nlm.nih.gov/42260652/).

The corpus extends this work by testing the contrast within ecotypes across 12 species. Most candidate studies compare species, habitats or host sources, or examine a single lineage. The corpus's reading of its 2.1x ratio as selection on top of a drift baseline is an interpretation, not a test. [PMID 42260652](https://pubmed.ncbi.nlm.nih.gov/42260652/) used a GTDB null model to infer functional selection, and the corpus has no comparable null.

One candidate adds caution. In 44 Acetobacteraceae isolates, free-living and Drosophila-associated bacteria were not enriched for different gene sets or predicted-function categories. Habitat cycling was proposed to prevent differentiation in wild populations [PMID 28667798](https://pubmed.ncbi.nlm.nih.gov/28667798/). This is a null result for one family. It suggests that category-level differences need not track habitat, which fits the hub's small effect sizes and low mean silhouette score of 0.215. It also supports the open direction of linking clusters to isolation source.

## How ecotypes were defined and tested

PCA (principal component analysis) plus KMeans clustering of auxiliary gene presence/absence matrices found valid gene-content ecotypes in 12 of 15 sampled species (80%). Species averaged 3.7 ecotypes (range 2–6), with mean silhouette score 0.215 and median 0.174. The report assigned 1,820 genomes to ecotypes across 12 species, which it describes as spanning 6 phyla (Bacillota, Pseudomonadota, Actinomycetota, Bacteroidota). Chi-square and Fisher's exact tests found 170 of 257 species x COG tests (66.1%) significant after BH-FDR (Benjamini-Hochberg false discovery rate) correction at q < 0.05. [src: ecotype_functional_differentiation] Composite multi-letter COG categories were counted once per gene, not split. [src: cog_analysis] All 12 species had at least one significantly differentiated category, which the report reads as rejecting functionally random variation. The report interprets the result as a general feature of bacterial pangenomes, consistent with ecotype_analysis of 172 species. [src: ecotype_functional_differentiation]

Metabolic ecotypes defined by gene-content differences have also been described in marine bacteria. One report cites Tschoeke et al. (2020), on the Prochlorococcus collective, and Nowinski et al. (2023) as consistent with its pathway-based clustering. [src: metabolic_capability_dependency] See [[concepts/within-species-metabolic-ecotypes-from-pathway-variation]].

## Which categories differ

The thirteen categories in the table each differed in 8 to 11 of 12 species. [src: ecotype_functional_differentiation] The table gives species with a significant test, out of 12, and the mean effect for each category.

| COG | Name | Significant | Mean effect | Class |
|---|---|---|---|---|
| E | Amino acid metabolism | 11/12 [src: ecotype_functional_differentiation] | 0.0120 | Adaptive |
| S | Unknown function | 11/12 [src: ecotype_functional_differentiation] | 0.0392 | Other |
| V | Defense | 11/12 [src: ecotype_functional_differentiation] | 0.0078 | Adaptive |
| G | Carbohydrate metabolism | 10/12 [src: ecotype_functional_differentiation] | 0.0176 | Adaptive |
| M | Cell wall | 9/12 [src: ecotype_functional_differentiation] | 0.0155 | Adaptive |
| L | Replication/repair | 9/12 [src: ecotype_functional_differentiation] | 0.0337 | Other |
| C | Energy production | 9/12 [src: ecotype_functional_differentiation] | 0.0095 | Housekeeping |
| P | Inorganic ion transport | 9/12 [src: ecotype_functional_differentiation] | 0.0170 | Adaptive |
| Q | Secondary metabolites | 9/12 [src: ecotype_functional_differentiation] | 0.0112 | Adaptive |
| K | Transcription | 8/12 [src: ecotype_functional_differentiation] | 0.0141 | Adaptive |
| J | Translation | 8/12 [src: ecotype_functional_differentiation] | 0.0051 | Housekeeping |
| F | Nucleotide metabolism | 8/12 [src: ecotype_functional_differentiation] | 0.0041 | Housekeeping |
| H | Coenzyme metabolism | 8/12 [src: ecotype_functional_differentiation] | 0.0069 | Housekeeping |

The least differentiated categories were A (RNA processing, 1/9 tests), B (chromatin, 1/8) and Z (cytoskeleton, 2/6). S and L had the two largest mean effects: S 0.039 in 11/12 species and L 0.034 in 9/12 species. [src: ecotype_functional_differentiation]

## Adaptive versus housekeeping categories

The report's hypothesis H1 predicted that adaptive categories (V, P, G, E, Q, M, K) would differentiate more than housekeeping categories (J, F, H, C). It describes the result as partial support. The significance rate was 79.8% (67/84) for adaptive categories and 68.8% (33/48) for housekeeping, a ratio of 1.16x. The report calls this difference modest because housekeeping categories also differentiate in most species. Mean effect size was 0.0136 for adaptive versus 0.0064 for housekeeping, a ratio of 2.13x. The report gives the magnitude difference as 2.1x, with one-sided Mann-Whitney U p = 2.53 x 10^-6. It concludes that ecotypes differ in both kinds of function, with larger proportional shifts in adaptive ones. It reads the effect-size ratio as selection acting on a drift baseline, because pure drift would give uniform differentiation. It also sees systematic differences in environmental-interaction functions as consistent with niche-specific selection. [src: ecotype_functional_differentiation]

The report places this within a gradient from housekeeping core genes to adaptive and defense accessory genes. It says the gradient matches single-species studies of Pasteurella multocida, Lactococcus garvieae, Mycobacterium bovis and Lysinibacillus boronitolerans. Its stated contribution is showing the pattern within ecotypes across 12 diverse species at once. It also claims the first systematic multi-species analysis of COG differentiation between gene-content ecotypes on the KBase Data Lakehouse pangenome database. It extends earlier findings that P (9/12 species) and S (11/12 species, largest effect) are among the most differentiated categories, which came from a single deep-sea species. [src: ecotype_functional_differentiation]

## Defense (V) and mobile-element (L) content

V differentiated ecotypes in 11/12 species (91.7%). [src: ecotype_functional_differentiation] The cog_analysis digest reports that novel or singleton genes carry V enrichment of +2.83% with 100% consistency. [src: discoveries] The ecotype report links the prominent L signal to this "two-speed genome" pattern, where novel genes were enriched in L (+10.88%) and V (+2.83%) relative to core genes. Category L includes transposases, integrases and mobile genetic element machinery. The report calls the large L effect consistent with Gao et al. (2025), who found source-specific L enrichment in Cronobacter sakazakii pangenomes. [src: ecotype_functional_differentiation] In ENIGMA guild comparisons, L was also among the categories with the largest differences. [src: genotype_to_phenotype_enigma] See also [[entities/cog-category-l-replication-recombination-and-repair]] and [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]].

### Hypotheses on phage and gene transfer

These explanations are proposals, not tests. The report relates V dominance (11/12 species) to defense islands co-localized with mobile genetic elements, described by Millman et al. (2022). It hypothesizes that ecotypes experience different phage selection pressures, which drive different defense repertoires. It attributes variation in mobile-element content to these elements acting as vehicles of horizontal gene transfer. [src: ecotype_functional_differentiation] See [[concepts/defense-system-co-occurrence-syndromes-and-defense-islands]].

A plant-microbiome report offers a scale-dependent hypothesis for mobilome findings. At the genome level, plant-adapted strains may shed mobile elements as beneficial functions stabilize into the core genome, consistent with a 64.6% core fraction for PGP (plant growth promoting) genes. At the genus level, accessory-element diversity across strains may inflate the aggregate mobilome count. [src: plant_microbiome_ecotypes]

## Caveats

The effect sizes are small. The largest, S at 0.039 and L at 0.034, are about 3–4 percentage points in COG proportions. The report calls them biologically modest, with significance driven by large sample sizes. The significance-rate gap between adaptive and housekeeping categories is also modest. The category with the largest mean effect, S, is of unknown function. [src: ecotype_functional_differentiation] A separate report also describes differences across KO (KEGG ortholog) categories in acquisition depth as small. [src: gene_function_ecological_agora] See [[concepts/unknown-function-genes-in-niche-differentiated-accessory-genomes]].

## Tensions

- The ecotype_analysis project found phylogeny dominates within-species gene-content similarity. The gc_ecotype_ecology report finds that, for a non-trivial fraction of species, environment leaves a residual signature on GC after phylogeny is removed. [src: gc_ecotype_ecology] It reads nucleotide composition as more environment-responsive than gene presence/absence. [src: gc_ecotype_ecology] It hypothesizes that gene presence/absence is a "loud" event of large fitness cost or gain, while GC is a quiet continuous trait under ongoing micro-selection. [src: gc_ecotype_ecology] See [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]].
- All 12 species had at least one differentiated category, yet the report calls the effects modest. [src: ecotype_functional_differentiation]

## Proposed follow-up in the source reports

Earlier reports proposed testing whether specific COG categories, such as V-Defense and L-Mobile, show stronger environment effects. [src: ecotype_analysis] One of them hypothesizes that environment may act on specific functional categories, such as transport and secondary metabolism, rather than on whole-genome Jaccard distance, and proposes testing gene subsets. [src: ecotype_env_reanalysis] They also proposed comparing gene content between ecotype clusters for species with identified ecotypes. [src: ecotype_analysis]

## Open Directions

- Test whether V and L show stronger environment effects than whole-genome distance. This would tell whether environment acts on functional subsets.
- Compare gene content between ecotype clusters, including mobile-element and defense-island co-localization. This would test the phage-selection hypothesis directly.
- Test the scale-dependent mobilome hypothesis by comparing L content at genome and genus level within the same species. This would show whether strain-level shedding and genus-level inflation coexist.
- Repeat the adaptive-versus-housekeeping comparison with composite COG categories split rather than counted once. This would show whether the result depends on that choice.
- Resolve the unknown-function (S) signal by annotating the genes behind it, since S has the largest effect.
