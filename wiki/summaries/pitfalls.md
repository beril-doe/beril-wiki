---
type: "Summary"
description: "Summary of the project KBase Data Lakehouse: Common Pitfalls & Gotchas."
doc_type: "short"
full_text: "sources/pitfalls.md"
---
# KBase Data Lakehouse: Common Pitfalls & Gotchas

This page summarises the KBase Data Lakehouse: Common Pitfalls & Gotchas report. The report is a quick reference for avoiding common issues when querying KBase Data Lakehouse databases. [src: pitfalls]

## Key Findings

### Several pitfalls return wrong results without an error

Some entries describe failures that raise no error, so a result can look clean and still be wrong. The examples below come from different projects.
- A bare-genus abundance filter returns rows and non-null values while abundances are ~0 and whole genera appear absent. [src: pitfalls]
- A lost Spark Connect temporary view makes later joins return 0 rows with no error. [src: pitfalls]
- A pandas index lookup treats a gene as absent when locusId types differ. In metal_specificity this dropped DvH (495 metal-important genes) and Btheta (276 genes) with no warning. [src: pitfalls]
- A bitwise NOT on an object-dtype column gave an orphan essential gene count of 41,059 instead of 7,084. [src: pitfalls]
- Searching GapMind for a score_category 'present' that does not exist counted exactly 80 pathways for every species with 0% present. [src: pitfalls]

### Identifier, type and schema mismatches break joins

A second line of argument is that identifiers, column types and names differ between tables in ways that cause empty or wrong joins. See [[concepts/join-key-validity-and-identifier-format-mismatches]].
- Joining on the truncated gtdb_taxonomy_id returns zero rows. [src: pitfalls]
- phylogenetic_tree_distance_pairs uses bare NCBI accessions where other pangenome tables use GTDB-prefixed IDs, so an unnormalised join gives zero matches. [src: pitfalls]
- The gtdb_metadata taxid column holds "t"/"f" strings, so a Fitness Browser join by NCBI taxonomy ID returned zero matches. [src: pitfalls]
- nmdc_arkin classifier and metabolomics tables key on file_id, and those namespaces do not overlap. [src: pitfalls]
- BacDive sequence_info.bacdive_id is INT while isolation.bacdive_id is STRING, so a direct join returns zero rows. [src: pitfalls]
- Numeric columns are stored as strings, which affects all kescience_fitnessbrowser columns. [src: pitfalls]
- Pangenome flags are integers, not booleans. [src: pitfalls]

Cross-database name matching has the same problem. Short ENIGMA strain names can match unrelated NCBI organisms. MetaPhlAn3 cohort tables can split one species into non-overlapping rows. In the CrohnsPhage mart, CMD_IBD uses modern taxon names and CMD_HEALTHY uses legacy ones. The committed crosswalk leaves legacy Bacteroides_X rows orphaned because their ncbi_taxid is NaN (not a number). [src: pitfalls]

### Study design can invalidate results

The ibd_phage_targeting project reports design pitfalls in its Crohn's disease analysis. See [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].
- No curatedMetagenomicData sub-study contains both Crohn's disease (CD) and healthy-control (HC) samples, so a pooled mixed-effects model is structurally unidentifiable. [src: pitfalls]
- Clustering on taxa and then testing the same taxa within clusters inflates effects for cluster-defining taxa. [src: pitfalls]
- In the held-out-species check, E1 Jaccard was 0.230 and E3 was 0.064. [src: pitfalls] The report's heuristic treats a value below 0.3 as leakage dominating. [src: pitfalls]
- Gating on an independent within-substudy CD-vs-control stream shrank Tier-A from 33 to 3 candidates. [src: pitfalls]

Other projects report analysis-design problems with proposed fixes:
- Copying strict features into relaxed mode invalidates sensitivity analysis. [src: pitfalls]
- Keyword-based gene categorization is fragile and should be validated with co-fitness. [src: pitfalls]
- In the PROTECT Gold tables, `fact_pairwise_interaction` and `fact_carbon_utilization` hold identical values. [src: pitfalls]

### Scale, Spark and platform limits

The report lists specific large-table constraints. The gene and gene_genecluster_junction tables have ~1B rows each and should be prefiltered. In one project, collecting a Spark Connect result hit spark.driver.maxResultSize = 1024 MB. In another, a merged DataFrame of about 9 GB exhausted a 16 GB driver. A defensive autoBroadcastJoinThreshold = -1 setting hung one job for 17+ minutes. In the cofitness_coinheritance presence-matrix profiling, a two-stage filter gave no improvement (~310s). In gene_function_ecological_agora NB26e, a separate operation done as a vectorized merge on contig_id followed by a boolean filter finished in ~10 seconds. An algebraic replacement of an explode ran in 142s instead of exhausting memory. [src: pitfalls] See [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

Platform changes also break queries:
- Queries copied from older projects fail against the migrated catalog because they use underscore namespaces. [src: pitfalls]
- Tenant names differ from database prefixes. [src: pitfalls]
- The REST API /count endpoint is unreliable. [src: pitfalls]
- Separately, the REST API rejects queries containing a double hyphen. [src: pitfalls]
- JupyterHub kernels idle-time out after ~17–25 minutes and kill long cells. [src: pitfalls]
- nbconvert --inplace can leave zero cell outputs. [src: pitfalls]
- Killing Java processes takes down Spark Connect. [src: pitfalls]

### Coverage gaps and reproducibility hygiene

Several resources are only partly populated. AlphaEarth embeddings cover 83,227 of 293,059 genomes, or 28.4%. ncbi_lat_lon is most commonly NULL. Parsing ncbi_env gave 52.7% Unknown labels (94,957/180,025 genomes). The NMDC per-gene KO coverage gap is 43% and is strongly correlated with habitat and genus. The kbase_uniref tables are partial or sample datasets. The Planet Microbe project and library tables are empty. [src: pitfalls]

Workflow hygiene is the last theme. Interactive REPL analyses can leave committed figures without producing code. Concurrent agent sessions in one clone can redirect each other's commits. One observed case landed an ibd_phage_targeting commit on the plant-microbiome branch. [src: pitfalls] See [[concepts/notebook-provenance-and-session-isolation-in-agent-assisted-analysis]].

## Cohort confounding and feature leakage in IBD differential abundance

The ibd_phage_targeting project reports two pitfalls in Crohn's disease (CD) differential abundance. One is pooled curatedMetagenomicData cohorts whose sub-studies are disjoint between cases and controls. The other is feature leakage when taxa are clustered and then tested within the clusters. The sub-study problem is a structural property of the design. For the leakage, the held-out-species Jaccard values fell below the report's threshold for leakage dominating. The report then gated the candidate list with an independent evidence stream, which shrank it from 33 to 3. [src: pitfalls] See also [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

### Disjoint sub-studies make the pooled mixed model unidentifiable

curatedMetagenomicData bundles samples from ~50+ published studies into CMD_HEALTHY and CMD_IBD buckets. Every CMD_HEALTHY sample comes from a healthy-cohort study, such as LifeLinesDeep_2016, AsnicarF_2021, YachidaS_2019 and HansenLBS_2018. Every CMD_IBD CD sample comes from an IBD-cohort study: HallAB_2017, VilaAV_2018, LiJ_2014, IjazUZ_2017 or NielsenHB_2014. No sub-study contains both CD and healthy-control (HC) samples. [src: pitfalls]

A pooled log_abundance ~ diagnosis + (1 | substudy) mixed-effects model on the CD-vs-HC contrast is therefore structurally unidentifiable. The sub-study random effect perfectly predicts diagnosis, so the model either fails silently to converge or absorbs all of the CD effect into the random intercept. On this design, statsmodels.mixedlm with lbfgs returns without error but gives no usable fixed-effect estimate. [src: pitfalls]

The CrohnsPhage integrated mart shows the same pattern. [[entities/crohnsphage-data-mart]] is scoped here to ecotype-assigned samples, 8,489 in total. Within that scope, 45 sub-studies have ≥ 10 HC samples and 5 sub-studies have ≥ 10 CD samples. No sub-study has both ≥ 10 HC and ≥ 10 CD. The report cites Vujkovic-Cvijin 2020 on this kind of structural confounding as the reason to adjust. It says a standard random-effects model cannot make that adjustment on the pooled-cohort contrast. [src: pitfalls]

### What to do instead

Four IBD sub-studies have both CD and nonIBD samples with ≥ 10 each: HallAB_2017, LiJ_2014, IjazUZ_2017 and NielsenHB_2014. In aggregate they hold 242 CD and 369 nonIBD samples. The report recommends a within-study CLR-Δ or regression in each sub-study, followed by inverse-variance weighted meta-analysis. It calls this the clean CD-effect estimate. It also uses this meta-analysis as the benchmark for sanity-checking any pooled effect. [src: pitfalls]

If a pooled CD-vs-HC effect must be reported, the report says not to rely on sub-study random effects to adjust it. The effect should be quoted as-is, with an explicit caveat that study, cohort, sequencing center and sample prep are all collinear with diagnosis. [src: pitfalls]

Sub-study labels have to be recovered from the metadata. For IBD samples, a participant_id such as CMD:HallAB_2017:SKST006 encodes the sub-study in its middle colon-separated token. For HC samples, the sub-study sits under the "study" key of the dim_samples.external_ids JSON blob, for example AsnicarF_2021. Together these two routes cover ≈ 80 % of curatedMetagenomicData samples. A short-prefix regex on sample IDs covers < 20 % and produces mostly noise categories. [src: pitfalls]

The report says the confounding generalizes to any pooled public-dataset analysis, such as SRA study inventories or Qiita studies, where case and control cohorts were collected by different groups. [src: pitfalls]

### Feature leakage in cluster-stratified differential abundance

Clustering samples on taxon abundances and then testing those same abundances within clusters causes selection-on-outcome confounding. Cluster membership is a function of the taxa being tested. Within-cluster effect sizes are mechanically inflated for cluster-defining taxa, and the within-cluster top-N list is substantially the cluster definition itself. [src: pitfalls]

In NB04 of ibd_phage_targeting, K=4 LDA ecotypes were trained on MetaPhlAn3 species abundances. Within-ecotype CD-vs-HC CLR-Mann-Whitney tests then ran on the same species matrix. NB04 reported a 33-species within-ecotype Tier-A list with effect sizes +0.5 to +3.0 CLR-Δ. [src: pitfalls]

Two sensitivity checks in NB04b probed the leakage:
- **Held-out-species split.** The check used 5 random 50/50 species splits. It refit LDA on half A, tested half B, and compared the refit top-30 with the original top-30 ∩ half-B by Jaccard index. [src: pitfalls] The heuristic treats Jaccard > 0.5 as leakage bounded and < 0.3 as leakage dominating. [src: pitfalls] The observed values were E1 = 0.230 [src: pitfalls] and E3 = 0.064. [src: pitfalls] Both fall below 0.3, so by this heuristic leakage dominates rather than being bounded. [src: pitfalls]
- **Leave-one-species-out refit.** For each battery species, ecotypes were refit on all other species, labels re-derived, and the held-out species retested. [src: pitfalls]

The leave-one-out refit overturned an earlier result. NB04 had called *C. scindens* nonsignificant within both ecotypes, which was the basis for its "paradox RESOLVED" claim. The report replaced that call with the leave-one-species-out result. Under leave-one-species-out refitting, *C. scindens* was CD-increased in E1 (CI +0.68, +0.87) and in E3 (CI +1.13, +1.71). The report attributes the earlier nonsignificant call to a self-selection effect. [src: pitfalls]

A cross-check with an independent-design, confound-free within-IBD-substudy CD-vs-nonIBD analysis found that most NB04 Tier-A E1 candidates had negative within-study effects. The report reads them as ecotype markers, not CD drivers. [src: pitfalls]

### Fixes

NB04c gated the within-ecotype Tier-A list with the independent within-substudy CD-vs-nonIBD evidence stream. Requiring both within-ecotype differential abundance and an independent CD-vs-control contrast shrank Tier-A from 33 to 3 candidates. [src: pitfalls]

The report recommends leave-one-feature-out refitting for any feature whose within-cluster call would drive a decision. It also proposes defining clusters on a functional matrix (KEGG pathways, MetaCyc or EC numbers) before testing taxonomic differential abundance. That would make leakage structurally impossible rather than empirically bounded. Rebuilding Pillar 1 on a functional feature matrix was flagged as future work and not performed. [src: pitfalls]

The report extends the warning to microbiome enterotypes and to single-cell type-stratified differential expression. In both, cluster labels are a function of the features then tested. [src: pitfalls]

## Taxon and strain name matching across cohorts and databases

Short ENIGMA strain names can match unrelated organisms through `ncbi_strain_identifiers`. Separately, MetaPhlAn3-derived cohort tables can split one species into non-overlapping rows. [src: pitfalls] See also [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]] and [[concepts/linking-isolate-and-strain-records-to-reference-genome-databases]].

### Short strain names collide across databases

ENIGMA field isolates often have short names (MT20, MT42, GW460-LB6, FW507-14TSA) that are not globally unique. Matching them to `kbase.ke_pangenome.gtdb_metadata.ncbi_strain_identifiers` can hit completely unrelated NCBI organisms. [src: pitfalls]

The example is MT20. In ENIGMA it is *Rhodanobacter glycinis* (Xanthomonadales, groundwater). In GTDB it is *Streptococcus pneumoniae* (Lactobacillales, clinical). The report describes the GTDB match as 8,434 genomes, 1,751 clinical. This contaminated genus-environment profiles with spurious clinical data. In genotype_to_phenotype_enigma, 12 of 32 pangenome linkages via `ncbi_strain_identifiers` were incorrect genus matches. [src: pitfalls]

The recommended fix is to cross-check the genus from the source database (for example `enigma.genome_depot_enigma.browser_taxon`) against the genus of the GTDB match, and to reject linkages where the genera disagree. Where possible, match on assembly accession (GCF_*) instead, because it is unambiguous. [src: pitfalls]

### Cross-cohort taxon names need a synonymy layer

Pivoting cross-cohort microbiome data on `taxon_name_original`, or on any string key, can silently split one species into two non-overlapping rows. This happens when cohorts use different MetaPhlAn3 database vintages or cMD (curatedMetagenomicData) processing stages. [src: pitfalls] The evidence comes from the CrohnsPhage mart ([[entities/crohnsphage-data-mart]]).

#### Sources of divergence

- Format: a short name (`Faecalibacterium prausnitzii`) appears in one export and a full lineage string ending in `s__Faecalibacterium_prausnitzii` in another, within the same database. [src: pitfalls]
- GTDB r214+ genus renames: CMD_HEALTHY `Bacteroides vulgatus` and CMD_IBD `Phocaeicola vulgatus` share one NCBI taxid but are treated as separate species. [src: pitfalls]
- The report also lists *B. dorei / coprocola / plebeius / salanitronis / sartorii / massiliensis / coprophilus*, all now *Phocaeicola*. [src: pitfalls]
- Other reclassification splits: *Eubacterium rectale* → *Agathobacter rectalis* [src: pitfalls]; *E. eligens* → *Lachnospira eligens* [src: pitfalls]; *E. hallii* → *Anaerobutyricum hallii* [src: pitfalls]; *Ruminococcus gnavus* → *Mediterraneibacter gnavus*. [src: pitfalls]
- *Clostridium bolteae / clostridioforme / symbiosum / innocuum / asparagiforme / hathewayi / citroniae / aldenense* → *Enterocloster* / *Hungatella* / *Erysipelatoclostridium*. [src: pitfalls]
- *Lactobacillus mucosae / ruminis* → *Limosilactobacillus / Ligilactobacillus*. [src: pitfalls]

#### Consequence

In the CrohnsPhage mart, CMD_IBD uses modern names and CMD_HEALTHY uses legacy names. A naive pivot therefore gives log₂FC ≈ 28 (≈ 2.68 × 10⁸ fold) for every renamed species, because one cohort's mean abundance collapses to pseudocount. [src: pitfalls]

#### Limits of the existing crosswalk and fixes

The committed `ref_taxonomy_crosswalk` does not fully resolve this. Legacy `Bacteroides_X` rows have `ncbi_taxid` = NaN, so joining through taxid leaves them orphaned. The crosswalk also lists *B. vulgatus* and *P. vulgatus* as two rows with different `canonical_name` values. [src: pitfalls]

The report proposes three levels of fix:

- Format normalization parses the `s__Genus_species` component from full lineage strings and strips brackets from short names, giving a canonical "Genus species". [src: pitfalls]
- A hand-curated synonym map is enough for a targeted species battery. NB00 in `projects/ibd_phage_targeting/` ships a 23-entry `SYNONYM_MAP` covering the major renames above. [src: pitfalls]
- Systematic reconciliation is the third level, and neither of the first two replaces it. The report calls for an NCBI-taxid-backboned synonymy layer with GTDB-version-aware rename tables. It is mandatory before any cross-cohort aggregation over the full taxonomy, not just a curated battery, and it is an NB01 dependency in `ibd_phage_targeting`. [src: pitfalls]

The problem applies to any project using `fact_taxon_abundance` or another MetaPhlAn3-derived table across cohorts processed at different times (different mpa database versions or cMD releases). It also applies to merging MetaPhlAn outputs with GTDB-r214+ downstream analyses. [src: pitfalls]

## Pangenome identifiers, schema and join keys

The pitfalls report documents several identifier and schema problems in the KBase Data Lakehouse pangenome collection. Some caused zero-row joins: a truncated taxonomy key, a prefix mismatch and a boolean-valued taxid column. It also lists column-name conventions and warns against full scans of very large tables. The REST API rejects queries containing a double hyphen. [src: pitfalls] Some warnings come from named projects, and others are listed under the kbase_ke_pangenome heading. See also [[concepts/join-key-validity-and-identifier-format-mismatches]] and [[entities/kbase-ke-pangenome]].

### Identifier formats

Three identifier types have fixed formats. genome_id uses RS_GCF_XXXXXXXXX.X or GB_GCA_XXXXXXXXX.X, for example RS_GCF_000005845.2. Matching must be by exact equality. gtdb_species_clade_id uses s__Genus_species--{representative_genome_id}, for example s__Escherichia_coli--RS_GCF_000005845.2. gene_cluster_id uses {contig}_{number} or {prefix}_mmseqsCluster_{number}, for example NZ_CP095497.1_1766. [src: pitfalls]

Gene cluster IDs are meaningful only within one species and cannot be compared across species. To compare gene content across species, the report recommends COG categories, KEGG orthologs in the KEGG_ko column, or PFAM domains. [src: pitfalls]

### Taxonomy joins

Join on genome_id, not on gtdb_taxonomy_id. genome.gtdb_taxonomy_id is truncated at genus level. gtdb_taxonomy_r214v1.gtdb_taxonomy_id includes the species. The prophage_ecology report found that joining on gtdb_taxonomy_id returns zero rows. [src: pitfalls]

A related failure occurred in metabolic_capability_dependency. Joining Fitness Browser organism records to gtdb_metadata through NCBI taxonomy IDs returned zero matches. The ncbi_taxid (or equivalent) column holds the string tokens "t" and "f" instead of numeric IDs. The fallback matched organisms directly by orgId, with no clade-level link. [src: pitfalls]

A prefix mismatch causes a third zero-match join. In cofitness_coinheritance, phylogenetic_tree_distance_pairs uses bare NCBI accessions such as GCF_000005845.2. The genome, gene and gene_genecluster_junction tables use GTDB-prefixed IDs such as RS_GCF_000005845.2. Joining them produced zero matches because no IDs overlapped. The fix is to strip the GB_ or RS_ prefix, the first 3 characters. After stripping, overlap was 100% for all tested species, including 399/399 for Koxy and 287/287 for Btheta. [src: pitfalls]

### The double hyphen in species clade IDs

Species clade IDs contain "--". [src: pitfalls] Its effect depends on how the query is sent.

- In direct Spark SQL, it is not a problem when the ID is inside a quoted string literal. [src: pitfalls]
- The REST API rejects any query containing "--" regardless of quoting. It treats the characters as a SQL comment and returns a 400 error. [src: pitfalls] The snipe_defense_system report worked around this by querying all rows unfiltered and filtering locally with pandas. [src: pitfalls]
- The kbase_ke_pangenome section gives a different warning. It says "--" is parsed as a SQL line comment inside IN clauses, and it recommends LIKE patterns such as 's__Genus_species%' instead of equality or IN. [src: pitfalls] This differs from the Spark finding above [src: pitfalls], and the two statements are given here as the digest states them.

### Column and key names by table

Column names differ between tables.

- genome_ani uses genome1_id, genome2_id and ANI, not genome_id_1, genome_id_2 and ani. Capitalization matters. [src: pitfalls] The table stores only within-species comparisons, not cross-species ANI. [src: pitfalls]
- gene_cluster has gtdb_species_clade_id, not clade_name. [src: pitfalls] gapmind_pathways has clade_name. [src: pitfalls] gene has only gene_id and genome_id, with no species or clade column. [src: pitfalls]
- eggnog_mapper_annotations uses query_name, which joins to gene_cluster.gene_cluster_id and not to gene.gene_id. [src: pitfalls]
- bakta_annotations joins directly to gene_cluster on gene_cluster_id. [src: pitfalls] Bakta and InterProScan tables are annotated at cluster-representative level, not per gene. [src: pitfalls]
- gene_genecluster_junction links to gene through gene_id for gene-to-genome mapping. [src: pitfalls]

### Orphans and row-level traps

Twelve pangenome records reference species clades that are absent from gtdb_species_clade. Examples are s__Portiera_aleyrodidarum--RS_GCF_000300075.1, s__Profftella_armatura--RS_GCF_000441555.1 and s__Nanosynbacter_sp022828325--RS_GCF_022828325.1. They are mostly symbionts and single-genome species. They are valid pangenomes that were filtered from the species metadata, so the report recommends a LEFT JOIN to keep them. An anti-join may also be needed. [src: pitfalls]

gene_genecluster_junction has 141 orphan genes relative to gene, and an INNER JOIN silently drops them. ncbi_env is in entity-attribute-value format. Pivot it or filter by harmonized_name, and do not assume one row per sample. [src: pitfalls]

### Table scale

The gene and gene_genecluster_junction tables have about 1B rows each. Other approximate sizes are listed below. The report says never to full-scan these tables and to pre-filter by gtdb_species_clade_id or genome_id before joining. [src: pitfalls] See also [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

| Table | Approximate rows |
|---|---|
| genome_ani | ~421M [src: pitfalls] |
| eggnog_mapper_annotations | ~93M [src: pitfalls] |
| interproscan_domains | ~833M [src: pitfalls] |
| bakta_db_xrefs | ~572M [src: pitfalls] |
| gapmind_pathways | ~305M [src: pitfalls] |

### Missing and newly available tables

As of 2026-02-11, phylogenetic_tree (species trees from core genes) and phylogenetic_tree_distance_pairs (pairwise phylogenetic distances) were available. Three tables mentioned elsewhere were not found: pangenome_build_protocol (build parameters), genomad_mobile_elements (plasmid/virus annotations) and IMG_env (IMG environment metadata). A protocol_id column exists, but it is a dangling reference. These tables do not exist in the KBase Data Lakehouse, although other tables and project docs refer to them. [src: pitfalls] See also [[concepts/annotation-and-environmental-metadata-table-gaps-in-the-data-lakehouse]].

## Annotation tables: Pfam, eggNOG, GapMind and gene-cluster flags

Annotation-table pitfalls in the report include a binary GapMind score, a PFAMs column that holds names, and gene-cluster flags stored as integers. [src: pitfalls] The sections below describe each pitfall and give the fix wherever the report states one. See [[concepts/join-key-validity-and-identifier-format-mismatches]] for identifier mismatches in general terms.

### GapMind tables

#### Score values and categories
GapMind (see [[entities/gapmind]]) scores are less continuous than they look. With sequence_scope = 'core', score_simplified holds only 0.0 (pathway incomplete) or 1.0 (pathway complete). The table is genome-level, with one row per genome-pathway pair. The report says to aggregate to species level with MAX(score_simplified) GROUP BY clade_name, pathway before joining to species data. [src: pitfalls]

The pangenome_pathway_geography project describes the table differently: GapMind has exactly 80 pathways, and each genome-pathway pair has multiple rows, one per step or component. The report's fix is to take the best score for each genome-pathway pair before aggregating to species level. The two row descriptions [src: pitfalls] come from different projects, and I give each as stated.

The score categories are complete, likely_complete, steps_missing_low, steps_missing_medium and not_present. There is no binary "present" flag. The first analysis in that project searched for score_category = 'present', which does not exist. It counted exactly 80 pathways for every species, with 0% present. [src: pitfalls]

#### Broad comparisons
In plant_microbiome_ecotypes, gapmind_pathways with sequence_scope = 'core' gave 0% completeness across all compartments in broad taxonomic comparisons. The report says the core-level threshold is too stringent for genus-level or cross-species comparisons, where pathway genes may not be universally present. It recommends genus-level max-aggregation instead. [src: pitfalls] See [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]] for wider limits.

#### Identifier and category formats
Three format mismatches each produced empty joins or filters:

- **clade_name.** gapmind_pathways.clade_name stores the full gtdb_species_clade_id, including the representative genome accession suffix. An example is s__Rhizobium_phaseoli--RS_GCF_001234567.1. It does not store the short GTDB_species name. [src: pitfalls] In nmdc_community_metabolic_ecology, a join to a temporary view built from gtdb_species_clade.GTDB_species returned 0 rows. [src: pitfalls] The taxon_bridge.tsv from NB02 already holds gtdb_species_clade_id values. These can filter gapmind_pathways directly. [src: pitfalls]
- **metabolic_category.** Filtering on metabolic_category == 'amino_acid' returns 0 rows. [src: pitfalls] The stored values are 'aa' for amino acid pathways and 'carbon' for carbon source pathways. [src: pitfalls]
- **genome_id.** gapmind_pathways stores genome IDs without the GTDB RS_ or GB_ prefix, for example GCF_001307155.1. The pangenome genome table uses the prefixed form, for example RS_GCF_001307155.1. [src: pitfalls] A direct equality match returns zero rows. [src: pitfalls] The report says to strip the prefix before matching, or to use a fallback chain. [src: pitfalls] Its code tries the original ID first. It then removes RS_ and GB_. Last, it searches for the accession as a substring. [src: pitfalls]

### eggNOG PFAMs and Pfam accessions

#### Names, not accessions
The eggnog_mapper_annotations.PFAMs column stores Pfam domain names such as DUF4041 and GIY-YIG. It does not store accession IDs such as PF13250 and PF01541. In snipe_defense_system, a search for PF13250 returned 0 rows. A search for DUF4041 returned 2,962. The column holds comma-separated lists of names, so the report says to use LIKE with % wildcards, not exact equality. Its checklist says to search this column by domain name, not accession. [src: pitfalls]

#### Row counts after joining gene_cluster
In snipe_defense_system, 2,962 DUF4041 annotations became 4,572 rows after a join to gene_cluster. Gene clusters are species-specific, so one eggNOG query_name can map to clusters in several species pangenomes. The post-join count is the number of species-level gene clusters. The eggNOG count is the number of unique annotation records. Both are valid, and the report says to document which one you report. [src: pitfalls]

#### Looking up accessions
Pfam names can map to the wrong accessions when looked up by name alone. PF13250 and PF13291 are numerically close but unrelated. PF01541 (canonical GIY-YIG) and PF13455 (Mug113) are in the same clan but are distinct families. Symptoms include zero co-occurrence hits for domains that should co-occur, such as DUF4041 plus GIY-YIG in SNIPE proteins. Unexpected functional annotations are another symptom. The fix is to verify accessions against a known protein in InterPro or UniProt. The checklist repeats this: do not assume accessions from names. [src: pitfalls]

For SNIPE, DUF4041 is PF13250 (IPR025280), not PF13291 (ACT_4). The SNIPE nuclease is PF13455 (Mug113, GIY-YIG clan CL0418), not PF01541. [src: pitfalls] See also [[concepts/reference-database-table-choice-and-pfam-versioning-in-lakehouse-queries]].

#### Unresolved: bakta_pfam_domains
In plant_microbiome_ecotypes, querying bakta_pfam_domains with Pfam IDs such as 'PF00771' returned 0 hits across all 11 domains tested. The report suggests the table may use domain names or versioned accessions such as PF00771.1, or may need different join logic. The correct query format was left unresolved. [src: pitfalls]

### Gene-cluster flags and pangenome counts

In gene_cluster, is_core = 1 means present in ≥95% of genomes. is_auxiliary = 1 means present in <95% and >1 genome. is_singleton = 1 means present in exactly 1 genome. The flags are mutually exclusive, with only one equal to 1 per row. They are stored as integers (0/1), not booleans. The report says to use WHERE is_core = 1, because WHERE is_core = true may fail depending on the SQL dialect. [src: pitfalls]

The pangenome table counts work differently from the flags. no_core + no_aux_genome equals no_gene_clusters, the total cluster count. no_singleton_gene_clusters is a subset of no_aux_genome, so singletons are included in the auxiliary count. The report's kbase_ke_pangenome entry sums this up: the flags are mutually exclusive within their definitions, yet singletons sit inside auxiliary in the counts, and Core + Auxiliary equals total clusters. [src: pitfalls] See [[entities/kbase-ke-pangenome]].

## Fitness Browser schema, types and join keys

The report's Fitness Browser (FB) gotchas cover column names, column types and join paths. Examples include string-typed numeric columns, a two-join route from loci to KEGG orthologs, and one case where the schema docs describe the `fitbyexp_*` tables wrongly. Several of these errors fail silently, returning zero matches or dropping organisms. [src: pitfalls] The [[entities/fitness-browser]] page has background.

### Types, case and table size

Every FB column is stored as a string, so numeric work needs a cast first. The report names `fit`, `t`, `begin`, `end`, `cofit`, `rank`, `ratio` and `protein_length` as affected, and says to cast before any numeric comparison or sort. `genefitness.t` must be cast to DOUBLE before ABS or comparisons. `orgId` is case-sensitive: use 'Keio', not 'keio'. `genefitness` has 27M rows, and the report says to filter by `orgId` at minimum. It puts `genefitness` at ~27M rows and `cofit` at ~13.6M rows, and says to filter by `orgId` and ideally `locusId` before scanning. Joins use the composite key (`orgId`, `locusId`), because `locusId` alone collides across organisms. [src: pitfalls] See also [[concepts/join-key-validity-and-identifier-format-mismatches]].

### Table and column names

- The experiments table is `experiment`, not `exps`. Its columns are `expName`, `expGroup` and `condition_1`, not `name`, `Group` and `Condition_1`. [src: pitfalls] Selecting `Group` fails with an `UNRESOLVED_COLUMN` error. [src: pitfalls]
- `expGroup` holds clean condition categories such as carbon source, nitrogen source, stress, pH and temperature. The report recommends it over pattern matching on `condition_1`. [src: pitfalls]
- `kgroupdesc` uses `desc`, not `description`. [src: pitfalls] `kgroupec` uses `ecnum`, not `ec`. [src: pitfalls]
- `seedroles` has the columns `toplevel`, `category`, `subsystem` and `seedrole`, not `seed_role`, `seed_subsystem` or `seedroleId`. [src: pitfalls]

### Per-organism fitness tables

In the fitness_modules project, the `fitbyexp_*` tables are long format with columns `expName, locusId, fit, t`. They are not pre-pivoted wide tables, as the schema docs suggest. They equal a per-organism slice of `genefitness`, and the report advises using `genefitness` with an `orgId` filter. A separate entry in the report describes `fitbyexp_{orgId}` tables, such as `fitbyexp_keio` and `fitbyexp_dvh`, as pre-pivoted convenience tables with non-standard schemas, to be discovered per organism if used. [src: pitfalls] These two descriptions of the `fitbyexp_*` tables disagree. I state both as the report gives them.

### Mapping loci to KEGG orthologs

FB has no single (`orgId`, `locusId`) to KO table. Mapping a locus to its KEGG ortholog (KO) takes two joins. `besthitkegg` maps each locus to a KEGG organism and gene (`keggOrg`, `keggId`) by best hit. `keggmember` maps each (`keggOrg`, `keggId`) pair to its ortholog group `kgroup`, which is the KO. Neither table is enough alone. `keggmember` has no `orgId` or `locusId` columns. The working query joins `besthitkegg` to `keggmember` on `keggOrg` and `keggId`, then left-joins `kgroupdesc` on `kgroup` for descriptions. [src: pitfalls]

### SEED annotation joins

`seedannotationtoroles` has only `seed_desc` and `seedrole`, with no `orgId` or `locusId`. The SEED hierarchy chain runs from `seedannotation` (`orgId`, `locusId`, `seed_desc`) to `seedannotationtoroles` (`seed_desc` to `seedrole`), then to `seedroles` (`seedrole` to `toplevel`, `category`, `subsystem`). `seedclass` has columns `orgId, locusId, type, num`. It stores EC numbers, not SEED subsystem categories. For functional descriptions the report recommends `seedannotation` (`orgId, locusId, seed_desc`). [src: pitfalls]

### Locus identifier mismatches

In conservation_vs_fitness, the FB protein sequences at `fit.genomics.lbl.gov/cgi_data/aaseqs` use RefSeq-style locus tags for some organisms, such as `ABZR86_RS00005` for Dyella79. The FB `gene` table uses the original tags, such as `N515DRAFT_0001`. Joining DIAMOND hits built from `aaseqs` back to the gene table then silently gives zero matches. Dyella79 showed 0% overlap, and other organisms had >94% overlap. [src: pitfalls]

In metal_specificity, fitness matrices from `fitness_modules/data/matrices/` use integer `locusId` indices, such as `206065`. The Metal Atlas `metal_important_genes.csv` stores them as strings, such as `'206065'`. Pandas index lookup then treats the gene as absent and raises no error. This silently dropped DvH (495 metal-important genes) and Btheta (276 genes) from the analysis. The organism loop reported "SKIPPED (no fitness matrix or no non-metal experiments)" although the matrix existed. The fix is to convert both sides to strings before matching. To detect the problem, compare output organism counts with the expected input. [src: pitfalls]

### No essentiality flag

In conservation_vs_fitness, a check of all 45 tables in `kescience_fitnessbrowser` found no explicit essentiality column, insertion count or "has fitness data" flag. `gene.type` encodes feature type (1=CDS, 5=pseudo, 7=rRNA, 2=tRNA), not essentiality. The workaround compares protein-coding genes (type='1') against `genefitness`. Genes absent from `genefitness` had no viable transposon mutants, which gives an upper bound on true essentiality. [src: pitfalls] See [[concepts/limits-of-transposon-based-essentiality-calls]].

## Fitness-based module, conservation and essentiality analysis pitfalls

Pitfalls in fitness-based module building, conservation percentages and essentiality calls come from the projects fitness_modules, conservation_fitness_synthesis, fitness_effects_conservation, counter_ion_effects and metal_specificity. Each pitfall below has its own effect: failed convergence, rejected distances, oversized modules, missing gene categories, differing percentages or biased overlap statistics. [src: pitfalls] Related background is in [[concepts/construction-and-validity-of-cofitness-gene-groups]] and [[concepts/limits-of-transposon-based-essentiality-calls]].

### ICA module construction (fitness_modules)

Four parameter choices in the ICA pipeline change the results sharply. [src: pitfalls]

- **Component ratio.** Keep FastICA `n_components` at or below 40% of `n_experiments`. Higher ratios often fail to converge, and each failed run hits `max_iter`, which is very slow. [src: pitfalls] For an organism with 150 experiments, the report recommends at most 60 components. [src: pitfalls]
- **Cosine distance.** Pairwise cosine distance, `1 - |cosine_similarity|`, can come out slightly negative from floating-point precision. DBSCAN with `metric="precomputed"` rejects negative distances. [src: pitfalls] The fix is `np.clip(cos_dist, 0, 1, out=cos_dist)` before clustering. [src: pitfalls]
- **Membership threshold.** ICA weights are intentionally heavy-tailed and non-Gaussian. The D'Agostino K² normality test therefore always rejects normality. That sets a permissive z-threshold of 2.5, which lets 100-280 genes into each module. [src: pitfalls] The report recommends absolute thresholds instead: |Pearson r| ≥ 0.3 with the module profile and at most 50 genes. It calls this the single most impactful parameter in the pipeline. [src: pitfalls]
- **Enrichment cutoff.** With `min_annotated=3` and KEGG KOs (KEGG orthologs, about 1.2 genes per KO), only 8% of modules got any enrichment. Almost no KEGG term has 3 or more genes in one 5-50 gene module. [src: pitfalls] Lowering to `min_annotated=2` (still valid with FDR correction) and adding PFam domains (814 terms with 2+ genes) next to TIGRFam (88 terms) raises module annotation from 8% to 80%. [src: pitfalls]

### Ortholog scope

Ortholog extraction must cover every organism in the analysis. The report says to extract BBH pairs for all organisms, not a pilot subset. In fitness_modules, 5-organism orthologs used for a 32-organism analysis gave 6x fewer module families. They also missed all families spanning 5+ organisms. The stated reason is that the ortholog graph gains transitive connections from each new organism. Partial extraction therefore severely underestimates cross-organism conservation. [src: pitfalls]

### Conservation percentages and essential genes

The "% core" figure depends on its denominator. In conservation_fitness_synthesis, essential genes were 82% core when all genes, including unmapped ones, formed the denominator. They were 86% core with mapped genes only. Mixed denominators caused a critical review issue: figures showed 86%/78% while the prose said 82%/66%. [src: pitfalls]

Analyses that query only `genefitness` also miss genes. In fitness_effects_conservation this loses about 14.3% of protein-coding genes. These are putative essential genes, which lack viable transposon mutants and so have no `genefitness` entries. Their count is an upper bound on true essentiality, not a list of confirmed essential genes. [src: pitfalls] The report gives their conservation as 82% core. Fitness-versus-conservation analyses must therefore include these putative essential genes from the `gene` table (type='1' genes absent from `genefitness`). Otherwise they must acknowledge that the most extreme fitness category is missing. [src: pitfalls]

### Experiment-count bias in importance thresholds (counter_ion_effects)

Calling a gene sodium chloride (NaCl)-important with `n_sick >= 1` (at least one NaCl experiment with fit < -1) is biased by how many NaCl experiments an organism has. Synechococcus elongatus (SynE) has 12 NaCl dose-response experiments at 0.5–250 mM. It flags 32.6% of genes as NaCl-important, 3× higher than the next organism. Unequal counts also inflate cross-condition overlap statistics, and SynE shows 88.6% metal–NaCl shared-stress. Excluding SynE lowers overall metal–NaCl overlap from 39.8% to 36.7%, which the report calls modest but worth documenting. The report recommends requiring `n_sick >= 2` or using `mean_fit < threshold`. It also suggests reporting results with and without outlier organisms as a sensitivity check. [src: pitfalls]

### z-normalization when target experiments are rare (metal_specificity)

Per-module z-scores computed across all experiments can hide metal responses when metals are few. For MR1, with 12 of 176 experiments, max |z| stays below 2.0 for metal experiments. The non-metal majority dominates the standard deviation in the denominator. Metal Atlas NB05 avoided this with pre-computed z-scores from `metal_modules.csv`, standardized per module across all experiments rather than per experiment type. Recomputing z-scores from raw `module_conditions.csv` activities does not reproduce the same responsiveness threshold. The report recommends using the upstream pre-computed z-scores. [src: pitfalls]

## Web of Microbes and BacDive phenotype data interpretation

The pitfalls report warns about reading two phenotype resources, [[entities/web-of-microbes]] and [[entities/bacdive]], without checking how their fields are coded. The warnings come from project notes and dataset-level cautions. They describe how single-letter codes, multi-valued fields, mismatched types and sparse fields change results. [src: pitfalls]

### Web of Microbes action codes

The `observation.action` field is a single-letter code. For organisms the codes are `I` increased, `E` emerged and `N` no change. For the "The Environment" control, `D` means Detected and `N` means Not detected. [src: pitfalls] Selecting the field returns raw codes, not a binary produced/consumed label. In genotype_to_phenotype_enigma notebooks NB02 and NB08, produced is defined as `action IN ('I', 'E')`. A compound counts as produced if it increased in supernatant or emerged from below the detection limit to reach it. [src: pitfalls]

Two errors follow from this definition. Including `N` makes every strain look like a production generalist and collapses the signal. Excluding `E` misses genuinely novel production. [src: pitfalls]

The dataset notes add that codes depend on the actor. For the "The Environment" control (organism_id = 1), `D` means Detected and `N` means Not detected. For organisms, `I` is Increased, `E` is Emerged (de novo) and `N` is No change. Mixing the two without the actor distinction is wrong. `E` and `I` are mutually exclusive across organism observations, with zero overlap. [src: pitfalls]

The 2018 snapshot has no Decreased or consumption action. This is by design, not a query bug. See [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]]. About 56% of `compound.compound_name` values are unidentified `Unk_*` entries, so filter them out of named-metabolite analyses. The dataset is a 2018 frozen snapshot, and newer data lives in GNPS2. [src: pitfalls]

### BacDive utilization values

BacDive `metabolite_utilization.utilization` has four values: `+` (can utilize), `-` (cannot utilize), `produced` (organism produces it) and `+/-` (variable or ambiguous). Treating it as binary inflates counts. For *P. fluorescens*, indole has 60 "produced" entries and only 1 actual utilization test. Computing `pct_positive` from raw counts without excluding `produced` and `+/-` gives incorrect species-level utilization rates. [src: pitfalls]

The recommended method divides `+` tests by the sum of `+` and `-` tests, excluding `produced` and `+/-`. The report also advises tracking `n_positive`, `n_negative`, `n_produced` and `n_ambiguous` separately. [src: pitfalls]

The metabolite test panel is biased, with trehalose, arginine and glucose dominating. Frequency-based ranking is therefore misleading. Physiology fields are sparse (Gram stain ~15K/97K, oxygen ~23K/97K), so `IS NOT NULL` filters are usually required. [src: pitfalls]

### Matching BacDive to GTDB and other databases

In bacdive_metal_validation, GTDB taxonomy (used by the pangenome) adds suffixes such as `_A` and `_B` and genus splits such as `Pantoea A`. It also defines species differently from LPSN/DSMZ, which BacDive uses. Direct species-name matching captures only 34.5% of strains. Stripping GTDB suffixes adds another 8.9%, for 43.4% total. The remaining 56.6% are different species concepts or genera not yet in GTDB r214. The recommended fix is two-pass matching: exact name, then suffix-stripped base name. For higher coverage, match the GCA genome accession to the pangenome `genome_id`, which needs `GB_` prefix and version-suffix handling. [src: pitfalls] See [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]] and [[entities/kbase-ke-pangenome]].

Matching also shrinks categories. BacDive has 31 strains tagged cat3=#Heavy metal contamination, but only 10 match pangenome species with metal tolerance scores. The report advises computing post-matching sample sizes and power before interpreting results. [src: pitfalls]

Other identifier issues:
- BacDive `sequence_info.accession` is `GCA_*`, but pangenome `genome_id` uses `GB_GCA_*` or `RS_GCF_*`. Prefix-match or strip prefixes before joining. [src: pitfalls]
- NCBI taxid linking to Fitness Browser is species-level, not strain-level, so the mapping is many-to-one. [src: pitfalls]

See [[concepts/join-key-validity-and-identifier-format-mismatches]].

### Query syntax and join types

In plant_microbiome_ecotypes, `sequence_info.bacdive_id` is INT but `isolation.bacdive_id` is STRING. A direct join returns zero rows because Spark does not implicitly cast across INT and STRING. The fix is `CAST(si.bacdive_id AS STRING) = iso.bacdive_id`. Taxonomy columns are renamed to avoid SQL reserved words: use `tax_class` and `tax_order`, not `class` or `order`. [src: pitfalls]

## Environmental metadata and AlphaEarth embeddings

The report's environmental-metadata pitfalls cover NCBI environment metadata, AlphaEarth embedding coverage and signal, and computing problems in env_embedding_explorer. The `ncbi_env` table is Entity-Attribute-Value data, not a flat table. Structured isolation metadata is missing for most BioSample records in one project, and `ncbi_lat_lon` is most commonly NULL. AlphaEarth embeddings cover 28.4% of genomes. [src: pitfalls] See [[entities/alphaearth-environmental-embeddings]].

### NCBI environment metadata

The KBase Data Lakehouse `ncbi_env` table stores Entity-Attribute-Value data, with several rows per sample. Its columns are `accession` (BioSample ID), `attribute_name`, `content`, `display_name`, `harmonized_name`, `id` and `package_content`. They are not flat genome-level columns such as isolation source or collection date. [src: pitfalls]

To get genome metadata, the report specifies three steps:
- Join `genome.ncbi_biosample_id` to `ncbi_env.accession`. [src: pitfalls]
- Filter `attribute_name` to isolation_source, collection_date, geo_loc_name and host. [src: pitfalls]
- Pivot from long to wide format. [src: pitfalls]

In amr_strain_variation, parsing `isolation_source` and `host` per genome gave 52.7% "Unknown" labels (94,957/180,025 genomes). Most BioSample records lack structured isolation metadata. For cross-species analyses, the report recommends species-level majority-vote environment labels. These reached 91% coverage by keyword classification of NCBI metadata. [src: pitfalls]

The `ncbi_lat_lon` field in `gtdb_metadata` is most commonly NULL. It also often holds malformed strings such as "missing" or "not collected". Some values have low precision, for example "37.0 N 122.0 W". [src: pitfalls]

### AlphaEarth coverage and signal

Only 83,227 of 293,059 genomes (28.4%) have AlphaEarth environmental embeddings. The report's cause is that embeddings need valid latitude/longitude, which NCBI metadata often lacks, especially for clinical isolates. The pangenome digest gives the same warning for `alphaearth_embeddings_all_years` (~83K/293K genomes, ~28%). It recommends a `LEFT JOIN` and a coverage check. [src: pitfalls] See also [[entities/kbase-ke-pangenome]].

In env_embedding_explorer, the pooled curve of geographic distance against embedding distance shows a 2.0x near-versus-far ratio. That curve blends two populations. Environmental samples show 3.4x, described as a strong signal. Human-associated samples show 2.0x, described as a weak signal. The report states that the pooled curve underestimates the true geographic signal. [src: pitfalls]

The report's advice is to stratify AlphaEarth analyses by environment category. At minimum, compute environmental and human-associated results separately. If embeddings stand in for environment, as in ecotype analysis, consider excluding human-associated samples entirely. [src: pitfalls]

In env_embedding_explorer, 3,838 of 83,287 genomes (4.6%) have NaN in at least one of the 64 embedding dimensions. UMAP, cosine distance and other operations fail or silently return NaN results on such rows. Filtering out any genome with a NaN dimension reduces the dataset from 83,287 to 79,449 genomes. The filter must run before any embedding-based computation. [src: pitfalls]

### Computing pitfalls in env_embedding_explorer

Running `umap.UMAP(metric='cosine')` on 83K genomes with 64 dimensions took >60 minutes without finishing on a single-CPU JupyterHub pod. The report says the cosine metric needs O(n^2) pairwise precomputation. [src: pitfalls] Two fixes are given:
- L2-normalize the embeddings and use Euclidean distance. For normalized vectors Euclidean distance is monotonically related to cosine distance, so the report says the UMAP topology is equivalent. [src: pitfalls]
- Fit UMAP on a 20K subsample, then transform the full dataset. This cut runtime from >60 min to ~7 min. [src: pitfalls]

kaleido is the Plotly static image export library. Version 1.x requires Google Chrome, which headless JupyterHub pods lack, so `fig.write_image()` fails with `ChromeNotFoundError`. Installing kaleido 0.2.1 avoids this, because it uses its own bundled Chromium and works on headless systems. [src: pitfalls]

## NMDC arkin table schemas and identifier bridges

Species-level taxonomy names silently break genus-abundance queries on NMDC and Planet Microbe tables. Identifier columns also differ between nmdc_arkin table families, and the classifier and metabolomics file_id namespaces do not overlap. abiotic_features columns carry suffixes. [src: pitfalls] See also [[concepts/join-key-validity-and-identifier-format-mismatches]].

### Species-level taxonomy names need a genus rollup

NMDC covstats_taxonomy_rollup and Planet Microbe run_to_taxonomy abundance tables key on a species-level taxonomy.name, not a genus-level one. Filtering by a bare genus name, such as `WHERE name = 'Pseudomonas'`, matches only near-zero rows that carry the genus rank as a literal name. It does not sum the species in that genus. The failure is quiet: the query returns rows and non-null numbers, but abundances are ~0 and whole genera look absent. In enigma_carbon_census_1, this made an early marine-abundance contrast show 0/68 genera present in Planet Microbe. The genera were not absent. The filter matched only genus-rank reference rows. [src: pitfalls]

The recommended fix is to derive the genus from the species name, `GROUP BY genus`, and `SUM(abundance)`, and only then filter to the genera of interest. A genus filter that returns rows is not evidence that the rollup happened. [src: pitfalls]

### Identifier columns differ between table families

The classifier and metabolomics tables metabolomics_gold, kraken_gold, centrifuge_gold and gottcha_gold use `file_id` and `file_name` as primary identifiers, not `sample_id`. Queries on `sample_id` there raise `AnalysisException: UNRESOLVED_COLUMN` and stop notebook execution. Within these tables, `file_id` is the recommended join key. [src: pitfalls]

taxonomy_features has neither `sample_id` nor `file_id`. Its columns are numeric NCBI taxon IDs such as `7`, `11`, `33` and `34`. Selecting `sample_id` from it fails immediately. The report describes it as a pivoted matrix whose rows are likely samples and whose columns are taxon abundances. For tidy-format joins, use kraken_gold, centrifuge_gold or gottcha_gold. They have `file_id`, `rank`, `name`/`label` and `abundance` columns. [src: pitfalls]

### Classifier and metabolomics file_id namespaces do not overlap

Joining a classifier table directly to metabolomics_gold on `file_id` always returns zero rows, because the two sets use non-overlapping `file_id` prefixes. Classifier files use `nmdc:dobj-11-*` (metagenomics workflow outputs). Metabolomics files use `nmdc:dobj-12-*` (metabolomics workflow outputs). The two are different workflow outputs for the same biosample. They link only through the biosample `sample_id`, for example `nmdc:bsm-11-*`. The abiotic_features table uses `sample_id` as its primary key. [src: pitfalls]

NB02 of nmdc_community_metabolic_ecology scans nmdc_arkin systematically for tables with both `file_id` and `sample_id`. The confirmed bridge is `kbase.nmdc_arkin.omics_files_table`, with 385,562 rows. It has `file_id`, `sample_id`, `study_id`, `workflow_type` and `file_type` columns. [src: pitfalls]

### metabolomics_gold and annotation columns

metabolomics_gold has `kegg` (string, KEGG compound ID), `chebi` (double, ChEBI ID), `name` (string, compound name), `inchi`, `inchikey` and `smiles`. Column names with spaces, such as `Molecular Formula` and `Area`, need backtick quoting. The annotation_terms_unified table is a gene-annotation lookup (COG, EC, GO and KEGG terms). It cannot serve as a metabolite compound lookup. [src: pitfalls]

### abiotic_features column naming, types and missing values

Most numeric columns in abiotic_features use a `_has_numeric_value` suffix, for example `annotations_tot_org_carb_has_numeric_value`. `annotations_ph` has no suffix, while temperature and depth do. Using a bare name without a required suffix raises `UNRESOLVED_COLUMN`. There is no `annotations_water_content` column. The report suggests `annotations_diss_org_carb_has_numeric_value` and `annotations_conduc_has_numeric_value` instead. [src: pitfalls]

The report states two things about column types that do not match. In the project-level entry, the columns are already `double`, so `CAST` is unnecessary but harmless. In the nmdc_arkin entry, the numeric measurement columns, including `annotations_ammonium_has_numeric_value`, `annotations_ph` and `annotations_temp_has_numeric_value`, are STRING and need a cast before numeric comparison. Casting is safe under either reading. [src: pitfalls]

The table stores `0.0` rather than `NULL` for unmeasured variables. The report recommends replacing zeros with NaN before analysis. [src: pitfalls]

The full column list covers these fields:
- `sample_id`, `annotations_ph`, temperature, depth, and the maximum-depth and minimum-depth fields. [src: pitfalls]
- Total organic carbon, total nitrogen content, dissolved organic carbon, conductance, dissolved oxygen, ammonium, total phosphorus, soluble reactive phosphorus and carbon-nitrogen ratio. [src: pitfalls]
- Chlorophyll, calcium, magnesium, potassium, manganese and sample size. [src: pitfalls]

### Wide trait and embedding tables

trait_features exposes ~90 functional groups as individual `functional_group:*` columns rather than rows. Converting to long form requires `stack(...)`, not `GROUP BY`. Embedding dimensions vary across tables. `embeddings_v1` is 256-dim, while the abiotic, biochemical, taxonomy and trait embeddings differ, so a fixed dimensionality should not be assumed. [src: pitfalls]

## NEON per-gene annotation coverage bias in NMDC

In the neon_mag_functional_discovery project, the per-gene NMDC annotation tables are partial, and the missing workflows are not random: the gap is strongly correlated with habitat and genus. This is a measured coverage gap reported as a pitfall. The report gives coverage by genus group but states only approximate values for most groups. [src: pitfalls]

### The coverage gap

`nmdc_results.annotation_kegg_orthology` (1.83 B rows), `pfam_annotation_gff` (2.68 B rows) and `annotation_enzyme_commission` (1.23 B rows) do not cover every MetagenomeAnnotation workflow that has a row in `nmdc_metadata.functional_annotation_agg`. For NEON, only 1,799 of 3,137 MetagenomeAnnotation workflows (57%) have any rows in `annotation_kegg_orthology`. The 43% gap is non-random and strongly correlated with habitat and genus. [src: pitfalls] See also [[entities/nmdc-results-annotation-kegg-orthology]] and [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]].

Per-gene KEGG ortholog (KO) coverage by NEON genus group:

| Group | Per-gene KO coverage |
|---|---|
| Surface-water cyanobacteria (Planktothrix, Dolichospermum, Rubrivivax) | 100% [src: pitfalls] |
| Benthic generalists (Ferruginibacter, Flavobacterium, UBA953) | ~85% [src: pitfalls] |
| Soil acidobacteria (Sulfotelmatobacter, Palsa-465, Palsa-1447) | ~30% [src: pitfalls] |
| Soil cultured genera (Mycobacterium, Bradyrhizobium, Acidoferrum) | ~10% [src: pitfalls] |
| Soil unculturable or novel genera (Acidocella, BOG-234, Pseudolabrys, Pseudonocardia, Reyranella) | 0% [src: pitfalls] |

### Consequences for analysis

Any per-MAG functional analysis that needs the per-gene tables, for example per-MAG KO content through the `members_id` → `gene_id` chain, silently drops genera with zero coverage. In NB04b, the H4 cohort of 246 MAGs collapsed to 73 MAGs across 19 genera, and the surviving set was biased toward water habitats. The KEGG module enrichment that followed was driven heavily by cyanobacterial photosystem modules. The report calls this partly real biology and partly a habitat-skewed cohort. [src: pitfalls]

### Recommendations

- Query coverage per study and per habitat before staking a hypothesis on per-MAG resolution. Treat downstream effect sizes as cohort-conditional. [src: pitfalls]
- Prefer `functional_annotation_agg` in `nmdc_metadata` for sample-level or workflow-level KO, COG and Pfam analysis. It is far more complete and covers essentially every workflow that has any annotation output. [src: pitfalls]
- Use `functional_annotation_agg` for habitat-versus-chemistry analysis, PCoA (principal coordinates analysis) and PERMANOVA (permutational multivariate analysis of variance), where per-gene resolution is not required. [src: pitfalls]
- Use the per-gene tables only when per-MAG resolution is essential, such as H4-style per-MAG versus cultured-pangenome contrasts, and report the cohort attrition explicitly. [src: pitfalls]
- Do not assume `pfam_annotation_gff` fills the gap left by `annotation_kegg_orthology`. [src: pitfalls]

### Query limits and detection

Bounded queries on a single `workflow_run_id` against either per-gene table time out at scan-only cost. The tables have 2–3 B rows, and `workflow_run_id` does not partition-prune cleanly through `WHERE … IN (…)` from a bounded SQL query. Confirming Pfam coverage for a specific workflow set requires JupyterHub PySpark, not `nbconvert`-bounded execution. [src: pitfalls] See [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

The report gives a JupyterHub SQL coverage check. It counts distinct NEON annotation workflows with per-gene KO data by joining staged NEON workflow IDs to `annotation_kegg_orthology`. It compares that count with the total of distinct `nmdc:MetagenomeAnnotation` workflows in `nmdc_metadata.workflow_execution_set`. [src: pitfalls]

## Spark performance, memory and result-size limits at scale

Spark work on large pangenome tables fails in a few repeatable ways: results exceed the driver's result-size cap, pandas merges run out of memory, and joins or loops run very slowly. The evidence is project experience. Some entries give timings for alternatives: the Smeli profiling run, the vectorized merge, and the algebraic replacement of an explode. [src: pitfalls] See also [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

### Result-size limits when collecting to the driver

Results that are too large for the driver fail at collection, not during the Spark query. The digest records this in several projects. [src: pitfalls]

- **Spark `.toPandas()` in general.** It pulls all data from the cluster to the driver. This is slow for large results and can cause out-of-memory errors. [src: pitfalls] The report advises filtering, joining and aggregating in Spark first. It reserves `.toPandas()` for local plotting, CSV export, or results of a few thousand rows. [src: pitfalls]
- **gene_function_ecological_agora.** Joining 1B-row tables filtered to more than 200K elements via broadcast, then calling `.toPandas()` on the Spark Connect result, hit `spark.driver.maxResultSize = 1024 MB`. It raised a serialized-result-size error. [src: pitfalls] The cap cannot be raised with `SET spark.driver.maxResultSize` at runtime, because the property is read-only after session start. [src: pitfalls]
  - Example scale: 218K Bacteroidota contigs × ~140 features/contig = 30M+ rows × ~50 bytes serialized ≈ 1.5 GB. [src: pitfalls]
  - The report calls this a standard pattern for genome-context cross-walks at more than 200 species. [src: pitfalls]
  - It was met in P4-D2 NB26b/c (atlas-wide per-cluster MGE-machinery analysis) and NB26h/k (sampled PUL and mycolic gene-neighborhood analyses). [src: pitfalls]
- **Workaround.** Write the result to MinIO with `df.coalesce(N).write.mode("overwrite").parquet("s3a://cdm-lake/...")`. Then read it back with `spark.read.parquet(path).toPandas()`. The read-back uses Spark Connect's Parquet streaming path, which does not hit the cap. [src: pitfalls] Reading with `pyarrow.parquet.read_table(path)` through s3fs is an alternative if pyarrow is configured. [src: pitfalls] See [[entities/spark-connect]].
- **ecotype_env_reanalysis.** Extracting gene-cluster memberships for *K. pneumoniae* (250 genomes × ~5,500 genes per genome) with a `gene` JOIN `gene_genecluster_junction` query exceeded the default 1GB `spark.driver.maxResultSize`. [src: pitfalls] The query succeeded in Spark but failed when collecting to the driver. [src: pitfalls]
  - For species with more than 200 genomes, the report suggests batches of 50-100 genomes, concatenated afterwards. It also suggests raising `spark.driver.maxResultSize` in the session config. [src: pitfalls]
  - This second suggestion sits beside the gene_function_ecological_agora statement that the cap cannot be raised at runtime. [src: pitfalls]
  - The per-species extraction script catches the error with try/except and moves to the next species. [src: pitfalls]
- **plant_microbiome_ecotypes.** The 93M-row `eggnog_mapper_annotations` table can give aggregated results above `spark.driver.maxResultSize` (1024 MiB). This happens when collecting species×OG matrices or similar cross-tabulations. [src: pitfalls] The report recommends computing Fisher test contingency counts server-side in Spark SQL and collecting only the summary counts. [src: pitfalls]

### Pandas memory blow-ups after Spark

#### Spatial-range merges

In gene_function_ecological_agora, merging focal features with contig features on contig_id and then filtering by ±NEIGHBOR_BP creates a Cartesian-product-then-filter pattern. For 80K focal × 21K contigs × ~105 features/contig average, the merged DataFrame had ~24M rows × 9 columns ≈ 9 GB. This exhausted a 16 GB driver. [src: pitfalls]

- In NB26h (Bacteroidota PUL gene neighborhoods), 723K focal × 210K contigs failed. Sampling to 309 species still ran out of memory at 80K × 21K. [src: pitfalls]
- The PSII merge (27K focal × 16K contigs, a 16M-row merge) fit. PUL and mycolic analyses at full scale did not. [src: pitfalls]
- Recommended fixes: process focal features in batches of ~10K and accumulate aggregates. [src: pitfalls] Apply the BETWEEN filter in Spark and collect only per-feature aggregates. [src: pitfalls] Or reduce scope by sampling focal species or keeping only canonical-marker KOs (KEGG orthologs). [src: pitfalls]

#### Explode replaced by an algebraic identity

In NB28b tree-based donor inference (M26), exploding 6.3M gain events × ~20 candidate-donor genera per event gave a 126M-row DataFrame of ~19 GB, which ran out of memory. For each family F × KO K with R_FK total recipient events, every genus G in F that has K is a candidate donor for R_FK − recipient_events_for_G. This takes one join and a subtraction, with no explode. Stage 2b then ran in 142s instead of exhausting memory. The general rule is to look for sum-over-bins reformulations when an explode yields O(N×M) rows with M bounded but large. [src: pitfalls]

### Slow joins, scans and loops

#### Billion-row pangenome joins

Joining `gene_genecluster_junction` (~1B rows) with `gene` (~1B rows) for genome × cluster presence matrices takes 3-5 minutes per species, even on Spark. Neither table is partitioned by `gene_cluster_id` or `genome_id`, so each query scans the full table. [src: pitfalls] Smeli profiling (241 genomes, 6K target clusters) gave these timings:

| Approach | Time |
|---|---|
| No BROADCAST | ~300s per organism [src: pitfalls] |
| BROADCAST hints on filter tables | ~274s (8% improvement) [src: pitfalls] |
| Filter junction first, then look up genome_ids | ~310s, no improvement [src: pitfalls] |

`.toPandas()` on 1-2M result rows took under 2s, so it was not the bottleneck. [src: pitfalls]

The report recommends registering target cluster and genome IDs as temp views and using `/*+ BROADCAST(tc), BROADCAST(tg) */`. It also recommends caching matrices as TSV, setting `ExecutePreprocessor.timeout=3600` for `nbconvert --execute`, and budgeting ~5 min per organism (11 organisms ≈ 55 min). The root cause is unpartitioned parquet. Partitioning `gene` by `genome_id` and the junction by `gene_cluster_id` would cut scan time sharply, but it requires rebuilding the lakehouse tables. [src: pitfalls] See [[entities/kbase-ke-pangenome]].

Related guidance:

- Use direct cluster `spark.sql()` for queries over more than 1M rows, large-table joins, billion-row aggregations, or repeated REST API timeouts. [src: pitfalls]
- In cog_analysis, the gene → gene_genecluster_junction → gene_cluster → eggnog_mapper_annotations join can be slow for species with more than 500 genomes. [src: pitfalls] The report suggests direct Spark on JupyterHub, separate queries per gene class, or species with 100-300 genomes. [src: pitfalls]
- It also advises exact equality over `LIKE` patterns. [src: pitfalls]

#### Broadcast threshold

In gene_function_ecological_agora, `spark.sql.autoBroadcastJoinThreshold = -1`, carried over from earlier projects, made an NB10 KO atlas job hang for 17+ minutes on a 13.7M × 18K join. The job waited for a shuffle that never materialized. The 18,989-row species_tax table was below the default 10MB threshold and would have been auto-broadcast. The workaround is to remove the disable and add explicit `F.broadcast(small_df)` hints where needed. The report generalizes that copied "defensive defaults" can be counterproductive and should be audited. [src: pitfalls]

#### ANI queries for large species

In amr_strain_variation, ANI queries for species with more than 500 genomes can take 30+ minutes per species and may time out Spark connections. *K. pneumoniae* (14,240 genomes) and *S. aureus* (14,526 genomes) generate IN clauses with 14K+ IDs that overwhelm the query planner. The report recommends capping Mantel tests at ≤500 genomes or subsampling. [src: pitfalls]

#### Pagination and row-wise loops

- Spark `LIMIT N OFFSET M` re-scans all rows up to the offset on each query. [src: pitfalls] In conservation_vs_fitness, paginated queries (5000 rows per batch) for cluster representative FASTAs across 154 clades were orders of magnitude slower than one query per clade. [src: pitfalls] `gene_cluster` is partitioned by `gtdb_species_clade_id`, so a single filtered query per clade is fast. The report recommends pagination only when a result would exceed memory. [src: pitfalls]
- In the pangenome, `LIMIT/OFFSET` without `ORDER BY` also returns inconsistent results. [src: pitfalls]
- In gene_function_ecological_agora NB26e Stage 6, `iterrows()` with per-row groupby lookup over 27K focal features × 218K contigs ran 30+ minutes without completing. [src: pitfalls] A vectorized `pd.merge` on contig_id followed by a boolean filter did the same operation in ~10 seconds. [src: pitfalls] The report says never to use `iterrows()` for more than 10K rows. It states the 1000× speedup is consistent across pandas use cases. [src: pitfalls]
- In core_gene_tradeoffs, filtering a 961K-row DataFrame with a row-wise `apply` for orgId/locusId set membership was extremely slow. An inner merge on those keys gave the same result in seconds instead of minutes. [src: pitfalls]

## Spark SQL syntax, type and pandas conversion pitfalls

This section covers Spark SQL syntax errors, type surprises and pandas conversion traps, each with a stated fix. Several of them give wrong answers without raising an error. [src: pitfalls]

### Numeric types in Spark and pandas

Many databases store numbers as strings, so comparisons need explicit casts. The report says this affects all `kescience_fitnessbrowser` columns and the `kbase_genomes` coordinates and lengths. Its example is `WHERE CAST(fit AS FLOAT) < -2` in place of `WHERE fit < -2`. The related pandas problem is that numeric Spark columns can reach pandas as strings through `.toPandas()`. The report converts columns such as `no_genomes`, `no_core` and `no_aux_genome` with `pd.to_numeric(..., errors='coerce')`. [src: pitfalls]

Spark DECIMAL columns, such as `abundance` in `kbase.nmdc_arkin.centrifuge_gold`, come back as Python `decimal.Decimal` objects after `.toPandas()` in nmdc_community_metabolic_ecology. Arithmetic that mixes them with floats, for example `AVG()` results, raises a `TypeError`. The report's fix is `CAST(col AS DOUBLE)` in the query or `.astype(float)` after collection. [src: pitfalls]

The problem also arises without a DECIMAL column. Spark reads the literal `1.0` as `DECIMAL(2,1)`, so `AVG(CASE WHEN condition THEN 1.0 ELSE 0.0 END)` returns DECIMAL. The report's rule is to wrap any `AVG()` over integers or decimal literals in `CAST(... AS DOUBLE)`. It adds `.astype(float)` after `.toPandas()` as a safety net. The issue was observed in nmdc_community_metabolic_ecology NB03, for `centrifuge_gold.abundance` (cell-15) and `gapmind_pathways` AVG aggregates (cell-11/18). [src: pitfalls]

### SQL syntax rules

Spark Connect rejects `SELECT DISTINCT` combined with an aggregate and no `GROUP BY`. The error is `MISSING_GROUP_BY`, SQLSTATE 42803. The report calls this a strict standard-SQL reading and says DuckDB and SQLite accept the syntax. Its rule is to never combine `DISTINCT` with aggregates and to use `GROUP BY col` instead. The failure appeared in nmdc_community_metabolic_ecology NB03 cell-9, while checking the `score_category` distribution in `gapmind_pathways`. [src: pitfalls]

The `gtdb_taxonomy_r214v1` table has a column named `order`, the taxonomic rank. In pgp_pangenome_ecology, the report warns that `order` is a reserved Spark SQL keyword. Used unquoted in a SELECT or JOIN, it causes a parse error, so it needs backticks. The report extends this to other reserved words used as column names, such as `class`, `select` and `from`. [src: pitfalls]

### Spark Connect session and conversion traps

In nmdc_community_metabolic_ecology, a temporary view can be silently destroyed if Spark Connect reconnects during a cell. The example given is an expensive 305M-row full-table scan. Later cells that join against the lost view return 0 rows with no error. The report advises re-registering the view just before any cell that joins on it. The Python variable holding the data survives a server reconnect. It also advises avoiding expensive scans between registration and use. For schema checks on large tables it suggests `LIMIT` or `TABLESAMPLE` instead of full `GROUP BY` counts. [src: pitfalls] See [[entities/spark-connect]] and [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

A pandas DataFrame from Spark Connect `.toPandas()` has PyArrow `ChunkedArray`-backed columns. Passing it back to `spark.createDataFrame()` raises `TypeError: Cannot convert pyarrow.lib.ChunkedArray to pyarrow.lib.Array`. This blocks the common pattern of pulling data to pandas, filtering it and registering it as a temporary view. The report's solution is to skip the roundtrip. Filtering and joining stay in Spark SQL against the original tables, and bridge joins use the full table name rather than a temporary view. For small DataFrames that must go back to Spark, it converts each column with `df[col].tolist()` first. [src: pitfalls]

In prophage_ecology, `np.random.choice()` on Python strings returns numpy `str_` objects. PySpark's `createDataFrame()` cannot infer a schema for them and raises `PySparkTypeError: [CANNOT_INFER_TYPE_FOR_FIELD]`. The fix is to cast to native Python `str` before creating the DataFrame. [src: pitfalls]

### pandas pitfalls

In cog_analysis, a dictionary mapping of COG categories gives NaN for composite categories such as "LV" and "EGP" that are missing from the dictionary. String operations on those NaN values then fail. The report's remedy is to check with `pd.notna()` or `pd.isna()` before slicing or other string operations. [src: pitfalls]

In module_conservation, merging `module_families.csv` with `family_annotations.csv` on `familyId` can create duplicate columns `n_modules_x` and `n_modules_y`. Explicit `suffixes=('_obs', '_annot')` avoid the ambiguity downstream and in saved TSV files. [src: pitfalls]

In essential_genome, a left merge leaves NaN in unmatched rows of a boolean flag column. `.fillna(False)` then gives an `object` column, not a boolean one. The `~` operator on an object column produces silently wrong results instead of boolean negation. The workaround is `.fillna(False).astype(bool)`. The error gave an orphan essential gene count of 41,059 (total essentials) instead of 7,084 (actual orphans), with no error message. [src: pitfalls]

### Library compatibility

In plant_microbiome_ecotypes, `import statsmodels.api as sm` fails on Python 3.13 because a graphics import chain triggers an ImportError. The report's alternative is `import statsmodels.formula.api as smf`, which avoids that path. [src: pitfalls]

## Namespace migration, tenant access and REST API reliability

The report is a quick reference for avoiding common issues when querying KBase Data Lakehouse databases. This section covers table-address changes from a Delta-to-Iceberg migration, tenant names that differ from database prefixes, authentication tokens, and REST API failures. [src: pitfalls] These are practical recommendations from the report, and a few are tied to a single project. See also [[concepts/lakehouse-namespace-migration-tenancy-and-authentication]] and [[entities/kbase-data-lakehouse]].

### Namespace migration from underscores to dots

Collections are migrating from Delta to Iceberg, and the address format changed with them. Iceberg tables use `catalog.namespace.table`, while the old Delta form joined these with underscores. For example, `kbase.ke_pangenome.genome` was previously `kbase_ke_pangenome.genome`. Only the leading underscore changes, and the table name stays the same. [src: pitfalls]

Queries copied verbatim from older project files can fail against migrated catalogs with `TABLE_OR_VIEW_NOT_FOUND` or an unresolved-relation error. Hundreds of completed-project files use the underscore form, and the report says those archived files are intentionally not rewritten. [src: pitfalls]

Migration is still ongoing. If a dotted namespace cannot be found, the collection may still be Delta-only, and the underscore form is then the correct address. The report advises against hardcoding either form blindly. It recommends live, access-aware catalog discovery, either `SET` plus parsing of `spark.sql.catalog.*` or the notebook helpers. It prefers the dotted form for migrated collections and falls back to the underscore form when the dotted name is not found. [src: pitfalls]

### Tenant names and access

For `bakta_reannotation`, the `tenant` field in a `data_lakehouse_ingest` config is the MinIO governance group name, not the database prefix. The library prepends the tenant to the `dataset` field to form the namespace. The `kbase_ke_pangenome` database lives under tenant `kbase`, not `kbase_ke`. [src: pitfalls] Two configurations are wrong:

- `tenant="kbase_ke"` leaves the user without access and falls back to the personal warehouse. [src: pitfalls]
- `dataset="kbase_ke_pangenome"` with `tenant="kbase"` creates `kbase_kbase_ke_pangenome`. [src: pitfalls]

The correct config is tenant `kbase` with dataset `ke_pangenome`. To verify access, call `get_group_sql_warehouse(tenant_name)`. An `ErrorResponse` with error 20040 means the user is not in that group. [src: pitfalls]

Access failures can surface as `S3 access denied`, `403 Forbidden`, `Token denied`, or `AccessControlException`. The report calls these internal authorization signals that are not meaningful to a researcher. It points to the Tenant Browser as the route to request access. To find the tenant, use the database prefix, for example `kbase_ke_pangenome` maps to `kbase` and `kescience_mgnify` maps to `kescience`. If a path appears in the error, the tenant is the segment after `tenant-sql-warehouse/`. Access errors are expected when exploring databases the user has not been granted. The report says to treat them as a permissions prompt, not an error condition. [src: pitfalls]

### Authentication tokens

The `.env` variable is `KBASE_AUTH_TOKEN`, not `KB_AUTH_TOKEN`. In `snipe_defense_system`, the token can expire during long analysis sessions, and when it does, all API calls return 401/403 errors. On JupyterHub, a fresh token is at `~/.berdl_kbase_session`, synced every 30 seconds by `~/.ipython/profile_default/startup/05-token-sync.py`. The `.env` file is not updated automatically, so long CLI sessions outside JupyterHub need a manual re-export. The report's checklist says to check `~/.berdl_kbase_session` if the `.env` token fails. [src: pitfalls]

### REST API reliability

The report lists common failures and remedies:

| Symptom | Meaning | Remedy |
|---|---|---|
| 504 Gateway Timeout | Query took too long | Simplify, add filters, or use direct Spark [src: pitfalls] |
| 524 Origin Timeout | Server did not respond | Retry after a few seconds [src: pitfalls] |
| 503 "cannot schedule new futures after shutdown" | Spark executor restarting | Wait 30s, retry [src: pitfalls] |
| Empty response | Query failed silently | Check query syntax [src: pitfalls] |

The report prefers direct Spark SQL through `get_spark_session()`. It accepts the REST API for small one-off queries, but says loops over many tables, such as row counts for all `sdt_*` tables, should use Spark. The `/count` endpoint is particularly unreliable. It frequently errors or times out on tables that Spark handles instantly. The `/schema` endpoint frequently times out for large tables, so `DESCRIBE database.table` through `/query` is more reliable. For the pangenome API, the report notes transient 503 and 504 errors on large queries and recommends retrying or batching per species. [src: pitfalls] See [[entities/kbase-ke-pangenome]].

A cold-start case limits trust in `/query` and `/sample`. In `snipe_defense_system`, rarely accessed databases, including `phagefoundry_strain_modelling`, need Spark warm-up. During that time `/count` often returns correct results while `/query` and `/sample` return 0 rows or empty results. The workaround is to confirm data with `/count`, then retry `/query` with exponential backoff. Warm-up may take several minutes. [src: pitfalls]

## Notebook execution, Spark sessions and data ingestion

Projects report several notebook, Spark-session and ingest pitfalls on the KBase Data Lakehouse. Examples include environment-specific import failures, silent loss of nbconvert outputs and idle-timeout kills of long cells. Workarounds for the import, nbconvert and idle-timeout problems appear in the sections below. [src: pitfalls] See also [[entities/spark-connect]] and [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

### Choosing the right get_spark_session import

The report says three environments use different import patterns, and the wrong one causes an ImportError. [src: pitfalls]

- In JupyterHub notebooks, `get_spark_session()` needs no import, because `/configs/ipython_startup/00-notebookutils.py` injects it. [src: pitfalls]
- In JupyterHub CLI scripts, import it with `from berdl_notebook_utils.setup_spark_session import get_spark_session`. The fitness_modules project found this works from regular Python scripts, not just notebooks. [src: pitfalls]
- On a local machine, use `from get_spark_session import get_spark_session`. [src: pitfalls]

Each wrong choice fails in its own way:

- The local import fails on the cluster with ImportError, because that module is `scripts/get_spark_session.py`, which exists only locally. [src: pitfalls]
- The cluster import fails locally with ImportError, because the package exists only on the cluster. [src: pitfalls]
- A bare `get_spark_session()` in a JupyterHub CLI script raises NameError, because auto-import applies only to notebook kernels. [src: pitfalls]

For local Spark Connect setup, `.venv-berdl` activation and kernel-restart retry patterns, the report points to `.claude/skills/berdl-query/references/off-cluster-mechanics.md`. [src: pitfalls]

### Do not kill Java processes

The conservation_vs_fitness project reports that the Spark Connect service runs as a Java process on port 15002. Killing Java processes, for example while cleaning up stale notebook processes, takes down Spark Connect. After that, `get_spark_session()` fails with `RETRIES_EXCEEDED` or `Connection refused`. To recover, log out of JupyterHub and start a new session. Then run `get_spark_session()` from a notebook to restart the daemon. It cannot be restarted from the CLI. [src: pitfalls]

### Running notebooks headlessly

Notebooks can run headlessly with `jupyter nbconvert --to notebook --execute`, and the spawned kernel has `get_spark_session()` available. Long-running notebooks may time out, so set `--ExecutePreprocessor.timeout` appropriately. The report recommends checkpointing long pipelines. Save intermediate files and skip steps that already have output, so an interrupted run need not repeat completed work. [src: pitfalls]

The genome_depot_enigma project reports a further problem. On its JupyterHub, `nbconvert --inplace` can exit with code 0 but leave zero cell outputs on disk, even though the kernel ran the cells successfully. Even with `--allow-errors`, outputs may not be persisted. The report's fix is to not rely on `--inplace`. Write to a separate file with `--output`. For long production ingests, run the same logic as a standalone Python script and log stdout and stderr to a file. [src: pitfalls]

The `/berdl-ingest` `initialize()` function works only off-cluster. On JupyterHub, bypass it and build the Spark and MinIO clients directly, following `.claude/skills/berdl-ingest/references/on-cluster-bypass.md`. [src: pitfalls]

### Idle timeout kills long notebooks

KBase Data Lakehouse JupyterHub idle-times out kernels after about 17–25 minutes without user activity. Long cells, such as Spark jobs of 30+ minutes, are killed silently with no error message. Examples were NB10 KO (KEGG ortholog) atlas construction and NB10b M22 attribution at 17M events. The gene_function_ecological_agora project hit this in NB10 atlas construction, which needed `10_finalize.py` and `10_finalize2.py` for recovery. It also hit it in NB10b M22 attribution, which needed `10b_finalize.py`. The other two cases were NB26b/c P4-D2 atlas-wide MGE and the NB28e leaf_consistency build. [src: pitfalls]

The report recommends these steps:

- Convert the notebook to a standalone script, for example with `jupytext --to py`. [src: pitfalls]
- Run it with `nohup python3 -u <script>.py > /tmp/<name>.log 2>&1 &` from a terminal, not a JupyterHub kernel. [src: pitfalls]
- Write intermediate parquet files at each stage. [src: pitfalls]
- Provide `_finalize.py` recovery scripts that load the intermediates and finish from where the killed run stopped. [src: pitfalls]

### Ingest pitfalls

**MinIO proxy.** In essential_metabolome, off-cluster `mc` (MinIO client) commands time out unless proxy environment variables are set. [src: pitfalls]

**Non-UTF-8 bytes in SQLite.** In kescience_paperblast ([[entities/paperblast]]), Python's `sqlite3` defaults to strict UTF-8 decoding of TEXT columns. Non-UTF-8 bytes raise `OperationalError` during cursor iteration, before any cleaning such as `_clean()` runs. The fix is to set `conn.text_factory = lambda b: b.decode('utf-8', errors='replace')`. Iteration then succeeds and invalid bytes become U+FFFD. Set it immediately after connecting, before executing any queries. [src: pitfalls]

**SQL comments in CREATE TABLE.** The kescience_paperblast ingest pipeline's `parse_sql_schema()` uses regex to extract column definitions from CREATE TABLE statements. If the table body begins with an inline `/* ... */` comment, the parser treats `/*` as a column name. That yields an invalid schema, and the pipeline silently skips the whole table with no error message or quarantine entry. The fix is to add comment-stripping regex at the top of the per-line loop. It removes both `/* ... */` and `--` comments before splitting tokens. [src: pitfalls]

**mysqldump exports.** The genome_depot_enigma project reports three features of mysqldump output that complicate ingest:

- Data files have no header row. Column names come from the CREATE TABLE. [src: pitfalls]
- NULL is the literal `\N`, not an empty string or `NULL`. [src: pitfalls]
- The MySQL-specific `) ENGINE=InnoDB AUTO_INCREMENT=... DEFAULT CHARSET=utf8mb3;` trailer prevents `ingest_lib.parse_sql_schema` from matching its `\)\s*;` regex. [src: pitfalls]

The recommended schema handling is to strip the `ENGINE=...;` trailer and concatenate the per-table SQL files into one `schema.sql`. For data, stream each `.txt` through a comma-delimited `csv.reader` with `doublequote=True`. Replace `\N` with an empty string, and write TSV with a header derived from the CREATE TABLE. The reference implementation `~/data/genome_depot_enigma/preprocess.py` handles 13 GB across 32 tables in about 5 minutes. [src: pitfalls]

## Reproducibility and agent workflow hygiene

Analyses run interactively in a Claude Code REPL can leave committed figures and data without committed producing code. Concurrent agent sessions in one clone can redirect each other's commits. [src: pitfalls] The fixes are in the sections below. See also [[concepts/notebook-provenance-and-session-isolation-in-agent-assisted-analysis]].

### Notebook provenance and committed outputs

A project can look reproducible when it is not. The README, runtime tables and REPORT can cite NB08/NB09/NB10 while `git log` shows no history for those names. Downstream reviewers who read the plan and REPORT at face value can miss the gap. In genotype_to_phenotype_enigma, three notebooks (NB08, NB09, NB10), which made up the entire Act II/III closing, existed only as outputs. Reconstructing them took a few hours once the gap was found. The report says writing `.ipynb` cells in the first place would have been far cheaper. It says the gap is especially easy to hit late in a project, during synthesis, when fresh notebooks are no longer being made for each step. [src: pitfalls]

The report recommends three practices:
- Move figure-building logic from a REPL into a numbered notebook before saving results. [src: pitfalls]
- Before `/submit` or any milestone commit, run `git log --all --oneline -- projects/{project_id}/notebooks/NB*.ipynb`. This checks that every NBxx referenced in the README or plan has real notebook history. [src: pitfalls]
- If you inherit the gap, reconstruct the notebooks from the committed artifacts. Record this in the revision history of `RESEARCH_PLAN.md`, so reviewers can tell "interactive original" counts from "reproducible re-run" counts. [src: pitfalls]

Committed notebooks also need outputs. In env_embedding_explorer, prototyping as Python scripts led to notebooks committed with empty output cells. The `/synthesize` skill reads notebook outputs to extract results. The `/submit` reviewer checks them to verify claims. Human readers use them to follow the analysis without rerunning it. Empty notebooks fail all three uses. The fix is to execute notebooks before committing, with `jupyter nbconvert --to notebook --execute --inplace` or Restart & Run All in JupyterHub. Where expensive steps such as uniform manifold approximation and projection (UMAP) were precomputed, the notebook should load cached results and check that the file exists before recomputing. [src: pitfalls]

- In aromatic_catabolism_network, using `NotebookEdit` to replace a code cell can produce a cell without the required `outputs` and `execution_count` fields. `jupyter nbconvert --execute` then fails with `NotebookValidationError: 'outputs' is a required property`. [src: pitfalls] The fix is to loop over code cells and set `outputs` to an empty list and `execution_count` to None where they are missing. [src: pitfalls]
- In metal_specificity, reusing generic names such as `odds, p = stats.fisher_exact(table)` across sequential tests lets the second test overwrite the first. A later summary cell then prints wrong values under wrong labels. [src: pitfalls] The fix is a descriptive variable name for each test. [src: pitfalls]

### Shared checkouts and branch safety

Two agent sessions in one clone share a single `.git` directory and working tree. A `git checkout` in one session makes branch-specific files vanish from the other's tree, and later commits land on whatever branch HEAD points to. The observed case came from ibd_phage_targeting NB00 work on 2026-04-24. A second `claude` process (PID 22230) ran `git checkout projects/plant_microbiome_ecotypes` during a long `jupyter nbconvert --execute` run. The first session's next commit landed on the plant-microbiome branch. The user then saw `README.md` and `RESEARCH_PLAN.md` "missing" from `projects/ibd_phage_targeting/`. Both files were still safe in git on the ibd branch. The report says a file that seems to be missing right after the agent committed it is almost always a wrong-branch commit or a background checkout, not a real deletion. [src: pitfalls]

The recommended defences are:
- Capture the intended branch at session start. Run `git branch --show-current` before every commit, and investigate if the branch differs. [src: pitfalls]
- Give each session its own git worktree. Each worktree has its own `HEAD` and working-tree state but shares one object store, so a checkout in one does not affect another. [src: pitfalls]
- To recover from a wrong-branch commit, cherry-pick it onto the correct branch, then reset the stray branch with `git branch -f <stray> origin/<stray>`. Nothing is lost as long as the stranded commit is recoverable through `git reflog`. Push the corrected branch immediately. [src: pitfalls]

### Project layout and skill conventions

In cofitness_coinheritance, computed phi coefficients and summary tables went into `data/results/`. The BERIL pattern in `PROJECT.md` keeps all data files flat in `data/`. Subdirectories are only for extracted data categories, such as `data/cofit/` and `data/genome_cluster_matrices/`. The report calls `data/results/` non-standard. [src: pitfalls]

The same project showed a conflict in the `/synthesize` skill. The skill told the agent to write Key Findings, Interpretation and Literature Context into `README.md`. The observatory instead uses three files: README as a concise overview with links, RESEARCH_PLAN for hypothesis and approach, and REPORT for full findings. The `essential_genome` project is the canonical example. [src: pitfalls] The corrected workflow has these parts:
- `/synthesize` writes `REPORT.md` with Key Findings, Results, Interpretation, Literature Context, Limitations, Future Directions, Visualizations and Data Files. [src: pitfalls]
- `README.md` stays short, with a Status line, an Overview paragraph and Quick Links to RESEARCH_PLAN, REPORT and references. It also carries metadata for Data Sources, Structure, Reproduction, Dependencies and Authors. [src: pitfalls]

### Environment and tooling failures

- **Broken symlink on JupyterHub:** The `ecotype_analysis/data` directory was a symlink to a local Mac path under `/Users/paramvirdehal/...`. [src: pitfalls] That path does not exist on JupyterHub. There, `os.makedirs(path, exist_ok=True)` raises `FileExistsError`, because the symlink exists but its target does not. [src: pitfalls] The report's fix is to remove a broken symlink with `os.remove` before creating the directory. The alternative is to avoid committing symlinks, using relative paths and a `.gitignore` for data directories. [src: pitfalls]
- **Nested REVIEW.md:** In fitness_effects_conservation, the `/submit` reviewer subprocess can resolve `projects/{id}/` against its own working directory instead of the repository root. `REVIEW.md` then ends up at `projects/{id}/projects/{id}/REVIEW.md`. [src: pitfalls]
- **Codex CLI in a sandbox:** `codex exec` in a restricted sandbox can fail with DNS or connection errors, for example `chatgpt.com` resolution failures, because network egress is disabled. [src: pitfalls] The fix is to run it with network-enabled permissions and first try a minimal smoke test, `codex exec "Reply with exactly: ok"`. If that works, rerun the full reviewer command. [src: pitfalls]
- **Long inline prompts:** A long system prompt passed inline, for example through large shell substitutions, can make `codex exec` unstable or intermittently failing. [src: pitfalls] A compact prompt that says to read `.claude/reviewer/SYSTEM_PROMPT.md` and write to `projects/{id}/REVIEW.md` has been more reliable in BERIL submit workflows. [src: pitfalls]
- **Claude Code 2.1.47 output loss:** In this version, running `claude -p` in the foreground, or backgrounded with `wait`, in the Bash tool suppresses all output. This includes `echo` lines before the call. [src: pitfalls] The process still produces correct output, but Bash discards it. The report says this worked in 2.1.45. [src: pitfalls] The workaround is to launch `claude -p` in the background with file redirection, return at once, and read the file in a separate Bash call. [src: pitfalls] Do not `wait` on the PID, because that triggers the same suppression. [src: pitfalls]

## Project-specific analysis design pitfalls

Three projects, enigma_contamination_functional_potential, aromatic_catabolism_network and cf_formulation_design, each contribute analysis-design pitfalls with proposed fixes. The report presents these fixes as recommendations. [src: pitfalls]

### enigma_contamination_functional_potential

**Strict and relaxed features must be built independently.** In NB02, setting `feats_relaxed = feats_strict.copy()` made the strict and relaxed downstream outputs numerically identical. That invalidates the mapping-mode sensitivity conclusions, because the two modes are no longer independently constructed. The report proposes precomputing clade-level annotation counts once on the union of clades, then aggregating them separately per mode. [src: pitfalls]

**Genus-level aggregation in Spark can stall.** Running separate heavy Spark joins and aggregations over `eggnog_mapper_annotations` for each mapping mode can stall notebooks on large tables. The proposed fix is to precompute per-clade totals (`total_ann`, defense, mobilome, metabolism). Genus-level strict and relaxed fractions are then derived with pandas on that clade table, which keeps the modes independent and cuts duplicate Spark work. [src: pitfalls] See [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

**Genus-only taxonomy blocks a species/strain bridge.** ENIGMA taxonomy in `ddt_brick0000454` currently contains only Domain through Genus levels. A species-level bridge attempted on it can fail, or silently reuse genus-level mappings while appearing higher resolution. The report advises checking the available taxonomy levels first. If species or strain labels are absent, it offers two options. One is an explicit species-proxy mode using unique genus-to-single-GTDB-clade mappings, with the mapped-coverage loss reported. The other is to switch to sources that support species/strain resolution, namely metagenomes or an ASV reclassification pipeline. [src: pitfalls] See also [[entities/enigma]].

**FDR correction can miss p-value columns.** Correction that targets only columns ending in `_p` misses columns such as `adj_cov_p_contamination` and `adj_frac_p_contamination`. The report recommends detecting p-value columns by a substring pattern that excludes derived q-value columns, or by an explicit allowlist, before BH-FDR correction. [src: pitfalls]

**Bootstrap confidence intervals can dominate runtime.** In NB03, bootstrap confidence intervals (CIs) across several outcomes and model families can slow the notebook noticeably if bootstrap counts are too high. The report recommends moderate sizes such as 250-400, fixed seeds, and CI estimation restricted to key coefficients or endpoints. [src: pitfalls]

### aromatic_catabolism_network

**Keyword-based gene categorization is fragile.** Matching keywords in RAST function descriptions misclassified enzymes with non-obvious names. ACIAD1710 is 4-carboxymuconolactone decarboxylase (EC 4.1.1.44), a core pca pathway enzyme. It was classified as "Other" because the keyword list included "muconate" but not "muconolactone". Co-fitness analysis correctly recovered pcaC, with r=0.978 with the Aromatic pathway. The report recommends using keywords as an initial pass and validating them with co-fitness correlations. It also recommends testing classifiers against known category members and adding missing synonyms. [src: pitfalls] See [[concepts/construction-and-validity-of-cofitness-gene-groups]].

### cf_formulation_design

**Two PROTECT Gold tables are identical.** In the PROTECT Gold tables, `fact_pairwise_interaction` and `fact_carbon_utilization` contain identical values (correlation = 1.0, mean difference = 0.0). Endpoint OD data do not capture co-culture metabolic interactions. Only the RFU-based competition assay provides pairwise interaction effects. Per-substrate co-culture analysis is therefore impossible from endpoint OD data. NB08 found this and pivoted to using only the RFU-based competition assay. [src: pitfalls]

**Codon usage bias is confounded by GC content.** Cross-species comparisons of codon usage bias (CUB), such as PA versus commensals, are confounded by GC content variation of 31–73%. The report states that organisms with extreme GC composition have inflated CUB scores regardless of growth optimization. It holds that CUB is meaningful only within species or across species with similar GC content. For cross-species growth rate comparisons, it recommends lab growth data as ground truth. [src: pitfalls]

**PA14 is not representative of CF lung PA.** PA14 (ExoU+, Pel-only, ladS mutant) represents <5% of CF PA isolates by virulence genotype. CF PA is 94% ExoS+ and 92% Pel+Psl+ (PAO1-like). Inhibition assays using PA14 therefore test the formulation against a minority variant. The report recommends validating PA14-based results against ExoS+ strains before generalizing to CF. One result limits this concern. Amino acid catabolism is reported as identical across ExoU+ and ExoS+ strains, with no FDR-significant differences. The competitive exclusion mechanism should therefore transfer, but the report says direct validation is needed. [src: pitfalls]

**GenomeDepot species filtering needs a taxon join.** In `protect_genomedepot`, `browser_genome` has no `species` column, so filtering by species requires joining through `browser_taxon`. The join runs from `browser_gene_sampled.genome_id` to `browser_genome.id`, then from `browser_genome.taxon_id` to `browser_taxon.id`. This database uses `browser_gene_sampled` rather than `browser_gene`, as the report's per-database pitfalls state. [src: pitfalls] See [[concepts/join-key-validity-and-identifier-format-mismatches]].

**Psl operon genes are under-annotated by name.** In the GenomeDepot-based databases `protect_genomedepot` and `phagefoundry_paeruginosa_genome_browser`, pslA-pslO are rarely annotated with canonical gene names. Only the PAO1 reference genome has them. The pangenome `bakta_annotations` has better coverage, but pslA, pslG and pslK are still sparse. The report recommends KEGG orthologs K20997–K21005 via `eggnog_mapper_annotations` for reliable psl detection, giving ~95% prevalence versus <1% by gene name alone. [src: pitfalls]

## Other collections: PhageFoundry, structure, sequence and chemistry databases

The pitfalls for these collections include split databases, missing annotations, string-typed numbers, very large tables and empty or partial tables. [src: pitfalls]

### PhageFoundry ([[entities/phagefoundry]])

PhageFoundry data is split across two database types. GenomeDepot browser databases are described with the pattern phagefoundry_{species}_genome_browser_genomedepot, but the database names vary: of the four browsers the report lists, three omit the _genomedepot suffix. They hold genome annotations only (eggNOG, COG and Pfam) in browser_* tables, with 10+ tables each. The phagefoundry_strain_modelling database holds experimental phage-host interaction data and an ML model in 18 tables, including organism, interaction and feature. Exploring only the GenomeDepot databases can lead to the false conclusion that PhageFoundry has no experimental data. The strain modelling database holds the experimental results associated with Gaborieau et al. 2024 in Nature Microbiology. The report therefore advises checking all databases that share a project prefix. [src: pitfalls]

The report lists five PhageFoundry databases: phagefoundry_acinetobacter_genome_browser, phagefoundry_klebsiella_genome_browser_genomedepot, phagefoundry_paeruginosa_genome_browser, phagefoundry_pviridiflava_genome_browser and phagefoundry_strain_modelling. The four genome browsers share the GenomeDepot schema. The strain_modelling database is separate and has its own schema, described above and under the schema traps below. No unified table exists, so a cross-species query must run the same SQL once per database. [src: pitfalls]

Schema traps:
- The strainmodelling_gene table has 933K genes but only locus_tag and protein_seq columns. It has no gene_name, product or functional annotation, so genes cannot be searched by name. [src: pitfalls]
- The workaround is the strainmodelling_feature and strainmodelling_protein_family tables. They link gene clusters to ML model features with SHAP importance scores. [src: pitfalls]
- The GenomeDepot browser_protein_cog_classes table uses cog_class_id, not cogclass_id. The report advises running DESCRIBE before filtering. [src: pitfalls]
- protect_genomedepot uses sampled variants (browser_gene_sampled, browser_annotation_sampled). Queries should use those, not the un-suffixed names. [src: pitfalls]

### kbase_genomes

Identifiers and table size are the main traps. All primary keys are CDM UUIDs. External gene IDs (identifiers) map to internal IDs through name.name and name.entity_id. There is no direct genome_id column. Genomes use contig_collection_id and can be cross-referenced through name or gtdb_taxon_id. Length, start, end, gc_content and coordinate columns are STRING and need casting before comparison. The feature, encoded_feature and *_x_* junction tables each have about 1B rows, so they should never be scanned without a key filter. The protein table is deduplicated, with 253M unique sequences for about 1B features, so many features share one protein_id. [src: pitfalls] See also [[concepts/join-key-validity-and-identifier-format-mismatches]] and [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

### kbase_msd_biochemistry

The reaction table cannot be reached by EC number, and many ID and value fields need care.
- The reaction table has no EC-number column, and no EC-to-reaction mapping exists in the Lakehouse. The report suggests bridging through eggNOG KEGG_ko or KEGG_Reaction to reaction.abbreviation, or using GapMind pathways for pathway-level work. [src: pitfalls]
- reaction.abbreviation holds KEGG R-numbers for only about 80% of reactions (44,904 / 56,012). The other 20% have no external ID. [src: pitfalls]
- ModelSEED IDs use a prefix-colon form, such as seed.reaction:rxn00001 and seed.compound:cpd00001, not bare rxnNNNNN. [src: pitfalls]
- reaction_similarity has about 671M rows and should always be filtered by reaction_1 or reaction_2. [src: pitfalls]
- deltag has extreme outliers. The report suggests a bound such as deltag > -10000000 for aggregations. [src: pitfalls]
- Many molecule rows lack SMILES or InChIKey, so use LEFT JOIN to structure, not INNER JOIN. [src: pitfalls]
- BiGG_Reaction appears in eggNOG annotations but not in ModelSEED tables, so no biochemistry-side BiGG mapping exists. [src: pitfalls]

### Structure collections

**kescience_alphafold.**
- The UniRef100-to-UniProt join requires stripping the UniRef100_ prefix. This is a per-row string operation, so the report suggests a materialized mapping table for large joins. [src: pitfalls]
- About 9% of entries have MSA depth below 30. The report describes these as low-confidence predictions and advises filtering by msa_depth. [src: pitfalls]
- All entries are model version v6, so model_version currently does not vary. [src: pitfalls]
- Coverage is UniProt-only. Proteins absent from UniProt have no entry. [src: pitfalls]
- pLDDT per-residue confidence is in the structure files, not in this metadata. [src: pitfalls]

**kescience_pdb.**
- r_work and r_free are NULL for non-X-ray methods (EM, NMR), and resolution is NULL for NMR. Apply method-specific filters before averaging. [src: pitfalls]
- pdb_uniprot_mapping.pdb_beg and pdb_end are STRING and can be the literal string "None" for unmapped regions. Filter or coerce before casting. [src: pitfalls]
- pdb_entries.organism reflects only the first polymer entity, so multi-organism complexes look single-organism. [src: pitfalls]
- SIFTS coverage is SwissProt/TrEMBL only, so some chains have no UniProt mapping. [src: pitfalls]
- pdb_uniprot_mapping gives chain-level data. pdb_entries has one row per entry. [src: pitfalls]

**kescience_structural_biology.**
- All four tables start empty and grow with Phenix agent usage. Cross-project queries return nothing until projects accumulate. [src: pitfalls]
- In refinement_cycles, the X-ray metrics (r_work, r_free, r_gap) are NULL for cryo-EM rows. map_model_cc is NULL for X-ray rows. Filter by method first. [src: pitfalls]
- parameters_json is a STRING holding JSON, so inner fields need JSON parsing functions. [src: pitfalls]

### kescience_paperblast ([[entities/paperblast]])

Several columns are strings, and some fields are unreliable.
- year is a STRING. Use CAST(year AS INT) for comparisons or ordering. [src: pitfalls]
- protein_length in curatedgene and uniq is a STRING. Cast it for numeric operations. [src: pitfalls]
- genepaper.isOpen is mostly NULL, so do not use it to find open-access papers. [src: pitfalls]
- genepaper has about 3.2M rows. Filter by geneId or pmId instead of scanning it. [src: pitfalls]
- geneId spans RefSeq NP_*, UniProt-ish WP_*, VIMSS and other namespaces. Cross-namespace queries must go through seqtoduplicate. [src: pitfalls]
- snippet.snippet is raw PMC text with formatting artifacts and partial sentences. Do not display it unfiltered. [src: pitfalls]

### Other collections

- **enigma_coral** ([[entities/enigma]]): the prefixes follow a strict scheme. sdt_* hold scientific data, ddt_* hold numerical bricks or arrays, and sys_* hold system or metadata and should not be queried for biology. [src: pitfalls] ddt_brick* columns are non-tabular arrays, so standard SQL projections may fail. [src: pitfalls] Many tables timed out during ingest introspection, so schemas may be partial. Confirm with DESCRIBE EXTENDED. [src: pitfalls]
- **kbase_uniref50, kbase_uniref90 and kbase_uniref100**: these are partial or sample datasets, not full UniRef releases, so completeness cannot be assumed for cluster lookups. [src: pitfalls]
- **planetmicrobe_planetmicrobe and planetmicrobe_planetmicrobe_raw**: the project and library tables are empty (count=0), so joins through them return nothing. [src: pitfalls] The _raw database mirrors the curated one structurally, so pick one explicitly for each query. [src: pitfalls]

## Caveats and Open Work

- The Crohn's-disease results are one project's. The report flagged rebuilding Pillar 1 on a functional feature matrix as future work and did not perform it. [src: pitfalls]
- The Tier-A shrinkage from 33 to 3 depends on the independent evidence stream used in that project. [src: pitfalls]
- BROADCAST gave only an 8% improvement there. [src: pitfalls]
- The report proposes validating PA14-based assay results against ExoS+ strains before generalizing to CF. [src: pitfalls]
- Species/strain resolution for the ENIGMA bridge may need metagenomes or an ASV reclassification pipeline. [src: pitfalls]

## Slots Into

- [[concepts/join-key-validity-and-identifier-format-mismatches]]: truncated taxonomy keys, prefix mismatches and boolean taxid strings gave zero-row joins. [src: pitfalls]
- [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]]: disjoint sub-studies and cluster-then-test leakage in the CD analysis. [src: pitfalls]
- [[concepts/lakehouse-namespace-migration-tenancy-and-authentication]]: dotted Iceberg addressing and tenant names that differ from database prefixes. [src: pitfalls]
- [[concepts/notebook-provenance-and-session-isolation-in-agent-assisted-analysis]]: uncommitted REPL code and shared-checkout commit redirection. [src: pitfalls]
- [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]]: driver result-size and memory limits, and kernel idle timeouts. [src: pitfalls]
- [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]]: strain-name collisions and legacy taxon names. [src: pitfalls]
- [[concepts/annotation-and-environmental-metadata-table-gaps-in-the-data-lakehouse]]: the 28.4% embedding coverage and the Unknown environment labels. [src: pitfalls]
