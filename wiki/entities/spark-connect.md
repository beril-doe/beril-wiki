---
type: "Method"
description: "The Spark client-server interface used by Lakehouse notebooks, with strict SQL, result-size caps and fragile temporary views."
sources: ["summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/pitfalls.md"]
---
# Spark Connect

Spark Connect is the Spark client-server interface used by Lakehouse notebooks. Its reported pitfalls include strict SQL, result-size caps and fragile temporary views. [src: pitfalls] The evidence is a set of pitfalls from several projects, mostly single-project observations. [src: gene_function_ecological_agora, pitfalls] For wider context see [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]] and [[summaries/pitfalls]].

## Key facts

- The conservation_vs_fitness project reports that the Spark Connect service runs as a Java process on port 15002. [src: pitfalls]
- On the gene_function_ecological_agora JupyterHub setup, Spark Connect does not share a filesystem between workers and driver. Atlas-scale parquets therefore stay MinIO-only. [src: gene_function_ecological_agora]

## SQL strictness

Spark Connect's SQL (structured query language) analyzer rejects `SELECT DISTINCT` combined with an aggregate function when no `GROUP BY` is present. The error is `MISSING_GROUP_BY`, SQLSTATE 42803. The pitfalls digest calls this a strict standard-SQL interpretation. It differs from DuckDB and SQLite, which accept the syntax. [src: pitfalls]

## Result-size caps

In gene_function_ecological_agora, joins of 1B-row tables were filtered to >200K elements via broadcast. Calling `.toPandas()` on the result hit `spark.driver.maxResultSize = 1024 MB`. It raised `Total size of serialized results bigger than spark.driver.maxResultSize`. `SET spark.driver.maxResultSize` cannot raise the cap at runtime, because the property is read-only after session start. [src: pitfalls]

## Pandas conversion problems

- Pandas DataFrames from Spark Connect `.toPandas()` have PyArrow `ChunkedArray`-backed columns. Passing them back to `spark.createDataFrame()` raises `TypeError: Cannot convert pyarrow.lib.ChunkedArray to pyarrow.lib.Array`. [src: pitfalls] This blocks the common pattern of pulling data to pandas, filtering it, and registering it as a Spark temp view. [src: pitfalls]
- `df.to_parquet` on a Spark-Connect-derived pandas DataFrame fails with `TypeError: Object of type PlanMetrics is not JSON serializable`. [src: gc_ecotype_ecology] The gc_ecotype_ecology workaround rebuilds the frame as `pd.DataFrame({c: df[c].to_numpy() for c in df.columns})`. This strips the Spark-side metadata before pyarrow serialization. [src: gc_ecotype_ecology] See [[summaries/gc_ecotype_ecology__REPORT]].

## Fragile temporary views

In nmdc_community_metabolic_ecology, a Spark temp view registered in one cell may be silently destroyed if Spark Connect reconnects during that cell. An expensive 305M-row full-table scan is one example trigger. Later cells that JOIN against the lost view return 0 rows with no error. [src: pitfalls]

## Process loss and recovery

Killing Java processes, for example when cleaning up stale notebook processes, takes down Spark Connect. `get_spark_session()` then fails with `RETRIES_EXCEEDED` or `Connection refused`. Recovery means logging out of JupyterHub and starting a new session. Then run `get_spark_session()` from a notebook to restart the daemon. It cannot be restarted from the CLI. [src: pitfalls]
