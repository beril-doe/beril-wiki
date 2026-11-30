---
type: "Concept"
description: "Whether the transcript (RNA) functional pool responds more strongly to a perturbation such as warming than the genome (DNA) pool, including confounds from design and timing; stops at individual gene findings."
sources: ["summaries/harvard_forest_warming__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md"]
---
# DNA versus RNA pool sensitivity to environmental perturbation

The Harvard Forest warming study asked whether the transcript (RNA) functional pool responds more strongly to warming than the genome (DNA) pool. Once a horizon × incubation confound is removed, the answer is no: the two pools show comparable treatment effects. The result comes from one site and one timepoint, and the report lists sample-size and design limits (see Design limits). [src: harvard_forest_warming]

## Literature Context

The candidate papers do not directly compare DNA-pool and RNA-pool sensitivity to warming in paired samples, so none of them tests the hub's central question. They do show that warming, or climate stress, is usually studied with metagenomics, metatranscriptomics or both, and that the two layers are often read together.

In Arctic peat microcosms incubated over a 1 to 30 °C gradient, metatranscriptomic, metagenomic and metabolic profiling were combined. The authors report that the CH4 production rate at 4 °C was 25% of that at 25 °C, and that the microbial community shifted in structure, metabolic network and trophic interactions with temperature [PMID 25918393](https://pubmed.ncbi.nlm.nih.gov/25918393/). A study of river sediment used 13C-lignin and 13C-vanillin stable isotope probing. It reports that higher temperature raised CO2 emissions and the abundance and activity of putative lignin decomposers. It also reports rising transcriptional abundance of some carbon-cycling genes [PMID 40170118](https://pubmed.ncbi.nlm.nih.gov/40170118/). A Central European field study used metagenomics over the summers of 2014-2019. Extreme heatwaves and droughts in 2018-2019 changed the structure, assembly and function of the soil microbiome. Candidate drought-associated genes were checked by metatranscriptomics in 2022. The +0.6 °C warming and altered-precipitation scenarios produced a similar pattern of change, but to a much lesser extent [PMID 37419993](https://pubmed.ncbi.nlm.nih.gov/37419993/). An earlier metagenomic and metatranscriptomic survey of two Arctic peat soils found that the gene pool for polymer degradation resembled that of temperate and subtropical soils [PMID 22955232](https://pubmed.ncbi.nlm.nih.gov/22955232/). That paper is descriptive and not a warming comparison.

The corpus's Harvard Forest finding sits mostly outside this literature and partly extends it. Those studies report responses in transcripts, genes or community structure, but none of the abstracts quantifies treatment variance for DNA and RNA side by side. The hub's paired comparison found comparable treatment R² of 10-13% once the horizon × incubation confound was removed. It is a single-site, single-timepoint null for the hypothesis that RNA is more sensitive, so it is novel in design rather than contradicted by these papers.

The peat and sediment reports show transcript-level responses to temperature in manipulated experiments. Those responses are not set against a DNA-pool response, so they neither support nor contradict the hub's null. The corpus's proposal that decades of chronic heating let genome content catch up with transcript changes is not tested by any candidate. The extreme-summer study covers a much shorter span and reports only a modest metagenomic shift under the mild warming scenario. The hub's explanations therefore remain hypotheses. The candidates also do not address the hub's tension with Roy Chowdhury et al. (2021).

## The paired-sample comparison and its confound

The report states this is the first explicit paired-sample comparison of DNA-pool and RNA-pool warming-response variance at Harvard Forest. Its sensitivity check shows that the apparent DNA-versus-RNA imbalance is largely a horizon × incubation artifact. [src: harvard_forest_warming]

In the paired n=25 subset, treatment PERMANOVA (permutational multivariate analysis of variance, see [[entities/permanova]]) gave pseudo-F of 3.12 in DNA (R²=11.9%, p=0.020). RNA gave pseudo-F of 0.76 (R²=3.2%, p=0.60). That seemed to contradict the original hypothesis H1 (RNA shifts more than DNA) in the opposite direction. But the paired subset confounds horizon with incubation, because every organic sample is incubated and every mineral sample is direct. [src: harvard_forest_warming]

## Direct-only sensitivity analysis

Using direct samples only removes the incubation confound. The results are:

| Pool × horizon | n | F | R² | p |
|---|---|---|---|---|
| DNA × mineral | 14 | 1.75 | 12.7% | 0.081 [src: harvard_forest_warming] |
| RNA × mineral | 11 | 1.15 | 11.4% | 0.254 [src: harvard_forest_warming] |
| RNA × organic | 14 | 1.33 | 10.0% | 0.190 [src: harvard_forest_warming] |

After this correction, DNA and RNA pools show comparable treatment R² (10-13%). This differs from the uncorrected paired n=25 result above, where DNA R² was 11.9% and RNA R² was 3.2%. H1 is not supported once the confound is removed. The transcript pool is not more sensitive than the genome pool at this sample size and timepoint. [src: harvard_forest_warming]

## Proposed explanations

These are the report's proposals, not tested results.

- **Compositional turnover.** H1 assumes regulatory response precedes community turnover. The Barre Woods plots have been heated since ~1991, and the report argues 25 years is enough for genome content to reflect warming-selected lineages. [src: harvard_forest_warming]
- **Transcript noise.** All samples came from one date (2017-05-24). Transcript abundances respond to short-timescale conditions such as moisture pulses, root exudates and diurnal temperature. [src: harvard_forest_warming]
- **DNA as a chronic-signal readout.** The report argues the DNA pool integrates over years and is a cleaner readout of the chronic +5°C signal. [src: harvard_forest_warming]
- **Rare-organism repertoire.** The metatranscriptome assembly recovered 14,302 distinct KOs (KEGG orthologs) versus 12,863 in the metagenome. [src: harvard_forest_warming] The report proposes that this richer rare-organism repertoire raises per-KO variance under relative-abundance analysis and lowers power to detect treatment shifts. [src: harvard_forest_warming]
- **Global down-regulation.** Chronic substrate depletion could down-shift the transcriptome across many categories. That would leave no preferred axis of treatment-driven RNA variance while the community keeps diverging. [src: harvard_forest_warming]

The comparable-R² verdict does not rule out an early transient in which RNA leads DNA. The report argues instead that the two pools converge in magnitude on multi-decadal timescales. [src: harvard_forest_warming]

## Literature comparison

Roy Chowdhury et al. (2021) is the closest published precedent, using Harvard Forest organic and mineral metatranscriptomes under heated and control treatments. The report states they found a larger treatment effect on KEGG transcripts than on CAZymes (carbohydrate-active enzymes). About 68% of differentially expressed CAZyme transcripts were upregulated in heated soils. The report's comparable DNA and RNA response is in tension with their larger transcript-level effect. The comparison is complicated by differences in sampling timepoint, replication and analytical pipeline. [src: harvard_forest_warming]

## Tensions

- Roy Chowdhury et al. report a larger transcript-level effect. [src: harvard_forest_warming] The Harvard Forest direct-only analysis finds comparable DNA and RNA R² (10-13%). [src: harvard_forest_warming]

## Design limits

- There is a single timepoint (2017-05-24), so seasonal effects cannot be detected. Shinfuku et al. 2024 show these are substantial at this site. [src: harvard_forest_warming]
- Sample sizes (n=28 metagenome, n=39 metatranscriptome) limit per-KO FDR (false discovery rate) power across 12-14K KOs. [src: harvard_forest_warming]
- Metatranscriptome KOs come from contig annotations. They measure transcript-pool composition, not TPM-quantified expression, and assembly quality biases them. [src: harvard_forest_warming]
- All organic-horizon DNA samples are lab-incubated, because the NMDC pipeline produced no direct organic DNA. Incubation therefore cannot be factored out of the organic-horizon DNA analysis. [src: harvard_forest_warming]
- Coverage is unbalanced because the pipeline produced no metagenomes for organic-direct or some mineral-direct samples. This drives the H1 sensitivity caveat. [src: harvard_forest_warming]
- A separate report notes that GapMind pathway completeness measures gene presence, not expression. Transcriptomics would be needed to test whether expressed biosynthesis correlates more strongly with metabolite pools. [src: nmdc_community_metabolic_ecology] See [[concepts/genome-predicted-pathway-completeness-and-community-metabolite-chemistry]].

## Open Directions

- Repeat the paired DNA/RNA design across several dates and seasons at Harvard Forest. This would test whether an early or seasonal RNA lead exists that a single timepoint cannot see.
- Obtain direct organic-horizon metagenomes, or enough direct samples in both pools. This would give a fully unconfounded organic DNA-versus-RNA comparison.
- Quantify transcripts by read mapping (TPM) instead of contig annotation counts. This would check whether assembly bias hides an RNA treatment signal.
- Rerun the Roy Chowdhury et al. comparison with the same pipeline and timepoint. This would show whether their larger transcript-level effect survives matched methods.
- Test the global down-regulation idea by comparing total transcript yield per category between heated and control plots.
