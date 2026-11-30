---
type: "Concept"
description: "Detecting genome coordinates that reflect institutional addresses or approximate precision rather than true sampling sites, and the limits of heuristics; stops at downstream use of coordinates."
sources: ["summaries/discoveries.md", "summaries/ecotype_analysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/pitfalls.md"]
---
# Coordinate quality and institutional-address artifacts in genome geolocation

Detecting genome coordinates that reflect institutional addresses or approximate precision rather than true sampling sites, and the limits of heuristics; stops at downstream use of coordinates.

## The shared-coordinate heuristic

The heuristic flags coordinates shared by more than 50 genomes and more than 10 species as a possible sign of institutional addresses rather than sampling sites. It flags 30,469 genomes (36.6%). [src: discoveries, env_embedding_explorer] The dataset has 11,765 unique coordinate locations across 83,286 genomes with latitude and longitude. [src: env_embedding_explorer]

The assessment sorts genomes into three classes:

- Good: 50,109 genomes, 60.2%. [src: env_embedding_explorer]
- Suspicious cluster: 30,469 genomes, 36.6%. [src: env_embedding_explorer]
- Low precision (integer degrees): 2,708 genomes, 3.3%. [src: env_embedding_explorer]

## Where the heuristic fails

Several flagged locations are legitimate field research sites. [src: env_embedding_explorer] The reports name these:

- Rifle, CO has 1,883 genomes and is a DOE IFRC groundwater research site. [src: discoveries, env_embedding_explorer] See [[entities/rifle-ifrc-groundwater-research-site]].
- Saanich Inlet has 1,529 genomes. [src: discoveries] It is an oceanographic O2-minimum zone. [src: env_embedding_explorer] See [[entities/saanich-inlet]].
- The Siberian soda lakes have 812 genomes from extremophile sampling campaigns. [src: discoveries, env_embedding_explorer] See [[entities/siberian-soda-lakes]].

Two other flagged places get a different reading, which is the report's own assessment:

- Pittsburgh, PA (630 genomes) is considered likely institutional because its clinical sources are diverse. [src: env_embedding_explorer]
- Lima, Peru (1,641 genomes) has integer coordinates, which are considered likely approximate. [src: env_embedding_explorer]

The report provides a coordinate QC (quality control) framework and states that it has known limitations. [src: env_embedding_explorer]

## Proposed refinement

Both reports propose checking isolation_source homogeneity at each location instead of using raw genome or species counts. [src: discoveries, env_embedding_explorer] The aim is to tell homogeneous isolation sources at real sites from diverse, unrelated sources at institutions. [src: env_embedding_explorer]

## Other sources of poor coordinates

Coordinate problems also arise before any clustering step.

- In the GTDB (Genome Taxonomy Database) metadata, ncbi_lat_lon is most commonly NULL. [src: pitfalls] It also contains malformed strings such as "missing" and "not collected". [src: pitfalls] It also has low-precision values such as "37.0 N 122.0 W". [src: pitfalls]
- In the ecotype analysis, missing or imprecise NCBI coordinates reduce the quality of environmental associations. [src: ecotype_analysis]
- For host-associated organisms, coordinates give the collection site, not the organism's microenvironment, so latitude and longitude mean less. [src: ecotype_analysis]
- AlphaEarth covers 39.5% (1,457 / 3,690) of xoxF genomes, against a 28% pangenome baseline. That leaves 60.5% of xoxF carriers without environmental coordinates. [src: lanthanide_methylotrophy_atlas]
- In the environmental MGnify MAG (metagenome assembled genomes) set, 22,356 MAGs have usable coordinates, which is 73.3% coverage. [src: metal_resistance_global_biogeography]

The metal-resistance report first read a 30.8% ENA coordinate gap as a substantial geographic blind spot for public-archive maps. Its spatial analysis corrected this. The gap (16,964/24,511 valid pairs) is per sample. It reflects samples without coordinates, not grid cells with no samples. [src: metal_resistance_global_biogeography]

See also [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]].

## Open Directions

- Compute isolation_source homogeneity (for example, the share of the most common category) at each flagged AlphaEarth location. Test whether Rifle, Saanich Inlet and the Siberian soda lakes separate from Pittsburgh. This would validate the refinement.
- Check the Lima and other integer-coordinate clusters against their source metadata. This would show whether they are approximate real sites or institutional addresses.
- Count how many of the 30,469 flagged genomes the refined rule would reinstate. This would size the heuristic's false-positive rate.
- Parse the malformed and low-precision ncbi_lat_lon strings in GTDB metadata and measure how many are recoverable.
