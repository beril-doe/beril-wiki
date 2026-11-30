---
type: "Concept"
description: "Row counts per entity class (genomes, genes, protein clusters, structures, fitness, samples, community profiles, viruses, biochemistry, literature) and how those counts are defined; stops at what the data show biologically."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/pitfalls.md"]
---
# Entity-class depth and data volume of a biological data platform

This page sets out how many rows the KBase Data Lakehouse holds in each entity class and how those counts are defined. Most figures come from one report, berdl_data_atlas, which counted 65 headline tables on the live cluster. The evidence is a direct count, but it is a single inventory. Counts are row totals, not distinct biological entities, except where noted. [src: berdl_data_atlas] A second source, the pitfalls digest, adds approximate row counts for the large pangenome annotation tables and for Fitness Browser tables. [src: pitfalls] See [[summaries/berdl_data_atlas__REPORT]], [[summaries/pitfalls]] and [[entities/kbase-data-lakehouse]].

## Literature Context

The single candidate paper describes MethArDB, a specialized database of methanogenic archaea, together with its companion toolkit MethArCT [PMID 42742455](https://pubmed.ncbi.nlm.nih.gov/42742455/). The abstract reports 3919 genomes, 87 host-associated plasmids and 42 phages. Genomes carry standardized quality classes (complete, scaffold, draft), protein sequences and metadata on geography, habitats, metabolism and inheritable elements [PMID 42742455](https://pubmed.ncbi.nlm.nih.gov/42742455/). The authors say the field is limited by scarce strain resources, fragmented genomic data, inconsistent genome quality and large uncultured lineages. The abstract gives no evaluation results, so the benefits of the platform's cultivation predictions are not quantified here. Only the abstract was available, not the full text.

The hub page asks a different question. It is an inventory of row counts per entity class on the KBase Data Lakehouse, and it says explicitly that the counts show volume only, not biological meaning. It reports 293,059 KBase ke_pangenome genomes, 27,690 GTDB species clades and 1,011,650,903 pangenome gene rows. It also notes that a row total is not always a count of distinct biological objects. The two sources are therefore not directly comparable. One is a small, single-taxon curated database. The other is a cross-domain platform inventory.

The one point of contact is that both describe genome collections as counts of defined entities. MethArDB's 3919 genomes are about two orders of magnitude fewer than the hub's 293,059 pangenome genomes, but the hub does not cover methanogens specifically. The corpus does not examine genome quality classes, metadata standardization or cultivation prediction. The paper's quality tiers therefore neither support nor contradict the corpus. The corpus's findings are neither in tension with this paper nor an extension of it. The paper is only loosely related context: a taxon-focused resource of the kind that a depth inventory could be compared against. Linking such domain-specific genome sets to the platform's pangenome counts would be a possible future direction, but no such analysis is reported here.

## How the counts are defined

The report calls this the first per-entity-class depth inventory. It ran COUNT(*) or COUNT(DISTINCT) over 65 headline tables. Most tables use COUNT(*) row totals. Only the canonical KBase genome count uses COUNT(DISTINCT genome_id). A pangenome "gene" row is one (genome, gene) pair. So 1.01B genes is about 293K genomes × ~3.4K genes per genome. The report describes the platform as both broad (17 tenants spanning 10 funding programs and 17 biological topics) and deep. [src: berdl_data_atlas]

## Genomes, genes and clusters

The largest single entity table is kbase_ke_pangenome.gene, with 1,011,650,903 rows. [src: berdl_data_atlas] See [[entities/kbase-ke-pangenome]].

- KBase pangenome genomes: 293,059. [src: berdl_data_atlas]
- GTDB species clades / pangenomes: 27,690. [src: berdl_data_atlas]
- Gene clusters: 132.5M. [src: berdl_data_atlas]
- Pangenome genes: 1,011,650,903. [src: berdl_data_atlas]
- The report also states these as ~1.01 B genes across 293K genomes and 27.7K species pangenomes. [src: berdl_data_atlas]
- Other genome collections: 1,158,553 SPIRE MAGs (metagenome assembled genomes) and 52,515 JGI GEM-MAGs in refdata. [src: berdl_data_atlas] See [[entities/reference-mag-and-viral-collections]].
- Smaller sets: 3,110 ENIGMA depot genomes (6,705 ENIGMA SDT genomes), 4,923 PROTECT MIND genomes, and ~1,950 PhageFoundry host genomes across 5 host species. [src: berdl_data_atlas]

### Pangenome annotation tables

The pitfalls digest gives approximate row counts for the pangenome tables that sit beside the gene table. It says `gene` and `gene_genecluster_junction` are about 1B rows each. [src: pitfalls] Other tables are:

- genome_ani: ~421M rows. [src: pitfalls]
- eggnog_mapper_annotations: ~93M rows. [src: pitfalls]
- interproscan_domains: ~833M rows. [src: pitfalls]
- bakta_db_xrefs: ~572M rows. [src: pitfalls]
- gapmind_pathways: ~305M rows. [src: pitfalls]

The digest's advice is never to full-scan these tables and to pre-filter by `gtdb_species_clade_id` (or `genome_id`) before joining. [src: pitfalls]

### Deduplicated proteins in kbase_genomes

The kbase_genomes protein table is deduplicated. It holds 253M unique sequences for ~1B features, so many features share one protein_id. [src: pitfalls] See [[entities/kbase-genomes]].

## Proteins and structures

The platform lists 215,130,942 UniProt proteins. Its UniRef clusters (2026-01) number 475,217,233 UniRef100, 188,848,220 UniRef90 and 60,315,044 UniRef50. The report also gives these as 475M, 189M and 60M. [src: berdl_data_atlas] See [[entities/uniref]] and [[concepts/sequence-clustering-resolution-and-protein-family-definition]].

Structures: 241,070,489 AlphaFold predicted structures and ~253K PDB experimental structures. The report also rounds AlphaFold to 241M. [src: berdl_data_atlas] See [[entities/alphafold-protein-structure-database]] and [[entities/protein-data-bank]].

## Phenotype and fitness

FitnessBrowser holds 27,410,721 per-gene fitness measurements across 7,552 experiments and 228,709 genes. The report also gives this as 27.4M. [src: berdl_data_atlas] The pitfalls digest gives the genefitness table as ~27M rows and cofit as ~13.6M rows. It recommends filtering by orgId, and ideally locusId, before scanning. [src: pitfalls] See [[entities/fitness-browser]].

Growth and phenotype layers:

- BacDive strain phenotype profiles: 97,334. [src: berdl_data_atlas] See [[entities/bacdive]].
- Carbon-source phenotype measurements: 57,302. [src: berdl_data_atlas]
- Web of Microbes growth observations: 10,744 across 37 organisms. [src: berdl_data_atlas] See [[entities/web-of-microbes]].

## Samples and community profiles

MicrobeAtlas holds 463,972 16S samples, 98,919 OTUs (operational taxonomic units) and 260,831,135 OTU-count rows. The report also gives 261M OTU-count rows. [src: berdl_data_atlas] See [[entities/microbeatlas]].

Other sample inventories:

- USGS (United States Geological Survey) produced-water samples: 114,943. [src: berdl_data_atlas]
- NMDC biosamples: 16,640. [src: berdl_data_atlas]
- NETL produced-water DNA samples: 5,438. [src: berdl_data_atlas]
- ENIGMA SDT samples: 4,346. [src: berdl_data_atlas]
- ENIGMA DDT measurement 'bricks': 579. [src: berdl_data_atlas]
- Planet Microbe samples: 2,371. [src: berdl_data_atlas]
- ENIGMA SDT ASVs (amplicon sequence variants): 218,510. [src: berdl_data_atlas]
- AlphaEarth environment embeddings indexed to KBase genomes: 83,287. [src: berdl_data_atlas]

See [[entities/enigma]], [[entities/planet-microbe]] and [[entities/alphaearth-environmental-embeddings]].

Community multi-omics:

- NMDC GOLD metatranscriptomic abundance rows: 75,119,498. [src: berdl_data_atlas] The report also gives 75M. [src: berdl_data_atlas]
- Kraken taxonomic profile rows: 29,023,980. [src: berdl_data_atlas]
- Gottcha taxonomic profile rows: 482,669. [src: berdl_data_atlas]
- NOM mass spec assignments: 9,928,244. [src: berdl_data_atlas]

See [[entities/nmdc-integrated-collections]].

## Viruses

The refdata collection holds 24,435,662 MetaVR and 15,677,623 IMG/VR viral sequence records. PhageFoundry holds 933,103 strain-modelling gene records. [src: berdl_data_atlas] See [[entities/phagefoundry]].

## Biochemistry, ontology and literature

- ModelSEED reactions: 56,012. [src: berdl_data_atlas]
- ModelSEED compounds: 45,708. [src: berdl_data_atlas]
- Rhea reactions: 17,783. [src: berdl_data_atlas]
- GO (Gene Ontology) terms in NMDC integrated: 48,196. [src: berdl_data_atlas]
- EC (Enzyme Commission) terms in NMDC integrated: 8,813. [src: berdl_data_atlas]
- PaperBLAST curated genes: 255,096. [src: berdl_data_atlas]
- PubMed article records: 39,994,988. [src: berdl_data_atlas] The report also gives 40M. [src: berdl_data_atlas]

See [[entities/modelseed-biochemistry]], [[entities/paperblast]] and [[entities/pubmed]]. The report states that the reference layers for biochemistry, mass spec, growth phenotype, viral genomes and environmental embeddings are all queryable from one Spark cluster. [src: berdl_data_atlas]

## Link to literature coverage

A separate report, paperblast_explorer, combined sequence clustering with literature coverage. It found 5,218 multi-member protein families at 50% identity with zero literature coverage. That report cautions that the 50% identity cutoff for "protein family" is conventional but arbitrary, and not a universal biological boundary. [src: paperblast_explorer] See [[concepts/unstudied-protein-families-and-the-literature-defined-dark-proteome]] and [[summaries/paperblast_explorer__REPORT]].

## Open Directions

- Rerun the inventory with COUNT(DISTINCT) on key columns (genes, samples) to separate row totals from distinct entities. This closes the gap left by the COUNT(*) caveat.
- Count the pangenome annotation tables (genome_ani, interproscan_domains, bakta_db_xrefs) in the same inventory, since the approximate digest figures are not from a stated count.
- Count distinct protein_id values against feature rows in kbase_genomes to measure how much sequence sharing the deduplicated protein table hides.
- Compare per-class depth with per-class use in analyses (see [[concepts/audit-blind-spots-in-inventories-of-data-and-its-use]]) to find deep but little-used classes.
- Repeat the counts at a later date to track growth, since UniRef counts are stamped 2026-01.
- Extend the 65-table list to tables not yet counted, so the inventory covers every tenant.
