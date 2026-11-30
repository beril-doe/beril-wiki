---
type: "Organism"
description: "Genus that is the most ambiguous in the genus-to-clade bridge, mapping to 433 GTDB clades."
sources: ["summaries/enigma_carbon_census_1__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
aliases: ["P. avellanae", "P. fluorescens", "Pseudomonas (GTDB Pseudomonas_E)", "Pseudomonas sensu stricto", "Pseudomonas_E", "pseudomonas"]
---
# Pseudomonas

This page covers the genus Pseudomonas. It is the most ambiguous genus in the [[entities/genus-to-species-clade-taxonomy-bridge]], mapping to 433 [[entities/gtdb|GTDB]] clades. [src: enigma_contamination_functional_potential] All [[entities/enigma|ENIGMA]] Pseudomonas belong to Pseudomonas_E, an environmental clade. [src: genotype_to_phenotype_enigma] Most claims here come from single projects.

## Key facts

- The ENIGMA bridge shows a long right tail in clades per genus, with a maximum of 433. [src: enigma_contamination_functional_potential]
- The top ambiguous genera list names `pseudomonas` (433) first, ahead of `streptomyces` (378), `prevotella` (358), `streptococcus` (214) and `mycobacterium` (186). [src: enigma_contamination_functional_potential] See [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits]].
- Pseudomonas sensu stricto is the P. aeruginosa group in one report, and Pseudomonas_E is the P. fluorescens/putida group. [src: pseudomonas_carbon_ecology]
- The genus spans 5 GTDB subgenera. Pseudomonas s.s. has 19 species and 6,905 genomes, mainly P. aeruginosa. Pseudomonas_E has 398 species and 5,687 genomes from the P. fluorescens, P. putida and P. syringae groups. [src: pseudomonas_carbon_ecology]
- Another report describes Pseudomonas_E as a key dual-nature genus with 358 species. [src: plant_microbiome_ecotypes]

## Environment and ENIGMA context

Genus-level profiling across all GTDB genomes finds Pseudomonas globally 37.8% clinical (driven by P. aeruginosa), 12.9% soil/plant and 9.4% aquatic. All ENIGMA Pseudomonas belong to Pseudomonas_E, the environmental fluorescens/protegens clade. [src: genotype_to_phenotype_enigma] See [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]].

ENIGMA Pseudomonas anchor strains show 43-61% growth across conditions and are described as metabolic generalists. The Pseudomonas_E guild has 27 strains and an average of 2,658 KOs (KEGG orthologs). It contains 5 of 7 Fitness Browser (FB) anchor strains and is the best-sampled guild for modeling. [src: genotype_to_phenotype_enigma]

In the Microbial Atlas context, Pseudomonas occurs in 206K samples, after Caulobacter and Rhodanobacter. [src: genotype_to_phenotype_enigma] In the [[entities/planet-microbe|Planet Microbe]] atlas, cosmopolitan Pseudomonas has abundance 0.011. [src: enigma_carbon_census_1]

## Field data at Oak Ridge

Pseudomonas was detected at 91% of Oak Ridge sites. It showed no correlation with uranium (rho=-0.059, p=0.55), despite being an ENIGMA model organism. See [[entities/uranium]]. The report cautions that genus-level amplicon data do not match strain-specific FB organisms, because Pseudomonas contains thousands of species with different ecologies. [src: lab_field_ecology] See [[concepts/genus-level-amplicon-resolution-and-rare-taxon-limits-in-matching-reference-organisms-to-field-data]].

## Lignin enrichment

Pseudomonas is absent in the base community (<0.1%) but dominant in all enriched bacterial conditions (23–53%). After one lignin-enrichment round, Pseudomonas (39.3%) and Acinetobacter (25.2%) together make up >64% of 16S reads. The report links this to Hossain et al. (2024), who found these genera had the highest diversity of aromatic-degrading enzymes across 26 soil bacterial genomes. Pseudomonas is known for the beta-ketoadipate pathway and protocatechuate catabolism. [src: lignin_community_enrichment] See [[concepts/taxonomic-distribution-of-aromatic-compound-catabolism]] and [[concepts/selective-filtering-of-communities-by-lignin-enrichment]].

In the Base-versus-Lignin differential-abundance table, Pseudomonas rose from <0.1% to 7.5%, with CLR (centered log-ratio) effect +11.5. [src: lignin_community_enrichment] This 7.5% differs from the 39.3% above. The claims do not say why, so I do not reconcile them.

Round 2 groups with lignin history (L-L and L-LC) are Pseudomonas-dominated (52–53%), with low Acinetobacter (<1–20%). In group L-L, Pseudomonas averaged 53.3%. Adding labile carbon lowers Pseudomonas to 23.0% in LC, against 39.3% in lignin-only L. [src: lignin_community_enrichment] See [[concepts/labile-carbon-effects-on-lignin-degrading-community-structure]].

## Metal ecology

The microbeatlas_metal_ecology report ranks Pseudomonas OTU (operational taxonomic unit) `97_39338` eighth for microcosm experiments. It lists Levins' B 0.999, 2.1 metal types and a recommended Cu stress. Pseudomonas has the highest niche breadth of all candidate genera (B_std = 0.999) and carries a complete `copA/pco` Cu-resistance operon. The report cites Yuan et al. (2020) to argue that copper reduces richness and favors Cu-resistant taxa such as this OTU. The ENIGMA candidate table gives Pseudomonas 2.1 metal types but no groundwater prevalence or fold-enrichment estimate, because it is not in the top-15. [src: microbeatlas_metal_ecology] See [[concepts/field-validation-of-metal-diversity-genera-in-contaminated-groundwater]].

## Plant association

Pseudomonas_E is a dominant phyllosphere genus with 13 species. It is the only genus with significant presence across all plant compartments. It was a top NRP/siderophore biosynthetic gene cluster (BGC) producer, with 125 in the MGnify integration. The genus dossier lists 82 plant-associated species, a dual-nature assignment, PGP (plant growth promoting) ratio 0.53 and 424 MGnify soil BGCs. Its markers are ACC, cellulase, pectinase, effector, phenazine, phosphate-sol and T3SS. P. avellanae was H7-significant, and no H6-significant species–host pair was listed. The key dual-nature genus description also lists PGP markers HCN, phenazine and phosphate solubilization, and pathogenic markers T2SS, T3SS, T6SS and effectors. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]] and [[concepts/compartment-specific-functional-differentiation-of-plant-associated-bacteria]].

Pseudomonas_E avellanae shows significant plant-associated subclade segregation (p = 7.3×10⁻⁴). The scan had N = 319 genomes, 68 of them plant genomes, and a best subclade of 31% plant. Fisher p was 7.3×10⁻⁴, BH-FDR (Benjamini-Hochberg false discovery rate) q was 0.0031, and it passed Bonferroni and Cochran-validity checks. The initial analysis found 68 (21%) plant genomes and 3 subclades. In the full scan, 5/17 testable species passed Bonferroni correction, and P. avellanae was one of the three most robust. [src: plant_microbiome_ecotypes] See [[concepts/within-species-subclade-segregation-of-plant-association-and-host-specialization]].

## Carbon catabolism

The pseudomonas_carbon_ecology report extracted [[entities/gapmind|GapMind]] carbon pathway predictions for 12,732 genomes across 433 Pseudomonas species clades (GTDB r214). The source was the kbase_ke_pangenome collection in the KBase Data Lakehouse. It claims to be the first systematic quantification of standardized carbon pathway profiles across the full breadth of Pseudomonas. The P. fluorescens/putida group has greater carbon pathway breadth (mean richness 56.1) than P. aeruginosa (mean richness ~50), especially for sugar and sugar alcohol catabolism. Pseudomonas sensu stricto shows near-complete loss of plant-derived sugar catabolism compared with Pseudomonas_E. [src: pseudomonas_carbon_ecology] See [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism]].

The report cites Silby et al. (2011) and Loper et al. (2012) for P. fluorescens group metabolic diversity, with ~54% of the pangenome encoding variable metabolic capabilities. It cites Ghirardi et al. (2012), who associated rhizosphere competence in fluorescent pseudomonads with catabolic profile diversity. The report calls this consistent with D-serine, arabinose and rhamnose being the top discriminating pathways for environment prediction. [src: pseudomonas_carbon_ecology] See [[concepts/carbon-pathway-profiles-as-predictors-of-environment-and-lifestyle]] and [[entities/pseudomonas-fluorescens]].
