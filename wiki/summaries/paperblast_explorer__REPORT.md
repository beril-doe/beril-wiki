---
type: "Summary"
description: "Summary of the project PaperBLAST Data Explorer — Characterizing Literature Coverage Bias in Protein Sequence Space."
doc_type: "short"
full_text: "sources/paperblast_explorer__REPORT.md"
---
# PaperBLAST Data Explorer — Characterizing Literature Coverage Bias in Protein Sequence Space

This report asks how unevenly the scientific literature covers protein sequence space in [[entities/paperblast]], a database that links genes to papers. Its main answer is that coverage is extremely concentrated. *Homo sapiens* alone accounts for 46.7% of gene-paper records. The organism-level Gini coefficient is 0.967, and the gene-level Gini is 0.669. At 50% identity, 9.2% of protein families (31,653) have zero papers. The report also claims the first comprehensive protein-family-level characterization of the collection hosted by the KBase Data Lakehouse. The evidence is descriptive counts and inequality statistics from one database snapshot, which the report places in early 2026. The report also proposes five follow-up analyses (see Caveats and Open Work). [src: paperblast_explorer]

## Key Findings

### Organism-level concentration

Literature is concentrated in very few organisms. *Homo sapiens* alone accounts for 46.7% of all gene-paper records. The top 5 organisms (*H. sapiens*, *M. musculus*, *R. norvegicus*, *A. thaliana*, *D. melanogaster*) capture 72.8%. Of 20,723 organisms with literature, the top 1,000 capture 94.2% and the remaining 19,723 share 5.8%. The organism-level Gini coefficient is 0.967, where 1.0 is perfect inequality, indicating near-total concentration. The report likens this to wealth inequality in economics. [src: paperblast_explorer]

Among 15,312 bacterial organisms, the top 100 capture 44.3% of bacterial literature. The top 3 bacteria are pathogens or model organisms: *M. tuberculosis* H37Rv (9,079 papers), *E. coli* K-12 (8,860) and *P. aeruginosa* PAO1 (5,928). Environmental and non-pathogenic organisms are dramatically underrepresented. [src: paperblast_explorer] See also [[concepts/literature-coverage-bias-and-text-mining-limits]].

### Gene-level concentration

Gene-level concentration is also high, though lower than at the organism level. Of 841K genes with any text-mined paper link, 551K (65.6%) have exactly 1 paper. The median is 1 and the mean is 3.8. Just 6% of genes (50K) account for 57.7% of all gene-paper links. The gene-level Gini is 0.669, which the report calls still very high. The top 50 most-referenced genes are all human, led by p53 (9,988 papers), TNF (6,002) and EGFR (5,895). [src: paperblast_explorer]

The papers-per-gene histogram shows extreme right skew. Most genes sit at 1 paper, and the tail extends to nearly 10,000 papers for p53. The report finds the top 50 genes are exclusively human cancer/disease genes. [src: paperblast_explorer]

### Relation to earlier work

The report describes Stoeger et al. (2018) as showing that the most-studied human genes keep attracting the most new research, a self-reinforcing "rich-get-richer" dynamic. It says they also showed that gene attention can be predicted from chemical, physical and biological properties, so the bias is systematic, not random. The report regards its top-50 finding as consistent with that analysis. [src: paperblast_explorer]

The report links its dark families to work on the "dark proteome" by Perdigao et al. (2015), who estimated that approximately 40% of protein residues fall in dark regions with no structural or functional information. The report's finding that 55% of protein families at 50% identity have 0 or 1 papers extends this observation to literature coverage. It credits Rocha et al. (2023) with coining "functional unknomics" for the systematic study of conserved genes of unknown function. [src: paperblast_explorer]

PaperBLAST was created by Price & Arkin (2017) to connect protein sequences to relevant literature. The report describes their later interactive annotation tools (2024) and Curated BLAST (2019) as further developing literature text mining for gene-function discovery. [src: paperblast_explorer]

### Protein families and dark families

The report used [[entities/mmseqs2]] to cluster 815,571 protein sequences at three identity thresholds. This gave 628K clusters at 90% (77%, read as low strain-level redundancy), 345K at 50% (protein-family level) and 215K at 30% (superfamily level). [src: paperblast_explorer] See [[concepts/sequence-clustering-resolution-and-protein-family-definition]].

Most clusters are singletons at every threshold. At 90% identity, 83.3% are singletons, which the report interprets as most sequences already being non-redundant at the strain level. At 50% identity 67.5% are singletons, and at 30% identity 62.8%. The largest 90% cluster is actin, with 212 members. At 30% identity, cumulative capture curves show a relatively small number of large superfamily clusters capturing a substantial fraction of sequences, with the long tail of singleton families accounting for the remainder. [src: paperblast_explorer]

The largest families are housekeeping proteins: HSP70/BiP (650 members at 50% identity), GAPDH (609), enolase (552) and GroEL (443). [src: paperblast_explorer]

Family size is positively related to literature coverage. At 50% identity, 9.2% of families (31,653) have zero papers across all members, and 46.1% (159,046) have exactly 1 paper. Only 4.3% of families (14,904) have 20 or more papers. [src: paperblast_explorer]

Among multi-member 50% identity clusters, 95.4% have at least one member with a paper. The remaining 4.6% (5,218 families) are described as genuinely unstudied protein families. These 5,218 multi-member families, representing 14,534 sequences, have no literature and are called "dark" protein families. The dark families are dominated by REBASE methyltransferases and biolip structural entries, described as specialized proteins lacking published functional studies. [src: paperblast_explorer] See [[concepts/unstudied-protein-families-and-the-literature-defined-dark-proteome]].

### Database composition

The `kescience_paperblast` collection on the KBase Data Lakehouse holds 12.4 million rows across 14 tables. The report uses all 14 tables, covering gene-paper links, metadata, sequences and structural data. Genes are linked to papers by text mining PubMed Central full-text articles. Curated annotations from 13 databases and PDB structural data supplement the links. [src: paperblast_explorer]

Row counts for the larger tables:

| Table | Rows | Content |
|---|---|---|
| genepaper | 3,195,890 | text-mined gene-to-paper links [src: paperblast_explorer] |
| site | 2,089,192 | PDB binding/active/modified sites [src: paperblast_explorer] |
| snippet | 1,951,949 | text excerpts mentioning genes [src: paperblast_explorer] |
| generif | 1,358,798 | GeneRIF functional summaries [src: paperblast_explorer] |
| gene | 1,135,366 | gene/protein metadata [src: paperblast_explorer] |
| uniq | 815,571 | unique protein sequences [src: paperblast_explorer] |
| curatedpaper | 599,587 | curated gene-paper links [src: paperblast_explorer] |
| curatedgene | 255,096 | curated annotations (SwissProt, BRENDA, etc.) [src: paperblast_explorer] |

Papers span 1951 to 2026. Publications peak around 2020–2021, and 30.6% of records are from 2020 onwards. The 2025 data includes 125,438 records from 22,271 papers. There are 1,425 records from 2026, which the report reads as an early-2026 snapshot. [src: paperblast_explorer]

### Structural annotations

PaperBLAST includes site annotations for 132,179 PDB structures, with 2.1M site records across 4 types. Binding sites number 1.69M, functional 182K, modified 112K and mutagenesis 104K. The structures contain 48,991 unique ligands. The top ligands are zinc ions (65K sites), chlorophyll A (58K), calcium ions (53K) and heme (44K). [src: paperblast_explorer]

### Organisms and domains

The 1.1M genes span 27,718 organisms across all domains of life. The report states that bacteria dominate by organism count (6,000) and Eukarya dominate by gene count (291K), owing to over-representation of human and model-organism genes. The domain table below lists 5,997 bacterial organisms and 290,537 Eukarya genes. Domain counts are limited by name-based classification: 14,798 organisms fell into "Unknown", so many organisms are not easily classified by name heuristics alone. [src: paperblast_explorer]

| Domain | Organisms | Genes | Share of genes |
|---|---|---|---|
| Bacteria | 5,997 | 397,544 | 35.0% [src: paperblast_explorer] |
| Unknown | 14,798 | 397,511 | 35.0% [src: paperblast_explorer] |
| Eukarya | 822 | 290,537 | 25.6% [src: paperblast_explorer] |
| Virus | 5,730 | 27,199 | 2.4% [src: paperblast_explorer] |
| Archaea | 371 | 22,575 | 2.0% [src: paperblast_explorer] |

### Gene-paper links and curated sources

845K genes link to 1.1M unique papers through 3.2M many-to-many associations. Each gene averages 3.8 papers and each paper mentions 2.9 genes. The report calls the similar gene and paper counts (~1.1M each) somewhat coincidental. It attributes them to most genes having few papers and most papers mentioning few genes. About 25.6% of genes in the gene table (290K) have no text-mined paper link and rely solely on curated or GeneRIF annotations. [src: paperblast_explorer]

[[entities/swiss-prot]] contributes the most curated entries (110K proteins, 182K unique papers). PaperBLAST includes approximately 19% of the full SwissProt database (~570K reviewed entries as of 2024). This is the subset matched to PMC open-access literature. EcoCyc has the highest paper density per protein (5.3), reflecting deep curation of *E. coli* metabolism. [src: paperblast_explorer]

Per-database figures for the curated sources:

| Database | Proteins | Papers | Papers/protein |
|---|---|---|---|
| SwissProt | 110,171 [src: paperblast_explorer] | 181,916 [src: paperblast_explorer] | 1.7 [src: paperblast_explorer] |
| biolip | 42,571 [src: paperblast_explorer] | 23,768 [src: paperblast_explorer] | 0.6 [src: paperblast_explorer] |
| BRENDA | 33,012 [src: paperblast_explorer] | 43,760 [src: paperblast_explorer] | 1.3 [src: paperblast_explorer] |
| MetaCyc | 12,700 [src: paperblast_explorer] | 46,176 [src: paperblast_explorer] | 3.6 [src: paperblast_explorer] |
| EcoCyc | 4,198 [src: paperblast_explorer] | 22,304 [src: paperblast_explorer] | 5.3 [src: paperblast_explorer] |

### Cross-database linkage

In PaperBLAST, 129,823 VIMSS cross-references connect to the [[entities/fitness-browser]]. The report presents this as a path from literature coverage to experimental fitness phenotypes, a resource for finding functionally important but understudied genes. The report proposes using the 130K VIMSS links to find fitness-important genes that lack literature, as candidates for "high-impact understudied genes". [src: paperblast_explorer]

## Caveats and Open Work

Domain assignment used name heuristics, and 14,798 organisms stayed "Unknown". The heuristic classified 35% of organisms as Unknown, and the report says a formal taxonomy lookup would improve accuracy. SwissProt coverage is limited to entries matched to PMC open-access literature. Only 19% of SwissProt is in PaperBLAST, likely because many entries lack matching PMC full text, so curated knowledge exists for proteins PaperBLAST cannot connect to. [src: paperblast_explorer]

Text-mined mentions do not imply functional characterization. The report suggests the 65.6% of genes with 1 paper likely include many incidental mentions. PaperBLAST mines full text only from PubMed Central. Paywalled papers are missed, which biases against fields and journals with lower open-access rates. The report has no negative controls, so it cannot easily separate genuinely unstudied genes from genes whose literature text mining missed. The 50% identity cutoff for "protein family" is conventional but arbitrary and not a universal biological boundary. [src: paperblast_explorer]

The report's clustering was run as a CTS job on 815K sequences at 90/50/30% identity. [src: paperblast_explorer]

The report proposes five next analyses:

- Cross-reference with the Fitness Browser through the 130K VIMSS links, to find fitness-important genes that lack literature. [src: paperblast_explorer]
- Replace the heuristic domain classification with an NCBI taxonomy lookup, to quantify Bacteria/Archaea/Eukarya/Virus coverage accurately. [src: paperblast_explorer]
- Run a temporal trend analysis of literature concentration, asking whether a broader or narrower set of genes is studied each year. [src: paperblast_explorer]
- Characterize the 5,218 dark protein families with AlphaFold structure prediction and domain annotation, to infer putative functions. [src: paperblast_explorer]
- Build a gene-gene co-citation network from genepaper data, to identify functionally related but differentially studied gene clusters. [src: paperblast_explorer]
