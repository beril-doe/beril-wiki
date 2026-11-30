---
type: "Concept"
description: "How shared ancestry inflates co-occurrence of gene pairs and how distance stratification limits separating functional coupling from phylogenetic signal."
sources: ["summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md"]
---
# Phylogenetic confounding of gene co-occurrence

This page covers how shared ancestry inflates co-occurrence of gene pairs and how distance stratification limits separating functional coupling from phylogenetic signal. The evidence comes mostly from one report, [[summaries/cofitness_coinheritance__REPORT]], plus caveats and partial controls from other reports. Cofit-pair phi is higher among near genomes, as expected from shared ancestry, but the missing far stratum limits separation of coupling from ancestry. [src: cofitness_coinheritance]

## Literature Context

The candidate papers address a related but distinct problem from the hub's. They ask whether taxon-level co-occurrence is associated with horizontal gene transfer (HGT, the movement of genes between lineages). They do not treat gene-pair co-occurrence in general, and they do not test fitness-based coupling. Their starting point is that co-occurring taxa have long been appreciated to undergo HGT more often, and that phylogenetic relatedness, among other factors, confounds this association. The study analyzed 15,339 marine prokaryotic genomes, mainly bacteria, together with metagenomic reads from 1,862 ocean samples. The same abstract appears under two PMIDs: [PMID 41279647](https://pubmed.ncbi.nlm.nih.gov/41279647/) and [PMID 41378915](https://pubmed.ncbi.nlm.nih.gov/41378915/).

The authors report an expected negative association between HGT rates and phylogenetic distance. They detected an association between co-occurrence and phylogenetic distance only for closely related taxa. They present this as refining an earlier reported trend, which they restrict to closely related taxa rather than a pattern across all taxonomic levels, at least within marine environments. The co-occurrence–HGT association remained significant after controlling for phylogenetic distance and measured environmental variables ([PMID 41279647](https://pubmed.ncbi.nlm.nih.gov/41279647/); [PMID 41378915](https://pubmed.ncbi.nlm.nih.gov/41378915/)). These are abstract-level findings from marine data, so they do not transfer automatically to the species-level pangenomes in the hub.

The hub's findings are broadly consistent with this literature in one respect and extend it in another. The cofitness_coinheritance report found higher cofit pair phi among near genomes (mean=0.102) than medium genomes (mean=0.067), and it attributed the difference to shared ancestry. That is directionally consistent with the marine result that the phylogeny–co-occurrence link is concentrated in closely related taxa. The comparison is loose, though. The marine study measures taxon co-occurrence across samples, and the hub measures gene-pair co-inheritance within species. The hub's distance strata are also defined differently, by branch distance within species.

The hub's limitation is not addressed by the candidate papers. Distance stratification was computed for only 7 of 9 organisms, and most species had no genomes in the far stratum (>0.05 branch distance). The hub therefore cannot fully separate functional coupling from phylogenetic signal. The marine study shows that an association can survive explicit control for phylogenetic distance. The hub has not shown the equivalent for fitness-measured coupling, so that question remains open. The Coinfinder comparison proposed in the hub's open directions would be a more direct test. The candidates give no evidence on Coinfinder, on co-fitness, or on near-clonal species such as Ddia6719, so those parts of the hub are neither supported nor contradicted by them.

## Distance stratification in the co-inheritance analysis

Cofit-pair phi was higher among near genomes (mean=0.102) than medium genomes (mean=0.067), as expected from shared ancestry. The report asks whether fitness-measured coupling predicts the associations that Coinfinder would detect. Whelan et al. (2020) developed Coinfinder to detect pangenome gene associations while controlling for phylogeny (PMID: 32100706). [src: cofitness_coinheritance] See [[concepts/co-fitness-as-a-predictor-of-gene-co-inheritance-in-pangenomes]] for the wider question.

Low genome diversity did not prevent detection. Ddia6719 had the strongest signal (delta=+0.093) despite being near-clonal (ANI 99.47%), because it kept enough accessory gene variation. The report says the same of Ddia6719 and pseudo3_N2E3. [src: cofitness_coinheritance]

## Limits of stratification

Stratification was computed for 7 of 9 organisms. Most species lack genomes in the far stratum (>0.05 branch distance). This absence limits how fully the report can separate functional coupling from phylogenetic signal. The report proposes resolving the reference-genome mapping to enable phylogenetic distance stratification. [src: cofitness_coinheritance]

Coverage gaps appear elsewhere. Only 18/65 plant-associated species with ≥20 genomes have distance pairs in kbase_ke_pangenome.phylogenetic_tree_distance_pairs. [src: plant_microbiome_ecotypes] See [[entities/kbase-ke-pangenome]].

## Other controls and how far they go

Other reports use weaker or different controls, each with a stated limit.

- cazyme_pangenome_ecology used non-parametric within-phylum stratification. It did not use formal phylogenetic regression such as PGLS (phylogenetic generalized least squares), which would require a resolved tree for 9,347 species. [src: cazyme_pangenome_ecology]
- In gc_ecotype_ecology, 32 species (82%) of 39 testable species remained p < 0.05 under continuous phylogenetic regression. The report reads this as evidence against clone-cluster definition artifacts. [src: gc_ecotype_ecology]
- In plant_microbiome_ecotypes, odds ratios fell after phylogenetic control (COG3569: 8.92→6.01). The report reads this as partial confounding, because plant-associated species cluster taxonomically, but says substantial ecological signal persists. [src: plant_microbiome_ecotypes] See [[entities/cog3569]].
- In lanthanide_methylotrophy_atlas, soil-sediment xoxF enrichment within Acidobacteriota survives (within-phylum OR=2.16, p_BH=2.2 × 10⁻⁵). The report suggests part of the broader soil signal is not pure phylogenetic confounding. [src: lanthanide_methylotrophy_atlas]
- In comprehensive_metal_ecology, the moderate phylogenetic signal (λ = 0.757) is read as meaning shared ancestry partly, but not entirely, explains the metal-gene density–niche breadth relationship. [src: comprehensive_metal_ecology]
- prophage_amr_comobilization reads the pan-phylogenetic consistency of its association as arguing against phylogenetic confounding. [src: prophage_amr_comobilization]

## Reports that flag unresolved confounding

- ecotype_functional_differentiation: gene-content ecotypes may be within-species phylogenetic substructure. Without within-species phylogenetic controls, adaptive ecotypes cannot be told from demographic subpopulations. [src: ecotype_functional_differentiation]
- phage_defense_arsenal: categorical phylum control is coarse. A full phylogenetic-mixed model would test whether the arms race is independent of shared ancestry or partly a within-genus pattern amplified to look cross-phylum. [src: phage_defense_arsenal]
- phb_granule_ecology: the H1a environmental enrichment is robust to genome size stratification. The report says phylogenetic logistic regression would further strengthen it. [src: phb_granule_ecology]
- metal_fitness_atlas: multiple Pseudomonas fluorescens strains inflate apparent cross-species conservation through non-independence. [src: metal_fitness_atlas]

## Tensions

- Some reports read their results as surviving phylogenetic control: the results held under phylogenetic regression [src: gc_ecotype_ecology] and within Acidobacteriota. [src: lanthanide_methylotrophy_atlas] Separately, one report argues from pan-phylogenetic consistency, without reporting a phylogenetic control, that confounding is unlikely. [src: prophage_amr_comobilization] Others state that the control was too coarse or too partial to settle the question. [src: phage_defense_arsenal, ecotype_functional_differentiation, cofitness_coinheritance]
- The co-inheritance report sees the expected ancestry effect in near versus medium genomes. [src: cofitness_coinheritance] It cannot test the far stratum. [src: cofitness_coinheritance]

## Open Directions

- Resolve the reference-genome mapping in the co-inheritance data, then recompute stratified phi for all 9 organisms. This addresses the 7-of-9 limit.
- Add species with far-stratum genomes, or sample more distant genomes, to test whether cofit-pair phi falls further with distance.
- Replace phylum-level partial correlation in the phage-defense analysis with a phylogenetic mixed model. This tests whether the arms race is within-genus.
- Rerun the ecotype analysis with core-genome trees to separate adaptive ecotypes from demographic subpopulations.
- Fit PGLS on the cazyme data if a resolved species tree becomes available.
