---
type: "Concept"
description: "How far single-replicate outer-membrane proteome comparisons can be interpreted against transcript data, using Lpt, lptC2, Pal and related proteins; stops at inference limits and replication needs."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md"]
---
# Transcript-protein discordance and single-replicate proteomics limits

In this report, the single-replicate outer-membrane proteome of Caulobacter crescentus gives only the direction of protein change, because it has no per-protein statistics. Transcript and protein data disagree for the canonical Lpt (lipopolysaccharide transport) proteins and for lptC2. The report treats the Lpt protein decline, the lptC2 induction and the Pal-Tol upregulation as findings that need replicated proteomics, scheduled for summer 2026, before they are claimed at publication rigor. [src: caulobacter_fur_lipida_loss] See also [[concepts/sphingolipid-and-shared-lpt-transport-in-lipid-a-deficient-bacteria]] and [[summaries/caulobacter_fur_lipida_loss__REPORT]].

## What the proteome can and cannot support

The outer-membrane proteome has one replicate per strain and no per-protein statistics, so only direction is interpretable. The lptC2 protein induction, the Pal-Tol upregulation, the LptD/LptE protein decline and the CCNA_01217 protein increase all need replication before publication-rigor claims. The report also proposes targeted Western blots against lptC2-tagged and Pal-tagged strains to strengthen these claims. [src: caulobacter_fur_lipida_loss]

## Canonical Lpt: transcript versus protein

At the transcript level, canonical Lpt maintenance passed. No component was down at FDR (false discovery rate) <0.05, and MsbA-like CCNA_00307 (+0.89, FDR 0.01) and LptC-related CCNA_03716 (+0.56, FDR 0.005) were up. The report describes the canonical Lpt apparatus in the Δlpxc state as showing transcript upregulation with protein-level discordance. It states that the transcript upregulation fits the Uchendu 2026 shared-component model, but the two Lpt proteins directly measured go in the opposite direction. [src: caulobacter_fur_lipida_loss]

The two detected canonical proteins, LptD and LptE, decline in the rescued strain, by −0.47 and −0.78 log2 respectively. LptD (CCNA_01760) had log2(4672/4659) −0.47 and log2(4672/4580) −0.62. LptE (CCNA_03866) had log2(4672/4659) −0.78 and log2(4672/4580) −0.68. [src: caulobacter_fur_lipida_loss]

The report labels this protein check post-hoc, not pre-registered, and discordant with the transcripts. It rests on a single replicate. The MsbA-like protein was detected only in the rescued strain, at abundance 300 in 4672 and NaN (not a number) in the others. Its direction relative to wild type therefore cannot be computed. [src: caulobacter_fur_lipida_loss]

Single-replicate proteomics cannot resolve whether the LptD/LptE decline reflects reduced demand for LPS-specific transport or contradicts the shared-component model. It also cannot settle the state of the canonical apparatus. For the rescued strain, the open alternatives are functionally maintained, substrate-limited or downregulated at the protein level. For the Δlpxc state, the report names maintained, replaced or downregulated. [src: caulobacter_fur_lipida_loss]

## lptC2: apparent decoupling

For the sphingolipid-specific lptC2 (CCNA_01226), the transcript changed by −0.60 (FDR 0.034). The protein log2(4672/4659) was +1.08. The report reads this as suggestive of post-transcriptional stabilization but not statistically established. [src: caulobacter_fur_lipida_loss]

The +1.08 step is not the net change. lptC2 protein was already down −0.42 log2 in the intermediate strain (4659/4580). The net change versus wild type is therefore +0.66 log2 (≈1.58×), not +1.08. The 4672/4659 step is partly a recovery from a prior decrease. Another statement in the report says the lptC2 protein accumulates >2-fold despite transcript downregulation. The report gives both figures. [src: caulobacter_fur_lipida_loss]

CCNA_01217 protein showed log2 = +0.77 in 4672 versus 4659, or +0.74 versus wild type. The report calls these sphingolipid-machinery observations consistent with post-transcriptional stabilization when LpxC competition for the shared LptB ATPase disappears. It says they do not statistically establish it. The post-hoc lptC2 observation is classed as a pilot observation that needs replication. [src: caulobacter_fur_lipida_loss]

## Pal

Pal CCNA_00784 rose by +2.08 at transcript level and +2.84 at protein level in the Δlpxc state. The report lists this Pal-Tol upregulation among the post-hoc findings that need replication before publication. [src: caulobacter_fur_lipida_loss] See [[concepts/peptidoglycan-remodeling-and-tol-pal-engagement-after-outer-membrane-lps-loss]].

## Open Directions

- Replicate the outer-membrane proteome, which the data provider has already planned for summer 2026. Test the per-protein direction of LptD, LptE, lptC2, Pal and CCNA_01217 with statistics.
- Run targeted Western blots against lptC2-tagged and Pal-tagged strains as an independent check on the proteomic claims.
- Report the lptC2 change against both the intermediate strain and wild type in the replicated data. This separates recovery from net induction.
- Aim for detection of the MsbA-like protein in all strains, so that a direction relative to wild type can be computed.
