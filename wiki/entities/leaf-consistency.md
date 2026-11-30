---
type: "Method"
description: "The fraction of species in a clade carrying a given KO, used as a per-event uncertainty proxy and signature of within-clade structure."
sources: ["summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md"]
aliases: ["LC"]
---
# leaf_consistency

leaf_consistency (LC, leaf consistency) is the fraction of species in a clade that carry a given KO (KEGG ortholog). The gene_function_ecological_agora project computed it per rank × clade × KO and used it as a per-event uncertainty proxy and a signature of within-clade structure. The evidence is descriptive and comes from one project. [src: gene_function_ecological_agora]

## Key facts

- The report defines it as the fraction of clade species carrying the KO, per rank × clade × KO. [src: gene_function_ecological_agora]
- NB28e computed it as species-with-KO divided by total species in each grouping. It merged the result to 16.7M gain events with 97.8% coverage. [src: gene_function_ecological_agora]
- The lookup table has 13.75M per-(rank × clade × KO) rows. [src: gene_function_ecological_agora]
- The per-event table has 17.07M M22 gain events, with n_leaves_under median 10 and 75th percentile 39. [src: gene_function_ecological_agora]
- The report calls its first deferral of this analysis a planning error. The species-level KO presence substrate (28M rows) had been on MinIO since Phase 2 NB10. [src: gene_function_ecological_agora]
- It is a descriptive point estimate, not a significance test. No multiple-testing correction applies. [src: gene_function_ecological_agora]
- A future pipeline that used LC as a test statistic would need multiple-testing correction. The current synthesis does not test LC against null distributions. [src: gene_function_ecological_agora]
- See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

## Depth signal

LC falls steadily from recent to ancient gains, which the report reads as validating the M22 depth signal. [src: discoveries, gene_function_ecological_agora] Median LC runs recent 0.34, older_recent 0.30, mid 0.26, older 0.23, ancient 0.20. Another statement of the same analysis gives per-depth_bin medians from 0.05 ancient to 0.26 recent across n=16.7M gain events. The report states both sets of values. [src: gene_function_ecological_agora]

Recent gains have a long right tail toward 1.0, where the KO is fully fixed in the clade. Ancient gains compress toward 0, which the report attributes to diversification and loss. The report therefore treats recent-gain attribution as cleaner than ancient-gain attribution. Subsequent within-clade losses dilute the ancient signal. Bootstrap-based per-event uncertainty remains future work. [src: gene_function_ecological_agora]

## Housekeeping versus HGT-active classes

Strict housekeeping classes sit in the low-recent-gain, high-LC vertical-inheritance quadrant. Examples are RNAP (RNA polymerase) core strict 0.97, tRNA-synth strict 0.94 and ribosomal strict 0.92. The report calls this its cleanest independent validation of the housekeeping-versus-HGT-active framework. LC was not used in any pre-registered hypothesis test. [src: gene_function_ecological_agora] See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]] and [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]].

## Focal clade examples

The three focal cases below span high, intermediate and low LC. Each value is a median focal LC against the atlas reference of 0.20. [src: gene_function_ecological_agora]

- **Cyanobacteriia × PSII (photosystem II):** focal n 1,005, median 0.88, 4.4× higher. PSII KOs occur in 88% of Cyanobacteriia species. The report reads this as a canonical class-defining innovation that validates the Cardona 2018 framing. The class-rank verdict (NB16 d=1.50) sits on a near-uniform population. [src: gene_function_ecological_agora]
- **Bacteroidota × PUL (polysaccharide utilization locus):** focal n 6,070, median 0.41, 2.0× higher. PUL KOs occur in 41% of Bacteroidota species. The report reads this as a phylum tendency with substantial within-phylum heterogeneity, consistent with Yu 2025. [src: gene_function_ecological_agora]
- **Mycobacteriaceae × mycolic:** focal n 33,643, median 0.15, 0.75× LOWER. Gains land in clades where only about 15% of family members carry the KO. [src: discoveries, gene_function_ecological_agora] The report concludes that mycolic-acid-positive species form a sub-clade of [[entities/mycobacteriaceae]]. It names the M. tuberculosis and M. leprae complexes as the mycolic-positive species. [src: gene_function_ecological_agora]

## Mycobacteriaceae heterogeneity

LC exposed within-family heterogeneity that deep-rank Producer × Participation aggregation had obscured. The report suggests the family-rank d=0.31 effect was a population-mixture average. It concludes the family-rank Innovator-Isolated finding is driven by the mycolic-acid-positive sub-clade, not the whole family. [src: gene_function_ecological_agora] See [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

## Data products

The 17.07M-row per-event uncertainty file links M22 gains to n_leaves_under and LC, with 97.8% coverage and the monotonic 0.34 to 0.20 trend. The report calls the LC substrate reusable. It can separate near-fixed (high LC) from patchy (low LC) clade signals and detect heterogeneity that deep-rank averaging hides. [src: gene_function_ecological_agora] More detail is in [[summaries/gene_function_ecological_agora__REPORT]] and [[summaries/discoveries]].
