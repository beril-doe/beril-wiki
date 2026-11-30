---
type: "Concept"
description: "Practical pitfalls when querying domain tables and writing outputs from Spark in the Lakehouse: table coverage, accession versioning, and write locations."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Reference-database table choice and Pfam versioning in Lakehouse queries

This page covers pitfalls in Pfam domain queries and Spark outputs in the KBase Data Lakehouse. `bakta_pfam_domains` is incomplete and uses versioned accessions, and `interproscan_domains` is the recommended default. [src: gene_function_ecological_agora, phage_defense_arsenal] `eggnog_mapper_annotations.PFAMs` stores names, not accessions. [src: pitfalls] Direct counts in several project reports, such as 833M rows in `interproscan_domains` against 18.8M in `bakta_pfam_domains`, back this up, as do the zero-row accession searches in the central pitfalls digest. [src: phage_defense_arsenal, pitfalls]

## Which table to use for Pfam accessions

InterProScan `interproscan_domains` is the recommended default for accession-based domain queries. [src: gene_function_ecological_agora] One report calls it the primary Pfam-based defense-detection table, at 833M rows against 18.8M for `bakta_pfam_domains`. [src: phage_defense_arsenal] The gene_function_ecological_agora audit found it holds 146 M Pfam hits across 132.5 M cluster representatives, with 83.8 % cluster coverage. The initial pilot had not used it. [src: gene_function_ecological_agora] See also [[entities/interproscan-domain-annotation]] and [[entities/bakta-pfam-domains]].

`bakta_pfam_domains` misses markers that InterProScan finds. This **supports** the recommendation above, and three projects show it:
- In phage_defense_arsenal, CRISPR Cas1 PF01867 returns 0 hits in Bakta and about 25K in InterProScan. [src: phage_defense_arsenal]
- In the gene_function_ecological_agora audit, 7 of 33 marker Pfams had zero clusters in `bakta_pfam_domains`. These included all 4 critical PSII (photosystem II) Pfams: PsbA/PF00124, PsbB/PF02530, PsbC/PF02533 and PsbD/PF00421. [src: gene_function_ecological_agora] The Cyanobacteria PSII hypothesis test would have been structurally impossible on that table. [src: gene_function_ecological_agora]
- In plant_microbiome_ecotypes, 12/22 marker Pfams were absent from `bakta_pfam_domains` but present in `interproscan_domains`, mostly secretion-system components. [src: plant_microbiome_ecotypes] The gene_function_ecological_agora report cites the same earlier audit. [src: gene_function_ecological_agora] That report's biological claims were unaffected, because NB10 already used InterProScan. [src: plant_microbiome_ecotypes]

The recommendation is to treat `bakta_pfam_domains` as a supplement, not a substitute, and to cross-check Pfam queries against the InterProScan table before concluding a function is absent. [src: plant_microbiome_ecotypes]

A related query-design point from phage_defense_arsenal: filtering `interproscan_domains` to curated Pfam accessions and joining `gene_cluster` on `gene_cluster_id` returned about 500K rows in under 90 s in one query. This needed no per-species batching for about 20 accessions. [src: phage_defense_arsenal]

## Accession versions and names

The two tables write accessions differently. `interproscan_domains.signature_acc` uses version-free accessions such as PF01867. `bakta_pfam_domains.pfam_id` uses versioned ones such as PF01867.29. Cross-database joins must strip versions on the Bakta side. This was undocumented in the pitfalls file for `kbase_ke_pangenome` and cost about 15 min of debugging. [src: phage_defense_arsenal]

plant_microbiome_ecotypes shows the same failure. Its NB02 exact-match query returned zero rows because the table stores IDs such as PF00771.22. A `LIKE 'PF00771%'` pattern fixed this in NB13 Cell 3. On the 10 Phase 2b marker Pfams it recovered 19,364 domain hits across 7,962 species. [src: plant_microbiome_ecotypes]

The pitfalls digest records the same zero-hit symptom for `bakta_pfam_domains` with IDs like PF00771, across all 11 domains tested. It hypothesizes a different ID format, such as names or versioned accessions, and left the correct query format unresolved. [src: pitfalls] The plant_microbiome_ecotypes report later resolved this with the versioned-ID finding above. [src: plant_microbiome_ecotypes]

### eggNOG PFAMs stores names

The `eggnog_mapper_annotations.PFAMs` column stores domain names such as `DUF4041` and `GIY-YIG`, not accessions such as `PF13250` and `PF01541`. Searching by accession returns 0 results. In snipe_defense_system, `LIKE '%PF13250%'` returned 0 rows and `LIKE '%DUF4041%'` returned 2,962. The column holds comma-separated lists, so use `LIKE` with `%` wildcards, not equality. The checklist advises searching by domain name, not accession. [src: pitfalls] See [[entities/eggnog-orthologous-groups]].

This had a measurable cost. In gene_function_ecological_agora, the pilot's first control detection used the PFAMs column. Switching to a union with InterProScan accessions raised detected ribosomal-protein UniRef50s from 9,005 to 19,389, a 2.2× gain. [src: gene_function_ecological_agora]

A reverse problem exists in phb_granule_ecology. That report proposes mapping PF00561 to Abhydrolase_1 (Class I/II) and PF07167 to PhaC_N (Class III/IV). This would let the 11,792 phaC clusters be classified properly by PHA (polyhydroxyalkanoate) synthase class. [src: phb_granule_ecology]

### Looking up accessions by name

Names looked up alone can map to wrong accessions. PF13250 and PF13291 are numerically close but unrelated. PF01541 (canonical GIY-YIG) and PF13455 (Mug113) share a clan but are distinct families. [src: pitfalls]

- For SNIPE, DUF4041 is PF13250 (IPR025280), not PF13291 (ACT_4). [src: pitfalls]
- The SNIPE nuclease is PF13455 (Mug113, GIY-YIG clan CL0418), not PF01541. [src: pitfalls]
- snipe_defense_system queried PF01541 independently and found it was the wrong family. [src: snipe_defense_system] Its co-occurrence analysis found zero DUF4041+PF01541 overlaps. [src: snipe_defense_system]

Symptoms of a wrong lookup are zero co-occurrence hits for domains that should co-occur, or unexpected annotations. The fix is to verify accessions against a known protein in InterPro or UniProt. [src: pitfalls] See [[entities/canonical-giy-yig-nuclease-family-pf01541]].

## Row counts after joins

In snipe_defense_system, 2,962 DUF4041 eggNOG annotation records became 4,572 rows after joining `gene_cluster`. Gene clusters are species-specific, so one `query_name` can map to clusters in several species pangenomes. The post-join count is species-level gene clusters, and the eggNOG count is unique annotation records. Both are valid, so state which one you report. [src: pitfalls]

## Writing outputs from Spark

Spark Connect `.write.parquet()` writes to cluster storage (S3), not the client notebook filesystem. A call to a relative `../data/` path returns success and leaves only an empty `_SUCCESS` marker locally. For on-cluster notebook artifacts, the report's standard pattern is `.toPandas()` then `pandas.to_csv(..., compression="gzip")`. It cites projects/prophage_ecology/notebooks/01_prophage_gene_discovery.ipynb as the canonical example. [src: phage_defense_arsenal] See [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

## Other coverage limits

Table choice also affects coverage outside Pfam:
- The `biosample_set` environment-label join gives 99% coverage across two ontologies, versus about 13% for `study_table` GOLD alone. [src: enigma_carbon_census_1]
- 79/606 bacterial genera (13%) lacked genome-size data at query time. PGLS (phylogenetic generalized least squares) n fell from 606 to 527, with results consistent in direction and significance. [src: microbeatlas_metal_ecology]
- Matching BacDive genome accessions (GCA) to pangenome genome_id would improve coverage but needs a Spark query. [src: bacdive_metal_validation]
- neon_mag_functional_discovery excluded `nmdc_arkin` _gold tables for zero NEON coverage, and also excluded external NEON portal data. [src: neon_mag_functional_discovery]

## Audit outputs

The Pfam substrate audit script 13_p3_pfam_audit.py chose `interproscan_domains`. Its outputs, data/p3_pfam_completeness_audit.tsv and data/p3_pfam_audit_decision.json, are cataloged with 33 rows. [src: gene_function_ecological_agora] plant_microbiome_ecotypes provides a 22-row audit of Bakta against InterProScan coverage dated 2026-04-25. Its data/pfam_marker_hits.csv has 0 rows, since no Pfam hits were found. [src: plant_microbiome_ecotypes]

## Open Directions

- Run the 22-marker plant_microbiome_ecotypes audit on all of `bakta_pfam_domains` with version-stripped joins. This would show whether the gaps come from missing hits or from ID format.
- Add the version-mismatch rule between `signature_acc` and `pfam_id` to the `kbase_ke_pangenome` pitfalls file, where it is currently undocumented.
- Redo the phb_granule_ecology PHA synthase class analysis using InterProScan accessions, and compare it with the proposed name mapping on the 11,792 phaC clusters.
- Test GCA-to-genome_id matching for BacDive in Spark and measure the coverage gain.
