---
type: "Concept"
description: "Covers driver result-size caps, join and explode blow-ups, kernel and Spark Connect session timeouts, unpartitioned billion-row scans and string/decimal/numpy type surprises when moving data between Spark and pandas, with workarounds; stops at schema-specific gotchas and at catalog metadata access."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/pitfalls.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Spark query scale limits and notebook-session constraints in Lakehouse analyses

In the resistome report, billion-row joins led to species-level proxy analyses. [src: amr_environmental_resistome] Long sessions were killed silently on one JupyterHub instance. [src: gene_function_ecological_agora] The pitfalls digest adds further cases of result-size caps, join and explode blow-ups, unpartitioned scans, kernel idle timeouts and type surprises between Spark and pandas. [src: pitfalls] See [[entities/spark-connect]], [[entities/kbase-data-lakehouse]] and [[entities/jupyter-nbconvert]].

## Literature Context

The candidate papers are tool papers. They describe Apache Spark libraries for biological data, and they say little about the failure modes this page documents. DIAMIN is a Java library built on Spark for large-scale molecular interaction networks. Its abstract reports that it was tested on data from two widely used interaction databases and was "highly efficient and scalable" [PMID 36368948](https://pubmed.ncbi.nlm.nih.gov/36368948/). scSPARKL applies Spark to single-cell transcriptomics. It covers data reshaping, preprocessing, cell/gene filtering, normalization, dimensionality reduction and clustering, and its abstract claims it can analyze scRNA-seq datasets "of any size" [PMID 40731055](https://pubmed.ncbi.nlm.nih.gov/40731055/). Thunder, a Spark library for neural imaging data, reports analyses that "run in minutes or less" on a private cluster or in the cloud [PMID 25068736](https://pubmed.ncbi.nlm.nih.gov/25068736/). PyBDA runs on Spark and uses Snakemake to schedule jobs on a high-performance computing cluster. The authors demonstrate it on image-based RNA interference data from 150 million single cells [PMID 31718539](https://pubmed.ncbi.nlm.nih.gov/31718539/). Avishkar uses a distributed kernel SVM with a Spark backend for miRNA target prediction, and all of its pipeline operations are described as distributed [PMID 29993641](https://pubmed.ncbi.nlm.nih.gov/29993641/). These abstracts are not full text. They report scalability as a design aim and a demonstration. They do not describe driver result-size caps, session timeouts or type conversions.

CloudDOE is a looser fit. It deploys Hadoop clouds for MapReduce sequencing applications and mentions Spark only as possible future support [PMID 24897343](https://pubmed.ncbi.nlm.nih.gov/24897343/). It is background on cluster deployment and does not bear on Spark scalability.

The literature abstracts do not state a strategy of filtering and aggregating in the cluster. That advice comes from this page's own reports. They say to filter, join and aggregate in Spark before calling .toPandas(), to compute Fisher contingency counts server-side, and to stage large results through MinIO parquet. The tool papers are consistent with this only loosely. Their pipelines are distributed from end to end, and their abstracts do not discuss collecting results to a single driver. The corpus's 1 GB serialized result cap, the pandas explode and merge blow-ups, the idle kernel kills after ~17–25 minutes and the DECIMAL and ChunkedArray conversion problems are not addressed by any candidate. They extend the published picture with operational detail and are novel relative to these papers.

The corpus does not contradict these papers, but it qualifies their scalability claims. On the KBase Data Lakehouse, a Spark query can succeed and the analysis can still fail when the result is collected to the driver, or when a notebook session is killed. The corpus's autoBroadcastJoinThreshold tension, the 8% gain from BROADCAST hints and the unpartitioned billion-row scans are practical tuning observations with no counterpart in the candidates. This section cannot compare them with the literature, because no candidate abstract reports comparable measurements.

## Driver result-size caps and large joins

Its Bacteroidota polysaccharide utilization locus (PUL) analysis produced 723K focal features × 210K contigs, and the 1.3GB serialized result exceeded spark.driver.maxResultSize. The workaround is MinIO staging: coalesce, write parquet, then read locally. [src: gene_function_ecological_agora]

The pitfalls digest reports the same cap elsewhere. In gene_function_ecological_agora, .toPandas() on Spark Connect joins of 1B-row tables filtered to >200K elements via broadcast hit spark.driver.maxResultSize = 1024 MB. The cap cannot be raised with SET spark.driver.maxResultSize at runtime, because the property is read-only after session start. The report's example is 218K Bacteroidota contigs × ~140 features/contig = 30M+ rows × ~50 bytes serialized ≈ 1.5 GB. It calls this a standard pattern for genome-context cross-walks at >200 species. [src: pitfalls]

Other projects hit the same cap:
- In ecotype_env_reanalysis, extracting K. pneumoniae gene-cluster memberships for 250 genomes × ~5,500 genes per genome through a gene-to-junction join exceeded the 1GB default. [src: pitfalls] The query succeeds in Spark but fails when collecting to the driver. [src: pitfalls] The per-species extraction script catches the error with try/except and continues. [src: pitfalls]
- In plant_microbiome_ecotypes, species×OG matrices from the 93M row eggnog_mapper_annotations table can exceed 1024 MiB. [src: pitfalls]
- In snipe_defense_system, the planned COG (clusters of orthologous groups) V defense gene density comparison in SNIPE versus non-SNIPE species could not be completed via REST API, because the 93M × 132M row join requires Spark Connect. [src: snipe_defense_system]

The general rule is that .toPandas() pulls all data to the driver, so filter, join and aggregate in Spark first. [src: pitfalls]

Broadcast joins cause a related failure. Any join touching kbase_uniprot.uniprot_identifier, a 2.5B-row table, can exceed the 1 GB driver cap through broadcast exchange. The recommended fix is SET spark.sql.autoBroadcastJoinThreshold = -1, which forces sort-merge joins. [src: discoveries] In a different project, the same setting was harmful: NB10 hung 17+ min until it was removed. [src: gene_function_ecological_agora] The digest gives the same account: in gene_function_ecological_agora, the setting caused an NB10 KO atlas job to hang for 17+ minutes on a 13.7M × 18K join. The job waited for a shuffle that never materialized, and the 18,989-row species_tax table was below the default 10MB broadcast threshold and would have been auto-broadcast. [src: pitfalls] The reports thus give different outcomes for this setting: it was the fix for the UniProt joins [src: discoveries] and the cause of a hang in NB10. [src: gene_function_ecological_agora, pitfalls] The ecological-agora report lists an "autoBroadcast harmful-default" among its caveats. [src: gene_function_ecological_agora]

BROADCAST hints on small filter tables went the other way. They reduced presence-matrix query time to ~210s per organism when joining gene_genecluster_junction and gene, two billion-row tables. [src: cofitness_coinheritance]

### Unpartitioned billion-row scans

Joining gene_genecluster_junction (~1B rows) with gene (~1B rows) for genome × cluster presence matrices takes 3-5 minutes per species. Neither table is partitioned by gene_cluster_id or genome_id, so every query is a full scan. In Smeli profiling (241 genomes, 6K target clusters), extraction without BROADCAST took ~300s per organism. BROADCAST hints on the filter tables took ~274s, an 8% improvement. A two-stage approach (filter the junction first, then look up genome_ids) took ~310s, with no improvement. The root cause is that both tables are unpartitioned parquet. Partitioning by genome_id (gene) or gene_cluster_id (junction) would dramatically reduce scan time, but requires rebuilding the lakehouse tables. [src: pitfalls] Note that C101–C103 give ~300s baselines, while the earlier ~210s figure [src: cofitness_coinheritance] comes from a different report. Each is stated on its own.

Related slow joins:
- In cog_analysis, the gene → gene_genecluster_junction → gene_cluster → eggnog_mapper_annotations join can be slow for species with >500 genomes. [src: pitfalls]
- In enigma_contamination_functional_potential, separate heavy joins and aggregations over eggnog_mapper_annotations for each mapping mode can stall notebooks. [src: pitfalls]
- In conservation_vs_fitness, extracting cluster representative FASTAs across 154 clades with paginated queries of 5000 rows per batch was orders of magnitude slower than single queries per clade. [src: pitfalls]
- Pangenome pagination with LIMIT/OFFSET needs ORDER BY, or results are inconsistent. [src: pitfalls]

The resistome report avoided billion-row joins by changing the design. Its within-species analysis used a species-level proxy instead of a per-genome Fisher's exact test. Its clinical-exposure analysis is likewise a proxy. [src: amr_environmental_resistome] See [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance]].

Other practices from the reports:
- Querying ANI (average nucleotide identity) for all 13K+ genomes in one IN clause fails or times out, so query each species separately. [src: discoveries] Per-species IN-clause queries scaled to ~5,000 genomes on the Spark Connect kernel. [src: gc_ecotype_ecology] They ran in seconds for species with 50–500 genomes [src: gc_ecotype_ecology] and in seconds-to-a-minute for a 5,000-genome Staph aureus subsample. [src: gc_ecotype_ecology]
- The digest warns that in amr_strain_variation, ANI queries for species with >500 genomes can take 30+ minutes per species and may time out Spark connections. [src: pitfalls] K. pneumoniae (14,240 genomes) and S. aureus (14,526 genomes) generate IN clauses with 14K+ IDs that overwhelm the query planner. [src: pitfalls] These figures come from a different project than the ~5,000-genome result [src: gc_ecotype_ecology], and the quotes give each on its own terms.
- A Pfam-filtered interproscan_domains join to gene_cluster returned ~500K rows in under 90 s in one query for ~20 accessions, with no per-species batching. [src: phage_defense_arsenal]
- The NMDC kraken2_classification_report has ~29M rows. Aggregate each classifier to one row per workflow_run_id before joining metadata, and never scan it unfiltered. [src: euk_in_prok_correlates] See [[entities/kraken2]].
- An explode of eggNOG_OGs across 93.5M gene clusters matched entries against 11,774 dark gene root ortholog groups (OGs). [src: functional_dark_matter]
- An 833M-row scan over 10,750 KOs (KEGG orthologs) was infeasible through Spark Connect in practical time, so Phase 3 was scoped to focused subsets. [src: gene_function_ecological_agora] The architecture census covered 376 KOs across 4 subsets. [src: gene_function_ecological_agora]
- Variable query times of 94s–1642s per species under heavy cluster load led to 2 species lost to S3 read errors. [src: ecotype_functional_differentiation] The report proposes off-peak runs or optimized queries to scale from 15 to all 456 eligible species. [src: ecotype_functional_differentiation]

Small reshaping does not need Spark. Pivoting 49K genomes × 7 CAZy classes took seconds in pandas. [src: cazyme_pangenome_ecology] Pulling 83K genomes × 65 columns of alphaearth_embeddings_all_years into pandas took under a minute. [src: gc_ecotype_ecology]

## Pandas memory limits and explode blow-ups

Pandas spatial-range merges run out of memory at ~10M+ rows and need batching. Sampling 309 random Bacteroidota species still gave a ~24M row × 9 col merge and an out-of-memory failure on a 9GB DataFrame. The PUL and mycolic gene-neighborhood analyses were deferred. [src: gene_function_ecological_agora] See [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]].

The digest explains the mechanism. The in-pandas spatial-range merge of focal and contig features is a Cartesian-product-then-filter pattern. For 80K focal × 21K contigs × ~105 features/contig, the merged DataFrame was ~24M rows × 9 columns ≈ 9 GB, which exhausted a 16 GB driver. In NB26h, 723K focal × 210K contigs failed, and sampling to 309 species still ran out of memory at 80K × 21K. [src: pitfalls]

Row-wise Python loops are a second trap. In NB26e Stage 6, iterrows with a per-row groupby lookup over 27K focal features × 218K contigs ran 30+ minutes without completing. A vectorized pd.merge on contig_id followed by a boolean filter did the same operation in ~10 seconds. Likewise in core_gene_tradeoffs, filtering a 961K-row DataFrame with row-wise apply for orgId/locusId membership was extremely slow, and an inner merge gave the same result in seconds instead of minutes. [src: pitfalls]

Explodes can also blow up. In NB28b, exploding 6.3M gain events × ~20 candidate-donor genera per event gave a 126M-row DataFrame of ~19 GB and exhausted memory. An algebraic replacement (a single join plus subtraction, no explode) let Stage 2b run in 142s. [src: pitfalls]

The report recommends batches of ~10K focal features or a full-Spark Stage 6 filter, estimated at ~1-2 days of engineering. Beyond ~20K focal features × ~20K contigs, it advises full-Spark spatial filters that collect only per-feature aggregates, or batched MinIO staging. It calls these patterns reusable for similar-scale projects. The default driver heap is -Xmx4g, and the report advises raising it for heavy coalesce writes. Its README documents five computational caveats. [src: gene_function_ecological_agora]

## Session and kernel timeouts

On one JupyterHub instance, long-running processes were killed silently after ~17–25 min with no error message, so NB10 and NB10b needed multiple attempts. [src: gene_function_ecological_agora] The digest says the JupyterHub idle-times out kernels without user activity for ~17–25 minutes, silently killing cells such as 30+ min Spark jobs or NB10b M22 attribution at 17M events. [src: pitfalls] The report says the kills are consistent with scheduler or session timeout behavior, not with code errors. [src: gene_function_ecological_agora] Running jupyter nbconvert --execute on notebooks that call spark.sql(...).toPandas() on large results kills the kernel with DeadKernelError. [src: discoveries] Long-running nbconvert notebooks may also time out, so set --ExecutePreprocessor.timeout appropriately. [src: pitfalls]

The workflow that worked:
1. Convert the notebook to a .py script and run it with nohup python3 -u, which removes ipykernel buffering. [src: gene_function_ecological_agora]
2. Save intermediates after each major stage with direct pd.to_parquet. [src: gene_function_ecological_agora]
3. Keep recovery scripts that finish remaining stages, with NB10 finalize and NB10b finalize2 as templates. [src: gene_function_ecological_agora]
4. Write small files before the largest parquet, because the kill seems to fire mid-write on it. [src: gene_function_ecological_agora]

The report calls this reliable despite its added complexity. [src: gene_function_ecological_agora] A second option is to add CSV cache checks to Spark cells, so nbconvert can run locally from cached CSVs after an initial JupyterHub run. The get_spark_session import works from plain Python scripts on JupyterHub, enabling command-line pipelines. The auto-import in the startup file affects only notebook kernels. [src: discoveries]

### Session and import pitfalls

- The get_spark_session import pattern differs across three environments, and the wrong one causes ImportError. [src: pitfalls] Importing from get_spark_session on the cluster fails because that module, scripts/get_spark_session.py, exists only on local machines. [src: pitfalls] A bare get_spark_session() in a JupyterHub CLI script raises NameError, since auto-import applies only to notebook kernels. [src: pitfalls]
- Killing Java processes, for example when cleaning up stale notebook processes, takes down Spark Connect, and get_spark_session() then fails with RETRIES_EXCEEDED or Connection refused. [src: pitfalls]
- In nmdc_community_metabolic_ecology, a Spark temp view may be silently destroyed if Spark Connect reconnects during a cell, for example during an expensive 305M-row full-table scan. [src: pitfalls] Later cells joining against it return 0 rows with no error. [src: pitfalls]
- Spark Connect rejects SELECT DISTINCT combined with an aggregate and no GROUP BY (MISSING_GROUP_BY, SQLSTATE 42803). [src: pitfalls] The rule is to use GROUP BY for grouped aggregations. [src: pitfalls] It was seen in NB03 cell-9, checking the gapmind_pathways score_category distribution. [src: pitfalls]
- One project ran its clustering script outside nbconvert because of long execution times. [src: ecotype_functional_differentiation]

## Type and I/O surprises

- Spark Connect's .write.parquet() writes to cluster storage (S3), not the notebook filesystem. It can report success while leaving only an empty local _SUCCESS marker. [src: phage_defense_arsenal] Workers and driver share no filesystem, so atlas-scale parquets stay MinIO-only. [src: gene_function_ecological_agora]
- df.to_parquet on a Spark-Connect-derived pandas frame fails with "Object of type PlanMetrics is not JSON serializable". [src: gc_ecotype_ecology] Rebuild the frame with pd.DataFrame({c: df[c].to_numpy() for c in df.columns}). [src: gc_ecotype_ecology]
- Pandas frames from Spark Connect .toPandas() have PyArrow ChunkedArray-backed columns, and passing them to spark.createDataFrame() raises a TypeError. [src: pitfalls] This blocks the pull-to-pandas, filter, register-as-temp-view pattern. [src: pitfalls]
- np.random.choice() on Python strings returns numpy str_ objects, and PySpark createDataFrame() cannot infer their schema. [src: pitfalls]
- Many databases store numeric values as strings, including all kescience_fitnessbrowser columns and kbase_genomes coordinates and lengths, so cast before comparing. [src: pitfalls] Numeric columns can also arrive as strings through .toPandas(). [src: pitfalls] gtdb_metadata GC content and genome size are string-typed and need a numeric cast. [src: gc_ecotype_ecology] The checkm columns are also strings; all 293K genomes passed the quality flag. [src: gc_ecotype_ecology]
- In nmdc_community_metabolic_ecology, Spark DECIMAL columns such as centrifuge_gold.abundance arrive as Python decimal.Decimal after .toPandas(). [src: pitfalls] Arithmetic with floats then raises TypeError. [src: pitfalls] Cast to DOUBLE in SQL or use .astype(float) after collection. [src: pitfalls] The literal 1.0 is DECIMAL(2,1) in Spark, so AVG(CASE WHEN condition THEN 1.0 ELSE 0.0 END) also returns DECIMAL. [src: pitfalls] It was observed in NB03 for centrifuge_gold.abundance (cell-15) and gapmind_pathways AVG aggregates (cell-11/18). [src: pitfalls]

## REST API errors

For the REST API, a 504 means the query took too long: simplify it, add filters or use Spark directly. A 524 means the server did not respond: retry after a few seconds. A 503 "cannot schedule new futures after shutdown" means a restarting Spark executor: wait 30s and retry. The pangenome API digest likewise lists transient 503 and 504 errors on large queries, with retries or per-species batches as the remedy. An empty response may mean a silently failed query, so check the syntax. [src: pitfalls]

The /count endpoint frequently errors or times out on tables Spark handles instantly. The /schema endpoint often times out for large tables, and DESCRIBE database.table through /query is more reliable. For rarely accessed databases, including phagefoundry_strain_modelling, Spark warm-up can let /count return correct results while /query and /sample return 0 rows or empty results. The workaround is to verify with /count and retry /query with exponential backoff, which may take several minutes. [src: pitfalls]

## Open Directions

- Test autoBroadcastJoinThreshold = -1 on the UniProt joins and on the NB10 workload, to see which join shapes it helps or hurts.
- Implement the batched or full-Spark Stage 6 filter for the Bacteroidota PUL analysis and measure its real cost against the 1-2 day estimate.
- Rerun the ecotype analysis off-peak across all 456 eligible species and record query times against cluster load.
- Measure the actual idle-timeout threshold on JupyterHub to test the scheduler explanation.
- Rerun the proxy resistome analyses per genome with sort-merge joins, to check how far the species-level proxies differ.
- Time presence-matrix extraction on a copy of gene and gene_genecluster_junction partitioned by genome_id and gene_cluster_id, to test the digest's root-cause claim.
