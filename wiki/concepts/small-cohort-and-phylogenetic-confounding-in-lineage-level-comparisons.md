---
type: "Concept"
description: "Statistical power, genus clumping, taxonomy tier mismatches and cohort-construction biases limiting lineage-level genome-content comparisons."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md"]
---
# Small-cohort and phylogenetic confounding in lineage-level comparisons

Lineage-level genome-content comparisons are limited by small cohorts, genus clumping, taxonomy mismatches and cohort construction. Reports state these limits for the Bacillota_B anchor [src: bacillota_b_subsurface_accessory], the clay-confined cohort [src: clay_confined_subsurface] and the plant-microbiome markers. [src: plant_microbiome_ecotypes]

## Small cohorts and statistical power

Several reports state that their cohorts are small. The deep-clay Bacillota_B anchor has 10 genomes against a 62-genome soil baseline. The report considers Fisher's exact test (see [[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]]) adequate for large effects and calls the 547 enriched ortholog groups (OGs) robust. It says marginal effects with anchor counts of 3–5 should be treated descriptively, not inferentially. It also says the per-genus analysis is at the limit of statistical resolution, and that more clay-isolated Bacillota_B would improve power. BacDive expansion added no Bacillota_B in that run, so the anchor came almost entirely from an ncbi_env keyword search. [src: bacillota_b_subsurface_accessory] The clay-confined deep cohort has n=9 genomes, and only large effects (Cohen's d > 0.7) are reliably detectable in unfiltered comparisons. [src: clay_confined_subsurface]

Other reports state power limits in different designs:
- Rare Bacillota and Bacteroidota contamination isolates in BacDive limit power, because the culture collection is biased toward Pseudomonadota. [src: bacdive_metal_validation]
- The lab-tolerance versus field-abundance trend at contaminated Oak Ridge sites points the predicted way, but the small number of genera limits power. [src: lab_field_ecology]
- The upstream pangenome ecotype analysis may lack power for species with few genomes. [src: pangenome_openness]
- Smaller within-genus sample sizes limit power for many groups in the pathway-variation analysis. [src: pathway_capability_dependency]

## Genus clumping and phylogenetic confounding

The Bacillota_B anchor is genus-clumped: 3 BRH-c8a, 2 BRH-c4a, 2 Desulfosporosinus, Desulforudis, Ch130 and 1 other. The report says spanning four orders (Desulfotomaculales, Desulfitobacteriales, Ammonifexales, Thermacetogeniales) partly mitigates this but does not eliminate it. [src: bacillota_b_subsurface_accessory]

In the plant-microbiome report, plant association is heavily confounded with genus-level taxonomy. A logit model with genus fixed effects failed to converge for 0/14 markers. [src: plant_microbiome_ecotypes] In the metabolic-dependency report, the Salmonella and Phenylobacterium ecotype correlations suggest ecological selection, but phylogenetic confounding is possible without explicit correction. [src: metabolic_capability_dependency]

Other reports state related limits:
- 12 of 14 organisms in one selection are Proteobacteria, which limits generalizability. [src: annotation_gap_discovery]
- Another sample is mostly Proteobacteria plus one Deltaproteobacterium. [src: essential_metabolome]
- Genus-level pruning discards within-genus phylogenetic structure. [src: microbeatlas_metal_ecology]
- One report uses genus-level grouping from GTDB species clade names as a conservative phylogenetic control. Full phylum-level stratification would need the GTDB taxonomy table from the KBase Data Lakehouse. [src: pathway_capability_dependency]

Under cross-genus holdout, the ENIGMA bulk-feature univariate correlations gave zero predictive power. [src: genotype_to_phenotype_enigma]

## Taxonomy and identifier mismatches

eggNOG has no Bacillota_B-specific tier. Bacillota_B is defined by GTDB, while eggNOG uses NCBI taxonomy, so some enriched OGs sit at the coarse root level. The pangenome holds 334 Bacillota_B genomes, much smaller than the v1.1 plan's 6,700 estimate. [src: bacillota_b_subsurface_accessory] In the plant report, the original NB12 null result for within-species subclades came from an identifier mismatch. The tree table stores bare NCBI accessions, while genome_environment.csv uses GTDB prefixes. The report adds that missing tree coverage limits power for that question, whatever the method. [src: plant_microbiome_ecotypes]

## Cohort-construction bias

The Bacillota_B anchor is borehole- and porewater-dominated by construction. The comparison therefore cannot test whether rock-attached Bacillota_B differ in gene content. [src: bacillota_b_subsurface_accessory]

## Tensions

- The prophage–AMR report (antimicrobial resistance) reads the pan-phylogenetic consistency of the prophage density–AMR breadth association as arguing against phylogenetic confounding. [src: prophage_amr_comobilization] The metabolic-dependency report says confounding is possible without explicit correction. [src: metabolic_capability_dependency] The plant report could not fit genus-adjusted models. [src: plant_microbiome_ecotypes]

## Open Directions

- Add clay-isolated Bacillota_B genomes and rerun the per-genus enrichment, to see whether the anchor-count 3–5 effects hold up.
- Join the GTDB taxonomy table to run phylum-stratified analyses, replacing the genus-level proxy.
- Fit penalized or mixed-effect models for the plant-association markers, since the genus fixed-effects logit failed.
- Rerun the within-species subclade test with harmonised accessions, restricted to genomes that have tree coverage.
- Add a rock-attached Bacillota_B cohort to test the porewater-bias limit.
