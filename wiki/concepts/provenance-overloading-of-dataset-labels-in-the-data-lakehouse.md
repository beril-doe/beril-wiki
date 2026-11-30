---
type: "Concept"
description: "Covers how a shared name (such as NMDC) is attached to resources of different origin, tenant, scale and authority, and how that misleads resource choice; stops at general documentation practice."
sources: ["summaries/nmdc_context_audit__REPORT.md"]
---
# Provenance overloading of dataset labels in the data lakehouse

A shared name can sit on resources of very different origin, tenant, scale and authority. The NMDC Context Audit shows this for "nmdc" in the KBase Data Lakehouse. The evidence is one audit, and its provenance classes are inferred, not read from a manifest. [src: nmdc_context_audit] See [[entities/kbase-data-lakehouse]] and [[summaries/nmdc_context_audit__REPORT]].

## Literature Context

The candidate papers do not study dataset-label overloading directly. They do show that provenance and descriptive metadata are widely treated as prerequisites for finding, understanding and reusing data. The W3C health care and life sciences community profile sets out a guideline for dataset descriptions. It covers elements of description, identification, attribution, versioning, provenance and content summarization, with the aim of supporting indexing, discovery, exchange, query and retrieval, and so FAIR data [PMID 27602295](https://pubmed.ncbi.nlm.nih.gov/27602295/). A virology review likewise notes that viral databases have had an anthropocentric focus on human and clinical pathogens. That focus created inconsistencies in metadata for non-human viruses. The same review says reproducible, scalable tools depend on curated datasets, standardized pipelines and transparent provenance [PMID 43039614](https://pubmed.ncbi.nlm.nih.gov/43039614/).

Two further papers show what happens when provenance is incomplete. A Helsinki course reanalyzed six public proteomics projects. The teams hit recurring barriers, including missing metadata formats, vague parameters and proprietary-only outputs, and they got large discrepancies, for example 13,068 vs. 4,923 proteins. This was a small educational exercise, but its authors conclude that reproducibility hinges on transparent metadata, open formats and executable analysis provenance [PMID 41571719](https://pubmed.ncbi.nlm.nih.gov/41571719/). A narrative review of public-omics reuse in gastric cancer describes "evidentiary dilution", where many studies reuse similar cohorts. It proposes an appraisal framework with resource provenance as one of five domains. The review calls its PubMed scans descriptive signals, not formal quality appraisals [PMID 43005429](https://pubmed.ncbi.nlm.nih.gov/43005429/). Infrastructure papers make a related point. One proposes research objects and distributed ledgers to record chains of provenance across scholarly assets [PMID 28423841](https://pubmed.ncbi.nlm.nih.gov/28423841/). Another describes provenance management and semantically rich metadata as services for selecting resources in bioinformatics workflows [PMID 12855473](https://pubmed.ncbi.nlm.nih.gov/12855473/).

The corpus finding is consistent with this literature in its main thrust. The NMDC Context Audit found that 20 database names containing "nmdc" resolve to 7 resources across three tenants and six provenance classes. The label therefore does not signal origin, tenant, scale or authority. For example, the genuine NMDC biosample set holds 16,640 samples and the co-hosted NCBI mirror holds 51.7M. This matches the literature's view that attribution and provenance must be explicit for correct reuse. In the audit, the specific catalog gap is that no ingestion manifest is exposed, so the classes had to be inferred from schema, table properties, tenant metadata and prior usage. That is narrower than a general absence of provenance metadata.

The corpus extends the literature in one respect. The cited work concerns study-level or repository-level metadata. The audit looks at a single shared name attached to resources of different authority within one platform, the [[entities/kbase-data-lakehouse]]. It also argues for surfacing provenance together with value instead of relabeling. This framing appears to be novel relative to these candidates. The candidates do not test it, and the audit's link from overloading to poor resource choice is an inference, not an observed wrong choice. The papers above likewise show consequences of weak provenance only in other domains. They give no evidence about this platform.

## The NMDC case

The 20 database names containing "nmdc" resolve to 7 real, maintained resources. They span three tenants and six provenance classes. The report says its hypothesis H1 is supported: the label is systematically overloaded, and each of four predicted confusion modes is realized by an actual resource. [src: nmdc_context_audit]

| Resource | Class | Authority |
|---|---|---|
| nmdc.metadata, nmdc.results | Genuine NMDC | NMDC program (DOE-BER) [src: nmdc_context_audit] |
| nmdc.ncbi_biosamples | External re-host (NCBI) | NCBI BioSample [src: nmdc_context_audit] |
| nmdc.ref_data | External re-host (Pfam) | Pfam/InterPro [src: nmdc_context_audit] |
| kbase.nmdc_arkin | Other-group derivation | LBNL Arkin Lab [src: nmdc_context_audit] |
| kbase.nmdc_mags | NMDC-derived, kbase tenant | KBase / NMDC [src: nmdc_context_audit] |
| kbase.nmdc_neon | Namesake collision | NEON (NSF), not NMDC [src: nmdc_context_audit] |

Two of the four databases in the nmdc tenant are external data re-hosted, not NMDC output. [src: nmdc_context_audit]

### How the label misleads

- **Scale.** The genuine NMDC biosample universe is 16,640 samples in nmdc.metadata.biosample_set. The co-hosted NCBI mirror holds 51.7M, a ~3,000× difference that the names do not signal. [src: nmdc_context_audit]
- **Tenant.** nmdc_arkin, nmdc_mags and nmdc_neon sit in kbase, not nmdc. The inventory groups by catalog prefix, so anyone browsing the nmdc tenant cannot see them. [src: nmdc_context_audit]
- **Acronym.** NEON is the NSF (National Science Foundation) National Ecological Observatory Network. It has a distinct agency and sampling design from NMDC, and the collision would corrupt agency attribution. [src: nmdc_context_audit]
- **Scope.** Treating the nmdc tenant as one coherent NMDC dataset will mis-scope or mis-attribute data. [src: nmdc_context_audit]

### Co-hosting has value

The co-hosting is intentional. The NCBI mirror adds an attribute-harmonization layer that makes 51.7M raw NCBI samples analytically usable. The Arkin derivative adds embeddings and traits that do not exist upstream. The report therefore argues against relabeling or removing resources. It argues for surfacing provenance and value together. [src: nmdc_context_audit]

### Strength of the harm claim

The report says the overloaded label is consistent with driving suboptimal resource selection. It infers this from gap analysis and prior-project usage skew, not from a directly observed wrong choice. Wasted time and compute and weaker conclusions are plausible consequences, not observed ones. [src: nmdc_context_audit]

### Generality

The report proposes extending the provenance-audit method to other overloaded labels in the KBase Data Lakehouse, such as any tenant co-hosting external mirrors. It asserts that the six-class framework generalizes. [src: nmdc_context_audit]

## Open Directions

- Apply the provenance audit to other tenants that co-host external mirrors, to test whether the six-class framework generalizes.
- Test the inferred harm directly. Compare the resources chosen in past projects with the best-fitting NMDC resource, to see whether the label caused wrong choices.
- Check whether catalog prefix grouping hides other cross-tenant resources the way it hides nmdc_arkin, nmdc_mags and nmdc_neon.
- Verify the evaluation and lambda agency mappings against program documentation.
