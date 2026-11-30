---
type: "Research direction"
description: "Do clinical species carry more antibiotic-resistance gene clusters than soil and aquatic species because of biology, or because clinical species are sampled far more deeply and chosen for sequencing because they are resistant?"
hypothesis: "After matching species on genome count and sampling depth within the same genus or family, the clinical excess of resistance gene clusters shrinks sharply but does not vanish, and the residual is concentrated in accessory rather than core clusters."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows species, isolation metadata and MGnify resistance tables, but the resistance cluster counts and rarefaction need new computation."
databases: ["kbase.ke_pangenome", "kescience.mgnify"]
tables: ["kbase.ke_pangenome.gtdb_species_clade", "kbase.ke_pangenome.ncbi_env", "kescience.mgnify.gene_amr", "kescience.mgnify.species"]
findings: ["amr_environmental_resistome--3d24fba7", "amr_environmental_resistome--58d57c36"]
conflicts: ["conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--bf17931f"]
papers: ["25003965", "24847883", "22936781", "26100894"]
builds_on: ["findings/amr_environmental_resistome--3d24fba7", "findings/amr_environmental_resistome--58d57c36", "conflicts/conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--bf17931f"]
projects: ["amr_environmental_resistome", "ecotype_analysis"]
topics: ["sampling-coverage-and-statistical-confounding"]
---
# Does the clinical excess of resistance gene clusters survive matching on sequencing effort and phylogeny?

Do clinical species carry more antibiotic-resistance gene clusters than soil and aquatic species because of biology, or because clinical species are sampled far more deeply and chosen for sequencing because they are resistant?

## Hypothesis

After matching species on genome count and sampling depth within the same genus or family, the clinical excess of resistance gene clusters shrinks sharply but does not vanish, and the residual is concentrated in accessory rather than core clusters.

## Why it matters

It would separate a real clinical enrichment of resistance from an artifact of who gets sequenced. That decides whether environmental resistomes are undercounted or truly sparse.

## How to test it

Use the pangenome species table with genome counts and NCBI isolation metadata. Compare clinical-heavy and environmental species within genera that have both. Rarefy to equal genome numbers per species and test median resistance cluster counts and accessory share. Check whether the species-level clinical fraction links to accessory resistance share in the rarefied set. Add MGnify resistance annotations for environmental biomes as an independent genome source.

## What would support or refute it

Support: a clear within-genus clinical excess remains after rarefaction, mostly in accessory clusters. Refute: the difference falls to near zero once genome count and genus are matched, which would point to a sampling artifact.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows species, isolation metadata and MGnify resistance tables, but the resistance cluster counts and rarefaction need new computation.

## Builds on

- Finding: [[findings/amr_environmental_resistome--3d24fba7|Clinical species carry more AMR gene clusters than environmental species]] (Candidate novel)
- Finding: [[findings/amr_environmental_resistome--58d57c36|Clinical fraction does not clearly predict accessory AMR share]] (Candidate novel)
- Conflict: [[conflicts/conflict--genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations--bf17931f|Environment as an Independent Driver versus Phylogeny as the Stronger Predictor of Gene Content]]

## Closest published work

- [PMID 25003965](https://pubmed.ncbi.nlm.nih.gov/25003965/) Improved annotation of antibiotic resistance determinants reveals microbial resistomes cluster by ecology.
- [PMID 24847883](https://pubmed.ncbi.nlm.nih.gov/24847883/) Bacterial phylogeny structures soil resistomes across habitats.
- [PMID 22936781](https://pubmed.ncbi.nlm.nih.gov/22936781/) The shared antibiotic resistome of soil bacteria and human pathogens.
- [PMID 26100894](https://pubmed.ncbi.nlm.nih.gov/26100894/) Genomic analysis of diversity, population structure, virulence, and antimicrobial resistance in Klebsiella pneumoniae, an urgent threat to public health.

25003965 and 24847883 show resistomes cluster by ecology and phylogeny, but neither tests the clinical excess under matched sequencing depth.
