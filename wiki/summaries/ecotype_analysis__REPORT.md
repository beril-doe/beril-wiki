---
type: "Summary"
description: "Summary of the project Ecotype Correlation Analysis."
doc_type: "short"
full_text: "sources/ecotype_analysis__REPORT.md"
---
# Ecotype Correlation Analysis

The Ecotype Correlation Analysis asked whether environmental similarity or phylogenetic relatedness better predicts gene-content similarity across bacterial species. It analysed 172 species with sufficient environmental and phylogenetic data. Its main answer is that phylogenetic history is usually the stronger predictor. The report lists caveats about environmental data quality. [src: ecotype_analysis] See [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]] for the wider question.

## Key Findings

### Phylogeny usually dominates

Phylogeny outweighed environment in most species. The median partial correlation was 0.0025 for environment and 0.0143 for phylogeny. Phylogeny dominated in 60.5% of species and environment dominated in 39.5%. The report concludes that for most bacterial species, phylogenetic history is a stronger predictor of gene content than environmental similarity. [src: ecotype_analysis] The method is described on [[entities/partial-correlation-of-environment-and-gene-content-distance]].

### Few species show a significant environment effect

A significant positive environment effect (p<0.05) appeared in 12 species (7.0%). A significant negative effect appeared in 4 species (2.3%). No significant environment effect appeared in 156 species (90.7%). [src: ecotype_analysis]

The report also tested whether free-living "environmental" bacteria, where latitude and longitude are meaningful, show stronger environment effects than host-associated bacteria. It found no significant difference (p=0.66). [src: ecotype_analysis]

### Interpretation offered by the report

These are the report's explanations, not measurements. It suggests that vertical inheritance dominates the gene-content signal. It also hypothesizes that environmental adaptation may act on specific gene subsets rather than the whole genome. It suggests that AlphaEarth embeddings may not fully capture ecologically relevant environmental variation. [src: ecotype_analysis] See [[entities/alphaearth-environmental-embeddings]].

The report treats the phylogenetic dominance as consistent with Garud et al. (2019) and Shapiro et al. (2012). It describes those studies as showing that clonal ancestry shapes genome-wide variation more than ecological niche. It relates the weak environmental effects to Polz et al. (2013). It describes that work as arguing that horizontal gene transfer shapes population structure at specific loci rather than genome-wide. [src: ecotype_analysis]

## Data and Methods

The analysis queried the `kbase_ke_pangenome` database [src: ecotype_analysis] ([[entities/kbase-ke-pangenome]]). The tables used were:

- `alphaearth_embeddings`, which gave environmental embeddings for geographic coordinates. [src: ecotype_analysis]
- `genome`, which gave genome metadata and taxonomy. [src: ecotype_analysis]
- `ncbi_env`, which gave NCBI environmental and isolation-source metadata. [src: ecotype_analysis]
- `pangenome`, which gave pangenome composition per species. [src: ecotype_analysis]
- `gene_cluster`, which gave gene-cluster presence/absence profiles. [src: ecotype_analysis]

A generated dataset, target_genomes_expanded.csv, holds 13,381 genomes across 224 species with metadata. The report lists per-species ANI (average nucleotide identity) distance matrices and per-species gene-cluster profiles. [src: ecotype_analysis]

## Caveats and Open Work

- AlphaEarth embeddings have only 28.4% genome coverage, which limits the environmental signal. [src: ecotype_analysis]
- Geographic coordinates from NCBI metadata are often missing or imprecise, which reduces the quality of environmental associations. [src: ecotype_analysis]
- Host-associated organisms have less meaningful latitude and longitude, because the coordinates reflect the collection site rather than the organism's microenvironment. [src: ecotype_analysis]
- Partial correlations assume linear relationships between distance matrices and may miss nonlinear ecological effects. [src: ecotype_analysis]

The report proposes three next analyses:

- Test whether specific COG (clusters of orthologous groups) categories, such as V-Defense and L-Mobile, show stronger environment effects. [src: ecotype_analysis]
- Try alternative embedding distance metrics, or use environmental metadata directly. [src: ecotype_analysis]
- For species with identified ecotypes, compare gene content between ecotype clusters. [src: ecotype_analysis]

## Slots Into

- [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]]: phylogeny dominated in 60.5% of species and environment in 39.5%. [src: ecotype_analysis]
- [[concepts/phylogenetic-structure-versus-ecological-adaptation-in-gene-content-patterns]]: the report reads the result as vertical inheritance dominating, with environmental adaptation possibly confined to gene subsets. [src: ecotype_analysis]
- [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]]: the 28.4% embedding coverage and imprecise coordinates limit the environmental signal. [src: ecotype_analysis]
