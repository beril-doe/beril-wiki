---
type: "Concept"
description: "Whether root, rhizosphere and phyllosphere bacteria differ in functional marker content, including effect size, location-versus-dispersion decomposition and sensitivity to dominant genome-rich species."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/discoveries.md", "summaries/lignin_community_enrichment__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Compartment-specific functional differentiation of plant-associated bacteria

Plant compartments (root, rhizosphere, phyllosphere) do differ in the functional marker content of their bacteria, but the effect is much smaller than the first headline suggested. The original PERMANOVA (permutational multivariate analysis of variance) gave R² = 0.527 on a 25-marker panel; it fell to 0.072 once a few genome-rich species were removed, and the refined panel gives R² = 0.071. About 84% of the refined effect is real centroid shift. The report states that most of the original 0.527 was a taxonomic-sampling artifact of a few genome-rich species, not a community-wide signal. [src: plant_microbiome_ecotypes] Evidence comes mostly from one project, [[summaries/plant_microbiome_ecotypes__REPORT]], with genome-size confounding noted in other reports.

## Literature Context

The one candidate paper is a field study of tomato, and it bears on the hub's question only partly. It used high-throughput amplicon sequencing of field-grown tomato plants. It reported a three-microhabitat partition (phyllosphere, rhizosphere and root interior) that separated host-associated communities from the environmental microbiota [PMID 41537582](https://pubmed.ncbi.nlm.nih.gov/41537582/). It then applied shotgun metagenomics to rhizosphere specimens only. That analysis identified a "microhabitat effect", defined by a set of rhizosphere-enriched functions [PMID 41537582](https://pubmed.ncbi.nlm.nih.gov/41537582/). The abstract gives no effect size, variance fraction or dispersion test for either result.

The same paper describes an Acinetobacter sp. that emerged as a dominant member of the microbiota at the plant-soil continuum. A metagenome-assembled genome (MAG, a genome reconstructed from metagenomic reads) of Acinetobacter calcoaceticus was retrieved. Reads associated with that species pointed to plant-growth-promotion traits: phosphate solubilization, siderophore production and reactive oxygen species detoxification. These traits were similarly represented across tomato genotypes [PMID 41537582](https://pubmed.ncbi.nlm.nih.gov/41537582/). The abstract reports this enrichment alongside the functional signal. It does not show that the one organism produced the compartment-level functional profile, so the two should be read as associated and not as causally linked. The functions it lists as rhizosphere-enriched are mineral nutrient mobilization, adaptation to salinity and polymicrobial communities, and antimicrobial resistance genes [PMID 41537582](https://pubmed.ncbi.nlm.nih.gov/41537582/).

The corpus finding is that root, rhizosphere and phyllosphere bacteria differ in functional marker content, but only slightly. The refined PERMANOVA gave R² = 0.071, and the location-only db-RDA gave R² = 0.060, about 84% of that. This is **consistent in direction** with the tomato study. Both find that compartment or microhabitat structures community composition and function. The comparison is qualitative only. The tomato paper is a single crop, rests on amplicon and rhizosphere shotgun data, and gives no variance partition in its abstract. The corpus instead used genome-based marker panels across 607 species. The tomato result therefore cannot confirm or refute the 6% effect size.

The tomato paper does bear on the corpus's sensitivity result, but only as a loose parallel. The corpus found that R² fell from 0.527 to 0.072 when the top-3 genome-rich species per compartment were dropped. The tomato abstract describes one dominant, enriched taxon next to a functional signal. That is the kind of situation where dominant organisms might matter, but the abstract did not test whether removing Acinetobacter changes the microhabitat effect. This remains an open question. The corpus's other claims have no support in the candidate paper. These are the PERMDISP dispersion heterogeneity, the per-marker Fisher enrichments (ACC deaminase, T3SS, nitrogen fixation) and the 3 of 15 markers that passed the within-genus permutation null. For these the corpus is novel relative to the retrieved evidence.

## The original large effect and its correction

An early analysis reported that compartment explains 53% of variance (R²=0.53, pseudo-F=235, p=0.001) and called compartment the dominant driver of functional differentiation. Root was named the most functionally specialized compartment. [src: discoveries] The report's interpretation tied this to plant compartments acting as ecological filters. [src: plant_microbiome_ecotypes]

The report later called the original 0.527 an inflated-magnitude artifact of the Phase 1 panel and a few genome-rich species that dominated the distance matrix. The NB14 sensitivity analysis excluded the top-3 genome-rich species per compartment. R² fell from 0.527 to 0.072, an 86% loss, leaving a small residual effect that stayed significant at p = 0.001. The residual dropped once a handful of dominant rhizobial and Pseudomonas clades were removed. The full 607-species analysis with the refined panel gave 0.071, matching NB14's 0.072. The report attributes the gap from 0.527 to the marker panel and genome-count distribution, not to sample size. [src: plant_microbiome_ecotypes]

This fits the wider pattern that genome size confounds gene-content comparisons. See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]]. Other reports give parallel cases:
- In BacDive, host-associated metal scores were higher than expected, likely because large-genome Pseudomonadota pathogens (Pseudomonas, Klebsiella, Acinetobacter) have more KEGG-annotated gene clusters. [src: bacdive_metal_validation]
- In MicrobeAtlas, the log(n_species) effect lost significance (p = 0.37) once genome size was included, so it was partly mediated by genome size. [src: microbeatlas_metal_ecology]
- In the Oak Ridge cultivation gap, a 4-fold genome size difference (5.8 vs 1.5 Mbp) between cultured and MAG (metagenome assembled genome) cohorts was the dominant driver of the bias distribution. [src: oak_ridge_cultivation_gap]

## Location versus dispersion

PERMANOVA mixes location and dispersion effects, so a significant PERMDISP (permutational analysis of multivariate dispersions) test means R² is an upper bound. [src: lignin_community_enrichment, plant_microbiome_ecotypes] For compartments, the refined PERMANOVA gave pseudo-F = 23.2, p = 0.001, R² = 0.071, and PERMDISP gave F = 15.6, p = 0.001. An earlier PERMDISP (NB08) also found significant between-cohort dispersion heterogeneity (H=33.12, p=3.0e-7), so R²=0.53 may partly reflect variance differences. [src: plant_microbiome_ecotypes]

A db-RDA (a constrained ordination) on PCoA (principal coordinates analysis) scores of Jaccard distance over the refined 17-marker panel, with 607 plant-compartment species, gave location-only R² = 0.060 (p = 0.001, 999 permutations). A second statement gives it as 0.0595, which is 84% of the total PERMANOVA R². The ratio is 0.060 / 0.071 = 84%. The report concludes that about 84% of the effect is genuine centroid shift and 16% is dispersion heterogeneity. It judges the residual effect small but real and mostly location, not dispersion. [src: plant_microbiome_ecotypes]

Dispersion differs by compartment. Root species cluster most tightly (mean centroid distance 0.452), phyllosphere species are intermediate (0.503), and rhizosphere species are the most variable (0.528). The report's verdict on H1 is "weakly supported": compartments impose significant but small location shifts of about 6% of variance. [src: plant_microbiome_ecotypes]

## Prediction from markers

A Random Forest predicting compartment (root, rhizosphere, phyllosphere) from 25 binary markers reached 64.4% accuracy. That is above the 33% random baseline but far from deterministic, which the report reads as compartment being one of several factors shaping marker profiles. Cohort prediction reached 99.9% accuracy, but trivially, because cohorts are defined by marker presence. [src: plant_microbiome_ecotypes] A separate report on Pseudomonas also found only moderate accuracy for ecology classification. It attributes this to small class sizes, overlap between environment types such as soil and rhizosphere, and the coarse resolution of 62 GapMind pathways. [src: pseudomonas_carbon_ecology] The two classifiers differ in task and data, so I do not compare their accuracies.

## Per-marker enrichments

Per-function enrichments remain. The report says the revised decomposition does not contradict them. Only the headline R² was inflated. Fisher's exact tests ([[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]]) found 69 of 96 marker×compartment combinations significant (q<0.05). Even so, the PERMANOVA effect size should be treated as an upper bound. [src: plant_microbiome_ecotypes]

In the original Fisher framework (NB04), root species showed these odds ratios (OR): ACC (1-aminocyclopropane-1-carboxylate) deaminase 69.3, T3SS (type III secretion system) 65.6, nitrogen fixation 14.5 and quorum sensing 24.1. [src: discoveries, plant_microbiome_ecotypes] The report links the ACC deaminase enrichment to ethylene modulation in root colonization. See [[entities/acc-deaminase-acds]]. Phyllosphere species were enriched in T3SS with OR=10.7. The report reads T3SS enrichment in both root and phyllosphere as consistent with a dual pathogenic and symbiotic role. [src: plant_microbiome_ecotypes]

A separate report found acdS enrichment persisted in a strict rhizosphere-only sensitivity analysis. It used only genomes with "rhizosphere" or "root nodule" in the isolation source (OR = 10.6, q = 7.6e-38). [src: pgp_pangenome_ecology] The two analyses use different datasets, so I do not compare their odds ratios.

A within-genus label shuffle found only 3 of 15 markers (nitrogen fixation, ACC deaminase, T3SS) survived the strict permutation null. The report therefore says the 78.7% dual-nature rate and the compartment-specific enrichments should be read as genus-level genomic backgrounds of plant-associated lineages. They are not species-level evidence of plant adaptation. It says this does not invalidate the H1/H2 compartment and architecture findings. [src: plant_microbiome_ecotypes]

## Composition of the compartments

The report describes 1,136 plant-associated species classified across four compartments. [src: plant_microbiome_ecotypes] The genome census assigned species and genomes as follows.

| Compartment | Species | Genomes | Claim |
|---|---:|---:|---|
| Root | 292 | 2,446 | [src: plant_microbiome_ecotypes] |
| Rhizosphere | 160 | 941 | [src: plant_microbiome_ecotypes] |
| Phyllosphere | 157 | 1,334 | [src: plant_microbiome_ecotypes] |
| Endophyte | 29 | 291 | [src: plant_microbiome_ecotypes] |
| Plant_other | 498 | 2,983 | [src: plant_microbiome_ecotypes] |
| Total plant | 1,136 | 7,995 | [src: plant_microbiome_ecotypes] |

Root is dominated by rhizobia: Rhizobium (47 species), Mesorhizobium (45) and Bradyrhizobium (41). The report calls these well-characterized nitrogen fixers that validate its compartment classification. See [[entities/bradyrhizobium]] and [[entities/bacterial-nitrogen-fixation-nif-genes]]. Sphingomonas (16 species), Methylobacterium (13) and Pseudomonas_E (13) dominate the phyllosphere. The report says the Sphingomonas and Methylobacterium dominance matches Knief et al. (2012), who identified methylotrophy as the defining phyllosphere function. Pseudomonas_E is the only genus with significant presence across all compartments. The report says its H1 signatures align with Trivedi et al. (2020) and Knief et al. (2012), and extend them to 1,136 species. [src: plant_microbiome_ecotypes]

## Caveats

- Compartment labels rest on NCBI isolation_source metadata of variable quality and coverage. [src: plant_microbiome_ecotypes]
- Endophyte species (n=29) fell below the 30-species threshold. [src: plant_microbiome_ecotypes] The report proposes more targeted isolation to expand the endophyte compartment and allow a full four-way comparison. [src: plant_microbiome_ecotypes]
- The planned genus-level logistic-regression phylogenetic control failed because of an undefined logit import. The H1 enrichments are not phylogenetically controlled beyond the PERMANOVA test itself. [src: plant_microbiome_ecotypes]

## Open Directions

- Rerun the db-RDA and PERMDISP after dropping each dominant genus in turn (Rhizobium, Mesorhizobium, Bradyrhizobium, Pseudomonas_E). This would show which lineages carry the remaining 6% location shift.
- Complete the genus-level logistic-regression phylogenetic control that failed on the logit import. This would test whether per-marker enrichments such as acdS survive lineage control.
- Add a genome-size covariate to the compartment models. This would separate size confounding from compartment signal, as the BacDive and MicrobeAtlas cases suggest.
- Reclassify compartments with independent metagenomic evidence and add endophytes. This would address the weak isolation_source metadata and the sample shortfall. See [[concepts/isolation-metadata-versus-metagenomic-cross-validation-of-plant-associated-taxa]].
- Test whether the 64.4% Random Forest accuracy changes when dominant genera are removed. This would show how much compartment prediction depends on a few lineages.
