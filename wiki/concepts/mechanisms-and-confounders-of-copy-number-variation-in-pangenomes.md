---
type: "Concept"
description: "Alternative explanations (transposase-driven expansion, dosage selection, neutral tolerance) and technical caveats (paralog clustering threshold, assembly quality, sampling) for observed multi-copy rates; stops at proposed tests."
sources: ["summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md"]
---
# Mechanisms and confounders of copy-number variation in pangenomes

Mechanism and caveat evidence for multi-copy rates in bacterial pangenomes comes mainly from one report's own caveats, with a pilot null-model result from a second report. [src: gene_copy_number_variation, gene_function_ecological_agora] The report's alternative explanations are hypotheses it proposes to test, not established findings. [src: gene_copy_number_variation] See [[concepts/paralog-expansion-and-gene-copy-number-constraint]] for the main result and [[summaries/gene_copy_number_variation__REPORT]] for the source report.

## Literature Context

The candidate papers bear mainly on the mechanisms the hub proposes: neutral tolerance, dosage selection and mechanistic bias. None of them is a pangenome-scale bacterial survey. A recent review argues that bacterial gene duplications are not neutral raw material for new genes. It says they have strong direct and indirect fitness effects and often let cells transiently "make more of the same" [PMID 42842575](https://pubmed.ncbi.nlm.nih.gov/42842575/). The review also says tandem duplications arise at frequencies orders of magnitude higher than SNPs and collapse at an even higher rate. Extra copies slow divergence, act with purifying selection as a force of conservation, and may facilitate bet-hedging in fluctuating environments [PMID 42842575](https://pubmed.ncbi.nlm.nih.gov/42842575/). This is a review abstract, not a new measurement.

Experimental work in Acinetobacter baylyi ADP1 supports the dosage-selection reading in one organism. Selection for high expression of catabolic genes yielded 49 amplification mutants from five genomic contexts. Amplicon size ranged from 18-271 kb and copy number from 2-105. Amplicon features depended on genomic position and sequence context [PMID 22211470](https://pubmed.ncbi.nlm.nih.gov/22211470/). In the 19 mutants whose amplicon-boundary sequences were examined, the boundaries reflected illegitimate recombination. Steady-state duplication frequencies under non-selective conditions were 10^-4 to 10^-5, which the authors read as spontaneous duplication being a major source of genetic variation [PMID 22211470](https://pubmed.ncbi.nlm.nih.gov/22211470/). This is a laboratory system with selected loci.

Two eukaryotic papers give analogies for the hub's neutral and mechanistic alternatives. In human copy number variants, genic biases were best explained by reduced purifying selection (Hill-Robertson interference) rather than positive selection, and CNVs frequently coincided with segmental duplications [PMID 18687881](https://pubmed.ncbi.nlm.nih.gov/18687881/). In zebrafish, MBL-like gene copy-number polymorphism was found with haplotype-specific variation. Genomic analysis there suggested that duplication and retroviral insertion were factors in the cluster's evolution, and that mutation and/or deletion were possible contributors [PMID 17943278](https://pubmed.ncbi.nlm.nih.gov/17943278/). Both are non-bacterial and only analogical.

The corpus's gene_copy_number_variation report sits consistently with this literature, and it extends it. It treats transposase-driven expansion, dosage selection and neutral tolerance as untested hypotheses. That fits the view that copy-number change has several drivers, including recombination and mobile elements [PMID 22211470](https://pubmed.ncbi.nlm.nih.gov/22211470/) [PMID 17943278](https://pubmed.ncbi.nlm.nih.gov/17943278/). Its observation that adaptive COGs, especially L at a species-level median of 1.12%, show 20-30× the housekeeping multi-copy rate is not tested by any candidate. The human result [PMID 18687881](https://pubmed.ncbi.nlm.nih.gov/18687881/) supports the report's caution that enrichment alone does not show positive selection. The review's emphasis on transience and high collapse rates [PMID 42842575](https://pubmed.ncbi.nlm.nih.gov/42842575/) suggests a further caveat. Between-genome multi-copy rates from a 90% AAI clustering could reflect unstable, recently arisen duplications rather than retained paralogs. The report's proposed tests are the IS versus repair split, dN/dS on paralog pairs and Fitness Browser correlations. They remain novel relative to these papers. The agora report's null-model results have no counterpart in the candidates.

## The observation to be explained

The gene_copy_number_variation report found that adaptive bacterial COGs (clusters of orthologous groups), especially L (repair/mobile) with a species-level median of 1.12%, showed 20–30× the housekeeping multi-copy rate. The report notes that COG L contains transposases, integrases and IS elements, which are known to expand in bacterial pangenomes. [src: gene_copy_number_variation] See [[entities/cog-category-l-replication-recombination-and-repair]] and [[entities/insertion-sequence-elements]].

## Competing mechanisms

### Transposase-driven expansion

The report reads its L-dominance and adaptive-accessory enrichment as consistent with the same transposable-element expansion mechanism operating across the bacterial tree of life. It cites Sotiropoulos et al. 2026, who reported high levels of TE insertion driving accessory-gene copy-number variation in wheat pathogens. If the L effect concentrates in IS elements, the report says the story becomes "transposition-mediated CNV" rather than "adaptive paralogy". That distinction matters for the dosage-balance interpretation. To test this, the report proposes splitting COG L clusters into IS-element loci and true DNA repair loci (recA, mutL, uvr*). It would use bakta_amr or genomad_mobile_elements cross-references, if available in the current KBase Data Lakehouse migration state. [src: gene_copy_number_variation] See also [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]].

### Dosage selection

The report also finds its result consistent with dosage-driven amplification of environmentally responsive genes, since adaptive-accessory clusters are the main site of copy-number variation. Elliott, Cuff & Neidle 2013 discussed positive selection for gene dosage in microbial genome amplification. The report proposes a Fitness Browser analysis on the ~30 Fitness Browser–pangenome-linked species. For paralog-expanded clusters in the link table, it would ask whether paralog copy count correlates with fitness in the relevant conditions. The report says this would connect its CNV observations to the dosage-selection story of Elliott, Cuff & Neidle 2013. [src: gene_copy_number_variation] See [[entities/fitness-browser]].

A separate report, gene_function_ecological_agora, extends a low-paralogy-under-dosage-constraint result to low recent acquisition under dosage constraint, calling both manifestations of the same selective regime. [src: gene_function_ecological_agora] This is that report's interpretation, not a direct test.

### Neutral tolerance and the limit of the data

The report does not test direct positive selection on copy number. Its observations fit three readings:
- purifying selection against dosage imbalance for housekeeping paralogs;
- neutral tolerance for adaptive paralogs, plus positive selection on some of them;
- mechanistic bias, with adaptive genes physically near mobile elements. [src: gene_copy_number_variation]

Telling these apart would require dN/dS on paralog pairs and mobile-element context data. [src: gene_copy_number_variation]

## Technical caveats

### Paralog clustering threshold

The gene clusters come from motupan at 90% AAI. Recent paralogs diverged by less than 10% merge into one cluster, and their copy number is counted. Ancient paralogs diverged by more than 10% appear as separate clusters, so their functional relatedness is lost. The analysis therefore captures operationally recognized paralogs, not phylogenetically complete ones. [src: gene_copy_number_variation]

### Assembly quality

Fragmented MAGs (metagenome assembled genomes) can split a paralog family across contigs and inflate multi-copy counts. They can also merge paralogs and deflate counts. Because the metrics are per-cluster-per-genome counts, contig artifacts enter linearly. The report does not condition on checkm_completeness or contig N50. It says a robustness pass on the tightest-quality genome subset would strengthen the claim. It proposes restricting to checkm_completeness ≥ 95 and checkm_contamination ≤ 2 and rerunning NB03 to check whether fragmented assemblies inflate the L effect. [src: gene_copy_number_variation] See [[concepts/genome-type-and-sampling-bias-in-metagenome-assembled-genome-surveys]].

### Sampling and outlier species

The Spirochaetota pilot species Borreliella burgdorferi was kept but flagged as a multi-partite-genome outlier. Its plasmid-borne duplication raises housekeeping and adaptive rates together, which breaks the direction test. The report's rate metric is also between-genome. It proposes a within-genome analysis on species with 200+ high-quality genomes, testing whether adaptive clusters have heavier-tailed copy-count distributions than housekeeping ones. [src: gene_copy_number_variation] See [[concepts/sampling-scope-and-generalizability-of-pangenome-wide-tests]].

## Null-model evidence from the agora report

The gene_function_ecological_agora report concludes that its clade-matched neutral-family null detects real paralog expansion above the cohort baseline. It also says the producer null separates dosage-constrained genes from typical paralog-expansion patterns. [src: gene_function_ecological_agora] In the pilot UniRef50 raw paralog-count analysis, natural_expansion families were above the cohort mean at every rank shown:

| Rank | n | Observed mean | Cohort mean | Raw Δ | % above cohort | Producer z |
|---|---|---|---|---|---|---|
| phylum | 457 | 1.77 | 1.27 | +0.50 | +39.5% | +0.55 [src: gene_function_ecological_agora] |
| class | 482 | 1.74 | 1.28 | +0.46 | +36.0% | +0.50 [src: gene_function_ecological_agora] |
| order | 654 | 1.56 | 1.28 | +0.28 | +22.3% | +0.31 [src: gene_function_ecological_agora] |

This validation is circular. natural_expansion is selected for paralog count ≥ 3 and then tested against a null designed to detect paralog expansion. [src: gene_function_ecological_agora]

## Open Directions

- Split COG L clusters into IS-element loci and true DNA repair loci, using mobile-element cross-references, to test whether the signal is transposase-driven.
- Restrict to high-completeness, low-contamination genomes and rerun NB03, to test whether fragmentation inflates the L effect.
- In species with 200+ high-quality genomes, compare copy-count distributions conditional on cluster presence between adaptive and housekeeping clusters.
- Correlate paralog copy count with fitness in the ~30 Fitness Browser–pangenome-linked species, to test dosage selection.
- Run dN/dS on paralog pairs together with mobile-element context to separate purifying, neutral and mechanistic explanations.
- Test the natural_expansion null on families not selected for paralog count ≥ 3, to remove the circularity.
