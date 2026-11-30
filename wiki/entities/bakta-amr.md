---
type: "Dataset"
description: "Bakta AMR annotation table in the pangenome data used for Tier 1 resistance gene identification."
sources: ["summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md"]
aliases: ["bakta_annotations"]
---
# bakta_amr

This page covers the Bakta AMR annotation table in the pangenome data, used for Tier 1 resistance gene identification. It is also called `bakta_annotations` in the reports. The `bakta_amr` table sits in `kbase_ke_pangenome` on the KBase Data Lakehouse. [src: amr_fitness_cost] Four reports use it. Its coverage is broad, but one report finds it biased toward Pseudomonadota. See [[entities/kbase-ke-pangenome]] and [[entities/amrfinderplus]].

## Key facts

- The table holds 83,008 AMRFinderPlus hits on gene cluster representatives. They cover 82,908 distinct clusters across 14,723 species, which is 53.2% of the 27,690 pangenome species. [src: amr_pangenome_atlas]
- The hits span 1,939 distinct AMR gene families and 2,079 AMR products. [src: amr_pangenome_atlas]
- Detection methods are HMM (51.5%), BLASTP (22.7%), EXACTP (13.0%), PARTIALP (9.7%) and ALLELEP (3.0%). [src: amr_pangenome_atlas]
- Reports use the `bakta_amr` and `bakta_annotations` tables for AMR gene identification. [src: amr_fitness_cost, prophage_amr_comobilization] One report also uses `bakta_pfam_domains` to mark prophages ([[entities/bakta-pfam-domains]]). [src: prophage_amr_comobilization]

## Use as Tier 1 in the fitness-cost analysis

The fitness-cost report takes Tier 1 AMR genes from `bakta_amr` and expands to Tier 2 by keyword annotation. Tier 1 (N=110) and Tier 2 (N=691) have indistinguishable fitness distributions (KS p = 0.17). This indicates that the keyword expansion does not dilute or bias the signal. [src: amr_fitness_cost]

One caveat limits this. 86% of AMR genes are Tier 2 keyword matches from bakta annotations, and these may include non-AMR genes such as general efflux transporters. The consistent Tier 1 sensitivity results mitigate the concern. [src: amr_fitness_cost] See [[summaries/amr_fitness_cost__REPORT]] and [[concepts/limits-of-keyword-and-marker-based-functional-annotation]].

## Use as a control and its detection bias

The ecological agora report uses `bakta_amr` as its source of AMR positive controls. The set is dominated by clade-specific resistance variants. The report notes that bakta_amr is sourced from AMRFinderPlus's Pseudomonadota-heavy reference set. In NB08c Diagnostic D, 49% of AMR UniRefs are more than 50% Pseudomonadota. [src: gene_function_ecological_agora]

Because of this bias, decision M17 excludes AMR from the Phase 2 positive-control panel. β-lactamase, CRISPR-Cas and two-component system histidine kinase (TCS HK) serve as positive controls instead, and natural_expansion serves as the paralog-signal sanity check. The atlas reports AMR only as `info_amr`, with 54.8% recent and 4.1% ancient acquisitions. It does not use this as load-bearing evidence. [src: gene_function_ecological_agora]

The report reads the absence of AMR discrimination as consistent with bakta_amr's narrowness, not as a methodology failure. [src: gene_function_ecological_agora] See [[summaries/gene_function_ecological_agora__REPORT]] and [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].
