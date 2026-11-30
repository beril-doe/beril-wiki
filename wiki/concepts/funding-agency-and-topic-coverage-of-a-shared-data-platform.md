---
type: "Concept"
description: "How tables in a multi-tenant data lakehouse distribute across funding agencies, tenants and biological topics, including ownership concentration and breadth versus depth; stops at project-level usage."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/nmdc_context_audit__REPORT.md"]
---
# Funding-agency and topic coverage of a shared data platform

The KBase Data Lakehouse inventory holds 1,740 deduplicated tables across 119 databases, 17 tenants, 10 funding agencies / programs and 17 biological topics. DOE-BER supplies the largest share of tables and is the only agency covering all 15 biological topics. The evidence comes from one inventory report (see [[summaries/berdl_data_atlas__REPORT]]), plus one audit of "nmdc" names. Two tenant-to-agency mappings remain unverified. [src: berdl_data_atlas]

## Funding agencies

DOE dominates at ~78% of tables: DOE-BER 63%, DOE BRaVE 14%, DOE/NSF 0.6% and DOE-FE 0.4%. DOE-BER is described as the broad backbone: it supplies 63% of tables and appears in 80% of BERIL projects. It spans 15 / 15 biological topics in the topic map. The report states the topic count as 15 for the map and 17 for the whole inventory, and the claims do not reconcile the two numbers. [src: berdl_data_atlas]

ARPA-H (PROTECT) contributes 4% of tables and spans 6 topics. NSF (Planet Microbe) contributes 3.5%. DOI (USGS) and the academic / multi / user namespaces fill the rest. The report lists Defense / HHS as mono-topic: PhageFoundry, entirely in mobile_phage. That mapping was later corrected, because user-confirmed corrections assign phagefoundry to DOE BRaVE and msyscolo to DOE/NSF, replacing the initial likely Defense/HHS and NSF/USDA inferences. [src: berdl_data_atlas] The Defense / HHS line therefore reflects the earlier inference.

NSF (Planet Microbe), DOE-FE (NETL) and DOI (USGS) are narrow in topic but cover unique sample types. The report proposes them as external validation sets for DOE-BER-anchored analyses, because their sample provenance is unique (open ocean, produced waters). [src: berdl_data_atlas] See [[entities/planet-microbe]].

## Topics

Three topics hold most tables. field_observational is 40% of tables, dominated by ENIGMA SDT/DDT structure. mobile_phage is 14% (PhageFoundry). fitness_phenotype is 11%. genome is 6.4%. Everything else is under 4%. The unclassified residual is 0.9% (16 rows), all personal scratch or one-off survey data. [src: berdl_data_atlas]

Six topics are more than 75% single-owner, for example mobile_phage 96% PhageFoundry, pangenome 79% kbase, and reference_protein 78% refdata. Seven topics are cross-tenant, with a top-tenant share of 55% or less. Taxonomy spans 12 tenants and is the broadest cross-tenant surface. [src: berdl_data_atlas] Related: [[entities/phagefoundry]], [[entities/kbase-ke-pangenome]].

## Tenants: breadth versus depth

The report's notebook computes a per-tenant synergy capacity, defined as distinct topics × entropy. [src: berdl_data_atlas] The tenants below are listed by entropy.

| Tenant | Topics | Entropy | Description |
|---|---|---|---|
| kbase | 10 | 2.87 | most even cross-topic tenant, biological reference hub [src: berdl_data_atlas] |
| nmdc | 11 | 2.61 | broadest coverage [src: berdl_data_atlas] |
| protect | 6 | 2.37 | punches above its size [src: berdl_data_atlas] |
| kescience | 11 | 1.83 | knowledge-engine layer [src: berdl_data_atlas] |
| enigma | 5 | 0.43 | deep but narrow [src: berdl_data_atlas] |

The phagefoundry and usgs tenants are mono-topic. [src: berdl_data_atlas] See [[entities/enigma]] and [[entities/protect-genome-depot]].

## Labels and attribution

An audit found that 20 database names containing "nmdc" resolve to 7 real, maintained resources across three tenants and six provenance classes. Two of the four databases in the nmdc tenant are externally re-hosted data, not NMDC output. For the nmdc tenant, table counts therefore do not show what NMDC produced. The classes are inferred from schema, table properties, tenant metadata and prior usage, because no ingestion manifest is exposed in the catalog. [src: nmdc_context_audit] See [[concepts/provenance-overloading-of-dataset-labels-in-the-data-lakehouse]] and [[entities/nmdc-integrated-collections]].

## Caveats

The evaluation and lambda tenants are unmapped to agencies (4 tables total), and the report says they need verification against program documentation. [src: berdl_data_atlas]

## Open Directions

- Verify the evaluation and lambda mappings against program documentation, to close the agency gap.
- Re-run the agency × topic heatmap after the phagefoundry and msyscolo corrections, to replace the earlier Defense / HHS reading.
- Reconcile the 15-topic and 17-topic counts, to state what DOE-BER coverage means for the whole inventory.
- Use Planet Microbe, NETL and USGS tables as external validation of DOE-BER-anchored analyses, to test whether results hold beyond the backbone.
- Compare table share with realized use per tenant, as in [[concepts/realized-versus-theoretical-cross-collection-data-reuse]], to see whether the dominant topics are also the ones projects use.
- Check the audit blind spots in [[concepts/audit-blind-spots-in-inventories-of-data-and-its-use]] against this inventory.
