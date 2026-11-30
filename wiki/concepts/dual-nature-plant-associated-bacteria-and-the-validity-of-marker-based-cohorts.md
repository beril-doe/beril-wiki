---
type: "Concept"
description: "How common it is for plant-associated bacteria to carry both growth-promoting and pathogenic markers, and how marker-panel choice, controls and ground-truth validation change that rate."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md"]
---
# Dual-nature plant-associated bacteria and the validity of marker-based cohorts

Plant-associated bacteria very often carry both plant growth-promoting (PGP) and pathogenic marker genes. The plant_microbiome_ecotypes report puts the rate at 60–85%. [src: plant_microbiome_ecotypes, discoveries] Its own negative controls and ground-truth checks limit what that figure means. The evidence is genome-scale but marker-based, and the validation is weak. A stricter marker panel did not lower the rate: it rose from 60.3% to 78.7% among plant-associated species. The report treats the cohort labels as a coarse screen. [src: plant_microbiome_ecotypes] See [[summaries/plant_microbiome_ecotypes__REPORT]] and [[summaries/discoveries]].

## Literature Context

The candidate papers support the idea that a binary beneficial/pathogenic label is hard to maintain, but they do not measure how common dual-nature bacteria are. A review argues that for many plant-associated microorganisms pathogenicity is not fixed. It varies along a gradient with host physiology, microbial strain, environmental conditions, resident microbiota and time [PMID 43055730](https://pubmed.ncbi.nlm.nih.gov/43055730/). The review describes four reference points on this continuum: near-deterministic pathogens, context-dependent pathogens, opportunistic pathogens, and pathobiome- or dysbiosis-associated disease states. It also says that species-level or pathovar-level detection often misses real differences in virulence and host range [PMID 43055730](https://pubmed.ncbi.nlm.nih.gov/43055730/). The abstract gives no prevalence figures.

Two experimental papers bear on the corpus in different ways. A study of Salicaceae (willow and poplar) xylem endophytes found Bacillus, Pseudomonas and Erwinia with plant growth-promoting traits and strong antagonism against vascular pathogens, including Xylella fastidiosa and Brenneria salicis. Co-inoculation reduced pathogen load and symptoms in tobacco and mitigated symptoms in willow. The authors call these endophytes context-dependent allies [PMID 42130174](https://pubmed.ncbi.nlm.nih.gov/42130174/). This is a culture-based and genome-mining study, and the abstract gives no sample size.

A separate comparative genomics study of rice-associated Burkholderia looked at three strains: biocontrol B. vietnamiensis J14EpLeaf2 and pathogenic B. gladioli A1EpSeed5 and B. cepacia J14Eple. The pathogens had larger genomes (8.36-8.46 Mb) than the 6.95 Mb genome of B. vietnamiensis. They were also richer in mobile genetic elements and in CAZymes (carbohydrate-active enzymes) for plant cell wall degradation. B. gladioli had a complete T3SS, whereas B. cepacia lacked structural T3SS genes [PMID 42278262](https://pubmed.ncbi.nlm.nih.gov/42278262/). Only three strains were compared. The abstract also notes that the predicted protein-protein interaction networks need experimental validation. LC-MS confirmed IAA, ornibactin and AHL production in B. vietnamiensis, which gives direct chemical support for its growth-promoting and biocontrol role [PMID 42278262](https://pubmed.ncbi.nlm.nih.gov/42278262/).

The corpus's central claim is that 60-85% of plant-associated bacteria carry both PGP and pathogenic markers, with 78.7% (878/1,115) dual-nature under the refined 17-marker panel. This is novel as a genome-scale rate, because none of the candidates quantifies prevalence. The qualitative message is consistent with the continuum review. That message is that markers alone cannot assign a lifestyle, and that categorical labels discriminate poorly at fine resolution [PMID 43055730](https://pubmed.ncbi.nlm.nih.gov/43055730/). The corpus's finding that all 14 beneficial and pathogenic ground-truth species were called dual-nature, and that all 4 neutral controls were misclassified, fits the review's strain-level caution.

The Burkholderia study partly qualifies the corpus. In three strains, genome size and effector or secretion repertoire differed between pathogenic and beneficial lifestyles [PMID 42278262](https://pubmed.ncbi.nlm.nih.gov/42278262/). This is consistent with the corpus's continuous pathogenicity ratio, which separated beneficial and pathogenic species only weakly (p = 0.027, N = 7 vs 7). It is also consistent with the corpus's genome-size gradient, in which dual-nature prevalence was 54% in the bottom quartile. The Burkholderia result does not establish that genome size drives the lifestyle difference. The Xylella result in the Salicaceae study relates to the corpus's proposed Xylella fastidiosa validation organism. Expression-level evidence for co-regulation of the two marker sets remains untested in these papers and in the corpus.

See [[summaries/plant_microbiome_ecotypes__REPORT]].

## The headline: dual-nature is common

The report states that 60–85% of plant-associated bacteria carry both PGP and pathogenic markers. [src: plant_microbiome_ecotypes, discoveries] It reached this by classifying 25,660 species into beneficial, pathogenic, dual-nature and neutral cohorts. It reads the result as a challenge to a binary beneficial/pathogenic framework, and it suggests that plant-microbe interactions are context-dependent. [src: discoveries] It names host genotype, environmental conditions and community composition as the determinants of outcome. It also says its prevalence corroborates Drew et al. (2021) and Etesami (2025), and calls its analysis the first genome-scale quantification across 25,660 species. [src: plant_microbiome_ecotypes]

The 30 genus dossiers showed that plant-associated genera nearly universally carry both marker types. [src: plant_microbiome_ecotypes] Examples, each with a dual-nature cohort assignment:

| Genus | Plant-associated species | PGP ratio |
|---|---|---|
| Rhizobium | 52 [src: plant_microbiome_ecotypes] | 0.34 [src: plant_microbiome_ecotypes] |
| Mesorhizobium | 47 [src: plant_microbiome_ecotypes] | 0.52 [src: plant_microbiome_ecotypes] |
| Streptomyces | 35 [src: plant_microbiome_ecotypes] | 0.44 [src: plant_microbiome_ecotypes] |
| Sphingomonas | 19 [src: plant_microbiome_ecotypes] | 0.42 [src: plant_microbiome_ecotypes] |
| Methylobacterium | 17 [src: plant_microbiome_ecotypes] | 0.41 [src: plant_microbiome_ecotypes] |
| Curtobacterium | 13 [src: plant_microbiome_ecotypes] | 0.40 [src: plant_microbiome_ecotypes] |
| Rathayibacter | 11 [src: plant_microbiome_ecotypes] | 0.43 [src: plant_microbiome_ecotypes] |
| Frankia | 10 [src: plant_microbiome_ecotypes] | 0.60 [src: plant_microbiome_ecotypes] |

## The rate depends on the panel

The rate changes with the classification scheme. Under NB07 composite scoring, 38.0% of species are neutral, 29.5% pathogenic, 25.2% dual-nature and 7.3% beneficial. The report calls NB07 more discriminating but more assumption-laden than the more inclusive NB02 classification. In the refined marker analysis, 12,463 species (48.6%) are dual-nature, 3,394 (13.2%) beneficial and 3,531 (13.8%) neutral. Among 1,115 plant-associated species, 878 (78.7%) are dual-nature, 108 (9.7%) pathogenic, 94 (8.4%) beneficial and 35 (3.1%) neutral. The refined 17-marker panel with KEGG module gating kept the pattern (78.7%) after ubiquitous bacterial functions were removed. The report notes the rate increased from 60.3% to 78.7% (878/1,115 species) despite the stricter panel. [src: plant_microbiome_ecotypes]

For scale, a different project (prophage_amr_comobilization) found that 14,669 of 27,702 pangenome species (52.9%) carry both AMR (antimicrobial resistance) and prophage markers. [src: prophage_amr_comobilization] That is a different pair of markers and a different population, so it is not comparable to the dual-nature rate. See [[summaries/prophage_amr_comobilization__REPORT]].

Two sensitivity checks bear on the rate:
- Reclassifying T3SS (type III secretion system), T6SS (type VI secretion system) and T2SS from pathogenic to colonization markers changed 16.4% of dual-nature species to PGP-only. [src: plant_microbiome_ecotypes]
- Genome-size normalization moved 33% of dual-nature species to neutral but did not remove the pattern. [src: plant_microbiome_ecotypes]

Genome size also matters directly. Among plant-associated species, the dual-nature rate is 54% in the bottom genome-size quartile and 87% in the top three quartiles. Another statement of the same analysis gives 54% bottom versus 87% top and calls the gradient observational. The report says this means the 78.7% figure masks a real gradient. [src: plant_microbiome_ecotypes] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

In dual-nature species, the common pathogenic markers were T6SS products (64%), T2SS (55%) and chemotaxis (52%). The common PGP markers included phenazine (34%) and flagella (40%). [src: plant_microbiome_ecotypes]

## Controls show the markers are not plant-specific

The negative controls undercut the headline. Non-plant Escherichia, Salmonella and Clostridioides were 100% classified as dual-nature in NB08. The report attributes this to markers (flagella, chemotaxis, biofilm, quorum sensing, secretion systems) that are ubiquitous across bacteria. It concludes that the NB02 dual-nature rate of 60.3% substantially overestimates genuine plant-adapted duality. Genomic markers alone are insufficient to call a bacterium beneficial or pathogenic. The same T3SS delivers effectors in *Pseudomonas syringae* and supports nodulation signaling in *Rhizobium*. [src: plant_microbiome_ecotypes]

With the refined panel, the negative controls improved. Escherichia was 25% PGP-only, down from ubiquitous dual-nature in Phase 1. Staphylococcus was 18% PGP-only and Mycobacterium 6%. Salmonella was 0% PGP-only. Azospirillum positive controls were 100% beneficial or dual-nature. [src: plant_microbiome_ecotypes]

The report recommends treating the refined cohort labels as a coarse screen. It says the continuous pathogenicity ratio is what discriminates within the dual-nature class. The classification is based on gene presence, not demonstrated expression. [src: plant_microbiome_ecotypes]

A related point comes from another project, comprehensive_metal_ecology. It argues that a valid negative control must be a gene category whose per-Mb density does not scale with specialisation, and it treats its housekeeping controls as streamlining indicators instead. [src: comprehensive_metal_ecology] See [[summaries/comprehensive_metal_ecology__REPORT]].

## Ground-truth validation

The report replaced its Phase 1 figure of 92.7% genus-level agreement. The figure was circular because cohorts are defined from marker presence. The replacement is a curated panel of 18 model organisms: 7 beneficial, 7 pathogenic and 4 neutral. All 18 were present in the refined cohort data. [src: plant_microbiome_ecotypes]

- All 4 neutral controls were misclassified: *E. coli* K-12 as dual-nature [src: plant_microbiome_ecotypes], *M. tuberculosis* as dual-nature [src: plant_microbiome_ecotypes], and *T. thermophilus* as pathogenic. [src: plant_microbiome_ecotypes] The remaining control, *D. radiodurans*, was called beneficial. [src: plant_microbiome_ecotypes] See [[entities/escherichia-coli]] and [[entities/mycobacterium-tuberculosis]].
- The report says these errors reflect the generality of the marker set. It does not read them as a failure to detect plant adaptation. [src: plant_microbiome_ecotypes]
- The only discriminative signal was the continuous pathogenicity ratio n_pathogen / (n_pgp + n_pathogen). It was lower in known beneficial species (median 0.50) than in known pathogens (median 0.60), with Mann-Whitney U = 9, p = 0.027, N = 7 vs 7. [src: plant_microbiome_ecotypes] The report calls this a small effect at a small sample size, though statistically consistent. [src: plant_microbiome_ecotypes]
- *B. subtilis*, *R. leguminosarum*, *B. japonicum* and *S. meliloti* cluster in the expected PGP-versus-pathogen quadrants. [src: plant_microbiome_ecotypes]
- Positive controls were mostly beneficial or dual-nature. Bradyrhizobium was 100%. [src: plant_microbiome_ecotypes]

A separate validation caveat comes from functional_dark_matter. In its NMDC validation only 5 of 6 carrier genera matched. Its high significance rate (76/105) likely reflects common genera such as *Pseudomonas* and *Klebsiella* dominating both datasets. [src: functional_dark_matter] That concerns a different analysis. See [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance]].

## Mechanism hypotheses

The report gives medium confidence to two mechanism hypotheses for the dual-nature cohort: context-dependent T6SS and PGP plus secretion-system co-occurrence. [src: plant_microbiome_ecotypes]

## Tensions

- Prevalence versus specificity: the report states that 60–85% of plant-associated bacteria are dual-nature. [src: plant_microbiome_ecotypes] It also says the NB02 rate of 60.3% substantially overestimates genuine plant-adapted duality [src: plant_microbiome_ecotypes], and non-plant genera score 100% dual-nature. [src: plant_microbiome_ecotypes] After refinement, negative controls improved [src: plant_microbiome_ecotypes], yet the plant-associated rate rose to 78.7%. [src: plant_microbiome_ecotypes]
- Category schema: the NB07 composite classification gives 25.2% dual-nature [src: plant_microbiome_ecotypes], while the refined panel gives 78.7% among plant-associated species. [src: plant_microbiome_ecotypes] These use different schemes and populations, so they are not directly comparable. In another project, ibd_phage_targeting, a verdict reversal was attributed entirely to category-schema choice and not to data changes. [src: ibd_phage_targeting] In gene_function_ecological_agora, a change of threshold framing changed how control classes were described but not the hypothesis outcome. [src: gene_function_ecological_agora]

## Open Directions

- Rebuild the cohorts with markers restricted to plant-specific functions. Test them against the neutral controls (*E. coli*, *M. tuberculosis*, *D. radiodurans*, *T. thermophilus*) and the non-plant genera to see whether the false dual-nature calls disappear.
- Enlarge the ground-truth panel beyond 7 vs 7 species, so the pathogenicity-ratio signal (p = 0.027) can be tested at a larger sample size.
- Fit dual-nature rate against genome size as a continuous covariate, with phylogenetic control, to separate the 54% versus 87% gradient from genuine plant adaptation.
- Define a negative-control gene category whose density does not scale with specialisation, and use it to calibrate the dual-nature rate.
- Test whether gene presence translates to expression in plant-associated genomes, since the classification rests on presence alone.
