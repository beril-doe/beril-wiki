---
type: "Concept"
description: "Covers table addressing during the Delta-to-Iceberg migration, tenant naming for ingestion, access-denied errors and auth-token handling; stops at query execution performance."
sources: ["summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/nmdc_context_audit__REPORT.md", "summaries/pitfalls.md"]
---
# Lakehouse namespace migration, tenancy and authentication

This page covers table addressing during the Delta-to-Iceberg migration of the [[entities/kbase-data-lakehouse|KBase Data Lakehouse]], tenant naming for ingestion, access-denied errors and auth-token handling. It stops at query execution performance.

Collections are migrating from Delta to Iceberg, which changes table addresses from underscore-joined to dotted form. Most guidance comes from the central pitfalls digest ([[summaries/pitfalls]]). [src: pitfalls] Single-project observations sit alongside it, such as the catalog check on `genomad_mobile_elements` and the access gap seen in the NMDC audit. [src: gene_function_ecological_agora, nmdc_context_audit]

## Table addressing during the Delta-to-Iceberg migration

Iceberg tables use dotted `catalog.namespace.table` addresses. The old Delta convention joined these parts with underscores, so `kbase.ke_pangenome.genome` was previously `kbase_ke_pangenome.genome`. Only the leading underscore changes; the table name stays the same. [src: pitfalls]

Migration is incomplete. If a dotted namespace cannot be found, the collection may still be Delta-only, and the underscore form is then the correct address. The pitfalls digest recommends the dotted form for migrated collections, with an underscore fallback when the dotted name is not found. It also advises against hardcoding either form. It recommends live, access-aware catalog discovery instead, using `SET` with parsing of `spark.sql.catalog.*`, or the notebook helpers. [src: pitfalls]

Older files cause failures. A query copied verbatim from an older project's README, REPORT, notebook or `.py` file uses the underscore form. It can fail against the migrated catalog with `TABLE_OR_VIEW_NOT_FOUND` or an unresolved-relation error. Hundreds of completed-project files reference underscore-form names such as `kbase_ke_pangenome`, and those archived files are intentionally not rewritten. [src: pitfalls]

The nmdc_context_audit report notes that the broader dotted-versus-underscore migration is already documented repo-wide in `docs/pitfalls.md`. Its own note covers only the `get_databases()`-returns-both-forms delta. [src: nmdc_context_audit] See [[summaries/nmdc_context_audit__REPORT]].

Migration state also affects which tables exist. One report proposed splitting COG (clusters of orthologous groups) category L clusters into IS-element loci and true DNA (deoxyribonucleic acid) repair loci (recA, mutL, uvr*). It would use `bakta_amr` or `genomad_mobile_elements` cross-references, "if available in the current" migration state. [src: gene_copy_number_variation] A catalog check in another report found that `genomad_mobile_elements` is not ingested. [src: gene_function_ecological_agora] See [[entities/cog-category-l-replication-recombination-and-repair]] and [[summaries/gene_copy_number_variation__REPORT]].

## Tenant naming for ingestion

The tenant is the database prefix. For example, `kbase_ke_pangenome` belongs to tenant `kbase`, and `kescience_mgnify` belongs to tenant `kescience`. The `kbase_ke_pangenome` database lives under the `kbase` tenant, not `kbase_ke`. If an error shows the physical path, such as `s3a://cdm-lake/tenant-sql-warehouse/kbase/...`, the tenant is the path segment after `tenant-sql-warehouse/`. [src: pitfalls]

For `data_lakehouse_ingest`, the correct configuration for this database is tenant `kbase` and dataset `ke_pangenome`. [src: pitfalls] Two configurations are wrong:
- Tenant `kbase_ke` leaves the user without access and falls back to the personal warehouse. [src: pitfalls]
- Dataset `kbase_ke_pangenome` with tenant `kbase` creates `kbase_kbase_ke_pangenome`. [src: pitfalls]

In bakta_reannotation, the `tenant` field is the MinIO governance group name, not the database prefix. The library prepends it to `dataset` to form the namespace. To verify tenant access, use `get_group_sql_warehouse(tenant_name)`. An `ErrorResponse` with error 20040 means the user is not in that group. [src: pitfalls]

The `/berdl-ingest` `initialize()` function works off-cluster only. On JupyterHub, the report recommends bypassing it and building Spark and MinIO clients directly. [src: pitfalls]

## Access-denied errors

Access failures on tables can appear as `S3 access denied`, `403 Forbidden`, `Token denied` or `AccessControlException`. These are internal authorization signals, not technical faults. Such errors are expected when exploring databases the user has not been granted. The report says to treat them as a permissions prompt, not an error condition. The suggested route to request access is the Tenant Browser. [src: pitfalls]

Different operations can have different access surfaces. In nmdc_context_audit, `DESCRIBE DATABASE EXTENDED kbase.nmdc_*` raised `ForbiddenException` for a `kesciencero`/`microbialdiscoveryforge` principal, even though `COUNT(*)` on the same tables succeeded. As a result, some metadata, such as steward-authored notes if any exist, could not be captured. [src: nmdc_context_audit] See [[concepts/metadata-introspection-versus-data-read-access-in-spark-based-catalogs]].

## Authentication tokens

The `.env` variable is `KBASE_AUTH_TOKEN`, not `KB_AUTH_TOKEN`. A report on snipe_defense_system notes that this token can expire during long analysis sessions. When that happens, all API (application programming interface) calls return 401/403 errors. On JupyterHub, a fresh token is always available at `~/.berdl_kbase_session`. The IPython startup script `05-token-sync.py` syncs it every 30 seconds. The `.env` file is not updated automatically, so long-running CLI sessions outside JupyterHub need a manual re-export. The checklist advises checking `~/.berdl_kbase_session` if the `.env` token fails. [src: pitfalls]

A related network issue appeared in essential_metabolome. Off-cluster `mc` (MinIO client) commands time out unless proxy environment variables are set. [src: pitfalls]

## Open Directions

- Audit the live catalog to list which collections are dotted-only, underscore-only or both. This would replace the current guidance that migration is "still ongoing" with a concrete map.
- Test whether `get_group_sql_warehouse` and `DESCRIBE` permissions diverge across principals. This would show how widespread the metadata-versus-data access gap is beyond the NMDC case.
- Re-check whether `genomad_mobile_elements` or `bakta_amr` has been ingested. The IS-element versus DNA repair split of COG L clusters depends on it.
- Measure how often long sessions hit token expiry, to decide whether an automatic refresh outside JupyterHub is worth building.
