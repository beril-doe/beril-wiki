---
type: "Concept"
description: "What laboratory knockout fitness data can and cannot say about rare or novel genes and about conservation, including coverage and condition biases."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Fitness measurement of novel singleton genes and assay limits

This page collects what laboratory knockout fitness data can and cannot say about novel singleton genes and about conservation, including coverage and condition biases. In one Fitness Browser analysis, novel singleton genes had near-zero mean fitness, which the report suggests means they are largely invisible to lab-based fitness assays under the tested conditions. [src: fitness_effects_conservation]

## What fitness shows for novel singleton genes

Novel singleton genes show near-zero mean fitness. The report suggests they are largely invisible to lab-based fitness assays, neither beneficial nor detrimental under the tested conditions. They are not systematically detrimental, and their mean fitness is similar to that of auxiliary genes. This is a null result, and it does not show the genes are neutral. Singleton or novel genes may lack fitness data because of poor transposon coverage rather than true neutrality. [src: fitness_effects_conservation]

The contrast between singletons and core genes is partly structural, since core genes cannot be singletons by definition. [src: costly_dispensable_genes] Short genes are harder to annotate and also harder to measure fitness for, because they have fewer TA sites. A gene-length difference (d = −0.432) may therefore partly explain other differences between truly dark and annotation-lag genes. [src: truly_dark_genes] In a separate report on field versus lab fitness, gene length is a much stronger predictor of core status than fitness effects from either field or lab conditions. [src: field_vs_lab_fitness]

## Cost versus lethality, and what fitness means

One report interprets the lab as capturing the cost of maintaining genes and the pangenome as capturing the evolutionary pressure to keep them. [src: conservation_fitness_synthesis] In Acinetobacter baylyi ADP1, RB-TnSeq (random barcode transposon sequencing) systematically disagrees with knockout experiments (κ<0 across all thresholds). The report attributes this to RB-TnSeq measuring fitness cost rather than lethality. [src: adp1_triple_essentiality] See [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality]] and [[entities/random-barcode-transposon-sequencing]].

Fitness importance is only a weak predictor of conservation. The report states that its statistically robust 16pp gradient still means conservation is only weakly predicted by fitness importance. [src: fitness_effects_conservation] Another report cites that analysis as finding that fitness breadth predicts conservation better than fitness magnitude. A related report found that condition-type stratification showed all Latent Capabilities become important under stress or limitation. [src: pathway_capability_dependency] The report says the failure of a repertoire score to predict metal fitness echoes Rosconi et al. (2022): gene essentiality is context-dependent and cannot be predicted from gene presence alone. [src: metal_fitness_atlas]

## Condition and coverage biases

Fitness Browser condition types are biased toward experimental convenience, not ecological relevance. [src: core_gene_tradeoffs] Conditions lean toward rich media and standard stresses, so many ecological niches are unrepresented. [src: fitness_effects_conservation] Condition-specific phenotype data are biased toward lab-testable conditions. [src: costly_dispensable_genes] Such bias may also inflate the latent pathway fraction in capability analyses. [src: metabolic_capability_dependency] Field competition, cross-feeding and syntrophy are absent from single-organism lab measurements. [src: lab_field_ecology]

Conditions also differ across organisms. MR-1 was tested under 121 conditions, which biases better-tested organisms toward higher prioritization scores. [src: functional_dark_matter]

Taxonomic coverage is narrow. One analysis covers 43 bacteria, mostly Proteobacteria, which limits generalizability. [src: fitness_effects_conservation] Another uses 48 organisms biased toward culturable Proteobacteria. Uncultured lineages, Actinobacteria and Firmicutes are underrepresented. [src: essential_genome] See [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]].

## Measurement artifacts

Single-gene knockouts do not capture epistatic interactions. [src: fitness_effects_conservation] Transposon insertions can cause polar effects on downstream genes, which may confound fitness for AMR (antimicrobial resistance) genes in operons. [src: amr_fitness_cost] Some strong phenotypes of truly dark genes may likewise reflect polar effects rather than the gene's own function. [src: truly_dark_genes] A gene that predicts growth across genera may show no fitness defect when disrupted in one strain. Redundant pathways, or a difference between the lab condition and the growth assay, could explain this. [src: genotype_to_phenotype_enigma]

## Open Directions

- Test whether singleton genes with good transposon coverage (many TA sites) still show near-zero fitness. This would separate true neutrality from poor coverage.
- Rerun the singleton and core contrast with gene length as a covariate or a matched set. This would remove the structural and length effects.
- Extend fitness data to Actinobacteria and Firmicutes and to uncultured lineages. This would test whether the near-zero singleton result holds beyond Proteobacteria.
- Add ecologically motivated conditions, or community co-culture, and check whether novel genes gain detectable fitness.
- Check polar effects, for example with operon-aware filtering, to see how many strong dark-gene phenotypes survive.
