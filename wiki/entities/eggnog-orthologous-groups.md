---
type: "Dataset"
description: "Hierarchical eggNOG orthology annotations used at the Firmicutes level with Bacteria/root fallback."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/cog_analysis__REPORT.md", "summaries/discoveries.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
aliases: ["OG", "eggNOG", "eggNOG OG", "eggNOG v6", "eggNOG-mapper", "eggnog_mapper_annotations"]
---
# eggNOG orthologous groups

This page covers hierarchical eggNOG orthology annotations used at the Firmicutes level with Bacteria/root fallback. [src: bacillota_b_subsurface_accessory] The `eggnog_mapper_annotations` table in [[entities/kbase-ke-pangenome]] on the [[entities/kbase-data-lakehouse]] provides KO, COG, KEGG_Pathway and BRITE annotation per gene_cluster. [src: gene_function_ecological_agora] The evidence is a set of project-level uses and caveats. It is not a single benchmark. In the truly dark genes report, eggNOG gives only partial signal for the dark clusters, which limits its use for the least characterized genes. [src: truly_dark_genes]

## Key facts

- The Bacillota_B analysis used Firmicutes-level OGs (ortholog groups; eggNOG tax 1239) where present, and fell back to Bacteria/root. [src: bacillota_b_subsurface_accessory] Its notebook `02_og_presence.ipynb` builds a genome × OG presence matrix this way. [src: bacillota_b_subsurface_accessory]
- Some enriched Bacillota_B OGs sit at the coarse root level. eggNOG has no Bacillota_B-specific tier, because Bacillota_B is GTDB-defined and eggNOG uses NCBI taxonomy. [src: bacillota_b_subsurface_accessory]
- Reports cite Cantalapiedra et al. (2021, Mol Biol Evol) for eggNOG-mapper. [src: lanthanide_methylotrophy_atlas]
- The `eggnog_mapper_annotations` table also gives PFAMs, which serve as a domain-name fallback for control detection. [src: gene_function_ecological_agora]
- The `kbase_ke_pangenome` collection supplies COG-derived functional features and a taxonomy bridge through this table. [src: enigma_contamination_functional_potential] The COG analysis also draws on it. [src: cog_analysis]
- The plant microbiome report lists the table among its inputs. [src: plant_microbiome_ecotypes]

## Coverage and comparison with Bakta

eggNOG has higher coverage than [[entities/bakta]] for the enrichment-style annotation types compared, but Bakta also annotates clusters that eggNOG misses. [src: discoveries]

- In the bakta_reannotation comparison, eggNOG beat Bakta on COG (51% vs 8.2%). [src: discoveries]
- It also won on KEGG (38.5% vs 17.3%). [src: discoveries]
- It also won on Pfam (63% vs 7.7%). [src: discoveries]
- The union of the two raises any-functional-annotation coverage from ~70% to 77.3%. [src: discoveries]
- Bakta rescues 11.2M clusters (of 39.2M) that eggNOG misses entirely. [src: discoveries]
- The report's explanation is that Bakta's PSC uses DIAMOND fast mode, while eggNOG uses HMM-based ortholog assignment. [src: discoveries]
- For now the report keeps eggNOG as the better source for COG/KEGG/Pfam enrichment analysis. [src: discoveries]

Other reports give coverage figures for their own scopes. COG annotations cover ~70% of genes in the COG analysis, and unassigned genes may skew distributions. That report also notes that eggNOG v6 annotations may differ from original COG assignments. [src: cog_analysis]

In the KO extraction over 18,989 species, 74,450,297 of 103,629,867 gene clusters were eggNOG-annotated (71.8% annotation rate). Parsing KEGG_ko gave 43,803,890 gene-cluster–KO edges and 13,062 unique KOs. [src: gene_function_ecological_agora]

### Truly dark clusters

The truly dark genes report measures eggNOG on its own scope of truly dark clusters. It does not compare this with the figures above. In that report, eggNOG-mapper gives partial signal for 43.5% of truly dark clusters. However, 55.4% of COG assignments are category S, function unknown. The report counts 2,551 eggNOG annotations for 2,551 truly dark clusters (43.5%). Only 17.0% of these clusters have COG categories, and 4.6% have KEGG KOs. [src: truly_dark_genes]

## Pipeline concordance

For 147 ENIGMA cultured genomes (153 ENIGMA records → 147 unique pangenome genomes), the oak_ridge_cultivation_gap report compared Genome Depot KO calls with eggNOG-mapper annotations. [src: oak_ridge_cultivation_gap] See [[concepts/annotation-pipeline-concordance-for-kegg-ortholog-calls]].

- Pooled across genomes, the two pipelines agree on 5,751 KOs. There are 1,505 Depot-only and 148 eggNOG-only assignments, and the pooled-set Jaccard similarity is 0.777. [src: oak_ridge_cultivation_gap]
- Per-genome Jaccard is much lower, with median 0.140 and IQR 0.057–0.400. [src: oak_ridge_cultivation_gap]
- The report attributes the gap to eggNOG calling a narrower KO set per genome (typically ~1,000–1,800 KOs, vs ~1,500–2,200 for the Depot). That inflates the union denominator. [src: oak_ridge_cultivation_gap]
- It reads the gap as consistent with pipeline sensitivity differences, not systematic disagreement about which functions are present. [src: oak_ridge_cultivation_gap]

## Label and marker pitfalls

eggNOG calls can be wrong for specific markers. See [[concepts/limits-of-keyword-and-marker-based-functional-annotation]] and [[entities/lanmodulin]].

- eggNOG `Preferred_name='lanM'` flags 505 additional genomes, none also bakta-validated. They are concentrated in unrelated gut Bacillota. [src: discoveries] Examples are *Streptococcus pneumoniae* (10), *Blautia_A wexlerae* (9), *Enterococcus faecalis* (8) and *Ruminococcus_B gnavus* (8). None of them is a lanthanide user. [src: lanthanide_methylotrophy_atlas]
- The reports suggest that the label is stale or a propagated seed-ortholog mislabeling, not a true homology call. [src: discoveries, lanthanide_methylotrophy_atlas] The lanthanide report calls the false positives concentrated in a handful of *Streptococcus*, *Blautia* and *Enterococcus* species and proposes an upstream report. [src: lanthanide_methylotrophy_atlas]
- Filtering by `KEGG_ko LIKE '%K02030%'` returns 46,369 hits across nearly every phylum, almost none of them xoxJ. [src: discoveries]
- In the lanthanide hit-bearing genome matrix, xoxJ was called by both sources in 41 genomes, by eggNOG only in 46,369 and by bakta only in 20. The report trusts bakta only, because K02030 is non-specific. [src: lanthanide_methylotrophy_atlas]
- For xoxF, 418 genomes were called by both sources, 3,272 by eggNOG only and 1,402 by bakta only. The report uses eggNOG K00114 as primary, with bakta as union. [src: lanthanide_methylotrophy_atlas]
- For mxaF, 4 genomes were called by both sources, 191 by eggNOG only and 8 by bakta only. The report trusts eggNOG K14028. [src: lanthanide_methylotrophy_atlas]
- In the PHB (polyhydroxybutyrate) report, phaR (K18080) was absent from all 27K species in the eggNOG annotations. The report suggests poor annotation coverage or misassignment. [src: phb_granule_ecology]
- eggNOG's PFAMs column stores domain names (such as HisKA), not accessions (such as PF00512). [src: gene_function_ecological_agora] In the PHB report, all 11,792 phaC clusters fell into "other_pfam" for this reason, because eggNOG gave Abhydrolase_1 and PhaC_N instead of PF00561 and PF07167. The report says this remains a limitation. [src: phb_granule_ecology] See [[concepts/reference-database-table-choice-and-pfam-versioning-in-lakehouse-queries]].
- The ENIGMA contamination report warns that COG-fraction proxies are coarse summaries, not curated resistance pathways. [src: enigma_contamination_functional_potential]
- In the truly dark genes report, candidate DvH/206658 has score 9 and a stress phenotype (|f| = 5.4). eggNOG suggests trehalose synthase despite the hypothetical annotation, potentially indicating a mis-annotation or novel variant. [src: truly_dark_genes]

## Use in other analyses

### Dark-gene conservation

- NB11b queried the full 27,690-species GTDB r214 pangenome. It exploded eggNOG_OGs across 93.5M gene clusters and matched 11,774 dark gene root OGs. [src: functional_dark_matter]
- Propagating root_og assignments within Fitness Browser ortholog groups recovered an additional 5,206 dark genes (9.1%) that lacked pangenome links. [src: functional_dark_matter]
- The eggNOG breadth classification used in NB05's s_pangenome score does not discriminate, because 99.9% of dark gene clusters map to universal root-level OGs. [src: functional_dark_matter] The count is 30,721 of 30,756, and these are root-level OGs present across domains of life. [src: functional_dark_matter] See [[concepts/phylogenetic-breadth-and-pangenome-conservation-of-dark-genes]].

### Plant enrichment

- NB03 aggregated 93M eggNOG annotations server-side. That gave OG-level prevalence for 5,671 OGs passing a 5% prevalence filter. [src: plant_microbiome_ecotypes]
- Fisher's exact tests with BH-FDR (Benjamini-Hochberg false discovery rate) correction found 94.2% of tested OGs (5,341/5,671) associated with plant status. [src: plant_microbiome_ecotypes] Of these, 3,840 showed strong enrichment (OR>2, odds ratio) at q<0.05. [src: plant_microbiome_ecotypes]
- The report reads this near-saturation as taxonomic divergence between plant-associated and non-plant bacteria, not plant-specific functional enrichment. It identifies the phylum-controlled subset as the meaningful signal. [src: plant_microbiome_ecotypes]
- NB09 annotated all 50 Phase 1 plant-enriched OGs with eggNOG descriptions, InterProScan domain hits, GO (Gene Ontology) terms and MetaCyc pathways. [src: plant_microbiome_ecotypes] All 50 had eggNOG descriptions. [src: plant_microbiome_ecotypes]

### Pathway and prophage queries

- eggNOG annotations identified 118,513 PHB-related gene clusters across 19,496 species. [src: phb_granule_ecology]
- The prophage report used eggNOG annotations as proxies for prophage genes, not dedicated tools such as geNomad or VIBRANT. [src: prophage_ecology] Querying 93M annotations with 112 WHERE clause conditions found 4,005,537 prophage-associated gene clusters across 27,702 species. [src: prophage_ecology]
- The report says this likely inflates prophage prevalence by counting domesticated remnants and bacterial homologs of phage genes. Its false positive rate is uncharacterized. [src: prophage_ecology]
