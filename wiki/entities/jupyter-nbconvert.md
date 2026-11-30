---
type: "Method"
description: "Headless notebook execution tool used for long pipelines, with timeout and in-place output-loss caveats."
sources: ["summaries/discoveries.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/pitfalls.md"]
aliases: ["nbconvert"]
---
# jupyter nbconvert

This page is about jupyter nbconvert (also called nbconvert), a headless notebook execution tool used for long pipelines. Notebooks can be executed headlessly with it. [src: pitfalls] The evidence is practical failure reports from separate projects. They describe distinct failure modes: kernel death on large results, silent death of long jobs, and outputs not written back under `--inplace`. [src: discoveries, gene_copy_number_variation, pitfalls]

## Key facts

Notebooks can run headlessly with `jupyter nbconvert --to notebook --execute notebook.ipynb --output notebook_executed.ipynb --ExecutePreprocessor.timeout=7200`. The kernel that nbconvert spawns has `get_spark_session()` available. [src: pitfalls]

Long notebooks may time out, so the `--ExecutePreprocessor.timeout` setting must be chosen with care. For presence-matrix extraction, one report recommends `ExecutePreprocessor.timeout=3600`. [src: pitfalls]

## Failure modes

### Large results and long jobs

Running nbconvert on notebooks that call `spark.sql(...).toPandas()` on large result sets kills the kernel with a DeadKernelError. [src: discoveries] In the gene_copy_number_variation project, a background nbconvert of the extraction loop died silently after ~1.5 hr. The notebook file was unchanged, and only an intermediate CSV had been written. [src: gene_copy_number_variation]

In gene_function_ecological_agora, long-running Python processes on the project's JupyterHub were killed silently after ~17–25 min. NB10 and NB10b each needed several attempts. The report calls this consistent with cluster scheduler or session timeout behavior, not code errors. The inline 5-rank loop ran in 13 s, and the problem appeared only in long sessions. [src: gene_function_ecological_agora]

### Lost outputs with --inplace

The genome_depot_enigma project reports that on JupyterHub, `jupyter nbconvert --to notebook --execute --inplace` can exit with code 0 and still leave zero cell outputs on disk. The cells ran, but the outputs were never written back. This is a particular problem when a pre-flight cell raises an intentional `RuntimeError` (the `CONFIRMED = False` pattern used by `/berdl-ingest`), because the plan that was meant for inspection is lost. Even `--allow-errors` may not make the outputs persist. [src: pitfalls]

## Workarounds

- Write outputs to a separate file with `--output`. For long production ingests, run the same logic as a standalone Python script, so stdout and stderr stream to a log file. [src: pitfalls]
- Convert the notebook to a plain `.py` script and run it with `nohup python3 -u script.py`. This removes ipykernel buffering and makes backgrounding predictable. [src: gene_function_ecological_agora]
- Add cache-check logic to Spark cells (load a CSV if the path exists, otherwise run Spark). Then nbconvert can run the notebook locally from cached CSVs after the first JupyterHub run. Capture live Spark outputs interactively on JupyterHub, not through nbconvert. [src: discoveries]
- Two projects moved long Spark work into standalone scripts. `src/run_clustering.py` (ecotype clustering and COG profiling, where COG means clusters of orthologous groups) ran outside nbconvert because of long execution times. [src: ecotype_functional_differentiation] `src/extract_multi_species.py` is a resumable per-species Spark extraction script. It replaced the fragile `nbconvert --execute` path used in the first NB02 attempt. [src: gene_copy_number_variation]

See also [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]], [[concepts/notebook-provenance-and-session-isolation-in-agent-assisted-analysis]] and [[entities/spark-extraction-of-per-species-pangenome-copy-counts]].
