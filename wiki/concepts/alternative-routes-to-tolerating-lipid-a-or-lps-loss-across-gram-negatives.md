---
type: "Concept"
description: "Which species-specific substitution routes (sphingolipid, peptidoglycan remodeling, capsule, acylation truncation) permit survival without LPS, and what that predicts for resistance; stops at presence/absence evidence and predictions."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md"]
---
# Alternative routes to tolerating lipid A or LPS loss across Gram-negatives

Four Gram-negatives were compared for how they might tolerate loss of lipid A or LPS (lipopolysaccharide): Caulobacter crescentus, Acinetobacter baumannii, Neisseria meningitidis and Moraxella catarrhalis. The evidence is presence/absence of genes (PaperBLAST text matching plus NCBI annotation) set beside published routes. It comes from one report, [[summaries/caulobacter_fur_lipida_loss__REPORT]], and it stops at presence/absence and predictions. [src: caulobacter_fur_lipida_loss]

## Caulobacter: sphingolipid substitution

Caulobacter is the only one of the four species with the sphingolipid pathway. PaperBLAST ([[entities/paperblast]]) presence/absence found spt (serine palmitoyltransferase), bcerS (bacterial ceramide synthase) and sphingosine kinase only in C. crescentus. NB06b NCBI annotation re-tested this and confirmed it: spt and cerR (ceramide reductase) each follow the pattern "Caulobacter only". The report tabulates spt as PaperBLAST (7,0,0,0) plus NCBI (7,0,0,0), and cerR as PaperBLAST (1,1,0,0) plus NCBI (6,0,0,0). Counts from NB06b NCBI were spt 7,0,0,0 and cerR 6,0,0,0 across the four species. Olea-Ozuna et al. 2020/2024 (PMIDs 33063925, 39093898) independently support this. [src: caulobacter_fur_lipida_loss]

The sensor kinase ChvG and response regulator ChvI are also Caulobacter-only in this panel. NCBI counts were ChvG 5,0,0,0 and ChvI 6,0,0,0. This fits Greenwich et al. 2023 (PMID 37040790), which reviews the conserved alphaproteobacterial ChvG-ChvI circuit. None of the three comparators is an alphaproteobacterium or Bacteroidetes. [src: caulobacter_fur_lipida_loss]

The report argues that the other three species cannot use the Caulobacter Δfur plus anionic-sphingolipid rescue, because they lack the substitute lipid machinery. It also asserts that Caulobacter has none of the other routes, so sphingolipid substitution is its only viable path. [src: caulobacter_fur_lipida_loss] See [[entities/caulobacter-crescentus]].

## Routes in the other species

The report says the published alternative routes match what each genome encodes. [src: caulobacter_fur_lipida_loss]

| Species | Published route | Genomic support in the report |
|---|---|---|
| A. baumannii | Δlpxc survives through PBP1A loss plus LdtJ/LdtK (Kang et al. 2021, PMID 33402533) [src: caulobacter_fur_lipida_loss] | Has PBP1A and Ld-transpeptidases [src: caulobacter_fur_lipida_loss] |
| N. meningitidis | ΔlpxA survives through capsule substitution (Steeghs et al. 2001, PMID 11742971) [src: caulobacter_fur_lipida_loss] | Large capsule locus with 9 PaperBLAST hits, against 2-3 in the others [src: caulobacter_fur_lipida_loss] |
| M. catarrhalis | Late-acyltransferase truncation (Gao et al. 2008, PMID 18795947) [src: caulobacter_fur_lipida_loss] | No genomic count for M. catarrhalis is given in these claims |

The report links the acylation-truncation route to the lpxX/lpxL late acyltransferases, which it finds in A. baumannii (8 hits) and N. meningitidis (3 hits) but not in C. crescentus (0). [src: caulobacter_fur_lipida_loss]

The report calls Caulobacter Δlpxc engagement of SdpA/PleA and Pal-Tol peptidoglycan remodeling biologically analogous to the A. baumannii route but mechanistically distinct. Both organisms reorganize peptidoglycan when LPS/LOS is removed, but with different enzyme families. [src: caulobacter_fur_lipida_loss] See [[concepts/peptidoglycan-remodeling-and-tol-pal-engagement-after-outer-membrane-lps-loss]].

## Absence in the comparators and what it predicts

A. baumannii, N. meningitidis and M. catarrhalis do not encode the sphingolipid pathway. The report says NCBI annotation, PaperBLAST text matching and the literature independently support this absence. It says the same for ChvG-ChvI. [src: caulobacter_fur_lipida_loss]

The report's structural-unavailability model predicts that adding the Caulobacter sphingolipid pathway to A. baumannii should be neutral or modestly protective under colistin selection. The PBP1A/Ldt route works independently of sphingolipids. A sphingolipid-engineered A. baumannii should therefore have two alternative routes to colistin resistance. The report predicts more colistin-resistant escapers. [src: caulobacter_fur_lipida_loss] These are predictions, not measurements.

The report notes that one bcerS query failed in C. crescentus, though other markers confirmed the result. For full rigor, it proposes Pfam HMM searches against named RefSeq proteomes, including GCF_000196795.1 for A. baumannii ATCC 17978. [src: caulobacter_fur_lipida_loss] See also [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]].

## Open Directions

- Run the proposed Pfam HMM searches (for example PF00155 serine palmitoyltransferase) against named RefSeq proteomes. This would test the annotation-based absence calls with a sequence-based method.
- Build a sphingolipid-expressing A. baumannii and count colistin-resistant escapers. This would test the prediction of two independent routes.
- Extend the panel to more alphaproteobacteria and Bacteroidetes. This would show whether the sphingolipid route is a lineage trait or a Caulobacter trait.
- Count lpxX/lpxL hits in M. catarrhalis. This would close the gap in genomic support for the acylation-truncation route.
