---
type: "Dataset"
description: "Strain database whose environment categories were approximated by a rule-based classifier for comparing AMR burden."
sources: ["summaries/amr_strain_variation__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/berdl_data_atlas__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
aliases: ["BacDive metabolite_utilization", "Bacterial Diversity Metadatabase", "kescience_bacdive"]
---
# BacDive

BacDive (Bacterial Diversity Metadatabase; KBase Data Lakehouse collection `kescience_bacdive`) is a strain database. The Data Lakehouse inventory lists 97,334 BacDive strain phenotype profiles. [src: berdl_data_atlas] In the amr_strain_variation report, a rule-based classifier approximated BacDive environment categories to compare antimicrobial-resistance burden. [src: amr_strain_variation] Other projects used BacDive to test genome-based metal tolerance predictions and to cross-validate plant association and GapMind predictions. Its coverage is partial and biased toward culturable, well-studied strains. [src: bacdive_metal_validation, bacdive_phenotype_metal_tolerance] Several reports also document schema and join pitfalls.

## Key facts

- The `kescience_bacdive` `strain` table supplies 97K curated strain phenotype profiles. [src: berdl_data_atlas] The Data Lakehouse atlas report recommends it for organismal traits, with `kescience_webofmicrobes` for carbon utilization, joined via `ncbi_taxon_id`. [src: berdl_data_atlas] See [[entities/web-of-microbes]] and [[entities/kbase-data-lakehouse]].
- Tables used across projects include strain, physiology, metabolite_utilization, enzyme, isolation, taxonomy and sequence_info. [src: bacdive_phenotype_metal_tolerance] Another project also used culture_condition. [src: lanthanide_methylotrophy_atlas] P4-D1 phenotype anchoring used sequence_info, strain, metabolite_utilization, physiology and enzyme. [src: gene_function_ecological_agora] The FW300-N2E3 analysis used metabolite_utilization, strain and taxonomy. [src: fw300_metabolic_consistency] The metal_cross_resistance report used the strain and isolation tables for isolation environment validation metadata. [src: metal_cross_resistance] The plant microbiome report used isolation, sequence_info and metabolite_utilization for strain-level isolation source and metabolic phenotypes. [src: plant_microbiome_ecotypes]

## Schema and join pitfalls

- `metabolite_utilization.utilization` has four values: `+` (can utilize), `-` (cannot utilize), `produced` (organism produces it) and `+/-` (variable or ambiguous). [src: pitfalls] Treating it as binary inflates counts: for P. fluorescens, indole has 60 produced entries and only 1 actual utilization test. [src: pitfalls] Computing species-level percent positive without excluding produced and `+/-` entries gives incorrect rates. [src: pitfalls]
- The recommended method divides positive tests by the total of explicit positive and negative tests, excluding produced and ambiguous entries. [src: pitfalls] The pitfalls digest also recommends tracking positive, negative, produced and ambiguous categories separately. [src: pitfalls]
- In plant_microbiome_ecotypes, `sequence_info.bacdive_id` is INT but `isolation.bacdive_id` is STRING. [src: pitfalls] A direct join returns zero rows because Spark does not implicitly cast INT/STRING keys. [src: pitfalls] The fix is to cast `sequence_info.bacdive_id` to STRING in cross-table joins. [src: pitfalls]
- Taxonomy columns use `tax_class` and `tax_order` rather than the SQL (structured query language) reserved words class and order. [src: pitfalls]
- BacDive `sequence_info.accession` is `GCA_*`, while pangenome `genome_id` uses `GB_GCA_*` or `RS_GCF_*`, so joins need prefix matching or stripping. [src: pitfalls]
- NCBI taxid linking to the Fitness Browser is species-level, not strain-level, which creates many-to-one ambiguity. [src: pitfalls]
- Physiology fields are sparse (Gram stain ~15K/97K, oxygen ~23K/97K), so `IS NOT NULL` filters are usually required. [src: pitfalls]
- The metabolite test panel is biased toward trehalose, arginine and glucose, so frequency-based ranking is misleading. [src: pitfalls]

## Linking BacDive to pangenomes

The reports give different match counts, and they use different matched sets.

- The bacdive_metal_validation report linked 42,227 strains (43.4% of 97,334) to metal tolerance scores across 6,426 unique GTDB species. [src: bacdive_metal_validation] The discoveries digest repeats this, describing exact matching plus GTDB suffix removal. [src: discoveries] Of these strains, 25,089 have isolation source metadata. [src: bacdive_metal_validation] The pitfalls digest breaks the coverage down: direct species-name matching captures 34.5% of strains [src: pitfalls], and stripping GTDB suffixes for base-name matching adds another 8.9% for 43.4% total. [src: pitfalls] It says the remaining 56.6% are different species concepts or genera absent from GTDB r214. [src: pitfalls]
- The bacdive_phenotype_metal_tolerance report matched 37,368 strains (38.4%) to pangenome and metal score, covering 5,647 unique GTDB species, from a bridge of 97,334 strains. [src: bacdive_phenotype_metal_tolerance] Its bridge file holds all strains, matched or not. [src: bacdive_phenotype_metal_tolerance] A second file holds the 37,368 matched strains. [src: bacdive_phenotype_metal_tolerance] The bridge uses species name matching. [src: bacdive_phenotype_metal_tolerance]
- The discoveries digest attributes the 56.6% of unmatched strains to GTDB species boundaries differing from LPSN/DSMZ taxonomy. [src: discoveries] It says the bridge allows cross-referencing without Spark queries. [src: discoveries]
- In the gene_function_ecological_agora audit of 18,989 species, BacDive phenotype tables with a GCF→GCA fallback covered 32% (6,066 species). All matched species had metabolite, physiology and enzyme rows. [src: gene_function_ecological_agora] The discoveries digest also gives 32%. [src: discoveries] This phenotype anchor therefore covers only 32% of atlas species. [src: gene_function_ecological_agora]
- NB24 tabulated phenotypes for those 6,066 species representatives. [src: gene_function_ecological_agora] The Mycobacteriaceae set had n=318 BacDive species. [src: gene_function_ecological_agora] Cyanobacteriia had only n=4 species, too thin for anchoring. [src: gene_function_ecological_agora]
- BacDive expansion added zero Bacillota_B genomes to the deep-clay anchor in the bacillota_b_subsurface_accessory run. That anchor came almost entirely from ncbi_env keyword search. [src: bacillota_b_subsurface_accessory]

See [[concepts/coverage-and-bias-in-linking-strain-phenotype-databases-to-pangenomes]].

## Plant association and GapMind cross-validation

BacDive isolation records identified 2,482 plant strains but yielded 0 new upgrades in the plant-association census. The report reads this as complete overlap with ncbi_env for the plant-associated genome set. BacDive metabolite utilization cross-validated GapMind predictions at 83.1% consistency, which the report interprets as confirming that pathway completeness scores are reliable. [src: plant_microbiome_ecotypes] See [[entities/gapmind]].

## Metal tolerance validation

Results are mixed, and the strongest one comes from only 10 strains. [src: discoveries, metal_cross_resistance]

- Bacteria isolated from heavy metal contamination sites scored a full standard deviation above the environmental baseline (Cohen's d = +1.00, Mann-Whitney p=0.006, n=10). [src: discoveries] The effect ranked heavy metal (+1.00) > waste/sludge (+0.57) > all contamination (+0.43) > industrial (+0.20). [src: discoveries]
- Host-associated isolates (n=12,086) scored slightly higher than environmental ones: median 0.194, mean 0.201, Cohen's d +0.14, p<0.0001. [src: bacdive_metal_validation] This contradicts the expectation that host niches have lower metal exposure. [src: discoveries]
- In metal_cross_resistance, multi-metal tolerance scores did not correlate with BacDive isolation from metal environments at the Fitness Browser species scale (Spearman rho ~ -0.02, p > 0.8). [src: metal_cross_resistance] That validation set excluded 2 organisms without tier data (azobra, BFirm). [src: metal_cross_resistance] It also collapsed multiple Fitness Browser strains of a species to one entry, such as 5 P. fluorescens strains sharing one BacDive pool. [src: metal_cross_resistance] After matching and collapsing, the effective sample size was 20 independent species, which the report considers far too small for a meaningful correlation test. [src: metal_cross_resistance] Matching used genus+species substring search, which is imprecise for genus-only identifications such as Acidovorax sp., so fuzzy matches need caution. [src: metal_cross_resistance]
- Only 24 BacDive metal utilization test records (iron, manganese, arsenate, chromate, cobalt, zinc) matched strains with metal tolerance scores. [src: bacdive_metal_validation] The report suggests the BacDive API (application programming interface) may hold further metal tests, such as MIC data, not in the current metabolite_utilization table. [src: bacdive_metal_validation]

See [[concepts/isolation-environment-validation-of-genome-predicted-metal-tolerance]].

## Phenotypes as metal tolerance predictors

The bacdive_phenotype_metal_tolerance report calls its work the first large-scale test of BacDive phenotypes as metal tolerance predictors. It covered 5,647 species and 10 phenotype features, cross-referenced to Metal Fitness Atlas scores. [src: bacdive_phenotype_metal_tolerance] See [[entities/metal-fitness-atlas]].

Classical phenotypes captured real signal (R²=0.16 alone, 7/10 significant after false discovery rate correction). They were entirely phylogenetically confounded, and adding them to a taxonomy-based model gave no improvement (delta R²=-0.009). Genome metal-resistance gene count was the true predictor (full model R²=0.63). [src: discoveries] Testing is biased toward well-studied organisms such as Pseudomonas and E. coli, and poorly studied species have sparse data. [src: bacdive_phenotype_metal_tolerance] See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].

## Metabolite utilization

- In BacDive, 0/52 Pseudomonas fluorescens strains could use tryptophan as a carbon source, although FW300-N2E3 shows tryptophan production, fitness and biosynthesis evidence. [src: discoveries]
- In the FW300-N2E3 comparison, 8/58 (14%) Web of Microbes metabolites matched BacDive P. fluorescens utilization data. [src: fw300_metabolic_consistency] BacDive was the only variable component of concordance, with 3/7 = 43% of matched metabolites utilized. [src: fw300_metabolic_consistency] The summary file has 83 rows. [src: fw300_metabolic_consistency]
- Counts use per-strain consensus, a majority vote among duplicate records per strain. [src: fw300_metabolic_consistency] Compound coverage varies from 1 to 51 strains, and raw record counts can be higher. [src: fw300_metabolic_consistency] Strain-level variation, such as trehalose at 1/6 positive, means the species consensus may not reflect FW300-N2E3. [src: fw300_metabolic_consistency]
- BacDive aggregates P. fluorescens strains across a broad GTDB clade, Pseudomonas_E fluorescens_E. [src: fw300_metabolic_consistency]
- The lanthanide_methylotrophy_atlas report found no lanthanide or methanol coverage in BacDive metabolite_utilization. [src: lanthanide_methylotrophy_atlas]

See [[concepts/reliability-of-species-level-bacdive-consensus-phenotypes]] and [[concepts/cross-database-concordance-of-metabolite-evidence]].

## Environment classification for AMR

A BacDive-approximating classifier assigned environments to 35% of species (459/1,307), against 91% (1,190/1,307) for the NCBI keyword classifier. The bridge table has 1,307 rows. Both classifiers are approximate, and the report says dedicated metadata curation would improve ecotype analyses. [src: amr_strain_variation] See [[concepts/amr-ecotypes-and-environmental-association]].

## Caveats and pending work

- BacDive represents culturable, described strains, so metal-tolerant extremophiles may be under-represented. [src: bacdive_metal_validation]
- The BacDive geographic niche-breadth analysis (NB09) in comprehensive_metal_ecology is unfinished. It would use the isolation, strain and taxonomy tables. [src: comprehensive_metal_ecology] Schema discovery is complete, but the country-count aggregation and PGLS (phylogenetic generalized least squares) have not run. [src: comprehensive_metal_ecology] The report proposes it as a fully independent, non-16S-derived niche-breadth replication. [src: comprehensive_metal_ecology]
