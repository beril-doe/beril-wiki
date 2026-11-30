---
type: "Concept"
description: "How often the available cross-tenant bridges are actually used by analysis projects, which are idle, and why use concentrates on a few tenants; stops at the design of new analyses."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/euk_in_prok_correlates__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/nmdc_context_audit__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Realized versus theoretical cross-collection data reuse

This page covers how often the available cross-tenant bridges in the KBase Data Lakehouse are actually used, which bridges sit idle, and why use concentrates on a few tenants. The main evidence is one audit in the berdl_data_atlas report. In that audit, 51 of 66 BERIL projects span several tenants, and 36 projects use the kbase × kescience axis. Five bridges with shared keys had no realized use. The audit read project READMEs only, so its breadth figures are lower bounds. [src: berdl_data_atlas] See [[summaries/berdl_data_atlas__REPORT]] for the full report.

## Literature Context

The candidate papers do not measure cross-collection reuse in a microbial data platform. They do show that reuse is a recognised problem in other biomedical fields, and that FAIR (Findable, Accessible, Interoperable, Reusable) principles are the usual response. Several papers describe work that makes data easier to find and combine. ImmuneData gives integrated discovery access to five immunology repositories by mapping their metadata into a uniform schema [PMID 35262674](https://pubmed.ncbi.nlm.nih.gov/35262674/). BRAinS-Graph links ClinicalTrials.gov, the Portal for Medical Data Models, UMLS and MeSH in one graph database to improve study findability. Its use cases illustrate its potential [PMID 42611793](https://pubmed.ncbi.nlm.nih.gov/42611793/). Immunemap addresses intravital microscopy data that remain siloed in individual labs [PMID 41266653](https://pubmed.ncbi.nlm.nih.gov/41266653/).

Other papers name barriers to reuse. Nutrition research lacks standardised terminologies and documentation, and the review calls for community standards [PMID 33494105](https://pubmed.ncbi.nlm.nih.gov/33494105/). Pooled analysis of nutritional epidemiology data needs study-quality descriptors for correct reuse [PMID 28916566](https://pubmed.ncbi.nlm.nih.gov/28916566/). Core facilities face variable formats and metadata that hinder cross-study integration [PMID 42847107](https://pubmed.ncbi.nlm.nih.gov/42847107/). The Clinical Research Informatics review says that data integration and semantic interoperability are making real-world data more reusable, and that governance remains an active research area [PMID 32823317](https://pubmed.ncbi.nlm.nih.gov/32823317/). A dental EHR study found poorly documented relational databases and no common schema. Its proof of concept used data from a single practice [PMID 32819435](https://pubmed.ncbi.nlm.nih.gov/32819435/).

Project Tycho is the closest precedent for measuring realized use. Its authors analyzed their user database and ran online searches. They report 3174 registered users, 18 new peer-reviewed papers and 27 other creative works from version 1 data [PMID 30321381](https://pubmed.ncbi.nlm.nih.gov/30321381/). That is an empirical count of downstream use for one repository. It does not compare realized use with possible links between collections.

The corpus's central finding is that 77% (51/66) of audited projects span multiple tenants, and that use concentrates on kbase × kescience. This sits alongside the literature's concern with discoverability and standardisation, but it is not tested by these papers. The literature supports the plausibility of the corpus's coordination-not-technology reading, because documentation and community standards recur as barriers. However, those papers are about other domains and do not test the corpus's explanations for concentration. The first overlay of realized use against 536 schema-level bridges, with five idle bridges flagged, appears novel relative to these candidates. Tycho counts use of a single repository, and the other papers propose infrastructure. The audit's README-based lower bound is the corpus's own caveat, and none of these papers supports or contradicts it. The corpus is therefore consistent with the field's emphasis on reuse barriers, and it extends that emphasis to an observed, bridge-level usage audit in a microbial data platform.

## How much cross-tenant use is realized

The report reads its numbers as a sign that the architecture works: 536 schema-level bridges and 77% realized adoption "show that the lakehouse architecture is delivering on its cross-program-synergy promise". Of the audited projects, 77% (51/66) span multiple tenants. The report presents this as the first overlay of realized on theoretical bridges. [src: berdl_data_atlas]

## Why use concentrates

Use concentrates on the kbase × kescience axis, with 36 projects. Most of those projects join pangenome and fitness data through genome_id and ncbi_taxon_id. This bridge builds on the FitnessBrowser pangenome cross-reference of Price et al. (2018); see [[entities/fitness-browser]]. The report explains the dominance this way: both tenants are intra-DOE-BER and well documented, and together they cover the most cross-tenant topics, genome × phenotype. [src: berdl_data_atlas]

Single-tenant reach points the same way. kbase appears in 53/66 projects (80%) and kescience in 35/66 (53%). DOE-BER supplies 63% of tables, covers every topic and appears in 80% of projects. The report calls the concentration of DOE-BER references (KBase, KE Science, NMDC, ENIGMA, refdata) in one queryable space the largest contributor to BERIL throughput. [src: berdl_data_atlas] See also [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform]].

## Under-used tenants and idle bridges

Three tenants appear in few projects. The report gives their table shares and project counts separately: ENIGMA holds 36% of tables and appears in only 6 projects. PhageFoundry holds 14% of tables and appears in 5 projects. PROTECT holds 4% of tables and appears in 2 projects. The report calls PhageFoundry and PROTECT under-leveraged for cross-program work, with fewer than 8 projects each despite relevant topics. [src: berdl_data_atlas] See [[entities/enigma]], [[entities/phagefoundry]] and [[entities/protect-genome-depot]].

Five high-leverage bridges had zero realized use at audit time:

| Bridge | Shared keys |
|---|---|
| kescience ↔ refdata | 12, including AlphaFold IDs (identifiers) [src: berdl_data_atlas] |
| enigma ↔ phagefoundry | 11 [src: berdl_data_atlas] |
| kbase ↔ refdata | 11, including gtdb_taxonomy [src: berdl_data_atlas] |
| nmdc ↔ protect | 10 [src: berdl_data_atlas] |
| nmdc ↔ refdata | 9 [src: berdl_data_atlas] |

The report treats ibd_phage_targeting and cf_formulation_design as existing cross-program patterns. It says scaling them is a coordination problem, not a technical one. [src: berdl_data_atlas] Related ideas are in [[concepts/untapped-cross-program-synergy-use-cases-for-environmental-and-clinical-microbiology]].

## Limits on the evidence

The audit is README-based. Data-source mentions in research plans or notebooks may be missed, so true per-project tenant breadth is a lower bound. [src: berdl_data_atlas] Other reports add cautions about what a bridge delivers once it is used:

- The nmdc tenant co-hosts a 51.7M-row NCBI BioSample mirror and Pfam vocabulary alongside genuine NMDC data. Treating it as one coherent NMDC dataset will mis-scope or mis-attribute data. [src: nmdc_context_audit] The nmdc_context_audit report supports its hypothesis H1 that the label is systematically overloaded. [src: nmdc_context_audit] See [[concepts/provenance-overloading-of-dataset-labels-in-the-data-lakehouse]].
- A naive cross-collection regression of NMDC eukaryotic fraction on environmental metadata would report a strong but largely spurious, batch-driven association. [src: euk_in_prok_correlates] See [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]].
- The webofmicrobes_explorer report finds its H1 only partially supported: cross-collection links to Web of Microbes (WoM) are real and actionable. [src: webofmicrobes_explorer] Species-level matching to pangenomes needs a strain-to-genome mapping, which that project did not attempt. [src: webofmicrobes_explorer]
- The soil copper analysis matches samples to KBase genomes within 10 km. At that distance many nearby genomes may not be co-located with the copper measurements. [src: soil_metal_functional_genomics] See [[concepts/spatial-matching-of-environmental-samples-to-genomes]].
- ENIGMA CORAL field geochemistry and community data may help future analyses, but not gene-level fitness analysis. [src: field_vs_lab_fitness] One report proposes metagenomic data, if available in CORAL genome or assembly tables, in place of 16S amplicons for species- or strain-level matching to FB (Fitness Browser) organisms. [src: lab_field_ecology]

## Open Directions

- Re-run the realized-use audit on notebooks and research plans, not only READMEs. This would show how far the 77% figure and the five zero-use bridges are artifacts of README-only reading.
- Pilot one analysis per idle bridge, starting with kbase ↔ refdata through gtdb_taxonomy and kescience ↔ refdata through AlphaFold IDs. Each pilot would test whether shared keys give usable joins.
- Test the explanation for concentration by checking whether documentation quality and topic overlap, rather than table count, predict a tenant's project count.
- Before building any nmdc bridge, split the nmdc tenant by provenance so the BioSample mirror and Pfam vocabulary are not counted as NMDC data.
