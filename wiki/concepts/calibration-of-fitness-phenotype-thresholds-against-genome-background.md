---
type: "Concept"
description: "How pre-registered fitness-phenotype thresholds should be set relative to the genome-wide background rate, and what an RB-TnSeq compendium can and cannot test (e.g. missing iron-limitation conditions); stops at fitness-compendium design."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Calibration of fitness-phenotype thresholds against genome background

This page covers how to set pre-registered fitness-phenotype thresholds relative to the genome-wide background rate, and what an RB-TnSeq (random barcode transposon sequencing) compendium can and cannot test. The clearest evidence is one project, the Caulobacter Fur analysis, where a fixed threshold fell below background. [src: caulobacter_fur_lipida_loss] Other reports give supporting cautions about thresholds, but each is a single-project observation.

## A fixed threshold below background is uninformative

The Caulobacter report pre-registered a ≥10% phenotype-bearing threshold, and the genome background turned out to be higher. The background rate is 33.25% (n=3943 genes, K=1311 phenotype-bearing), with phenotype-bearing defined as |fitness t| > 4 in ≥ 2 envelope-stress experiments. Because the threshold sat below this rate, passing it says nothing about specific mechanistic importance. The report describes it as essentially a presence test, not an enrichment test. A ≥10% threshold against a 33% background passes any random gene set. The report recommends calibrating such thresholds against the genome-wide background, and using fold-enrichment over background in future plans. Adversarial review surfaced the miscalibration. [src: caulobacter_fur_lipida_loss] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

### Effect on the verdicts

After review, the formal H2 verdict used hypergeometric enrichment against background. The recalibrated requirement was p<0.05 AND fold≥1.5×. [src: caulobacter_fur_lipida_loss]

| Gene set | Phenotype-bearing | Fold, p | Verdict |
|---|---|---|---|
| Path A (concordant_strong, clean Fur signature) | 17 of 32 (53.1%) | 1.60×, p=0.016 | Supported, marginally enriched [src: caulobacter_fur_lipida_loss] |
| Path B (SspB-buffered) | 9 of 26 (34.6%) | 1.04×, p=0.515 | Not supported [src: caulobacter_fur_lipida_loss] |

Path B passed the ≥10% threshold but was not enriched, and the report demoted that arm to a hypothesis. Its rate of 34.6% is indistinguishable from the 33.25% background. Path A's pass is labelled marginal. [src: caulobacter_fur_lipida_loss] Related biology is in [[concepts/fur-derepression-and-transcript-buffering-by-regulator-co-deletion]].

## Other threshold-calibration cautions

These come from other reports and bear on the same design question.

- The original ADP1 study thresholded each condition at the 25th percentile of growth rate and flagged any defect across 8 conditions. [src: adp1_triple_essentiality] Its any-defect background was 72% of 478 genes, against 90% expected if conditions were independent. The report attributes the gap to inter-condition correlation. [src: adp1_triple_essentiality] It tested thresholds from Q10 to Q40, and its null result held from Q10 to Q35. [src: adp1_triple_essentiality]
- The pathway-capability report cautions that "all Latent Capabilities become important" may partly reflect threshold crossing. With enough condition subsets and a median threshold, some pathways will inevitably cross. [src: pathway_capability_dependency] It suggests calibrating against an independent validation set, such as known essentials from essential_metabolome. [src: pathway_capability_dependency]
- The gene-function agora report recommends calibrating atlas-level criteria against empirical negative-control or housekeeping baselines, not absolute zero. [src: gene_function_ecological_agora] The Bacteroidota PUL (polysaccharide utilization locus) hypothesis stays falsified under either criterion. The relative framing changes how control classes are described, not the outcome. [src: gene_function_ecological_agora] The same report keeps pre-registered tests apart from descriptive exploratory observations. [src: gene_function_ecological_agora]
- In the costly-dispensable-genes analysis, burden means max_fit > 1 in any experiment. One experiment can therefore classify a gene, which makes the call sensitive to noise. [src: costly_dispensable_genes]
- For NEON MAG (metagenome assembled genomes) H4b, only the worst-case sensitivity scenario fails. It assigns zero field-only KOs (KEGG orthologs) to all 173 missing MAGs and gives 29.7% against a 30% threshold. [src: neon_mag_functional_discovery]

## What a compendium can and cannot test

The Caulobacter compendium covers 95 stress experiments, 46 nitrogen-source, 42 carbon-source, 10 PYE control and 5 others. It has zero iron-limitation experiments out of 198. The preflight rule required at least 3, so H2 was descoped to the envelope axis. The iron-flux arm of H2 was therefore untestable, and became exploratory. The 22-experiment envelope subset is large enough to compare gene-set rates with the background. The classified table lists envelope=22, oxidative=4, carbon=48, iron=0. [src: caulobacter_fur_lipida_loss]

The report proposes a small targeted set of experiments under bipyridyl chelation, ferric salt supplementation and hemin. These would test whether the Fur-released subset that scores under envelope stress also scores under iron limitation. [src: caulobacter_fur_lipida_loss]

Other reports state wider limits of RB-TnSeq data:
- Essentiality is defined under library construction conditions, typically rich media. Genes essential only under stress are missed. [src: essential_genome]
- Essential genes (8,900 in the covering set) cannot be studied by transposon knockout. [src: functional_dark_matter]
- Organisms outside the Fitness Browser lack condition profiling. Their dark genes get only broad phenotypic screens. [src: functional_dark_matter]
- 97.2% of dark genes have an annotated neighbor within 5 genes. The report says this is expected by chance given the 75% genome-wide annotation rate. [src: functional_dark_matter]

See [[concepts/limits-of-transposon-based-essentiality-calls]] and [[entities/fitness-browser]].

## Open Directions

- Run Caulobacter RB-TnSeq under bipyridyl chelation, ferric salt supplementation and hemin. This would close the untested iron axis of H2. A cross-walk to Leaden 2018's published Δfur phenotype is an alternative.
- Compute genome-background rates and fold-enrichment before pre-registering thresholds in other Fitness Browser projects. This would show how often fixed percentages fall below background.
- Re-run the ADP1 sensitivity sweep with enrichment over the 72% background, so that threshold choice is judged against the observed rate.
- Calibrate the pathway-importance threshold with a known-essentials validation set. This would separate real condition-dependence from threshold crossing.
