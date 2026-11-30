---
type: "Concept"
description: "How loss of the iron regulator Fur reshapes transcription in Caulobacter, which Fur-released genes are blunted by co-deleting sspB, and whether those sets matter mechanistically; stops at the transcript and fitness evidence for this one strain background."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md"]
---
# Fur derepression and transcript buffering by regulator co-deletion

In *Caulobacter crescentus*, loss of Fur derepresses iron-uptake and transporter genes, and co-deleting sspB blunts a separate respiratory transcript program. The Fur effect is supported at transcript and fitness level. The sspB buffering is real at transcript level, but its mechanistic importance is only a hypothesis. [src: caulobacter_fur_lipida_loss] All evidence comes from one report and one strain background. See [[summaries/caulobacter_fur_lipida_loss__REPORT]] and [[entities/caulobacter-crescentus]].

## Literature Context

Prior work establishes Fur as both a repressor and an activator in *Caulobacter crescentus*. A ChIP/microarray-era study found that a fur deletion mutant grew slowly and was hypersensitive to H2O2 and organic peroxide. It reported that iron-uptake genes are repressed by iron-Fur, while genes encoding iron-using proteins are activated by Fur under iron sufficiency [PMID 19520766](https://pubmed.ncbi.nlm.nih.gov/19520766/). Bacterioferritin (bfr) is positively regulated by Fur, with 2.5-fold induction in iron sufficiency, as measured with lacZ fusions [PMID 27484774](https://pubmed.ncbi.nlm.nih.gov/27484774/). A microarray study found 42 genes strongly upregulated both by fur mutation and by iron limitation. These included four TonB-dependent receptor gene clusters and feoAB. It also found 27 genes downregulated under both conditions, including energy-metabolism genes and the oxygen-signaling genes fixK, fixT and ftrB, mostly through indirect positive regulation by Fur [PMID 23941329](https://pubmed.ncbi.nlm.nih.gov/23941329/). RNA-seq of iron limitation and a fur mutant later expanded this regulon, with 256 upregulated and 236 downregulated genes under dipyridyl treatment [PMID 30210482](https://pubmed.ncbi.nlm.nih.gov/30210482/). The IscR regulon partially overlaps the Fur regulon, and IscR represses the respiration regulator FixK [PMID 39411446](https://pubmed.ncbi.nlm.nih.gov/39411446/).

Functional work on the Fur-regulated transporters is also relevant. HutA (CCNA_02277 in that study) is a TonB-dependent transporter for heme and hemoglobin and for ferric hydroxamate siderophores [PMID 28031282](https://pubmed.ncbi.nlm.nih.gov/28031282/). The Fur-regulated hiuABC operon supports use of ferrioxamines and ferrichrome [PMID 41636477](https://pubmed.ncbi.nlm.nih.gov/41636477/). CciT is one of four Fur-regulated TBDTs, and its function requires cciO during EDTA chelation stress [PMID 40084995](https://pubmed.ncbi.nlm.nih.gov/40084995/).

The report's Fur arm is consistent with this literature. Its Fur-only signature, built from Leaden et al. [PMID 30210482](https://pubmed.ncbi.nlm.nih.gov/30210482/), showed derepression of TBDT and iron-uptake genes, with HutA at +10.5 against Leaden's +2.2. The earlier ChIP/microarray work likewise names HutA, the FrpB-like cluster and bacterioferritin as Fur targets [PMID 19520766](https://pubmed.ncbi.nlm.nih.gov/19520766/). The report's weak concordance with Leaden's data (ρ = 0.315, 71% sign concordance) is a single-strain comparison. It should not be read as a replication of the iron-limitation response. Those studies used iron-limited or chelator conditions [PMID 23941329](https://pubmed.ncbi.nlm.nih.gov/23941329/), [PMID 30210482](https://pubmed.ncbi.nlm.nih.gov/30210482/). The report used a single PYE rich-medium condition and describes its signal as constitutive Δfur derepression, not an iron-limitation response. Comparisons to the iron-stimulon studies are therefore limited to the shared Fur-regulated genes.

The ΔsspB buffering extends the literature and is novel. The buffered set centers on the cbb3/cyd/fix-NOPQ respiratory operon, and 53 of 93 Leaden Δfur DEGs sit near logFC ~0. The earlier work does link Fur to fixK, fixT and ftrB, and shows that Fur-dependent activation of respiration-related genes is mostly indirect [PMID 23941329](https://pubmed.ncbi.nlm.nih.gov/23941329/). That makes a respiratory program plausible as a Fur-linked target. None of the candidate papers tests sspB co-deletion, though, so this buffering has no external support. The report's own fitness data also fail to distinguish the set from genome background (34.6% against 33.25%, p=0.515), so its mechanistic role stays a hypothesis. The proposed link between iron-uptake TBDTs and sphingolipid trafficking is not addressed by the candidate papers, which assign these transporters iron, heme and siderophore roles [PMID 28031282](https://pubmed.ncbi.nlm.nih.gov/28031282/), [PMID 41636477](https://pubmed.ncbi.nlm.nih.gov/41636477/).

## Fur derepression

The report re-analyzed supplementary Table 2 of Leaden et al. 2018 (PMID, PubMed identifier, 30210482), a published Δfur RNA-seq study, to get a Fur-only differentially expressed gene (DEG) signature. The 4584-vs-4580 contrast (Δfur ΔsspB ΔrsaA vs ΔrsaA) correlates with that signal at Spearman ρ = 0.315, p = 2.08e-03 over 93 Leaden Δfur DEGs, with 71% sign concordance. The report reads this as confirming Fur derepression as a major component of its signal. It rates the claim that Δfur derepresses TonB-dependent transporter (TBDT) and iron-uptake systems as supported. [src: caulobacter_fur_lipida_loss]

The scatter shows an amplified cohort exceeding Leaden's logFC. HutA, an iron-derepressed TBDT, is the extreme point at +10.5 versus Leaden's +2.2. Da Silva Neto et al. 2009 (PMID 19520766), an earlier Fur ChIP/microarray study, cross-validates HutA, the FrpB-like cluster and bacterioferritin as canonical Fur targets. ChvT, HutA and the FrpB cluster encode outer-membrane transport machinery whose normal job is iron acquisition. [src: caulobacter_fur_lipida_loss]

The transcriptome used a single PYE rich-medium condition. The Fur signal is therefore constitutive Δfur derepression, not a real iron-limitation response. [src: caulobacter_fur_lipida_loss]

### Fitness evidence for the Fur-released set

The Path A concordant_strong subset (32 genes) is marginally enriched for envelope-stress phenotype-bearing genes: 17/32 = 53% against a 33.25% background, fold 1.60×, hypergeometric p=0.016. ChvT (CCNA_03108) has |t| = 43.7 under envelope stress. Other Fur-derepressed TBDTs (CCNA_02910, 00210, 02048, 00028) have |t| 9-28. [src: caulobacter_fur_lipida_loss] For how such thresholds are set, see [[concepts/calibration-of-fitness-phenotype-thresholds-against-genome-background]].

## Transcript buffering by sspB co-deletion

Co-deleting sspB buffers a transcript-level program that Δfur alone would otherwise repress. Of the 93 Leaden Δfur DEGs, 53 are blunted. They sit at logFC ~0 in 4584-vs-4580 despite -5 to -9 in Leaden. The buffered cohort spans Leaden's full range. [src: caulobacter_fur_lipida_loss]

The buffered set is dominated by the cbb3 / cyd / fix-NOPQ micro-aerobic respiratory operon: CCNA_01466-01476, ccoNOPQ, cydCDA and fixG/H/I. The report calls this a new observation, possible only by comparing Δfur ΔsspB with Leaden's Δfur-alone data. [src: caulobacter_fur_lipida_loss]

## Does buffering matter mechanistically?

Probably not demonstrably. The Path B (SspB-buffered) phenotype-bearing rate is 34.6%, indistinguishable from the 33.25% genome background (p=0.515). In the summary table, 9/26 = 35% pass the ≥10% threshold but are not enriched (fold 1.04×, p=0.515), so the report demoted the arm to a hypothesis. The recalibrated verdict marks Path B as not supported (1.04×, p=0.515). The fitness data do not selectively support cbb3/fix genes as more critical than random genes under envelope stress. [src: caulobacter_fur_lipida_loss]

The buffering is real at transcript level, but the fitness data give no independent support that this set is critical for Δlpxc rescue. The report demoted "respiratory ATP (adenosine triphosphate) required" from an established finding to a working hypothesis. It remains plausible but unestablished. The report reads the dual-release switch as Δfur arm supported, ΔsspB respiratory-protection arm a plausible hypothesis. It says the combined evidence supports a multi-layer model of Δfur ΔsspB-permitted Δlpxc viability. [src: caulobacter_fur_lipida_loss] This shows the discipline described in [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

Zik et al. established that Δlpxc viability requires both Δfur and the anionic sphingolipid CPG, and that Fur-regulated processes, not iron status per se, underlie it. The report proposes that iron-uptake machinery in the rescued state may take part in CPG trafficking via shared Lpt apparatus. It does not demonstrate this. [src: caulobacter_fur_lipida_loss]

### Predictions of the dual-release switch

The model predicts that Δlpxc should not be viable on a Δfur-alone background (sspB intact), because the cbb3/fix respiratory chain would shut down. It also predicts that Δlpxc should not be viable on a ΔsspB-alone background (fur intact), because Fur would repress transport machinery needed for sphingolipid trafficking. The report says both predictions are testable in the existing Ryan-lab strain background. [src: caulobacter_fur_lipida_loss]

## Tensions

- The Fur-derepression arm is supported by concordance and by marginal Path A enrichment. [src: caulobacter_fur_lipida_loss] The sspB-buffering arm is real in transcripts but not distinguished from background in fitness. [src: caulobacter_fur_lipida_loss]

## Open Directions

- Test the two genetic predictions above, Δlpxc on Δfur alone and on ΔsspB alone. This would test the dual-release switch directly.
- Measure Fur and sspB effects under real iron limitation. This would separate constitutive derepression from an iron-limitation response, which the single PYE condition cannot do.
- Test the cbb3/fix operon with targeted perturbation of respiration in the rescued strain. Genome-wide fitness could not discriminate this set from background.
- Test whether TBDT and iron-uptake machinery take part in CPG trafficking via Lpt. This is proposed but undemonstrated.
