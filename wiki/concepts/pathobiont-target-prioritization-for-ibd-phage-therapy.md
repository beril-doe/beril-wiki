---
type: "Concept"
description: "How candidate Crohn's-disease-associated species are scored and gated (ecotype-specific meta-analysis, engraftment, protective-analog exclusion, biosynthetic gene clusters) into actionable targets, with the strength of evidence per target; stops at phage availability."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pitfalls.md"]
---
# Pathobiont target prioritization for IBD phage therapy

This page covers how candidate Crohn's disease (CD)-associated species are scored and gated into actionable targets for inflammatory bowel disease (IBD) phage therapy, and how strong the evidence is for each target. It stops at phage availability. The main result is that scoring produces six actionable Tier-A species. [src: ibd_phage_targeting] A later rigor repair cut the per-ecotype Tier-A list sharply, to 3 E3 candidates. [src: discoveries] Cross-cohort replication is weak, so the Tier-A list, particularly E3, is best read as hypotheses for validation. [src: ibd_phage_targeting] See also [[summaries/ibd_phage_targeting__REPORT]].

## Literature Context

The candidate papers frame phage therapy for IBD as an early-stage approach that depends on good target selection. A review of microbiome-phage interactions in IBD describes using phages to suppress IBD-associated pathobionts as a means of precision gut microbiome editing, and says that phage therapy is still at an early developmental stage [PMID 36191844](https://pubmed.ncbi.nlm.nih.gov/36191844/). The same review says that combinations of phages aimed at disease-contributing pathobiont strain clades may treat IBD with minimal adverse impact on the surrounding bacteria. It names three needs: better strain-level bacterial target identification, solutions to phage delivery, and ways to handle off-target effects and bacterial resistance [PMID 36191844](https://pubmed.ncbi.nlm.nih.gov/36191844/). A more recent review lists precision phage therapy among the interventions for the virome and mycobiome. It also notes that incomplete reference databases and sequencing bias limit work in this area [PMID 41928387](https://pubmed.ncbi.nlm.nih.gov/41928387/). It describes bacterial dysbiosis in IBD as including depletion of short-chain fatty acid producers and enrichment of pathobionts [PMID 41928387](https://pubmed.ncbi.nlm.nih.gov/41928387/).

The most direct precedent is a study of Klebsiella pneumoniae (Kp). In four geographically distinct IBD cohorts (n = 537), it linked a clade of Kp strains to disease exacerbation and severity. Transferring clinical IBD-associated Kp strains into colitis-prone, germ-free and colonized mice enhanced intestinal inflammation. A lytic five-phage combination then suppressed Kp in colitis-prone mice and attenuated inflammation and disease severity. Phage resilience, safety and viability in the lower gut were assessed only as proof of concept, in an artificial human gut and in healthy volunteers [PMID 35931020](https://pubmed.ncbi.nlm.nih.gov/35931020/). This work targeted a strain clade, which was defined by cohort association and then tested in mouse models.

The corpus is consistent with this literature in its emphasis on strain-level and mechanistic evidence before targeting. NB05 combines engraftment, strain-adaptation and biosynthetic gene cluster evidence with cohort association, and it excludes protective analogs. The reviews call for better strain-level target identification [PMID 36191844](https://pubmed.ncbi.nlm.nih.gov/36191844/), and the corpus supplies one concrete scoring scheme that yields 6 actionable targets among 71 candidates. The within-ecotype repair then passed 0 of 18 E1 candidates and 3 of 15 E3 candidates, and E3 rests on one study. This extends the literature by showing how ecotype markers can pass as disease drivers in species-level screens. The candidate papers do not address that problem, so the finding is novel relative to them.

The candidates do not test any of the corpus's actionable species. None of them covers Hungatella hathewayi, Mediterraneibacter gnavus or the other five targets, and the Kp study's cohort and mouse evidence cannot be carried over to them. The corpus's point that the top scorers have the weakest phage availability, and that its Tier-A lists are hypotheses for experimental validation, is therefore not contradicted or supported by these papers. The Kp study shows what validation could look like: phage selection for sensitive and resistant strains, then mouse testing [PMID 35931020](https://pubmed.ncbi.nlm.nih.gov/35931020/).

## Scoring and the six actionable targets

NB05 scored candidates and named six actionable Tier-A species: H. hathewayi, M. gnavus, E. coli, E. lenta, F. plautii and E. bolteae. Their scores were 4.0, 3.8, 3.6, 3.3, 3.3 and 2.8. Hungatella hathewayi ranked first, with all 5 A3 signals passing and 6 biosynthetic gene clusters (BGCs), 4 with CD-enriched CB-ORFs. A3 scores across candidates ranged from 0 (13 candidates) to 5 (1 candidate). M. gnavus had 39 BGCs and 26 CD-enriched CB-ORFs, the largest count, and is the top candidate across all three NB05 input categories. E. coli had 93 BGCs with MIBiG matches to Colibactin, Yersiniabactin and Enterobactin. Streptococcus parasanguinis had 51 BGCs, 11 of them CD-enriched. [src: ibd_phage_targeting]

Eggerthella lenta ranked 4 with total 3.3, E1 and engraftment membership, supported by engraftment, 4/5 A3 signals and a Kumbhari IBD-adapted-strain gene signal. For Enterocloster bolteae (2.8, engraftment), NB05 found no BGC catalog hit and flags this as a potential blind spot. [src: ibd_phage_targeting]

All six actionable species loaded CD-positive on HMP2 CC1. Loadings: M. gnavus +0.195, E. coli +0.173, F. plautii +0.153, H. hathewayi +0.144, E. lenta +0.109, E. bolteae +0.103. [src: ibd_phage_targeting]

## Gates: meta-analysis, engraftment, protective-analog exclusion

The report supports H2b (ecotype-specific targeting): under randomized ecotype labels the Jaccard of top-30 E1 versus top-30 E3 had null mean 0.785 ± 0.054, versus observed Jaccard = 0.104 and empirical p = 0.000 over 200 permutations. [src: ibd_phage_targeting]

In NB04c, a 14-species curated battery across four sub-studies (242 CD / 369 nonIBD pooled) recovered the canonical CD signature of pathobionts up and protective commensals down. In its within-substudy CD-versus-nonIBD meta-analysis, E. coli had pooled CLR-Δ +1.43 (FDR 2e-4, sign concordance 3/4) and H. hathewayi +0.92 (FDR 5e-4, 3/4). Roseburia intestinalis (−1.14, FDR 2e-3) and Roseburia hominis (−1.77, FDR 4e-7) were depleted, both with 4/4 concordance. The report states that 5 of 6 engraftment pathobionts pass the confound-free CD↑ test. Under the non-ecotype-stratified within-IBD-substudy contrast, passing species (FDR < 0.10, ≥ 66 % sign concordance) included M. gnavus (+5.13) and E. bolteae (+1.09). [src: ibd_phage_targeting]

NB04e's E1 Tier-A had 51 candidates, all 100 % sign-concordant, with FDR < 0.10 and pooled CLR-Δ > 0.5. Examples are S. thermophilus (+2.69, FDR 4e-6), E. asparagiformis (+2.41, FDR 2e-9) and G. pamelaeae (+2.18, FDR 2e-5). Top candidates also included S. salivarius (+3.26) and S. parasanguinis (+2.44). NB05 was authorized to proceed on this E1 list. [src: ibd_phage_targeting] Species-level signal can mislead:

- S. thermophilus occurs in anti-inflammatory probiotics, so NB05 uses strain-level literature and engraftment evidence to disambiguate it. [src: ibd_phage_targeting]
- G. pamelaeae's E1 enrichment is hard to read as pathobiont activity, so it was flagged for protective-analog exclusion. [src: ibd_phage_targeting]
- In NB05, three candidates failed: Anaerostipes hadrus (−0.32 confound-free effect), Clostridium scindens (curated protective list) and Roseburia faecis (−2.74 effect). [src: ibd_phage_targeting]

The top E1 candidates S. salivarius, S. thermophilus and S. parasanguinis are oral streptococci, consistent with an oral-gut axis framework. The E3 Tier-A had 40 candidates from single-study HallAB_2017 (22 CD / 31 nonIBD). This analysis was provisional, with H. symbiosa (+4.64), M. gnavus (+4.46), R. faecis (+4.14) and C. spiroforme (+4.11) among the top candidates. F. plautii replicated at +2.26 (FDR 0.02). The convergence table calls F. plautii bile-acid 7α-dehydroxylation confirmed at metabolite level, pairing CD-up F420-BA pathways with CD-up tauro-α/β-muricholate and taurine. HMP2 placed only 10 of 130 subjects in E3 versus 106 in E1, so it cannot give a second E3 substudy. [src: ibd_phage_targeting]

## Rigor repair: what survives

A later rigor repair applied three evidence filters and **replaced** the earlier Tier-A counts. Per-ecotype Tier-A fell from 33 candidates across E1 and E3 to 3 candidates, E3 only. [src: discoveries] The requirement of both within-ecotype differential abundance (possibly leakage-contaminated) and an independent CD-vs-control contrast is what shrank NB04c Tier-A from 33 to 3. [src: pitfalls] In E1, 0 of 18 candidates passed all three filters. All 14 that passed filters (1) and (2) had negative effects under the confound-free contrast, so the report calls them ecotype-markers, not CD drivers. [src: discoveries] An independent within-IBD-substudy analysis likewise found most NB04 Tier-A E1 candidates had negative within-study effects, read as ecotype markers rather than CD drivers. [src: pitfalls] E1 needs a reformulated analytical approach before NB05. [src: discoveries] This also bears on [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons]].

In E3, 3 of 15 candidates passed and are the trustworthy Tier-A [src: discoveries]:

| Species | Within-substudy | LinDA E3 |
|---|---|---|
| Mediterraneibacter gnavus | +5.13 | +1.64 [src: discoveries] |
| Flavonifractor plautii | +1.89 | +2.91 [src: discoveries] |
| Blautia wexlerae | +0.91 | +2.00 [src: discoveries] |

The repair applies to the next three Pillar 2 deliverables, including Tier-A scoring and UC Davis cocktail drafts. [src: discoveries] Pillar 2 cross-cohort replication is weak, so Tier-A candidates, especially E3, are hypotheses for experimental validation. UC Davis cocktail drafts inherit this limit. [src: ibd_phage_targeting]

## Per-target annotation axes

Beyond the headline score, pathobiont targeting needs three annotation axes. One is iron/AIEC-mediated versus other CD specialization, which informs whether to target a species broadly or its adherent-invasive Escherichia coli (AIEC) subset. Another is species-abundance versus strain-content mediation. Kumbhari showed zero strain-adaptation gene signal. The report reads this as species-abundance mediation, with predictable activity depletion and no within-species strain-content escape route. [src: discoveries] The other five actionable species are absent from Kumbhari, which focused on commensal strain heterogeneity. See [[entities/kumbhari-strain-adaptation-gene-inference-dataset]]. The report also proposed a per-target ecological-cost annotation, because depleting pathobionts might remove anti-inflammatory commensals. It warns that depleting the pathobiont cluster may reduce a butyrate producer, motivating its ecological-durability criterion. [src: ibd_phage_targeting] Compare [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]].

## Per-target profiles

- H. hathewayi: score 4.0, no iron specialization, not in the bile-acid network, and a Tier-1 broad phage target with low bile-acid cost. [src: ibd_phage_targeting] In the NB17 matrix it has a phage GAP, 83 % UC Davis prevalence and top priority for INPHARED/IMG-VR queries. [src: ibd_phage_targeting] F. plautii is also Pillar-4 GAP. [src: ibd_phage_targeting] Its HMP2 ANCA association is weak (partial r=+0.23, FDR=0.59). [src: ibd_phage_targeting]
- E. coli (AIEC): score 3.6 with dominant Yersiniabactin/Enterobactin/Colibactin iron specialization. It is Tier-1 but needs strain-resolved targeting of the pks/Yersiniabactin/Enterobactin-positive subset. [src: ibd_phage_targeting] It is the most advanced target, with the EcoActive cocktail (7 lytic phages, clinical trials) and FimH-targeting HER259. [src: ibd_phage_targeting] A 5-phage cocktail reaches 95 % strain coverage, with 65/94 in the AIEC-relevant phylogroup. [src: ibd_phage_targeting] See [[entities/escherichia-coli]] and [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].
- E. lenta: score 3.3, partial 7α-dehydroxylator and drug-metabolism-mediated (Cgr2). It is a Tier-2 phage target with moderate bile-acid cost and lytic PMBT5 phage. [src: ibd_phage_targeting] See [[entities/eggerthella-lenta]].

## Serology and single-cohort limits

HMP2 serology works as a CD-versus-UC stratifier but not as a per-target abundance predictor. The H3e hypothesis is PARTIAL but NOT SUPPORTED at the strict threshold, because no assay-by-species pair clears |r|>0.40 with FDR<0.10. NB11 is single-cohort with no internal replication path. The report nonetheless concludes the central question has a project-internal answer robust across its evidence streams. [src: ibd_phage_targeting] See [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

## Open Directions

- Run a multi-cohort meta-analysis of E3 candidates (M. gnavus, F. plautii, B. wexlerae) to replace single-study support.
- Reformulate E1 differential abundance so ecotype-markers separate from CD drivers.
- Test strain-resolved AIEC targeting against the pks/iron-positive subset.
- Annotate each candidate with cross-cohort support and ecological cost before cocktail drafting.
- Check E. bolteae for biosynthetic clusters missed by the catalog, to test the blind spot.
