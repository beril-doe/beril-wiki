---
type: "Concept"
description: "Whether the clinical over-representation in the AlphaEarth genome subset and the choice of species classification confound environment–gene content associations; stops at this ecotype comparison."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Clinical sampling bias in environment embedding analyses

Clinical genomes are over-represented among genomes with AlphaEarth embeddings. A hypothesis from env_embedding_explorer held that this bias explains the weak environment–gene content signal in the ecotype analysis. The ecotype_env_reanalysis tested that hypothesis directly and found it did not hold: the bias is real but does not confound the ecotype result. [src: ecotype_env_reanalysis] The evidence is one reanalysis of 213 species with a null result, so it is moderately strong. See also [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]] and [[entities/alphaearth-environmental-embeddings]].

## The bias in the AlphaEarth subset

Of 83,287 genomes with AlphaEarth embeddings, 38% are human-associated. [src: env_embedding_explorer, discoveries] That is 16,390 clinical genomes (20%), 13,466 gut genomes (16%) and 1,669 other human genomes (2%). [src: env_embedding_explorer] Environmental categories are much smaller: soil 6,073 (7%), marine 5,850 (7%) and freshwater 5,840 (7%). The env_embedding_explorer report attributes this to NCBI's bias toward pathogen sequencing. It says clinical isolates have good geographic metadata from epidemiological tracking, so they more often receive embeddings. [src: env_embedding_explorer, discoveries] It also says hospitals worldwide share similar satellite imagery, which makes human-associated embeddings homogeneous. The pooled distance curve (2.0x ratio) blends environmental and human-associated signals and is dominated by the 38% human fraction. The report cites Saha et al., 2023 for the general skew of public genome databases toward pathogens. It says the bias is known but had not been quantified for satellite-derived embeddings. [src: env_embedding_explorer]

Two caveats limit this picture. AlphaEarth covers only 28.4% of genomes and favours those with valid latitude and longitude. The 38% figure may not represent the wider NCBI or pangenome population. [src: env_embedding_explorer] A separate report also gives 28% coverage (83K/293K). [src: pathway_capability_dependency]

## The hypothesis and its test

env_embedding_explorer noted that the ecotype_analysis found a weak environment predictor of gene content (median partial correlation 0.0025). [src: env_embedding_explorer] It hypothesized that the clinical bias may partly explain this, because comparing genomes from interchangeable hospital environments would dilute the relationship. [src: env_embedding_explorer, discoveries] It proposed repeating the analysis on environmental samples only. [src: env_embedding_explorer]

The reanalysis was the first test of whether genome-level environment classification, rather than species-level manual assignment, changes the ecotype conclusion. It classified each species by majority vote of its genomes' harmonized environments. [src: ecotype_env_reanalysis] Of 224 species, 106 (47%) were majority human-associated, 47 (21%) majority environmental and 71 (32%) mixed/other. [src: ecotype_env_reanalysis, discoveries] The classification used 12 categories harmonized from 5,774 isolation_source values. [src: discoveries]

The result went against the hypothesis. Across 213 species, human-associated species had higher median partial correlations (0.084) than environmental species (0.051), with Mann-Whitney p=0.83. [src: discoveries] Continuous tests agree. The fraction of human-associated genomes did not correlate with partial correlation strength (Spearman rho=0.030, p=0.69). The fraction of environmental genomes did not either (rho=-0.085, p=0.25). The earlier ecotype_analysis (Dehal et al., 2026) found p=0.66 with a coarse manual classification, and the genome-level reanalysis confirmed the null at p=0.83. [src: ecotype_env_reanalysis] The report calls its classification more systematic than the manual one. It concludes that phylogeny dominates whatever the sample environment, and that the geographic signal in embeddings and the environment–gene content relationship are distinct phenomena. [src: discoveries] See [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]].

## Related evidence on classification choice

Other reports show that classification choice matters for resistance. In amr_environmental_resistome, among 823 species with genomes in at least 2 environments, clinical genome fraction predicted total AMR (antimicrobial resistance) cluster count (Spearman rho = 0.465, p = 2.2×10⁻⁴⁵). Environment–AMR coupling in AlphaEarth was strongest in clinical species (r = 0.177), then soil (r = 0.129), then aquatic (r = 0.061). [src: amr_environmental_resistome] Host-associated species carried more AMR genes per genome under two different environment classifications (Kruskal-Wallis, p < 0.05). [src: amr_strain_variation] These results concern AMR, not the ecotype partial correlations. They show clinical stratum can matter for some outcomes, even though it did not for ecotype gene content.

## Tensions

- env_embedding_explorer hypothesized that clinical bias partly explains the weak ecotype signal. [src: env_embedding_explorer] The reanalysis found no such effect and concluded the bias does not confound the relationship. [src: ecotype_env_reanalysis]
- The reanalysis proposes that embeddings may capture regional epidemiological patterns, for example in Klebsiella and Enterococcus, giving associations that are real but epidemiological rather than ecological. [src: ecotype_env_reanalysis] This is a proposal, not a measured result.

## Caveats

- Majority vote collapses within-species variation. A species with 51% gut genomes counts as human-associated. The continuous Spearman analysis addresses this and confirms the null. [src: ecotype_env_reanalysis] In amr_environmental_resistome, a clinical species may include environmental strains, and a 60–90% threshold sensitivity analysis mitigates this. [src: amr_environmental_resistome]
- The AMR clinical analysis is a species-level proxy, not a per-genome within-species comparison, which would require billion-row joins. [src: amr_environmental_resistome]
- Species with more genomes, often clinical, may have more power to detect weak correlations or inflated correlations. The report proposes genome count as a covariate. [src: ecotype_env_reanalysis]
- The GC-content report says sampling bias is substantial (57K clinical genomes vs 384 plant_microbiome). [src: gc_ecotype_ecology] It cannot exclude hidden confounders, such as geographic sampling bias correlated with isolation source, without transplant experiments. [src: gc_ecotype_ecology]

## Open Directions

- Add genome count as a covariate to the partial-correlation models, to close the power and inflation gap.
- Repeat the ecotype analysis on environmental-only genomes, as env_embedding_explorer proposed, to test whether signal is stronger there.
- Test whether embeddings encode regional lineage structure in Klebsiella and Enterococcus, to separate epidemiological from ecological association.
- Run a per-genome within-species comparison for AMR on a sampled subset, since the full join is too large.
