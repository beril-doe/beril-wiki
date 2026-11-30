---
type: "Concept"
description: "Covers whether pre-registered clade by function-class tests (Mycobacteriaceae mycolic acid, Cyanobacteria photosystem II, Bacteroidota polysaccharide utilization loci) give Innovator-Isolated or Innovator-Exchange signals, how verdicts change with taxonomic rank, and within-clade heterogeneity."
sources: ["summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Clade-level innovation signals and their rank dependence

This page asks whether pre-registered clade-by-function tests (Mycobacteriaceae mycolic acid, Cyanobacteria photosystem II (PSII), Bacteroidota polysaccharide utilization loci (PUL)) give Innovator-Isolated or Innovator-Exchange signals, and how the verdict changes with taxonomic rank. In the gene_function_ecological_agora atlas, two of four pre-registered hypotheses were confirmed, and the verdicts depend on rank. Evidence comes from one atlas project, and the digest restates it. [src: gene_function_ecological_agora, discoveries]

## Literature Context

The candidate papers do not test clade-by-function innovation signals directly, so they give only indirect context. Several of them describe gene families in which duplication and horizontal gene transfer (HGT) are both inferred. In the cutinase family, orthologues occur in only three Actinobacteria genera and in oomycetes and fungi. The authors infer transfer between distantly related plant-degrading microbes, plus recent duplication within Phytophthora, where tandem copies number three and ten in two species [PMID 18024004](https://pubmed.ncbi.nlm.nih.gov/18024004/). In the oligopeptide transporter family, HGT is described as frequent among prokaryotes, rare among eukaryotes and largely absent between prokaryotes and eukaryotes [PMID 21347612](https://pubmed.ncbi.nlm.nih.gov/21347612/). Plant subtilases are inferred to descend from a single bacterial HGT event followed by duplication [PMID 31462749](https://pubmed.ncbi.nlm.nih.gov/31462749/). Rickettsia effectors show duplication and recombination, together with lateral transfer on plasmids and conjugative transposons [PMID 38564675](https://pubmed.ncbi.nlm.nih.gov/38564675/). These are selected examples, and they do not show that the two processes usually go together across the field.

Two further papers bear on Cyanobacteria and on how much HGT contributes. Studies of MutS-family evolution in plants report cyanobacterial-like MutS1 and MutS2 genes gained by plastid endosymbiotic gene transfer, with MutS2 later duplicated in Viridiplantae [PMID 39071318](https://pubmed.ncbi.nlm.nih.gov/39071318/), [PMID 39692564](https://pubmed.ncbi.nlm.nih.gov/39692564/). This shows cyanobacterial genes acting as donors at deep evolutionary scales. It does not address photosystem II. In Dietzia, the pan-genome is open, and gene duplication and loss contributed to it while HGT was limited. Metabolic capacity was gained mainly through more ancient duplications [PMID 32715552](https://pubmed.ncbi.nlm.nih.gov/32715552/). That is a single-genus result. Nitrogenase is described as having a history of duplication, recruitment, fusion and HGT, and the authors note that sequence divergence, paralogy and HGT confound its phylogeny [PMID 14694078](https://pubmed.ncbi.nlm.nih.gov/14694078/).

The corpus's Cyanobacteria PSII result is consistent with this background in a qualified way. The class-rank Innovator-Exchange signal, with producer d=+1.50 and consumer d=+0.70 across n=21 PSII KOs, and the 7× lower ancient acquisition than atlas-wide PSII, fit a picture of cyanobacterial lineages as donors. The candidate papers support the donor role only for MutS genes and only indirectly [PMID 39071318](https://pubmed.ncbi.nlm.nih.gov/39071318/). The corpus's mycolic-acid finding is Innovator-Isolated, with 79.9% recent and 0% ancient acquisition, which means expansion contained within the clade. It resembles the Dietzia observation that duplication rather than HGT shapes a genus's gene repertoire [PMID 32715552](https://pubmed.ncbi.nlm.nih.gov/32715552/). That comparison is loose, since the Dietzia study covers 26 strains of one genus and no mycolic-acid pathway.

The corpus's central claims are largely not addressed by these papers. These claims include rank dependence of verdicts, the PSII class-rank-only signal, the falsified Bacteroidota PUL hypothesis, and the use of leaf consistency to expose sub-clade heterogeneity. They are novel relative to this candidate set. Nothing retrieved concerns Mycobacteriaceae, Bacteroidota PUL or Cohen's d on Sankoff-derived scores. The vibrio diversity abstract describes genomic events in speciation but gives no comparable test [PMID 15353563](https://pubmed.ncbi.nlm.nih.gov/15353563/). The corpus's own limits remain: the n=21 PSII sample, and the order-rank mycolic d=0.288, which is marginal.

## Mycobacteriaceae mycolic acid: supported, but heterogeneous

The mycolic-acid Innovator-Isolated hypothesis was supported at family and order ranks, and it was the project's first empirically supported pre-registered weak-prior hypothesis. [src: gene_function_ecological_agora] The digest gives the family-rank producer-side Cohen's d as 0.31. [src: discoveries] At family rank, [[entities/mycobacteriaceae]] had 582 mycolic KOs (KEGG orthologs), producer d +0.309 (p 2×10⁻⁶) and consumer d −0.193 (p <10⁻¹⁵). The test passes at family rank with d=0.309 through the producer_high, consumer_low and Bonferroni-significant criteria, and it is weaker but directionally consistent at order rank. The D2-residualized producer d stayed +0.31. The order-rank consumer d (Mycobacteriales) was −0.29 raw and −0.28 residualized. [src: gene_function_ecological_agora]

Effect-size margins are thin. Family-rank producer d (0.309) just exceeds the 0.3 threshold. Order rank (0.288) falls just below it, but its direction and Mann–Whitney p-values still pass. The report concludes that the atlas recovers a biologically expected signal. [src: gene_function_ecological_agora]

Leaf consistency (LC, per-clade species prevalence of the KOs; see [[entities/leaf-consistency]]) shows the family-level result is a mixture. Mycolic KOs had median LC=0.15, below the atlas reference 0.20, so gains land in clades where only about 15% of family members carry the panel. [src: discoveries, gene_function_ecological_agora] The report reads the family d=0.31 as a population-mixture average, driven by mycolic-positive species and not the whole family. Deep-rank aggregation had hidden this. [src: gene_function_ecological_agora] The discoveries digest states this as a general rule: low LC under a supported clade finding signals a mixture of positive sub-clades and negative members. [src: discoveries]

Restricting to the mycolic-positive sub-clade (LC ≥ 0.5; 10 of 13 genera) gave producer d +0.394 and consumer d +0.006. [src: gene_function_ecological_agora, discoveries] The review response calls this modest amplification. The consumer signal vanishes at genus rank (d=+0.006 versus −0.193 at family rank). The report attributes it to family-rank aggregation, so the consumer-side Innovator-Isolated component is weaker than first framed. [src: gene_function_ecological_agora]

Two caveats concern the panel. The 11-KO mycolic panel is calibrated to long-chain Mycobacterium-style mycolate biosynthesis. Only the M. tuberculosis complex carries all panel KOs at high prevalence, unlike many environmental Mycobacterium species. The report also predicts that restricting to curated mycolic-acid-specific KEGG-KOs (n=11) would amplify the signal but leave a very small sample, whereas the current 715-KO pool balances signal and sample size. [src: gene_function_ecological_agora]

## Cyanobacteria PSII: the verdict flips with rank

The PSII verdict depends strongly on rank. It is STABLE at genus, family and order ranks, INNOVATOR-EXCHANGE at class rank, and INNOVATOR-ISOLATED at phylum rank. [src: gene_function_ecological_agora]

| Rank | PSII KOs present | Producer d | Consumer d | Verdict |
|---|---|---|---|---|
| genus | 2,350 | +0.08 | −0.53 | STABLE [src: gene_function_ecological_agora] |
| order (19 Cyanobacteria orders) | 301 (n_KOs) | +0.19 | −1.42 | STABLE; producer MW p=0.99, consumer MW p=1.00 [src: gene_function_ecological_agora] |
| class | 21 | +1.50 | +0.70 | INNOVATOR-EXCHANGE [src: gene_function_ecological_agora] |

At Cyanobacteriia class rank, both pre-registered criteria passed at α/4 = 0.0125. Producer was above the atlas non-housekeeping median (d=1.50), and consumer was above the median (d=0.70), meaning PSII KOs are less phylogenetically clumped than typical non-housekeeping genes at class rank. The phylum producer d=1.60 is consistent with the class value. The report reads the class verdict as a class-level lineage signature. It says PSII is a class-wide property, not a genus-wide one. It treats the genus-rank null as expected because PSII is class-defining, and reads the finer-rank d ≈ 0.08–0.20 as expected near-uniformity. It also states that pooling 137 Cyanobacteria genera at genus rank dilutes the signal, because most individual genera lack the full PSII paralog repertoire. Median LC is 0.88 against the atlas reference 0.20 (4.4× higher), on a near-uniform population. [src: gene_function_ecological_agora]

Small N is a concern at class rank (n=21). The report argues that d=1.50, with a bootstrap-CI-positive lower bound and α=2×10⁻⁵, is a real effect and not chance inflation. The Cyanobacteriia hypothesis is supported at class rank. The NB16 notebook supports the donor-undistinguished Cyanobacteria × PSII joint Broker-OR-Open Innovator-Exchange hypothesis at class rank (producer d=1.50, consumer d=0.70, p<10⁻³), with 7× lower ancient acquisition than atlas-wide PSII. [src: gene_function_ecological_agora]

### Acquisition depth: a donor-origin signature

Cyanobacteria PSII gains (n=1,026) had acquisition-depth percentages of recent 32.26, older_recent 36.26, mid 12.96, older 16.47 and ancient 2.05. The report interprets the near-zero ancient share as a donor-origin signature: PSII originated in or near the Cyanobacteria lineage, so the clade does not receive ancient cross-phylum PSII transfers. [src: gene_function_ecological_agora]

## Bacteroidota PUL: not supported

The [[entities/bacteroidota]] PUL CAZyme (carbohydrate-active enzyme) hypothesis fails at all 4 deep ranks under the pre-registered absolute-zero criterion. Producer z falls in [−0.07, −0.10] with 95% CIs entirely below zero. It was falsified at the UniRef50 absolute-zero criterion in NB07. The report reframed it at v2.5, and a KO retest was deferred. [src: gene_function_ecological_agora]

A relative diagnostic found CAZymes discriminate from housekeeping genes, but only at Cohen's d ≈ 0.07–0.09, below biologically meaningful sizes. The report acknowledges that this reframed an absolute-zero falsification as relative discrimination. PUL LC=0.41 is described as a phylum tendency. Separately, a 2025 study found vertical inheritance dominates alginate-utilization-locus evolution in Flagellimonas, complicating a simple PUL=HGT (horizontal gene transfer) framing. [src: gene_function_ecological_agora]

## Scale dependence and phylogenetic confounding elsewhere

A second project, plant_microbiome_ecotypes, documents scale-dependent mobilome signals by discussing genus versus genome levels. It also reports that odds ratios attenuate from Fisher OR to phylogenetically controlled OR (for example COG3569: 8.92→6.01). That indicates partial phylogenetic confounding, since plant-associated species cluster taxonomically, although the report states a substantial ecological signal persists after correction. [src: plant_microbiome_ecotypes]

## Convergent grounding

For the mycolic, PSII and Bacteroidota PUL atlas findings, three substrates converged: Sankoff-derived Cohen's d, clade-by-biome Fisher's enrichment (p<10⁻¹¹), and BacDive phenotypes where coverage existed. The digest argues that agreement across all three makes a verdict robust against single-substrate failure. [src: discoveries] Separately, NB26c measured 0% MGE-machinery (mobile genetic element machinery) for Bacteroidota PUL and for PSII, and 0.57% for mycolic acid. For PSII, gene-neighborhood association was 10.91%, approximately equal to the 10.6% baseline. [src: gene_function_ecological_agora]

## Open Directions

- Recompute PSII and PUL tests on sub-clades chosen by leaf consistency. This would test whether the rank-dependence is the same mixture effect seen in mycolic acid.
- Rerun the deferred KO-level Bacteroidota PUL retest under the pre-registered absolute criterion, to settle the UniRef50 falsification and the later relative reframing.
- Test PSII at ranks between class and genus with more taxa per rank, to see whether the n=21 class result holds under resampling.
- Build a mycolic panel that fits environmental Mycobacterium species, to check whether the panel's calibration to the M. tuberculosis complex shapes the sub-clade signal.
- Run the strict n=11 mycolic panel alongside the 715-KO pool, to measure the actual signal and sample-size trade-off the report only predicts.
