---
type: "Method"
description: "Amplicon processing using vsearch for merging, 97% OTU clustering, chimera removal and sintax taxonomy."
sources: ["summaries/lignin_community_enrichment__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
aliases: ["vsearch"]
---
# vsearch OTU clustering pipeline

This page covers the vsearch OTU clustering pipeline: amplicon processing with vsearch for merging, 97% OTU (operational taxonomic unit) clustering, chimera removal and sintax taxonomy. Two reports use vsearch with 97% clustering: the lignin enrichment study and the MicrobeAtlas metal ecology study. The evidence is descriptive. Retention and OTU counts come from the lignin report, and the second report only names its tool versions. [src: lignin_community_enrichment, microbeatlas_metal_ecology]

## Key facts

- The lignin report processed reads through vsearch with 97% OTU clustering and de novo chimera removal. [src: lignin_community_enrichment]
- The MicrobeAtlas metal ecology report built an amplicon pipeline for PRJNA1084851. It used cutadapt 5.2 primer trimming, vsearch 2.30.6 paired-end merging and 97% OTU clustering, and SILVA 138 taxonomy. [src: microbeatlas_metal_ecology]
- The lignin report chose 97% OTU clustering over ASV-level resolution (DADA2) because of environment constraints. It notes that this may merge closely related species. [src: lignin_community_enrichment] See [[concepts/taxonomic-resolution-and-reference-database-limits-in-amplicon-profiling]] for the wider resolution question.

## Read retention in the lignin study

Most reads survive each step. Primer trimming with cutadapt is the main loss, and it affects 16S more than ITS (internal transcribed spacer). [src: lignin_community_enrichment]

| Step | 16S | ITS |
|---|---|---|
| Primer trimming (cutadapt) | 91.2% [src: lignin_community_enrichment] | 98.5% [src: lignin_community_enrichment] |
| Quality filtering (fastp) | 99.8% [src: lignin_community_enrichment] | 99.8% [src: lignin_community_enrichment] |
| Paired-end merging (vsearch) | 99.8% [src: lignin_community_enrichment] | 99.3% [src: lignin_community_enrichment] |
| Total retained | ~91% [src: lignin_community_enrichment] | ~98% [src: lignin_community_enrichment] |

## OTU yield in the lignin study

The pipeline gave 3,392 total OTUs for 16S and 893 for ITS. After prevalence and abundance filtering, 1,793 bacterial 16S OTUs and 440 fungal ITS OTUs remained. [src: lignin_community_enrichment]

## See also

- [[summaries/lignin_community_enrichment__REPORT]]
- [[summaries/microbeatlas_metal_ecology__REPORT]]
