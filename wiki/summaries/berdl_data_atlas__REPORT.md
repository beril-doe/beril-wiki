---
type: "Summary"
description: "Summary of the project BERDL Data Atlas — Inventory, Topic Map, and Cross-Reference Synergies."
doc_type: "short"
full_text: "sources/berdl_data_atlas__REPORT.md"
---
# BERDL Data Atlas — Inventory, Topic Map, and Cross-Reference Synergies

This report asks what the KBase Data Lakehouse holds, who funds it, how its tenants connect, and how much of that connection BERIL projects already use. It finds a broad and deep platform with 1,740 deduplicated tables across 119 databases, 17 tenants and 10 funding agencies or programs. It also finds 536 schema-level cross-tenant bridges, and five high-leverage bridges had zero realized use at audit time. The evidence is direct counting and a schema scan. Only one use case, the structural fitness atlas (UC1), was checked against live data. [src: berdl_data_atlas]

## Key Findings

### The platform is broad and deep, and DOE funds most of it

The inventory and the row counts together show a platform with depth across many biological dimensions. The headline tables span genomes, genes, proteins, structures, fitness, samples, mass spec, viruses and literature. Examples are about 1.01 B pangenome genes, 241M AlphaFold predicted structures, 75M metatranscriptomic abundance rows and 40M PubMed records. DOE accounts for about 78% of tables, and DOE-BER is the only agency that covers all 15 biological topics. Other collections are narrow: PhageFoundry is a mono-topic DOE BRaVE collection, and the report's Limitations section corrects its originally inferred Defense / HHS funding. The evidence is direct counting. It is strong for the tables counted. Two tenants, evaluation and lambda, remain unmapped to agencies. [src: berdl_data_atlas] See [[concepts/entity-class-depth-and-data-volume-of-a-biological-data-platform]] and [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform]].

### Many joins are possible in the schema, but only UC1 is validated

A schema scan of 29 canonical join keys found 536 cross-tenant bridges. This shows that the schema admits joins. It does not show that the values overlap, and that has been established only for UC1. The `genome_id` key also means different things in KBase, NCBI and MAG pipelines. UC1 joins FitnessBrowser to AlphaFold. The proposed recipe needed correction, because FitnessBrowser exposes (orgId, locusId), not protein_id. The corrected join gives 55,454 genes across 48 organisms with both fitness data and an AlphaFold model. [src: berdl_data_atlas] The strength here is a sample validation. See [[concepts/join-key-validity-and-identifier-format-mismatches]] and [[concepts/structure-fitness-integration-of-mutant-fitness-data-with-predicted-protein-structures]].

### Realized use is concentrated, and high-leverage bridges are untapped

The audit found 77% (51/66) of BERIL projects spanning multiple tenants. Use is concentrated on the kbase × kescience axis, with 36 projects. Five bridges had zero realized use at audit time. They include kescience ↔ refdata (12 keys, including AlphaFold IDs), kbase ↔ refdata (11 keys) and nmdc ↔ refdata (9 keys). The proposed use cases UC2 and UC4 build on enigma ↔ phagefoundry and nmdc ↔ protect. These cases are untested proposals. The audit reads READMEs only, so its counts are lower bounds. [src: berdl_data_atlas] See [[concepts/realized-versus-theoretical-cross-collection-data-reuse]] and [[concepts/untapped-cross-program-synergy-use-cases-for-environmental-and-clinical-microbiology]].

## Data volume and depth across biological entity classes

The report counts rows in 65 curated headline tables on the live cluster. It finds the KBase Data Lakehouse both broad and deep: 1,740 deduplicated tables across 119 databases, 17 tenants and 10 funding agencies or programs, spanning 17 biological topics. [src: berdl_data_atlas] The evidence is direct row counting (COUNT(*) for most tables), with the limits noted at the end. See also [[concepts/entity-class-depth-and-data-volume-of-a-biological-data-platform]].

### Overall breadth and depth

The report describes the platform as simultaneously broad (17 tenants, 10 funding programs, 17 topics) and deep (billion-row gene records, hundreds of millions of protein clusters, hundred-million-row community profile tables, tens of millions of fitness measurements). It also says the 65 headline tables show depth across genomes, genes, proteins, structures, phenotype/fitness, samples, community profiles, mass spec, viruses, biochemistry, ontology, environment and literature. It claims this is the first per-entity-class depth inventory. Reference layers for biochemistry, mass spec, growth phenotype, viral genomes and environmental embeddings are queryable from one Spark cluster. [src: berdl_data_atlas]

### Genomes, pangenomes and genes

The largest entity table is kbase_ke_pangenome.gene, with 1,011,650,903 rows (~3.4K genes × 293K genomes). [src: berdl_data_atlas] The report's counts for this class are below.

- 293,059 KBase ke_pangenome genomes [src: berdl_data_atlas]
- 27,690 GTDB species clades / pangenomes [src: berdl_data_atlas]
- 132.5M gene clusters [src: berdl_data_atlas]
- 1,011,650,903 KBase pangenome genes [src: berdl_data_atlas]

Other genome collections:

- refdata holds 1,158,553 SPIRE MAGs and 52,515 JGI GEM-MAGs. [src: berdl_data_atlas]
- The inventory lists 3,110 ENIGMA depot genomes (6,705 ENIGMA SDT genomes), 4,923 PROTECT MIND genomes, and ~1,950 PhageFoundry host genomes across 5 host species. [src: berdl_data_atlas]

### Proteins and structures

The inventory lists 215,130,942 UniProt proteins. Cluster counts (2026-01) are 475,217,233 UniRef100, 188,848,220 UniRef90 and 60,315,044 UniRef50. It also lists 241,070,489 AlphaFold predicted structures and ~253K PDB experimental structures. [src: berdl_data_atlas]

### Phenotype, fitness and growth

FitnessBrowser holds 27,410,721 per-gene fitness measurements across 7,552 experiments and 228,709 genes. The inventory also lists 97,334 BacDive strain phenotype profiles and 57,302 carbon-source phenotype measurements. Web of Microbes has 10,744 growth observations across 37 organisms. [src: berdl_data_atlas]

### Samples, environment and community data

MicrobeAtlas has 463,972 16S samples, 98,919 OTUs and 260,831,135 OTU-count rows. [src: berdl_data_atlas] Other sample and environment layers:

- 114,943 USGS produced-water samples [src: berdl_data_atlas]
- 16,640 NMDC biosamples [src: berdl_data_atlas]
- 5,438 NETL produced-water DNA samples [src: berdl_data_atlas]
- 4,346 ENIGMA SDT samples [src: berdl_data_atlas]
- 579 ENIGMA DDT measurement 'bricks' [src: berdl_data_atlas]
- 2,371 Planet Microbe samples [src: berdl_data_atlas]
- 218,510 ENIGMA SDT ASVs [src: berdl_data_atlas]
- 83,287 AlphaEarth environment embeddings indexed to KBase genomes [src: berdl_data_atlas]

For community multi-omics, NMDC GOLD has 75,119,498 metatranscriptomic abundance rows. The inventory lists 29,023,980 kraken and 482,669 gottcha taxonomic profile rows. It lists 9,928,244 NOM mass spec assignments. [src: berdl_data_atlas]

### Viruses, biochemistry, ontology and literature

refdata holds 24,435,662 MetaVR and 15,677,623 IMG/VR viral sequence records. PhageFoundry has 933,103 strain-modelling gene records. For biochemistry, the inventory lists 56,012 ModelSEED reactions, 45,708 compounds and 17,783 Rhea reactions. The NMDC integrated collection has 48,196 GO terms and 8,813 EC terms. Literature holds 255,096 PaperBLAST curated genes and 39,994,988 PubMed article records. [src: berdl_data_atlas]

### Rounded headline figures

The report's summary gives rounded figures. They are ~1.01 B pangenome genes (293K genomes / 27.7K species pangenomes / 132.5M gene clusters). They also give 475M UniRef100 + 189M UniRef90 + 60M UniRef50 clusters, 241M AlphaFold predicted structures, 261M MicrobeAtlas OTU-count rows, 75M metatranscriptomic abundance rows, 27.4M FitnessBrowser measurements and 40M PubMed records. [src: berdl_data_atlas]

### Limits on the counts

- Most depth counts are COUNT(*) row totals. Only the canonical KBase genome count uses COUNT(DISTINCT genome_id). [src: berdl_data_atlas]
- A pangenome gene row is one (genome, gene) pair, so 1.01B genes ≈ 293K genomes × ~3.4K genes per genome. [src: berdl_data_atlas] It is not a count of distinct genes.
- The atlas does not deduplicate across tenants. [src: berdl_data_atlas] refdata and kbase may hold the same UniProt entries through different cluster indices. ENIGMA and the genome-depot tables share genome records with the ENIGMA SDT layer. [src: berdl_data_atlas] Counts from different tenants may therefore overlap.

## Funding agency and topic coverage of the lakehouse tenants

DOE funds most KBase Data Lakehouse tables, and DOE-BER is the only funder covering every biological topic. Topic ownership is concentrated, with a few tenants dominating several topics. Two tenant-to-agency mappings remain unverified. [src: berdl_data_atlas] See also [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform]].

### Agency share of tables

DOE accounts for ~78% of tables: DOE-BER 63%, DOE BRaVE 14%, DOE/NSF 0.6% and DOE-FE 0.4%. ARPA-H (PROTECT) contributes 4%. NSF (Planet Microbe) contributes 3.5%. DOI (USGS) and the academic, multi and user namespaces fill the rest. [src: berdl_data_atlas]

### Topic coverage by agency

Coverage is heavily skewed. DOE-BER is the only agency covering all 15 biological topics. ARPA-H (PROTECT) spans 6 topics. Defense / HHS is mono-topic: PhageFoundry, all in `mobile_phage`. NSF (Planet Microbe), DOE-FE (NETL) and DOI (USGS) are narrow in topic but cover unique sample types. [src: berdl_data_atlas]

The report's Limitations section later records user-confirmed corrections that replace the "Defense/HHS" label. It assigns phagefoundry to DOE BRaVE and msyscolo to DOE/NSF, replacing the initial "likely" Defense/HHS and NSF/USDA inferences. The report says these corrections are already in `data/tenant_to_agency.csv`. [src: berdl_data_atlas] The Defense / HHS result above reflects the earlier inference.

### Topic concentration

Six topics are >75 % single-owner. PhageFoundry owns 96 % of `mobile_phage`. kbase owns 79 % of `pangenome`. refdata owns 78 % of `reference_protein`. Seven topics are cross-tenant, with a top-tenant share ≤ 55 %. `taxonomy` spans 12 tenants, the broadest cross-tenant surface. [src: berdl_data_atlas]

Topics also differ greatly in share of tables:

| Topic | Share of tables |
|---|---|
| `field_observational` | 40%, dominated by ENIGMA SDT/DDT structure [src: berdl_data_atlas] |
| `mobile_phage` | 14%, PhageFoundry [src: berdl_data_atlas] |
| `fitness_phenotype` | 11% [src: berdl_data_atlas] |
| `genome` | 6.4% [src: berdl_data_atlas] |
| every other topic | <4% [src: berdl_data_atlas] |

The unclassified residual is 0.9% (16 rows), all personal scratch or one-off survey data. [src: berdl_data_atlas]

### Tenant breadth

Tenants differ in how evenly they spread across topics (topic count, entropy):

- `kbase`: 10 topics, entropy 2.87. It is the most evenly cross-topic tenant, the biological reference hub. [src: berdl_data_atlas]
- `nmdc`: 11 topics, entropy 2.61. It has the broadest coverage. [src: berdl_data_atlas]
- `protect`: 6 topics, entropy 2.37. It punches above its size. [src: berdl_data_atlas]
- `kescience`: 11 topics, entropy 1.83. It is the knowledge-engine layer. [src: berdl_data_atlas]
- `enigma`: 5 topics, entropy 0.43. It is deep-but-narrow. [src: berdl_data_atlas]
- `phagefoundry` and `usgs` are mono-topic. [src: berdl_data_atlas]

The report presents `table_topic_map.csv` as the first comprehensive, machine-readable catalog of the lakehouse with tenant, agency, program and biological-topic provenance. [src: berdl_data_atlas]

### Caveats

The `evaluation` and `lambda` tenants (4 tables total) remain unmapped to agencies. Their mappings are not yet verified by program documentation. The report lists verifying them as future work. [src: berdl_data_atlas]

## Cross-tenant bridges and canonical join keys

The report's linkage audit found 536 schema-level cross-tenant bridges in the KBase Data Lakehouse, defined by 29 canonical join keys. The evidence is a schema scan of the catalog. It shows that joins are possible in the schema, but it does not show that the values overlap. [src: berdl_data_atlas]

### The bridge atlas

The audit scanned 29 canonical join keys. They cover genome, taxonomy, sample, annotation, pathway, biochemistry, protein, phage, literature and KBase workspace identifiers. The 536 bridges are unordered and counted at the (tenant × topic) cell level. The report presents this as the first cross-tenant linkage atlas, showing which biological IDs (identifiers) bridge which tenant/topic cells. [src: berdl_data_atlas] See [[concepts/join-key-validity-and-identifier-format-mismatches]] for related key problems.

### Workhorse keys

The report calls five keys "workhorses" by tenant span. The table gives the number of tenants each key spans. [src: berdl_data_atlas]

| Key | Tenants spanned |
|---|---|
| sample_id | 10 [src: berdl_data_atlas] |
| genome_id | 9 [src: berdl_data_atlas] |
| ncbi_taxon_id | 9 [src: berdl_data_atlas] |
| feature_id | 9 [src: berdl_data_atlas] |
| ec_number | 8 [src: berdl_data_atlas] |

Some bridges share several keys, up to 7. Examples are kbase.pathway ↔ kescience.pathway and kescience.pathway ↔ phagefoundry.mobile_phage. The refdata.structural ↔ kescience.structural bridge uses alphafold_pdb, pfam and protein_id. [src: berdl_data_atlas]

### Guidance for users

The report gives a heuristic: an analysis that crosses topics, such as genome × phenotype × environment, almost certainly crosses tenants. It names genome_id, ncbi_taxon_id, sample_id and feature_id as the canonical bridge, whichever of them both sides expose. The file data/cross_tenant_bridges.csv lists the exact key set for each pair. [src: berdl_data_atlas]

### Caveats

- The report establishes value-space validity of joins only for UC1 (a use case). The atlas proves that the schema admits a join, not that the value spaces overlap. [src: berdl_data_atlas]
- The key genome_id means different things in different sources. It is a UPA in KBase, an accession in NCBI and a hash in MAG pipelines. [src: berdl_data_atlas] A schema-level bridge on genome_id therefore does not guarantee a usable join. [src: berdl_data_atlas]

## Realized cross-tenant use in BERIL projects and untapped bridges

The report's audit of BERIL projects finds that most already use more than one KBase Data Lakehouse tenant, mostly through one axis, while several high-leverage bridges had no realized use. The audit counts come from a README-based review, so they are lower bounds. The proposed use cases UC2–UC5 are untested proposals. [src: berdl_data_atlas]

### Realized cross-tenant use

77% (51/66) of audited BERIL projects span multiple tenants. Realized use concentrates on the kbase × kescience axis, with 36 projects. kbase appears in 53/66 projects (80%) and kescience in 35/66 (53%). The kbase ↔ kescience bridge accounts for 36 cross-tenant projects on its own, mostly pangenome × fitness joins via genome_id and ncbi_taxon_id. This bridge builds on the FitnessBrowser pangenome cross-reference of Price et al. (2018), published in Nature. In the Data Lakehouse it is now backed by the cross-organism pangenome of the KBase KE pipeline (Arkin et al. 2018). The report attributes the axis's dominance to both tenants being intra-DOE-BER, well documented, and covering the most cross-tenant topics (genome × phenotype). It reads the 536 schema-level bridges plus the 77% adoption as evidence that the architecture delivers cross-program synergy. It also names the concentration of DOE-BER biological references (KBase, KE Science, NMDC, ENIGMA, refdata) in one queryable space as the largest contributor to BERIL throughput. See [[concepts/realized-versus-theoretical-cross-collection-data-reuse]]. The report claims the first realized-versus-theoretical bridge overlay. [src: berdl_data_atlas]

### Under-used tenants

Table share and project use diverge for several tenants.

| Tenant | Share of tables | Audited BERIL projects |
|---|---|---|
| ENIGMA | 36% | 6 [src: berdl_data_atlas] |
| PhageFoundry | 14% | 5 [src: berdl_data_atlas] |
| PROTECT | 4% | 2 [src: berdl_data_atlas] |

The report states that PhageFoundry (DOE BRaVE) and PROTECT (ARPA-H) each appear in fewer than 8 projects despite spanning relevant topics. It treats ibd_phage_targeting and cf_formulation_design as existing bridge patterns, and says scaling them is a coordination problem, not a technical one. [src: berdl_data_atlas]

### Untapped bridges

Five high-leverage bridges had zero realized use at audit time. [src: berdl_data_atlas] The report lists them with their shared-key counts:

- kescience ↔ refdata: 12 keys, including AlphaFold identifiers. [src: berdl_data_atlas]
- enigma ↔ phagefoundry: 11 keys. [src: berdl_data_atlas]
- kbase ↔ refdata: 11 keys, including gtdb_taxonomy. [src: berdl_data_atlas]
- nmdc ↔ protect: 10 keys. [src: berdl_data_atlas]
- nmdc ↔ refdata: 9 keys. [src: berdl_data_atlas]

Four of these bridges have proposed use cases:

- UC2 (enigma ↔ phagefoundry) asks whether subsurface prophages mobilize metal resistance along the Oak Ridge contamination gradient. [src: berdl_data_atlas]
- UC3 (kbase ↔ refdata) asks where GTDB clades and KBase species pangenomes disagree, and what that implies for gene flow. [src: berdl_data_atlas]
- UC4 (nmdc ↔ protect) asks where clinically relevant pathogens live in the environment and what biogeochemistry tracks them. [src: berdl_data_atlas]
- UC5 (nmdc ↔ refdata) asks what fraction of NMDC biosamples carry well-formed ENVO ontology terms, and where coverage breaks. [src: berdl_data_atlas]

The report presents the five use cases (UC1–UC5) as the next class of analyses. They extend into refdata for structural and GTDB joins, nmdc_arkin for multi-omics and environmental context, PhageFoundry / PROTECT for cross-agency biology, and ENIGMA for subsurface ecology. See [[concepts/untapped-cross-program-synergy-use-cases-for-environmental-and-clinical-microbiology]]. It recommends shared sample and ENVO ontology investment through UC5 as the highest-leverage scoping bet. [src: berdl_data_atlas]

### Caveats and next steps

UC2–UC5 need their own first sample execution before publication. UC1 (use case 1) has been completed. The audit reads READMEs only, so mentions buried in research plans or notebooks may be missed. True per-project tenant breadth is therefore a lower bound. The report's references are citations for the catalogued data systems, not for biological hypotheses being tested. [src: berdl_data_atlas]

The report's proposed next steps:

- Validate UC2–UC5 against the live cluster. Each needs about 15–30 min of SQL probing to confirm value-space overlap and find join-recipe corrections. [src: berdl_data_atlas]
- Run UC3 next, as the lowest-friction validation. It is intra-DOE-BER, and both tenants are well documented. [src: berdl_data_atlas]
- Address NMDC multi-omics underuse. Based on agent memory, the metabolomics (3.1M), proteomics (346K) and lipidomics (1.4M) layers are largely untapped despite being a primary cross-validation source. [src: berdl_data_atlas] UC4 and UC5 both rely on this layer. [src: berdl_data_atlas]

## Structural fitness atlas (UC1) join and validation

The report sample-validated use case UC1, the structural fitness atlas, on the live KBase Data Lakehouse cluster. The originally proposed join recipe needed correction, and SQL probing found a working path. The corrected join gives a cohort of 55,454 genes with both fitness data and an AlphaFold model. The evidence is a sample validation with counts from live queries. The report's remark that the cohort is "ready" for analysis is its own assessment. [src: berdl_data_atlas]

### The join correction

The original recipe proposed `protein_id` as the bridge column. Probing showed that FitnessBrowser uses a composite `(orgId, locusId)` primary key and does not expose `protein_id`. [src: berdl_data_atlas] The corrected path, found by SQL probing, bridges to AlphaFold through the SwissProt best hit, `besthitswissprot.sprotAccession`. The path runs from genefitness to besthitswissprot through (orgId, locusId). It then runs to alphafold_entries through sprotAccession = uniprot_accession. [src: berdl_data_atlas] See [[concepts/join-key-validity-and-identifier-format-mismatches]] for the wider issue of join keys, and [[entities/fitness-browser]] and [[entities/alphafold-protein-structure-database]] for the two sources.

UC1 was originally listed as a `kescience ↔ refdata` bridge with 12 shared keys. It asks whether high-fitness-impact genes have structural signatures detectable in AlphaFold. [src: berdl_data_atlas]

### Live-cluster counts

The table gives the counts from the live-cluster validation.

| Quantity | Value |
|---|---|
| FitnessBrowser gene-fitness measurements | 27,410,721 [src: berdl_data_atlas] |
| Genes with SwissProt best-hit | 79,180 [src: berdl_data_atlas] |
| AlphaFold entries | 241,070,489 [src: berdl_data_atlas] |
| SwissProt-best-hit coverage in AlphaFold | 99.5% (78,753 / 79,180) [src: berdl_data_atlas] |
| Genes with both fitness data and an AlphaFold model | 55,454 (48 organisms, 22,303 distinct AF models) [src: berdl_data_atlas] |

E. coli sample rows confirmed that the join is semantically valid: thrA → AF-P00561-F1, thrB → AF-P00547-F1, thrC → AF-P00934-F1 and talB → AF-Q3Z606-F1. [src: berdl_data_atlas]

### Fitness classes in the joined cohort

The joined cohort includes many essential genes. Genes were tested at an average of 121–187 conditions per gene. [src: berdl_data_atlas]

| Fitness class | Genes |
|---|---|
| Essential (min_fit ≤ −4) | 6,635 [src: berdl_data_atlas] |
| Strong defect | 8,271 [src: berdl_data_atlas] |
| Moderate | 10,950 [src: berdl_data_atlas] |
| Mild | 29,467 [src: berdl_data_atlas] |
| No defect | 131 [src: berdl_data_atlas] |

The report calls the cohort strongly enriched for essentiality signal and ready for downstream structure-function analysis. The probing was done interactively in an on-cluster Spark Connect session. The recipe and numbers were documented in the report and in the `fitnessbrowser_alphafold_join.md` agent memory. [src: berdl_data_atlas]

### Significance and proposed next steps

The report names this structure × phenotype bridge, `kescience ↔ refdata` via AlphaFold, as the biggest single untapped opportunity. It cites 99.5% join coverage, an intra-DOE-BER scope and sample validation. It presents the validated path as the KBase Data Lakehouse realization of the structure-function loop opened by Jumper et al. (2021). It also claims UC1 is the first sample-validated synergy use case with a corrected executable join recipe and live-cluster coverage statistics. [src: berdl_data_atlas] For the wider topic see [[concepts/structure-fitness-integration-of-mutant-fitness-data-with-predicted-protein-structures]].

The report proposes promoting UC1 into its own project, with the validated 55,454-gene cohort as the seed dataset. [src: berdl_data_atlas]

The report names a known gap. `kescience_alphafold.alphafold_entries` does not carry per-residue pLDDT or structural-feature data. The report proposes either ingesting those features or computing them from PDB files as a derived KBase Data Lakehouse collection. [src: berdl_data_atlas]

## Audience guidance for KBase users, PIs and funders

The report builds its atlas for two audiences: KBase users who need to know where to look for what, with join recipes per topic, and PIs or funders who need to see which agencies fund which biology, where coverage exists and where investment unlocks new analyses. [src: berdl_data_atlas] The guidance below is the report's own recommendation set. The report states it as direct recommendations, not as tested results.

### Guidance for KBase users

The report maps each topic to a recommended collection and a join key. [src: berdl_data_atlas] See [[entities/kbase-ke-pangenome]], [[entities/fitness-browser]], [[entities/bacdive]], [[entities/web-of-microbes]], [[entities/enigma]], [[entities/phagefoundry]], [[entities/protect-genome-depot]], [[entities/protein-data-bank]], [[entities/uniref]], [[entities/paperblast]] and [[entities/pubmed]] for the collections. For join pitfalls, see [[concepts/join-key-validity-and-identifier-format-mismatches]].

| Topic | Recommended collection | Join |
|---|---|---|
| Genome and pangenome | kbase_ke_pangenome (293K genomes / 27.7K species / 132.5M gene clusters) [src: berdl_data_atlas] | genome_id and ncbi_taxon_id [src: berdl_data_atlas] |
| Lab phenotype | kescience_fitnessbrowser (gene-level fitness, hundreds of conditions) [src: berdl_data_atlas] | genome_id to ke_pangenome [src: berdl_data_atlas] |
| Curated phenotype | kescience_bacdive (organismal traits), kescience_webofmicrobes (carbon utilization) [src: berdl_data_atlas] | ncbi_taxon_id [src: berdl_data_atlas] |
| Environmental abundance / multi-omics | nmdc_arkin (kraken / gottcha taxonomy profiles, NOM mass spec, ML embeddings) [src: berdl_data_atlas] | ncbi_taxon_id for taxa; sample_id for biogeochemistry [src: berdl_data_atlas] |
| Subsurface field samples | enigma_coral SDT/DDT/sample tables [src: berdl_data_atlas] | genomes through enigma_genome_depot_enigma on genome_id [src: berdl_data_atlas] |
| Phage / mobile genetic elements (MGE) | phagefoundry_* per-host catalogs [src: berdl_data_atlas] | host genomes on ncbi_taxon_id [src: berdl_data_atlas] |
| Pathogens | protect_genomedepot (MIND classification) [src: berdl_data_atlas] | environmental abundance via ncbi_taxon_id [src: berdl_data_atlas] |
| Reference structures | kescience_alphafold (241M models), refdata_pdb (253K experimental) [src: berdl_data_atlas] | fitness via the FitnessBrowser SwissProt best-hit pivot in UC1 (use case) [src: berdl_data_atlas] |
| Reference proteins / families | refdata_uniref{50,90,100}, refdata_uniprot [src: berdl_data_atlas] | protein_id or pfam_id [src: berdl_data_atlas] |
| Literature | kescience_paperblast, kescience_pubmed [src: berdl_data_atlas] | pmid / doi [src: berdl_data_atlas] |

### Guidance for PIs and funders

The report calls DOE-BER the broad backbone: it supplies 63% of the KBase Data Lakehouse tables, covers every topic, and appears in 80% of BERIL projects. It also proposes that NSF (National Science Foundation) Planet Microbe, DOE-FE NETL and DOI USGS (United States Geological Survey) have tiny table counts but unique sample provenance, namely open ocean and produced waters. It therefore proposes them as external validation sets for any DOE-BER-anchored analysis. [src: berdl_data_atlas] See [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform]] and [[entities/planet-microbe]].

### Proposed next step

The report proposes seeding a one-page data-availability summary for the KBase Data Lakehouse from the audience messages in NB04 §3 and the per-entity headline numbers in NB05. The summary could live on the KBase / BERIL UI. [src: berdl_data_atlas]

## Data files, notebooks and scripts

The report provides data files, notebooks and rebuild scripts as the atlas's outputs for tenant-topic mapping, join keys, bridges, realized use and data volume. [src: berdl_data_atlas]

### Data files

The core inventory is `data/table_topic_map.csv`, with 1,740 rows, one per tenant, agency, program, database and table, with topic tags and column names. `data/join_keys.json` holds 29 canonical join keys, and `data/join_key_coverage.csv` gives per-key coverage. `data/cross_tenant_bridges.csv` lists 536 cross-tenant bridges. `data/realized_use.csv` has 66 rows, one per BERIL project, with a cross_tenant flag. `data/untapped_bridges.csv` ranks 20 unrealized bridges that have at least one shared key and no realized projects. `data/data_volume.csv` has 65 rows of per-entity-class depth counts. [src: berdl_data_atlas]

### Notebooks

Notebooks 01 to 05 back the report's findings on the topic map, the linkage atlas, the realized-use audit, the synthesis and use cases, and data volume. Notebook 00 audits the catalog inventory, with 0.9 % of tables unclassified. [src: berdl_data_atlas]

### Scripts

`build_inventory.py` and `data_volume.py` rebuild the canonical CSVs from the live cluster in ~95 s and ~60 s. The report recommends rerunning them at each major ingest milestone. [src: berdl_data_atlas]

## Caveats and Open Work

- Value-space overlap is established only for UC1. The bridge atlas proves schema compatibility only. [src: berdl_data_atlas]
- UC2–UC5 each need a first sample execution before publication. [src: berdl_data_atlas] The report estimates about 15–30 min of SQL probing each. [src: berdl_data_atlas]
- The realized-use audit is README-based, so per-project tenant breadth is a lower bound. [src: berdl_data_atlas]
- Depth counts use COUNT(*) row totals for most tables. [src: berdl_data_atlas] The atlas does no across-tenant deduplication. [src: berdl_data_atlas] refdata and kbase may hold the same UniProt entries under different cluster indices. [src: berdl_data_atlas]
- The evaluation and lambda tenant-to-agency mappings need verification against program documentation. [src: berdl_data_atlas]
- The report notes that kescience_alphafold.alphafold_entries lacks per-residue pLDDT and structural-feature data. [src: berdl_data_atlas]
- Based on agent memory, the report says NMDC metabolomics, proteomics and lipidomics layers are largely untapped. [src: berdl_data_atlas]
- The report recommends rerunning its inventory scripts at each major ingest milestone. [src: berdl_data_atlas]

## Slots Into

- [[concepts/entity-class-depth-and-data-volume-of-a-biological-data-platform]]: row counts for 65 headline tables show depth across many entity classes. [src: berdl_data_atlas]
- [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform]]: DOE-BER is the only agency covering all 15 topics. [src: berdl_data_atlas]
- [[concepts/join-key-validity-and-identifier-format-mismatches]]: schema bridges lack value-space checks, and genome_id has differing meanings. [src: berdl_data_atlas]
- [[concepts/realized-versus-theoretical-cross-collection-data-reuse]]: 536 schema bridges against 77% realized multi-tenant projects, with five bridges unused. [src: berdl_data_atlas]
- [[concepts/structure-fitness-integration-of-mutant-fitness-data-with-predicted-protein-structures]]: the UC1 corrected join yields 55,454 genes. [src: berdl_data_atlas]
- [[concepts/untapped-cross-program-synergy-use-cases-for-environmental-and-clinical-microbiology]]: UC2 and UC4 are proposed on untapped bridges. [src: berdl_data_atlas]
