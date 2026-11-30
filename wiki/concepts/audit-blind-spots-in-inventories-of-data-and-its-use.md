---
type: "Concept"
description: "Undercounting and double-counting risks in table inventories and README-based usage audits, including unmapped tenants and missing deduplication; stops at remedies for specific projects."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/berdl_data_atlas__REPORT.md", "summaries/discoveries.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/nmdc_context_audit__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md"]
---
# Audit blind spots in inventories of data and its use

This page is about audit blind spots in inventories of data and its use. Table inventories and README-based usage audits can undercount or double-count what the KBase Data Lakehouse holds. The main cases come from one inventory report ([[summaries/berdl_data_atlas__REPORT]]) and an NMDC context audit, with smaller cases from other projects. [src: berdl_data_atlas, nmdc_context_audit] The risks come from the reports' own caveats and are not quantified here. The platform is the [[entities/kbase-data-lakehouse|KBase Data Lakehouse]].

## Literature Context

The single candidate paper is a review of data management and sharing in experimental biomedical research. It is an abstract-only source, and it is not an audit of data inventories or of data reuse [PMID 38451234](https://pubmed.ncbi.nlm.nih.gov/38451234/). Its relevance is therefore general. It argues that well-organized and well-documented data are central to scientific integrity and reproducibility, and that data management covers organization, documentation, storage, sharing and preservation [PMID 38451234](https://pubmed.ncbi.nlm.nih.gov/38451234/). It also says that accurate documentation and extensive metadata matter, and that well-managed data can be revisited and contribute to cumulative knowledge [PMID 38451234](https://pubmed.ncbi.nlm.nih.gov/38451234/). The review adds that publicly funded research carries a responsibility for transparency, for resource allocation and for avoiding redundancy. It also notes that funding agencies increasingly expect standards, comprehensive documentation and wide sharing of data and code [PMID 38451234](https://pubmed.ncbi.nlm.nih.gov/38451234/).

The corpus findings fit this general framing but go beyond what the abstract reports. The review gives no evidence on undercounting or double-counting in catalog inventories. It says nothing about prefix-based grouping, duplicate catalog aliases or README-based usage audits. The corpus makes these points from its own project audits. NMDC-related databases (nmdc_arkin, nmdc_mags and nmdc_neon) sit in kbase and are invisible to anyone browsing the nmdc tenant. get_databases() returns both dotted and underscore aliases, so results must be deduplicated. The BERDL Data Atlas (berdl_data_atlas) does not deduplicate across tenants, and its README-based tenant breadth is a lower bound. These are novel, project-specific observations. The literature candidate does not support or contradict them.

The review's emphasis on documentation, metadata and avoiding redundancy is consistent with the corpus's concern with mapping tenants to agencies. The evaluation and lambda tenants (4 tables total) remain unmapped, and their mappings are not yet verified by program documentation. It is also consistent with the concern about overlapping records, such as UniProt entries held in both refdata and kbase. The link is only conceptual, because the review is a general best-practice summary and does not measure audit blind spots. The open directions on the hub page, including scanning research plans and notebooks, using COUNT(DISTINCT) on entity keys and testing value-space overlap beyond UC1, therefore rest on the corpus's own evidence. See [[concepts/realized-versus-theoretical-cross-collection-data-reuse]] and [[concepts/join-key-validity-and-identifier-format-mismatches]].

## Undercounting risks

Inventories miss data because of how they group, map or search. [src: berdl_data_atlas, discoveries, nmdc_context_audit]

- **Catalog-prefix grouping hides databases.** Three NMDC-related databases (nmdc_arkin, nmdc_mags and nmdc_neon) sit in the kbase catalog, outside the nmdc tenant. Anyone browsing the nmdc tenant cannot see them. [src: nmdc_context_audit] The inventory tool groups purely by catalog prefix, so kbase.nmdc_* is never linked back to NMDC. [src: nmdc_context_audit]
- **Static inventories lag.** Historical static inventory files fell behind the live catalog. They omitted several databases that matter for gut-microbiome and phage work. [src: discoveries]
- **Unmapped tenants.** The evaluation and lambda tenants (4 tables in total) have no verified agency mapping. [src: berdl_data_atlas] The report says program documentation must verify both. [src: berdl_data_atlas] User-confirmed corrections for phagefoundry (DOE BRaVE) and msyscolo (DOE/NSF) replaced earlier "likely" inferences of Defense/HHS and NSF/USDA. [src: berdl_data_atlas] These corrections are already in data/tenant_to_agency.csv. [src: berdl_data_atlas] See [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform]] and [[entities/phagefoundry]].
- **Residual classification.** The unclassified residual is 0.9% (16 rows), all personal scratch or one-off survey data. [src: berdl_data_atlas]
- **README-only usage audits.** The realized-use audit reads READMEs. It may miss data-source mentions in research plans or notebook source, so per-project tenant breadth is a lower bound. [src: berdl_data_atlas] See [[concepts/realized-versus-theoretical-cross-collection-data-reuse]].
- **Substrate audits can miss internal sources.** One report's first audit of an environmental-annotation substrate was wrong. It had recommended 5–7 days of work using only GTDB metadata, BacDive, NMDC and Fitness Browser. [src: gene_function_ecological_agora] A fuller audit found two pangenome-internal substrates it had missed. Together with kescience_mgnify (28.4% biome coverage), they gave richer annotation than the earlier plan suggested. [src: gene_function_ecological_agora] The report draws the lesson to audit substrate before implementing, not after debugging. [src: gene_function_ecological_agora] A prior audit in another project had found 12/22 marker Pfams silently missing. [src: gene_function_ecological_agora]

## Double-counting and depth risks

Counts can also be inflated or hard to compare. [src: berdl_data_atlas, nmdc_context_audit]

- **Duplicate aliases.** get_databases() returns both the dotted Iceberg alias (nmdc.metadata) and the underscore Hive alias (nmdc_metadata) for every tenant database. Counts must be deduplicated to the dotted form. [src: nmdc_context_audit] The atlas notebook does this for dotted namespaces. [src: berdl_data_atlas]
- **No cross-tenant deduplication.** The atlas does not deduplicate across tenants. [src: berdl_data_atlas] refdata and kbase may hold the same UniProt entries under different cluster indices. ENIGMA and the genome-depot tables share genome records with the ENIGMA SDT layer. [src: berdl_data_atlas] See [[entities/enigma]].
- **Row counts versus entities.** Depth counts use COUNT(*) row totals for most tables. Only the canonical KBase genome count uses COUNT(DISTINCT genome_id). [src: berdl_data_atlas] See [[concepts/entity-class-depth-and-data-volume-of-a-biological-data-platform]].
- **Schema is not value overlap.** Value-space validity of joins is established only for UC1 (use case 1). The bridge atlas shows schemas admit a join, not that values overlap. [src: berdl_data_atlas] See [[concepts/join-key-validity-and-identifier-format-mismatches]].

## Related coverage gaps in analyses

Linking steps drop entities in a similar way. These are caveats from individual projects, not inventory errors. [src: amr_pangenome_atlas, enigma_contamination_functional_potential, functional_dark_matter, metal_resistance_global_biogeography, oak_ridge_cultivation_gap]

- Upstream ENIGMA diagnostics showed 530 mapped genera and 862 unmapped genera. [src: enigma_contamination_functional_potential] The report states this as 862/1,392 observed genera unmapped to the current pangenome bridge. [src: enigma_contamination_functional_potential]
- A genus-level NMDC validation may miss species-specific dark-gene signals. [src: functional_dark_matter]
- A 100% DIAMOND identity threshold for linking Fitness Browser genes to the pangenome is conservative. It may miss closely related alleles and undercount AMR (antimicrobial resistance) fitness effects. [src: amr_pangenome_atlas]
- A scope pivot can change the question. Assembly FASTAs for 623 ORFRC-specific MAGs (metagenome assembled genomes) were not accessible from JupyterHub. The findings therefore concern subsurface systems generally, not Oak Ridge specifically. [src: oak_ridge_cultivation_gap]
- The 30.8% ENA coordinate gap implies that global public-archive maps of metal resistance have substantial geographic blind spots. [src: metal_resistance_global_biogeography]

## Open Directions

- Re-run the realized-use audit over research plans and notebook source as well as READMEs. This would show how far the per-project tenant breadth lower bound sits below the true breadth.
- Add a catalog-prefix-independent tenant link, for example for kbase.nmdc_*. Then compare per-tenant database counts before and after.
- Report COUNT(DISTINCT) entity counts beside row totals for every table in the depth inventory. Quantify the overlap between refdata and kbase UniProt entries and between ENIGMA and genome-depot genomes.
- Verify the evaluation and lambda agency mappings against program documentation.
- Test value-space overlap for joins beyond UC1, using sampled key intersections.
