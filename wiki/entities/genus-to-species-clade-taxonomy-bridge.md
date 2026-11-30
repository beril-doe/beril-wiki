---
type: "Method"
description: "Genus-normalized mapping from ENIGMA taxa to GTDB pangenome clades with strict, relaxed and species-proxy modes."
sources: ["summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/pitfalls.md"]
aliases: ["taxonomy bridge"]
---
# Genus-to-species-clade taxonomy bridge

The genus-to-species-clade taxonomy bridge (also called the taxonomy bridge) is a genus-normalized mapping from [[entities/enigma]] taxa to [[entities/gtdb]] pangenome clades. It has strict, relaxed and species-proxy modes. The evidence comes from one project, [[summaries/enigma_contamination_functional_potential__REPORT]], plus digest entries. The report suggests that, with current ENIGMA taxonomy granularity, stricter taxonomic resolution sharply reduces analyzable signal and does not yet strengthen inference. [src: enigma_contamination_functional_potential]

## Key facts

- The ENIGMA taxonomy table ddt_brick0000454 gives labels only through Genus, with no species or strain rows. True species-level bridge testing is therefore not possible in this dataset slice. [src: discoveries, enigma_contamination_functional_potential]
- NB02 built the genus-normalized bridge from ENIGMA taxa to pangenome clades. [src: enigma_contamination_functional_potential]
- Features were computed independently for strict, relaxed and species-proxy modes. [src: enigma_contamination_functional_potential]
- The three modes are strict_single_clade, relaxed_all_clades and species_proxy_unique_genus. [src: enigma_contamination_functional_potential]
- Species-proxy mode keeps only genera that map to exactly one GTDB species clade. The report added it to approximate higher resolution despite genus-only taxonomy. [src: enigma_contamination_functional_potential]
- The bridge is genus-level at best. The [[summaries/enigma_carbon_census_1__REPORT]] report therefore avoids isolate-specific transfer of pangenome Tier-2 reconstructions and uses direct genome_depot annotation instead. [src: enigma_carbon_census_1]

## Coverage and ambiguity

The bridge mapped 530 genera and left 862 unmapped. It had 530 strict clades and 7,380 relaxed clades. Many-to-many genus-to-clade expansion produced 8,242 bridge rows. Of the mapped genera, 150 were unique-clade and 380 were ambiguous multi-clade. [src: enigma_contamination_functional_potential]

Clade counts per genus have a long right tail, with a maximum of 433 clades per genus. [src: enigma_contamination_functional_potential] The most ambiguous genera are listed below. [[entities/pseudomonas]] and [[entities/streptomyces]] head the list.

| Genus | Clades |
|---|---|
| pseudomonas | 433 [src: enigma_contamination_functional_potential] |
| streptomyces | 378 [src: enigma_contamination_functional_potential] |
| prevotella | 358 [src: enigma_contamination_functional_potential] |
| streptococcus | 214 [src: enigma_contamination_functional_potential] |
| mycobacterium | 186 [src: enigma_contamination_functional_potential] |

## Cost of the species proxy

Species-proxy mode retained 150 genera, but mapped abundance dropped. [src: discoveries] Mean mapped abundance fraction was 0.343 in strict/relaxed modes (range 0.031 to 0.854). It was 0.031 in species-proxy mode (range 0.0002 to 0.543). [src: enigma_contamination_functional_potential]

The species-proxy site_defense_score trend was positive but not significant (rho = 0.169, Spearman p = 0.081). A high-coverage subset test at mapped_abundance_fraction >= 0.25 was not feasible because retained coverage was low. [src: enigma_contamination_functional_potential] See [[entities/spearman-rank-correlation]].

## Pitfall and guidance

A species-level bridge built directly from genus-only taxonomy can fail. It can also silently reuse genus-level mappings while appearing higher resolution. The recommended approach is to check the available taxonomy levels first. If species or strain labels are absent, use an explicit species-proxy mode and report the mapped-coverage loss. The alternative is a data source that resolves species or strains, such as metagenomes or ASV (amplicon sequence variant) reclassification. [src: pitfalls]

## Output tables

| File | Rows | Content |
|---|---|---|
| data/taxon_bridge.tsv | 8,242 | Genus-to-GTDB species-clade bridge with mapping tier [src: enigma_contamination_functional_potential] |
| data/taxon_functional_features.tsv | 3,630 | Per-genus functional proxy features across three mapping modes [src: enigma_contamination_functional_potential] |
| data/bridge_quality_summary.tsv | 6 | Bridge-level mapped/unmapped/ambiguity summary metrics [src: enigma_contamination_functional_potential] |
| data/bridge_clade_count_distribution.tsv | 71 | Distribution of species-clade counts per mapped genus [src: enigma_contamination_functional_potential] |
| data/bridge_top_ambiguous_genera.tsv | 20 | Most ambiguous mapped genera by species-clade multiplicity [src: enigma_contamination_functional_potential] |

The project contributes a reproducible workflow from ENIGMA to the KBase Data Lakehouse. It has independent strict and relaxed features, coverage diagnostics, a species-proxy sensitivity mode and multi-tier modeling. [src: enigma_contamination_functional_potential]

See also [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits]].
