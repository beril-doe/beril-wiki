---
type: "Concept"
description: "Whether sphingolipid biosynthesis is induced or constitutive during lipid A loss and whether the sphingolipid transporters share the LPS Lpt machinery; stops at Caulobacter transcript and proteome evidence."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md"]
---
# Sphingolipid and shared Lpt transport in lipid A-deficient bacteria

Evidence on this question comes almost entirely from one project in *Caulobacter crescentus* ([[entities/caulobacter-crescentus]]; [[summaries/caulobacter_fur_lipida_loss__REPORT]]). Transcript data show that sphingolipid biosynthesis is constitutive, not induced, when lipid A is lost. They also show that the canonical Lpt (LPS transport) machinery is maintained or up, consistent with a shared sphingolipid/LPS transporter model. The protein-level evidence is a single replicate and is only suggestive. [src: caulobacter_fur_lipida_loss]

## Is sphingolipid biosynthesis induced?

The report rejected its initial hypothesis that Δfur derepresses sphingolipid biosynthesis, because the pathway is not induced. It concludes that biosynthesis is constitutive and that rescue does not require upregulation, and rates this as strongly supported. In rescued cells no biosynthesis gene is significantly up (0/6 up). Two genes are mildly down: spt at -0.64 (FDR 0.002, false discovery rate) and sphk at -0.40 (FDR 0.02). The hypothesis test of a constitutive pathway (0 genes up at FDR<0.05) passed strongly. [src: caulobacter_fur_lipida_loss]

The report infers that the existing CPG pool suffices. It also infers that rescue must be flux-driven or post-transcriptional, because lipid-A loss does not raise CPG-biosynthesis transcript. [src: caulobacter_fur_lipida_loss] This inference is an interpretation, not a direct measurement.

## Do sphingolipid transporters share the Lpt machinery?

Uchendu, Isom and Klein 2026 identified the Caulobacter sphingolipid inner-membrane transporters CCNA_01213/01214/01226 (lptG2/F2/C2). They report that these share the canonical LptB ATPase with LPS transport. CCNA_01226 (lptC2) is the Caulobacter-specific sphingolipid transporter in this report. [src: caulobacter_fur_lipida_loss]

At the transcript level the Δlpxc state fits that model. No canonical Lpt component is down. MsbA-like CCNA_00307 is up +0.89 (FDR 0.01), and LptC-related CCNA_03716 is up +0.56 (FDR 0.005). The report calls this support for the shared-component prediction. [src: caulobacter_fur_lipida_loss]

## Protein-level discordance

The report labels Lpt repurposing in the Δlpxc state as mixed, with transcript upregulation but protein-level discordance. The lptC2 case is the main example. Its transcript is -0.60 (FDR 0.034), yet its protein log2(4672/4659) is +1.08. Against the wild-type baseline the net change is +0.66 log2, about 1.58×. The smaller figure arises because lptC2 was already down -0.42 in the intermediate strain. The report also states that the protein accumulates >2-fold despite transcript downregulation. [src: caulobacter_fur_lipida_loss]

CCNA_01217 is sphingolipid biosynthesis machinery required for CHIR-090 tolerance in Zik 2022. Its protein log2 is +0.77 in 4672 vs 4659, or +0.74 vs wild type. [src: caulobacter_fur_lipida_loss]

These protein results are single-replicate pilot observations. They fit post-transcriptional stabilization when LpxC competition for the shared LptB ATPase disappears, but they do not establish it statistically. Replicated proteomics is scheduled for summer 2026. [src: caulobacter_fur_lipida_loss] See [[concepts/transcript-protein-discordance-and-single-replicate-proteomics-limits]].

The report claims this is the first regulatory and proteomic evidence that the shared-component model operates in a Δlpxc strain. [src: caulobacter_fur_lipida_loss] Given the single replicate, that claim is strongest for the transcript data.

## Proposed tests

The report's post-transcriptional flux model predicts that strain 4599 (Δlpxc Δfur ΔsspB) maintains or increases its sphingolipid pool despite no biosynthesis induction, because LpxC competition for shared substrates is absent. It proposes targeted lipidomics with intact lipid A precursor quantification to test the sphingolipid-pool and CPG-headgroup predictions. [src: caulobacter_fur_lipida_loss]

## Wider context

A separate analysis found that Lipid/LPS export is the only significantly negative ABC (ATP-binding cassette) transporter subcategory in a bacterial global MGnify MAG (metagenome assembled genome) niche-breadth analysis. It covers 16 KOs (KEGG orthologs), with β = −0.030 and q = 3.3×10⁻⁵. That analysis interprets the result as likely constitutive outer-membrane lipid maintenance. [src: comprehensive_metal_ecology] It is a different system and test from the Caulobacter work, so it is not direct confirmation. See [[concepts/constitutive-versus-inducible-gene-classes-in-niche-breadth-associations]] and [[summaries/comprehensive_metal_ecology__REPORT]].

## Open Directions

- Replicate the outer-membrane proteome to test whether lptC2 and CCNA_01217 protein rises despite lower transcript. This would close the single-replicate gap.
- Run the proposed targeted lipidomics with intact lipid A precursor quantification in 4599 to test the flux model's pool-size prediction.
- Test whether LptB ATPase availability limits sphingolipid transport, for example by varying LptB levels in the Δlpxc background. This would probe the proposed competition mechanism.
- Check whether other lipid A-deficient bacteria keep sphingolipid biosynthesis constitutive. This would test whether the Caulobacter result generalizes.
