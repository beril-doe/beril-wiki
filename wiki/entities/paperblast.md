---
type: "Dataset"
description: "Curated gene–paper assignments held as kescience_paperblast."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/pitfalls.md"]
aliases: ["kescience_paperblast"]
---
# PaperBLAST

PaperBLAST is a collection of curated and text-mined gene–paper assignments, held on the KBase Data Lakehouse as `kescience_paperblast`. The collection is large, and one report claims the first comprehensive protein-family-level characterisation of it. [src: berdl_data_atlas, paperblast_explorer] A Caulobacter analysis found that text matching against it misses many known genes. [src: caulobacter_fur_lipida_loss] The pitfalls digest adds practical cautions for ingesting and querying it. [src: pitfalls]

## Key facts

- The collection holds 12.4 million rows across 14 tables. [src: paperblast_explorer]
- The Lakehouse inventory lists 255,096 PaperBLAST curated genes. [src: berdl_data_atlas] The `curatedgene` table is the source of 255K curated gene-paper assignments. [src: berdl_data_atlas]
- The recommended route for literature questions is `kescience_paperblast` plus `kescience_pubmed`, joined via pmid / doi. [src: berdl_data_atlas] See [[entities/pubmed]].
- PaperBLAST links genes to papers by text mining PubMed Central full-text articles. It adds curated annotations from 13 databases and structural data from the PDB. [src: paperblast_explorer]
- The primary citation is Price MN, Deutschbauer AM, Arkin AP (2021), "PaperBLAST: Text Mining Papers for Information about Homologs," mSystems 6(1):e00185-19, PMID (PubMed identifier) 33531404. [src: caulobacter_fur_lipida_loss]
- Price & Arkin (2017) created the PaperBLAST database to connect protein sequences to relevant literature. [src: paperblast_explorer] Their later work (interactive annotation tools, 2024; Curated BLAST, 2019) extended literature text mining for gene-function discovery. [src: paperblast_explorer]
- The [[summaries/paperblast_explorer__REPORT]] report claims the first comprehensive protein-family-level characterisation of the collection. [src: paperblast_explorer]

## Table sizes

The report used all 14 tables. [src: paperblast_explorer] Row counts for the largest tables:

| Table | Rows | Content |
|---|---|---|
| genepaper | 3,195,890 | text-mined gene-to-paper links [src: paperblast_explorer] |
| site | 2,089,192 | PDB binding/active/modified sites [src: paperblast_explorer] |
| snippet | 1,951,949 | text excerpts mentioning genes [src: paperblast_explorer] |
| generif | 1,358,798 | GeneRIF functional summaries [src: paperblast_explorer] |
| gene | 1,135,366 | gene/protein metadata [src: paperblast_explorer] |
| uniq | 815,571 | unique protein sequences [src: paperblast_explorer] |
| curatedpaper | 599,587 | curated gene-paper links [src: paperblast_explorer] |
| curatedgene | 255,096 | curated annotations (swissprot, brenda, etc.) [src: paperblast_explorer] |

## Content and coverage

### Time span

Papers range from 1951 to 2026. Publications peak around 2020–2021, and 30.6% of records are from 2020 onwards. The 2025 data has 125,438 records from 22,271 papers. The 1,425 records from 2026 led the report to infer an early-2026 snapshot. [src: paperblast_explorer]

### Organisms

The 1.1M genes span 27,718 organisms across all domains of life. Bacteria dominate by organism count (6,000), while Eukarya dominate by gene count (291K). The report attributes this to over-representation of human and model-organism genes. [src: paperblast_explorer]

| Domain | Organisms | Genes | Share of genes |
|---|---|---|---|
| Bacteria | 5,997 | 397,544 | 35.0% [src: paperblast_explorer] |
| Unknown | 14,798 | 397,511 | 35.0% [src: paperblast_explorer] |
| Eukarya | 822 | 290,537 | 25.6% [src: paperblast_explorer] |
| Virus | 5,730 | 27,199 | 2.4% [src: paperblast_explorer] |
| Archaea | 371 | 22,575 | 2.0% [src: paperblast_explorer] |

### Gene-paper links

845K genes link to 1.1M unique papers through 3.2M many-to-many associations. Each gene averages 3.8 papers, and each paper mentions 2.9 genes. The report says the similar gene and paper counts (~1.1M each) are partly coincidental, because most genes have few papers and most papers mention few genes. About 25.6% of genes in the gene table (290K) have no text-mined paper link. They rely solely on curated or GeneRIF annotations. [src: paperblast_explorer]

### Curated sources

[[entities/swiss-prot]] contributes the most curated entries, with 110K proteins and 182K unique papers. This is approximately 19% of the full SwissProt database (~570K reviewed entries as of 2024), the subset matched to PMC open-access literature. EcoCyc has the highest paper density per protein (5.3), reflecting deep curation of *E. coli* metabolism. [src: paperblast_explorer]

| Source | Proteins | Papers | Papers/protein |
|---|---|---|---|
| biolip | 42,571 | 23,768 | 0.6 [src: paperblast_explorer] |
| BRENDA | 33,012 | 43,760 | 1.3 [src: paperblast_explorer] |
| MetaCyc | 12,700 | 46,176 | 3.6 [src: paperblast_explorer] |
| EcoCyc | 4,198 | 22,304 | 5.3 [src: paperblast_explorer] |

### Structural site annotations

PaperBLAST includes site annotations for 132,179 PDB structures, with 2.1M site records across 4 types. The types are binding (1.69M), functional (182K), modified (112K) and mutagenesis (104K). [src: paperblast_explorer]

The annotations contain 48,991 unique ligands. The leading ligands are zinc ions (65K sites), chlorophyll A (58K), calcium ions (53K) and heme (44K). [src: paperblast_explorer]

## Query and ingest pitfalls

These cautions come from the pitfalls digest.

### Schema and data types

- `year` is a STRING, so always use `CAST(year AS INT)` for comparisons or `ORDER BY`. [src: pitfalls]
- `protein_length` in `curatedgene` and `uniq` is a STRING and needs casting for numeric operations. [src: pitfalls]
- `isOpen` in `genepaper` is mostly NULL, so do not use it to filter for open-access papers. [src: pitfalls]
- `genepaper` has ~3.2M rows, so filter by `geneId` or `pmId` instead of scanning it fully. [src: pitfalls]
- `geneId` spans several namespaces (RefSeq `NP_*`, UniProt-ish `WP_*`, VIMSS and others), so cross-namespace queries must go through `seqtoduplicate`. [src: pitfalls]
- `snippet.snippet` is raw PMC text with formatting artifacts and partial sentences, so do not display it unfiltered. [src: pitfalls]

### SQLite export

Python's `sqlite3` module decodes TEXT columns as strict UTF-8 by default. Non-UTF-8 bytes in a `kescience_paperblast` export then raise an `OperationalError` during cursor iteration, before any cleaning runs. Setting `conn.text_factory` to decode UTF-8 with `errors='replace'` lets iteration succeed and substitutes U+FFFD for invalid bytes. The report says to set it right after connecting, before any query. [src: pitfalls]

### Ingest schema parsing

The ingest pipeline's `parse_sql_schema()` extracts column definitions from `CREATE TABLE` statements with a regex. If a table body begins with an inline comment, the parser can read `/*` as a column name. The schema is then invalid, and the pipeline silently skips the whole table with no error message or quarantine entry. The report's fix is to strip both `/* ... */` and `--` comments before tokenising. [src: pitfalls] See also [[concepts/join-key-validity-and-identifier-format-mismatches]].

## Use in the Caulobacter analysis

The [[summaries/caulobacter_fur_lipida_loss__REPORT]] report used the `gene`, `genepaper`, `snippet` and `curatedgene` tables. They served a Caulobacter SigU literature scout (NB03) and cross-species presence/absence (NB06). The original NB06 used PaperBLAST description-text matching. It compared Caulobacter crescentus, Acinetobacter baumannii, Neisseria meningitidis and Moraxella catarrhalis. Outputs include a 25-row file of focal-gene hit counts per species. [src: caulobacter_fur_lipida_loss]

### False negatives

Text matching missed known genes. The NB06b NCBI cross-check found a false-negative rate of ~80% for Caulobacter lipid A genes. The report's summary statements say LpxA/C/D/B/K all returned 0 from PaperBLAST but 11-18 each from NCBI. Its per-gene table differs for LpxB, which had 1 PaperBLAST hit and 18 NCBI hits, described as an under-count. An adversarial review had earlier flagged a ~50% false-negative rate for known Caulobacter essential genes. [src: caulobacter_fur_lipida_loss] Per-gene counts (PaperBLAST vs NCBI):

| Gene | PaperBLAST | NCBI |
|---|---|---|
| LpxA | 0 [src: caulobacter_fur_lipida_loss] | 11 [src: caulobacter_fur_lipida_loss] |
| LpxC (the deleted gene) | 0 [src: caulobacter_fur_lipida_loss] | 15 [src: caulobacter_fur_lipida_loss] |
| LpxD | 0 [src: caulobacter_fur_lipida_loss] | 15 [src: caulobacter_fur_lipida_loss] |
| LpxB | 1 [src: caulobacter_fur_lipida_loss] | 18 [src: caulobacter_fur_lipida_loss] |
| LpxK | 0 [src: caulobacter_fur_lipida_loss] | 18 [src: caulobacter_fur_lipida_loss] |

The report says its biological claims are unaffected. They depend on absences in comparator species, where NCBI confirms the absence. NB06 is now read as a screen, and NB06b is the authoritative comparative measurement for the headline claim. The per-species PaperBLAST vs NCBI comparison is saved in NB06b_paperblast_vs_ncbi_comparison.csv. [src: caulobacter_fur_lipida_loss] See [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]].

### Other limits

- Moraxella catarrhalis is under-annotated in PaperBLAST, with 162 genes total. Its presence/absence rows are advisory only. [src: caulobacter_fur_lipida_loss]
- Caulobacter SigU is uncharacterised in the published literature. The PaperBLAST scout returned zero substantive snippets for CCNA_02977. The late cohort's biological coherence therefore cannot be validated against a gold standard. [src: caulobacter_fur_lipida_loss]
- NB06 found 9 capsule-biosynthesis PaperBLAST hits in Neisseria meningitidis, against 2-3 in the other organisms. [src: caulobacter_fur_lipida_loss]

See also [[concepts/literature-coverage-bias-and-text-mining-limits]].
