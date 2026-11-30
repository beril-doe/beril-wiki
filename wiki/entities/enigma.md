---
type: "Dataset"
description: "ENIGMA subsurface field-sample and genome collections (enigma_coral, genome depot) for the Oak Ridge contamination gradient, including Field Research Center groundwater MAG and metal data."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pitfalls.md", "summaries/webofmicrobes_explorer__REPORT.md"]
aliases: ["CORAL", "ENIGMA CORAL", "ENIGMA FRC", "ENIGMA Field Research Center data", "ENIGMA Genome Depot", "ENIGMA ORFRC", "ENIGMA field isolates", "ENIGMA projects", "Genome Depot", "ORFRC", "Oak Ridge FRC", "Zhou Lab 16S", "enigma_coral", "enigma_genome_depot_enigma"]
---
# ENIGMA

ENIGMA covers subsurface field-sample and genome collections (enigma_coral and the genome depot) for the Oak Ridge contamination gradient, including Field Research Center groundwater MAG and metal data. The holdings are large: 4,346 ENIGMA SDT samples. Use is thin: ENIGMA holds 36% of tables but appears in only 6 audited BERIL projects. [src: berdl_data_atlas] Specific geochemistry gaps limit some analyses. [src: discoveries, comprehensive_metal_ecology] Later reports add genome-side detail: the Genome Depot holds 3,110 genomes and 6.8M proteins, and 123 strains fall into 8 metabolic guilds. [src: genotype_to_phenotype_enigma] Other reports draw the field data into ecological analyses, with caveats on coverage and site specificity. The pitfalls digest adds cautions on taxonomy depth, table structure and strain-name matching. See [[entities/kbase-data-lakehouse]].

## Key facts

- The inventory lists 4,346 ENIGMA SDT samples, 579 ENIGMA DDT measurement 'bricks' and 218,510 ENIGMA SDT ASVs (amplicon sequence variants). [src: berdl_data_atlas]
- It lists 3,110 ENIGMA depot genomes and 6,705 ENIGMA SDT genomes. [src: berdl_data_atlas]
- The field_observational topic accounts for 40% of tables, dominated by ENIGMA SDT/DDT structure. [src: berdl_data_atlas]
- The enigma tenant spans 5 topics with entropy 0.43 and is described as deep-but-narrow. [src: berdl_data_atlas]
- ENIGMA holds 36% of tables but appears in only 6 audited BERIL projects. [src: berdl_data_atlas]
- The ENIGMA CORAL database has 47 tables in enigma_coral on the KBase Data Lakehouse. [src: field_vs_lab_fitness]
- ENIGMA CORAL contains 4,346 field samples with uranium and metals geochemistry across 596 Oak Ridge locations, and 213,044 community-composition ASVs. [src: field_vs_lab_fitness]
- All 6,705 genomes and 15,015 genes in ENIGMA CORAL are Oak Ridge environmental isolates, not Desulfovibrio vulgaris Hildenborough (DvH). [src: field_vs_lab_fitness]
- The Genome Depot contains 3,110 genomes and 6.8M proteins, with 3.7M KO and 6.4M COG annotations. [src: genotype_to_phenotype_enigma]
- The local CORAL dataset has 596 locations and 587 ASV communities, with 123 strains mapped to 24 wells. [src: genotype_to_phenotype_enigma]
- One report describes ENIGMA CORAL as previously undocumented and as containing rich community composition and geochemistry data suitable for ecological analysis. [src: lab_field_ecology]
- The 2018 Web of Microbes (WoM) snapshot contains 37 organisms across 5 ENIGMA-funded projects. [src: webofmicrobes_explorer] It includes 10 ENIGMA groundwater isolates with 1,050 observations in R2A medium. [src: webofmicrobes_explorer] The generated data/wom_projects.csv holds 5 rows of ENIGMA projects with DOIs. [src: webofmicrobes_explorer]

## Collections and tables

For subsurface field samples, the data atlas report recommends the enigma_coral SDT/DDT/sample tables. Genomes join through enigma_genome_depot_enigma on genome_id. [src: berdl_data_atlas]

- enigma_coral supplies sdt_sample, sdt_genome, sdt_asv and ddt_ndarray: field samples, MAGs (metagenome assembled genomes), ASVs and multidimensional measurement datasets. [src: berdl_data_atlas]
- enigma_genome_depot_enigma supplies browser_genome, browser_gene and browser_protein, the genome, gene and protein browser depot. [src: berdl_data_atlas]
- Per-genome genomic features are derived from the ENIGMA Genome Depot, enigma_genome_depot_enigma. [src: genotype_to_phenotype_enigma]
- The genotype-to-phenotype report uses enigma_coral for growth curves, strain metadata, isolation locations, ASV community data and GTDB-Tk taxonomy. [src: genotype_to_phenotype_enigma]
- It uses enigma_genome_depot_enigma for KO, COG, OG, EC and GO genome annotations for all 123 ENIGMA strains. [src: genotype_to_phenotype_enigma]
- The cultivation-gap report used the Genome Depot tables browser_genome, browser_gene, browser_protein, browser_protein_kegg_orthologs, browser_kegg_ortholog and browser_taxon for cultured genome inventory and KO annotations. [src: oak_ridge_cultivation_gap]
- That report originally used enigma_coral tables sdt_bin and sdt_assembly for MAG bin inventory, but the assembly FASTAs were inaccessible. [src: oak_ridge_cultivation_gap]
- For FRC MAG KO (KEGG ortholog) content, the metal ecology report used browser_genome, browser_gene, browser_protein_kegg_orthologs, browser_kegg_ortholog and browser_sample. [src: comprehensive_metal_ecology]
- Oak Ridge FRC groundwater metal concentrations come from ddt_brick0000007. [src: comprehensive_metal_ecology]
- The contamination-functional project used ddt_brick0000010, ddt_brick0000459, ddt_brick0000454, sdt_sample, sdt_community and sdt_location for geochemistry, community composition, taxonomy linkage and sample metadata. [src: enigma_contamination_functional_potential]
- The lab-field ecology report read ENIGMA CORAL geochemistry from enigma_coral.ddt_brick0000010 via Spark, with metal concentrations per sample for 108 sites. [src: lab_field_ecology]
- It read community data from enigma_coral.ddt_brick0000459 (ASV counts per community, 868K rows) and ASV taxonomy from enigma_coral.ddt_brick0000454 (ASV-to-genus mapping, 627K rows). [src: lab_field_ecology]
- Its generated files were site_geochemistry.tsv (108 samples x 48 molecule concentrations), asv_counts.tsv (132K non-zero ASV x community counts), asv_taxonomy.tsv (96K ASVs with genus and phylum), sample_metadata.tsv (108 samples with location and date) and genus_abundance.tsv (relative abundance for 1,391 genera x 108 samples). [src: lab_field_ecology]
- The SSO ASV ecology report used sdt_sample, sdt_location, sdt_community, ddt_ndarray, ddt_brick0000457-459 and ddt_brick0000477-479 for sediment and groundwater 16S ASV data, metadata and well coordinates. [src: enigma_sso_asv_ecology]
- Pump-test ASV data (Brick 460-462, wells L8/M5/U2) remain available for future extraction. [src: enigma_sso_asv_ecology]
- The Carbon Census used genome_depot protein reaction, ortholog and enzyme annotations, plus an isolate-to-strain-to-NCBI-taxid crosswalk. [src: enigma_carbon_census_1]
- It took SSO field genus occurrence from Zhou Lab 16S data and enigma_coral bricks. [src: enigma_carbon_census_1]
- The taxonomy brick enigma_coral.ddt_brick0000454 reaches only Genus, with no species or strain rows. [src: discoveries]
- The ENIGMA CORAL TnSeq and DubSeq content is small: the single TnSeq library is for FW300-N2E2 (Pseudomonas), and DubSeq libraries cover E. coli, P. putida and B. thetaiotaomicron. [src: field_vs_lab_fitness]
- A strain-name collision involving ENIGMA MT20 contaminated genus-environment profiles with spurious clinical data. [src: pitfalls]

## Table structure cautions

The pitfalls digest describes how enigma_coral tables are organised and where they can mislead. [src: pitfalls]

- Tables follow a prefix scheme: sdt_* hold scientific data, ddt_* hold numerical bricks or arrays, and sys_* hold system or metadata rather than primary scientific data. [src: pitfalls]
- ddt_brick* columns are numerical arrays with non-tabular shape, so standard SQL projections may not work as expected. [src: pitfalls]
- Many tables timed out during ingest introspection, so schemas may be partial. Confirm them with DESCRIBE EXTENDED before writing queries. [src: pitfalls]

## Taxonomy depth and strain-name collisions

ENIGMA taxonomy in ddt_brick0000454 currently contains only Domain through Genus levels. Attempting a species-level bridge directly from it can fail or silently reuse genus-level mappings while appearing higher resolution. The report proposes verifying the available taxonomy levels first. If species or strain labels are absent, it suggests an explicit species-proxy mode (unique genus to single GTDB clade) that reports mapped-coverage loss. Alternatively it suggests metagenomes or an ASV reclassification pipeline, which support species and strain resolution. [src: pitfalls]

Short field-isolate strain names such as MT20, MT42, GW460-LB6 and FW507-14TSA are not globally unique. Matched through ncbi_strain_identifiers, they can hit unrelated NCBI organisms. ENIGMA MT20 is Rhodanobacter glycinis from groundwater in Xanthomonadales, whereas GTDB MT20 is clinical Streptococcus pneumoniae in Lactobacillales. In genotype_to_phenotype_enigma, 12 of 32 pangenome linkages via ncbi_strain_identifiers were incorrect genus matches. [src: pitfalls]

## Geochemistry gaps

- For the SSO Subsurface Observatory campaign, 221 METALS/ICTOC/ISOTOPES/NH3NO2 sample tubes are registered in CORAL sdt_sample. No Assay Geochemistry processes are linked, and the measurement values were never ingested. [src: discoveries]
- The SSO ASV report states the same gap. Environmental inferences there rest on community composition alone, and the plume model awaits geochemical confirmation. [src: enigma_sso_asv_ecology]
- It proposes loading these 221 registered geochemistry samples into CORAL to correlate community composition directly with environmental measurements and validate or refute the plume model. [src: enigma_sso_asv_ecology]
- The genotype-to-phenotype report also has no geochemistry linkage yet: well-level uranium, nitrate and metal concentrations are in CORAL bricks 10/80, but sample-to-location name resolution is incomplete. [src: genotype_to_phenotype_enigma]
- It proposes linking strain-isolation-well coordinates in coral_strain_locations.tsv to per-well geochemistry, to test whether acid-tolerant Cluster B strains come from higher-contamination wells locally. [src: genotype_to_phenotype_enigma]
- In the metal ecology report, the within-site Spearman analysis of 29 MAGs in 3 wells gave burden ρ = −0.41 with p = 0.029. The report classed it as uninformative because of a data coverage failure. [src: comprehensive_metal_ecology]
- The FRC data cover n = 3 wells, which is uninformative at this sample size. [src: comprehensive_metal_ecology]
- The report's notebook 11_enigma_frc_replication.ipynb carries out this FRC site-level Spearman replication. [src: comprehensive_metal_ecology]
- That report proposes using geochemistry beyond ddt_brick0000007 to cover the remaining 18 wells with MAG data. [src: comprehensive_metal_ecology]
- It also proposes testing whether genera with higher metal-gene density show lower occupancy turnover across time points, using longitudinal MAG data. [src: comprehensive_metal_ecology]

## Field-versus-lab fitness (DvH)

The field_vs_lab_fitness report found that ENIGMA CORAL has no Desulfovibrio vulgaris Hildenborough (DvH) data. It judged the field geochemistry and community data potentially useful for future analyses but not for gene-level fitness analysis. In its DvH experiment classification, Field-stress comprises 78 experiments (10.3%), representing FRC contaminants (uranium, mercury, nitrate, nitrite, oxygen, NO). It classed cobalt, nickel, zinc, copper, manganese, selenium, molybdate, tungstate and aluminum as field heavy metals because DvH encounters them at Oak Ridge FRC sites. [src: field_vs_lab_fitness]

It proposes applying the classification to other ENIGMA organisms with Fitness Browser data, such as Pseudomonas FW300 strains. It also proposes using the 213K ASVs and 4,346 field samples to test whether Desulfovibrio abundance at Oak Ridge correlates with geochemistry conditions tested in the Fitness Browser. [src: field_vs_lab_fitness]

## Genome collection and metabolic guilds

Hierarchical clustering of KO presence/absence (Jaccard distance, 7,167 unique KOs across 123 strains) identifies 8 metabolic guilds spanning 20 taxonomic orders. Guilds align with but are not identical to taxonomy, because functional gene content rather than phylogeny defines them. [src: genotype_to_phenotype_enigma]

- Genome sizes range from 2.6 to 11.4 Mb and correlate strongly with KO diversity (1,256-3,014 unique KOs per strain, median 2,121). [src: genotype_to_phenotype_enigma]
- The Pseudomonas_E guild (27 strains, avg 2,658 KOs) contains 5 of 7 Fitness Browser anchor strains and is the best-sampled for modeling. [src: genotype_to_phenotype_enigma]
- The Flavobacteriales guild (6 strains, avg 1,372 KOs) has the fewest functional genes and is the hardest out-of-distribution prediction target. [src: genotype_to_phenotype_enigma]
- COG class profiles show guild-specific enrichment, largest in categories L (replication/repair/recombination) and M (cell wall/membrane biogenesis). [src: genotype_to_phenotype_enigma]
- Using CORAL brick 522 GTDB-Tk taxonomy and checking genus consistency reduced pangenome linkages from 32 to 20 and eliminated all false matches. [src: genotype_to_phenotype_enigma]
- Pseudomonas FW300-N2E3 was isolated from groundwater at the Oak Ridge Field Research Center (ENIGMA SFA), where it lives in complex microbial communities. [src: fw300_metabolic_consistency] The fw300_metabolic_consistency report proposes using its tryptophan overflow finding to parameterize a community model of cross-feeding with known tryptophan auxotrophs in Oak Ridge groundwater. [src: fw300_metabolic_consistency]

## Cultivation gap

The cultivation-gap report compares 3,110 Genome Depot cultured-isolate genomes, primarily from the Oak Ridge FRC over 20+ years, with 2,279 QC-passing subsurface MAGs from kbase_ke_pangenome. Of the 3,110 cultured genomes, 3,102 have KO annotations. [src: oak_ridge_cultivation_gap]

- The cultured collection is dominated by Pseudomonadaceae (180 genomes), Variovorax (123), Cupriavidus (111) and other Burkholderiales, all described as readily cultivable. [src: oak_ridge_cultivation_gap]
- Cultured isolates are predominantly Proteobacteria with large genomes (5-7 Mbp), while the MAG cohort includes 40% Patescibacteria with streamlined genomes (0.5-1.5 Mbp). [src: oak_ridge_cultivation_gap]
- Caveat: the MAG side was originally 623 ORFRC-specific MAGs from enigma_coral, but their assembly FASTAs were inaccessible from JupyterHub. The findings therefore concern subsurface systems generally, not Oak Ridge specifically. [src: oak_ridge_cultivation_gap]
- Caveat: composition differences may reflect geography as much as cultivation bias. [src: oak_ridge_cultivation_gap]
- Cultured KOs came from the Genome Depot pipeline (unknown tool version), MAG KOs from bakta via kbase_ke_pangenome.bakta_db_xrefs. [src: oak_ridge_cultivation_gap]
- For 147 matched cultured genomes (153 ENIGMA records), Genome Depot and eggNOG-mapper agree on 5,751 KOs, with 1,505 Depot-only and 148 eggNOG-only assignments, pooled Jaccard 0.777. [src: oak_ridge_cultivation_gap]
- The report proposes annotating the 623 ORFRC-specific MAGs once the FASTAs are accessible, for a site-matched table. [src: oak_ridge_cultivation_gap]

## Field validation of metal-diverse genera

PRJNA1084851 holds 133 MiSeq 16S runs (SRR28246018–SRR28246150) from the ENIGMA-funded ORFRC Tennessee Water Research 2024 study, doi:10.1016/j.watres.2024.121460. It sampled 8 groundwater wells at the ORFRC. Community weighted mean (CWM) differed across the 8 wells (Kruskal-Wallis H = 29.10, n = 133, p = 0.0001). Wells FW215 and FW216 lie within the U/NO₃ plume. [src: microbeatlas_metal_ecology]

The report states Tracks A and B are complete. Track A used 1,624 Data Lakehouse groundwater samples and found metal-diverse genera more prevalent in groundwater (Spearman ρ = +0.112, p = 0.0019; Mann-Whitney p = 0.007). The report says both tracks independently confirm the PGLS prediction in field data. [src: microbeatlas_metal_ecology] See [[concepts/field-validation-of-metal-diversity-genera-in-contaminated-groundwater]].

## Contamination and functional potential

The contamination-functional project found no broad association. Its one surviving signal was exploratory and depended on coverage and model specification. [src: discoveries] See [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential]].

- The overlap set had 108 samples with both geochemistry and community composition. The geochemistry matrix was (108, 49). [src: enigma_contamination_functional_potential]
- It held 41,711 community taxon rows, 212 distinct communities and 1,392 distinct genera. [src: enigma_contamination_functional_potential]
- Primary univariate associations were non-significant for defense, stress, metabolism and mobilome outcomes in both mapping modes. [src: discoveries]
- After coverage-aware sensitivity models, the contamination-defense association became significant. Coverage-adjusted OLS (ordinary least squares) gave contamination p = 3.98e-4 relaxed and 3.54e-3 strict. [src: discoveries]
- The high-coverage subset Spearman gave p = 0.0207 relaxed and 0.0098 strict. [src: discoveries]
- The report concludes the strongest signal is conditional on mapping coverage and model specification, not broad across outcomes. [src: discoveries]
- After global BH-FDR (Benjamini-Hochberg false discovery rate) correction, confirmatory genus-level defense Spearman tests stayed null (p=0.546/0.483; q=0.862/0.849). [src: discoveries]
- The relaxed coverage-adjusted defense model retained q=0.046 and was exploratory. Strict and other sensitivity signals attenuated above q<0.1. [src: discoveries]
- The report recommends prioritizing null confirmatory evidence and framing positive results as exploratory. [src: discoveries]
- Four contamination-index constructions (all-metals composite, uranium-only, top-3 variance metals, PCA-PC1) gave no significant confirmatory associations (all q=0.546 across 8 confirmatory-variant tests). [src: discoveries]
- The report concludes the null is not an artifact of one index formulation. [src: discoveries]

### Mapping modes and species proxy

- Computing strict and relaxed mapping independently in NB02 changed 1,140 of 1,590 genus-feature pairs (~71.7%). [src: discoveries]
- Site stress scores differed for all 108 samples. [src: discoveries]
- The report therefore says strict-versus-relaxed sensitivity should not be approximated by copied feature tables. [src: discoveries]
- The species_proxy_unique_genus mode kept 150 genera, but mean mapped abundance fell to 0.031 against 0.343 in strict/relaxed genus modes. [src: discoveries]
- In that mode the defense trend was positive but non-significant (rho=0.169, p=0.081). [src: discoveries]
- The report says true species-level gains likely need higher-resolution taxonomy or metagenomic mapping. [src: discoveries]
- The project contributes a reproducible ENIGMA-to-Data Lakehouse functional inference workflow with independent strict-versus-relaxed features, mapped-coverage diagnostics, a species-proxy mode and multi-tier modeling. [src: enigma_contamination_functional_potential]
- Its outputs are geochemistry_sample_matrix.tsv (108 rows), community_taxon_counts.tsv (41,711 rows) and sample_location_metadata.tsv (108 rows). [src: enigma_contamination_functional_potential]

## Carbon Census use

- The Carbon Census links 83 named compounds through structures, pathways, ENIGMA isolate strains, GTDB phylogeny, SSO field occurrence and global biome abundance. It treats the Tier 0 gap as a result. [src: enigma_carbon_census_1]
- It places 359 utilizer strains, 64 of them high-certainty, and 62 utilizer genera in the SSO field. [src: enigma_carbon_census_1]
- The atlas observes 62 implicated utilizer genera at genus resolution. Top aromatic-utilizer prevalences are ~0.7–0.9, and 3-hydroxybenzoic-acid utilizers reach 0.90. [src: enigma_carbon_census_1]
- NB07 was reframed as a straight SSO field-occurrence atlas using Zhou Lab 16S enigma_coral bricks. [src: enigma_carbon_census_1]
- data/environmental_atlas.tsv has 156 rows of local SSO genus occurrence. [src: enigma_carbon_census_1]
- The pangenome-to-ENIGMA taxonomic bridge is genus-level at best. The report avoids isolate-specific transfer of pangenome Tier-2 reconstructions and uses direct genome_depot annotation. [src: enigma_carbon_census_1]
- The report says the callable compounds' structural simplicity is at least as much an annotation-coverage ceiling as a biological-bioavailability one. Callable tracks structural simplicity partly because KEGG, ModelSEED and genome_depot annotate simple, common, pollutant-adjacent aromatics. [src: enigma_carbon_census_1]

## Proposed cross-collection use

UC2 proposes the enigma ↔ phagefoundry bridge, with 11 shared keys. It asks whether subsurface prophages mobilize metal-resistance along the Oak Ridge contamination gradient. [src: berdl_data_atlas]
