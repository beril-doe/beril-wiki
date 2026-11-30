---
type: "Dataset"
description: "Fitness Browser collection (kescience_fitnessbrowser) of RB-TnSeq mutant fitness data, including its specificphenotype table; does not include ADP1."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/berdl_data_atlas__REPORT.md", "summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/fitness_modules__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pitfalls.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/respiratory_chain_wiring__REPORT.md", "summaries/snipe_defense_system__REPORT.md", "summaries/truly_dark_genes__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
aliases: ["Deutschbauer/Price Fitness Browser", "FB", "Fitness Browser RB-TnSeq mutant fitness data", "Fitness Browser co-fitness", "Fitness Browser data", "Fitness Browser organisms", "Fitness Browser specificphenotype table", "FitnessBrowser", "feba.db", "fit.genomics.lbl.gov", "fitness browser", "kescience_fitnessbrowser", "orgId Caulo", "specificphenotype"]
---
# Fitness Browser

The Fitness Browser (FB) is the collection of RB-TnSeq (random barcode transposon sequencing) mutant fitness data that the KBase Data Lakehouse holds as kescience_fitnessbrowser. [src: annotation_gap_discovery, berdl_data_atlas] Reports describe it as a very large, broad resource. They also note limits: the 28 organisms in one AMR (antimicrobial resistance) cofitness analysis are lab-adapted and taxonomically biased, experiments are mostly lab conditions, and ADP1 is absent. [src: amr_cofitness_networks, acinetobacter_adp1_explorer] Other reports add that conditions favour rich media, that coverage is mainly Proteobacteria, and that some organisms lack co-fitness data. [src: fitness_effects_conservation, cofitness_coinheritance] One report quantifies the taxonomic skew: 37 of 48 FB organisms are Pseudomonadota. [src: functional_dark_matter] Further reports note that the 48 organisms overlap poorly with GTDB pangenome species, and that only 7 of 48 have GapMind data. [src: prophage_amr_comobilization, pathway_capability_dependency] See [[entities/random-barcode-transposon-sequencing]] and [[entities/kbase-data-lakehouse]].

## Key facts

- The KBase Data Lakehouse holds 27,410,721 FitnessBrowser per-gene fitness measurements across 7,552 experiments and 228,709 genes. [src: berdl_data_atlas]
- A second count in the same report gives 27.4M measurements. [src: berdl_data_atlas]
- One AMR report cites 27M measurements across 25 diverse bacteria. [src: amr_fitness_cost]
- The snipe_defense_system report describes the dataset (kescience_fitnessbrowser / feba.db; Price et al. 2018) as 48 organisms, 228K genes, 27M fitness scores and 7,552 experiments. [src: snipe_defense_system]
- The ENIGMA report describes FB data as 7 anchor strains and 27M fitness scores. [src: genotype_to_phenotype_enigma]
- The database grew from the initial RB-TnSeq work and now covers 48 organisms. [src: annotation_gap_discovery]
- That initial work, per PubMed, is Wetmore et al. (2015, mBio). It performed 387 genome-wide fitness assays across 5 bacteria and identified 5,196 genes with significant phenotypes. [src: annotation_gap_discovery]
- The Caulobacter report names Price et al. (2018), Nature 557(7706):503, PMID 29769718, as the primary citation for the data source. [src: caulobacter_fur_lipida_loss]
- Other reports credit Price et al. (2018) with generating the data. They describe it as demonstrating genome-wide mutant fitness across 32 bacteria, as the largest resource of genome-wide bacterial mutant fitness data, and as showing that fitness data can assign phenotypes to genes of unknown function. [src: conservation_vs_fitness, fitness_effects_conservation, costly_dispensable_genes, core_gene_tradeoffs, essential_genome, field_vs_lab_fitness, lab_field_ecology] The module_conservation report also credits Price et al. (2018) with developing the ICA decomposition approach used to identify co-regulated fitness modules. [src: module_conservation]
- One report cites Price et al. (2018), PMID 29769716, for the co-fitness data. Co-fitness identifies genes in the same pathway or complex. In that report, lab-measured coupling weakly but significantly predicts co-inheritance in natural populations, and the effect size is small. [src: cofitness_coinheritance]
- Source tables are described at different scales. The conservation synthesis lists RB-TnSeq fitness for ~194K genes across 43 bacteria. The gradient spans 194,216 protein-coding genes, from archaea (Methanococcus) to plant pathogens (Ralstonia) to gut commensals (Bacteroides). [src: conservation_fitness_synthesis, fitness_effects_conservation]
- The gene table is described as ~221K genes across 48 bacteria, or 221,005 genes across 48 organisms. [src: conservation_vs_fitness, essential_genome]
- The functional_dark_matter report counts 228,709 genes in 48 FB organisms, of which 57,011 (24.9%) lack functional annotation ("hypothetical protein," DUF, or "uncharacterized"). [src: functional_dark_matter]
- The Fitness Browser pangenome cross-reference of Price et al. (2018) underlies the most-used realized bridge, kbase × kescience. Thirty-six BERIL projects use that bridge. [src: berdl_data_atlas]
- The report recommends kescience_fitnessbrowser for lab phenotype work, with gene-level fitness across hundreds of conditions. It joins to ke_pangenome on genome_id. [src: berdl_data_atlas]
- The cofitness_coinheritance report supplies organism-specific co-fitness pairs in data/cofit/{org}_cofit.tsv. It takes the top-20 co-fitness partners per gene from the cofit table via Spark. [src: cofitness_coinheritance]
- Ralstonia UW163 and GMI1000 have zero co-fitness data despite being in the organism table. The report excluded them from its primary analysis. [src: cofitness_coinheritance]
- In the ADP1 report, FB RB-TnSeq data are aggregated across multiple studies and span diverse conditions. [src: adp1_triple_essentiality]
- The original ADP1 analysis took binary TnSeq essentiality classifications from FB in minimal media. The refined study used essentiality fraction and fitness values. [src: adp1_triple_essentiality]
- The discoveries digest lists kescience_fitnessbrowser as providing BBH (bidirectional best hit) coverage for ~30 organisms. [src: discoveries]
- The gene_function_ecological_agora P4-D1 audit of 18,989 species found FB BBH covered 0.18% (35 species), and the report treats it as gene-fitness data for point-validation only. [src: gene_function_ecological_agora]
- The fitness_modules report extracted per-organism gene-fitness matrices from Spark, and holds gene and experiment metadata with KEGG, SEED, TIGRFam and PFam annotations plus BBH ortholog pairs and ortholog groups. [src: fitness_modules] Its ICA (independent component analysis) decomposition yielded 1,116 stable modules across 32 organisms, all with >=100 experiments. [src: fitness_modules] The module_conservation report lists the same 1,116 co-regulated modules across 32 organisms at fitness_modules/data/modules/. [src: module_conservation]
- The snipe_defense_system report queried FB locally through the SQLite database feba.db (7.4 GB) downloaded from Figshare. It used the GeneDomain and GeneFitness tables, which are also available as kescience_fitnessbrowser. [src: snipe_defense_system]
- In that report all FB fitness scores are log2 ratios from RB-TnSeq, and carbon-source conditions were identified using condition_1 and expGroup = 'carbon source'. [src: snipe_defense_system]
- Among the 48 FB organisms, ManXYZ was present only in Escherichia coli K-12 (Keio collection), with full fitness data for 168 conditions. [src: snipe_defense_system]

## Taxonomic coverage

The collection is heavily skewed toward Gammaproteobacteria, with 21 of 48 organisms and 78% of top-500 dark genes. Both dark-gene covering sets draw only from the 48 FB organisms, of which 37 are Pseudomonadota. Bacteroidota (4), Cyanobacteriota (1) and Halobacteriota (2) are the only other phyla represented. [src: functional_dark_matter] The functional_dark_matter report grades the coverage gap by clade. See [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]].

| Clade | FB organisms | Top-500 dark genes | Gap severity |
|---|---|---|---|
| Gammaproteobacteria | 21 | 417 | Saturated [src: functional_dark_matter] |
| Betaproteobacteria | 8 | 10 | Moderate [src: functional_dark_matter] |
| Alphaproteobacteria | 5 | 71 | Low [src: functional_dark_matter] |
| Deltaproteobacteria | 5 | 17 | Low [src: functional_dark_matter] |
| Bacteroidetes | 5 | 12 | Low [src: functional_dark_matter] |
| Firmicutes | 1 | 5 | Critical [src: functional_dark_matter] |
| Cyanobacteria | 1 | 2 | Moderate [src: functional_dark_matter] |
| Archaea | 2 | 0 | Severe [src: functional_dark_matter] |
| Actinobacteria | 0 | none given | Critical [src: functional_dark_matter] |
| Epsilonproteobacteria | 0 | none given | High [src: functional_dark_matter] |

## Tables used

Reports use these tables in kescience_fitnessbrowser:

- genefitness, gene and experiment: fitness measurements, gene metadata and experiment classification. [src: amr_fitness_cost]
- genefitness, gene and exps: per-gene fitness values, gene metadata and experiment descriptions. [src: costly_dispensable_genes]
- genefitness, gene, exps and ortholog: fitness scores, gene metadata, experiment conditions and ortholog mappings. [src: fitness_modules]
- genefitness and experiment: fitness scores and experiment metadata via cached matrices. [src: counter_ion_effects]
- genefitness, expcondition, experiment and ortholog: metal fitness scores, experiment metadata and cross-organism orthologs. [src: metal_fitness_atlas]
- experiment, genefitness, gene and organism: metal experiment classification, gene fitness extraction and functional annotations. [src: metal_cross_resistance]
- genefitness, experiment, gene and seedannotation: gene fitness on carbon and nitrogen sources for FW300-N2E3. [src: fw300_metabolic_consistency]
- genefitness, gene and seedannotation: gene-level fitness scores for 48 organisms, essentiality inference and SEED subsystem proxies for pathway membership. [src: metabolic_capability_dependency]
- organism, experiment, genefitness and gene: RB-TnSeq fitness data for the 7 ENIGMA anchor strains. [src: genotype_to_phenotype_enigma]
- organism, experiment, genefitness and gene: carbon source experiments, fitness scores and annotations. [src: annotation_gap_discovery]
- organism, gene and genefitness: AMR fitness effects. [src: amr_pangenome_atlas]
- organism, experiment, fitbyexp_caulo and gene: the 198-experiment Caulobacter ranking. [src: caulobacter_fur_lipida_loss]
- genefitness, besthitswissprot, gene and experiment: per-gene fitness. SwissProt best hits are the structural-bridge pivot in use case 1 (UC1). [src: berdl_data_atlas]
- The besthit table supplies BBH pairs, and the specificphenotype table supplies condition-specific fitness annotations. [src: essential_genome, fitness_effects_conservation]
- genefitness, gene and organism: the prophage_amr_comobilization report's attempted H3 fitness-cost comparison. [src: prophage_amr_comobilization]
- experiment, gene and genefitness: cross-species aromatic experiments and Complex I/NDH-2 fitness. [src: respiratory_chain_wiring]
- gene and ortholog: gene properties (length, GC, position) and cross-organism orthologs for truly dark genes. [src: truly_dark_genes]
- organism, gene and experiment: organism overlap and condition matching with Web of Microbes. [src: webofmicrobes_explorer]
- genefitness (27M rows), experiment (7.5K experiments) and besthitkegg (KEGG annotations): the pathway_capability_dependency report's key tables. [src: pathway_capability_dependency]
- RB-TnSeq carbon-source experiments are the Tier 1 measured-utilization channel of the ENIGMA carbon census. [src: enigma_carbon_census_1]
- Cached fitness matrices for cofitness computation. [src: amr_cofitness_networks]
- Ortholog-transferred fitness via gene_phenotypes, for aromatic substrates. [src: aromatic_catabolism_network]
- Organism mapping and metal experiments, for 12 direct FB–BacDive organism matches. [src: bacdive_phenotype_metal_tolerance]
- fb_pangenome_link.tsv supplies the P4-D1 FB BBH cross-walk for 35 species. [src: gene_function_ecological_agora]
- The essential_genome collection's essential_families.tsv gives 859 universally essential families across 45 organisms. A manual mapping file has 8 rows linking FB organisms to genome IDs. [src: essential_metabolome]
- The DvH (Desulfovibrio vulgaris Hildenborough) analysis uses RB-TnSeq fitness data for 757 experiments and 2,741 genes. [src: field_vs_lab_fitness]
- data/fb_experiments.tsv has 120 rows of FB carbon/nitrogen source experiments for the Pseudomonas FW300-N2E3 analysis. [src: fw300_metabolic_consistency]
- Derived files in two reports: data/cross_species_respiratory.csv has 14 rows of Complex I aromatic fitness, and data/fb_aromatic_experiments.csv has 33 rows of FB experiments with aromatic substrates. [src: respiratory_chain_wiring] The respiratory report's notebook 04 runs FB Spark queries for aromatic experiments and the NDH-2 compensation test. [src: respiratory_chain_wiring]

### Join keys and schema quirks

FitnessBrowser uses a composite (orgId, locusId) key and does not expose protein_id. The proposed structural-fitness atlas join therefore needed correction. [src: berdl_data_atlas]

SQL probing found the working path. It runs from genefitness to besthitswissprot through (orgId, locusId), then to alphafold_entries through sprotAccession = uniprot_accession. [src: berdl_data_atlas]

The corrected join yields 55,454 FitnessBrowser genes across 48 organisms that have both fitness data and an AlphaFold model. [src: berdl_data_atlas]

The discoveries digest records further schema differences from the documentation:
- keggmember uses keggOrg/keggId, not orgId/locusId, so it must be joined through besthitkegg. [src: discoveries]
- kgroupec uses ecnum, not ec. [src: discoveries]
- seedclass has orgId, locusId, type, num, not a subsystem/category hierarchy. [src: discoveries]
- fitbyexp_* tables are long format, not pre-pivoted. [src: discoveries]
- For some organisms, the aaseqs download uses RefSeq-style locus tags (e.g., ABZR86_RS*), while the gene table uses original tags (e.g., N515DRAFT_*). [src: discoveries]
- This caused a complete join failure for Dyella79 (0% merge rate). Only 1 of 34 organisms was affected, but pipelines should verify locus-tag consistency. [src: discoveries]

The pitfalls digest adds practical rules:
- Every FB column is stored as a string and must be cast before numeric comparisons. [src: pitfalls]
- orgId values are case-sensitive, so Keio must be queried as 'Keio', not 'keio'. [src: pitfalls]
- genefitness has 27M rows, so queries should filter at least by orgId. [src: pitfalls]
- In fitness_modules, fitbyexp_* tables are long-format per-organism slices of genefitness (expName, locusId, fit, t), not pre-pivoted wide tables as the schema documentation suggests. [src: pitfalls]
- keggmember contains keggOrg, keggId and kgroup, but not orgId or locusId. [src: pitfalls]
- Genes link to KEGG groups through besthitkegg joined to keggmember on keggOrg and keggId, with descriptions from kgroupdesc on kgroup. [src: pitfalls]
- kgroupec uses the column ecnum rather than ec. [src: pitfalls]
- The experiments table is experiment, not exps, with columns expName, expGroup and condition_1 rather than name, Group and Condition_1. [src: pitfalls]
- expGroup gives clean condition categories (carbon source, nitrogen source, stress, pH, temperature), and the report recommends it over pattern matching on condition_1. [src: pitfalls]
- seedannotationtoroles contains only seed_desc and seedrole, without orgId or locusId. [src: pitfalls]
- The SEED hierarchy join runs seedannotation to seedannotationtoroles on seed_desc, then to seedroles on seedrole. [src: pitfalls]
- seedroles columns are toplevel, category, subsystem and seedrole, not seed_role, seed_subsystem or seedroleId. [src: pitfalls]

The FB KEGG tables (besthitkegg, keggmember, kgroupec) give direct gene-to-KEGG KO-to-EC-to-pathway mapping for all 48 FB organisms. The chain is besthitkegg → keggmember → kgroupec → keggconf → GapMind pathway. The report calls this much simpler than the DIAMOND blastp pipeline of conservation_vs_fitness, and says it covers more organisms. [src: discoveries] The pathway_capability_dependency report likewise maps FB genes to GapMind pathways through FB-native KEGG annotations (besthitkegg to keggmember to EC to KEGG map to GapMind pathway) rather than the pangenome link table. It crosses GapMind completeness predictions with RB-TnSeq fitness to classify 161 organism-pathway combinations across 7 model bacteria. [src: pathway_capability_dependency]

See [[concepts/join-key-validity-and-identifier-format-mismatches]].

## ADP1 is absent

ADP1 is not in the Fitness Browser. The scan of the KBase Data Lakehouse found 0 FB matches for the 1 ADP1 entry. The organism table was checked and ADP1 was not found. [src: acinetobacter_adp1_explorer]

The report therefore calls its ADP1 mutant growth data a unique resource not available elsewhere in the KBase Data Lakehouse. It proposes using cluster ID (identifier) mapping to compare ADP1 growth with FB data for related organisms. [src: acinetobacter_adp1_explorer]

## Experiment composition

FB experiments are mostly shaken liquid culture, where one report considers flagella useless because there is no surface to swim on and no gradient to follow. Most use rich or defined media with amino acid supplements, where biosynthesis is redundant. [src: amr_cofitness_networks] The essential_metabolome report likewise notes the RB-TnSeq experiments behind the essential gene data were in rich media. [src: essential_metabolome]

One AMR fitness-cost analysis classified 6,804 experiments. They comprised 2,868 carbon/nitrogen, 1,862 stress, 727 standard, 447 metal and 443 antibiotic experiments. [src: amr_fitness_cost]

### Metal experiments

The metal_fitness_atlas report counts 559 metal-related experiments, 8.2% of 6,804 total, covering 16 metals. Six metals have cross-species coverage in at least 3 organisms: cobalt in 27, nickel in 26, copper in 23, aluminum in 22, zinc in 17 and iron in 3. No rare earth element experiments exist in FB. [src: metal_fitness_atlas] The metal_cross_resistance report separately classified 452 metal experiments across 37 organisms and 14 metals (Al, Cd, Co, Cr, Cu, Fe, Hg, Mn, Mo, Ni, Se, U, W, Zn). It extracted metal fitness data for 119,561 genes for 28 organisms with ≥3 metals (30 extracted, 2 excluded for having <3 metals). It analyzed 317 organism-pair observations across 85 unique metal pairs. [src: metal_cross_resistance] The 559 and 452 counts come from different reports and are stated separately. See [[concepts/metal-fitness-breadth-and-magnitude-across-metals-and-organisms]].

The metal_specificity report did not complete its planned validation against the specificphenotype table's built-in condition-specificity annotations. It proposes that validation as an independent check of gene specificity. [src: metal_specificity]

### Salt

The counter-ion analysis identified 71 NaCl (sodium chloride) experiments across 25 organisms and 4,648 NaCl-important genes, a mean of 186 per organism. It proposes choline chloride as a pure chloride control, noting that several FB organisms have choline chloride experiments. [src: counter_ion_effects]

### Caulobacter (orgId Caulo)

The Caulobacter compendium has 198 experiments. It covers 95 stress experiments (envelope-, drug- and metal-related), 46 nitrogen-source, 42 carbon-source, 10 PYE control and 5 others. [src: caulobacter_fur_lipida_loss]

It has zero iron-limitation experiments out of 198. The iron arm of the report's hypothesis H2 could not be tested, so H2 was descoped to the envelope axis. [src: caulobacter_fur_lipida_loss]

The 22-experiment envelope-stress subset is large enough, in the report's view, to compare gene-set phenotype-bearing rates with the genome background of 33.25%. A classified experiment table lists envelope=22, oxidative=4, carbon=48 and iron=0. The KBase Data Lakehouse data gave multi-condition resolution for the envelope arm. [src: caulobacter_fur_lipida_loss]

## Findings that used FB data

### Pangenome mapping and conservation

In the FB–pangenome mapping, 44 of 48 FB organisms mapped to pangenome species clades. It produced 177,863 gene-to-cluster links at 100.0% median protein identity and 94.2% median gene coverage. [src: conservation_vs_fitness] The module_conservation analysis covers a 29/32 organism subset, because 3 module organisms (Cola, Kang, SB2B) lack pangenome links: their species had too few GTDB genomes for pangenome construction. [src: module_conservation] The costly_dispensable_genes report adds pangenome conservation to FB phenotypic data to separate evolutionarily stable from transient phenotypic genes. Its 90% identity DIAMOND threshold may miss recently acquired genes with low sequence similarity. [src: costly_dispensable_genes]

Gene fitness importance and pangenome conservation correlate positively across ~194,000 genes from 43 bacteria, with a 16-percentage-point gradient between essential and always-neutral genes. Genes tagged in specificphenotype for strong condition-specific effects are 77.3% core versus 70.3% for genes without specific phenotypes (OR=1.78, p=1.8e-97). [src: fitness_effects_conservation]

In the core-gene trade-off analysis, 25,271 genes (17.8%) are true trade-off genes, important (fit < -1) in some conditions and burdensome (fit > 1) in others. The selection signature matrix has 28,017 costly, conserved core genes, which the report interprets as maintained by selection because they are essential in natural environments absent from the lab. [src: core_gene_tradeoffs]

The gene_copy_number_variation report proposes using ~30 FB–pangenome-linked species to test whether paralog copy count correlates with fitness in relevant conditions for paralog-expanded clusters. It says this would connect its copy-number observations to the dosage-selection story discussed by Elliott, Cuff & Neidle 2013. [src: gene_copy_number_variation]

### Dark genes

Of 39,532 FB dark genes with pangenome links, bakta v1.12.0 reclassifies 33,105 (83.7%), leaving 6,427 truly dark genes called hypothetical by both pipelines. The report decomposes the 57,011 FB dark genes into annotation-lag, truly dark and unlinked categories. Ortholog data comprise 3,449 pairs for 1,885 truly dark genes (29.3% of TD genes) across 48 FB organisms. BBH orthologs cover only 32 of 48 FB organisms, so truly dark genes from the other 16 lack concordance and ortholog-breadth data. [src: truly_dark_genes]

### Essentiality

The essential_genome analysis covers 221,005 genes across 48 organisms, with 41,059 essential genes (18.6%). Rates range from 12.2% in Pedo557 to 29.7% in Magneto. [src: essential_genome] The essential_metabolome report is limited to a 7-organism pilot, not the intended 45 FB organisms, because of GapMind coverage. Coverage is unknown for the remaining 38. [src: essential_metabolome]

### Metabolic capability versus fitness

Across 1,695 pathway-organism pairs from 48 FB organisms, 15.8% of genomically complete pathways were latent capabilities with no detectable fitness importance under tested conditions (mean |t-score| < 1.0, < 5% essential genes). The latent fraction ranged 0–31.6% across organisms, with mean 15.0%, and was highest in Pseudomonas syringae strains and Klebsiella michiganensis. The 48-organism fitness coverage is a small fraction of the 293,000 genomes with pathway predictions, so results may not generalize to all taxonomic groups. [src: metabolic_capability_dependency] A separate report found only 7 of 48 FB organisms have GapMind data. That limits its Tier 1 to a small set of model organisms whose near-complete core genomes compress the conservation validation signal. [src: pathway_capability_dependency] See [[concepts/metabolic-capability-versus-fitness-dependency]].

### Matching to other datasets

FW300-N2E3 analysis: across 21 Web of Microbes (WoM) metabolites with matching FB experiments, FW300-N2E3 showed significant fitness effects (|fit| > 1, |t| > 4) for 601 unique genes, with 4,764 total significant gene-condition hits. The comparison matched 28/58 (48%) WoM metabolites to FB carbon/nitrogen source conditions. Manual curation identified 28 WoM–FB and 8 WoM–BacDive matches. Of 31 mapped FB conditions, 7 returned no data because no FW300-N2E3 experiments exist for them: 4-aminobutanoate, 5-oxo-proline, Betaine, Guanine, Nicotinamide, Sarcosine and trans-Aconitate. The downstream analysis uses only the 24 conditions with actual fitness data. [src: fw300_metabolic_consistency] See [[entities/pseudomonas-fluorescens-fw300-n2e3]].

The webofmicrobes_explorer report finds direct WoM–FB links for 3 organisms with substantial fitness data, and rates the link strong for those 3. Its data/fb_overlap.csv has 2 rows of direct strain matches. [src: webofmicrobes_explorer]

| WoM organism | FB orgId | Match | Genes | Experiments |
|---|---|---|---|---|
| Pseudomonas sp. GW456-L13 | pseudo13_GW456_L13 | Direct strain | 5,243 | 106 [src: webofmicrobes_explorer] |
| Pseudomonas sp. FW300-N2E3 | pseudo3_N2E3 | Direct strain | 5,854 | 211 [src: webofmicrobes_explorer] |
| E. coli BW25113 | Keio | Same strain | 4,610 | 168 [src: webofmicrobes_explorer] |
| Synechococcus PCC7002 | SynE (PCC 7942) | Genus only | 2,722 | 129 [src: webofmicrobes_explorer] |

ENIGMA: growth curves align with FB RB-TnSeq data through 486 (strain x condition) anchor pairs, 7 strains x 72 conditions where growth curves, gene fitness and genome annotations coexist. The report claims this is the first condition-matched integration of the two datasets, which earlier work used separately. Media names (RCH2_defined_noCarbon, LB, R2A, M9) match exactly, and 42 molecules align by normalized compound name. Of the 486 pairs, 275 (56.6%) show measurable growth, giving balanced positive and negative labels. The 7 FB anchor strains serve as biological validation, not training data. Five conditions (cytidine, glycine, inosine, thymidine, uridine) occur in all four datasets (ENIGMA, FB, carbon source phenotype corpus, Web of Microbes), with 30 in three. Condition alignment is string-based; the report suggests ChEBI-ID canonicalization would likely expand the 42 matches to 60-80. [src: genotype_to_phenotype_enigma]

Field ecology: of 26 unique genera represented in FB, 14 are detected in Oak Ridge groundwater communities by 16S amplicon sequencing. The report claims the first test of whether FB lab fitness measurements predict field ecology at sites where many FB organisms were isolated. It uses fitness_effects_conservation/data/fitness_stats.tsv for per-gene fitness across 43 organisms, and its data/fb_genus_mapping.tsv holds 14 FB genera with prevalence and abundance statistics. [src: lab_field_ecology]

PaperBLAST: 129,823 VIMSS cross-references link PaperBLAST to FB, a route from literature coverage to experimental fitness phenotypes. The report proposes using the 130K VIMSS links to find fitness-important genes that lack literature, as candidates for "high-impact understudied genes." [src: paperblast_explorer]

### Lauric acid

Lauric acid is the ninth callable ENIGMA Carbon Census compound. It has a Tier-1 measured carbon-source growth experiment in FB, confirmed by an InChIKey re-match in NB02c. Its FB organism is a reference bacterium, not an ENIGMA isolate, so it has no isolate or field rows and the isolate deliverable is unchanged. It qualifies only on measured RB-TnSeq fitness and adds no isolate phylogenetic prediction. [src: enigma_carbon_census_1]

### AMR genes and aromatics

- Under non-antibiotic conditions, AMR knockouts show systematically higher fitness than non-AMR knockouts. The amr_fitness_cost report reads this as a metabolic burden. [src: amr_fitness_cost]
- The amr_pangenome_atlas report finds AMR genes with slightly less fitness cost than the non-AMR baseline. The median fitness is -0.007 versus -0.012 (Mann-Whitney p=3.7e-6). [src: amr_pangenome_atlas] It calls this surprising. This **contrasts** with the burden reading above. See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]].
- The atlas used a DIAMOND-based FB–pangenome link table. It had 177,863 links at 100% identity and identified 178 AMR genes across 37 FB organisms. These gave 29,386 fitness measurements. [src: amr_pangenome_atlas]
- data/amr_fitness.csv holds 29,386 measurements for 162 AMR genes in 36 FB organisms. [src: amr_pangenome_atlas] This differs from the 178 genes and 37 organisms in the link-table count. Both are stated in the same report. [src: amr_pangenome_atlas]
- The prophage_amr_comobilization report could not test its fitness-cost hypothesis H3, because the 48 FB organisms overlap poorly with the GTDB pangenome species analyzed. It leaves H3 open for expanded fitness datasets. [src: prophage_amr_comobilization]
- Ortholog-transferred FB data (12,241 entries, 2,005 genes, 13 conditions) show Complex I orthologs with worse fitness on aromatic conditions. The means are -1.35 versus -0.77 (Mann-Whitney p < 0.0001). [src: aromatic_catabolism_network]
- Fourteen FB organisms with rich carbon-source RB-TnSeq coverage were selected for the annotation-gap study. [src: annotation_gap_discovery]
- The AMR cofitness analysis uses the full intersection: 28 organisms with AMR genes, fitness matrices and ICA modules. [src: amr_cofitness_networks]

## Caveats

- The 28 organisms in the AMR cofitness analysis are lab-adapted, phylogenetically biased (many Pseudomonas) and limited in ecological diversity. [src: amr_cofitness_networks]
- Only 37 of 48 FB organisms had AMR genes, and these are mostly environmental strains. The fitness analysis therefore does not capture the cost of recently acquired mobile resistance in pathogens. [src: amr_pangenome_atlas]
- The 100% identity threshold avoids paralog confusion. It may undercount fitness effects of close variants, such as alleles that differ by one synonymous substitution. [src: amr_pangenome_atlas]
- Ortholog-transferred fitness mixes organisms with different respiratory-chain architectures. Direct single-organism measurements on aromatic substrates would be more definitive. [src: aromatic_catabolism_network]
- In the BacDive validation, all Gram-typed organisms are Gram-negative. This precludes within-set testing of H1a. [src: bacdive_phenotype_metal_tolerance]
- All urease-typed organisms there are urease-negative, yet they are routinely tested against nickel. The report calls this consistent with urease status not predicting metal tolerance at pangenome scale. [src: bacdive_phenotype_metal_tolerance]
- Lab conditions are biased toward rich media and standard stresses, leaving many ecological niches unrepresented. [src: fitness_effects_conservation]
- FB covers 43 bacteria in the conservation analysis, primarily Proteobacteria, limiting generalizability. [src: fitness_effects_conservation]
- FB has no rare earth element experiments. [src: metal_fitness_atlas]
- FB BBH covers only 0.18% (35 species) of 18,989 audited species, so it serves point validation only. [src: gene_function_ecological_agora]
