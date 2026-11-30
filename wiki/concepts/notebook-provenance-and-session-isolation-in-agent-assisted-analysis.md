---
type: "Concept"
description: "Covers how interactive agent sessions, shared git clones, in-place notebook execution and review workflows can leave results without reproducible code history; stops at data-access issues."
sources: ["summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Notebook provenance and session isolation in agent-assisted analysis

This page is about notebook provenance and session isolation in agent-assisted analysis. It covers how interactive agent sessions, shared git clones, in-place notebook execution and review workflows can leave results without reproducible code history.

The evidence is mostly a central digest of pitfalls ([[summaries/pitfalls]]), plus single-project cases. Each case is one observation, not a systematic survey. [src: pitfalls]

## Results without committed code

Interactive analysis can produce committed figures and data while the producing code stays only in the session transcript. The project then looks reproducible, because the README, runtime tables and REPORT cite notebooks NB08, NB09 and NB10. But `git log` finds no notebook history for those names. Reviewers who take the plan and report at face value miss the gap. [src: pitfalls]

In genotype_to_phenotype_enigma, three notebooks (NB08, NB09, NB10), covering the entire Act II/III closing, existed only as outputs. Reconstruction took a few hours once the gap was found. The digest says this is especially easy to trip over late in a project, during synthesis, when no fresh notebooks are being created. [src: pitfalls]

The digest recommends the following:
- Move figure-building logic from a REPL into a numbered notebook before saving results. [src: pitfalls]
- Before `/submit` or any milestone commit, run `git log --all --oneline -- projects/{project_id}/notebooks/NB*.ipynb` to check that every NBxx referenced in the README or plan has real history. [src: pitfalls]
- If you reconstruct notebooks, record it in the revision history of `RESEARCH_PLAN.md`, so reviewers can tell "interactive original" counts from "reproducible re-run" counts. [src: pitfalls]

Other projects handle this through explicit provenance notes. In ibd_phage_targeting, NB05 was run through `run_nb05.py` because of an environment-specific numpy.bool serialization problem in the nbconvert save path. The report treats the outputs pre-populated in the committed notebook as authoritative. [src: ibd_phage_targeting] In harvard_forest_warming, the `data/*.tsv*` files are gitignored and regenerable from notebooks. The committed inputs are notebooks, figures, `c_cycling_kos.tsv` and markdown documents. [src: harvard_forest_warming]

In plant_microbiome_ecotypes, the NB04 genus-level logistic-regression cell called bare `logit` although the import was `statsmodels.formula.api as smf`. The cell was replaced with a markdown reroute to NB14's cluster-robust generalized linear model (GLM), and the original code was kept verbatim for chronology. [src: plant_microbiome_ecotypes] The gene_function_ecological_agora report likewise keeps a chronological trail of reviews, diagnostics and methodology revisions (M1–M26) across 28 notebooks and 4 phases plus a synthesis pass. [src: gene_function_ecological_agora]

## Notebook execution failures

The cases below differ in cause: a silent death of a long job, lost outputs after a reported success, empty outputs from script prototyping, an invalid notebook file, and overwritten variables. [src: gene_copy_number_variation, pitfalls] See [[entities/jupyter-nbconvert]].

- In gene_copy_number_variation, a background `jupyter nbconvert --execute` of a long Spark extraction loop died silently after about 1.5 hr. The notebook file was unchanged and only an intermediate CSV was written. [src: gene_copy_number_variation] See [[entities/spark-extraction-of-per-species-pangenome-copy-counts]].
- The genome_depot_enigma project reports that on its JupyterHub, `nbconvert --to notebook --execute --inplace` can exit with code 0 yet leave zero cell outputs on disk, even though the kernel ran the cells. [src: pitfalls] This is particularly problematic when a `/berdl-ingest` pre-flight cell deliberately raises `RuntimeError` (the `CONFIRMED = False` pattern), because the plan meant for inspection is lost. [src: pitfalls] Even `--allow-errors` may not make outputs persist. [src: pitfalls]
- The digest advises writing to a separate file with `--output`. For long production ingests, it advises running the logic as a standalone Python script with stdout/stderr logged. [src: pitfalls]
- In env_embedding_explorer, prototyping as scripts led to committed notebooks with empty output cells. [src: pitfalls] `/synthesize` reads notebook outputs, the `/submit` reviewer checks them, and readers rely on them, so empty notebooks fail all three uses. [src: pitfalls] The fix is to execute notebooks before committing and to load cached results for expensive steps such as UMAP (uniform manifold approximation and projection). [src: pitfalls]
- Replacing a code cell with `NotebookEdit` can produce a cell without `outputs` and `execution_count`, and `nbconvert --execute` then fails with `NotebookValidationError`. [src: pitfalls] The digest's fix sets `outputs` to an empty list and `execution_count` to None for code cells that lack them. [src: pitfalls]
- In metal_specificity, reusing generic names such as `odds, p = stats.fisher_exact(table)` let a second test overwrite the first. A summary cell then printed wrong values under wrong labels. [src: pitfalls] The recommended fix is a descriptive variable name for each test. [src: pitfalls]

## Shared clones and concurrent sessions

Two agent sessions in one clone share one `.git` directory and one working tree. A checkout in one session makes branch-specific files vanish for the other. Later commits land on whichever branch HEAD points to. [src: pitfalls]

On 2026-04-24, during ibd_phage_targeting NB00 work, a second Claude process (PID 22230) checked out the plant_microbiome_ecotypes branch while a long nbconvert run was in progress. The first session's next commit landed on the plant-microbiome branch. README.md and RESEARCH_PLAN.md appeared missing. Both files were still safe in git on the ibd branch. The digest says a "missing" file the agent thought it had just committed is almost always a wrong-branch commit or background checkout, not a deletion. [src: pitfalls]

Recommended practice:
- Record the intended branch at session start and run `git branch --show-current` before every commit. [src: pitfalls]
- To recover a wrong-branch commit, cherry-pick it onto the correct branch and reset the stray branch. No data is lost while the commit is recoverable via `git reflog`. [src: pitfalls]
- Use git worktrees. Each has its own HEAD and working tree but shares one object store, so a checkout in one does not affect another. [src: pitfalls]

## Review workflows

Review can miss gaps. In ibd_phage_targeting, two independent standard `/berdl-review` runs found no critical issues in the pre-repair NB04. An adversarial reviewer found 5 critical and 6 important issues, which NB04b and NB04c empirically confirmed. The original NB04, committed 2026-04-24, was superseded by a seven-notebook pipeline. [src: ibd_phage_targeting] Separately, the digest notes that downstream reviewers who read the plan and REPORT at face value miss an absent notebook history. [src: pitfalls] By contrast, the gene_function_ecological_agora standard review of 2026-04-29 called the project "exceptionally comprehensive" and a model for computational reproducibility, with 5 nice-to-have suggestions and no critical or important issues. [src: gene_function_ecological_agora] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

Reviewer tooling adds its own failure modes:
- In fitness_effects_conservation, a `/submit` reviewer subprocess that resolves `projects/{id}/` relative to its own working directory can write `REVIEW.md` to `projects/{id}/projects/{id}/REVIEW.md`. [src: pitfalls]
- `codex exec` in a restricted sandbox can fail with DNS or connection errors because network egress is off. [src: pitfalls] The digest suggests a minimal smoke test, `codex exec "Reply with exactly: ok"`, with network permissions before rerunning the full reviewer. [src: pitfalls]
- Long inline system prompts can make `codex exec` unstable. [src: pitfalls] Compact prompts that point to an on-disk prompt file and write to `projects/{id}/REVIEW.md` have been more reliable in BERIL submit workflows. [src: pitfalls]

## Document structure conventions

In cofitness_coinheritance, computed phi coefficients and summary tables went into `data/results/`, not flat in `data/` as the BERIL pattern requires. The observatory uses a three-file structure. README is a concise overview with links, RESEARCH_PLAN holds hypothesis and approach, and REPORT holds full findings. essential_genome is the canonical example. The `/synthesize` skill instructed that detailed findings go in README.md, which conflicts with this structure and makes the README too long. The corrected workflow puts Key Findings, Results, Interpretation, Literature Context, Limitations, Future Directions, Visualizations and Data Files in REPORT.md. It keeps README.md to a Status line, an Overview, Quick Links and project metadata. [src: pitfalls]

## Open Directions

- Audit every project's README and REPORT for NBxx references and compare them with `git log` notebook history. This would show how common the missing-history gap is beyond genotype_to_phenotype_enigma.
- Check committed notebooks across projects for empty output cells or zero outputs, to measure how often in-place execution lost results.
- Test whether worktree-per-session isolation removes wrong-branch commits in multi-session use. The evidence so far is one observed incident.
- Compare adversarial and standard review on the same notebooks, with provenance checks added, to see which gaps each catches.
