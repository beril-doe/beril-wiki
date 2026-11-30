---
type: "Concept"
description: "How sample size, per-strain deduplication and strain variation affect using BacDive species-level utilization calls to judge a single strain; stops at other phenotype databases."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/pitfalls.md"]
---
# Reliability of species-level BacDive consensus phenotypes

BacDive species-level utilization calls rest on how many strains stand behind them, and strain variation can make them miss what a single strain does. Small samples can produce false discordance calls. Species consensus may not reflect FW300-N2E3's specific capabilities because of strain variation. The evidence comes mainly from one project on Pseudomonas fluorescens strain FW300-N2E3, with a small metal-validation check and the cross-project pitfalls digest. Only tryptophan reaches high confidence for a genuine discordance. [src: fw300_metabolic_consistency] See [[entities/bacdive]] and [[entities/pseudomonas-fluorescens]].

## Sample size decides confidence

In the FW300-N2E3 comparison, the sample-size-based confidence scoring (high, moderate, low) indicates that many BacDive discordances are data-limited. Only tryptophan reaches high confidence for a genuine production-versus-utilization discordance. In BacDive, 0 of 50 P. fluorescens strains use [[entities/tryptophan]] as a carbon source (high confidence, n=50, pct_positive=0.0, per-strain consensus). The report separately says only tryptophan (n=52) has enough data for a confident conclusion. It gives both n=50 and n=52 for tryptophan and does not explain the difference. [src: fw300_metabolic_consistency]

Lower-coverage compounds show the other end. Lysine has BacDive counts of 0+/3-, moderate confidence (n=3): consistent negatives but a small sample. Glycine has 0+/1-, low confidence (n=1), a single unreliable measurement. The report says the single glycine strain is insufficient to draw conclusions. Compound coverage ranges from 1 to 51 strains under per-strain consensus. The report concludes that using consensus values without sample-size context can produce false discordance calls. [src: fw300_metabolic_consistency] See [[concepts/metabolite-production-versus-utilization-discordance]].

A binomial test found no significant difference between BacDive use of metabolites FW300-N2E3 produces (3/7 = 43%) and the P. fluorescens baseline (22/80 = 27.5%; p = 0.40). [src: fw300_metabolic_consistency] This is a null result on small counts.

The same pattern appears elsewhere. A BacDive metal-utilization validation was inconclusive because only 24 records matched, too few for reliable statistics. Positive utilizers had lower metal tolerance scores, but this direction was not significant and should not be over-interpreted given the tiny sample. [src: bacdive_metal_validation] See [[concepts/isolation-environment-validation-of-genome-predicted-metal-tolerance]]. A Cyanobacteria photosystem II (PSII) phenotype anchor with n=4 BacDive coverage was judged too thin. [src: gene_function_ecological_agora] The lanthanide atlas found no lanthanide or methanol coverage in BacDive metabolite_utilization. [src: lanthanide_methylotrophy_atlas]

## Deduplication and counting rules

BacDive often holds several records per strain. The FW300-N2E3 analysis uses per-strain consensus, a majority vote among duplicate records per strain. It applies this before computing species-level utilization rates. Raw record counts can be higher than strain counts because of duplicates. [src: fw300_metabolic_consistency]

The pitfalls digest adds that the utilization field has four values: + (utilizes), - (does not), produced, and +/- (variable or ambiguous). Treating it as binary inflates counts. For P. fluorescens, indole has 60 produced entries and only 1 actual utilization test. Computing pct_positive without excluding produced and +/- entries gives incorrect species-level rates. The recommended method divides + by the sum of + and - tests. It also recommends tracking positive, negative, produced and ambiguous counts separately. [src: pitfalls]

Other coverage limits apply. Physiology fields are sparse (Gram stain ~15K/97K, oxygen ~23K/97K), so IS NOT NULL filters are usually required. The metabolite test panel is biased toward trehalose, arginine and glucose, which makes frequency-based ranking misleading. [src: pitfalls] See [[concepts/coverage-and-bias-in-linking-strain-phenotype-databases-to-pangenomes]].

## Strain variation limits species consensus

Deduplication does not remove real variation between strains. BacDive aggregates P. fluorescens strains that, under GTDB reclassification, span a broad clade (Pseudomonas_E fluorescens_E). [[entities/trehalose]] use is strain-variable (1/6 positive), which suggests trehalose metabolism varies across isolates. The report therefore says a species consensus may not reflect FW300-N2E3's specific capabilities. [src: fw300_metabolic_consistency]

Related evidence from other fields points the same way. A study cited in the CAZyme report (Pudlo et al., 2022) showed wide carbohydrate-utilization variation across 354 gut Bacteroidetes isolates, with carbohydrate-active enzyme (CAZyme) repertoire diversity driving within-species diversification. [src: cazyme_pangenome_ecology] A majority-vote species label in the AMR resistome report likewise collapses within-species variation, so a "clinical" species may contain environmental strains. Sensitivity analysis at 60-90% thresholds mitigates this. [src: amr_environmental_resistome] The phage-defense report required at least 5 sequenced genomes per species for reliable core/accessory calls. [src: phage_defense_arsenal] Linking strains by short names adds a separate hazard: name collisions. [src: genotype_to_phenotype_enigma] See [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]].

## Open Directions

- Report n, raw record count and the four utilization categories for every compound in the FW300-N2E3 comparison. This would show which discordances other than tryptophan can be called.
- Resolve why tryptophan is given as n=50 in one place and n=52 in another, by tracing the strain deduplication.
- Rerun the trehalose and other variable-compound calls at the GTDB subclade level within Pseudomonas_E fluorescens_E. This would test whether species consensus hides clade structure.
- Repeat the metal-utilization validation with a broader metabolite match, so that more than 24 records are available.
