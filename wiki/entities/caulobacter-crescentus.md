---
type: "Organism"
description: "Alphaproteobacterium used as the model in which Δlpxc (lipid A loss) is viable on a Δfur background with anionic sphingolipids."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
aliases: ["C. crescentus", "Caulo", "Caulobacter", "Caulobacter NA1000"]
---
# Caulobacter crescentus

Caulobacter crescentus (also C. crescentus, Caulo, Caulobacter, Caulobacter NA1000) is the model in which Δlpxc (lipid A loss) is viable on a Δfur background with anionic sphingolipids. [src: caulobacter_fur_lipida_loss]

## Key facts

- Zik et al. 2022 (PMID 35649364), authored by the project's data provider K.R. Ryan, is the foundational paper on lipid A loss in this organism. [src: caulobacter_fur_lipida_loss]
- Zik et al. established that Δlpxc viability requires both Δfur and the anionic sphingolipid CPG. They also reported that Fur-regulated processes, not iron status per se, underlie viability. [src: caulobacter_fur_lipida_loss]
- The Caulobacter lipid A-loss report supports a multi-layer model of Δfur ΔsspB-permitted Δlpxc viability. [src: caulobacter_fur_lipida_loss]
- The report states that Caulobacter has none of the alternative rescue routes, so sphingolipid substitution is its only viable path. [src: caulobacter_fur_lipida_loss] See [[concepts/alternative-routes-to-tolerating-lipid-a-or-lps-loss-across-gram-negatives]].

## Lipid A loss: regulation and transport

Of the 93 Leaden Δfur differentially expressed genes (DEGs), 53 are buffered in the project's data. They sit at logFC ~0 in 4584-vs-4580, despite -5 to -9 in Leaden. The buffered set is dominated by the cbb3 / cyd / fix-NOPQ micro-aerobic respiratory operon (CCNA_01466-01476). [src: caulobacter_fur_lipida_loss] See [[concepts/fur-derepression-and-transcript-buffering-by-regulator-co-deletion]].

The report's dual-release-switch model makes two predictions:
- Δlpxc should not be viable on Δfur alone (sspB intact), because the cbb3/fix respiratory chain would shut down. [src: caulobacter_fur_lipida_loss]
- Δlpxc should not be viable on ΔsspB alone (fur intact), because Fur would repress the transport machinery needed for sphingolipid trafficking. [src: caulobacter_fur_lipida_loss]

The report claims the first regulatory and proteomic evidence that the shared-component sphingolipid/LPS (lipopolysaccharide) transport model operates in a Δlpxc strain. The sphingolipid biosynthesis pathway is constitutive rather than induced during rescue, with spt and sphk mildly down at the transcript level. [src: caulobacter_fur_lipida_loss] See [[concepts/sphingolipid-and-shared-lpt-transport-in-lipid-a-deficient-bacteria]].

The ChvI envelope-stress regulon engages in two phases with cooperative continuation. The partition is 20 unique-to-early, 10 both-phase and 49 late genes. [src: caulobacter_fur_lipida_loss] See [[concepts/chvg-chvi-envelope-stress-regulon-phase-structure]].

Caveat: the transcriptome used a single PYE rich-medium routine growth condition. The Fur signal is therefore constitutive Δfur derepression, not a real iron-limitation response. [src: caulobacter_fur_lipida_loss]

## Presence in cross-organism surveys

- Fitness Browser: Caulobacter crescentus is one of seven organisms studied. The others are Desulfovibrio vulgaris Hildenborough, Shewanella oneidensis MR-1, Pseudomonas putida, Pseudomonas stutzeri, Sinorhizobium meliloti and Azospirillum brasilense. [src: pathway_capability_dependency] It is abbreviated Caulo in the Tier 1 analysis, which covers organisms with GapMind pathway data. [src: pathway_capability_dependency] Related pages: [[entities/sinorhizobium-meliloti]], [[entities/azospirillum-brasilense]].
- GapMind amino acid pathways: Caulobacter vibrioides (Caulo) has 18/18 pathways complete (100%). [src: essential_metabolome] Its genome is GCF_000022005.1, with 694 GapMind predictions. [src: essential_metabolome] See [[concepts/conservation-of-amino-acid-biosynthesis-pathways-across-bacteria]].
- Oak Ridge field data: Caulobacter was detected at 82% of sites. [src: lab_field_ecology] It was less abundant at high-uranium sites (Spearman rho -0.411, p-value 1.0e-5, false discovery rate q 1.1e-4). [src: lab_field_ecology] The report interprets Caulobacter and Sphingomonas as sensitive indicators of uranium contamination. It suggests Herbaspirillum and Bacteroides may be tolerant colonizers. [src: lab_field_ecology] See [[entities/uranium]], [[entities/sphingomonas]] and [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure]].

## Source summaries

See [[summaries/caulobacter_fur_lipida_loss__REPORT]], [[summaries/essential_metabolome__REPORT]], [[summaries/lab_field_ecology__REPORT]] and [[summaries/pathway_capability_dependency__REPORT]].
