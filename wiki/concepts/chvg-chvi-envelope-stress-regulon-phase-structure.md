---
type: "Concept"
description: "Temporal partitioning of the ChvG-ChvI regulon (early, both-phase, late) in response to Fur/SspB release and lipid A loss, including the SigU attribution test; stops at transcriptional cohorts."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md"]
---
# ChvG-ChvI envelope-stress regulon phase structure

This page covers the phase structure of the ChvG-ChvI envelope-stress regulon in [[entities/caulobacter-crescentus]]. It describes when regulon genes respond after Fur/SspB release and after lipid A loss, and it covers the test of whether SigU drives the late cohort. The evidence comes from one report, [[summaries/caulobacter_fur_lipida_loss__REPORT]]. The phase structure is well supported. The SigU-as-driver hypothesis is only partly supported. [src: caulobacter_fur_lipida_loss]

## Literature Context

The one candidate paper, a study of the two-component system ChvGI in Caulobacter crescentus, supplies the reference ChvI regulon that the corpus uses [PMID 36480504](https://pubmed.ncbi.nlm.nih.gov/36480504/). Two-component systems (TCS) let bacteria sense and respond to environmental change. The sensor kinase ChvG autophosphorylates on signals that are still unknown, and it phosphorylates the response regulator ChvI to control transcription. The authors determined the ChvI regulon. They report that ChvI shapes cell envelope architecture by controlling outer membrane, peptidoglycan assembly/recycling and inner membrane proteins. They also found that ChvI phosphorylation is activated by vancomycin treatment. Their chv mutants were impaired by osmotic imbalance in synthetic minimal media. Mutants were also impaired by antibiotics that target peptidoglycan transpeptidation during cell elongation. They conclude that ChvGI mainly monitors osmotic imbalance and peptidoglycan damage to maintain envelope homeostasis. The abstract does not give the number of regulon genes or the sample sizes, so those details cannot be checked here [PMID 36480504](https://pubmed.ncbi.nlm.nih.gov/36480504/).

The corpus findings are consistent with this picture. The late cohort of 49 genes, induced only after lipid A loss, includes the LolA-family carrier CCNA_03820, the Pal-like CCNA_00784 and several TBDTs. These are outer-membrane and envelope-integrity functions, which fit a regulon that controls outer membrane and envelope architecture [PMID 36480504](https://pubmed.ncbi.nlm.nih.gov/36480504/). The report's reading of lipid A loss as an envelope insult that engages ChvI also fits a system that responds to envelope damage. That paper tested vancomycin and osmotic challenges, not lipid A loss or Fur/SspB release. Applying the regulon to those conditions therefore extends it to new triggers. It does not replicate the earlier work.

The corpus claims that go beyond this paper are the following. The first is the disjoint partition into 20 unique-to-early, 10 both-phase and 49 late genes. The second is ChvI (CCNA_00237) induction in both contrasts, which the report presents as autoregulation. The candidate abstract does not mention a temporal partition or autoregulation, so these claims are novel relative to it, and they rest on one report in one organism. The regulator-to-structural theme shift is not statistically significant (Fisher p=0.243). The attribution of the late cohort to SigU is only partial, and the candidate paper does not address SigU at all. These points are neither supported nor contradicted by the literature retrieved here, and they remain open to the SigU-induction experiment proposed in the hub.

## Phase partition

The report finds that the ChvI regulon engages in two phases with cooperative continuation. The reference sets were the published Caulobacter ChvI regulons of Stein et al. 2021 (PMID PubMed identifier 34124942) and Quintero-Yanes et al. 2022 (PMID 36480504). Their union is 488 ChvI-induced genes in the tested universe. Of these, 20 genes are unique-to-early, 10 are in both phases and 49 are late. This gives 79 ChvI-induced genes engaged in the data. The partition passed the pre-registered threshold of at least 10 genes per cohort strongly. The report provides a gene-by-gene phase assignment (early/both/late) with 89 rows. [src: caulobacter_fur_lipida_loss]

An earlier draft described an "early cohort of 30 genes" that included the 10 both-phase genes. The report corrected this to the disjoint partition of 20, 10 and 49. It states that the phase-structure verdict is unchanged. The same correction applies to ChvI itself. An earlier draft labeled it as early-cohort, but it belongs to the 10-gene both-phases subset. [src: caulobacter_fur_lipida_loss]

### Early cohort

The unique-to-early cohort has 20 genes induced in 4584-vs-4580 but not in 4599-vs-4584. [src: caulobacter_fur_lipida_loss] It includes:
- the lasso peptide cyclase CCNA_02794 at +8.6 [src: caulobacter_fur_lipida_loss];
- the ApbE iron-sulfur cluster repair protein at +3.8 [src: caulobacter_fur_lipida_loss];
- *imuB* SOS DNA polymerase at +1.5, which corroborates Leaden 2018's SOS-activation finding under Δ*fur*. [src: caulobacter_fur_lipida_loss]

### Both-phase cohort

The both-phase cohort has 10 genes induced in both contrasts, which the report reads as cooperative continuation. ChvI itself (CCNA_00237) is in this set, with logFC +1.45 in 4584-vs-4580 and continued induction in 4599-vs-4584. The report calls this direct evidence of ChvG-ChvI autoregulation during Fur+SspB release. [src: caulobacter_fur_lipida_loss] The cohort also includes:
- the SIMPL family gene CCNA_02378 (+1.9 → +3.9) [src: caulobacter_fur_lipida_loss];
- the amelogenin/CpxP-related CCNA_03997. CpxP is the *E. coli* envelope-stress chaperone partner of CpxA. [src: caulobacter_fur_lipida_loss]

### Late cohort

The late-consequence cohort has 49 genes induced only after lipid A is lost, in 4599-vs-4584. [src: caulobacter_fur_lipida_loss] It includes:
- the LolA-family outer-membrane lipoprotein carrier CCNA_03820 (+2.89) [src: caulobacter_fur_lipida_loss];
- the Pal-like CCNA_00784 (+2.08) of the Tol-Pal envelope-integrity complex [src: caulobacter_fur_lipida_loss];
- a *zot*-like membrane perturber, the *osrP* stress protein and multiple TBDTs. [src: caulobacter_fur_lipida_loss]

The report reads LolA induction under Δ*lpxc* lipid A loss as a generic outer-membrane stress response in Caulobacter. It notes that Uchendu et al. 2026 showed LolA induced under Δ*spt* sphingolipid loss. The report states that this full disjoint partition had not been characterized before. [src: caulobacter_fur_lipida_loss]

### Functional themes

The themes shift from regulator-rich early to envelope-structural late. The early set has 6.7% regulator/TCS (two-component system) in the unique-to-early 20. The late 49 have 10.2% envelope/OM and 12.2% TBDT. Lipid/membrane and PG/cell wall categories are at 0% in early. This shift is not statistically discriminated. The Fisher exact test of envelope/transport/regulator enrichment, late versus unique-to-early, gave p=0.243. The shift is therefore only suggestive. [src: caulobacter_fur_lipida_loss]

## SigU attribution test

The hypothesis that SigU drives the late cohort was only partly supported. The literature could not supply a gold standard. SigU (CCNA_02977) is uncharacterized in [[entities/paperblast]], and the scout returned zero substantive snippets. The report states that the published literature contains no Caulobacter SigU regulon. [src: caulobacter_fur_lipida_loss]

The report therefore reframed the test from literature overlap to a functional coherence check on the late cohort. The check returned 24.5% envelope/transport/regulator enrichment. That is below the 50% relaxed criterion, and the pre-registered criterion was at least 50% plus Fisher p<1e-3. Even the relaxed criterion failed (Fisher p=0.243). [src: caulobacter_fur_lipida_loss] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]] for the wider discipline.

The report treats the late ChvI cohort as a candidate target list to validate. It states that targeted SigU-induction RNA-seq would resolve the cohort attribution. It proposes characterizing the SigU regulon with ectopic vanillate-inducible SigU expression, RNA-seq and genome-wide differential expression. [src: caulobacter_fur_lipida_loss]

## Open Directions

- Run SigU-induction RNA-seq with ectopic vanillate-inducible SigU expression, then genome-wide differential expression. This would test whether the 49 late genes are SigU targets, which the literature gap prevents.
- Compare the SigU-responsive gene set with the ChvI late cohort, using the 89-row phase assignment table as the reference.
- Repeat the theme comparison on a larger or independent dataset. The late versus early difference (p=0.243) is underpowered with 20 early genes.
- Test whether the both-phase genes, including ChvI, CCNA_02378 and CCNA_03997, respond to ChvG-ChvI perturbation directly. This would check the autoregulation reading.
