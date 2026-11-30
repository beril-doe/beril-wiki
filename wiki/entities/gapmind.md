---
type: "Method"
description: "Pathway-completeness predictor for about 80 carbon and amino acid catabolic and biosynthetic pathways."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
aliases: ["GapMind carbon pathways", "GapMind pathway analysis", "GapMind pathway completeness", "GapMind pathways", "gapmind_pathways"]
---
# GapMind

GapMind is a pathway-completeness predictor for about 80 carbon and amino acid catabolic and biosynthetic pathways. [src: annotation_gap_discovery, cf_formulation_design] Across the reports here it served as a genome-based check on gapfilling, a tool for comparing commensals with Pseudomonas aeruginosa, and a measure of biosynthetic self-sufficiency. Its predictions are computational, and its scope is limited, so the evidence is useful but needs the caveats below. One report found core-level scoring too stringent for broad taxonomic comparisons, and another warns that 80-pathway resolution may be too coarse for metabolic complementarity analysis. [src: plant_microbiome_ecotypes] See [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

## Key facts

- The kbase_ke_pangenome collection's gapmind_pathways and genome tables hold pathway completeness predictions: 305M predictions across 293K genomes. [src: essential_metabolome] See [[entities/kbase-ke-pangenome]].
- GapMind covers ~80 carbon and amino acid pathways, not full metabolism, so many gapfilled reactions fall outside its coverage. [src: annotation_gap_discovery]
- GapMind covers 80 pathways: 18 amino acid biosynthesis and 62 carbon utilization. [src: pathway_capability_dependency] It covers amino acid biosynthesis and carbon utilization but not all metabolic functions. [src: functional_dark_matter]
- Several reports draw on kbase_ke_pangenome.gapmind_pathways (305M rows). [src: pathway_capability_dependency, metabolic_capability_dependency, nmdc_community_metabolic_ecology] One report derived a per-genome table of 23,424,480 rows (genome_id, species, pathway, best_score, is_complete) and a per-species table of 27,690 rows. [src: metabolic_capability_dependency] Another report spans 27,690 GTDB species × 80 pathways. [src: nmdc_community_metabolic_ecology] The webofmicrobes_explorer report used the pangenome and gapmind_pathways tables of kbase_ke_pangenome for species clade counts and pathway predictions. [src: webofmicrobes_explorer]
- The available data report pathway step counts rather than individual step identities. [src: annotation_gap_discovery]
- Predictions are computational, not experimental. [src: essential_metabolome] The dataset may miss organisms with divergent metabolic genes. [src: essential_metabolome] Non-canonical or poorly characterized pathways are not detected. [src: essential_metabolome]
- The functional dark matter analysis does not capture dark genes with signaling, regulatory, or structural roles. [src: functional_dark_matter] It identifies organism-level co-occurrence of gaps and dark genes, not direct gene-to-step enzyme assignments. [src: functional_dark_matter]

## Table structure and query pitfalls

See [[concepts/join-key-validity-and-identifier-format-mismatches]] and [[entities/kbase-data-lakehouse]].

- The table is genome-level, with one row per genome-pathway pair. The pitfalls digest specifies MAX(score_simplified) grouped by clade_name and pathway for species-level aggregation. [src: pitfalls] GapMind has exactly 80 pathways, and each genome-pathway pair has multiple rows, one per step or component. [src: pitfalls] The correct approach takes the best score per genome-pathway pair before aggregating to species. [src: pitfalls]
- With sequence_scope = 'core', score_simplified holds only 0.0 (incomplete) or 1.0 (complete), not a continuous confidence score. [src: pitfalls] Core-level scoring is too stringent for genus-level or cross-species comparisons. [src: pitfalls] The pitfalls report recommends max-aggregation at the genus level instead of core-level scoring. [src: pitfalls] In plant_microbiome_ecotypes it gave 0% completeness across all compartments in broad taxonomic comparisons. [src: pitfalls, plant_microbiome_ecotypes] That report leaves the core-level threshold as an open question. [src: plant_microbiome_ecotypes]
- Score categories are complete, likely_complete, steps_missing_low, steps_missing_medium and not_present, not a binary present flag. [src: pitfalls] In pangenome_pathway_geography, searching for a nonexistent 'present' category counted exactly 80 pathways for every species with 0% present. [src: pitfalls]
- clade_name stores the full gtdb_species_clade_id with the representative genome accession suffix, not the short GTDB_species name. [src: pitfalls] In nmdc_community_metabolic_ecology, joining to a view built from GTDB_species returned 0 rows. [src: pitfalls]
- metabolic_category stores 'aa' and 'carbon'. [src: pitfalls] Filtering on 'amino_acid' returns 0 rows. [src: pitfalls]
- GapMind genome IDs omit the GTDB RS_ or GB_ prefix used by the pangenome genome table. [src: pitfalls] A direct equality match returns zero rows. [src: pitfalls] The digest recommends stripping the prefix or using a fallback chain. [src: pitfalls] Its code tries the original ID, then the stripped ID, then an accession substring. [src: pitfalls]

## Plant microbiome use

In plant_microbiome_ecotypes, all 69 genera in 348 soil/rhizosphere samples had GapMind data across 80 pathways. BacDive metabolite utilization cross-validated GapMind predictions at 83.1% consistency, which the report reads as confirming that the pathway completeness scores are reliable. The NB06 complementarity analysis used max-aggregated species-to-genus GapMind scores, which inflated Cohen's d to -7.54. The report warns that the 80-pathway resolution may be too coarse for metabolic complementarity analysis. [src: plant_microbiome_ecotypes]

## Gapfilling and annotation gaps

Of 104 GapMind-gapfill pathway pairings, GapMind partially corroborated the gapfilling results. It marked pathways incomplete (not_present or steps_missing) for many of the same carbon sources where ModelSEED required gapfilling. Exact concordance was limited by the step-count granularity. [src: annotation_gap_discovery] See [[summaries/annotation_gap_discovery__REPORT]] and [[concepts/metabolic-pathway-gap-filling-by-unannotated-genes]].

In functional dark matter work, 305M GapMind rows filtered to 44 Fitness Browser-linked species gave 1,256 organism-pathway pairs. In these pairs, dark genes with strong fitness effects co-occur with nearly complete pathways scored steps_missing_low. Carbon source utilization pathways are the most frequently gapped. [src: functional_dark_matter]

## Linking to Web of Microbes metabolites

Linking Web of Microbes (WoM) metabolites to GapMind pathways was blocked in the webofmicrobes_explorer report. GapMind internal pathway names do not contain simple metabolite names, and simple name matching failed. The report says a dedicated pathway-to-metabolite lookup table would enable the link. It proposes building one by mapping each GapMind pathway to its substrate and product metabolites using GapMind documentation. [src: webofmicrobes_explorer]

## Pseudomonas and cystic fibrosis formulation

GapMind carbon pathway analysis of 433 Pseudomonas species (12,732 genomes) found near-complete loss of plant-derived sugar catabolism in the P. aeruginosa group relative to the P. fluorescens/putida group. Of 62 carbon pathways, 43 differ significantly (FDR, false discovery rate, < 0.05). Amino acid catabolism stays near-universal (>99.5%) in both groups. [src: discoveries] See [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism]].

The pseudomonas_carbon_ecology report extracted predictions from the kbase_ke_pangenome collection of the KBase Data Lakehouse, for 12,732 genomes across 433 Pseudomonas species clades defined by GTDB r214. Its data file carbon_pathway_scores.csv has 789,012 rows of genome-level best GapMind scores for 62 carbon pathways. Species-level completeness was the fraction of genomes scoring complete or likely_complete for each pathway. Mean completeness across all species was 0.882. Richness (pathways complete in >50% of genomes) ranged from 27 to 61 with mean = 54.6. The report used standardized GapMind predictions rather than KEGG-based annotations to assess ecological differentiation. It cautions that the 62 carbon pathways (Price et al. 2022) may be too coarse for strain-level niche differences within environmental species. [src: pseudomonas_carbon_ecology]

In the cystic fibrosis (CF) formulation report, GapMind pathway completeness was compared between the 5 core commensals and P. aeruginosa across the pangenome. Six GapMind pathways are complete in at least one core commensal but absent in PA14. Each is carried by only 1–2 of the 5 core species. [src: cf_formulation_design] The discoveries digest lists six carbon sources with 100% completeness in formulation commensals and 0% in PA14: xylitol, myoinositol, xylose, arabinose, fucose and rhamnose. [src: discoveries] See [[concepts/selective-prebiotics-for-commensal-consortia]].

- Seven pathways differ significantly (FDR < 0.05) between lung and non-lung P. aeruginosa. All are carbon source pathways that lung strains are losing. [src: cf_formulation_design]
- Amino acid catabolic pathways are identical between ExoU+ and ExoS+ P. aeruginosa. Score differences are <0.03 on a 1–5 scale, with zero FDR-significant pathways. [src: cf_formulation_design]
- Amino acid pathways are 97.4% conserved across 1,796 lung P. aeruginosa genomes. [src: cf_formulation_design]
- The report used GapMind conservation across 499 pangenome genomes of its 5 core species to test whether isolate profiles generalize between strains. [src: cf_formulation_design] Many GapMind pathways lie outside its 22 tested substrates. [src: cf_formulation_design]
- In an [[entities/neisseria-mucosa]] sensitivity check, the 8-genome clade showed stronger conservation than the 15-genome clade. Amino acid pathways at >95% were 18/18 versus 16/18. [src: cf_formulation_design] Carbon pathways were 37/62 versus 27/62. [src: cf_formulation_design]

## Capability versus fitness

Across 7 Fitness Browser organisms × 23 GapMind pathways, 35.4% were Active Dependencies (complete and fitness-important). 41.0% were Latent Capabilities (complete but fitness-neutral in rich media). 14.9% were Incomplete but Important, and 8.7% were Missing. All Latent Capabilities became fitness-important under condition-specific analysis. [src: discoveries] See [[concepts/metabolic-capability-versus-fitness-dependency]].

A separate report crossed GapMind completeness with RB-TnSeq (random barcode transposon sequencing) fitness data from the Fitness Browser, classifying 161 organism-pathway combinations across 7 model bacteria into four categories. Only 7 of 48 Fitness Browser organisms have GapMind data. That limits Tier 1 to a small set of model organisms whose near-complete core genomes compress the conservation validation signal. Its completeness criterion was a GapMind prediction of completeness in >50% of conspecific genomes. Tier 2 covers 2,810 GTDB species with at least 10 genomes and all 80 pathways. [src: pathway_capability_dependency]

Comparing sequence_scope = 'core' with 'all' reveals which pathways depend on accessory genes. The most accessory-dependent pathways are all amino acid biosynthesis routes. Amino acid pathways consistently show the largest gaps, so their completeness depends on genes not universally present within a species. Carbon pathways tend to show smaller gaps, which the report suggests may reflect carbon catabolism genes being universally present or absent. [src: pathway_capability_dependency]

A related report proposes using GapMind per-step gene assignments instead of SEED proxies, to improve pathway-to-fitness mapping and reduce false positives. In its SEED-based mapping, deoxyribonate and myoinositol had no matching SEED subsystem role descriptions and are absent from all analyses. Full-name phenylalanine and tyrosine also lacked SEED coverage, but the phe and tyr equivalents were included by abbreviation matching. Alanine was excluded for all organisms because fewer than 3 SEED-annotated genes met the minimum coverage. [src: metabolic_capability_dependency] See [[entities/seed-subsystems]].

## Validation against growth and phenotype data

For [[entities/pseudomonas-fluorescens-fw300-n2e3]], GapMind predicted a complete tryptophan biosynthesis pathway. All 13 Web of Microbes (WoM)-produced metabolites mapped to GapMind pathways had complete predictions and showed growth in Fitness Browser experiments. The report reads this as validating GapMind accuracy for that strain. [src: discoveries] The 13 were lactate, valine, alanine, arginine, aspartate, glutamic acid, glycine, phenylalanine, proline, trehalose, tryptophan, malate and lysine. They were 13/58 (22%) of WoM metabolites matched to GapMind predictions. The report regards the perfect concordance as validating GapMind's utility for this organism. It cites Price et al. (2022) for high accuracy against fitness data. It states that GapMind 2024 improved amino acid biosynthesis annotations and that pangenome-level predictions inherit this. The analysis used a 3,200-row table of pathway-genome pairs for the clade and the gapmind_pathways table. [src: fw300_metabolic_consistency] This is a single-strain result.

In preliminary ENIGMA binary-growth prediction, the GapMind pathway-completeness baseline for amino acids and carbon had AUC (area under curve) 0.646, accuracy 78.8% and coverage 24.3%. On 118 testable pairs it reached 96.5% recall and 79% precision, sometimes predicting growth when a pathway is present but unused. About 76% of ENIGMA conditions, including metals, antibiotics, nitrogen and stress, have neither GapMind coverage nor carbon source phenotype training data. The report calls GapMind and a gradient boosted decision tree (GBDT, AUC 0.78 on amino acids) complementary, supporting its hypothesis H2. [src: genotype_to_phenotype_enigma] See [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content]].

## Conservation across organisms

In the essential metabolome analysis, 17 of 18 amino acid biosynthesis pathways are present in all 7 organisms. Serine biosynthesis is the exception, present in 6 of 7 (85.7%). Fumarate and succinate are present in all 7 organisms (87.5%). Acetate, propionate and L-lactate are also among the most widely conserved carbon sources. So are deoxyribose and deoxyribonate and putrescine. The report states that all amino acids can be catabolized. Ethanol and deoxyinosine occur in 6 of 7 organisms (75%). The report reads this pattern as a shared central catabolic capacity. [src: essential_metabolome]

The analysis used the complete and likely_complete categories and may miss partial pathways. [src: essential_metabolome]

## Biosynthetic self-sufficiency in deep clay

The 18-pathway amino acid universe saturates near 18 for most cultivable bacteria, which limits resolution at the upper end. [src: clay_confined_subsurface] See [[concepts/biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation]].

| Comparison | Filter | n (test, baseline) | Means | Cohen's d | p |
|---|---|---|---|---|---|
| anchor_deep vs baseline | unfiltered | 9, 150 | 16.22, 16.66 | −0.17 | 0.153 [src: clay_confined_subsurface] |
| anchor_shallow vs baseline | unfiltered | 30, 150 | 17.87, 16.66 | +0.52 | 0.006 [src: clay_confined_subsurface] |
| anchor_deep vs baseline | CheckM≥80 | 6, 137 | 15.50, 17.14 | −0.84 | 0.009 [src: clay_confined_subsurface] |
| anchor_shallow vs baseline | CheckM≥80 | 30, 137 | 17.87, 17.14 | +0.43 | 0.029 [src: clay_confined_subsurface] |
| anchor_deep vs baseline | within Bacillota_B | 4, 19 | 16.50, 16.79 | −0.13 | 0.073 [src: clay_confined_subsurface] |

Deep-clay completeness is therefore not above baseline in any comparison. The CheckM filter keeps genomes with ≥80% completeness and ≤5% contamination, and it makes deep clay lower. Within [[entities/bacillota-b]], the difference is not significant. The shallow-clay excess is attributed almost certainly to cultivation-quality selection among agricultural isolates. [src: clay_confined_subsurface]

## Niche breadth and genome streamlining

GapMind carbon breadth is positively associated with niche breadth (β = +0.142, SE (standard error) = 0.033, p = 1.9 × 10⁻⁵). The report describes GapMind completeness as a qualitative repertoire metric that grows with generalism. Specialists show high carbohydrate KO (KEGG ortholog) density per Mb and low GapMind breadth, and generalists show the converse. The report calls these geometrically consistent, because streamlining can raise per-Mb density while reducing the absolute gene complement. This reconciliation is exploratory: it compares independently computed cross-study metrics and needs an integrated genome-size-partitioned analysis. [src: comprehensive_metal_ecology] See [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]].

## Community metabolite chemistry

One analysis correlates community-weighted GapMind amino acid biosynthesis completeness with ambient amino acid metabolomics across 131 NMDC soil samples, using Spearman correlation. [src: discoveries] See [[concepts/genome-predicted-pathway-completeness-and-community-metabolite-chemistry]].

The NMDC report integrates 305M GapMind records with multi-omics for 220 samples spanning two habitat types. It computed community completeness as frac_complete, the fraction of taxa with GapMind score ≥ 5 and no missing steps. It chose score 5 over frac_likely_complete (score ≥ 4) because the unambiguous complete call matches the Black Queen prediction that taxa lacking complete pathways depend on environmental supply. frac_likely_complete was computed for sensitivity comparisons. The report calls its pathway-level predictor distinct from flux-based or PICRUSt-style models, with comparable conclusions. It cites Ramoneda et al. (2023), who used GapMind to show non-random amino acid auxotrophy distributions across phyla and environments. [src: nmdc_community_metabolic_ecology] The pgp_pangenome_ecology report used the same table for tryptophan and tyrosine scores, giving 27,690 species. Species with complete tryptophan biosynthesis (GapMind score ≥ 0.9) carried ipdC at 2.5% versus 0.9% in incomplete species (Fisher OR = 2.81, p = 6.3e-10). That report cautions that trp and tyr scores both proxy overall pathway completeness, so genome size or total pathway count would need controlling. [src: pgp_pangenome_ecology] See [[concepts/aromatic-amino-acid-biosynthesis-and-auxin-pathway-gene-coupling]].
