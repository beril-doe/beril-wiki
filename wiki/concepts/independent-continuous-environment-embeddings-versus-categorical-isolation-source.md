---
type: "Concept"
description: "Using satellite-derived AlphaEarth embeddings as an independent environment definition and how it agrees with text-based isolation categories; stops at GC-specific mechanisms."
sources: ["summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md"]
---
# Independent continuous environment embeddings versus categorical isolation source

AlphaEarth embeddings (see [[entities/alphaearth-environmental-embeddings]]) give an environment definition that does not use isolation-source text. In the one study that tested both definitions against within-species GC, they agree on a majority of the few species that both could test. For most of the 20 GC-correlated embedding principal components tested against isolation category, though, the two definitions carry different information. [src: gc_ecotype_ecology] This page stops short of GC-specific mechanisms; see [[concepts/genome-gc-content-as-an-ecological-signal]].

## What the embedding definition is

AlphaEarth Foundations is described as a 64-dimensional learned representation of remotely sensed local environment. It captures continuous climate, vegetation and land-cover gradients that only partly overlap with curator-supplied isolation labels such as soil, clinical or marine. The GC ecotype study stressed that this definition is independent of the text labels and continuous, because no isolation_source text is used. [src: gc_ecotype_ecology]

## Where the two definitions agree

The GC ecotype study tested species with at least 30 genomes carrying embeddings: 197 species, of which 131 had at least 2 ANI (average nucleotide identity) clusters. For each species it asked whether GC residuals, after removing the ANI-cluster mean, correlate with the top 5 principal components of the within-cluster residual embeddings. The test found 53 of 131 significant species at FDR (false discovery rate) < 0.05, a 40% rate. [src: gc_ecotype_ecology]

Agreement with the isolation-category test is limited to the species both could test. Of 17 species in the intersection of the candidate sets, 10 (59%) were significant in both. The report calls this strong corroboration, because the definitions differ so much. The sample is small, and the report says the two definitions converge on similar species sets. [src: gc_ecotype_ecology]

Several hits appeared only in the embedding test. These were *Streptococcus pneumoniae* (r = -0.34 over 527 genomes), *Bacteroides xylanisolvens* and the archaeon *Methanosarcina mazei* (r = -0.59). The report suggests the signal is not specific to a bacterial subset. [src: gc_ecotype_ecology] See [[entities/streptococcus-pneumoniae]] and [[entities/bacteroides-xylanisolvens]].

## Where they diverge

The embedding axes often do not track categorical labels. Only 5 of 20 (25%) GC-correlated embedding principal components also discriminated isolation category by ANOVA. For the other 75% of these tested components, the report describes the embedding signal as largely orthogonal to the categorical isolation_source signal. That analysis used the 20 top embedding-significant species and decomposed each GC-correlated component into its top-loading raw dimensions. The dimensions that recurred most were A06, A02, A48, A53, A50, A09, A15 and A40, each top in 4–6 of 20 species. [src: gc_ecotype_ecology]

Both results fit the view that the embeddings and the labels only partly overlap. [src: gc_ecotype_ecology]

## Structure inside the embedding space

The embedding explorer found that many clusters are dominated by one environment category. Rare types (Air, Extreme, Plant) concentrate in a few clusters, while Human gut and Human clinical spread across many. The report suggests this reflects geographic sub-structure. In a UMAP (uniform manifold approximation and projection) coloured by phylum, some taxonomic clustering appears. It is partly confounded with environment, since Campylobacterota are mostly gut-associated. [src: env_embedding_explorer]

## Biases and limits

- DBSCAN with eps=0.5 gave 320 clusters, probably too fine-grained. Coarser clustering might match the categories better. [src: env_embedding_explorer]
- The PCA (principal component analysis) plus Pearson approach captures only linear monotone signals and would miss nonlinear relationships. [src: gc_ecotype_ecology]
- Among 224 species chosen for ecotype analysis, 106 (47%) were majority human-associated by isolation_source and 47 (21%) majority environmental. [src: ecotype_env_reanalysis] The ecotype reanalysis concluded that the clinical sampling bias in AlphaEarth is real for embedding-based analyses but does not confound the ecotype environment–gene content relationship. [src: ecotype_env_reanalysis] See [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].
- A PHB (polyhydroxybutyrate) report proposes using the full 64-dimensional embeddings, not just variance, with dimensionality reduction to map PHB+ and PHB- species in environmental space and identify the axes that differentiate them. [src: phb_granule_ecology]

## Open Directions

- Re-run the embedding-versus-label comparison on all species testable by both methods, not just the 17 in the intersection. This would show whether the 59% agreement holds.
- Cluster the embeddings at coarser DBSCAN settings and test whether clusters then match isolation categories better than at eps=0.5.
- Replace the linear PCA plus Pearson test with a nonlinear association test, to check whether the orthogonal 75% hides nonlinear links to labels.
- Map the recurrent dimensions (A06, A02, A48 and others) to the land-cover and climate variables they encode, to explain what the label-orthogonal signal is.
- Run the full 64-dimensional PHB+ versus PHB- embedding map, to find which environmental axes differ.
