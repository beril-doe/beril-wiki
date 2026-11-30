---
type: "Organism"
description: "Genus with low growth rate across conditions and unreliable predictions, prioritized for additional growth experiments."
sources: ["summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Microbacterium

This page covers the genus Microbacterium. In the ENIGMA growth-prediction work it grows in few conditions and its predictions are unreliable, so it is prioritized for new growth experiments. [src: genotype_to_phenotype_enigma] In the plant-microbiome dossier it has a dual-nature cohort assignment. [src: plant_microbiome_ecotypes] Each theme rests on one report.

## Key facts

- Microbacterium has a 23% growth rate across tested conditions. Its predictions are among the least reliable in the current model. [src: genotype_to_phenotype_enigma]
- The growth model's high-confidence errors concentrate in specific genus × condition-class cells. Microbacterium on nucleosides is one of them. [src: genotype_to_phenotype_enigma]
- The model has 1,276 high-confidence errors in total. The cells include Methylobacterium on amino acids, Sphingomonas on complex carbons and Microbacterium on nucleosides. [src: genotype_to_phenotype_enigma]
- Interaction features improve predictions most for Microbacterium (+0.088) and Sphingomonas (+0.074). [src: genotype_to_phenotype_enigma]

## Role in active learning

Active learning ranks experiments by error × uncertainty × field relevance. The ranking gives a 50-experiment list. It prioritizes organic acids (fumaric, melibionic, itaconic), nitrate and low-pH-relevant substrates. Prescottella and Microbacterium are the most informative test genera. [src: genotype_to_phenotype_enigma]

The proposal targets the two genera with the least reliable current predictions, Prescottella (16%) and Microbacterium (23%). Adding data for these genera would disproportionately improve cross-genus generalization. [src: genotype_to_phenotype_enigma]

The weighting turns generic machine-learning uncertainty into bioremediation priorities: nitrogen cycling, organic acid metabolism and low-pH compatibility. The deliverable is the 50-experiment list, which pairs conditions such as fumaric acid, melibionic acid and nitrate with Prescottella and Microbacterium. [src: genotype_to_phenotype_enigma] See [[concepts/active-learning-for-selecting-growth-experiments-from-model-errors]] and [[summaries/genotype_to_phenotype_enigma__REPORT]].

## Plant association

In the plant-associated genus dossier, Microbacterium has 19 plant-associated species and a dual-nature cohort assignment. Its PGP (plant growth promoting) ratio is 0.50. Its cluster-robust markers are cellulase, effector, phenazine and phosphate-sol. It has 84 MGnify soil BGCs (biosynthetic gene clusters). The dossier lists no H7-significant species and no H6-significant species–host pair for it. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]] and [[summaries/plant_microbiome_ecotypes__REPORT]].
