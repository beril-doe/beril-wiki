---
type: "Concept"
description: "Covers how which respiratory components (NADH dehydrogenases, terminal oxidases, SDH) are required varies by carbon source in a bacterium, and why; stops short of general cross-species claims."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/discoveries.md", "summaries/respiratory_chain_wiring__REPORT.md"]
---
# Condition-dependent respiratory chain configuration

In Acinetobacter baylyi ADP1, which respiratory components are required depends on the carbon source. ADP1 shows qualitatively different respiratory configurations per substrate, not a quantitative gradient. The report cautions that this wiring pattern may be species-specific rather than a general rule. [src: respiratory_chain_wiring] See [[entities/acinetobacter-baylyi-adp1]].

## Substrate-specific requirements

Each of ADP1's 8 carbon sources requires a distinct set of respiratory-chain components. [src: discoveries] The branched chain has 62 genes across 8 subsystems. [src: respiratory_chain_wiring] The table gives the substrates the reports describe.

| Substrate | Required | Dispensable |
|---|---|---|
| Quinate | Complex I only [src: discoveries, respiratory_chain_wiring] | Cyt bo3, Cyt bd, SDH, all others [src: respiratory_chain_wiring] |
| Acetate | Complex I, Cyt bo3, ACIAD3522 and more; the most demanding [src: discoveries, respiratory_chain_wiring] | None [src: respiratory_chain_wiring] |
| Glucose | No specific component [src: discoveries, respiratory_chain_wiring] | All, through full redundancy [src: respiratory_chain_wiring] |
| Lactate | Cyt bo3 [src: respiratory_chain_wiring] | Complex I (mild effect), Cyt bd [src: respiratory_chain_wiring] |
| Urea | Everything (generally demanding) [src: respiratory_chain_wiring] | None [src: respiratory_chain_wiring] |

A separate report lists lldR and cyoC/cyoD as top lactate-specific genes. They are tied to lactate regulation and cytochrome oxidase. [src: adp1_deletion_phenotypes] The report calls this a qualitative difference in wiring per substrate class. [src: discoveries] It also calls the branching functionally specialized by substrate, not just structural redundancy. It describes this as the first systematic demonstration of the effect in a single bacterium. [src: respiratory_chain_wiring]

More generally, gene sets required on different carbon sources overlap only moderately. The mean pairwise defect correlation was 0.38, with a range of -0.03 to 1.0. [src: adp1_triple_essentiality]

## Three NADH dehydrogenases

ADP1 has three parallel NADH (reduced nicotinamide adenine dinucleotide) dehydrogenases with distinct condition profiles. [src: respiratory_chain_wiring] Their requirements do not overlap. The report reads this as a metabolic division of labor in electron transport. [src: discoveries, respiratory_chain_wiring]

- Complex I (NDH-1) has 13 subunits and pumps 4 H⁺/NADH. Its growth ratios are 0.37 on quinate (essential), 1.44 on glucose (dispensable) and 0.49 on acetate (defect). [src: respiratory_chain_wiring]
- ACIAD3522 (NADH-FMN OR) has 1 subunit and does not pump protons. Its growth ratios are 1.39 on quinate, 1.39 on glucose (both dispensable) and 0.013 on acetate (lethal). [src: respiratory_chain_wiring] See [[entities/aciad3522]].
- NDH-2 is described as a low-capacity backup for Complex I. Complex I is the high-capacity primary system. [src: respiratory_chain_wiring] See [[entities/alternative-nadh-dehydrogenase-ndh-2]].

## Why: flux rather than regulation

Proteomics shows the three dehydrogenases at similar levels under standard conditions. Complex I has a mean of 27.6, NDH-2 27.0 and ACIAD3522 26.2. All lie within 1.4 units of each other around the genome median of 26.4. The report concludes that the cell does not switch configurations by regulating dehydrogenase expression. All three run at once, and the limiting one depends on the NADH flux from the carbon source. [src: discoveries] It calls this a passive, flux-based system and not an active transcriptional switch. [src: discoveries, respiratory_chain_wiring]

The report explains the substrate patterns as follows.
- **Quinate:** ring cleavage causes a TCA (tricarboxylic acid) burst, and Complex I becomes the bottleneck. [src: respiratory_chain_wiring] The 21 Complex I genes in the quinate network support reoxidation of excess NADH from aromatic catabolism. [src: aromatic_catabolism_network] Cyt bo3 and Cyt bd are dispensable because NADH reoxidation, not terminal oxidation, is the bottleneck. [src: respiratory_chain_wiring]
- **Acetate:** direct TCA entry gives continuous NADH production. That needs all available dehydrogenases, with Cyt bo3 as the primary terminal oxidase. [src: respiratory_chain_wiring]
- **Rate versus yield:** quinate has a lower NADH yield than glucose, yet it needs Complex I more. The report resolves this by flux rate, a concentrated TCA burst versus distributed production. [src: respiratory_chain_wiring] See [[concepts/substrate-dependent-complex-i-requirement-and-ndh-2-compensation]].

## Cross-species view

The aromatic catabolism report concludes that Complex I dependency across species falls on high-NADH substrates, not on aromatics specifically. It proposes that ADP1's apparent quinate-specificity reflects NDH-2 compensating on simpler substrates. [src: aromatic_catabolism_network]

## Tensions

- ADP1's quinate-specific Complex I dependency is read as respiratory architecture with NDH-2 compensation. [src: aromatic_catabolism_network] The data on NDH-2 are missing. Of the respiratory-chain genes, 36 have growth data and 26 do not, and the missing ones include NDH-2 and several ATP (adenosine triphosphate) synthase subunits. [src: respiratory_chain_wiring] The compensation explanation is therefore a proposal.
- ACIAD3522 is treated as a dehydrogenase. Its NADH-FMN oxidoreductase annotation could instead reflect other metabolic functions. [src: respiratory_chain_wiring]
- The cross-species conclusion rests on ortholog-transferred fitness. That data mixes signals from several Fitness Browser organisms with different respiratory architectures. Direct single-organism measurements on aromatic substrates would be more definitive. [src: aromatic_catabolism_network]

## Open Directions

- Measure NDH-2 deletion growth on quinate, glucose and acetate. This would test the compensation proposal and fill the largest gap in the data.
- Test ACIAD3522 for respiratory activity, such as quinone reduction. This would settle whether it is a true respiratory dehydrogenase.
- Measure Complex I fitness directly on aromatic and non-aromatic substrates in one non-ADP1 organism. This would test whether the dependency tracks NADH flux and whether the wiring is species-specific.
- Measure NADH flux or the NADH/NAD⁺ ratio on each carbon source. This would test the flux-based explanation directly.
