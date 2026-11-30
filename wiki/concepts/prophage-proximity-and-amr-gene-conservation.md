---
type: "Concept"
description: "Whether AMR genes located near prophage markers in gene neighborhoods are more often accessory (strain-variable) than distal AMR genes, including threshold sensitivity and heterogeneity; stops at species-level breadth patterns."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Prophage proximity and AMR gene conservation

This page asks whether AMR (antimicrobial resistance) genes near prophage markers in gene neighborhoods are more often accessory (strain-variable) than distal AMR genes. The evidence comes from one analysis, the prophage_amr_comobilization report. It finds a statistically significant but modest aggregate effect that depends on the distance threshold and varies across species. [src: prophage_amr_comobilization]

## Literature Context

The candidate papers establish a general background: prophages are mobile genetic elements that can carry and spread antibiotic resistance genes. Reviews describe prophages, plasmids, transposons, integrons and resistance islands as DNA elements that frequently carry resistance genes into sensitive organisms [PMID 12190884](https://pubmed.ncbi.nlm.nih.gov/12190884/). Lysogenic phages can disseminate resistance genes by horizontal gene transfer [PMID 36851563](https://pubmed.ncbi.nlm.nih.gov/36851563/). In Klebsiella pneumoniae, prophages are one of several mobile element classes that mediate transfer of resistance and virulence genes [PMID 40298401](https://pubmed.ncbi.nlm.nih.gov/40298401/). In ESKAPE pathogens, some prophages (sal3, phiCTX, SEN34) harbored aminoglycoside resistance genes (aadA, aac) [PMID 35349073](https://pubmed.ncbi.nlm.nih.gov/35349073/). In Streptococcus pyogenes, lytic phages can mediate transfer of antibiotic resistance by generalized transduction, and endogenous prophages are vectors for toxins and other virulence factors [PMID 31111820](https://pubmed.ncbi.nlm.nih.gov/31111820/).

Two papers add cautions. A mini-review on SOS-independent induction lists the gap between bioinformatic predictions of prophage-associated ARGs and their functional transmissibility as an unresolved debate [PMID 43032091](https://pubmed.ncbi.nlm.nih.gov/43032091/). A large genomic analysis of 540 Elizabethkingia anophelis genomes found an open pan-genome with many accessory genes. It reported resistance factors in both the core genome and accessory sets, with the accessory ones often associated with mobile genetic elements within specific lineages. Its mobilome included prophage elements among genetic islands, integrative and conjugative elements, and a small portion of plasmids [PMID 39472795](https://pubmed.ncbi.nlm.nih.gov/39472795/). That paper does not compare prophage-proximal with distal resistance genes.

Against this background, the corpus result is best read as an extension, not as confirmation. None of the candidate papers tests whether AMR genes near prophage markers are more strain-variable than distal ones, so the corpus gene-neighborhood analysis addresses a question the literature here leaves open. The report found proximal genes (within 10 genes) 67.6% accessory and distal genes 65.5% accessory, with a one-sided OR of 1.10 (p=0.005). That is a modest effect. The general idea that prophages carry resistance genes makes a link plausible, but the reviews do not predict its size, its sign at different distances, or its variation among species.

The threshold dependence and heterogeneity are novel relative to these papers. The corpus reports a reversal at very close range (OR=0.78 at 3 genes, OR=0.92 at 5 genes) and stronger effects at broader thresholds (OR=1.19 at 15 genes, OR=1.28 at 50 genes). Only 33 of 74 testable species show OR>1, and the median species-level OR is 0.85. The candidate papers do not speak to these patterns. The corpus hypothesis that broad-range signal reflects genomic islands is compatible with the reported role of genetic islands in the E. anophelis mobilome [PMID 39472795](https://pubmed.ncbi.nlm.nih.gov/39472795/), but this is only suggestive. The corpus caveats still apply: distances are gene ordinals, and only 20 genomes per species were sampled. The prediction-versus-function gap noted in [PMID 43032091](https://pubmed.ncbi.nlm.nih.gov/43032091/) also applies, because co-localization does not show that a gene is mobilized.

## Dataset and co-localization

The analysis covers 36,041 AMR gene instances across 100 species, with 20 genomes sampled per species and 1,953 genomes in total. Over half (55.7%) of AMR gene instances in the top-100 AMR-burdened species sit on contigs that also carry strict prophage markers. Among these co-localized genes, the median distance to the nearest prophage marker is 34 genes. [src: prophage_amr_comobilization]

Counts of AMR instances within each distance of a prophage marker:

| Threshold | Instances | Share of total |
|---|---|---|
| Within 5 genes | 1,991 | 5.5% [src: prophage_amr_comobilization] |
| Within 10 genes | 3,731 | 10.4% [src: prophage_amr_comobilization] |
| Within 20 genes | 7,137 | 19.8% [src: prophage_amr_comobilization] |
| Within 50 genes | 12,026 | 33.4% [src: prophage_amr_comobilization] |

## Aggregate association

Proximal AMR genes (within 10 genes) are slightly more often accessory (67.6%) than distal ones (65.5%). Proximal instances comprise 2,523 accessory and 1,208 core. Distal instances comprise 21,158 accessory and 11,152 core. The one-sided Fisher's exact test gives OR (odds ratio) = 1.10, p=0.005, with a bootstrap 95% CI (confidence interval) of [1.024, 1.185]. The report calls this modest, a 2.1 percentage point difference in accessory fraction, and heterogeneous across species. [src: prophage_amr_comobilization]

## Threshold sensitivity

The effect depends on the threshold. It is absent or reversed at very close range, with OR=0.78 at 3 genes and OR=0.92 at 5 genes. It strengthens at broader thresholds, with OR=1.19 at 15 genes and OR=1.28 at 50 genes. [src: prophage_amr_comobilization]

The report offers two hypotheses. Genes immediately adjacent to phage structural genes may be core phage components rather than recently acquired cargo. The broader 15–50 gene signal could capture genomic islands that hold both phage remnants and laterally transferred genes. The report says prior contig-level studies did not capture this nuance. [src: prophage_amr_comobilization]

## Heterogeneity across species

Species differ. Only 33 of 74 testable species have OR>1, and the median species-level OR is 0.85. This is a limit on the pooled result. Core/accessory labels come from species-level pangenome calling with motupan, so the same gene can have different conservation status in different species. [src: prophage_amr_comobilization]

## Context from related reports

Other reports bear on why conservation differs, but they do not test proximity. The amr_pangenome_atlas report describes acquired genes such as blaTEM, tet cassettes and ant(2'')-Ia as fully accessory, often 0% core. It also interprets COG (clusters of orthologous groups) P enrichment as heavy metal and antibiotic resistance being intertwined and often co-located on mobile elements. [src: amr_pangenome_atlas] The metal_specificity report finds a modest difference: specialized metal resistance genes are slightly more often accessory than general stress genes. [src: metal_specificity] The amr_fitness_cost report suggests that conservation reflects how and when genes were acquired rather than cost. [src: amr_fitness_cost] The amr_environmental_resistome report finds that clinical and human gut species carry 2.5× more AMR clusters than soil or aquatic species, with the excess almost entirely accessory. It interprets the more often accessory efflux and target-modification genes in clinical and gut bacteria as recent HGT-driven accumulation. [src: amr_environmental_resistome]

The amr_strain_variation report suggests a limit on acquisition-by-transfer readings. It proposes that putatively acquired AMR genes are more often inherited clonally within lineages than randomly acquired by horizontal gene transfer. [src: amr_strain_variation] For species-level breadth patterns, see [[concepts/prophage-density-and-amr-repertoire-breadth-across-species]].

## Caveats

- Distances are ordinal gene positions parsed from gene_id, not base pairs, so true genomic distances may differ. [src: prophage_amr_comobilization]
- The analysis sampled 20 genomes per species. The report says exhaustive analysis of all 293K genomes would strengthen the findings. [src: prophage_amr_comobilization]
- The related phage_defense_arsenal report notes that n_prophage_modules saturates at 7 for 35 % of species and is not a specific prophage count. [src: phage_defense_arsenal]
- That report also finds that the defense–prophage association varies phylogenetically, with the Actinomycetota effect ~3× weaker than the Campylobacterota effect. [src: phage_defense_arsenal]
- The prophage_ecology report says annotation-based identification likely inflates prophage prevalence, because it includes domesticated remnants and bacterial homologs of phage genes. [src: prophage_ecology]
- The false positive rate of that identification is uncharacterized. [src: prophage_ecology]

## Open Directions

- Re-run the proximity test on all genomes per species instead of 20, to check whether the OR of 1.10 and the threshold pattern hold. This closes the sampling gap.
- Repeat the analysis with base-pair distances rather than gene ordinals, to see whether the reversal at 3–5 genes survives.
- Model species-level ORs against covariates such as phylogeny, AMR burden and prophage marker density, to explain why only 33 of 74 species have OR>1.
- Separate core phage components from cargo near markers, for example by checking whether the closest neighbors are phage structural genes, to test the reversal hypothesis.
- Compare proximity effects between strict prophage markers and annotation-broad prophage definitions, to see how false positives change the result.
