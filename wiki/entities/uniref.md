---
type: "Dataset"
description: "UniProt reference clusters at 100%, 90% and 50% identity (2026-01 snapshot) held in refdata."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md"]
aliases: ["UniRef100", "UniRef50", "UniRef50 clusters", "UniRef90", "refdata_uniref"]
---
# UniRef

UniRef covers the UniRef100, UniRef90 and UniRef50 protein clusters, also called refdata_uniref, in a 2026-01 snapshot in the KBase Data Lakehouse. The cluster counts come from the platform inventory in [[summaries/berdl_data_atlas__REPORT]]. [src: berdl_data_atlas] Reports use UniRef50 as a bridge for annotation ([[summaries/discoveries]]) [src: discoveries] and as a substrate for gene-family analysis ([[summaries/gene_function_ecological_agora__REPORT]]). [src: gene_function_ecological_agora]

## Key facts

- The tables refdata_uniref50_2026_01, refdata_uniref90_2026_01 and refdata_uniref100_2026_01 supply UniRef protein clusters at 3 redundancy levels in a 2026-01 snapshot. [src: berdl_data_atlas]
- The inventory lists 475,217,233 UniRef100 clusters (2026-01). [src: berdl_data_atlas]
- It lists 188,848,220 UniRef90 clusters (2026-01). [src: berdl_data_atlas]
- It lists 60,315,044 UniRef50 clusters (2026-01). [src: berdl_data_atlas]
- The report summarises these as 475M UniRef100 + 189M UniRef90 + 60M UniRef50 protein clusters. [src: berdl_data_atlas]
- For reference proteins and families, the report recommends refdata_uniref{50,90,100} plus refdata_uniprot, cross-referenced via protein_id or pfam_id. [src: berdl_data_atlas]
- In [[entities/kbase-ke-pangenome]], the bakta_db_xrefs table gives UniRef50 / UniRef90 / UniRef100 mapping per gene_cluster, using the db = 'UniRef' rows with the tier embedded in the accession. [src: gene_function_ecological_agora]
- The kbase_uniref50 and kbase_uniref90 collections supply small UniRef cluster reference tables. [src: gene_function_ecological_agora]

## UniRef50 as an annotation bridge

In the bakta_reannotation comparison, [[entities/bakta]] uniquely provides UniRef50 links, with 79.2% coverage. The bridge reaches RefSeq for 71% of matched IDs (identifiers), OrthoDB for 46%, STRING for 40% and [[entities/kegg|KEGG]] for 36%. GO (Gene Ontology), EC (Enzyme Commission), InterPro and Pfam are missing from the bridge. Importing full UniProt would unlock them. [src: discoveries] See [[concepts/annotation-source-disagreement-and-coverage]].

## UniRef50 as a substrate for family-level signal

The gene_function_ecological_agora report interprets its pilot as supporting UniRef50 for an existence test but as too narrow for Alm 2006-type family-level signals. The Phase 1A NB04 M3 revision had pre-registered that UniRef50 captures sequence-cluster-specific variants and is too narrow for family-level HGT (horizontal gene transfer) or paralog signal. [src: gene_function_ecological_agora]

A later analysis in the same report softened this. It retracts the strict claim that UniRef50 cannot detect HGT, because UniRef50 produces small but real HGT signal. It also reformulates the substrate-hierarchy claim. The new claim is that the report used the wrong metric on the right substrate, not that UniRef50 is too narrow. [src: gene_function_ecological_agora] See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].

### KO projection

The KO (KEGG ortholog) substrate has 28,008,764 species–KO presence rows. Paralog count is the number of distinct UniRef90s per species–KO pair. The KO projection assigns a dominant KO to 3,592,556 UniRef50s. The median dominant-fraction is 1.0 and q25 is 0.97, which the report calls a clean projection. [src: gene_function_ecological_agora] See [[concepts/paralog-expansion-and-gene-copy-number-constraint]].
