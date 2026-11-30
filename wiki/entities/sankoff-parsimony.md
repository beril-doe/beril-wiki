---
type: "Method"
description: "A tree-based parsimony algorithm used to count gain events of a gene family on the GTDB species tree as a tractable HGT proxy."
sources: ["summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md"]
aliases: ["Sankoff parsimony M16"]
---
# Sankoff parsimony

This page covers Sankoff parsimony, a tree-based parsimony algorithm used to count gain events of a gene family on the GTDB species tree as a tractable HGT (horizontal gene transfer) proxy. In the gene_function_ecological_agora project it became the primary atlas metric. [src: gene_function_ecological_agora] The evidence comes from one project. Its own report lists methodological limits, which are stated below.

## Key facts

- M16 makes Sankoff parsimony on the GTDB-r214 tree topology the primary atlas metric for Phase 2, and parent-rank dispersion drops to diagnostic only. [src: gene_function_ecological_agora]
- M15 had earlier promoted Sankoff parsimony, a lightweight tree-aware metric, to mandatory. [src: gene_function_ecological_agora]
- The NB08c diagnostic found the parent-rank dispersion permutation null to be the wrong metric. Sankoff parsimony with recipient-rank gain attribution replaced it. [src: gene_function_ecological_agora]
- M22 recent-rank gains are between-species KO (KEGG ortholog) presence/absence transitions inferred by Sankoff parsimony across GTDB species representatives. A recent gain is a KO present in one species and absent in its sister species. [src: gene_function_ecological_agora]
- The report distinguishes Sankoff M16, which is methodology, from the d=0.665+ KO-level signal, which it calls the biological signal. [src: gene_function_ecological_agora]

See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]], [[summaries/gene_function_ecological_agora__REPORT]] and [[summaries/discoveries]] for context.

## Scale and tractability

The report argues that Sankoff parsimony is tractable at full GTDB scale, with 17M gain events on an 18,989-leaf tree, where exact DTL (duplication transfer loss) methods are not. This follows Mirkin et al. 2003 and Csurös 2010, who used parsimony as an HGT proxy where full DTL reconciliation (AleRax, ALE, Notung) is computationally infeasible. [src: gene_function_ecological_agora]

NB09b scored Sankoff parsimony for all 748 panel KOs on the GTDB-r214 tree, pruned to 18,989 P1B leaves, in 11 seconds. NB10 identified 17,073,194 gain events with M16 on the GTDB-r214 tree. The NB10 atlas tree had 18,988 internal nodes. [src: gene_function_ecological_agora]

## Acquisition-depth attribution (M22)

M22 attributes the 17M Sankoff gain events on the GTDB-r214 tree to recipient ranks and to five acquisition-depth bins: recent, older_recent, mid, older and ancient. [src: discoveries, gene_function_ecological_agora] It gives a tree-aware acquisition-depth signal at full GTDB scale. The P4-D4 analysis used 7.95M recent-rank gain events, those with depth_bin = 'recent' and a non-null recipient_genus. [src: gene_function_ecological_agora]

Atlas effect-size signatures use KO-level Sankoff scoring against per-rank null models. NB09b estimated pairwise Cohen's d confidence intervals (CIs) with M19 cluster bootstrapping, using B = 200 and KO-level resampling within class. [src: gene_function_ecological_agora]

Output files:

- data/p2_ko_sankoff.parquet (245 KB) holds a per-KO Sankoff score, n_present_leaves and control_class_m21. [src: gene_function_ecological_agora]
- data/p2_ko_sankoff_gains.parquet (33 MB) holds per-gain-event records that feed M22. [src: gene_function_ecological_agora]
- data/p2_m22_gains_attributed.parquet holds 17M gain events with recipient-rank attribution. [src: gene_function_ecological_agora]

## Diagnostic results by control class (NB08c)

NB08c ran Sankoff parsimony on the GTDB-r214 tree. It tested whether the order-rank anomaly was a metric artifact (parent-rank dispersion) or a methodology failure. A tree-aware Sankoff metric recovered the expected direction, with positive HGT above negative housekeeping at p = 2.1×10⁻⁵. The effect at UniRef50 is small, with Cohen's d = 0.146. [src: gene_function_ecological_agora]

Median Sankoff/n_present by control class:

| Class | Median | Report's note |
|---|---|---|
| none (random atlas baseline) | 24.5 | top; random sparse-presence UniRefs require many gains [src: gene_function_ecological_agora] |
| pos_tcs_hk | 19.75 | above housekeeping [src: gene_function_ecological_agora] |
| pos_betalac | 19.0 | above housekeeping [src: gene_function_ecological_agora] |
| hyp_cazyme | 19.0 | above housekeeping [src: gene_function_ecological_agora] |
| neg_rnap_core | 17.5 | inversion: RNAP (RNA polymerase) ranks above CRISPR-Cas (small) [src: gene_function_ecological_agora] |
| pos_crispr_cas | 17.0 | [src: gene_function_ecological_agora] |
| neg_trna_synth | 14.0 | [src: gene_function_ecological_agora] |
| neg_ribosomal | 12.8 | correctly lowest housekeeping class [src: gene_function_ecological_agora] |
| pos_amr | 12.0 | anomalously low, attributed to Pseudomonadota detection bias [src: gene_function_ecological_agora] |
| natural_expansion | 4.5 | correctly lowest, from broad conservation by selection [src: gene_function_ecological_agora] |

See also [[entities/crispr-cas]] and [[entities/enzymatic-inactivation-of-antibiotics]].

## Relation to other methods

- The report cites Bansal's DTL reconciliation work as the principled methodology, with Sankoff parsimony as the lightweight tractable alternative at GTDB scale. [src: gene_function_ecological_agora] It names Bansal 2012 as the algorithmic predecessor of AleRax, which it reserved for sub-sample reconciliation. [src: gene_function_ecological_agora]
- It positions Lawrence & Ochman 1998 as the historical composition-based HGT-detection method, with Sankoff M16 as its tree-aware successor. [src: gene_function_ecological_agora]
- López Sánchez et al. 2026 (DOI 10.1177/15578666261426009, PMID 41955011, PubMed identifier) presents a directly parallel Sankoff-Rousseau algorithm for HGT inference using KEGG functions. [src: gene_function_ecological_agora] The report calls M22 conceptually similar and proposes benchmarking the two on a shared substrate. [src: gene_function_ecological_agora]

## Caveats

- The Sankoff approximation has no principled benchmark against modern DTL reconciliation methods. [src: gene_function_ecological_agora]
- It lacks gene-tree rooting-uncertainty quantification. [src: gene_function_ecological_agora]
- The report acknowledges that the methodology is a generation behind the state of the art. [src: gene_function_ecological_agora]
- Williams et al. qualify the claim that DTL does not scale to GTDB. Principled DTL methods are scaling, but not yet to the full 18,989-leaf tree. [src: gene_function_ecological_agora]
- The UniRef50 effect is small, with Cohen's d = 0.146. [src: gene_function_ecological_agora]
- The pos_amr class scores anomalously low, and the report attributes this to Pseudomonadota detection bias. [src: gene_function_ecological_agora]
- The neg_rnap_core class ranks above CRISPR-Cas, an inversion of the expected order. [src: gene_function_ecological_agora]

## Open Directions

- Benchmark M22 outputs against López Sánchez 2026 on a shared substrate, as the report proposes. This would test whether the two Sankoff variants agree.
- Run AleRax reconciliation on a sub-sample of KOs and compare gain counts with Sankoff results. This would close the missing DTL benchmark.
- Quantify gene-tree rooting uncertainty on a subset of KOs. This would test the sensitivity of the gain counts.
