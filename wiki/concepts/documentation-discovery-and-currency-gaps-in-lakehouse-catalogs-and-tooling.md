---
type: "Concept"
description: "Missing catalog comments, broken doc links and tool mis-grouping that leave users without context on a resource, including snapshot age and row counts as the only currency signals; stops at specific proposed fixes."
sources: ["summaries/discoveries.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/nmdc_context_audit__REPORT.md", "summaries/pitfalls.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Documentation, discovery and currency gaps in lakehouse catalogs and tooling

One audit of NMDC-labeled resources in the KBase Data Lakehouse found no table comments, a broken schema link and a tool that groups resources by catalog prefix only. Iceberg snapshot age was the only currency signal that audit found. The strongest evidence is that single audit ([[summaries/nmdc_context_audit__REPORT]]), which proposes fixes but did not apply them. [src: nmdc_context_audit] Smaller cautions come from the central digests and other project reports, and each covers a narrower case. See [[entities/kbase-data-lakehouse]] and [[concepts/provenance-overloading-of-dataset-labels-in-the-data-lakehouse]].

## Literature Context

The three candidate papers address related problems of metadata, provenance and reuse in biomedical data. None of them studies lakehouse catalogs, Iceberg snapshots or NMDC-labeled resources, so they give general context and no direct test of the audit's claims.

The closest match to the hub's concern is the W3C HCLS community profile for dataset descriptions. It starts from the point that consistent, high-quality metadata is critical to finding, understanding and reusing scientific data. It also notes that no single existing vocabulary captures all the necessary metadata, which prevents uniform indexing and querying of dataset repositories [PMID 27602295](https://pubmed.ncbi.nlm.nih.gov/27602295/). The guideline covers elements of description, identification, attribution, versioning, provenance and content summarization. It is meant to support indexing, discovery, exchange, query and retrieval, and it is intended to be generic enough for other domains that describe versioned datasets [PMID 27602295](https://pubmed.ncbi.nlm.nih.gov/27602295/). The hub's findings are consistent with this. The audit found tables with no comments, empty database properties and snapshot age as the only currency signal. Those are gaps in the description, versioning and content-summary elements that the profile lists. The profile is a recommendation for dataset publishers. It is not evidence that such gaps cause misdirected users, and the audit's proposed `max(committed_at)` annotation is a much narrower fix than the profile.

The semantic provenance framework (SPF) looks at origin and history metadata across the translational research life cycle. It argues that provenance is needed to verify data quality, reproduce results and associate trust with data. It also argues that traditional approaches covered only partial sections of the life cycle and left out domain semantics [PMID 22126369](https://pubmed.ncbi.nlm.nih.gov/22126369/). The authors applied it to two exemplar projects, T. cruzi SPSE and BKR [PMID 22126369](https://pubmed.ncbi.nlm.nih.gov/22126369/). This is consistent with the hub's linked concern about provenance overloading, where the NMDC label covers six provenance classes. The audit's decision guide is a lightweight, documentary counterpart. It does not use a formal ontology like the SPF's Provenir.

The proteomics "data tombs" report offers a parallel on reuse. Data that are open access can still be practically unusable. In a course exercise, six student teams reanalyzed six projects, and the same barriers recurred: missing sample-data relationship formats, absent or vague parameters, missing FASTA files or spectral libraries, and inconsistent file naming [PMID 41571719](https://pubmed.ncbi.nlm.nih.gov/41571719/). Reanalysis outcomes diverged widely, for example 13,068 vs. 4,923 proteins [PMID 41571719](https://pubmed.ncbi.nlm.nih.gov/41571719/). This was a small educational exercise with six projects, in a different field. It supports the hub's general view that missing context makes available data hard to use. It extends that view only by analogy, because the audit concerns catalog discovery and not reanalysis reproducibility.

The corpus's specific findings are novel relative to these papers. They include the 404 schema link, the tool that groups by catalog prefix, the ~3,000× scale difference between co-hosted resources and the ~4-month snapshot spread. The literature neither confirms nor contradicts them.

## Missing catalog context

In the audited catalog, tables had no Comment, and databases had empty Properties with owner tgu2. Iceberg `.snapshots.committed_at` was the only available currency signal, since there were no table comments and no changelog. [src: nmdc_context_audit]

Names can hide scale. The genuine NMDC biosample universe, `nmdc.metadata.biosample_set`, has 16,640 samples. The co-hosted NCBI mirror has 51.7M, a ~3,000× difference with nothing in the names to signal it. The mirror, `nmdc.ncbi_biosamples`, holds 51,711,888 biosamples and 756,112,544 attribute rows. `nmdc.ref_data` is Pfam with 27,481 terms. [src: nmdc_context_audit]

Other digests show similar gaps:
- The pangenome tables `pangenome_build_protocol` (build parameters), `genomad_mobile_elements` (plasmid/virus annotations) and `IMG_env` (IMG environment metadata) were not found. [src: pitfalls] They are referenced elsewhere but do not exist, which leaves `protocol_id` a dangling reference. [src: pitfalls] Catalog verification also found `genomad_mobile_elements` not ingested. [src: gene_function_ecological_agora]
- Many enigma_coral tables timed out during ingest introspection. Schemas may be partial, so confirm them with `DESCRIBE EXTENDED`. [src: pitfalls]
- kbase_uniref50, kbase_uniref90 and kbase_uniref100 are partial or sample datasets, so completeness cannot be assumed for cluster lookups. [src: pitfalls]
- Harvard Forest `abiotic_features` is all zeros, an NMDC parsing artifact for that study, so only the +5°C treatment label gives an environmental contrast. [src: harvard_forest_warming]

## Stale or incomplete inventories

Historical static inventory files lagged the live catalog and omitted several databases relevant to gut-microbiome and phage work. PhageFoundry has 7 databases in the tenant, not the 5 documented. [src: discoveries] The pitfalls digest lists only five of them. [src: pitfalls] See [[entities/phagefoundry]].

## Broken documentation and tool grouping

In the audit, the canonical NMDC schema link `docs/schemas/nmdc.md` returns a 404 because `docs/schemas/` does not exist. `docs/overview.md` never mentions NMDC. The `berdl` skill has zero NMDC content. `berdl_inventory.py` groups purely by catalog prefix, so `kbase.nmdc_*` is never linked back to NMDC. The freshest NMDC resource, `kbase.nmdc_mags` (62,346 MAGs, metagenome assembled genomes), sits in the tenant a user is least likely to search for NMDC. The report also names a phantom database, `kbase_nmdc_neon`, with 0 tables. It names broken user copies, `mamillerpa/my.nmdc_flattened_biosamples`, with a dangling Iceberg pointer. [src: nmdc_context_audit]

Prior repository knowledge covers `nmdc_arkin` well but leaves the other six resources thinly documented or undocumented. The report asserts that no prior artifact classifies the provenance of the NMDC label or measures its scale and currency spread. The audit says it is the first to enumerate all seven real resources with verified counts and snapshot ages, name six provenance classes and give a goal-to-resource decision guide. Provenance is blurred even where documents exist: `berdl_data_atlas` tags Rhea/GO (Gene Ontology) reference ontologies under `nmdc_arkin` as "NMDC integrated." [src: nmdc_context_audit] See [[entities/nmdc-integrated-collections]].

## Snapshot age as the currency signal

Iceberg snapshot ages differ by ~4 months across NMDC-labeled resources, and nothing surfaces this to users. [src: nmdc_context_audit]

| Resource | Last committed | Freshness |
|---|---|---|
| `kbase.nmdc_mags` | 2026-07-02 | freshest (days) [src: nmdc_context_audit] |
| `kbase.nmdc_neon` | 2026-07-02 | fresh [src: nmdc_context_audit] |
| `kbase.nmdc_arkin` | 2026-05-27 | ~6 weeks [src: nmdc_context_audit] |
| `nmdc.metadata` / `nmdc.results` / `nmdc.ref_data` | 2026-05-20 | ~7 weeks [src: nmdc_context_audit] |
| `nmdc.ncbi_biosamples` | 2026-03-09 | stalest (~4 months) [src: nmdc_context_audit] |

## Limits of the evidence

- The audit judged completeness against snapshot timestamps, not live upstream NMDC/NCBI counts, which was out of scope. [src: nmdc_context_audit]
- Its fixes are recommendations, not applied changes. [src: nmdc_context_audit]
- Other reports give narrower gaps. No on-system source gives per-sample eukaryotic read fraction across many studies. [src: euk_in_prok_correlates] An NMDC metagenome ecosystem breakdown was limited because only 2 samples matched the API (application programming interface) query format. [src: snipe_defense_system]
- One report documents a strain-name collision pitfall that affects any project linking ENIGMA strains to the pangenome by name. [src: genotype_to_phenotype_enigma]

## Proposed fixes

The audit proposes these reviewable fixes:
1. Repair the entry at `docs/schema.md:16`, which links to a non-existent `docs/schemas/nmdc.md`. Either create the page or repoint the link. The report calls this the single highest-value documentation fix. [src: nmdc_context_audit]
2. Add `.claude/skills/berdl/modules/nmdc.md`, covering the seven resources, provenance classes, join pitfalls and the decision guide. [src: nmdc_context_audit]
3. Make `berdl_inventory.py` note that `kbase.nmdc_arkin/mags/neon` are related-but-separate under the `nmdc` tenant, and flag `kbase.nmdc_neon` as NEON, not NMDC. [src: nmdc_context_audit]
4. Add `max(committed_at)` to inventory output, because it is cheap and the only currency signal users have. [src: nmdc_context_audit]
5. Retag Rhea/GO reference ontologies under `nmdc_arkin` in `berdl_data_atlas` as external reference. [src: nmdc_context_audit]
6. Mention NMDC in `docs/overview.md`. [src: nmdc_context_audit]
7. Repair or drop the broken `mamillerpa/my.nmdc_flattened_biosamples` copies and the phantom `kbase_nmdc_neon` alias, through a commit or PR. [src: nmdc_context_audit]

The report's own next steps are to apply the schema page and skill module and measure whether new NMDC projects reach the right resource faster. It also proposes lightweight currency and provenance annotations in `berdl_inventory.py` output, so disambiguation is dynamic rather than only documentary. Its third step is to diff `nmdc.metadata` and `nmdc.ncbi_biosamples` against live upstream record counts to quantify completeness lag. [src: nmdc_context_audit]

## Open Directions

- Apply the schema page and the `berdl` skill NMDC module, then measure how quickly new NMDC projects reach the right resource.
- Add currency and provenance annotations to `berdl_inventory.py` output, so disambiguation is dynamic.
- Diff `nmdc.metadata` and `nmdc.ncbi_biosamples` against live upstream record counts to quantify completeness lag.
- Compare the documented PhageFoundry database list with the live catalog, to close the 5-versus-7 gap.
