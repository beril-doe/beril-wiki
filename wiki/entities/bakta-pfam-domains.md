---
type: "Dataset"
description: "Lakehouse table of Bakta Pfam domain hits (18.8M rows) with versioned accessions; misses classical defense markers."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md"]
---
# bakta_pfam_domains

bakta_pfam_domains is a table in the KBase Data Lakehouse that holds Bakta Pfam domain hits. It has 18.8M rows and stores versioned Pfam accessions. [src: phage_defense_arsenal] Several projects found that it misses many classical defense and secretion-system markers, so it is best treated as a supplement to [[entities/interproscan-domain-annotation|interproscan_domains]]. [src: plant_microbiome_ecotypes]

## Key facts

- The table sits in the kbase_ke_pangenome database. One project used it with bakta_amr and bakta_annotations to identify AMR (antimicrobial resistance) and prophage markers. [src: prophage_amr_comobilization] See [[entities/kbase-ke-pangenome]] and [[entities/bakta-amr]].
- interproscan_domains has 833M rows. The phage defense report calls it the primary Pfam-based defense-detection table and says it is far broader than bakta_pfam_domains. [src: phage_defense_arsenal]
- The column bakta_pfam_domains.pfam_id uses versioned accessions such as PF01867.29. interproscan_domains.signature_acc uses version-free accessions such as PF01867. [src: phage_defense_arsenal]
- Cross-database Pfam joins must strip versions on the Bakta side. The mismatch was not documented in docs/pitfalls.md for kbase_ke_pangenome, and it cost about 15 min of debugging. [src: phage_defense_arsenal]

## Versioned IDs and query format

The table stores versioned IDs, for example PF13629.12, not bare accessions. In plant_microbiome_ecotypes, the Phase 1 NB02 query `WHERE pfam_id IN ('PF00771', …)` therefore returned zero rows. NB02 reported no Pfam domain hits, likely because of the query format. It classified genes by gene name, KEGG KO (KEGG ortholog) and product keywords instead. [src: plant_microbiome_ecotypes]

Using `LIKE 'PF00771%'` patterns resolved the problem in NB13 Cell 3. On the 10 Phase 2b marker Pfams, this recovered 19,364 domain hits across 7,962 species. NB10's InterProScan-based pipeline was never affected. [src: plant_microbiome_ecotypes]

## Missing markers

Some markers are absent from the table entirely, so versioning alone does not explain the gaps. [src: plant_microbiome_ecotypes]

- The plant microbiome project audited all 22 marker Pfams that it queried across NB02 and NB10. [src: plant_microbiome_ecotypes] It found 12 of the 22 completely absent from bakta_pfam_domains, although they were abundant in interproscan_domains. [src: plant_microbiome_ecotypes]
- The absent set is dominated by secretion-system components. The audit gave these InterProScan hit counts [C13–C24]:

| System | Pfam (InterProScan hits) |
|---|---|
| T3SS (type III secretion system) | PF00771 (18.6K) [src: plant_microbiome_ecotypes], PF01313 (13.6K) [src: plant_microbiome_ecotypes], PF01514 (15.0K) [src: plant_microbiome_ecotypes], PF02579 (16.8K) [src: plant_microbiome_ecotypes], PF04610 (15.6K) [src: plant_microbiome_ecotypes], PF07916 (8.4K) [src: plant_microbiome_ecotypes], PF09599 (0.3K) [src: plant_microbiome_ecotypes], PF01312 (22.0K) [src: plant_microbiome_ecotypes] |
| T4SS (type IV secretion system) | PF03135 (11.0K) [src: plant_microbiome_ecotypes], PF03743 (17.5K) [src: plant_microbiome_ecotypes] |
| T6SS (type VI secretion system) | PF05936 (7.5K, Hcp tube) [src: plant_microbiome_ecotypes], PF04183 (7.5K) [src: plant_microbiome_ecotypes] |

- The 10 marker Pfams that are present in bakta, mostly nitrogen fixation and CWDE (cell wall degrading enzyme) markers, still returned only 10–35% of the InterProScan hit count. [src: plant_microbiome_ecotypes]
- The phage defense project found the same pattern in defense markers. CRISPR Cas1 PF01867 returns 0 hits in bakta_pfam_domains and about 25K in InterProScan. [src: phage_defense_arsenal]
- In amr_pangenome_atlas, zero AMR clusters had Pfam hits in this table. The report suggests AMRFinderPlus and Pfam HMM scans target non-overlapping sequence space for these families. [src: amr_pangenome_atlas]
- The plant microbiome report proposes a cause. Bakta likely uses a reduced core Pfam HMM profile set, while InterProScan uses the full Pfam-A release. [src: plant_microbiome_ecotypes] The report presents this as a likely cause, not a tested one. [src: plant_microbiome_ecotypes]

## Consequences for projects

The gene_function_ecological_agora plan specified this table as the architectural substrate, with HMMER recomputation as the fallback for missing marker Pfams. It cited the plant microbiome pitfall, in which 12/22 marker Pfams were missing in a prior audit. Its NB13 substrate audit chose interproscan_domains over bakta_pfam_domains. [src: gene_function_ecological_agora]

The plant microbiome report recommends treating bakta_pfam_domains as a supplement to interproscan_domains, not a substitute. It also recommends cross-checking any Pfam query against the InterProScan table before concluding that a function is missing. Its data/pfam_bakta_ips_audit.csv (22 rows) holds the coverage audit. Its data/pfam_marker_hits.csv has 0 rows, because the original query found no hits. [src: plant_microbiome_ecotypes]

See also [[concepts/reference-database-table-choice-and-pfam-versioning-in-lakehouse-queries]] and [[concepts/domain-based-marker-detection-and-annotation-method-bias]].
