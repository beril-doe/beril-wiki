---
type: "Concept"
description: "How using all genomes versus diversity-maximizing downsampling, missing-value exclusion and genome count change measured partial correlations and group comparisons; stops at ecotype partial correlations."
sources: ["summaries/amr_fitness_cost__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Genome sampling depth and downsampling effects on partial correlation estimates

Genome sampling depth and downsampling effects on partial correlation estimates. Dropping downsampling raised the median partial correlation from 0.003 to 0.081 across 183 species, yet the report holds the group comparison valid. [src: ecotype_env_reanalysis] Other reports show genome-count controls can strengthen an association or leave an effect standing, and that some bias remains after control. [src: microbeatlas_metal_ecology, pathway_capability_dependency] A genome-size control shrank one apparent association and reversed its sign. [src: phb_granule_ecology]

## Literature Context

Of the candidate papers, only one bears on this page. It is a review of Staphylococcus aureus phylogenomics [PMID 27751626](https://pubmed.ncbi.nlm.nih.gov/27751626/). The other two candidates concern a soybean pod borer genome and quadruplex single nucleotide polymorphisms in human gene expression. Neither addresses genome sampling or partial correlations, so they are not used here.

The S. aureus review says genome sequences have accrued in a haphazard manner. Sampling of natural variation is biased, and medical and epidemiological priorities drive it. As an example, it notes a strong bias toward sequencing epidemic lineages of methicillin-resistant S. aureus (MRSA) over sensitive isolates (MSSA) [PMID 27751626](https://pubmed.ncbi.nlm.nih.gov/27751626/). It also reports that sequencing more diverse genomes reveals a highly subdivided species. A handful of relatively clonal groups dominate particular geographical regions at any given moment [PMID 27751626](https://pubmed.ncbi.nlm.nih.gov/27751626/). The review is a qualitative abstract-level discussion. It gives no estimate of how sampling depth changes any correlation statistic.

This is **consistent** with the reanalysis's concern about uneven genome representation. The reanalysis used all genomes with embeddings, up to 3,505 per species. The original analysis used diversity-maximizing downsampling with a maximum of 250. The median partial correlation across all 183 species was 0.081 in the reanalysis and 0.003 in the original. The report also proposes that species with many genomes, often clinical, may have inflated correlations. The S. aureus review makes that suspicion plausible. If clinically driven sequencing concentrates genomes in a few dominant clones, then genome count may partly reflect lineage structure and not independent environmental variation [PMID 27751626](https://pubmed.ncbi.nlm.nih.gov/27751626/). This is an inference from a single-species review. It is not a test of the hub's claim.

The literature here does not speak to the other findings. These are the 27x magnitude difference, the NaN rates (10/47 = 21% for environmental species, 13/66 = 20% for Mixed/Other and 7/100 = 7% for human-associated), and the argument that missing-value exclusion would only strengthen the null result. Those claims are **novel** relative to these candidates, and they rest on one report. The proposals to compare downsampled and full-genome extraction and to add genome count as a covariate remain untested. The review supports their motivation, since sampling is biased toward clinical lineages. It does not show that either step fixes the bias. See [[entities/partial-correlation-of-environment-and-gene-content-distance]] and [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].

## Using all genomes versus downsampling

Dropping downsampling raised overall partial correlations a lot, but the report holds that the group comparison stays valid. The reanalysis used all genomes with embeddings, up to 3,505 per species. The original analysis used diversity-maximizing downsampling to at most 250. The median partial correlation across all 183 species was 0.081, against 0.003 in the original analysis. [src: ecotype_env_reanalysis]

The report calls this a 27x difference. It says absolute values are not comparable with the original. It argues the environmental versus human-associated comparison is still valid, because both groups use the same methodology. [src: ecotype_env_reanalysis]

The report offers these reasons for the shift. Larger samples detect weaker correlations. Without downsampling, the distance distributions change. It also proposes that species with more genomes, often clinical, have more power to detect weak correlations. These are explanations the report proposes. It also proposes comparing downsampled and full-genome extraction to explain the magnitude gap. [src: ecotype_env_reanalysis] See [[entities/partial-correlation-of-environment-and-gene-content-distance]] and [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].

## Missing-value exclusion

Species lost to NaN (not a number) partial correlations were unevenly spread across groups. Of 30 species with NaN values, the rate was 10/47 = 21% for Environmental, 13/66 = 20% for Mixed/Other, and 7/100 = 7% for Human-associated, the lowest. [src: ecotype_env_reanalysis]

The report says this filtering could slightly bias the comparison. It argues the bias would favor a stronger environmental signal, the opposite of what was observed. Correcting it would therefore only strengthen the null result. [src: ecotype_env_reanalysis]

A further exclusion limits coverage. [[entities/klebsiella-pneumoniae]] was dropped because gene cluster extraction exceeded Spark's maxResultSize, so it has no correlation data. [src: ecotype_env_reanalysis]

## Genome count as a confounder

Several reports control for genome count, with different outcomes. The ecotype reanalysis cautions that species with more genomes may have inflated correlations and proposes genome count as a covariate. [src: ecotype_env_reanalysis]

In the pathway analysis, the variable-pathway-count correlation with pangenome openness strengthened to partial Spearman rho=0.530 (p=2.83e-203) after controlling for genome count. The report calls genome count a critical confounder, since species with more genomes may appear to have more variable pathways from sampling depth alone. The report reads the strengthening as the raw correlation being partly suppressed by confounding. [src: pathway_capability_dependency] See [[concepts/pangenome-openness-and-its-correlates]].

Metabolic ecotype count also correlates with pangenome openness (partial rho=0.322, p=8.0e-07). The report says this survives the genome-count control. It interprets that as genuinely greater metabolic diversity, not just more sampled genomes, going with more open pangenomes. It also cautions that species with more sequenced genomes are more likely to show pathway variation and more ecotypes. Genome-count-adjusted partial correlations mitigate but do not fully remove this bias. [src: pathway_capability_dependency] See [[concepts/within-species-metabolic-ecotypes-from-pathway-variation]].

In the bacterial metal-type analysis, the genome-count covariate was borderline (p ≈ 0.07). The report concludes sampling depth contributes modestly but not dominantly, and genome count alone does not explain away the metal-type effect. [src: microbeatlas_metal_ecology]

## Genome size and sampling depth in other analyses

Controlling for genome size can greatly weaken an apparent association. For polyhydroxybutyrate (PHB) and niche breadth, the Spearman rho went from 0.106 (p = 1.77e-06) to -0.047 (p = 0.037). That is a 56.3% reduction with sign reversal, and the report names genome size as the primary driver. [src: phb_granule_ecology]

Residual confounding remains a risk even after control. In the prophage analysis, genome size is the dominant predictor of prophage burden (rho=0.717). The report says stratification and partial correlations leave residual confounding that cannot be excluded, because larger genomes have more genes of all types. [src: prophage_ecology] For metal clusters, normalizing by annotated clusters reduces but does not eliminate genome-size effects, because metal-tolerance functions correlate with total metabolic complexity. [src: bacdive_metal_validation] See also [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

Sampling depth also limits gene classification. With only 2–9 genomes, a gene present in all 9 is labeled core but could be accessory at larger sampling depth. [src: amr_fitness_cost]

## Open Directions

- Re-extract a subset of the 183 species both downsampled (max 250) and in full, and compare partial correlations species by species. This would show how much of the 27x gap comes from downsampling itself.
- Refit the environmental versus human-associated comparison with genome count as a covariate. This would test whether the clinical-species power effect inflates the human-associated correlations.
- Rerun the ecotype analysis at several fixed subsample sizes per species. This would map how partial correlation and NaN rate vary with genome count.
- Recover Klebsiella pneumoniae by chunked gene cluster extraction. This would show whether the largest clinical species changes the group comparison.
- Re-estimate core versus accessory status for the 2–9-genome species as genome sampling increases. This would measure how often a core label flips.
