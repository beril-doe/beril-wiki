---
type: "Concept"
description: "How satellite-derived environmental embedding dissimilarity grows with geographic distance, and how it differs between environmental and human-associated samples; stops at community-composition distance-decay itself."
sources: ["summaries/discoveries.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pitfalls.md"]
---
# Distance-decay of environmental embeddings with geographic distance

Satellite-derived environmental embeddings differ more between genomes the farther apart they were sampled, and the decay is much steeper for environmental genomes than for human-associated ones. [src: discoveries] The evidence comes from one analysis, env_embedding_explorer, which the discoveries and pitfalls digests restate. The digests are one account of that result, not independent confirmation. See [[entities/alphaearth-environmental-embeddings]] and [[entities/distance-decay]] for background.

## Literature Context

The candidate papers all concern distance-decay of community composition. The hub page stops short of that topic, so they give context and not direct tests of embedding decay. Distance-decay is widely reported across habitats. Examples include seamount sediments [PMID 37404136](https://pubmed.ncbi.nlm.nih.gov/37404136/), wastewater bioreactors within 442 km of each other [PMID 34668755](https://pubmed.ncbi.nlm.nih.gov/34668755/), metalloid-laden mining and smelting soils (r = 0.3448, p < 0.001) [PMID 34896705](https://pubmed.ncbi.nlm.nih.gov/34896705/), river sediments across China [PMID 35638840](https://pubmed.ncbi.nlm.nih.gov/35638840/), and cryoconite on glaciers across continents [PMID 41597681](https://pubmed.ncbi.nlm.nih.gov/41597681/).

The papers disagree on whether environment or space drives the pattern. In wastewater bioreactors, variation partitioning found that environmental characteristics explained more community variance than geographic distance did. The authors read this as environmental heterogeneity outweighing dispersal limitation [PMID 34668755](https://pubmed.ncbi.nlm.nih.gov/34668755/). In acid mine drainage sediments across southern China (90 samples, 18 sites), beta diversity correlated more strongly with geographic than environmental distance. The authors attribute this to dispersal limitation in structured sediment habitat [PMID 35108388](https://pubmed.ncbi.nlm.nih.gov/35108388/). Decay can also differ between groups within one habitat. In tropical and subtropical surface oceans, picoeukaryotes showed higher distance decay than prokaryotes, consistent with stronger dispersal limitation [PMID 32312331](https://pubmed.ncbi.nlm.nih.gov/32312331/). In salt marsh sulfate-reducing bacteria, 16S rRNA genes showed distance-decay while the functional dsrA gene did not [PMID 25727503](https://pubmed.ncbi.nlm.nih.gov/25727503/). In the western subtropical Pacific, significant decay appeared among rare taxa but not for all or abundant taxa over 1,100 km [PMID 35432250](https://pubmed.ncbi.nlm.nih.gov/35432250/). Rare and abundant river bacteria both showed strong decay, yet environmental selection governed the rare subcommunity (51.9%) and dispersal limitation the abundant one (62.7%) [PMID 35638840](https://pubmed.ncbi.nlm.nih.gov/35638840/). Assembly mechanisms also shift with spatial scale in seafloor sediments [PMID 34790173](https://pubmed.ncbi.nlm.nih.gov/34790173/) and cryoconite [PMID 41597681](https://pubmed.ncbi.nlm.nih.gov/41597681/). These papers report changes in mechanism with scale. They do not report a plateau in the decay curve.

The corpus's stratified result is that embedding distance rises 3.4x for environmental genomes and 2.0x for human-associated ones. It is consistent with the general finding that geographic decay is common in natural habitats. It also fits the literature's point that pooling heterogeneous groups can hide differences, as seen between picoeukaryotes and prokaryotes [PMID 32312331](https://pubmed.ncbi.nlm.nih.gov/32312331/). Those studies measured community composition. The corpus measures satellite-derived embedding dissimilarity between genome sampling sites, which none of these papers examined, so this application is novel. The papers do not test the report's explanation that hospitals and clinics share similar urban imagery.

The literature also bears on the report's reading that stronger environmental decay reflects environmental selection. The candidates show that decay alone does not identify the mechanism. Dispersal limitation can produce decay as well [PMID 35108388](https://pubmed.ncbi.nlm.nih.gov/35108388/), [PMID 37404136](https://pubmed.ncbi.nlm.nih.gov/37404136/). The decoupling of dsrA from 16S decay [PMID 25727503](https://pubmed.ncbi.nlm.nih.gov/25727503/) is consistent with the hub's tension. A strong geographic gradient in embeddings need not predict functional gene content.

## Environmental samples

Environmental genomes (Soil, Marine, Freshwater, Extreme, Plant) show a 3.4x ratio in mean embedding cosine distance. The distance is 0.27 for pairs under 100 km apart and 0.90 for pairs over 10,000 km apart. [src: discoveries, env_embedding_explorer] Across 50,000 sampled pairs with good-quality coordinates, the relationship between geographic and embedding distance is clearly monotonic. [src: env_embedding_explorer]

The report gives mean cosine distances by distance bin for sampled genome pairs; the quoted passages do not say which sample types these bins cover. [src: env_embedding_explorer]

| Distance | Mean cosine distance | Pairs |
|---|---|---|
| <100 km | 0.41 | 231 [src: env_embedding_explorer] |
| 100–500 km | 0.51 | 1,058 [src: env_embedding_explorer] |
| 500–1K km | 0.56 | 2,016 [src: env_embedding_explorer] |
| 1K–2K km | 0.66 | 3,779 [src: env_embedding_explorer] |
| 2K–5K km | 0.78 | 5,824 [src: env_embedding_explorer] |
| 5K–10K km | 0.80 | 20,935 [src: env_embedding_explorer] |
| 10K–20K km | 0.82 | 16,107 [src: env_embedding_explorer] |

The relationship is strongest below 2,000 km and plateaus above 5,000 km. The report reads this as embeddings capturing spatially autocorrelated local climate, vegetation and land use. It also reads the correlation as confirming that the embeddings encode spatially varying features such as climate, land use, vegetation type and urban/rural character. The report calls the pattern a form of distance-decay, the biogeographic pattern in which community similarity falls with geographic distance. [src: env_embedding_explorer]

## Human-associated samples

Human-associated genomes (gut, clinical, other) show a flatter gradient. Their distance rises from 0.37 nearby to 0.75 far, a 2.0x ratio. The report attributes this to hospitals and clinics worldwide having similar satellite imagery, an urban built environment. Human-associated genomes therefore get more homogeneous embeddings regardless of geography. [src: discoveries, env_embedding_explorer] The pitfalls digest labels the 3.4x ratio a strong signal and the 2.0x ratio a weak one. [src: pitfalls] The report concludes that the signal is driven mainly by natural environments, not urban settings. It also concludes that the embeddings are most informative for environmental microbiology samples and least informative for clinical isolates. It quantifies the geographic signal as 3.4x for environmental and 2.0x for human-associated samples. [src: env_embedding_explorer]

## Pooling underestimates the signal

The pooled all-samples curve has a 2.0x near-versus-far ratio. It blends the two populations and is dominated by the 38% human-associated fraction. [src: discoveries, env_embedding_explorer, pitfalls] Pooling therefore underestimates the true geographic signal. [src: discoveries, pitfalls] The report recommends stratifying AlphaEarth analyses by sample type, or at minimum excluding human-associated samples. [src: discoveries] The pitfalls digest adds that excluding them entirely should be considered when embeddings serve as environment proxies, for example in ecotype analysis. [src: pitfalls] The sampling issue is discussed in [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].

## Interpretation from the literature

The report links the stronger decay in environmental samples to environmental selection. It cites Pearman et al. (2024), who found that macroalgal microbiome composition responds mainly to environmental variation rather than geographic separation. It also cites Liu et al. (2022), who found that in mining soils metal contamination explained more fungal community variation (4.16%) than geographic distance (1.21%). It cites Wang et al. (2024), who found that aridity shapes soil bacterial biogeographic patterns, with higher similarity-distance decay rates across environmental gradients. It cites Zhang et al. (2022), who found similar distance-decay patterns but different mechanisms in rare and abundant bacterial subcommunities. The report also reads the weaker human-associated decay as echoing the idea that dispersal limitation gives stronger geographic patterns than deterministic selection alone. [src: env_embedding_explorer] These readings are interpretations, not tests.

## Tensions

- The ecotype reanalysis predicted stronger environment–gene content correlations in environmental species. Its reasoning was that their embeddings carry more geographic signal (3.4x versus 2.0x). [src: ecotype_env_reanalysis] It proposes that geographically differentiated embeddings may capture climate, vegetation and land-use variation that does not strongly predict bacterial gene content. [src: ecotype_env_reanalysis] A strong geographic signal therefore does not guarantee ecological relevance for gene content. See [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]].
- The ecotype_analysis report suggests that the embeddings may not fully capture ecologically relevant environmental variation. [src: ecotype_analysis]

## Coverage limits

AlphaEarth embeddings cover only 28.4% of genomes in the ecotype_analysis report. [src: ecotype_analysis] Another report puts coverage at 28% (83K/293K) and says this would significantly limit sample size. [src: pathway_capability_dependency]

## Open Directions

- Test whether the 3.4x versus 2.0x contrast holds within finer environment categories (soil, marine, plant) with each stratum's own distance bins. This would show whether the 3.4x ratio hides heterogeneity.
- Recompute the binned table separately for environmental and human-associated pairs. This would show how much small, mixed near-distance samples (such as the 231-pair <100 km bin) distort the curve.
- Regress gene-content similarity on embedding distance within environmental genomes only. This would test whether the geographic signal predicts gene content.
- Compare which genomes have embeddings (28% coverage) with those without, by sample type. This would show whether coverage bias affects the decay curve.
