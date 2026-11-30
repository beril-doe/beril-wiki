---
type: "Concept"
description: "Whether Complex I is needed on high-NADH-flux rather than high-yield substrates and whether NDH-2 presence predicts its dispensability, including the cross-species Fitness Browser test and misannotation caveats."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/discoveries.md", "summaries/respiratory_chain_wiring__REPORT.md"]
aliases: ["NADH flux rate versus NADH yield as determinant of Complex I dependence", "NDH-2 compensation for Complex I loss across species", "Substrate-dependent Complex I requirement and NDH-2 compensation"]
---
# Substrate-dependent Complex I requirement: NADH flux versus yield and NDH-2 compensation

This page covers whether Complex I is needed on high-NADH-flux substrates rather than high-yield ones, and whether NDH-2 presence predicts its dispensability. In ADP1 the flux-rate idea fits the data, but it rests on theoretical stoichiometry and one organism. The cross-species Fitness Browser (FB) test does not support NDH-2 compensation once misannotated hits are removed. [src: respiratory_chain_wiring] See [[entities/respiratory-complex-i-nadh-ubiquinone-oxidoreductase]], [[entities/alternative-nadh-dehydrogenase-ndh-2]] and [[concepts/condition-dependent-respiratory-chain-configuration]].

## Flux rate versus yield in ADP1

Quinate-grown ADP1 needs Complex I more than glucose-grown ADP1, although quinate yields less NADH per carbon. [src: discoveries, respiratory_chain_wiring] The quinate-specific gene set has 51 genes at spec > 0.5, z < -1, and it includes Complex I subunits. [src: adp1_deletion_phenotypes] Disrupting any one subunit eliminates the whole complex, which the report gives as the reason 10/13 subunits independently give quinate-specific defects. [src: aromatic_catabolism_network]

The report resolves the paradox by flux rate, not yield. Ring cleavage by the [[entities/ketoadipate-pathway]] produces succinyl-CoA and acetyl-CoA together. This creates a concentrated NADH burst in the tricarboxylic acid (TCA) cycle that exceeds NDH-2's reoxidation capacity. [src: discoveries, respiratory_chain_wiring, aromatic_catabolism_network] Glucose spreads NADH production across Entner-Doudoroff steps and the TCA cycle, which stays within NDH-2's capacity. [src: discoveries, respiratory_chain_wiring]

The report's per-substrate table gives theoretical NADH figures next to Complex I growth values:

| Substrate | Total NADH | NADH/Carbon | Pattern | Complex I growth |
|---|---|---|---|---|
| Quinate | 4 | 0.57 | Concentrated TCA burst | 0.37 (essential) [src: respiratory_chain_wiring] |
| Glucose | 9 | 1.50 | Distributed (ED + TCA) | 1.44 (dispensable) [src: respiratory_chain_wiring] |
| Acetate | 3 | 1.50 | All through TCA | 0.49 (defect) [src: respiratory_chain_wiring] |
| Lactate | 5 | 1.67 | Pyruvate + TCA | 0.77 (mild) [src: respiratory_chain_wiring] |

The report suggests the mild lactate effect means NDH-2 partly compensates there. It proposes that the principle should apply to any substrate whose catabolism produces concentrated reducing equivalents. [src: respiratory_chain_wiring] It reads the aromatic support network as a high-NADH-flux bottleneck network, not an aromatic-specific one. [src: discoveries]

Under standard growth, ADP1 expresses all three NADH dehydrogenases at similar protein levels. Complex I is 27.6 (66th percentile), NDH-2 is 27.0 (59th percentile), [[entities/aciad3522]] is 26.2 (48th percentile), and the genome median is 26.4. The spread is only 1.4 units. The report concludes NDH-2 is constitutively co-expressed with Complex I, not repressed. It reads the wiring as passive and flux-based, not a transcriptional switch. [src: respiratory_chain_wiring]

## Cross-species Fitness Browser test

Ortholog-transferred FB data (12,241 entries, 2,005 genes, 13 conditions) show Complex I orthologs with worse fitness on aromatic conditions than on non-aromatic ones (mean = -1.35 vs -0.77, Mann-Whitney p < 0.0001). [src: aromatic_catabolism_network] Per condition, the largest Complex I defects relative to background are on acetate (-1.55) and succinate (-1.39). These are non-aromatic substrates that also produce high NADH flux through the TCA cycle. [src: aromatic_catabolism_network, discoveries] The report therefore concludes that dependency tracks high-NADH substrates, not aromatics specifically. It states that Complex I is dispensable on glucose and lactate, where NDH-2 suffices, and essential on aromatics, acetate and succinate. The mechanistic premise is that NDH-2 (non-pumping) can substitute at low NADH flux but cannot match Complex I at high flux. [src: aromatic_catabolism_network]

## NDH-2 compensation across species

The direct test of NDH-2 compensation fails. An initial analysis found 10/14 organisms with NDH-2 and apparent support. Misannotated Complex I subunits that passed the text filter in 5 organisms drove that result. [src: discoveries] The correction keeps organisms with 1-2 NDH-2 hits and excludes those with more than 2, which likely are misannotated Complex I subunits. This leaves 5 of 14 organisms with validated NDH-2. [src: respiratory_chain_wiring] Organisms with NDH-2 then show larger Complex I aromatic deficits (mean -0.297) than those without (-0.156). This is the opposite of the compensation prediction, and it is not significant (p = 0.52). [src: discoveries, respiratory_chain_wiring] The report concludes that NDH-2 presence does not predict Complex I dispensability on aromatics. It regards the compensation as likely ADP1-specific, and the wiring may be species-specific. [src: respiratory_chain_wiring] The ADP1 interpretation, that NDH-2 compensates on simpler substrates, is therefore a hypothesis for ADP1. [src: aromatic_catabolism_network, discoveries]

## Tensions

- The report states that cross-species data support NDH-2 compensation on glucose and lactate. [src: aromatic_catabolism_network] Its corrected NDH-2 analysis does not support compensation. [src: discoveries, respiratory_chain_wiring] The report states both.
- The ortholog-transferred pooled aromatic result shows a significant aromatic effect. [src: aromatic_catabolism_network] It mixes organisms with different respiratory-chain architectures. [src: aromatic_catabolism_network]

## Caveats

- ADP1 NDH-2 (1 subunit, non-pumping) has no growth data, so the central prediction that it compensates on glucose cannot be tested directly. [src: discoveries, respiratory_chain_wiring]
- The stoichiometry uses theoretical pathway biochemistry, not measured fluxes. [src: respiratory_chain_wiring]
- Only 4 organisms lack NDH-2, too few for statistical significance. [src: respiratory_chain_wiring]
- Text matching on gene descriptions gives false positives. For example, pseudo3_N2E3 has 8 "NDH-2" hits that are probably a Complex I operon. [src: respiratory_chain_wiring]
- The FB NDH-2 search may also miss orthologs because annotation varies. [src: respiratory_chain_wiring]
- KO-based identification (K03885) would be more reliable. [src: respiratory_chain_wiring]
- The planned pangenome KO co-occurrence analysis was not performed. [src: respiratory_chain_wiring]

## Proposed tests in the reports

The reports propose these tests. Searching ADP1 for NDH-2 genes and comparing their deletion phenotypes on quinate versus glucose would test compensation directly. The `eggnog_mapper_annotations` table in the KBase Data Lakehouse could show whether Acinetobacter species with the pca pathway retain Complex I (KOs K00330–K00343) more often than species lacking aromatic degradation. [src: aromatic_catabolism_network] To enlarge the cross-species compensation sample, the report proposes querying the full KBase Data Lakehouse pangenome for co-occurrence of NDH-2 (K03885) and Complex I (K00330-K00343) across 27K species. Reanalyzing respiratory chain proteins in Stuani et al. (2014) quinate-versus-succinate proteomics could test the wiring model. The flux-rate hypothesis predicts higher NADH/NAD⁺ ratios in quinate-grown cells than glucose-grown cells, and metabolomics could test this. [src: respiratory_chain_wiring]

## Open Directions

- Search the ADP1 genome for NDH-2 genes and compare deletion phenotypes on quinate versus glucose. This closes the gap of no NDH-2 growth data.
- Redo the cross-species test with KO-based NDH-2 calls (K03885). This removes text-matching false positives and adds organisms lacking NDH-2.
- Run the pangenome co-occurrence of NDH-2 (K03885) and Complex I (K00330-K00343) KOs across the 27K species, and within Acinetobacter alongside the pca pathway. This replaces the small FB sample (only 4 organisms lack NDH-2) and covers the analysis the plan left undone.
- Reanalyze the Stuani et al. (2014) proteomics for respiratory chain proteins.
- Measure NADH/NAD⁺ ratios per carbon source, and measure Complex I fitness on aromatics in a single organism.
