---
type: "Summary"
description: "Summary of the project AlphaEarth Embeddings, Geography & Environment Explorer."
doc_type: "short"
full_text: "sources/env_embedding_explorer__REPORT.md"
---
# AlphaEarth Embeddings, Geography & Environment Explorer

This page summarises the project AlphaEarth Embeddings, Geography & Environment Explorer. Across 50,000 sampled genome pairs with good-quality coordinates, AlphaEarth embedding distance rises monotonically with geographic distance. The rise is much steeper for environmental samples (3.4x ratio) than for human-associated ones (2.0x ratio). The distance findings combine a pair-level monotonic relationship with binned mean distances and pair counts. The report describes itself as the first systematic characterization of the AlphaEarth embedding space in the KBase Data Lakehouse. [src: env_embedding_explorer] See [[entities/alphaearth-environmental-embeddings]] and [[concepts/distance-decay-of-environmental-embeddings-with-geographic-distance]].

## Key Findings

### What the embeddings are
AlphaEarth embeddings encode geographic and environmental context derived from satellite imagery at each genome's sampling location. The 64 dimensions A00–A63 have values in [-0.544, 0.544], mean near zero (-0.008), and mean standard deviation 0.109. They span 135 phyla and 15,046 species. They also span the full global extent, from latitude -85 to +84 and longitude -178 to +180. The embeddings come from the kbase_ke_pangenome.alphaearth_embeddings_all_years table, which supplies 64-dim embeddings, cleaned lat/lon and taxonomy. Environment metadata come from the kbase_ke_pangenome.ncbi_env table in EAV format. [src: env_embedding_explorer] See [[entities/kbase-ke-pangenome]].

### Embedding distance rises with geographic distance
Across 50,000 sampled genome pairs with good-quality coordinates, embedding cosine distance rises monotonically with geographic distance. The relationship is strongest below 2,000 km and plateaus above 5,000 km. The report suggests the embeddings capture spatially autocorrelated local climate, vegetation and land use. It reads the plateau above ~5,000 km as showing that the embeddings capture environmental features such as land use and vegetation more than raw distance. It reads the strong correlation as confirming spatially varying features, likely climate, land use, vegetation type and urban/rural character. [src: env_embedding_explorer] Mean cosine distance by distance bin:

| Distance | Mean cosine distance | Pairs |
|---|---|---|
| <100 km | 0.41 | 231 [src: env_embedding_explorer] |
| 100–500 km | 0.51 | 1,058 [src: env_embedding_explorer] |
| 500–1K km | 0.56 | 2,016 [src: env_embedding_explorer] |
| 1K–2K km | 0.66 | 3,779 [src: env_embedding_explorer] |
| 2K–5K km | 0.78 | 5,824 [src: env_embedding_explorer] |
| 5K–10K km | 0.80 | 20,935 [src: env_embedding_explorer] |
| 10K–20K km | 0.82 | 16,107 [src: env_embedding_explorer] |

### Environmental and human-associated samples differ
For environmental samples (Soil, Marine, Freshwater, Extreme, Plant), mean distance rises from 0.27 below 100 km to 0.90 beyond 10,000 km, a 3.4x ratio. For human-associated samples the gradient is flatter, from 0.37 to 0.75, a 2.0x ratio. The report attributes this to hospitals and clinics worldwide sharing similar urban satellite imagery. The pooled curve has a 2.0x ratio. It blends the two signals and is dominated by the 38% human-associated fraction. The stratified analysis indicates the signal is driven mainly by natural environments, not urban settings. The report concludes the embeddings are most informative for environmental microbiology samples and least informative for clinical isolates. [src: env_embedding_explorer]

### Interpretation against biogeography literature
The report treats its geographic distance–embedding distance relationship as a form of distance-decay, a biogeographic pattern in which community similarity decreases with geographic distance. [src: env_embedding_explorer] See [[entities/distance-decay]]. It cites outside work as context, not as its own result:
- Pearman et al. (2024) found macroalgal microbiome composition responds mainly to environmental variation rather than geographic separation. [src: env_embedding_explorer] The report views its stronger decay in environmental samples than human-associated ones as consistent with environmental selection. [src: env_embedding_explorer]
- Liu et al. (2022) found metal contamination explained more mining-soil fungal community variation (4.16%) than geographic distance (1.21%). [src: env_embedding_explorer]
- Zhang et al. (2022) found similar distance-decay patterns but different mechanisms in rare and abundant bacterial subcommunities. [src: env_embedding_explorer] The report reads weaker decay in human-associated samples as echoing the idea that dispersal limitation gives stronger geographic patterns than deterministic selection alone. [src: env_embedding_explorer]
- Wang et al. (2024) showed aridity shapes distinct soil bacterial biogeographic patterns, with higher similarity-distance decay rates across environmental gradients. [src: env_embedding_explorer]

### Composition of the embedding subset
The embeddings table covers 83,287 genomes, 28.4% of the 293,059 in the pangenome database. Of these, 79,449 have valid embeddings in all 64 dimensions. The other 3,838 have NaN (not a number) in at least one dimension. Human-associated sources make up 38% of the genomes [src: env_embedding_explorer]:
- Human clinical: 16,390 genomes (20%). [src: env_embedding_explorer]
- Human gut: 13,466 genomes (16%). [src: env_embedding_explorer]
- Human other: 1,669 genomes (2%). [src: env_embedding_explorer]
- Soil: 6,073 genomes (7%). [src: env_embedding_explorer]
- Marine: 5,850 genomes (7%). [src: env_embedding_explorer]
- Freshwater: 5,840 genomes (7%). [src: env_embedding_explorer]

The report attributes the clinical dominance to NCBI's pathogen-sequencing bias. Clinical isolates tend to have good geographic metadata from epidemiological tracking. It cites Saha et al., 2023 for public genome databases being heavily skewed toward pathogens and clinical isolates. It states that this bias is known but had not been quantified for satellite-derived environmental embeddings. [src: env_embedding_explorer] See [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].

### Link to ecotype analysis
The earlier ecotype_analysis project found AlphaEarth-based environment similarity to be a weak predictor of gene content, with median partial correlation 0.0025. It also found that phylogeny dominates over environment. The report hypothesizes that clinical bias may partly explain the weak signal. If 38% of compared genomes come from interchangeable hospital environments, the relationship would be diluted. It proposes that repeating the analysis on environmental samples could reveal a stronger signal. [src: env_embedding_explorer] See [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]].

### Embedding structure
UMAP (uniform manifold approximation and projection) reduction of the embeddings to 2D shows substantial structure. DBSCAN finds 320 clusters. Many clusters are dominated by a single environment category. Rare types (Air, Extreme, Plant) concentrate in a few clusters. Human gut and Human clinical span many clusters, likely reflecting geographic sub-structure. Coloring by phylum shows some taxonomic clustering. This is partly confounded with environment, since Campylobacterota are predominantly gut-associated. [src: env_embedding_explorer]

### Environment metadata and categories
Among the embedding genomes, metadata coverage varies widely:

| Field | Genomes | Coverage |
|---|---|---|
| Cleaned lat/lon | 83,286 | 100.0% [src: env_embedding_explorer] |
| geo_loc_name | 83,270 | 100.0% [src: env_embedding_explorer] |
| isolation_source | 76,295 | 91.6% [src: env_embedding_explorer] |
| host | 53,091 | 63.7% [src: env_embedding_explorer] |
| env_broad_scale | 34,800 | 41.8% [src: env_embedding_explorer] |
| env_local_scale | 31,541 | 37.9% [src: env_embedding_explorer] |
| env_medium | 31,483 | 37.8% [src: env_embedding_explorer] |

The NCBI ncbi_env table has 334 distinct harmonized attribute names across 4.1M rows. The most populated are collection_date (273K genomes), geo_loc_name (272K) and isolation_source (245K). [src: env_embedding_explorer] See [[entities/ncbi-env-environmental-metadata]].

The report mapped 5,774 unique isolation_source values to 12 broad categories by keyword matching. The mapping captures 71% of genomes with a label. Another 17% remain Other and 12.5% are Unknown, meaning isolation_source is missing or null. The Other class includes site-specific labels such as "Aspo HRL" and "Olkiluoto", generic terms ("water", "bodily fluid"), and clinical sites the keywords miss. The report gives 13,944 genomes (17%) in this class. Aspo HRL and Olkiluoto are underground research labs. The env_broad_scale ENVO (Environment Ontology) field is cleaner but covers only 42% of genomes. Many of its values are bare ENVO IDs (identifiers) or generic terms such as "not applicable" and "missing". Where available, structured terms such as "marine biome [ENVO:00000447]" give standardized categories. [src: env_embedding_explorer] See [[concepts/harmonizing-free-text-isolation-source-and-environment-metadata]].

### Coordinate quality
The data have 11,765 unique coordinate locations across 83,286 genomes with lat/lon. [src: env_embedding_explorer] The quality classes are:
- Good: 50,109 genomes (60.2%). [src: env_embedding_explorer]
- Suspicious cluster: 30,469 genomes (36.6%). [src: env_embedding_explorer]
- Low precision (integer degrees): 2,708 genomes (3.3%). [src: env_embedding_explorer]

The heuristic flags 30,469 genomes (36.6%) at shared coordinates with more than 50 genomes and more than 10 species as possible institutional addresses. The report provides this as a QC (quality control) framework with known limitations. Several flagged locations are legitimate field research sites [src: env_embedding_explorer]:
- Rifle, CO (39.54, -107.78) has 1,883 genomes and is a DOE IFRC groundwater research site. [src: env_embedding_explorer]
- Saanich Inlet, BC (48.36, -123.30) has 1,529 genomes and is an oceanographic O2-minimum zone. [src: env_embedding_explorer]
- Siberian soda lakes (52.11, 79.17) have 812 genomes from extremophile sampling campaigns. [src: env_embedding_explorer]

Two locations are doubtful:
- Pittsburgh, PA (40.44, -79.97) has 630 genomes and is likely institutional because its clinical sources are diverse. [src: env_embedding_explorer]
- Lima, Peru (-12.0, -77.0) has 1,641 genomes, and its integer coordinates are likely approximate. [src: env_embedding_explorer]

See [[concepts/coordinate-quality-and-institutional-address-artifacts-in-genome-geolocation]].

### Deliverables
The report lists the geographic signal quantification (3.4x environmental, 2.0x human-associated), the QC framework and the 12-category harmonization mapping built from 5,774 free-text values. [src: env_embedding_explorer] Generated data files:
- data/alphaearth_with_env.csv: 83,287 rows of merged embeddings and pivoted environment labels. [src: env_embedding_explorer]
- data/coverage_stats.csv: 7 rows of per-attribute population rates. [src: env_embedding_explorer]
- data/ncbi_env_attribute_counts.csv: 334 rows, the full inventory of harmonized_name values. [src: env_embedding_explorer]
- data/isolation_source_raw_counts.csv: 5,774 rows of raw isolation_source frequencies. [src: env_embedding_explorer]
- data/umap_coords.csv: 79,449 rows of pre-computed UMAP 2D coordinates. [src: env_embedding_explorer]

Notebook 01_data_extraction.ipynb does the Spark extraction and NCBI env pivot on JupyterHub. Notebook 02_interactive_exploration.ipynb covers coverage, coordinate QC, harmonization, UMAP, maps and distance analysis. [src: env_embedding_explorer]

## Caveats and Open Work

- AlphaEarth coverage is only 28.4% of all genomes and is biased toward genomes with valid lat/lon metadata. [src: env_embedding_explorer]
- The 38% clinical/human bias in this subset may not represent the overall NCBI or pangenome population. [src: env_embedding_explorer]
- The report calls the coordinate heuristic a rough first pass. It recommends checking whether genomes at each location share a homogeneous isolation source (a real site) or have diverse unrelated sources (an institution). [src: env_embedding_explorer] The heuristic is crude and flags legitimate sites such as Rifle and Saanich Inlet. [src: env_embedding_explorer]
- The taxonomic clustering in the UMAP is partly confounded with environment. [src: env_embedding_explorer] UMAP is a non-linear projection whose clusters depend on n_neighbors and min_dist and may not reflect true high-dimensional topology. [src: env_embedding_explorer]
- DBSCAN eps=0.5 produced 320 clusters, likely too fine-grained. Coarser clustering may better match environment categories. [src: env_embedding_explorer]
- The keyword environment mapping leaves 17% Other and 12.5% Unknown. [src: env_embedding_explorer] Keyword matching misses site-specific labels and non-English terms. [src: env_embedding_explorer]
- The ENVO field covers only 42% of genomes. [src: env_embedding_explorer]
- 3,838 genomes have NaN in at least one embedding dimension. [src: env_embedding_explorer] The cause of the 4.6% NaN values is unknown, possibly missing satellite imagery. [src: env_embedding_explorer]
- The report attributes its key exploratory analyses to notebook 02_interactive_exploration.ipynb. [src: env_embedding_explorer]

Next analyses the report proposes:
- Refine coordinate QC using isolation_source homogeneity at each location instead of raw genome/species counts. [src: env_embedding_explorer]
- Reduce "Other" by adding keywords for clinical body sites (cerebrospinal fluid, lung, throat), underground labs (Aspo, Olkiluoto) and generic water sources, with env_broad_scale as fallback. [src: env_embedding_explorer]
- Re-run ecotype analysis on environmental-only samples, where phylogeny's dominance may be stronger because embeddings carry more geographic signal. [src: env_embedding_explorer]
- Correlate A00–A63 with latitude, temperature, precipitation, NDVI or land cover to learn what each dimension encodes. [src: env_embedding_explorer]
- Compare ENVO-based classification with keyword harmonization for genomes with env_broad_scale. [src: env_embedding_explorer]
- Test whether environmental samples with similar embeddings share more accessory genes after controlling for phylogeny. [src: env_embedding_explorer]
