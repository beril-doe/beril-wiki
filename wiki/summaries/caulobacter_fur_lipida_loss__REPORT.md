---
type: "Summary"
description: "Summary of the project The regulatory and proteomic architecture of Δ*fur*-permitted lipid A loss in *Caulobacter crescentus*."
doc_type: "short"
full_text: "sources/caulobacter_fur_lipida_loss__REPORT.md"
---
# The regulatory and proteomic architecture of Δ*fur*-permitted lipid A loss in *Caulobacter crescentus*

This report asks how *Caulobacter crescentus* survives loss of lipid A (the Δ*lpxc* rescued state) when Δ*fur* and Δ*sspB* are also deleted. It combines transcript contrasts, RB-TnSeq fitness data, a single-replicate outer-membrane proteome and a four-species comparison. The Δ*fur* arm, ChvI phase structure, peptidoglycan remodeling and constitutive sphingolipid synthesis have direct statistical support. The Δ*sspB* respiratory-protection role, the SigU driver role and the protein-level Lpt story are hypotheses or single-replicate observations. [src: caulobacter_fur_lipida_loss]

## Key Findings

### Fur derepression is supported; ΔsspB protection is a hypothesis
The 4584-vs-4580 contrast correlates with Leaden 2018's Δ*fur* signal (Spearman ρ = 0.315, p = 2.08e-03, 93 DEGs, 71% sign concordance), so Fur derepression is a major driver. A set of Δ*fur* genes is buffered, mainly the cbb3/cyd/fix-NOPQ respiratory operon. The report calls ΔsspB respiratory protection a plausible hypothesis, not statistically distinguished from genome background. Fitness data agree: Path A, the clean Fur-signature set, is marginally enriched for envelope-stress phenotypes (17 of 32, fold 1.60×, p = 0.016), and Path B, the SspB-buffered set, is not (9 of 26, fold 1.04×, p = 0.515). The iron-limitation arm could not be tested, because the compendium has zero iron-limitation experiments. The claim that respiratory ATP is required was demoted to a working hypothesis. [src: caulobacter_fur_lipida_loss] See [[concepts/fur-derepression-and-transcript-buffering-by-regulator-co-deletion]].

### Envelope-stress responses: ChvI phases and peptidoglycan remodeling
The ChvI regulon passes its pre-registered two-phase threshold strongly. The SigU-as-driver half is only partial: the late cohort failed even a relaxed coherence criterion (Fisher p=0.243), and no SigU regulon is published. Peptidoglycan remodeling passes strongly. It is mostly downregulation (20 DOWN) with specific inductions, and an earlier "bidirectional" framing overstated this. Pal rises in both transcript and protein, and the report also lists it in the late ChvI cohort. The retrograde phospholipid transport reading of Pal comes from Tan & Chng 2025, so it is an inference. [src: caulobacter_fur_lipida_loss] See [[concepts/chvg-chvi-envelope-stress-regulon-phase-structure]] and [[concepts/peptidoglycan-remodeling-and-tol-pal-engagement-after-outer-membrane-lps-loss]].

### Sphingolipid and Lpt: constitutive synthesis, discordant transport
Sphingolipid biosynthesis is constitutive (0/6 genes UP; *spt* DOWN -0.64, FDR 0.002), so rescue does not need upregulation. CtpA upregulation was rejected at the pre-registered bar (pvalue=0.048, FDR=0.109, not detected in the proteome), and its LpxF-substitute role is untested. Lpt transcripts are maintained or up (0 components DOWN), but the measured LptD protein falls and lptC2 shows transcript -0.60 against protein +1.08. All protein results come from one replicate per strain, so only direction is interpretable. [src: caulobacter_fur_lipida_loss] See [[concepts/sphingolipid-and-shared-lpt-transport-in-lipid-a-deficient-bacteria]] and [[concepts/transcript-protein-discordance-and-single-replicate-proteomics-limits]].

### Species specificity, and a method correction
Spt, bcerS and sphingosine kinase were absent from *A. baumannii*, *N. meningitidis* and *M. catarrhalis*, and ChvG-ChvI is Caulobacter-restricted. The NCBI re-test and independent literature confirm this. The report argues that the others lack the substitute lipid machinery. The first PaperBLAST screen had a ~80% false-negative rate on Caulobacter's own lipid A genes. The headline claims depend on comparator absences, which NCBI confirmed. [src: caulobacter_fur_lipida_loss] See [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]].

## Fur derepression and ΔsspB buffering of respiratory genes

The report found that Fur derepression is a major, statistically supported driver of the Δ*fur* Δ*sspB* transcript signal in *Caulobacter crescentus*. It also found that ΔsspB buffers part of the Fur-repressed program, mainly a respiratory operon. The Δ*fur* arm has direct statistical support, but the respiratory-protection role of ΔsspB is only a hypothesis. [src: caulobacter_fur_lipida_loss] See [[concepts/fur-derepression-and-transcript-buffering-by-regulator-co-deletion]] for the cross-project view.

### Fur derepression is supported

The 4584-vs-4580 contrast (Δ*fur* Δ*sspB* Δ*rsaA* vs Δ*rsaA*) correlates with Leaden 2018's Δ*fur* signal at Spearman ρ = 0.315, p = 2.08e-03 over 93 Leaden Δ*fur* DEGs, with 71% sign concordance. The report reads this as confirming Fur derepression as a major component of its signal. Leaden et al. 2018 (PMID 30210482) is a published Caulobacter Δ*fur* RNA-seq study. The report re-analyzed its supplementary Table 2 in NB01 to get a Fur-only DEG signature. [src: caulobacter_fur_lipida_loss]

In the scatter, an amplified Fur-derepression cohort exceeds Leaden's logFC in the top-right quadrant. HutA, the iron-derepressed TBDT, is the extreme top-right point, at +10.5 here versus Leaden's +2.2. The report marks as supported that Δ*fur* derepresses TBDT and iron-uptake systems. The earlier Fur ChIP/microarray study of da Silva Neto et al. 2009 (PMID 19520766) cross-validates the concordant_strong set (HutA, FrpB-like cluster, bacterioferritin) as canonical Fur targets. [src: caulobacter_fur_lipida_loss]

### ΔsspB buffers a respiratory program

Of the 93 Leaden Δ*fur* DEGs, 53 are buffered: logFC is ~0 in 4584-vs-4580 despite -5 to -9 in Leaden. The buffered cohort sits near y=0 and spans Leaden's full -9 to -5 range. The buffered set is dominated by the cbb3 / cyd / *fix*-NOPQ micro-aerobic respiratory operon: CCNA_01466-01476, *ccoNOPQ*, *cydCDA* and *fixG/H/I*. The report calls this transcript-level buffering real. It presents the buffering as a new observation, possible only by comparing Δ*fur* Δ*sspB* with Leaden's Δ*fur*-alone data. It interprets ΔsspB co-deletion as buffering a program that Δ*fur* alone would otherwise repress. [src: caulobacter_fur_lipida_loss]

### Limits

- The "dual-release switch" framing holds only in part. The Δ*fur* arm is supported. Respiratory protection by ΔsspB is a plausible hypothesis, not statistically distinguished from genome background. [src: caulobacter_fur_lipida_loss]
- The importance of the buffered respiratory genes for Δ*lpxc* rescue stays hypothetical. The Path B fitness data do not statistically discriminate these genes from genome background under envelope stress. [src: caulobacter_fur_lipida_loss] See [[concepts/calibration-of-fitness-phenotype-thresholds-against-genome-background]].
- The transcriptome used a single growth condition, PYE rich medium. Its Fur signal is therefore constitutive Δ*fur* derepression, not a real iron-limitation response. [src: caulobacter_fur_lipida_loss]

### Proposed genetic tests

The dual-release-switch model makes two predictions [src: caulobacter_fur_lipida_loss]:
- Δ*lpxc* should not be viable on a Δ*fur*-alone background (sspB intact), because the cbb3/*fix* respiratory chain would shut down. [src: caulobacter_fur_lipida_loss]
- Δ*lpxc* should not be viable on a Δ*sspB*-alone background (fur intact), because Fur would repress transport machinery needed for sphingolipid trafficking. [src: caulobacter_fur_lipida_loss]

The report states that both predictions are testable in the existing Ryan-lab strain background. [src: caulobacter_fur_lipida_loss]

## Fitness phenotypes of Fur-released gene sets under envelope stress

The Caulobacter RB-TnSeq fitness data ask whether Fur-released gene sets matter for fitness under envelope stress. Path A, the clean Fur-signature set, is marginally enriched for envelope-stress phenotypes. Path B, the SspB-buffered set, is not enriched over background. The iron-limitation arm could not be tested. [src: caulobacter_fur_lipida_loss]

### Dataset and background rate

The Fitness Browser (FB) dataset `kescience_fitnessbrowser` (orgId=`Caulo`) has 198 experiments, which the report used to rank Fur-released gene sets under envelope stress. The compendium has 95 stress experiments (envelope-, drug- and metal-related), 46 nitrogen-source, 42 carbon-source, 10 PYE control and 5 other experiments. The envelope-stress subset has 22 experiments. The report judges that enough to compare gene-set phenotype-bearing rates with the genome background. [src: caulobacter_fur_lipida_loss]

The genome background is 33.25%. A gene counts as phenotype-bearing if |fitness t| > 4 in at least 2 envelope-stress experiments. Of 3943 Caulobacter genes, 1311 are phenotype-bearing. [src: caulobacter_fur_lipida_loss]

### Path A is marginally enriched; Path B is not

Path A has 17 phenotype-bearing genes out of 32 (53.1%). Its background-corrected hypergeometric enrichment is fold = 1.60×, p = 0.016. After recalibration, Path A met the requirement of p<0.05 and fold≥1.5×, and the report scores H2 for Path A as supported. [src: caulobacter_fur_lipida_loss]

Path B (SspB-buffered, cbb3/fix-rich) has 9 phenotype-bearing genes out of 26 (34.6%), with fold = 1.04×, p = 0.515. It failed the recalibrated requirement, so the report scores it as not supported. The fitness data therefore do not selectively support the cbb3/fix genes as more critical than randomly drawn Caulobacter genes under envelope stress. The report demoted this arm to a hypothesis. [src: caulobacter_fur_lipida_loss]

Path A consists of Fur-released TonB-dependent transporters (TBDTs) and iron-uptake systems. ChvT (CCNA_03108) has |t| = 43.7 under envelope stress. Other Fur-derepressed TBDTs (CCNA_02910, 00210, 02048, 00028) have |t| 9-28. ChvT, HutA and the FrpB cluster encode outer-membrane transport machinery whose normal job is iron acquisition. [src: caulobacter_fur_lipida_loss] See [[concepts/chvg-chvi-envelope-stress-regulon-phase-structure]] for ChvT in its regulon context.

### Threshold miscalibration

The pre-registered ≥10% threshold sat below the 33.25% background rate. Passing it alone says nothing about specific mechanistic importance. It is essentially a presence test, not an enrichment test. Both paths passed it (53% and 35%), so it could not separate them. Adversarial review surfaced the miscalibration. The report's formal H2 verdict now uses hypergeometric enrichment against background. It recommends calibrating such thresholds against the genome-wide background rate and using fold-enrichment, because a ≥10% threshold against a 33% background passes any random gene set. [src: caulobacter_fur_lipida_loss] See [[concepts/calibration-of-fitness-phenotype-thresholds-against-genome-background]].

### Untestable iron arm

The compendium has zero pure iron-limitation experiments, against a preflight requirement of ≥3. The report therefore descoped H2 to the envelope axis only. The KBase Data Lakehouse fitness data gave multi-condition resolution for the envelope arm only. The iron arm stays exploratory. [src: caulobacter_fur_lipida_loss]

### What remains hypothesis

SspB-deletion buffering of respiratory-chain genes is real at the transcript level. The fitness data do not independently show that this set is critical for Δlpxc rescue. The report demoted "respiratory ATP required" from an established finding to a working hypothesis. The model is plausible but not established by these data. [src: caulobacter_fur_lipida_loss]

The report also proposes that, in the rescued state, iron-uptake machinery may take part in sphingolipid (CPG) trafficking via the shared Lpt apparatus. It does not demonstrate this. [src: caulobacter_fur_lipida_loss] See [[concepts/sphingolipid-and-shared-lpt-transport-in-lipid-a-deficient-bacteria]].

### Proposed follow-up

Testing the iron axis needs new RB-TnSeq experiments under bipyridyl chelation, or a cross-walk to Leaden 2018's published Δfur phenotype. A small targeted set of experiments under bipyridyl chelation, ferric salt supplementation and hemin would test whether the Fur-released subset with envelope-stress phenotypes also scores under iron limitation. [src: caulobacter_fur_lipida_loss]

## Two-phase ChvI regulon engagement and the SigU question

The report tested whether the ChvI envelope-stress regulon in *Caulobacter crescentus* switches on in two phases, and whether the sigma factor SigU drives the late phase. The phase structure passes its pre-registered threshold. The SigU-as-driver half is only partly supported, because the coherence check fell below its relaxed criterion and SigU has no published regulon. [src: caulobacter_fur_lipida_loss] See also [[concepts/chvg-chvi-envelope-stress-regulon-phase-structure]].

### Phase partition of the ChvI regulon

The union of the published Stein 2021 and Quintero-Yanes 2022 ChvI regulons gives 488 ChvI-induced genes in the tested universe. Both papers served as reference sets for the report's H1 partition test. Of these, 79 are engaged in the report's data, split into three disjoint cohorts of 20 unique-to-early, 10 both-phase and 49 late genes. The report says this full disjoint partition was not previously characterized. The cohort sizes passed the pre-registered threshold of at least 10 genes per cohort. [src: caulobacter_fur_lipida_loss]

An earlier draft counted an "early cohort of 30 genes" that included the 10 both-phase genes. The report corrected this to the disjoint partition, and the phase-structure verdict is unchanged. [src: caulobacter_fur_lipida_loss]

| Cohort | Genes | Contrast pattern |
|---|---|---|
| unique-to-early | 20 | induced in 4584-vs-4580, not in 4599-vs-4584 [src: caulobacter_fur_lipida_loss] |
| both-phase | 10 | induced in both contrasts, read as cooperative continuation [src: caulobacter_fur_lipida_loss] |
| late-consequence | 49 | induced only after lipid A loss, in 4599-vs-4584 [src: caulobacter_fur_lipida_loss] |

### Cohort contents

The unique-to-early cohort includes lasso peptide cyclase CCNA_02794 at +8.6 and the ApbE iron-sulfur cluster repair protein at +3.8. It also includes *imuB* SOS DNA polymerase at +1.5, which the report says corroborates Leaden 2018's SOS activation under Δ*fur*. [src: caulobacter_fur_lipida_loss]

The both-phase cohort includes ChvI itself (CCNA_00237), at logFC +1.45 in 4584-vs-4580. The report reads this as direct autoregulation of ChvG-ChvI during the Fur+SspB release phase. An earlier draft had labeled ChvI as early-cohort. The report corrected this: ChvI is in the 10-gene both-phase subset. The cohort also includes SIMPL-family CCNA_02378, which goes from +1.9 to +3.9. A third member is the amelogenin/CpxP-related CCNA_03997. CpxP is the *E. coli* envelope-stress chaperone partner of CpxA. [src: caulobacter_fur_lipida_loss]

The late cohort includes the LolA-family outer-membrane lipoprotein carrier CCNA_03820 at +2.89. Uchendu et al. 2026 showed this gene induced under Δ*spt* (sphingolipid loss). The report concludes that seeing it under Δ*lpxc* (lipid A loss) too makes LolA a generic outer-membrane stress response in Caulobacter. Other late members are Pal-like CCNA_00784 at +2.08, part of the Tol-Pal envelope-integrity complex, a *zot*-like membrane perturber, the *osrP* stress protein and multiple TBDTs. [src: caulobacter_fur_lipida_loss]

### Regulator-to-structural shift

The report describes a theme shift from regulator-rich early to envelope-structural late. The unique-to-early 20 are 6.7% regulator/TCS. The late 49 are 10.2% envelope/OM and 12.2% TBDT, and lipid/membrane and PG/cell wall categories are at 0% in early. This shift is suggestive only. The Fisher exact test of envelope/transport/regulator enrichment in late versus unique-to-early was not significant (p=0.243). [src: caulobacter_fur_lipida_loss]

### The SigU question

The reframed SigU coherence check on the late cohort returned 24.5% envelope/transport/regulator enrichment. That is below the 50% relaxed criterion. The pre-registered criterion was at least 50% envelope/transport/regulator plus Fisher p<1e-3, and the report scores H1 SigU-as-driver as PARTIAL. The report reframed the test from literature overlap to functional coherence. Even the relaxed criterion failed (Fisher p=0.243). [src: caulobacter_fur_lipida_loss]

The report gives a literature gap as the reason the check could not be validated. SigU (CCNA_02977) is uncharacterized in PaperBLAST, and the scout returned zero substantive snippets. So the late cohort's coherence cannot be checked against a gold standard. The report states that the published literature contains no Caulobacter SigU regulon. It concludes that the phase-structure half of H1 is supported and SigU-as-driver is partial, pending SigU-induction RNA-seq. [src: caulobacter_fur_lipida_loss]

### Proposed next steps

The report proposes ectopic vanillate-inducible SigU expression followed by RNA-seq and genome-wide differential expression. This would resolve attribution of the late cohort. The NB03 late ChvI cohort would serve as a candidate target list to validate. [src: caulobacter_fur_lipida_loss]

## Constitutive sphingolipid biosynthesis and the CtpA test

In *Caulobacter crescentus*, the report finds that sphingolipid biosynthesis is constitutive during Δlpxc rescue, and it rejects CtpA upregulation at the pre-registered bar. The sphingolipid result is rated strongly supported. The CtpA result is a transcript-level near miss with no protein detection, so the CtpA role stays untested. [src: caulobacter_fur_lipida_loss]

### Sphingolipid biosynthesis is constitutive

None of the 6 biosynthesis genes was up, which supports the constitutive-pathway hypothesis strongly. In the panel, *spt* was down -0.64 (FDR 0.002) and *sphk* was down -0.40 (FDR 0.02). The report states that zero biosynthesis genes are significantly up and that *spt* and *sphk* are mildly down. Orientation work (NB00) had already rejected the initial framing that Δfur derepresses sphingolipid biosynthesis, because the pathway is not induced. [src: caulobacter_fur_lipida_loss]

The report concludes that rescue does not require biosynthesis upregulation and that the existing CPG pool suffices. It infers that rescue must be flux-driven or post-transcriptional, since lipid-A loss does not raise CPG-biosynthesis transcript. [src: caulobacter_fur_lipida_loss] This inference is an interpretation, not a direct measurement.

### CtpA rejected at the pre-registered bar

The 4599-vs-4584 contrast was designed to isolate the Δlpxc-specific response. The pre-registered passing bar was FDR<0.05 or ≥2× protein. The BORDERLINE criterion required both 0.05 < pvalue < 0.15 and protein detection. CtpA (CCNA_03113) had transcript logFC +0.58, pvalue=0.048 and FDR=0.109. The pvalue fails the BORDERLINE lower bound of 0.05, and the FDR fails the PASS bar of 0.05. CtpA was not detected in the single-replicate outer-membrane proteome. The report therefore rejects the result. It corrects earlier drafts that had labelled it BORDERLINE. [src: caulobacter_fur_lipida_loss]

### The cumulative contrast does not rescue the hypothesis

The cumulative 4599-vs-4580 contrast shows significant CtpA upregulation, with logFC +0.76 and FDR 0.035. That contrast conflates Δfur, ΔsspB and Δlpxc effects. The report treats it as a supplemental observation consistent with CtpA being Fur-regulated. It does not count it as evidence for lipid-A-loss-driven CtpA induction. [src: caulobacter_fur_lipida_loss] See [[concepts/contrast-design-and-confounding-in-testing-a-putative-lipid-a-processing-enzyme]] for the contrast-design issue.

### What remains untested

CtpA's proposed role as the LpxF-equivalent processing step (the Zik 2022 prediction) is not supported at the pre-registered bar. The report regards that hypothesis as untested. [src: caulobacter_fur_lipida_loss]

The report proposes two predictions:
- In 4599 (Δlpxc Δfur ΔsspB), the post-transcriptional flux model predicts the sphingolipid pool is maintained or increased despite no biosynthesis induction. It says LpxC competition for shared substrates is gone. [src: caulobacter_fur_lipida_loss]
- CtpA-mediated processing should produce a specific CPG headgroup, as the LpxF substitute step. [src: caulobacter_fur_lipida_loss]

The report proposes targeted lipidomics with intact lipid A precursor quantification to test both predictions. [src: caulobacter_fur_lipida_loss]

## Lpt apparatus and lptC2 transcript-protein discordance

The report finds that the canonical Lpt (lipopolysaccharide transport) apparatus is maintained or up at the transcript level in the *Caulobacter crescentus* Δ*lpxc* rescued state. The two canonical Lpt proteins actually detected, LptD and LptE, go down in the outer-membrane proteome. The sphingolipid-specific transporter component lptC2 shows a similar mismatch, with a transcript decrease and a protein increase. All protein-level evidence comes from a single-replicate proteome, so only direction is interpretable and replication is required. [src: caulobacter_fur_lipida_loss]

### Transcript level: Lpt apparatus maintained

Zero canonical Lpt components were down at the transcript level, so the transcript-level check passed. Two components were up: MsbA-like CCNA_00307 at +0.89 (FDR 0.01, false discovery rate) and LptC-related CCNA_03716 at +0.56 (FDR 0.005). The report reads this as consistent with the Uchendu 2026 shared-component model. That model, from Uchendu, Isom, Klein 2026, identifies the Caulobacter sphingolipid inner-membrane transporters CCNA_01213/01214/01226 (lptG2/F2/C2). It says they share the canonical LptB ATPase with LPS transport. The report summarizes the Lpt apparatus repurposing in the Δ*lpxc* state as showing transcript-protein discordance, marked MIXED. [src: caulobacter_fur_lipida_loss]

### Protein level: canonical Lpt proteins decline

The protein data are discordant with the transcripts. The report calls the transcript upregulation consistent with the shared-component model, but says the two Lpt proteins measured directly move the opposite way. The protein check was post hoc and not pre-registered. In the outer-membrane proteome, LptD (CCNA_01760) was −0.47 for log2(4672/4659) and −0.62 for log2(4672/4580). LptE (CCNA_03866) was −0.78 and −0.68 on the same two ratios. MsbA-like CCNA_00307 was detected only in rescued strain 4672 (abundance 300, NaN in the others), so its direction relative to wild type cannot be computed. [src: caulobacter_fur_lipida_loss]

The report does not settle what the LptD/LptE decline means. It could reflect reduced demand for LPS-specific transport, with canonical Lpt substrate-limited when LPS is absent. It could instead contradict the shared-component model. Single-replicate proteomics cannot separate these. The same limit applies to whether the apparatus is functionally maintained, replaced or downregulated. [src: caulobacter_fur_lipida_loss]

### lptC2 pilot observation

The report identifies CCNA_01226 (lptC2) as the Uchendu 2026 Caulobacter-specific sphingolipid inner-membrane transporter. Its transcript changed −0.60 (FDR 0.034), while its protein log2(4672/4659) was +1.08. The report states that the lptC2 protein accumulates >2-fold despite transcript downregulation. A correction narrows that figure: lptC2 protein was already down −0.42 log2 in the intermediate strain (4659/4580). The net rescued-versus-wild-type change is therefore +0.66 log2 (≈1.58×), not +1.08. The 4672/4659 step is partly a recovery from a prior decrease. The scorecard labels this a pilot observation that needs replication. [src: caulobacter_fur_lipida_loss]

The report also notes CCNA_01217, sphingolipid biosynthesis machinery required for CHIR-090 tolerance in Zik 2022. Its protein log2 was +0.77 in 4672 versus 4659, or +0.74 versus wild type. [src: caulobacter_fur_lipida_loss]

The report calls these single-replicate observations consistent with, but not statistically establishing, post-transcriptional stabilization of sphingolipid-transport machinery when LpxC competition for the shared LptB ATPase disappears. It claims the first regulatory and proteomic evidence that the shared-component model operates in a Δ*lpxc* strain. [src: caulobacter_fur_lipida_loss] That claim rests on the single-replicate data above. See also [[concepts/sphingolipid-and-shared-lpt-transport-in-lipid-a-deficient-bacteria]] and [[concepts/transcript-protein-discordance-and-single-replicate-proteomics-limits]].

### Limits and planned work

The outer-membrane proteome has one replicate per strain and no per-protein statistics. The lptC2 induction, Pal-Tol upregulation, LptD/LptE decline and CCNA_01217 increase all need the replicated proteomics scheduled for summer 2026 before publication-rigor claims. The data provider had already planned this replication. The report calls the lptC2 induction and Pal-Tol upregulation novel post-hoc findings that need replication before publication. It also proposes targeted Western blots against lptC2-tagged and Pal-tagged strains. The lptC2 post-transcriptional induction rests on one replicate. [src: caulobacter_fur_lipida_loss]

## Peptidoglycan remodeling and Tol-Pal engagement

The report asked whether peptidoglycan (PG) remodeling is engaged in rescued *Caulobacter crescentus* (the 4599-vs-4584 comparison), and found that it is. The pattern is broad shutdown of basal division and elongation machinery with a few specific inductions, notably Pal of the Tol-Pal complex. The hypothesis passed its threshold strongly. The Pal mechanism is an inference from a cited paper, not a direct measurement. [src: caulobacter_fur_lipida_loss] See also [[concepts/peptidoglycan-remodeling-and-tol-pal-engagement-after-outer-membrane-lps-loss]].

### Hypothesis H4: PG remodeling is engaged

SdpA at +4.8 log2 in the outer-membrane (OM) proteome led the report to add PG remodeling as a fourth hypothesis (H4), which the v1 plan lacked. The pre-registered gene set had 53 loci and was locked before differential-expression analysis. Of these, 28 genes met the H4 threshold, where at least 3 were required. They were 25 transcript-significant genes (FDR <0.05) plus 6 OM-proteome hits with |log2|>1, deduplicated to 28 unique loci. The scorecard records H4 as passing strongly. [src: caulobacter_fur_lipida_loss]

### Direction: mostly shutdown

Shutdown dominates: 20 of the 28 hits are down, with 5 specific transcript inductions and 3 protein inductions. The report says its earlier framing of "coordinated bidirectional reorganization" overstated the bidirectionality. [src: caulobacter_fur_lipida_loss]

Down-regulated items, described as basal division/elongation machinery, include:
- FtsI, a cell-division penicillin-binding protein. [src: caulobacter_fur_lipida_loss]
- PbpZ (-1.08 transcript), PbpC (-1.15 protein) and a D,D-transpeptidase (-1.27 protein), which are cell-elongation factors. [src: caulobacter_fur_lipida_loss]
- murD and mviN/murJ biosynthesis/flippase genes. [src: caulobacter_fur_lipida_loss]
- Multiple LdpD/E/F M23-family endopeptidases. [src: caulobacter_fur_lipida_loss]
- amiC amidase and ripA hydrolase. [src: caulobacter_fur_lipida_loss]
- Membrane-bound transglycosylase A, at -2.47 log2 protein. [src: caulobacter_fur_lipida_loss]

### Specific inductions

Against this background, SdpA, PleA, PbpX and Pal stand out as specific inductions. CCNA_01754, a transglycosylase-associated gene, is also listed as induced. SdpA CCNA_01252, a soluble lytic murein transglycosylase, rose +4.8 log2 protein. Pal CCNA_00784 is a peptidoglycan-associated OM lipoprotein of the Tol-Pal envelope-integrity complex. It rose +2.08 transcript and +2.84 protein. It is also a top late-cohort ChvI gene. The report records Pal-Tol engagement as a post-hoc finding. It interprets the whole pattern as shutdown of normal division/elongation turnover while specific lytic transglycosylases and Pal-Tol anchoring factors are engaged. [src: caulobacter_fur_lipida_loss]

### Interpretation of Pal upregulation

An earlier draft proposed that Pal compensates for loss of LPS-mediated Mg²⁺-bridged OM-LPS-Pal stacking through direct protein anchoring. The report retracted this and replaced it with the Tan & Chng reading. The retraction gave two reasons: the claim had no cited support, and it was inconsistent with current Tol-Pal biology. Tan & Chng 2025 (Nat Commun 16:2293, PMID 40055349) established the primary Tol-Pal function as retrograde phospholipid transport for OM lipid homeostasis, not LPS-Pal structural anchoring. Adversarial review had flagged this citation as missing. [src: caulobacter_fur_lipida_loss]

The revised reading is that in Δlpxc the outer leaflet loses LPS and OM lipid asymmetry is disrupted. Tol-Pal upregulation, including Pal, is then consistent with increased retrograde phospholipid transport to restore OM lipid homeostasis. Direct Pal-PG contacts may contribute as well. Caulobacter Tol-Pal is essential for OM constriction at cell division, unlike *E. coli* Tol-Pal. [src: caulobacter_fur_lipida_loss]

For comparison, Kang et al. 2021 (PMID 33402533) describe *Acinetobacter baumannii* Δlpxc through PBP1A loss plus LdtJ/LdtK. The report calls this mechanistically distinct from, but biologically analogous to, the Caulobacter SdpA/PleA and Pal-Tol response. Both organisms reorganize PG when LPS/LOS is removed, using different enzyme families. [src: caulobacter_fur_lipida_loss] See also [[concepts/alternative-routes-to-tolerating-lipid-a-or-lps-loss-across-gram-negatives]].

### Caveats and open work

- **Inference, not measurement.** The Pal interpretation depends on Tan & Chng 2025, not on the project's data alone. The data show Pal up, and the mechanism remains an inference. [src: caulobacter_fur_lipida_loss]
- **Regex false positives.** Two gene-set members likely entered by description-text matching. CCNA_00565 is a γ-glutamyltranspeptidase, a glutathione enzyme matched on "transpeptidase". [src: caulobacter_fur_lipida_loss] CCNA_01833 is a glucosylceramidase, a ceramide enzyme matched because "ceramidase" contains "amidase". [src: caulobacter_fur_lipida_loss] They stay in the union of significant hits. They do not change the H4 verdict, which is well above the ≥3 threshold, but downstream interpretation should not rest on them. [src: caulobacter_fur_lipida_loss]
- **Proposed test.** The revised interpretation predicts increased Tol-Pal retrograde phospholipid transport in Δlpxc. [src: caulobacter_fur_lipida_loss] Pulse-chase lipidomics after exogenous fluorescent phospholipid loading would test it directly. [src: caulobacter_fur_lipida_loss]
- **Depletion experiments.** Tol-Pal essentiality in Caulobacter complicates depletion experiments, but they are testable in conditional-depletion strains. [src: caulobacter_fur_lipida_loss]

## Species specificity of sphingolipid and ChvG-ChvI machinery

The report compared four species and found the sphingolipid pathway and the ChvG-ChvI circuit only in *Caulobacter crescentus*. It argues that the other species cannot use the Δ*fur* plus anionic-sphingolipid rescue because they lack the substitute lipid machinery. The evidence is a presence/absence comparison in [[entities/paperblast]], re-tested by NCBI annotation (notebook NB06b) and supported by independent literature. The "only viable path" statement is the report's argument, not a tested result. [src: caulobacter_fur_lipida_loss]

### Species comparison

The comparison covered *Caulobacter crescentus*, *Acinetobacter baumannii*, *Neisseria meningitidis* and *Moraxella catarrhalis*. The genes *spt* (serine palmitoyltransferase), *bcerS* (bacterial ceramide synthase) and sphingosine kinase are present in *C. crescentus* and absent from the other three species. The report concludes that the three comparators do not encode the sphingolipid biosynthesis pathway. It also notes that none of the three is an alphaproteobacterium or a Bacteroidetes. [src: caulobacter_fur_lipida_loss]

ChvG-ChvI is likewise restricted to *Caulobacter* among these species. The report calls this consistent with the published alphaproteobacterial restriction of this envelope-stress circuit (Greenwich et al. 2023, PMID 37040790, a review of the conserved alphaproteobacterial ChvG-ChvI circuit). [src: caulobacter_fur_lipida_loss] See [[concepts/chvg-chvi-envelope-stress-regulon-phase-structure]] for the regulon itself.

### NCBI confirmation

NB06b re-tested the comparative arm with NCBI annotation. The report says this confirms its headline cross-species biological claims. [src: caulobacter_fur_lipida_loss] The counts below are listed in the order *C. crescentus*, *A. baumannii*, *N. meningitidis*, *M. catarrhalis*.

| Marker | NCBI counts |
|---|---|
| *spt* | 7,0,0,0 [src: caulobacter_fur_lipida_loss] |
| *cerR* | 6,0,0,0 [src: caulobacter_fur_lipida_loss] |
| ChvG | 5,0,0,0 [src: caulobacter_fur_lipida_loss] |
| ChvI | 6,0,0,0 [src: caulobacter_fur_lipida_loss] |

The PaperBLAST counts for *spt* were (7,0,0,0) and for *cerR* (1,1,0,0). The report treats the sphingolipid result as confirmed by NCBI annotation and by independent literature (Olea-Ozuna et al. 2020/2024, PMIDs 33063925, 39093898). It also treats the ChvG-ChvI distribution as confirmed. [src: caulobacter_fur_lipida_loss]

One limit applies. The NB06b *bcerS* query failed in *C. crescentus*, but the report says the other markers confirm the finding. [src: caulobacter_fur_lipida_loss] For how annotation-based searches can miss genes, see [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]].

### Alternative routes in the other species

The report says the published alternative routes to tolerating lipid A loss match what each genome encodes. [src: caulobacter_fur_lipida_loss] See [[concepts/alternative-routes-to-tolerating-lipid-a-or-lps-loss-across-gram-negatives]] for the wider comparison.

- *A. baumannii* has PBP1A and Ld-transpeptidases for the peptidoglycan-remodeling route of Kang 2021. [src: caulobacter_fur_lipida_loss]
- *N. meningitidis* has a large capsule biosynthesis locus, with 9 PaperBLAST hits, for the capsule-substitution route of Steeghs 2001 (PMID 11742971, *N. meningitidis* Δ*lpxA*). The NB06 analysis found 2-3 capsule hits in the other organisms. [src: caulobacter_fur_lipida_loss]
- *A. baumannii* and *N. meningitidis* have late acyltransferases (lpxX/lpxL), with 8 and 3 hits respectively. These serve the acylation-truncation route of Gao 2008 (PMID 18795947, which describes *M. catarrhalis* late-acyltransferase truncation). [src: caulobacter_fur_lipida_loss]
- The lpxX/lpxL family is absent in *C. crescentus*, with 0 hits. [src: caulobacter_fur_lipida_loss]

The report asserts that *Caulobacter* has none of these alternatives, so sphingolipid substitution is its only viable path. [src: caulobacter_fur_lipida_loss]

### Predictions

The report treats these as predictions, not results. Its structural-unavailability model predicts that introducing the *Caulobacter* sphingolipid pathway into *A. baumannii*, which lacks it, would be neutral or modestly protective under colistin selection. The *A. baumannii* PBP1A/Ldt route works independently of sphingolipids. A sphingolipid-engineered strain should therefore have two alternative routes to colistin resistance. The report predicts more colistin-resistant escapers in that strain. [src: caulobacter_fur_lipida_loss]

## PaperBLAST versus NCBI annotation in the comparative screen

The report's first comparative screen (NB06) used PaperBLAST description-text matching. A later NCBI cross-check (NB06b, added after review) showed that this method misses most of Caulobacter's own lipid A genes, with a false-negative rate of about 80%. The headline biological claims rest on absences in comparator species, and NCBI annotation confirmed those absences, so the report treats them as unaffected. [src: caulobacter_fur_lipida_loss] The evidence is direct annotation counts, but NCBI annotation has its own gaps. See also [[entities/paperblast]] and [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]].

### Why NB06b was added

The adversarial review flagged a false-negative rate of about 50% for known Caulobacter essential genes in the original PaperBLAST analysis. NB06b reran the comparative panel against NCBI's protein database through Biopython Entrez. It uses curated genome annotation instead of text matching. [src: caulobacter_fur_lipida_loss]

### PaperBLAST versus NCBI hit counts for Caulobacter crescentus lipid A genes

The method check reports 0 PaperBLAST hits for LpxA, LpxC, LpxD and LpxK, against 11 to 18 from NCBI. The per-gene counts show PaperBLAST returned 1 hit for LpxB, which the report labels an under-count. This includes LpxC, the gene deleted in the study. [src: caulobacter_fur_lipida_loss]

| Gene | PaperBLAST hits | NCBI hits | Report's label |
|---|---|---|---|
| LpxA | 0 | 11 | false negative [src: caulobacter_fur_lipida_loss] |
| LpxC | 0 | 15 | false negative [src: caulobacter_fur_lipida_loss] |
| LpxD | 0 | 15 | false negative [src: caulobacter_fur_lipida_loss] |
| LpxB | 1 | 18 | under-count [src: caulobacter_fur_lipida_loss] |
| LpxK | 0 | 18 | false negative [src: caulobacter_fur_lipida_loss] |

### Biological claims that NCBI confirmed

NCBI annotation agreed with PaperBLAST that serine palmitoyltransferase (*spt*), ceramide reductase (*cerR*), the sensor kinase ChvG and the response regulator ChvI are Caulobacter-only in the comparative panel. The report says absence of the sphingolipid pathway in *A. baumannii*, *N. meningitidis* and *M. catarrhalis* is now independently supported by NCBI annotation, PaperBLAST text matching and published literature. It says the same for absence of ChvG-ChvI in those species. NB06b re-confirmed the sphingolipid absence and the alphaproteobacterial restriction of ChvG-ChvI. The report therefore says NB06 should be read as a screen and NB06b as the authoritative comparative measurement for the headline claim. These results feed the report's multi-layer model for Δ*fur* Δ*sspB*-permitted Δ*lpxc* viability. [src: caulobacter_fur_lipida_loss] For the ChvG-ChvI regulon, see [[concepts/chvg-chvi-envelope-stress-regulon-phase-structure]]. For sphingolipid findings, see [[concepts/sphingolipid-and-shared-lpt-transport-in-lipid-a-deficient-bacteria]].

### NCBI annotation has false negatives too

NCBI annotation also produces false negatives in *C. crescentus* for genes annotated under non-canonical names. MsbA has NCBI Cc=0 but is present as CCNA_00307, annotated as phospholipid/LPS ABC transporter. LptA has NCBI Cc=0 but is present in Caulobacter NA1000 without the "lptA" symbol. The report calls these naming-convention false negatives, not true absences. It explains that Caulobacter is genome-annotated mainly with CCNA_* locus tags instead of canonical Gram-negative gene symbols. [src: caulobacter_fur_lipida_loss]

The report says the sphingolipid and ChvI findings are unaffected, because the matching *C. crescentus* genes carry canonical symbols. NCBI Cc counts are 7 for *spt*, 5 for ChvG and 6 for cerR/ChvI. [src: caulobacter_fur_lipida_loss]

### Remaining limits

Annotation-based search misses unannotated paralogs, even though NB06b confirmed the headline claims. The report keeps a residual concern that an unannotated *spt* paralog in a comparator was missed. *M. catarrhalis* is under-annotated in PaperBLAST, with 162 genes in total, so its presence/absence rows are advisory only. [src: caulobacter_fur_lipida_loss]

To close the gap, the report proposes Pfam HMM searches for PF00155 (serine palmitoyltransferase), PF03331 (LpxC) and PF01475 (Fur) using hmmsearch or pyhmmer. [src: caulobacter_fur_lipida_loss] The targets are these RefSeq proteomes:

- GCF_000196795.1, *A. baumannii* ATCC 17978 [src: caulobacter_fur_lipida_loss]
- GCF_000008805.1, *N. meningitidis* MC58 [src: caulobacter_fur_lipida_loss]
- GCF_000092265.1, *M. catarrhalis* BBH18 [src: caulobacter_fur_lipida_loss]

The report estimates 2-4 hours via CTS. [src: caulobacter_fur_lipida_loss]

## Literature background, data sources and authorship

The report's literature background rests on one foundational paper, whose author is also the project's data provider. Its data sources and authorship are listed below. [src: caulobacter_fur_lipida_loss]

### Literature background

Zik et al. 2022 (PMID 35649364) is the foundational paper on lipid A loss in *Caulobacter crescentus*. Its author K.R. Ryan is this project's data provider. [src: caulobacter_fur_lipida_loss]

Zik et al. established that Δlpxc viability in *C. crescentus* requires both Δfur and the anionic sphingolipid CPG. They also reported that Fur-regulated processes, not iron status per se, underlie viability. [src: caulobacter_fur_lipida_loss]

### Data sources and primary citations

The report uses the kescience_paperblast tables gene, genepaper, snippet and curatedgene. They serve the Caulobacter SigU literature scout in NB03 and the cross-species presence/absence search in NB06. [src: caulobacter_fur_lipida_loss] See [[entities/paperblast]] for the resource.

The report cites three primary references for its data and infrastructure:

- Price et al. (2018), "Mutant phenotypes for thousands of bacterial genes of unknown function" (*Nature* 557(7706):503, PMID 29769718), is the primary citation for the KBase Data Lakehouse kescience_fitnessbrowser data source. [src: caulobacter_fur_lipida_loss]
- Price, Deutschbauer and Arkin (2021), "PaperBLAST: Text Mining Papers for Information about Homologs" (*mSystems* 6(1):e00185-19, PMID 33531404), is the primary citation for the kescience_paperblast data source. [src: caulobacter_fur_lipida_loss]
- Arkin et al. (2018), "KBase: The United States Department of Energy Systems Biology Knowledgebase" (*Nature Biotechnology* 36(7):566-569, PMID 29979655), is the primary citation for the KBase infrastructure. [src: caulobacter_fur_lipida_loss]

### Authorship

Adam Arkin (University of California, Berkeley; ORCID 0000-0002-4999-2931) is the lead analyst. Kathleen R. Ryan (University of California, Berkeley) is the data provider and scientific collaborator. Her co-authorship is pending publication discussion. [src: caulobacter_fur_lipida_loss]

## Data files, notebooks and scripts

### Files that carry results

- `data/NB06b_paperblast_vs_ncbi_comparison.csv` documents an ~80% false-negative rate of PaperBLAST text matching for *C. crescentus* lipid A biosynthesis genes. The notebook `06b_ncbi_annotation_presence.ipynb` re-tested the cross-species claims with NCBI annotation and confirmed the biological claims. [src: caulobacter_fur_lipida_loss]
- `data/NB07_scorecard.csv` (12 rows) cross-references the pre-registered thresholds to outcomes. `07_synthesis.ipynb` supplies the 4-panel master figure and the hypothesis scorecard. [src: caulobacter_fur_lipida_loss]
- `data/NB05_pg_gene_set.csv` (53 rows) is the PG-remodeling gene set, locked before DE analysis. [src: caulobacter_fur_lipida_loss]

## Caveats and Open Work

- The OM proteome is single-replicate with no per-protein statistics. The lptC2, Pal-Tol, LptD/LptE and CCNA_01217 protein findings need the replicated proteomics scheduled for summer 2026. [src: caulobacter_fur_lipida_loss]
- Single-replicate data cannot say whether canonical Lpt decline means reduced demand or contradicts the shared-component model. [src: caulobacter_fur_lipida_loss]
- The lptC2 protein increase is partly recovery from a prior decrease. [src: caulobacter_fur_lipida_loss]
- The pre-registered ≥10% fitness threshold sat below the 33.25% background rate, a miscalibration that adversarial review caught. [src: caulobacter_fur_lipida_loss]
- Iron-limitation experiments were absent, so the iron-flux arm of H2 was untestable. [src: caulobacter_fur_lipida_loss]
- The report notes that NCBI annotation has its own false negatives, and the bcerS query failed in *C. crescentus*. [src: caulobacter_fur_lipida_loss]
- The proposed participation of iron-uptake machinery in sphingolipid trafficking is not directly demonstrated. [src: caulobacter_fur_lipida_loss]
- Future work named: SigU-induction RNA-seq [src: caulobacter_fur_lipida_loss] and replicated proteomics. [src: caulobacter_fur_lipida_loss]

## Slots Into

- [[concepts/fur-derepression-and-transcript-buffering-by-regulator-co-deletion]]: Δ*fur* signal correlation with Leaden 2018, with buffering of the respiratory operon. [src: caulobacter_fur_lipida_loss]
- [[concepts/chvg-chvi-envelope-stress-regulon-phase-structure]]: the two-phase structure passes its threshold. [src: caulobacter_fur_lipida_loss]
- [[concepts/peptidoglycan-remodeling-and-tol-pal-engagement-after-outer-membrane-lps-loss]]: remodeling passes strongly, with Pal induction. [src: caulobacter_fur_lipida_loss]
- [[concepts/sphingolipid-and-shared-lpt-transport-in-lipid-a-deficient-bacteria]]: constitutive sphingolipid synthesis with Lpt discordance. [src: caulobacter_fur_lipida_loss]
- [[concepts/transcript-protein-discordance-and-single-replicate-proteomics-limits]]: single-replicate proteome limits. [src: caulobacter_fur_lipida_loss]
- [[concepts/calibration-of-fitness-phenotype-thresholds-against-genome-background]]: threshold below the 33.25% background. [src: caulobacter_fur_lipida_loss]
- [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]]: PaperBLAST ~80% false-negative rate. [src: caulobacter_fur_lipida_loss]
