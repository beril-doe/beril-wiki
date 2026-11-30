---
type: "Concept"
description: "Covers how Iceberg metadata queries, namespace aliases and permission surfaces behave when auditing lakehouse databases; stops at this access pattern."
sources: ["summaries/gene_function_ecological_agora__REPORT.md", "summaries/nmdc_context_audit__REPORT.md", "summaries/pitfalls.md"]
---
# Metadata introspection versus data-read access in Spark-based catalogs

Metadata introspection and data reads are separate access surfaces when auditing KBase Data Lakehouse databases through Spark. [src: nmdc_context_audit] The evidence comes mainly from one audit (nmdc_context_audit) plus the central pitfalls digest. It describes this access pattern rather than a general rule for every catalog. See [[entities/kbase-data-lakehouse]] and [[entities/nmdc-integrated-collections]] for context.

## Metadata queries are cheap and data reads can succeed where introspection fails

Row counts on all NMDC tables return instantly through Iceberg metadata with SELECT COUNT(*). This includes nmdc.results.annotation_kegg_orthology, which has 1.83B rows. Cataloguing scale is therefore cheap and need not be avoided. [src: nmdc_context_audit]

Introspection is a different matter. DESCRIBE DATABASE EXTENDED kbase.nmdc_* raises ForbiddenException for a kesciencero/microbialdiscoveryforge principal, even though COUNT(*) on the same tables succeeds. The audit concludes that metadata introspection and data reads have different access surfaces. As a result, some metadata, such as steward-authored notes if any exist, could not be captured. [src: nmdc_context_audit]

Catalog verification can also show absence. In a separate report, genomad_mobile_elements was found not to be ingested in the Lakehouse. [src: gene_function_ecological_agora]

## Namespace aliases

get_databases() returns both the dotted Iceberg alias (nmdc.metadata) and the underscore Hive alias (nmdc_metadata) for every tenant database. Deduplicate to the dotted form before iterating, or the audit double-counts. The audit treats the broader dotted-versus-underscore migration as already documented repo-wide in docs/pitfalls.md. Its own note covers only the both-forms delta. [src: nmdc_context_audit] See [[concepts/lakehouse-namespace-migration-tenancy-and-authentication]].

The pitfalls digest advises against hardcoding either form. It recommends live, access-aware catalog discovery to resolve the current address of a collection. That means SET plus parsing spark.sql.catalog.*, or the notebook helpers. [src: pitfalls]

## Reading permission errors

When a query fails because the current user lacks access to a table, the underlying error can say S3 access denied, 403 Forbidden, Token denied or AccessControlException. These are internal authorization signals, not meaningful to a researcher. Access errors are expected when exploring databases the user has not been granted. The pitfalls digest says to treat them as a permissions prompt, not an error condition. [src: pitfalls]

## Open Directions

- Run DESCRIBE DATABASE EXTENDED under principals with different grants, and compare the results with COUNT(*) on the same tables. This would show whether the ForbiddenException is specific to the kesciencero/microbialdiscoveryforge principal.
- Write an audit helper that deduplicates get_databases() to dotted names and records, for each database, whether introspection and counts succeed. This would give a reusable access-surface map.
- Re-run the NMDC audit with a principal that can read database descriptions. This would recover any steward-authored notes missed so far.
