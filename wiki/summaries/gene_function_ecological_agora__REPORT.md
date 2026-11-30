---
type: "Summary"
description: "Summary of the project Gene Function Ecological Agora."
doc_type: "short"
full_text: "sources/gene_function_ecological_agora__REPORT.md"
---
# Gene Function Ecological Agora

This page summarises the report Gene Function Ecological Agora. The report closes Phases 1A, 1B, 2, 3 and 4. The atlas covers 18,989 P1B-qualified species representatives and holds 13.7M (rank × clade × KO) producer/participation scores. Two of four pre-registered hypotheses are confirmed: Mycobacteriaceae × mycolic-acid Innovator-Isolated, and Cyanobacteria × photosystem II (PSII) Innovator-Exchange at class rank. Bacteroidota PUL has a final verdict of qualified pass: its deep-rank absolute-zero criterion was falsified, but the Sankoff diagnostic recovered the signal. The Alm 2006 r ≈ 0.74 reproduction is not reproduced. A multiple-testing pass finds 14 of 16 formal tests survive family-wise Bonferroni correction. [src: gene_function_ecological_agora]

## Key Findings

### Three hypotheses supported (one qualified), one not reproduced

The report's final verdicts on its four pre-registered hypotheses are: Bacteroidota PUL a qualified pass, Mycobacteriaceae mycolic acid supported, PSII supported at class rank, and Alm 2006 not reproduced. [src: gene_function_ecological_agora] NB11 (regulatory versus metabolic) is a separate reframing and is not one of the four. [src: gene_function_ecological_agora] The mycolic and PSII confirmations survive annotation-density residualization and are grounded in expected biomes at p < 10⁻¹¹. [src: gene_function_ecological_agora]

The Mycobacteriaceae result passes at family and order ranks. Producer Cohen's d is 0.309 at family rank and 0.288 at order rank, and both Mann–Whitney p-values are well below α/4 = 0.0125. The order-rank d falls just under the 0.3 threshold, so that test passes on the producer-high, consumer-low and Bonferroni criteria. The mycolic-acid gains are recent-skewed: 79.87% recent, versus 48.79% atlas-wide. [src: gene_function_ecological_agora]

The PSII result holds only at class rank, with producer d=+1.50 and consumer d=+0.70. Genus, family and order verdicts are STABLE. The phylum verdict is INNOVATOR-ISOLATED. The class-rank sample is 21 PSII KOs, not 21 independent species. [src: gene_function_ecological_agora] The report keeps the n=21 sample size as a genuine concern. [src: gene_function_ecological_agora] In its response to adversarial review 8 (C9), it explains the rank dependence instead of treating it as a contradiction. The genus, family and order STABLE verdicts are biologically expected, because PSII is a near-universal feature with deep ancestry within Cyanobacteria. The phylum reversal is a substrate artifact: consumer data are insufficient at phylum rank (consumer d is NaN). [src: gene_function_ecological_agora]

Bacteroidota PUL Innovator-Exchange fails at all 4 deep ranks under the pre-registered absolute-zero criterion. The final disposition is nonetheless a qualified pass, because the Sankoff diagnostic recovers a signal (d=0.15 in NB08c). The final verdict table gives raw p=1×10⁻³, which survives Bonferroni correction. [src: gene_function_ecological_agora] The Alm 2006 point estimate of r ≈ 0.74 did not reproduce at GTDB scale (P4-D3: r=0.10–0.29, n=18,989). Qualitative TCS HK recent-skew at architectural resolution and r=0.67 consumer-side concordance do generalize. [src: gene_function_ecological_agora]

### Framework signal is real but small at UniRef50, larger at KO level

The Sankoff parsimony diagnostic recovers the expected direction (p = 2.1×10⁻⁵), but Cohen's d is only 0.146 at UniRef50. The report softened its claim to say UniRef50 gives "small but real" HGT signal. Aggregating to KOs amplified d to 0.665–3.558 for the best pairs on clean tRNA-synthetase and RNAP-core housekeeping. The first pass had 0/9 pairs passing. The pass rests on the narrower housekeeping definition. At full scale, 6/6 strict pairs pass. The recent-to-ancient gain ratio acts as a function-class signature, with CRISPR-Cas at 24.5×. Housekeeping classes are not near 1× in the atlas: tRNA-synthetase is 2.3× (24.7/10.7) and RNAP core is 6.4× (38.5/6.0). [src: gene_function_ecological_agora] In the full atlas, HGT-active classes run 4–10× higher than clean housekeeping. At report v1.8 these ratios were not yet cross-validated against an independent dataset. [src: gene_function_ecological_agora]

### Regulatory versus metabolic and architectural findings are modest

NB11 reached "H1 REFRAMED — H0-atlas fallback". No test reaches d ≥ 0.3, and the strong-form asymmetry is not supported. The pools are large, so the effects are genuinely small. The report reads the consumer_z effect (d=−0.211, regulatory KOs more clumped) as the direction the complexity hypothesis predicts. The test table itself labels that same result a small effect in the opposite direction, and it falls short of the pre-registered threshold. See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]]. Higher architectural diversity per KO correlates with more cross-clade exchange, from a census of 376 KOs. The mechanism is proposed, not established. Phase 3 closed at PASS_MIXED, with consumer concordance r=0.67 and producer concordance r=0.09. [src: gene_function_ecological_agora]

### Independent grounding and null cross-checks

Three findings ground in expected biomes at p < 10⁻¹¹. BacDive anchors confirm two of three, and AlphaEarth environmental clusters confirm all three. Soil enrichment in Mycobacteriaceae was not found (fold 0.88×). Annotation-density residualization changed no verdict. Pangenome openness did not track recent gains across 894 genera (Pearson r = +0.017). The report concludes the two measure distinct phenomena. The two clade-targeted tests are directional but underpowered. [src: gene_function_ecological_agora]

### Methodological self-correction

The deliverables tally at the v3.0 Final Synthesis counted 25 methodology revisions (M1–M25). [src: gene_function_ecological_agora] M26, tree-based donor inference at genus rank, was added afterwards, so the final count is 26 documented revisions. [src: gene_function_ecological_agora] The report identifies three pre-registration omissions. It acknowledges that revising the negative-control criterion after seeing data weakens pre-registration discipline. The cumulative revisions show pre-registration was insufficiently calibrated to substrate-resolution behavior. The report treats the revisions as not 26 hypothesis tests. The 2 tests that fail Bonferroni (Mycobacteriaceae × soil; NB11 regulatory-versus-metabolic) are null results already reported. Nine adversarial review rounds were integrated, and REVIEW_9 contributed 3 new useful citations. REVIEW_4, 5 and 7 contained fabricated citations checked via PubMed. [src: gene_function_ecological_agora]

## Report overview and project closure

The report closes all its research phases. It confirms 2 of 4 pre-registered hypotheses. It reports an informative null at atlas scale for P4-D4. It ends with a multiple-testing check in which 14 of 16 formal tests survive family-wise Bonferroni, and the 2 that do not are reported as null results. [src: gene_function_ecological_agora]

### Project status and confirmed hypotheses

The status header lists Phases 1A, 1B, 2 and 3 as closed. Phase 4 is complete, with P4-D1 through P4-D5 all closed. The two confirmed hypotheses are NB12 Mycobacteriaceae × mycolic-acid Innovator-Isolated and NB16 Cyanobacteria × PSII (photosystem II) Innovator-Exchange at class rank. Both survive D2 residualization and are grounded in expected biomes at p < 10⁻¹¹. P4-D5 performs the D2 annotation-density bias residualization, which the report says closes a long-standing pre-registration debt. [src: gene_function_ecological_agora] See [[entities/mycobacteriaceae]] and [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

### Ecological and phenotype grounding

The P4-D1 grounding (NB23+24+25) gives these enrichments: [src: gene_function_ecological_agora]

- Cyanobacteriia: 2.77× photic aquatic enrichment, p<10⁻⁵². [src: gene_function_ecological_agora]
- Mycobacteriaceae: 7.88× host-pathogen enrichment, p<10⁻⁴⁵. [src: gene_function_ecological_agora]
- Bacteroidota: 1.40× gut/rumen enrichment, p<10⁻³⁵. [src: gene_function_ecological_agora]

BacDive phenotype anchors confirm mycobacterial aerobic-rod and Bacteroidota saccharolytic profiles. The report says the phenotype anchors confirm the Mycobacteriaceae predictions and the Phase 1B Bacteroidota predictions. AlphaEarth environmental clustering recovers ecological structure, with focal clades concentrated in expected environmental clusters. [src: gene_function_ecological_agora] See [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures]].

### Mobile-element context

Per-cluster MGE-machinery fractions are 0%, 0% and 0.57%. The PSII gene neighborhood sits at the random baseline, 10.91% against a Poisson expectation of 10.6%. The report reads these results as showing that all three pre-registered atlas KOs (PSII, PUL and mycolic) are not phage-borne. [src: gene_function_ecological_agora] See [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]].

### Reframed and unreproduced results

NB11 H1 is reframed. Its direction supports the Jain 1999 complexity hypothesis at small effect size, and the report says Burch et al. 2023 (PMID:37232518) independently validates it in the same direction. [src: gene_function_ecological_agora] See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

The report did not reproduce Alm 2006 r ≈ 0.74 at GTDB scale. P4-D3 gave r = 0.10–0.29. The report says the methodology generalizes, with NB17 architectural concordance r = 0.67, even though the point-estimate reproduction fails. [src: gene_function_ecological_agora]

P4-D4 returns an informative null at atlas scale. The report interprets it as M22 and pangenome openness measuring distinct evolutionary phenomena. [src: gene_function_ecological_agora] See [[concepts/pangenome-openness-and-its-correlates]].

### Final synthesis and review response

The NB28 final synthesis provides 6 data deliverables. In its completed form it provides 11 figures; the enumerated initial set at v3.2 contains eight. [src: gene_function_ecological_agora] M26 adds tree-based parsimony donor inference at genus rank, which is distinct from the deferred M25 composition-based donor inference. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]].

The per-hypothesis [[entities/leaf-consistency]] distribution (S7) gives these values: [src: gene_function_ecological_agora]

- PSII: LC=0.88, canonical class-defining. [src: gene_function_ecological_agora]
- PUL: 0.41, a phylum tendency. [src: gene_function_ecological_agora]
- Mycolic: 0.15, below the atlas value of 0.20, which reveals within-Mycobacteriaceae heterogeneity. [src: gene_function_ecological_agora]

The review response recomputes the sub-clade effect (I10). For the mycolic-positive sub-clade (10 of 13 genera), producer Cohen's d is 0.39, against d=0.31 at family rank. The report calls this modest amplification. It also adds 3 new verified citations: Williams 2024, López Sánchez 2026 and Gisriel 2023. [src: gene_function_ecological_agora]

### Multiple-testing check

NB30's correction finds that 14 of 16 formal hypothesis tests survive family-wise Bonferroni. The 2 that do not are Mycobacteriaceae × soil and NB11 regulatory-versus-metabolic. The report says these are correctly null results that it already reports as such. The report rejects the reviewer's "26-revision × FWER" framing as a category mistake. It describes M1–M26 as methodology revisions, mostly pre-registration corrections with three post-hoc metric corrections (M14, M21, M23), rather than 26 alternative tests. [src: gene_function_ecological_agora] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

### Provenance

The chronological trail preserves each adversarial-review response, each diagnostic and each methodology revision (M1–M26). It covers 28 notebooks across 4 phases plus a synthesis pass. [src: gene_function_ecological_agora]

## Pre-registered hypothesis verdicts across phases

The report pre-registered a small set of weak-prior hypotheses and scored them across Phases 1B, 2, 3 and 4. Its final dispositions are a qualified pass for H1 (Bacteroidota PUL), support for H2 (mycolic acid) and H3 (PSII), and "not reproduced" for H4 (Alm 2006 at GTDB scale). The NB11 regulatory-versus-metabolic asymmetry is a separate bonus test that was reframed. [src: gene_function_ecological_agora]

At the Phase 3 closure the report gave an interim tally of 2 of 4 currently-testable hypotheses confirmed, 1 falsified at UniRef50 and 1 reframed at small effect size in the literature-predicted direction. That tally is not the final disposition. [src: gene_function_ecological_agora]

### Verdict summary

The final synthesis states that 2 of 4 pre-registered weak-prior hypotheses were confirmed at acceptable effect sizes, that all 3 confirmed hypotheses were ecologically and phenotypically grounded, and that all atlas claims survived annotation-density residualization. A headline synthesis says 3 of 4 confirmed hypotheses survive D2 annotation-density residualization, are grounded in expected biomes at p<10⁻¹¹, are non-phage-borne, and have within-clade structure characterized by leaf_consistency. The report's text thus gives "2 of 4" and "3 of 4" counts, and elsewhere "3 of 3". [src: gene_function_ecological_agora] I report each as stated. The "phenotypically grounded" wording is narrower in the Phase 4 grounding work: BacDive phenotype anchors confirm two of the three findings (Mycobacteriaceae and Bacteroidota), while AlphaEarth environmental-cluster concentration confirms all three. [src: gene_function_ecological_agora]

At an interim Phase 2 stage, one of three currently-testable hypotheses was supported, the NB12 mycolic-acid result. At that stage Cyanobacteria × PSII (photosystem II) was not yet tested and was scheduled for a genus-rank deep-dive in Phase 3. The Alm 2006 reproduction was deferred to Phase 4. [src: gene_function_ecological_agora]

| Hypothesis | Phase | Verdict | Key figures |
|---|---|---|---|
| H1 Bacteroidota → Innovator-Exchange on PUL | 1B | Qualified pass (deep-rank absolute-zero falsified; Sankoff diagnostic recovers) [src: gene_function_ecological_agora] | d=0.15 (NB08c) [src: gene_function_ecological_agora] |
| H2 Mycobacteriota → Innovator-Isolated on mycolic-acid | 2 | Supported at family and order ranks [src: gene_function_ecological_agora] | producer d=+0.31, consumer d=−0.19 (NB12) [src: gene_function_ecological_agora] |
| H3 Cyanobacteria → Innovator-Exchange on PSII | 3 | Supported at class rank [src: gene_function_ecological_agora] | producer d=+1.50, consumer d=+0.70 (NB16) [src: gene_function_ecological_agora] |
| H4 Alm 2006 r ≈ 0.74 at GTDB scale | 2/3/4 | Not reproduced [src: gene_function_ecological_agora] | r=0.10–0.29 (n=18,989) [src: gene_function_ecological_agora] |
| Bonus: NB11 regulatory < metabolic, d≥0.3 | 2 | Reframed (small effect) [src: gene_function_ecological_agora] | consumer d=−0.21 [src: gene_function_ecological_agora] |

### Bacteroidota PUL (H1)

The hypothesis was falsified at the UniRef50 absolute-zero criterion in NB07. The UniRef50 NB08c Sankoff diagnostic still recovered a small consumer-z signal of d=0.15. Close-reading reframed it at v2.5, and a KO retest was deferred. NB23 found Bacteroidota 1.40× enriched in gut/rumen, p<10⁻³⁵. NB24 characterized the PUL anchors as saccharolytic and glycoside-hydrolase-rich (n=577). NB26c found 0% MGE (mobile genetic element) machinery, and the table cites Sonnenburg 2010 for ICE-mediated transfer. PUL LC=0.41 (2× atlas) is read as a phylum tendency with within-phylum heterogeneity, consistent with Yu 2025. [src: gene_function_ecological_agora] See [[entities/bacteroidota]] and [[entities/sankoff-parsimony]].

### Mycobacteriaceae mycolic acid (H2)

NB12 supports Innovator-Isolated at family and order ranks. At family rank (f__Mycobacteriaceae, 582 mycolic KOs) producer d=+0.309 has p=2×10⁻⁶ and consumer d=−0.193 has p<10⁻¹⁵. At order rank (o__Mycobacteriales, 614 mycolic KOs) producer d=+0.288 has p=5×10⁻⁶ and consumer d=−0.285 has p<10⁻¹⁵. So p<10⁻¹⁵ applies to the consumer tests only. The report also gives 79.9% recent versus 0% ancient acquisition. [src: gene_function_ecological_agora] The report concludes that its atlas methodology recovers a biologically expected signal at the pre-registered thresholds. See [[entities/mycobacteriaceae]]. NB23 found Mycobacteriaceae 7.88× enriched in host-pathogen environments, p<10⁻⁴⁵. NB24 reported an aerobic-rod, Gram+, catalase anchor (n=318). NB26c found 0.57% MGE machinery, and the table cites Marrakchi 2014 for chromosomal localization. [src: gene_function_ecological_agora]

The claim is narrowed. Mycolic LC=0.15 (0.75× atlas) was first read as sub-clade-specific rather than pan-family, and the synthesis treats the family-rank d=0.31 as a population-mixture average. [src: gene_function_ecological_agora] The Phase 4 response to Adversarial Review 9 (I10) supersedes the early sub-clade reading with the NB29 recomputation. The mycolic-positive group (LC ≥ 0.5) comprises 10 of 13 genera, with producer d=+0.394 and consumer d=+0.006. The mycolic-low group (LC < 0.5) has 3 genera, including g__Mycobacterium. [src: gene_function_ecological_agora] The report's refined claim is that this 10-genus sub-clade is mycolic-acid Innovator-Isolated, with producer d=0.39 at genus rank. The consumer signal vanishes at genus rank, which the report attributes to family-rank aggregation. [src: gene_function_ecological_agora]

### Cyanobacteria PSII (H3)

NB16 supports the donor-undistinguished joint Broker-OR-Open Innovator-Exchange hypothesis at class rank: producer d=1.50, consumer d=0.70, p<10⁻³, with ancient acquisition 7× lower than atlas-wide PSII, interpreted as a donor-origin signature. [src: gene_function_ecological_agora] The summary table describes genus rank as "too sparse", but the Phase 4 response to Adversarial Review 8 (C9) reports that genus rank was evaluated: n=2,350, producer d=+0.08, consumer d=−0.53, verdict STABLE. [src: gene_function_ecological_agora] The report treats this genus-rank null as expected, because PSII is a class-defining innovation. [src: gene_function_ecological_agora] The phenotype anchor is weak, with BacDive coverage of only n=4, judged too thin for phenotype anchoring. In NB25, 35.6% of the 90 AlphaEarth-covered Cyanobacteriia species fell in cluster 0, whose environment is marine+sponge. [src: gene_function_ecological_agora] PSII has 0% MGE machinery in NB26c, and its 10.91% gene-neighborhood association is approximately the 10.6% baseline in NB26g. PSII LC=0.88 (4.4× atlas) is read as canonical class-defining innovation, validating the Cardona 2018 framing. [src: gene_function_ecological_agora]

### Alm 2006 reproduction (H4)

The Alm 2006 r ≈ 0.74 relation (TCS HK count versus LSE fraction) was not reproduced at full GTDB scale: r=0.10–0.29 across four framings (n=18,989). TCS is two-component system and HK is histidine kinase. NB17 architectural concordance was r=0.67 consumer-side, so the qualitative result holds at architectural resolution but its quantitative point estimate does not. [src: gene_function_ecological_agora]

### Regulatory versus metabolic asymmetry (NB11)

This was reframed (H0 fallback) because signals at d=0.14–0.21 fell below the d ≥ 0.3 threshold. The consumer d=−0.21 is in the direction of the Jain 1999 complexity hypothesis. Regulatory MGE was 4.13% versus 0.37% for metabolic. The report cites Burch et al. 2023 (PMID:37232518) as independent validation of the direction. Burch et al. used shotgun libraries from 74 prokaryote genomes transferred into E. coli. The report's own "Lactobacillaceae scale" wording in its Final Synthesis is a slip. [src: gene_function_ecological_agora] The report reframed its headline from this asymmetry to clade-level innovation and an acquisition-depth atlas anchored to ecology (v2.8). [src: gene_function_ecological_agora] See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

### Final-state summary

The final-state synthesis calls the atlas methodologically sound (interpretable effect sizes, controlled D2 bias, honest Alm 2006 reproduction limit), biologically interpretable, and mechanism-informed (pre-registered KOs not phage-borne; ICEs and chromosomal recombination implicated by literature). Its wording that 3 of 3 confirmed hypotheses are anchored in expected biomes and phenotypes overstates the phenotype evidence. All three have ecology consistency, but phenotype anchors confirm only Mycobacteriaceae and Bacteroidota, and Cyanobacteriia n=4 is too thin. [src: gene_function_ecological_agora]

## Methodology contributions, novel findings and limits of the atlas

The report documents 26 methodology revisions, three novel findings (architectural promiscuity, the recent-to-ancient ratio, and Mycobacteriaceae heterogeneity) and several stated limits of the atlas. The atlas covers 18,989 P1B-qualified species representatives spanning the bacterial domain of GTDB r214 and holds 13.7M (rank × clade × KO) producer/participation scores. Its main quantitative caveat is that the Alm 2006 point estimate did not reproduce at full scale. [src: gene_function_ecological_agora]

### Methodology contributions

The report structures its 26 documented revisions as transparent pre-registration corrections plus post-hoc diagnostic responses. [src: gene_function_ecological_agora] Its main contributions are the following.

- **Producer × Participation (M5/M6).** This is a direction-agnostic per-clade categorization into Innovator-Isolated, Innovator-Exchange, Sink-Broker-Exchange or Stable. It works at deep ranks where DTL reconciliation is intractable, using per-rank null models with prevalence-binned cohorts. [src: gene_function_ecological_agora] The report presents it as this project's own construction, which Alm 2006 did not use. [src: gene_function_ecological_agora]
- **Sankoff parsimony with M22 recipient-rank gain attribution.** It gives a tree-aware acquisition-depth signal at full GTDB scale, covering 17M gain events on an 18,989-leaf tree. [src: gene_function_ecological_agora] It replaced a parent-rank dispersion permutation null, which the NB08c diagnostic showed to be the wrong metric. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]].
- **D2 annotation-density residualization (P4-D5).** It found producer_z bias-immune (R²=0.000). [src: gene_function_ecological_agora] It found a small consumer_z bias (R²=0.053) that does not change any verdict. [src: gene_function_ecological_agora]
- **Tree-based parsimony donor inference at genus rank (M26, NB28b).** It is distinct from the deferred composition-based M25 inference. It uses M22, the species tree and a presence matrix to produce Open/Broker/Sink/Closed labels with explicit ambiguity. [src: gene_function_ecological_agora]
- **Supporting tools.** These are a pangenome → genome-context cross-walk (P4-D2) for cargo-on-MGE measurement, demonstrated on PSII (photosystem II). [src: gene_function_ecological_agora] They also include leaf_consistency (NB28e) for per-event uncertainty [src: gene_function_ecological_agora] and a multi-substrate convergence framework (P4-D1). [src: gene_function_ecological_agora]

### Novel findings

- **Architectural promiscuity tracks HGT (horizontal gene transfer) propensity (NB15).** Mixed-category KOs show a median of 46 architectures per KO, against 1 for PSII. [src: gene_function_ecological_agora] NB17 found consumer-side architectural-versus-KO concordance of r=0.67, framed as analogous to Denise 2019's claim that modular systems exchange more. [src: gene_function_ecological_agora]
- **The recent-to-ancient acquisition ratio is a function-class signature (NB10b/M22).** CRISPR-Cas shows a 24.5× ratio, read as HGT-active. [src: gene_function_ecological_agora] Among strict housekeeping classes, the measured ratios are 2.3× for tRNA synthetases (24.7 / 10.7), described as the most ancient-skewed and consistent with universal vertical inheritance, and 6.4× for RNAP core (38.5 / 6.0). [src: gene_function_ecological_agora] The synthesis prose of the report gives housekeeping-strict as ~1×, but the measured class ratios in the M22 acquisition-depth attribution (NB10b) do not match that figure. [src: gene_function_ecological_agora]
- **Heterogeneity within Mycobacteriaceae (NB28f S7).** Mycolic LC=0.15 is lower than the atlas reference of 0.20. The report concludes that the family-rank Innovator-Isolated finding is driven by mycolic-acid-positive species, not the family as a whole. [src: gene_function_ecological_agora] See [[entities/mycobacteriaceae]].

### Convergence across three substrates

The report argues that atlas findings are robust because three independent substrates converge. They are KO-level Sankoff parsimony effect sizes against per-rank nulls (NB12 producer d=0.31, NB16 producer d=1.50), ecology grounding by Fisher's enrichment in expected biomes (NB23), and phenotype anchors (NB24). NB23 found Cyanobacteriia 2.77× enriched in photic aquatic environments, p<10⁻⁵². NB24 found Mycobacteriaceae 89.4% aerobic-leaning, Gram-positive, non-motile, rod-shaped and catalase-positive. It found Bacteroidota saccharolytic, glycoside-hydrolase-rich and 1.5× anaerobe enriched. The report states that a finding in any single layer would be circumstantial. [src: gene_function_ecological_agora]

The P4-D1 substrate audit measured coverage of the 18,989 species field by field. isolation_source covers 76.8% and geo_loc_name covers 88.8%; these two figures form the 76.8–88.8% range the synthesis quotes for biome assignment, but they measure those metadata fields, not biome assignment. env_broad_scale (ENVO) covers 48.6%, and MGnify biome labels cover 28.4% (5,392 species). [src: gene_function_ecological_agora] BacDive phenotype anchors cover 32% of species, and AlphaEarth 64-dim embeddings cover 27%. [src: gene_function_ecological_agora]

### Limits documented

**Alm 2006 reproduction.** The Alm 2006 r ≈ 0.74 was not reproduced at full GTDB scale. P4-D3 obtained r=0.10–0.29. The report says methodology generalization holds, with NB17 architectural concordance r=0.67, but the point estimate does not survive scaling from 207 to 18,989 genomes. It names three mechanisms: substrate-scale heterogeneity, tree-aware versus paralog-count operationalization, and tree-rank granularity. What generalizes is the qualitative TCS (two-component system) HK (histidine kinase) recent-skew at architectural resolution. [src: gene_function_ecological_agora]

**PSII rank dependence.** PSII is STABLE at genus rank (n=2,350, d=0.08). It is INNOVATOR-EXCHANGE at class rank (n=21, d=1.50). It is INNOVATOR-ISOLATED at phylum rank (d=1.60). The report regards class rank as biologically appropriate per Cardona 2018, because PSII evolved before Cyanobacteria diversification and so the genus null is expected. It identifies the phylum reversal as a substrate artifact from insufficient reference consumer data. [src: gene_function_ecological_agora]

**Donor inference.** Composition-based donor inference (M25) was deferred because per-CDS sequence is absent from the queryable schemas of the KBase Data Lakehouse. External FASTA plus codon profiling would also exceed the Phase 3 budget. Phase 3 therefore reports the joint Innovator-Exchange label without separating Broker from Open-donor, the same level at which Alm 2006 made claims. M26 shipped as an exploratory layer with explicit ambiguity bookkeeping. Full DTL reconciliation cross-validation (Liu 2021 DTLOR or Bansal 2013) remains future work. [src: gene_function_ecological_agora]

**Reconciliation scale.** AleRax / ALE does not run at full GTDB scale. Four-quadrant labels exist only at genus rank for the Phase 3 candidate set (~10K KOs), not atlas-wide. [src: gene_function_ecological_agora]

**Gene-neighborhood scale.** Two separate failures stopped the Bacteroidota PUL analysis. First, even the SusC/SusD canonical-only set of 2 KOs gave 723K focal features × 210K contigs, and the 1.3GB serialized result exceeded spark.driver.maxResultSize at toPandas. Second, after sampling to 309 random Bacteroidota species (80K focal features × 21K contigs), the pandas merge of about 24M rows ran out of memory on the 9GB DataFrame. [src: gene_function_ecological_agora] Bacteroidota has 2,581 species, 8× Cyanobacteriia. The PSII neighborhood analysis shipped, with 10.91% MGE-neighbor at random baseline. PUL and mycolic analysis at scale was deferred. The report holds that per-cluster MGE-machinery rates of 0% / 0.57% suffice for its headline non-phage-borne conclusion. [src: gene_function_ecological_agora]

**Ecological depth.** P4-D1 used MGnify categorical biome labels (28% species coverage, 18 biome categories) and did not query per-sample taxa-coverage matrices. [src: gene_function_ecological_agora]

## Bacteroidota PUL Innovator-Exchange and cross-phylum HGT positive controls

The report tested whether Bacteroidota PUL CAZyme UniRef50s are Innovator-Exchange (high producer and high participation). The pre-registered hypothesis failed under its absolute-zero criterion at all 4 deep ranks. The report concludes the absolute criterion was over-stringent at UniRef50 resolution. A relative comparison with ribosomal proteins shows CAZymes with +0.78 σ less clumping at family→order parent rank. The pre-registered cross-phylum positive controls β-lactamase and class-I CRISPR-Cas discriminate from housekeeping by 0.6–1.2 σ. [src: gene_function_ecological_agora]

### Bacteroidota PUL Innovator-Exchange hypothesis

The pre-registered criterion required both the producer and consumer 95 % confidence interval (CI) lower bounds to exceed 0. By that criterion the hypothesis was falsified at all 4 deep ranks (0/4 supported). Bacteroidota PUL CAZymes show producer z between −0.07 and −0.10 across deep ranks, with 95 % CIs entirely below zero. Their consumer z lies between −9.3 and −2.8 at parent ranks. Both legs therefore fail the absolute criterion. [src: gene_function_ecological_agora]

The report concludes that the absolute-zero criterion was over-stringent at UniRef50 resolution. At family→order parent rank, CAZyme UniRef50s show +0.78 σ less clumping than ribosomal proteins. Median consumer z is −6.21 for CAZymes against −6.99 for ribosomal proteins, with Mann-Whitney U one-sided p = 1 × 10⁻⁴³. CAZymes still discriminate from housekeeping under the relative criterion. Bacteroidota CAZymes show no additional lift over other phyla's CAZymes. [src: gene_function_ecological_agora]

### Cross-phylum HGT positive controls

The pre-registered positive controls (β-lactamase and class-I CRISPR-Cas) all sit at strongly negative absolute consumer z, meaning they are clumped at parent ranks. Under the relative diagnostic, β-lactamase and class-I CRISPR-Cas discriminate from housekeeping by 0.6–1.2 σ. [src: gene_function_ecological_agora] At family rank, the median consumer z, the difference from the ribosomal negative control (Δ) and the one-sided Mann-Whitney p are:

| Control set | Median consumer z | Δ vs neg_ribosomal | One-sided MW p |
|---|---|---|---|
| pos_amr | −7.37 | −0.37 | 0.94 [src: gene_function_ecological_agora] |
| pos_tcs_hk | −6.57 | +0.43 | 5×10⁻⁴ [src: gene_function_ecological_agora] |
| pos_betalac | −6.37 | +0.62 | 5×10⁻⁸ [src: gene_function_ecological_agora] |
| pos_crispr_cas | −5.81 | +1.18 | 1×10⁻⁸⁰ [src: gene_function_ecological_agora] |

AMR does not discriminate. The report reads this as consistent with the narrowness of the bakta_amr set, which is dominated by clade-specific resistance variants, and not as a methodology failure. [src: gene_function_ecological_agora]

### Correction to the gate document

The gate-decision document's "HIGH 1 known-HGT controls fail" framing overstates the result. The controls fail the absolute Innovator-Exchange threshold, but they pass the relative-discrimination diagnostic. The diagnostic in notebook 08b was captured at user request after the original Phase 1B narrative was over-pessimistic. [src: gene_function_ecological_agora]

See also [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]] and [[entities/bacteroidota]].

## Mycobacteriaceae mycolic-acid Innovator-Isolated hypothesis

The report pre-registered the prediction that Mycobacteriaceae are Innovator-Isolated (high Producer, low Participation) on mycolic-acid pathway KOs, and it found support at both family and order ranks. A later recomputation on sub-clades sharpened the claim: the producer-side signal is robust, and the consumer-side signal depends on rank. The family-rank and order-rank tests give Mann–Whitney p-values well below the Bonferroni threshold of α/4 = 0.0125. The acquisition-depth distribution of Mycobacteriaceae gains differs from the atlas-wide one, and the report reads this as an Innovator-Isolated signature. [src: gene_function_ecological_agora] See also [[entities/mycobacteriaceae]].

### The pre-registered test

NB12 tested whether Mycobacteriaceae (GTDB f__Mycobacteriaceae / o__Mycobacteriales) are Innovator-Isolated on the mycolic-acid KO set at family and order ranks, with q < 0.0125 (α/4 Bonferroni). Both pre-registered criteria passed at both ranks after correction: Producer above the atlas median and Consumer below it. This was the first pre-registered weak-prior hypothesis the project supported empirically. [src: gene_function_ecological_agora]

- Family rank, f__Mycobacteriaceae: 582 mycolic KOs, producer d +0.309 (p 2×10⁻⁶), consumer d −0.193 (p <10⁻¹⁵), verdict Innovator-Isolated. [src: gene_function_ecological_agora]
- Order rank, o__Mycobacteriales: 614 mycolic KOs, producer d +0.288 (p 5×10⁻⁶), consumer d −0.285 (p <10⁻¹⁵), verdict Innovator-Isolated. [src: gene_function_ecological_agora]

The family-rank producer d just exceeds the d ≥ 0.3 threshold and the order-rank value falls just below it. At both ranks the directions are correct and the p-values are well below 0.0125. [src: gene_function_ecological_agora]

### Acquisition depth

Percentages are given as recent / older_recent / mid / older / ancient.

- Mycobacteriaceae × mycolic gains: 79.87 / 16.72 / 3.41 / 0.00 / 0.00. [src: gene_function_ecological_agora]
- All mycolic-acid gains atlas-wide: 48.79 / 31.81 / 9.60 / 6.12 / 3.68. [src: gene_function_ecological_agora]

The report reads high paralog expansion, within-clade-only recent acquisitions and zero deep cross-clade exchange as a textbook Innovator-Isolated signature. [src: gene_function_ecological_agora]

### Producer × Participation classes

The family-rank subset contains 582 (clade × KO) tuples. Innovator-Isolated is above its atlas reference share, and the two exchange classes are below theirs. [src: gene_function_ecological_agora] Values are count, subset %, atlas reference %.

- Innovator-Isolated: 67, 11.51, 5.85 (803K / 13.7M). [src: gene_function_ecological_agora]
- Stable: 497, 85.40, 86.10. [src: gene_function_ecological_agora]
- Sink/Broker-Exchange: 17, 2.92, 5.40. [src: gene_function_ecological_agora]
- Innovator-Exchange: 1, 0.17, 0.36. [src: gene_function_ecological_agora]

The report puts Innovator-Isolated enrichment at 2.0× the atlas baseline and reads it as elevated lineage-specific paralog expansion with within-clade containment. It calls Innovator-Exchange essentially absent: the subset has 1 tuple, against 50,026 Innovator-Exchange (clade × KO) tuples across the whole atlas (from the report's "Phase 2 Atlas + M22 Acquisition Attribution" section, Producer × Participation deep-rank category distribution). [src: gene_function_ecological_agora]

### Interpretation

The report reads the result as mycolic-acid biosynthesis arising in the Corynebacteriales common ancestor, followed by within-clade paralog expansion, with the *M. tuberculosis* PE/PPE family expansion as a within-genus example. It treats the zero-ancient-or-older-gains signature (M22) as a cell-envelope coupling constraint: the pathway did not move across phyla because it cannot. Its stated prior is that no case is documented of a non-mycolic-acid lineage acquiring functional mycolic-acid biosynthesis. [src: gene_function_ecological_agora]

### Sub-clade recomputation (NB29)

An earlier S7 leaf_consistency (LC) analysis found within-Mycobacteriaceae heterogeneity (LC=0.15, below the atlas reference 0.20), suggesting the family-rank d=0.31 was a population-mixture average. A review noted that Cohen's d had never been recomputed on the mycolic-positive sub-clade, and NB29 does this. [src: gene_function_ecological_agora] Values are genera, producer d, consumer d.

- Family-rank Mycobacteriaceae (original NB12): 13, +0.309, −0.193. [src: gene_function_ecological_agora]
- All genera, genus rank, no LC filter: 13, +0.326, +0.020. [src: gene_function_ecological_agora]
- Mycolic-positive (LC ≥ 0.5): 10, +0.394, +0.006. [src: gene_function_ecological_agora]
- Mycolic-low (LC < 0.5): 3, +0.211, +0.043. [src: gene_function_ecological_agora]

The mycolic-positive sub-clade comprises Williamsia, Smaragdicoccus, Lawsonella, Hoyosella, Tomitella, Tsukamurella, Dietzia, Gordonia, Nocardia and Williamsia_A, all known mycolate-producing genera. The mycolic-low sub-clade holds g__Mycobacterium, g__Corynebacterium and g__Rhodococcus. Surprisingly, g__Mycobacterium itself sits there (mean LC=0.36, median 0.08). The report's explanation is that the 11-KO panel is calibrated to long-chain Mycobacterium-style mycolate biosynthesis, but only the *M. tuberculosis* complex carries all panel KOs at high prevalence, unlike many environmental Mycobacterium species. The mycolic-positive sub-clade is the set of lineages that uniformly carry the panel. [src: gene_function_ecological_agora]

What stands after the recomputation:
- The producer effect is modestly amplified in the mycolic-positive sub-clade (d=0.39 versus family-rank d=0.31), so heterogeneity does not dramatically dilute the original finding. [src: gene_function_ecological_agora]
- The consumer signal vanishes at genus rank (d=+0.006 versus d=−0.193 at family rank). The report attributes the family-rank effect to family-rank aggregation. [src: gene_function_ecological_agora]
- The refined claim is that the mycolate-producing sub-clade (10 of 13 genera) is mycolic-acid Innovator-Isolated, producer d=0.39 at genus rank. [src: gene_function_ecological_agora]
- The original NB12 finding holds but is sharpened: the producer-side signature is robust and the consumer-side signal is rank-dependent. [src: gene_function_ecological_agora]

### Caveats

- The consumer-side Innovator-Isolated component is weaker than the original family-rank framing implied. [src: gene_function_ecological_agora]
- The candidate set has 715 KOs, chosen by membership in KEGG pathways ko00061, ko00071, ko01040 and ko00540 (actually LPS biosynthesis, included for plan-faithfulness), or in a curated list of 11 mycolic-acid-specific KOs, all present in the GTDB substrate. [src: gene_function_ecological_agora]
- The curated list includes Pks13/K11778, KasA/K11533, KasB/K11534 and InhA/K00208, among others. [src: gene_function_ecological_agora]
- The pool includes general fatty-acid biosynthesis, so the test is somewhat conservative. A stricter definition might amplify the signal at the cost of sample size. [src: gene_function_ecological_agora]

## Cyanobacteria PSII Innovator-Exchange test across taxonomic ranks

The pre-registered hypothesis predicted that Cyanobacteria would show high Producer and high Participation scores on photosystem II (PSII) Pfam architectures, using a donor-undistinguished joint Broker OR Open criterion. The hypothesis was supported at Cyanobacteriia class rank (INNOVATOR-EXCHANGE). Genus, family and order verdicts were STABLE. The phylum verdict was INNOVATOR-ISOLATED, with producer d=1.60 and no consumer null. The support is donor-undistinguished. At class rank the test rests on 21 PSII KOs, not on independent species. [src: gene_function_ecological_agora]

### Result at each rank

The producer signal is large at class and phylum rank (d=1.50 and d=1.60). It is small at genus, family and order rank (d ≈ 0.08–0.20). At phylum rank the verdict is INNOVATOR-ISOLATED, which the report attributes solely to missing consumer reference data. [src: gene_function_ecological_agora]

| Rank | n_KOs | Producer d | Consumer d | Producer MW p | Consumer MW p | Verdict |
|---|---|---|---|---|---|---|
| genus (137 Cyanobacteria genera pooled) | 2,350 | +0.08 | −0.53 | 1.00 | 1.00 | STABLE [src: gene_function_ecological_agora] |
| family (42 families) | 705 | +0.20 | −1.28 | 0.97 | 1.00 | STABLE [src: gene_function_ecological_agora] |
| order (19 orders) | 301 | +0.19 | −1.42 | 0.99 | 1.00 | STABLE [src: gene_function_ecological_agora] |
| class (c__Cyanobacteriia) | 21 | +1.50 | +0.70 | 2×10⁻⁵ | 2×10⁻⁴ | INNOVATOR-EXCHANGE [src: gene_function_ecological_agora] |
| phylum (p__Cyanobacteriota) | 21 | +1.60 | NaN | 7×10⁻⁶ | n/a | INNOVATOR-ISOLATED [src: gene_function_ecological_agora] |

At class rank both pre-registered criteria passed at α/4 = 0.0125. Producer scores were above the atlas non-housekeeping median (d=1.50), and so were consumer scores (d=0.70). The consumer result means PSII KOs were less phylogenetically clumped than typical non-housekeeping KOs at this rank. The report states the test as asking whether PSII KOs sit higher in Cyanobacteriia's score distribution than reference KOs do in their own class distributions. Its answer is yes (d=1.50, p=2×10⁻⁵). [src: gene_function_ecological_agora]

The n=21 reflects the PSII KOs themselves (K02703–K02727, minus a few absent from the atlas). Each is one observation against 554,280 class-rank KO × clade tuples. [src: gene_function_ecological_agora]

### Why the rank matters

The report treats the phylum reversal as a substrate artifact. The phylum test lacks enough reference consumer data (NaN), so the verdict moves from EXCHANGE to ISOLATED only because consumer data thin out. It calls the phylum producer signal (d=1.60) consistent with the class signal (d=1.50). [src: gene_function_ecological_agora]

The report reads the weak signal at finer ranks as expected. Within Cyanobacteria, PSII is near-universal with deep ancestry, so the STABLE verdicts at genus, family and order are biologically expected. It reads the d ≈ 0.08–0.20 producer signals there as near-uniformity. It calls class rank the biologically appropriate resolution, because Cyanobacteriia as a class carries PSII innovation relative to the rest of the bacterial tree. It considers the rank gradient consistent with PSII paralog expansion being a whole-class property. It says pooling 137 genera dilutes the signal because most genera lack the full PSII paralog repertoire. [src: gene_function_ecological_agora] These are the report's interpretations.

The report cites Cardona et al. for the claim that PSII evolution predates Cyanobacteria diversification. It describes that work as phylogenomic and Bayesian relaxed-clock evidence that a water-oxidizing photosystem appeared about 1 Gyr before the MRCA of described Cyanobacteria. [src: gene_function_ecological_agora]

### Acquisition depth

Cyanobacteria PSII gains (n=1,026) are rarely ancient, unlike PSII gains atlas-wide. The report states that Cyanobacteria has 7× fewer ancient PSII gains than the atlas-wide PSII population. [src: gene_function_ecological_agora]

| Population | recent % | older_recent % | mid % | older % | ancient % |
|---|---|---|---|---|---|
| Cyanobacteria PSII gains (n=1,026) | 32.26 | 36.26 | 12.96 | 16.47 | 2.05 [src: gene_function_ecological_agora] |
| All PSII gains atlas-wide (n=11K) | 27.37 | 30.58 | 12.85 | 14.31 | 14.90 [src: gene_function_ecological_agora] |

The report interprets the near-zero ancient fraction as a donor-origin signature. PSII originated in or near the Cyanobacteria lineage, so Cyanobacteria does not receive ancient cross-phylum PSII transfers. It attributes the atlas-wide 14.9% to non-Cyanobacteria phyla, including Chloroflexota and certain Proteobacteria, that received PSII by documented HGT (horizontal gene transfer). The literature anchor is that Cyanobacteria's ancestor evolved PSII and other phyla received it by HGT well afterward. [src: gene_function_ecological_agora]

The report contrasts this with the recent-skewed acquisition signature of broadly HGT-active classes, which it cites to Smillie et al. and the Forsberg-Bonomo β-lactamase literature. It calls the low ancient percentage the opposite signature and a diagnostic complement. [src: gene_function_ecological_agora]

The report's summary of the class-level finding is that Cyanobacteriia as a class exchange PSII KOs more than reference clades do. It anchors this to the photic-aquatic biome, with 2.77× photic enrichment (p<10⁻⁵²) and the 2.05% versus 14.9% depth signature. [src: gene_function_ecological_agora]

### Caveats

- The test used joint Innovator-Exchange (Broker OR Open) without separating Broker from Open. That is the same level of phylogenetic-origin claim that Alm 2006 made. [src: gene_function_ecological_agora]
- The signal is class-rank-only, and pooling washes it out at family, order and genus. [src: gene_function_ecological_agora] The report says this makes PSII Innovator-Exchange specifically a class-rank phenomenon, not a generic Cyanobacteria-wide HGT signature at every taxonomic resolution. [src: gene_function_ecological_agora]
- The report proposes testing individual lineages, such as Synechococcus and Prochlorococcus marine clades, for finer-grained PSII evolution patterns. [src: gene_function_ecological_agora]

For the rank dependence of such signals, see [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

## Architectural promiscuity and cross-clade exchange propensity

The report finds that higher architectural diversity per KO correlates with elevated cross-clade exchange at the atlas level. The census behind this was focused: 376 KOs across 4 subsets, not the full atlas. The mechanism is a proposal, not an established result. [src: gene_function_ecological_agora]

### Candidate set and census design

Filtering the atlas to off-(low,low) Producer × Participation tuples gave 10,750 candidate KOs, out of 13,062 atlas KOs. The architecture census then ran on 4 focused subsets totaling 376 KOs. It took 131 s across 3.0M gene_clusters. Outputs were p3_candidate_set.tsv (10,750 rows), p3_architecture_census_per_ko.tsv (15,264 rows) and p3_architecture_summary_per_ko.tsv. [src: gene_function_ecological_agora]

### Architectures per KO by subset

The report describes the census as revealing an architectural-promiscuity-correlates-with-flow finding. [src: gene_function_ecological_agora] The table gives each subset's values as reported.

| Subset | KOs | Median architectures per KO | Dominant fraction | Top architecture |
|---|---|---|---|---|
| PSII, photosystem II (K02703-K02727) | 24 | 1 | 1.00 | PF00124 (PsbA) [src: gene_function_ecological_agora] |
| Mycolic-acid (NB12-curated specific) | 11 | 5 | 0.93 | PF13561 (Enoyl-ACP reductase) [src: gene_function_ecological_agora] |
| Two-component system (TCS) histidine kinase (HK) (control_class = pos_tcs_hk) | 292 | 15 | 0.66 | PF00072_PF00486 (Response_reg + Trans_reg_C) [src: gene_function_ecological_agora] |
| Mixed-top-50 (highest Innovator-Exchange in mixed category) | 48 | 46 | 0.76 | PF00005 (ABC transporter) [src: gene_function_ecological_agora] |

The report links each subset to an earlier exchange behavior:
- **PSII:** Cyanobacteria-class Innovator-Exchange behavior in NB16, restricted by rank, listed as within-clade paralog expansion. [src: gene_function_ecological_agora]
- **Mycolic-acid:** NB12 Innovator-Isolated behavior at family and order in Mycobacteriaceae. [src: gene_function_ecological_agora] See [[entities/mycobacteriaceae]].
- **TCS HK:** an atlas-wide signature class. In the report's section "M21 sanity rail at full atlas scale", the M21 sanity rail passes for TCS HK at Cohen's d=0.647 against strict tRNA synthetases and d=0.665 against strict RNAP core. [src: gene_function_ecological_agora]
- **Mixed-top-50:** NB11 Innovator-Exchange elevated to 2× the rate of pure regulatory or metabolic KOs. [src: gene_function_ecological_agora]

### Interpretation and claimed novelty

The report claims this is novel: to its knowledge, no prior atlas-style work at GTDB scale has framed cross-clade exchange propensity as a function of within-KO architectural promiscuity. The mechanism is a proposal. KOs with many possible domain combinations may be more modular and less constrained by host-specific protein-protein interaction networks, which applies the Jain 1999 complexity hypothesis at the architectural level. See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]]. When the Phase 3 census was written, the report proposed Phase 4 P4-D2 (MGE context per gain event) and P4-D3 (Alm r ≈ 0.74) as possible formal tests of the finding. This was an earlier plan, not a statement of outstanding work. [src: gene_function_ecological_agora] MGE means mobile genetic elements.

### Limits

The census is focused: 376 KOs across 4 subsets, not atlas-wide. An 833M-row IPS scan with the full 10,750-KO scope was infeasible via Spark Connect within practical timescales. That led the v2.11 reframe to scope Phase 3 down to focused subsets. [src: gene_function_ecological_agora] See [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

## Phase 3 closure, gate verdict and limitations

Phase 3 of Gene Function Ecological Agora closed at gate verdict PASS_MIXED. The consumer-side KO–architecture concordance was confirmatory (r=0.67), and the producer-side concordance was exploratory (r=0.09). [src: gene_function_ecological_agora]

### Gate verdict and how Phase 4 uses it

The architectural phase-gate (notebook `18_p3_phase_gate.py`, with a decision JSON and a summary Markdown) returned PASS_MIXED. Under plan v2.11, Phase 4 synthesis treats Phase 3 results as mixed-concordance. Consumer/participation signal is confirmatory at r ≥ 0.6, and producer signal is exploratory at r < 0.6. Phase 4 atlas claims therefore rest on Phase 1B and Phase 2 KO-level results as primary evidence. Phase 3 architectural results support the consumer-side patterns and serve as exploratory commentary for producer-side patterns. [src: gene_function_ecological_agora]

### Limitations of Phase 3

- Consumer concordance (r=0.67) is confirmatory. [src: gene_function_ecological_agora]
- Producer-signal concordance is exploratory (r=0.09). Paralog count is intrinsically per-KO, and its decomposition across architectures dilutes the signal. [src: gene_function_ecological_agora]
- Composition-based donor inference was deferred under M25. Per-CDS sequence data (codon usage, k-mers) are not in the queryable schemas of the KBase Data Lakehouse. [src: gene_function_ecological_agora]

### Effort

Six notebooks (NB13-NB18) closed in about 1 day total, 4× under the v2 plan budget. The report credits the v2.11 reframe that deferred composition-based donor inference. [src: gene_function_ecological_agora]

## Regulatory versus metabolic KOs and the complexity hypothesis

NB11 asked whether regulatory KOs show different innovation and acquisition signatures than metabolic KOs. The verdict is "H1 REFRAMED — H0-atlas fallback". No test reaches the pre-registered d ≥ 0.3, and the strong-form asymmetry is not supported at GTDB scale. The pools are large (1,554 regulatory and 4,970 metabolic KOs), so the effects are small rather than underpowered. The report reads the small effect that did appear as consistent with the complexity hypothesis. [src: gene_function_ecological_agora] See also [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

### Design and pre-registered criterion

Regulatory KOs were KEGG BRITE 09120 Genetic IP plus 09130 Environmental IP. Metabolic KOs were 09100 Metabolism. NB11 used pathway ranges ko03xxx plus ko02010–ko02065 for regulatory and ko00xxx–ko019xx for metabolic. The criterion required Cohen's d ≥ 0.3, a 95% CI (confidence interval) excluding zero, and Mann-Whitney p < α/4 = 0.0125, Bonferroni-corrected for 4 headline tests. Two of four tests show small Bonferroni-significant signals and two are null. [src: gene_function_ecological_agora]

### Per-test results

- T1 producer_z_median (n_reg 1,554, n_met 4,970): d +0.059, 95% bootstrap CI [−0.011, +0.124], MW p 0.71; no signal. [src: gene_function_ecological_agora]
- T2 consumer_z_median (n_reg 1,552, n_met 4,964): d −0.211, CI [−0.288, −0.150], MW p <10⁻¹⁵; a small effect in the opposite direction, failing the combined criteria. [src: gene_function_ecological_agora]
- T3 recent_acquisition_pct (n_reg 1,554, n_met 4,970): d +0.141, CI [+0.092, +0.189], MW p 3.0×10⁻⁶; a small effect with weak direction match. [src: gene_function_ecological_agora]
- T4 n_clades_with_max (n_reg 1,552, n_met 4,964): d +0.020, CI [−0.045, +0.082], MW p 0.12; no signal. [src: gene_function_ecological_agora]

Regulatory KOs are more clumped than metabolic KOs, contrary to the strong prior that regulatory genes flow more. They have slightly more recent acquisitions (47.3% vs 45.9% recent), but d = 0.14 is below the report's biological-significance threshold. The two-component system histidine-kinase signal is real (TCS-HK vs tRNA-synthetase d = 0.65 in the NB10 M21 sanity rail). It does not generalize across the regulatory category. [src: gene_function_ecological_agora]

### Producer × Participation and acquisition depth

Mixed regulatory-and-metabolic KOs show 2× the Innovator-Exchange rate (0.57%) of pure regulatory (0.27%) or pure metabolic (0.28%) KOs. [src: gene_function_ecological_agora] Percentages of clade × KO tuples are listed as Innovator-Exchange / Innovator-Isolated / Sink-Broker-Exchange / Stable:

- metabolic, 5,038,487 tuples: 0.28 / 4.24 / 5.20 / 87.85 [src: gene_function_ecological_agora]
- regulatory, 1,609,066 tuples: 0.27 / 5.72 / 7.16 / 84.50 [src: gene_function_ecological_agora]
- mixed, 4,888,614 tuples: 0.57 / 8.04 / 5.71 / 83.68 [src: gene_function_ecological_agora]
- other, 398,805 tuples: 0.33 / 4.08 / 9.96 / 82.73 [src: gene_function_ecological_agora]
- unannotated, 1,804,190 tuples: 0.13 / 4.88 / 2.52 / 89.98 [src: gene_function_ecological_agora]

The report suggests the higher regulatory Sink/Broker-Exchange (7.16% vs 5.20% metabolic) means more cross-clade exchange with unclear direction. [src: gene_function_ecological_agora]

Acquisition-depth percentages follow as recent / older_recent / mid / older / ancient. The report calls differences across categories small. [src: gene_function_ecological_agora]

- metabolic: 45.92 / 32.17 / 10.23 / 7.04 / 4.64 [src: gene_function_ecological_agora]
- regulatory: 47.27 / 32.07 / 9.68 / 6.64 / 4.34 [src: gene_function_ecological_agora]
- mixed: 47.62 / 32.75 / 9.82 / 6.15 / 3.66 [src: gene_function_ecological_agora]
- other: 39.99 / 30.17 / 11.38 / 9.71 / 8.75 [src: gene_function_ecological_agora]
- unannotated: 46.88 / 31.37 / 9.79 / 6.95 / 5.01 [src: gene_function_ecological_agora]

The "other" category covers off-target ko04xxx organismal-systems and ko05xxx human-diseases pathways. It has the most ancient-skewed profile, which the report calls consistent with mostly older or eukaryotic-derived annotations passing through PROKKA → eggNOG mapping by accident. NB10b M22 class-level recent-to-ancient ratios are CRISPR-Cas 24.5×, tRNA-synth 2.3× and β-lactamase 9.0×. [src: gene_function_ecological_agora]

### The complexity-hypothesis reading

Jain et al. (1999) attribute less probable horizontal transfer of informational gene products to their membership in large, complex systems. The report reads NB11's clumping result (consumer_z d=−0.211) as less horizontal gene transfer (HGT) among regulatory KOs, as that hypothesis predicts. It judges the effect real across the full bacterial tree but too small to dominate per-clade × per-function-class patterns at the pre-registered threshold. [src: gene_function_ecological_agora]

The report treats Burch et al. 2023 (PMID:37232518) as genomic-level validation, with NB11 as its GTDB-scale instantiation. Burch et al. put 74-prokaryote-genome shotgun libraries into Escherichia coli. They found transferability declines as connectivity increases, strongest for translational proteins. The report says the two studies recover the same signal at different scales. It frames the verdict as a contribution to the literature, not a contradiction of the working hypothesis. [src: gene_function_ecological_agora]

The report interprets mixed-category KOs as having fewer constraints than either pure category. It treats this as a hypothesis-generating observation for Phase 3 architectural work. [src: gene_function_ecological_agora]

### Consequences for the project

Phase 2 H1 is falsified at the strong-form criterion. The atlas continues as a descriptive resource without the regulatory-asymmetry headline. NB11 confirms the 50K Innovator-Exchange clade × KO tuples from NB10 are not concentrated by the regulatory/metabolic split. The null does not invalidate the four pre-registered hypotheses. It only prevents using regulatory/metabolic asymmetry to predict them. [src: gene_function_ecological_agora] At Phase 2, following NB11, the report planned to shift Phase 3 architectural priorities toward Pfam architectures of mixed-category pathway-overlap KOs; the report's Phase 3 closure later carries out that architectural follow-up. [src: gene_function_ecological_agora]

## Alm 2006 paralog-expansion reproduction and TCS histidine kinase back-tests

The report tested whether Alm, Huang & Arkin (2006) can be reproduced at several resolutions. Alm et al. reported lineage-specific paralog expansion versus horizontal gene transfer (HGT) acquisition strategies of two-component-system (TCS) histidine kinases (HK) across bacterial niches. At UniRef50 sequence-cluster resolution it was not reproduced, and a power analysis rules out underpowering as the cause. A Pfam-architecture back-test (NB17) kept the consumer signal but not the producer signal. A genome-scale test (P4-D3) across 18,989 species representatives did not reproduce r ≈ 0.74. [src: gene_function_ecological_agora]

### UniRef50 reproduction fails

TCS HK UniRef50 clusters show mean producer z ≈ −0.2 across all ranks, and only 4–11% are above zero. [src: gene_function_ecological_agora] Per rank, with UniRefs scored, positive z, above 2σ and mean producer z:
- Genus: 73, 8 (11%), 2, −0.10. [src: gene_function_ecological_agora]
- Family: 124, 8 (6%), 2, −0.16. [src: gene_function_ecological_agora]
- Order: 157, 7 (4%), 3, −0.19. [src: gene_function_ecological_agora]
- Class: 174, 9 (5%), 2, −0.23. [src: gene_function_ecological_agora]
- Phylum: 186, 9 (5%), 2, −0.23. [src: gene_function_ecological_agora]

At Phase 1A the report called this a negative result at sequence-cluster resolution, not a methodology failure. Its early explanation was that Alm et al. counted distinct HK genes per genome at the HK-family level and that each UniRef50 typically matches one HK protein variant and cannot aggregate to the family. [src: gene_function_ecological_agora] At that phase it also said the pilot supported its v2 substrate hierarchy, with Alm 2006 reproduction pre-registered for Phase 2 KO-level aggregation (KEGG ko02020) and Phase 3 Pfam multidomain architecture census. [src: gene_function_ecological_agora] It also said the Phase 1A negative result ruled out the idea that any sequence-cluster-level method would reproduce Alm 2006. [src: gene_function_ecological_agora]

The Phase 1B close reading of Alm 2006 superseded these early interpretations. Alm et al. worked at the single-domain level (IPR005467 / COG4582), comparable to UniRef50 and not family aggregation, and they used phylogenetic-tree-aware reconciliation, not parent-rank dispersion. [src: gene_function_ecological_agora] The report therefore reformulated the substrate claim: not that UniRef50 is too narrow, but that it used the wrong metric on the right substrate. [src: gene_function_ecological_agora] The Phase 1A negative result is thus limited to the pilot's parent-rank dispersion test. A tree-aware metric, Sankoff parsimony (NB08c), recovered the expected direction, with positive HGT above negative housekeeping at p = 2.1×10⁻⁵. [src: gene_function_ecological_agora] If Phase 2 failed to amplify to d ≥ 0.3, the report said the substrate-hierarchy claim would be falsified. [src: gene_function_ecological_agora]

### Power analysis

The power analysis used a one-sided t-test at α=0.05. The report concludes that underpowering does not explain the absent, slightly negative signal. [src: gene_function_ecological_agora] Per rank, with n, minimum detectable d at 80% power, observed z, and power for d=0.3 and d=0.5:
- Genus: 73, 0.29, −0.10, 0.81, 0.99. [src: gene_function_ecological_agora]
- Family: 124, 0.23, −0.16, 0.95, 1.00. [src: gene_function_ecological_agora]
- Order: 157, 0.20, −0.19, 0.98, 1.00. [src: gene_function_ecological_agora]
- Class: 174, 0.19, −0.23, 0.99, 1.00. [src: gene_function_ecological_agora]
- Phylum: 186, 0.18, −0.23, 0.99, 1.00. [src: gene_function_ecological_agora]

### Pfam-architecture back-test (NB17)

The 292 TCS HK candidate KOs decompose into ~4,000 distinct Pfam architectures across 3.2M gene_clusters. Concordance used Spearman correlation across 8,498 overlapping family × architecture tuples, joined through interproscan_domains. Family-rank KO–architecture concordance was mixed. Producer r = 0.093 was exploratory and below the 0.6 threshold. Consumer r = 0.673 was confirmatory and above it. [src: gene_function_ecological_agora]

The report explains this as follows:
- Paralog count is a per-KO quantity that does not map cleanly to per-architecture aggregation. [src: gene_function_ecological_agora]
- Consumer behavior is a property of where an architecture lives in the tree. [src: gene_function_ecological_agora]
- Producer scores reflect within-clade paralog expansion, where architecture grain captures domain shuffling that the KO grain hides. [src: gene_function_ecological_agora]

The top architectures by gain count all show ~45% recent and ~4-5% ancient acquisition. [src: gene_function_ecological_agora] Gain events:
- PF00072_PF00486 (Response_reg + Trans_reg_C): 76,212. [src: gene_function_ecological_agora]
- PF00072 (Response_reg alone): 39,861. [src: gene_function_ecological_agora]
- PF00072_PF00196 (Response_reg + GerE): 37,528. [src: gene_function_ecological_agora]
- PF00512_PF00672_PF02518 (HisKA + ExtSensor + HATPase_c): 25,878. [src: gene_function_ecological_agora]
- PF00512_PF02518 (HisKA + HATPase_c, the canonical Alm 2006 architecture): 25,462. [src: gene_function_ecological_agora]

The report treats HisKA + HATPase_c as equivalent to Alm's IPR005467 single-domain detection scaled to multidomain. It has about 25K gain events with a 44.7% recent / 4.5% ancient profile, which the report calls consistent with Alm's lineage-specific-expansion finding. The full r ≈ 0.74 reproduction was deferred to Phase 4 P4-D3. [src: gene_function_ecological_agora]

### P4-D3: genome-scale reproduction not achieved

P4-D3 was the headline quantitative anchor to Alm 2006, an explicit r ≈ 0.74 reproduction at GTDB scale. It joined per-genome HPK counts (PF00512 hits in interproscan_domains) to M22 recent-LSE fractions across 18,989 P1B-qualified species representatives. The verdict was NOT REPRODUCED. Correlations were significant but modest, r = 0.10–0.29, against Alm's r ≈ 0.74 in 207 genomes. [src: gene_function_ecological_agora] Results (Pearson r, Spearman r, p):
- HPK count vs recent TCS gains at genus rank: 0.288, 0.333, <10⁻³⁰⁰. [src: gene_function_ecological_agora]
- HPK count vs recent-LSE fraction per gene cluster: 0.157, 0.222, <10⁻¹⁰⁵. [src: gene_function_ecological_agora]
- HPK count vs recent-LSE per TCS HK KO: 0.100, 0.152, <10⁻⁴³. [src: gene_function_ecological_agora]
- Alm-2006-style HPK fraction vs recent-LSE fraction: 0.105, 0.106, <10⁻⁴⁷. [src: gene_function_ecological_agora]

The report proposes three explanations:
- Alm used 207 mostly cultivated, highly annotated genomes. This substrate spans the bacterial domain of GTDB r214 and includes weakly annotated lineages where HPK detection is sparse. [src: gene_function_ecological_agora]
- M22 Sankoff-parsimony recent-rank gain attribution would miss expansions within a single recent species. It overlaps with, but differs from, Alm's per-genome paralog counts. [src: gene_function_ecological_agora]
- M22 "recent" means leaf-adjacent gains, so the definitions diverge for older expansions. [src: gene_function_ecological_agora]

The report says NB17 had already shown at architectural resolution that Alm's qualitative result holds, with consumer-side concordance r = 0.67. It concludes its lineage is methodological generalization of Alm, not point-estimate reproduction. P4-D3 landed with P4-D5, the long-deferred D2 annotation-density residualization flagged in adversarial reviews 4–7. [src: gene_function_ecological_agora]

### Context

Phase 1A UniRef50 parent-phylum dispersion was z ≈ −4 σ at genus, family and order rank, and z ≈ −1.4 σ at class rank. The report recommends interproscan_domains over eggNOG PFAMs for domain-accession queries. [src: gene_function_ecological_agora]

## Producer null validation and dosage-constrained negative controls

The report checked its producer null, the clade-matched neutral-family null, with a positive control (natural_expansion) and with dosage-constrained negative controls. At pilot scale the null responded to natural_expansion, which the report takes as showing it detects real paralog expansion above the cohort baseline. The negative controls (ribosomal proteins, tRNA synthetases, RNAP core subunits) came out below zero rather than near zero. The report therefore revised its negative-control criterion (M2). At full GTDB scale, natural_expansion again showed monotone-growing positive producer z across all five ranks. The ribosomal, tRNA-synth and RNAP core negative controls again sat below cohort at that scale. [src: gene_function_ecological_agora]

### Positive control: natural_expansion

The natural_expansion class has 200 UniRef50 clusters with documented within-species paralog count ≥ 3 and presence in ≥ 5 pilot species. The report chose it as positive ground truth for null responsiveness. Its producer z-scores are positive at all five ranks and grow monotonically with rank. [src: gene_function_ecological_agora]

The pilot producer z means by rank, with 95% CI (confidence interval) and n, run as follows. [src: gene_function_ecological_agora]

- genus: +0.13 σ, CI [0.08, 0.18], n = 975. [src: gene_function_ecological_agora]
- family: +0.19 σ, CI [0.13, 0.26], n = 802. [src: gene_function_ecological_agora]
- order: +0.31 σ, CI [0.22, 0.39], n = 654. [src: gene_function_ecological_agora]
- class: +0.50 σ, CI [0.38, 0.61], n = 482. [src: gene_function_ecological_agora]
- phylum: +0.55 σ, CI [0.43, 0.67], n = 457. [src: gene_function_ecological_agora]

The report concludes that the null detects real paralog expansion above the cohort baseline. [src: gene_function_ecological_agora]

### Raw paralog counts

The report notes that an adversarial reviewer said z-scores alone do not convey biologically meaningful effect sizes. The pilot raw-count analysis for natural_expansion gives these values. [src: gene_function_ecological_agora]

- phylum: n = 457, observed mean 1.77, cohort mean 1.27, raw Δ +0.50, +39.5% above cohort. [src: gene_function_ecological_agora]
- class: n = 482, observed 1.74, cohort 1.28, raw Δ +0.46, +36.0%. [src: gene_function_ecological_agora]
- order: n = 654, observed 1.56, cohort 1.28, raw Δ +0.28, +22.3%. [src: gene_function_ecological_agora]
- family: n = 802, observed 1.45, cohort 1.27, raw Δ +0.18, +14.3%. [src: gene_function_ecological_agora]
- genus: n = 975, observed 1.31, cohort 1.20, raw Δ +0.11, +9.3%. [src: gene_function_ecological_agora]

### Negative controls: dosage-constrained, not null-zero

Ribosomal proteins, tRNA synthetases and RNAP core subunits have negative producer z, from −0.15 to −0.24 σ across ranks. Their 95% CIs lie entirely below zero. The report calls this biologically correct. In its account, dosage-constrained genes carry fewer paralogs than typical genes at matched prevalence. It states that the producer null distinguishes dosage-constrained genes from typical paralog-expansion patterns. [src: gene_function_ecological_agora]

At phylum rank in the pilot, the raw counts for the negative controls sit below the cohort mean. [src: gene_function_ecological_agora]

- neg_ribosomal: n = 315, observed 1.04, cohort 1.18, raw Δ −0.13, −11.4%, producer z −0.15. [src: gene_function_ecological_agora]
- neg_rnap_core: n = 284, observed 1.01, cohort 1.20, raw Δ −0.18, −15.2%, z −0.24. [src: gene_function_ecological_agora]
- neg_trna_synth: n = 248, observed 1.02, cohort 1.20, raw Δ −0.18, −15.0%, z −0.19. [src: gene_function_ecological_agora]

Two other classes also fall below cohort at phylum rank. The report writes their percentages with the label "above cohort", but the values are negative. pos_tcs_hk has n = 186, observed 1.07, cohort 1.30, raw Δ −0.24, −18.4% and z −0.23. pos_amr has n = 272, observed 1.17, cohort 1.34, raw Δ −0.17, −12.6% and z −0.16. [src: gene_function_ecological_agora]

The report describes the negative controls (ribosomal, tRNA-synth, RNAP) as sitting ~12–15% below cohort baseline, which it calls the dosage-constrained signature. [src: gene_function_ecological_agora]

### Revision M2

The pre-registered "near zero" criterion for negative controls was wrong. The report replaces it with "≤ 0 with CI not strongly positive". It labels this a methodology revision (M2), not a methodology failure. It adds that pre-registered criteria need biological grounding before Phase 1B, because dosage-constraint biology demands a ≤ 0 criterion. [src: gene_function_ecological_agora]

### Repeat at full GTDB scale

At full GTDB scale, natural_expansion again shows monotone-growing positive producer z across all five ranks. The report says this is stronger than at pilot scale. The mean producer z and the paralog count relative to cohort by rank are listed below. [src: gene_function_ecological_agora]

- genus: +0.13 σ, +9.3 %. [src: gene_function_ecological_agora]
- family: +0.19 σ, +14.3 %. [src: gene_function_ecological_agora]
- order: +0.31 σ, +22.3 %. [src: gene_function_ecological_agora]
- class: +0.77 σ, +55.2 %. [src: gene_function_ecological_agora]
- phylum: +0.89 σ, +64.5 %. [src: gene_function_ecological_agora]

At phylum rank the natural_expansion excess is +64.5 % above cohort, with p ≈ 10⁻⁸⁰. The ribosomal, tRNA-synth and RNAP core negative controls sit ~12 % below cohort with z ≈ −0.15, the signature M2 anticipates. [src: gene_function_ecological_agora]

### What the report concludes

The report concludes that the pilot shows signal-to-noise: the producer null responds to natural_expansion, and the consumer null responds through vertical inheritance in the negative controls. It reports that multi-rank null-model construction works at full GTDB scale. Its M1 rank-stratified parent ranks reveal a clean monotone gradient in clumping signal. It lists the producer null (clade-matched neutral-family) and the consumer null (parent-rank dispersion permutation) as formulated, calibrated and validated at pilot scale, as part of a multi-rank Producer × Participation framework for UniRef50-scale substrates. [src: gene_function_ecological_agora]

## Innovator-Exchange hypotheses and relative-threshold diagnostics

The Bacteroidota PUL Innovator-Exchange hypothesis fails at all 4 deep ranks under the pre-registered absolute-zero criterion. That failure stays in the audit trail. The report's final verdict on the hypothesis is a qualified pass, given in its pre-registered hypothesis verdicts and in its multiple-testing correction pass. The relative framing changes how control-class behaviour is described, not the absolute-criterion failure. The Phase 1B verdict was PASS_REFRAMED + qualified. At Phase 1B the substrate-hierarchy framing was an empirical bet on Phase 2 amplification, and the report's later Phase 2 gate reports that the bet passed. The relative-threshold diagnostic (NB08b) and the Sankoff parsimony test (NB08c) both show small effects. [src: gene_function_ecological_agora]

### Phase 1A scope and what it left untested

Phase 1A did not reproduce the Alm 2006 TCS (two-component system) HK (histidine kinase) paralog expansion at UniRef50. It deferred that reproduction to Phases 2/3 under the v2 plan. The pilot multi-rank cross-section showed strong vertical clumping at deep ranks that weakens at class rank. At that stage the report read this as support for UniRef50 in an existence test, but as too narrow for Alm 2006-type family-level signals. That family-level explanation was an earlier misreading, which the report's Phase 1B diagnostic resolution and its lessons later corrected: Alm worked at single-domain resolution comparable to UniRef50, so the project had used the wrong metric on the right substrate. At Phase 1A four items remained untested: Bacteroidota PUL Innovator-Exchange, Mycobacteriota mycolic-acid Innovator-Isolated, Cyanobacteria PSII (photosystem II) Broker, and Alm 2006 reproduction at higher resolutions. [src: gene_function_ecological_agora] See [[entities/bacteroidota]] and [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

### Bacteroidota PUL result under absolute and relative criteria

The pre-registered Bacteroidota PUL CAZyme Innovator-Exchange hypothesis fails at all 4 deep ranks under the absolute-zero criterion. The relative-threshold diagnostic (NB08b) showed that CAZymes do discriminate from housekeeping, by +0.78 σ at family rank with p = 1×10⁻⁴³. That discrimination is small, with Cohen's d of about 0.07–0.09, below biologically meaningful effect sizes. The absolute-zero failure therefore stands as the original criterion's result, while the report's final verdict is a qualified pass. [src: gene_function_ecological_agora]

A tree-aware metric, Sankoff parsimony (NB08c), which the report calls the canonical Alm-2006-style approach, recovers the expected direction: positive HGT (horizontal gene transfer) above negative housekeeping, p = 2.1×10⁻⁵. The effect size at UniRef50 is small, with Cohen's d = 0.146 on Sankoff. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]] and [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].

### Revised definitions and gate decisions

The Phase 1B verdict was PASS_REFRAMED + qualified. The methodology was not broken. The substrate-hierarchy framing was an empirical bet on Phase 2 amplification, which the report's Phase 2 entry gate later passed. [src: gene_function_ecological_agora] The report revised its plan in these ways at that interim stage:

- As an interim quality-control revision for control-class methodology, deep-rank Innovator-Exchange was to be operationalised as "≥ X σ less clumped than housekeeping at the rank's parent" rather than "absolute consumer z > 0". X is to be calibrated empirically from Phase 2 data. The report's adversarial-review response limits this relative rule to that quality-control use, and pre-registered hypothesis adjudication keeps the absolute criterion. [src: gene_function_ecological_agora]
- M12, new at v2.4, makes HGT-class versus housekeeping deltas a primary atlas metric alongside absolute consumer z. [src: gene_function_ecological_agora]
- The earlier revised M11 said to switch from parent-rank dispersion to direct phyletic-incongruence on KO presence/absence if KO-level relative-threshold discrimination did not substantially amplify UniRef50's +0.6–1.2 σ at family rank. The report's Phase 1B diagnostic resolution superseded this contingency: Sankoff became the primary atlas metric. [src: gene_function_ecological_agora]
- Phase 2 KO aggregation had to amplify to d ≥ 0.3 to validate the substrate-hierarchy reasoning. If it did not, a reconciliation-based redesign would trigger, using gene-tree versus species-tree comparison and AleRax sub-sampling. The Phase 2 gate later reported a pass. [src: gene_function_ecological_agora]

### Honest accounting

The report concedes that its original NB07/NB08 narrative, "everything fails at UniRef50; substrate-hierarchy explains it; Phase 2 KO required", was too pessimistic. It identifies the Innovator-Exchange criterion in plan v2 as a pre-registration omission, because it specified an absolute threshold without anchoring it to the empirically appropriate scale. Its general lesson is that atlas-level criteria should be calibrated against an empirical baseline, such as housekeeping classes, rather than against absolute zero. This matters most where substrate resolution shifts the null distribution. [src: gene_function_ecological_agora] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

## Phase gates, methodology revisions and scope limits

Three inter-phase transition gates are covered here, each with a qualified verdict: Phase 1A → 1B was PASS_WITH_REVISION, Phase 1B → Phase 2 was PASS_REFRAMED with corrected scope, and Phase 3 → Phase 4 was PASS_MIXED. [src: gene_function_ecological_agora] The PASS_MIXED verdict reflects consumer KO–architecture concordance of r=0.67 (confirmatory) and producer concordance of r=0.09 (exploratory). [src: gene_function_ecological_agora] The Phase 1A pilot was a calibration milestone, not a source of headline atlas verdicts, and the report states several scope limits next to each result. [src: gene_function_ecological_agora]

### Phase 1A: scope and gate

Phase 1A calibrated producer and consumer multi-rank null models. It validated that the producer null detects real paralog signal, using the natural_expansion class. It validated negative-control behavior only under a revised criterion. Reproducing the Alm 2006 two-component system (TCS) histidine kinase (HK) paralog expansion was not achieved at UniRef50, and the v2 plan deferred it to Phases 2/3. Phase 1A also did not test the four pre-registered Phase 1B/2/3 hypotheses, because those require full-scale runs. [src: gene_function_ecological_agora]

The gate decision was PASS_WITH_REVISION. It permitted Phase 1B at full GTDB scale (27,690 species, all UniRef50s) with revisions M1–M4 applied. [src: gene_function_ecological_agora] Three of those revisions are described:

- **M2** sets the negative-control criterion at confidence interval (CI) upper ≤ 0.5, not "near zero". [src: gene_function_ecological_agora]
- **M3** confirms that Alm 2006 reproduction is deferred to Phase 2/3 for substrate hierarchy validation. [src: gene_function_ecological_agora]
- **M4** accepts paralog fallback option a for Phase 1B and requires sensitivity reporting. [src: gene_function_ecological_agora]

M1 is identified in the report as the revision that found parent-rank anchoring at phylum suboptimal. Phase 1B uses rank-stratified parents instead. [src: gene_function_ecological_agora]

### Phase 1A limits

The Phase 1A atlas was not yet a hypothesis-generating resource. A full GTDB UniRef50 atlas was needed before per-clade × function quadrant verdicts had meaning. The effects of M1–M4 were untested before Phase 1B, whose execution would validate them. [src: gene_function_ecological_agora]

The pilot was statistically informative but biologically narrow. It covered 1,000 species across 110 phyla and 1,200 UniRef50s in 6 classes, so headline atlas verdicts needed a Phase 1B run. As completed, Phase 1B covered 18,989 bacterial GTDB representatives × 100,192 targeted UniRef50s with a 10K-per-class cap, not the 27,690 species and all UniRef50s that the Phase 1A gate had permitted. [src: gene_function_ecological_agora] Further limits:

- Phase 1 is acquisition-only by design. At Phase 1A the report reserved direction inference at genus rank for the Phase 3 architectural deep-dive. [src: gene_function_ecological_agora] Phase 3 then deferred composition-based donor inference (M25), because per-CDS sequence is absent from queryable KBase Data Lakehouse schemas. [src: gene_function_ecological_agora] The report later added M26, tree-based parsimony donor inference at genus rank, as an exploratory layer distinct from the deferred M25 method. [src: gene_function_ecological_agora]
- The n_gene_clusters paralog fallback, used when UniRef90 is absent, covers 21.5% of presence rows. Phase 1B should report with-and-without-fallback sensitivity. [src: gene_function_ecological_agora]
- CPR and DPANN under-representation is an acknowledged scope limit of the research plan. The report calls it a substrate constraint, not a Phase 1A failure. [src: gene_function_ecological_agora]

### Phase 1B and the reframed gate

Phase 1B was reported complete with verdict PASS_REFRAMED, and Phases 2–4 were in planning. It applied M1–M4 to 18,989 bacterial GTDB representatives × 100,192 targeted UniRef50s, with a 10K-per-class cap. This gave 1.54 M (species, UniRef50) presence rows and 1.29 M (rank, clade, UniRef) producer scores. Wall time was about 1 hour across NB05–NB08. [src: gene_function_ecological_agora]

The Phase 1B → Phase 2 gate, PASS_REFRAMED with corrected scope, adds further revisions [src: gene_function_ecological_agora]:

- **M6**: the Phase 2 substrate is KO, not UniRef50. [src: gene_function_ecological_agora]
- **M7**: carry the M1 rank-stratified parents forward. [src: gene_function_ecological_agora]
- **M8**: carry the M2 negative-control criterion forward. [src: gene_function_ecological_agora]
- **M9**: at the gate, PIC (phylogenetic independent contrasts) was re-promoted to mandatory for Phase 2 after its deferral from Phase 1B. [src: gene_function_ecological_agora] This commitment did not last. The fourth adversarial review led the report to retire M9 and use M19 instead, a cluster-bootstrap of UniRefs at Pfam-family granularity (B = 200 resamples per function class) that reports 95% CIs. [src: gene_function_ecological_agora]
- **M10**: use a per-class cap pattern at KO scale. [src: gene_function_ecological_agora]

Notebook 08 and `data/p1b_phase_gate_summary.md` document the gate, with the diagnostic correction in 08b. [src: gene_function_ecological_agora]

## Consumer-z dispersion across ranks and rank-stratified parents

In the Phase 1A pilot, the consumer z-score measured parent-phylum dispersion against a permutation null, and the informative subset was restricted to UniRef50s in ≥ 3 clades. The M1 revision below was an intermediate step. Under the Phase 2 commitments (M16–M18 in plan v2.6), Sankoff parsimony later replaced consumer-z dispersion as the primary atlas metric, and parent-rank dispersion became diagnostic only. The later KO atlas is not restricted to this UniRef50 informative subset. [src: gene_function_ecological_agora]

The pilot with the parent-phylum anchor gave a flat-then-jump pattern across ranks. The M1 revision, which uses rank-stratified parents, replaced that pattern with a monotone gradient. The earlier pilot readings are superseded by the M1 values. [src: gene_function_ecological_agora]

### Earlier pilot result: parent-phylum anchor (replaced)

The pilot gave these informative-subset means:

| Rank | Mean consumer z | n_informative | Report's reading |
|---|---|---|---|
| genus | −3.77 | 423 | strong vertical inheritance [src: gene_function_ecological_agora] |
| family | −3.95 | 329 | strong vertical inheritance [src: gene_function_ecological_agora] |
| order | −4.10 | 267 | peak vertical clumping [src: gene_function_ecological_agora] |
| class | −1.36 | 172 | clumping weakens, cross-class HGT (horizontal gene transfer) signal emerging [src: gene_function_ecological_agora] |

The pilot read this as dispersion approaching the random-permutation null at class rank. It took that as consistent with cross-class HGT becoming detectable above noise, with vertical inheritance dominating from genus through order. It said the pattern aligns with literature that places most prokaryotic HGT within phyla, and treats cross-phylum HGT as rarer and biased toward specific function classes. The report replaced these values and this interpretation with the M1 results below. [src: gene_function_ecological_agora]

### Why the parent-phylum anchor was too coarse

AMR showed strongly negative consumer z (−4.4 to −4.8) under parent-phylum dispersion at genus, family and order ranks. The report does not read this as absence of HGT, because AMR is a documented intra-phylum HGT phenomenon. It reads the result as the parent-phylum anchor masking the signal. It states that AMR HGT is intense within Pseudomonadota or Bacillota but rare across phyla. A null that measures cross-phylum dispersion therefore makes intra-phylum HGT look clumped. [src: gene_function_ecological_agora]

### M1 rank-stratified parents

The M1 revision for Phase 1B sets the parent rank by child rank: genus to family, family to order, order to class, and class to phylum. In the full-GTDB analysis, informative mean consumer z rises monotonically from genus to class: [src: gene_function_ecological_agora]

| Child rank | Parent rank | Mean consumer z |
|---|---|---|
| genus | family | −10.48 [src: gene_function_ecological_agora] |
| family | order | −6.40 [src: gene_function_ecological_agora] |
| order | class | −4.18 [src: gene_function_ecological_agora] |
| class | phylum | −1.84 [src: gene_function_ecological_agora] |

The report states that the Phase 1A parent-phylum anchor produced a flat-then-jump pattern, with ≈−4 σ at deep ranks and −1.36 at class. It states that M1 shows the gradient is monotone. [src: gene_function_ecological_agora]

## Order-rank anomaly in HGT controls and the Sankoff parsimony diagnostic

The report found that, at order rank, positive horizontal gene transfer (HGT) controls were more clumped than negative controls, the opposite of expectation. A follow-up diagnostic using Sankoff parsimony on the GTDB-r214 tree recovered the expected direction, so the report concludes the anomaly comes from the parent-rank dispersion metric and not from the framework. The recovered effect is small (Cohen's d = 0.15) and falls below the pre-registered threshold. [src: gene_function_ecological_agora] See also [[entities/sankoff-parsimony]] and [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].

### The order-rank anomaly

At order rank (parent=class), positive HGT controls had median consumer z = −4.51 against −3.69 for negative controls, so positives were more clumped than negatives. The Mann-Whitney U one-sided p was 1.0, which means no discrimination in the expected direction. The report notes the anomaly appears at one rank only. [src: gene_function_ecological_agora]

The report offered three possible explanations:
- Order rank has only 689 clades and 245 parent classes, and this small parent-clade count may inflate null variance in the consumer-null permutation. [src: gene_function_ecological_agora]
- Intra-phylum HGT-active genes may cluster within a few orders, which would make them more clumped at parent=class than housekeeping genes, since those spread to many classes. [src: gene_function_ecological_agora]
- A metric mis-calibration specific to small-K parent-rank scenarios. [src: gene_function_ecological_agora]

It proposed repeating the diagnostic at KO aggregation level to tell metric-specific from substrate-specific causes. [src: gene_function_ecological_agora]

### Re-reading Alm 2006

Close-reading of Alm 2006 showed the project had misread it in three ways. The four-quadrant framework is the project's own construction. Alm 2006 worked at single-domain level (about UniRef50, not "family"). It also used phylogenetic-tree-aware reconciliation, not parent-rank dispersion. The report therefore reformulated its substrate-hierarchy claim. The new wording is that the project used the wrong metric on the right substrate. The old wording was that UniRef50 is too narrow and should be aggregated to KO. [src: gene_function_ecological_agora]

### The Sankoff parsimony diagnostic (NB08c)

NB08c applied Sankoff parsimony on the GTDB-r214 tree to test whether the anomaly was a metric artifact (parent-rank dispersion) or a methodology failure. [src: gene_function_ecological_agora]

**Ruling out K bias.** In panel A, median order-rank K was 1 for both positive HGT and negative housekeeping UniRefs, so UniRefs are clade-restricted regardless of class. The distributions differed at p < 10⁻¹⁹ but shared a median, so K bias does not explain the anomaly. [src: gene_function_ecological_agora]

**Within-Pseudomonadota dispersion.** Positive controls showed lower dispersion than negative housekeeping, with a median of 0.25 against 0.33. The report says this metric is biased by class coverage. Housekeeping genes occur in every Pseudomonadota family, while HGT-active classes are clade-specific within the phylum. [src: gene_function_ecological_agora]

**Direction recovered.** In panel C, the positive HGT classes (TCS HK, β-lactamase, CAZymes) scored above housekeeping (ribosomal, tRNA-synth, RNAP) on Sankoff score per present leaf. TCS is two-component system and HK is histidine kinase. The effect was Cohen's d = 0.15, a small effect, with p = 2.1×10⁻⁵. [src: gene_function_ecological_agora]

Median Sankoff score per present leaf (Sankoff/n_present) by class:

| Class | Median | Note |
|---|---|---|
| none (random atlas baseline) | 24.5 | top; sparse-presence UniRefs require many gains [src: gene_function_ecological_agora] |
| pos_tcs_hk | 19.75 | above housekeeping [src: gene_function_ecological_agora] |
| pos_betalac | 19.0 | above housekeeping [src: gene_function_ecological_agora] |
| hyp_cazyme | 19.0 | above housekeeping [src: gene_function_ecological_agora] |
| neg_rnap_core | 17.5 | inversion: RNAP ranks above CRISPR-Cas (small) [src: gene_function_ecological_agora] |
| pos_crispr_cas | 17.0 | [src: gene_function_ecological_agora] |
| neg_trna_synth | 14.0 | [src: gene_function_ecological_agora] |
| neg_ribosomal | 12.8 | correctly the lowest housekeeping class [src: gene_function_ecological_agora] |
| pos_amr | 12.0 | anomalously low; attributed to Pseudomonadota detection bias [src: gene_function_ecological_agora] |
| natural_expansion | 4.5 | correctly lowest; broad conservation by selection [src: gene_function_ecological_agora] |

### The AMR confound

Only AMR is strongly Pseudomonadota-biased, with a median Pseudomonadota fraction of 50 %. 49 % of AMR UniRefs are more than 50 % Pseudomonadota. All other classes have a median of 4 % or less. The report attributes this to bakta_amr being sourced from AMRFinderPlus's Pseudomonadota-heavy reference set. [src: gene_function_ecological_agora]

### What this resolves and what remains open

The report concludes that the order-rank anomaly is a parent-rank-dispersion artifact. Sankoff parsimony, which it calls the canonical Alm-2006-faithful tree-aware metric, recovers the expected direction, and the report says the framework is not broken. The low natural_expansion score supports the metric being biologically meaningful in direction, since broadly conserved UniRefs need few gain events. [src: gene_function_ecological_agora]

Several limits remain:
- The UniRef50 Cohen's d of 0.15 is well below the pre-registered d ≥ 0.3 threshold for atlas-grade discrimination. [src: gene_function_ecological_agora]
- The earlier "+0.6 to +1.2 σ less clumped than housekeeping" framing used parent-rank z-units, not Cohen's d, and overstated effect magnitude. [src: gene_function_ecological_agora]
- The HGT signal at UniRef50 is real but small. At this Phase 1B point the report expected KO aggregation to amplify it and treated that as an empirical claim, not a guarantee. The report's later "Phase 2 Entry — M18 Amplification Gate" section shows KO aggregation passing that gate, and its "Phase 2 Atlas + M22 Acquisition Attribution" section reconfirms the amplification at full atlas scale, so Phase 2 has demonstrated it. [src: gene_function_ecological_agora]
- The report names per-phylum Sankoff parsimony as the right within-phylum analog of dispersion. [src: gene_function_ecological_agora]

## Methodological commitments for Phase 1B and Phase 2

The report commits Phase 1B and Phase 2 to a set of methodological changes: new positive controls, mandatory phylogenetic correction, a primary atlas metric, and a hard pass/fail gate for Phase 2. These are commitments in the plan, not results. [src: gene_function_ecological_agora]

### Phase 1B commitments

The report names AMR as the closest current consumer-null control. It also notes a limit: the parent-phylum anchor masks intra-phylum HGT (horizontal gene transfer). [src: gene_function_ecological_agora]

Phase 1B adds known-HGT positive controls: β-lactamase families with documented cross-phylum spread (the CARD `bla` group) and class-I CRISPR-Cas systems (a Pfam family). The CRISPR-Cas choice follows Metcalf et al 2014's documented cross-tree-of-life HGT. See [[entities/crispr-cas]]. [src: gene_function_ecological_agora]

Phylogenetic independent contrasts (PIC) become mandatory in Phase 1B. They were an optional Phase 2 sensitivity analysis in plan v2. They now apply to consumer-null and producer-null score reporting. [src: gene_function_ecological_agora]

Phase 1B NB02 will specify the BH-FDR variant and the effective-N within KEGG BRITE × GTDB family. [src: gene_function_ecological_agora]

Sichert & Cordero (2021) was added to the references as literature context for the Phase 1B Bacteroidota PUL hypothesis. See [[entities/bacteroidota]]. [src: gene_function_ecological_agora]

### Phase 2 commitments (M16–M18, plan v2.6)

M16 makes [[entities/sankoff-parsimony]] on the GTDB-r214 tree topology the primary Phase 2 atlas metric. Parent-rank dispersion drops to diagnostic use only. [src: gene_function_ecological_agora]

M17 excludes AMR (bakta_amr) from the Phase 2 positive-control panel because of Pseudomonadota detection bias. β-lactamase, CRISPR-Cas and TCS HK (two-component system histidine kinase) families serve as positive controls. natural_expansion serves as a sanity check on paralog signal. [src: gene_function_ecological_agora]

M18 is a hard amplification gate. The Phase 2 KO atlas must show Cohen's d ≥ 0.3 on Sankoff parsimony for at least one positive HGT control versus negative housekeeping. The UniRef50 baseline is d = 0.15. [src: gene_function_ecological_agora]

If Phase 2 fails to reach d ≥ 0.3, the substrate-hierarchy claim is falsified. That failure triggers the M11 redesign, which switches from Sankoff to gene-tree-versus-species-tree reconciliation, as Phase 3's original sub-sample reservation set out. [src: gene_function_ecological_agora]

## Substrate hierarchy and UniRef50/Pfam substrate audits

The report audited which Lakehouse tables supply Pfam hits and tested whether UniRef50 clusters can show horizontal gene transfer (HGT). The audits found that `interproscan_domains` was the better Pfam source, and the strict claim that UniRef50 cannot detect HGT was softened to "small but real" signal. [src: gene_function_ecological_agora]

### Substrate audit in the pilot

A mid-pilot audit found that `kbase_ke_pangenome.interproscan_domains` had not been used in the first pilot version. At the time of that audit it held 146 M Pfam hits across 132.5 M cluster representatives, with 83.8 % cluster coverage. This is the pilot-audit tally. The report's Final Data Catalog gives a larger final table count of 833M hits. [src: gene_function_ecological_agora] The first version detected controls through `eggnog_mapper_annotations.PFAMs`, which stores domain names such as HisKA instead of accessions such as PF00512. [src: gene_function_ecological_agora] Switching to a union with InterProScan accessions raised the number of detected UniRef50s in each control class:

- Ribosomal proteins: 9,005 to 19,389, a 2.2× gain. [src: gene_function_ecological_agora]
- tRNA synthetases: 5,640 to 8,514, a 1.5× gain. [src: gene_function_ecological_agora]
- TCS (two-component system) HKs (histidine kinases): 38,488 to 43,217, a 1.1× gain. [src: gene_function_ecological_agora]

The first implementation went through 8 iterations of bug-fixing before the audit. Results stabilized once it switched to InterProScan. The report draws the lesson that substrate should be audited before implementation, not after debugging. [src: gene_function_ecological_agora]

At the biological level, 4 of 5 controls reached 100% coverage across pilot species. Only AMR failed the 80% threshold, at 68.8%. The report calls this biologically expected, because environmental and uncultivated lineages carry less AMR. [src: gene_function_ecological_agora]

### Pre-flight Pfam audit (NB13)

The plan specified `bakta_pfam_domains` as the architectural substrate, with HMMER recomputation as a fallback. It cited a prior plant_microbiome_ecotypes audit in which 12/22 marker Pfams were silently missing. The NB13 audit reproduced that pattern: 7 of 33 marker Pfams had zero clusters in `bakta_pfam_domains`. These included all 4 critical PSII (photosystem II) Pfams: PsbA/PF00124, PsbB/PF02530, PsbC/PF02533 and PsbD/PF00421. [src: gene_function_ecological_agora]

`interproscan_domains` had only 1 zero-coverage marker, PF13415, a minor HATPase variant. The report names it the authoritative Pfam source from the Phase 1A substrate audit. The median bakta/IPS coverage ratio was 0.102, so IPS had about 10× higher coverage on average. [src: gene_function_ecological_agora]

The report chose `interproscan_domains` for all Phase 3 architectural work, which removed the planned HMMER fallback. It states that the Cyanobacteria PSII hypothesis test would have been structurally impossible with the bakta substrate, which had zero PSII Pfam hits. The outputs are p3_pfam_completeness_audit.tsv and p3_pfam_audit_decision.json. [src: gene_function_ecological_agora]

### Substrate-hierarchy claim, softened

The Phase 1A NB04 M3 revision pre-registered the claim that UniRef50 captures sequence-cluster-specific variants. It held that UniRef50 is therefore too narrow to detect family-level HGT or paralog signal. [src: gene_function_ecological_agora] The later result softened this claim.

- **Detectable signal:** At UniRef50 resolution, CAZymes, β-lactamases and class-I CRISPR-Cas showed +0.6 to +1.2 σ less clumping than housekeeping genes at family rank, with p << 10⁻⁷. [src: gene_function_ecological_agora]
- **Small magnitude:** The signal is well below the absolute Innovator-Exchange threshold that the Phase 1B hypothesis pre-registered. [src: gene_function_ecological_agora]
- **Retraction:** The report retracts the strict form, "UniRef50 cannot detect HGT", as too pessimistic. It concludes that UniRef50 gives small but real HGT signal. [src: gene_function_ecological_agora]
- **Earlier prediction, since tested:** At this phase the report expected KO aggregation to give larger effect sizes, because aggregating UniRef50s into KO families collapses the sequence-cluster-specific clade restriction. This was a prediction then, not a result. The report's later sections (Phase 2 Entry — M18 Amplification Gate, and Phase 2 Atlas + M22 Acquisition Attribution) test it and report amplification. Its Phase 1B Diagnostic Resolution section also revises the substrate-only explanation to "we used the wrong metric on the right substrate." [src: gene_function_ecological_agora]

## M18 KO amplification gate

The M18 gate asked whether aggregating genes to KOs amplifies the Sankoff parsimony Cohen's d from the UniRef50 baseline of 0.146 to at least 0.3 for at least one positive horizontal gene transfer (HGT) control class against negative housekeeping. A pass leads to the full atlas (NB10). A fail triggers a redesign based on gene-tree versus species-tree reconciliation with AleRax sub-sampling. The gate passed after three notebooks and one diagnostic-driven correction round. The first test had 0/9 pairs passing. The pass rests on a stricter housekeeping definition that keeps only tRNA synthetase and RNAP core KOs as negatives. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]] for the method.

### KO substrate (NB09)

The substrate uses the 18,989 species of Phase 1B, with KO assignments from the eggNOG annotation table `KEGG_ko` in the KBase Data Lakehouse. The extraction covers 103,629,867 gene clusters, of which 74,450,297 are eggNOG-annotated (71.8% annotation rate). Parsing yields 43,803,890 gene-cluster–KO edges and 13,062 unique KOs. Aggregation gives 28,008,764 species–KO presence rows, where paralog count is the number of distinct UniRef90s per species–KO pair. The projection assigns a dominant KO to 3,592,556 UniRef50s, with median dominant-fraction 1.0 and q25 0.97. [src: gene_function_ecological_agora]

Description matching identified 748 control-panel KOs. They are 310 TCS HK (two-component system histidine kinase), 110 β-lactamase, 6 CRISPR-Cas, 249 ribosomal, 54 tRNA-synth and 19 RNAP core. The full assignment parquet (1.4 GB) stays on MinIO, and a 2.69 MB panel subset is kept locally. Spark Connect on this JupyterHub setup does not share a filesystem between workers and driver, so atlas-scale parquets are MinIO-only. [src: gene_function_ecological_agora]

### First pass (NB09b): marginal, direction reversed

NB09b scored Sankoff parsimony for all 748 panel KOs on the GTDB-r214 species tree, pruned to 18,989 leaves, in 11 seconds. Confidence intervals (CIs) came from M19 cluster bootstrapping (B = 200, KO-level resampling within class). No pair passed: 0/9 met d ≥ 0.3 with a CI lower bound above 0. The best pair, pos_betalac versus neg_trna_synth, had d +0.2118, 95% CI [−0.138, +0.531] and one-sided MW p 1.1×10⁻⁵. The signed direction reversed against expectation for ribosomal and RNAP core comparisons, with d = −0.66 to −2.97. [src: gene_function_ecological_agora]

Median Sankoff/n_present shows the reversal. The negative classes neg_rnap_core (19 KOs) and neg_ribosomal (249 KOs) had medians of 14.50 and 11.35. The positive classes had lower medians: pos_betalac 2.64, pos_crispr_cas 2.04 and pos_tcs_hk 1.47. neg_trna_synth had 0.30. The description-matched ribosomal class was dominated by clade-restricted accessory proteins and mitochondrial ribosomal protein false matches. [src: gene_function_ecological_agora]

### Strict-class re-test (NB09c): pass

NB09c redefined housekeeping by KEGG K-ID ranges. Ribosomal was K02860..K02899 ∪ K02950..K02998 (89 KOs, 83 in panel). tRNA synthetase was K01866..K01890 (25 KOs, 20 in panel). RNAP core was K03040, K03043 and K03046 (3 KOs, all in panel). Positive controls were unchanged. NB09c reused NB09b's per-KO Sankoff scores and recomputed Cohen's d. Six of nine strict pairs passed d ≥ 0.3 with a CI lower bound above 0. [src: gene_function_ecological_agora] Values below are Cohen's d, 95% CI and one-sided MW p.

- pos_crispr_cas vs neg_trna_synth_strict (6 vs 20): +3.558, [+2.93, +21.53], 4×10⁻⁶. Pass. [src: gene_function_ecological_agora]
- pos_crispr_cas vs neg_rnap_core_strict (6 vs 3): +1.905, [+1.47, +11.88], 0.012. Pass. [src: gene_function_ecological_agora]
- pos_betalac vs neg_trna_synth_strict (110 vs 20): +0.812, [+0.72, +0.95], <10⁻¹⁵. Pass. [src: gene_function_ecological_agora]
- pos_betalac vs neg_rnap_core_strict (110 vs 3): +0.753, [+0.67, +0.86], 0.0017. Pass. [src: gene_function_ecological_agora]
- pos_tcs_hk vs neg_trna_synth_strict (310 vs 20): +0.690, [+0.60, +0.88], <10⁻¹⁵. Pass. [src: gene_function_ecological_agora]
- pos_tcs_hk vs neg_rnap_core_strict (310 vs 3): +0.665, [+0.58, +0.85], 0.0015. Pass. [src: gene_function_ecological_agora]
- pos_betalac vs neg_ribosomal_strict (110 vs 83): −0.836, [−1.17, −0.52], 0.87. Fail. [src: gene_function_ecological_agora]
- pos_crispr_cas vs neg_ribosomal_strict (6 vs 83): −0.919, [−1.15, −0.66], 0.71. Fail. [src: gene_function_ecological_agora]
- pos_tcs_hk vs neg_ribosomal_strict (310 vs 83): −1.705, [−2.15, −1.33], 0.96. Fail. [src: gene_function_ecological_agora]

neg_trna_synth_strict had median Sankoff/n_present 0.032 and median n_present_leaves 18,917. neg_rnap_core_strict had 0.073 and 18,758. neg_ribosomal_strict had median 18.83 (q25 = 0.11, q75 = 23.13, bimodal) and median n_present_leaves 13. The report concludes that tRNA synthetase and RNAP core are clean universal housekeeping, while about half of the 83 strict ribosomal KOs are universal and half clade-restricted. It attributes the ribosomal failure to the range being a pre-2000 KEGG-numbering approximation that mixes universal ribosomal proteins with accessory variants. [src: gene_function_ecological_agora]

### Verdict and commitments

Cohen's d rose from 0.146 (UniRef50, NB08c, positives versus all housekeeping) to 0.665–3.558 (KO, NB09c, best pairs). The report calls this a 4–25× amplification depending on positive class. It concludes that the substrate-hierarchy claim survives at KO resolution and that the full Phase 2 atlas can proceed. The switch from marginal to pass was a one-hour diagnostic that reused NB09b's per-KO scores. [src: gene_function_ecological_agora]

A new commitment, M21 (plan v2.8), initially restricted M18-style validation and any d-based metric in Phase 2/3 to tRNA-synth and RNAP core as canonical housekeeping. Ribosomal controls are reported as informational only. This broke plan v2.7's methodology freeze, which the report says had pre-authorized such an explicit revision. [src: gene_function_ecological_agora]

A later commitment, M23 (plan v2.10), narrowed M21. It requires n_neg ≥ 20 for primary hypothesis tests. Comparisons against neg_rnap_core_strict (n=3) and the excluded ribosomal class therefore become informational only. neg_trna_synth_strict (n=20) is the load-bearing housekeeping control. The three PASS pairs against tRNA-synth survive M23 with stable estimates. [src: gene_function_ecological_agora]

### Caveats

- Description-based class detection that was mostly clean at UniRef50 did not survive KO aggregation, because the 50% majority-vote threshold admits accessory members of a class. [src: gene_function_ecological_agora]
- The report recommends KEGG's modern bacterial ribosomal-protein KO list, or reliance on tRNA-synth and RNAP core only (the M21 path), rather than the approximate ribosomal range. [src: gene_function_ecological_agora]

## Full-tree KO atlas, Producer × Participation classes and sanity-rail validation

The full-tree KO atlas ran on 18,989 species × 13,062 KOs and produced Producer × Participation classes for clade × KO tuples. The same run repeated the substrate-hierarchy sanity rail at full scale, and it reproduced the earlier panel-subset result. The report also says the pre-registered hypotheses had not yet been tested at this milestone. [src: gene_function_ecological_agora]

### Atlas substrate

NB10 (full KO atlas) and NB10b (M22 recipient-rank gain attribution) ran on 18,989 species × 13,062 KOs. NB10 materialized 28,008,764 species–KO presence rows from MinIO. It generated 13,739,162 rank–clade–KO producer/consumer scores across 5 ranks, from genus to phylum. It identified 17,073,194 Sankoff parsimony gain events on the GTDB-r214 tree using M16. The tree had 18,988 internal nodes, and the atlas parquet occupied 94.7 MB locally. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]] for the method.

### Producer × Participation classes

The report concludes that the four-quadrant structure exists at full GTDB scale and that the methodology can produce defensible scores at that resolution. [src: gene_function_ecological_agora] Deep-rank clade × KO tuples fell into these classes:

| Class | Tuples | Description |
|---|---|---|
| Stable | 11,829,746 | low producer + low participation [src: gene_function_ecological_agora] |
| Innovator-Isolated | 803,196 | high producer + low participation [src: gene_function_ecological_agora] |
| Sink/Broker-Exchange | 741,587 | low producer + high participation [src: gene_function_ecological_agora] |
| Innovator-Exchange | 50,026 | high producer + high participation (rare; the v2 plan's hardest call) [src: gene_function_ecological_agora] |
| insufficient_data | 314,607 | n_clades_with too low for consumer null [src: gene_function_ecological_agora] |

The report states the same cross-classification as 803K Innovator-Isolated, 50K Innovator-Exchange and 742K Sink/Broker-Exchange tuples. Innovator-Exchange makes up 0.36% of scored tuples. The report calls it the methodology's hardest defensible call without donor inference. It says this rarity shows where to focus the Phase 3 architectural deep-dive. [src: gene_function_ecological_agora]

### M21 sanity rail at full atlas scale

The M18 amplification gate from the NB09c panel subset reproduces at full atlas scale. The report's NB09 section describes that local control-panel subset as a 2.69 MB file. All 6 of 6 strict pairs pass Cohen's d ≥ 0.3 with a 95% bootstrap CI lower bound above 0. [src: gene_function_ecological_agora] The pairs are:

| Pair | n_pos | n_neg | Cohen's d | CI |
|---|---|---|---|---|
| pos_crispr_cas vs neg_trna_synth_strict | 6 | 21 | 2.504 | [1.31, 16.16] [src: gene_function_ecological_agora] |
| pos_crispr_cas vs neg_rnap_core_strict | 6 | 3 | 1.905 | [1.55, 11.58] [src: gene_function_ecological_agora] |
| pos_betalac vs neg_trna_synth_strict | 110 | 21 | 0.792 | [0.68, 0.90] [src: gene_function_ecological_agora] |
| pos_betalac vs neg_rnap_core_strict | 110 | 3 | 0.753 | [0.66, 0.86] [src: gene_function_ecological_agora] |
| pos_tcs_hk vs neg_trna_synth_strict | 310 | 21 | 0.647 | [0.54, 0.80] [src: gene_function_ecological_agora] |
| pos_tcs_hk vs neg_rnap_core_strict | 310 | 3 | 0.665 | [0.58, 0.82] [src: gene_function_ecological_agora] |

Several d values resemble the NB09c panel-only test, but the CRISPR-Cas versus tRNA-synth estimate changed substantially. NB09c's best d was 3.558 with n_pos = 6 and n_neg = 20, against 2.504 here with n_neg = 21. The report attributes the drift to slightly different sample composition. The report states that the substrate-hierarchy claim is reconfirmed at full atlas scale. [src: gene_function_ecological_agora]

The report compares the two validations directly. NB09c on the panel subset had 6/9 strict pairs pass at d ≥ 0.3, with best d = 3.56. The NB10 full-atlas rail had 6/6 pass, with best d = 2.50. [src: gene_function_ecological_agora]

### Limitations stated for this phase

- The pre-registered hypotheses were not yet tested. NB10/NB10b deliver the atlas methodology and substrate. NB11 (regulatory-vs-metabolic Tier-1) and NB12 (Mycobacteriota mycolic-acid) test the actual research-plan hypotheses. [src: gene_function_ecological_agora] The report treats the atlas-as-deliverable interpretation as independent of those tests' outcomes. [src: gene_function_ecological_agora]
- The ribosomal class is documented as contaminated. The strict range K02860-K02899 + K02950-K02998 is bimodal, with q25=0.11 and median=18.83 on Sankoff/n_present. It mixes universal r-proteins with clade-restricted accessory variants. [src: gene_function_ecological_agora] M21 binds canonical clean housekeeping to tRNA-synth plus RNAP core only, and reports ribosomal results as informational only. [src: gene_function_ecological_agora] See [[entities/ribosomal-protein-families]].
- AMR is excluded from the positive-control panel under M17. The bakta_amr substrate is Pseudomonadota-biased, with 49% of AMR UniRefs more than 50% Pseudomonadota in NB08c Diagnostic D. [src: gene_function_ecological_agora]
- Phylogenetic non-independence is only partly addressed. KO aggregation collapses intra-Pfam-family UniRef duplication, and M19 cluster-bootstrap CIs handle function-class-level Cohen's d. Tuple-level CIs per clade × KO would need more bootstrap work and are deferred. [src: gene_function_ecological_agora]
- At NB10/NB10b, atlas-level D2 annotation-density residualization was still pending. Per-genome annotated_fraction was stored but not regressed out per (rank × KO) score. The report assigned closure to P4-D5, and the P4-D5 section later reports the residualization complete, with all headline findings surviving and all hypothesis verdicts preserved. [src: gene_function_ecological_agora]
- CPR / DPANN underrepresentation is acknowledged, and D3 effective-N reporting flags it per phase. [src: gene_function_ecological_agora]

## Recipient-rank acquisition-depth attribution across the GTDB tree

The report tags about 17M gain events in the GTDB KO atlas by the rank of the last common ancestor (LCA) of the recipient leaves. This gives each function class an acquisition-depth distribution across the GTDB tree. [src: gene_function_ecological_agora] In the report's final synthesis, the recent-to-ancient ratio is itself a function-class signature: CRISPR-Cas is 24.5× and housekeeping is ~1× (recent ≈ ancient, vertical inheritance dominant). [src: gene_function_ecological_agora] The class profiles and ratios below are the Phase 2 values. They do not match the final-synthesis housekeeping figure of ~1×. In the Phase 2 profiles, every class listed has more recent than ancient gains, and the housekeeping tRNA-synthetase class has the lowest ratio. The method attributes recipients and depth, not donors. [src: gene_function_ecological_agora]

### Acquisition-depth distributions by class (Phase 2 values)

The table gives percentages in five depth bins: recent (genus-level), older_recent, mid, older and ancient (phylum-or-above). [src: gene_function_ecological_agora] CRISPR-Cas is the most recent-skewed class. The tRNA-synthetase class is the flattest.

| Class | Gains | Recent | Older_recent | Mid | Older | Ancient |
|---|---|---|---|---|---|---|
| pos_crispr_cas | 20,898 | 58.7 | 27.6 | 7.0 | 4.3 | 2.4 [src: gene_function_ecological_agora] |
| pos_tcs_hk | 518,106 | 45.1 | 32.9 | 10.6 | 7.0 | 4.4 [src: gene_function_ecological_agora] |
| pos_betalac | 139,000 | 44.2 | 32.7 | 10.7 | 7.5 | 4.9 [src: gene_function_ecological_agora] |
| neg_ribosomal_strict | 79,168 | 38.9 | 33.3 | 12.4 | 9.1 | 6.3 [src: gene_function_ecological_agora] |
| neg_rnap_core_strict | 4,086 | 38.5 | 34.2 | 12.2 | 9.0 | 6.0 [src: gene_function_ecological_agora] |
| neg_trna_synth_strict | 15,060 | 24.7 | 31.8 | 17.5 | 15.2 | 10.7 [src: gene_function_ecological_agora] |

(TCS = two-component system; HK = histidine kinase.)

### Recent-to-ancient ratios (Phase 2 values)

The report summarizes each class as recent% divided by ancient%:

- CRISPR-Cas: 58.7 / 2.4 = 24.5, highly recent-skewed and consistent with documented HGT activity (HGT = horizontal gene transfer). [src: gene_function_ecological_agora]
- TCS HK: 45.1 / 4.4 = 10.3. [src: gene_function_ecological_agora]
- β-lactamase: 44.2 / 4.9 = 9.0. [src: gene_function_ecological_agora]
- Ribosomal: 38.9 / 6.3 = 6.2, mixed, as expected for the contaminated strict-K range. [src: gene_function_ecological_agora] A later summary gives 6.2-6.3×. [src: gene_function_ecological_agora]
- RNAP core: 38.5 / 6.0 = 6.4. [src: gene_function_ecological_agora]
- tRNA-synthetase: 24.7 / 10.7 = 2.3, the most ancient-skewed class and consistent with universal vertical inheritance. [src: gene_function_ecological_agora]

The report says this is M22 doing what it was designed to do. M22 separates recent acquisition from ancient inheritance per clade × function-class across the full GTDB tree. AMR appears as `info_amr` (54.8% recent, 4.1% ancient) for transparency and is not load-bearing. [src: gene_function_ecological_agora]

### Relation to the literature

The report says its signatures align with established HGT literature and operationalize it as a per-class statistic at GTDB scale. [src: gene_function_ecological_agora]

- **HGT-active classes.** Recent-skewed gains align with Smillie et al. 2011 (within-phylum HGT in the human gut microbiome) and Forsberg et al. 2012 (cross-phylum AMR resistome, β-lactamase spread in soil and clinical lineages). [src: gene_function_ecological_agora] Bonomo (2017) documents cross-phylum spread of TEM, CTX-M, NDM and OXA-48. The report treats the pos_betalac signature (n=139,000 gain events) as the GTDB-scale instance of that pattern. [src: gene_function_ecological_agora]
- **CRISPR-Cas.** The recent skew aligns with Metcalf et al. 2014 on cross-tree-of-life HGT of class-I systems. The report reads it as dispersal mainly via mobile-element-borne transfers in the recent past. [src: gene_function_ecological_agora] See [[entities/crispr-cas]].
- **TCS HK.** The skew is consistent with Alm 2006, who found TCS HK abundance correlates with recent-LSE fraction (r = 0.74 in a 207-genome substrate). [src: gene_function_ecological_agora] At the Phase 2 milestone the report deferred explicit reproduction of r ≈ 0.74 to Phase 4 (P4-D3). [src: gene_function_ecological_agora] P4-D3 later reported r ≈ 0.74 as NOT REPRODUCED at full GTDB scale. Correlations were r=0.10–0.29 across four framings (n=18,989) and were statistically significant but biologically modest. [src: gene_function_ecological_agora]
- **Housekeeping.** The tRNA-synthetase signature extends Phillips et al. 2012, who found low paralogy in bacterial ribosomal proteins from dosage balance (geometric mean 1.02 paralogs vs 1.63 for other universal genes). [src: gene_function_ecological_agora] The report reads its result as extending low paralogy under dosage constraint to low recent acquisition under dosage constraint, both from the same selective regime. [src: gene_function_ecological_agora] See [[concepts/paralog-expansion-and-gene-copy-number-constraint]].

### Method precedent and framework

GTDB-scale [[entities/sankoff-parsimony]] follows Mirkin et al. 2003 and Csurös 2010, who used parsimony as an HGT proxy where full DTL reconciliation (AleRax, ALE, Notung) is infeasible. M22 assigns each parsimony gain to the rank-LCA of its descendant leaves. The report calls this the same level of phylogenetic-origin claim as Alm 2006's lineage-specific-expansion analysis. The Producer × Participation four-quadrant framework is the project's own construction, per the M14 correction in DESIGN_NOTES v2.4. Its closest literature analog is Puigbò et al. 2010's tree-versus-net decomposition. [src: gene_function_ecological_agora]

### Claimed novelty

The atlas provides 13.7 M (rank × clade × KO) producer/participation scores and 17 M gain events with recipient-rank and depth-bin attribution. Earlier work was clade-restricted (Smillie 2011, 1,093 gut-microbiome genomes) or function-class-restricted (Forsberg 2012, the AMR resistome). The report claims the Phase 2 atlas is the first full-bacterial-tree-scale, all-KO-spanning, depth-resolved acquisition map under a unified methodology. [src: gene_function_ecological_agora]

### Limits

M22 reports the rank-LCA of leaves under each gain event, which is where the gain landed and not who donated it. Deep-rank donor inference is constrained because composition signal degrades for events older than ~10–100 Myr, and per-family DTL reconciliation is infeasible at GTDB scale. [src: gene_function_ecological_agora]

## Execution pattern for long-running notebook jobs

Two notebooks in this report, NB10 and NB10b, needed several execution attempts because long-running Python processes on the project's JupyterHub instance were killed silently. The report gives an execution pattern that worked and recommends it for later phases. The evidence is the report's operational note from these runs. The note offers a consistent-with explanation, not a diagnosis. [src: gene_function_ecological_agora]

### The failure mode

Long-running Python processes on this JupyterHub instance were killed silently after about 17–25 minutes of execution. No error message appeared, and the process simply disappeared between a print and the next operation. [src: gene_function_ecological_agora]

The report says the kill is consistent with cluster scheduler or session timeout behavior and not with code errors. Its support is that the inline 5-rank loop runs in 13 s, and the problem appears only inside long-running sessions. [src: gene_function_ecological_agora] See also [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

### The pattern that worked

The report lists four practices.

- **Run plain scripts.** Bypass `jupyter nbconvert --execute`. Convert the notebook to a plain `.py` script and run it with `nohup python3 -u script.py`. This removes ipykernel buffering and gives predictable backgrounding. [src: gene_function_ecological_agora]
- **Checkpoint often.** Save intermediates after each major stage: the producer null, the Sankoff step and the attribution loop. Use direct `pd.to_parquet`, not wrapper functions that do reconstruction. [src: gene_function_ecological_agora] For the Sankoff step, see [[entities/sankoff-parsimony]].
- **Write recovery scripts.** These load the intermediates and finish the remaining stages, so recovery is per stage and the heavy computation is not repeated. NB10 finalize and NB10b finalize2 are the templates. [src: gene_function_ecological_agora]
- **Write the smallest files first.** The kill threshold seems to fire mid-write on the largest parquet file. TSVs and summaries should therefore be saved before large outputs. [src: gene_function_ecological_agora]

### Recommendation

The report says this pattern adds operational complexity but is reliable. It states that Phase 2 NB11/NB12 and all of Phase 3/4 should follow the same script-with-checkpoints architecture. [src: gene_function_ecological_agora]

## Phase 2 closure synthesis and literature framing

The Phase 2 closure synthesis (v2.2, 2026-04-27, Pass-2 literature framing) places the NB12 and NB11 results in the literature and names the follow-up work. The report reads the NB12 Mycobacteriaceae mycolic-acid Innovator-Isolated phenotype as consistent with established mycolic-acid biology. It treats NB11 as a falsification of the strong-form asymmetry prior and states several limits on both notebooks. All Phase 2 tests use atlas-derived scores. [src: gene_function_ecological_agora]

### Literature framing of NB12 (mycolic acids)

The report cites Marrakchi et al. (2014) for mycolic acids as major, specific lipid components of the mycobacterial cell envelope, essential for the survival of members of the genus Mycobacterium. It adds that mycolic-acid intermediates need host enzymatic context, the mAGP complex, to be incorporated into the envelope. [src: gene_function_ecological_agora] From this it draws a mechanistic basis for two NB12 M22 results.

- **Zero ancient gains.** Cross-phylum acquisition would disrupt cell-envelope integrity, so none is possible. [src: gene_function_ecological_agora]
- **79.87% recent gains.** Paralog expansion within Mycobacteriaceae produces variant mycolic-acid synthesis genes adapted to mycobacterial-specific envelope chemistry. [src: gene_function_ecological_agora] The *M. tuberculosis* PE/PPE family is the example given. [src: gene_function_ecological_agora]

The report calls the literature the mechanistic prediction. It calls the atlas the quantitative phylogenomic confirmation at GTDB scale: 459 Mycobacteriaceae species × 715 mycolic-acid candidate KOs × Sankoff parsimony attribution. [src: gene_function_ecological_agora] See [[entities/mycobacteriaceae]] and [[entities/sankoff-parsimony]].

The report also links the result to Alm 2006. Mycobacteriaceae × mycolic-acid is not what Alm tested, because that study used HPK count versus LSE fraction across 207 genomes broadly. The report still calls the two results biologically consistent. Both show paralog expansion detectable as a clade-level signature in specific function classes. [src: gene_function_ecological_agora]

### NB11 and the regulatory-versus-metabolic prior

The report says NB11's H1 REFRAMED verdict is itself a finding. It falsifies the strong-form regulatory-versus-metabolic asymmetry prior at GTDB scale and at the pre-registered d ≥ 0.3 threshold. NB11 effect sizes (d=0.14-0.21) are statistically significant but biologically small, within the range Cohen 1988 calls "small". The report therefore frames the H0-atlas fallback as correct. The small signals are descriptive and are not evidence for strong-form asymmetry. [src: gene_function_ecological_agora] See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

One new observation came out of NB11. Mixed-category KOs, which participate in both regulatory and metabolic pathways, show 2× the Innovator-Exchange rate of pure categories (0.57% vs 0.27% / 0.28%). The report treats this as hypothesis-generating. It asks whether KOs at the regulatory/metabolic interface have distinct architectural diversity that drives their elevated exchange rate. [src: gene_function_ecological_agora]

### Limits stated on the results

- At order rank, NB12 producer Cohen's d is 0.288, just under the 0.3 threshold. The test passes through the producer_high, consumer_low and Bonferroni-significant criteria. The strict d ≥ 0.3 criterion is met cleanly only at family rank. [src: gene_function_ecological_agora]
- The report therefore offers a more conservative reading. The Innovator-Isolated signature is strongest at family rank (Mycobacteriaceae) and weaker but directionally consistent at order rank (Mycobacteriales). [src: gene_function_ecological_agora]
- The 715-KO NB12 candidate set is broader than the strict mycolic-acid pathway. It includes general fatty-acid biosynthesis (ko00061, ko00071, ko01040), so the test is somewhat conservative. [src: gene_function_ecological_agora]
- A strict set of curated mycolic-acid-specific KEGG-KOs (n=11) would amplify the signal but at very small sample size. The 715-KO pool balances signal and sample size. [src: gene_function_ecological_agora]
- All Phase 2 tests use atlas-derived scores. Tests against independent experimental HGT (horizontal gene transfer) datasets are deferred to Phase 4. [src: gene_function_ecological_agora]

### Planned follow-up

- **NB13–NB16 Phase 3 architectural deep-dive.** It tests the Cyanobacteria × PSII (photosystem II) Broker hypothesis at genus rank with composition-based donor inference. [src: gene_function_ecological_agora] The candidate KOs come from Phase 2 with strong Producer × Participation signal and ≥2 distinct Pfam architectures. Open / Broker / Sink / Closed labels are applied at genus rank only. [src: gene_function_ecological_agora]
- **Mixed-category follow-up.** It asks whether pathway-overlap KOs with elevated Innovator-Exchange rates are structurally distinct, for example multidomain proteins with both regulatory and catalytic domains. [src: gene_function_ecological_agora]
- **NB12 candidate KO refinement.** It applies the Pfam architectural lens to the 67 Mycobacteriaceae × mycolic Innovator-Isolated tuples to find the most lineage-specific mycolic-acid-related architectures. [src: gene_function_ecological_agora]
- **Phase 4 P4-D1.** It cross-references NB12 tuples against Mycobacteriaceae soil, animal-host and clinical metadata. The aim is to test whether within-clade paralog expansion correlates with niche-specific phenotype. [src: gene_function_ecological_agora] The motivation is the well-documented niche divergence among *M. tuberculosis*, *M. avium*, *M. smegmatis* and environmental species. [src: gene_function_ecological_agora]
- **Phase 4 P4-D3.** It runs the explicit computation to reproduce Alm r ≈ 0.74. [src: gene_function_ecological_agora]

### Overall conclusion

The closure synthesis substantiates the v2.9 strategic reframe. The atlas centerpiece, innovation plus acquisition-depth anchored to clade phylogeny, is what is delivering scientifically. [src: gene_function_ecological_agora] See [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

## Annotation-density residualization of headline findings

The P4-D5 analysis re-tested the report's headline findings after regressing annotation density and other per-clade covariates out of the producer and consumer scores. All hypothesis verdicts survived. The evidence is one residualization run over per-clade aggregates, applied to the NB11, NB12 and NB16 tests. [src: gene_function_ecological_agora]

### Method and covariate fit

D2 annotation-density adjustment had been specified in plan v1 and v2 as regressing per-genome annotated fraction out as a nuisance covariate, but it was deferred several times across phases before P4-D5. P4-D5 regressed four per-clade aggregate covariates against producer_z and consumer_z separately with ordinary least squares (OLS). The covariates were clade size, mean annotated fraction, mean GC% and mean genome size. It then computed residuals and re-ran the NB11, NB12 and NB16 hypothesis tests on the residualized scores. [src: gene_function_ecological_agora]

Producer R² was 0.000, and producer_z was uncorrelated with all 4 covariates. The report attributes this to the within-rank null model behind producer_z, which already absorbs prevalence and clade-size effects, so residualization has no purchase on producer scores. [src: gene_function_ecological_agora]

Consumer R² was 0.053, which the report calls small but non-zero. [src: gene_function_ecological_agora] The consumer model coefficients on the z-scaled covariates were:

- mean_annotated_fraction_z = −1.27: higher-annotated clades have more-negative consumer_z, consistent with fewer "missing" KOs at higher annotation density. [src: gene_function_ecological_agora]
- clade_size_z = +1.13: larger clades have less-negative consumer_z. [src: gene_function_ecological_agora]
- mean_genome_size_z = −0.49. [src: gene_function_ecological_agora]
- mean_gc_z = −0.05. [src: gene_function_ecological_agora]

### Headline tests before and after residualization

Producer-side effect sizes were unchanged by residualization. Consumer-side effects changed little. The largest absolute change was the NB16 consumer-side effect, +0.70 → +0.63, and the NB12 family-rank consumer-side effect fell from −0.19 to −0.16. Every residualized test except the NB11 producer comparison (residualized p = 0.69) has a residualized p-value of 2.3×10⁻⁵ or smaller. [src: gene_function_ecological_agora]

| Test | Raw Cohen's d | Residualized d | Residualized p |
|---|---|---|---|
| NB11 regulatory vs metabolic, producer_z | +0.06 | +0.06 | 0.69 [src: gene_function_ecological_agora] |
| NB11 regulatory vs metabolic, consumer_z | −0.21 | −0.21 | <10⁻¹⁰ [src: gene_function_ecological_agora] |
| NB12 Mycobacteriaceae × mycolic family, producer_z | +0.31 | +0.31 | 2×10⁻⁶ [src: gene_function_ecological_agora] |
| NB12 Mycobacteriaceae × mycolic family, consumer_z | −0.19 | −0.16 | 1.6×10⁻⁵ [src: gene_function_ecological_agora] |
| NB12 Mycobacteriales × mycolic order, producer_z | +0.29 | +0.29 | 5×10⁻⁶ [src: gene_function_ecological_agora] |
| NB12 Mycobacteriales × mycolic order, consumer_z | −0.29 | −0.28 | <10⁻¹⁰ [src: gene_function_ecological_agora] |
| NB16 Cyanobacteriia × PSII (photosystem II), class rank, producer_z | +1.50 | +1.50 | 2.1×10⁻⁵ [src: gene_function_ecological_agora] |
| NB16 Cyanobacteriia × PSII, class rank, consumer_z | +0.70 | +0.63 | 2.3×10⁻⁵ [src: gene_function_ecological_agora] |

The report names the NB12 family-rank consumer-side effect, d −0.19 → −0.16, as the largest attenuation, about 16% relative attenuation, and it stayed significant. [src: gene_function_ecological_agora]

### Verdicts

Direction and significance were preserved for all three headline verdicts. NB11 stayed H1 REFRAMED, with consumer-side d −0.21 in the complexity-hypothesis direction. NB12 stayed H1 SUPPORTED for Mycobacteriaceae × mycolic acid, as Innovator-Isolated. NB16 stayed H1 SUPPORTED at class rank for Cyanobacteria × PSII, as Innovator-Exchange. [src: gene_function_ecological_agora] See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]], [[entities/mycobacteriaceae]] and [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]] for the wider context.

### Outputs

P4-D5 produced a residualized atlas of 13.7M rows, a diagnostics file, a hypothesis replication table and a residualization-panel figure. [src: gene_function_ecological_agora]

## Pangenome openness versus recent acquisition

Phase 4 deliverable P4-D4 asked whether species pangenome openness tracks genus-level recent acquisition of KOs (M22 recent-rank gains), as an independent cross-check of M22. The atlas-wide answer is a null: openness did not correlate with recent gains across 894 genera. The report concludes that the two measure distinct phenomena, so openness does not validate M22. The two clade-targeted tests are positive but underpowered. [src: gene_function_ecological_agora]

### Design and substrate

P4-D4 cross-correlates per-species pangenome openness (1 − no_core/no_gene_clusters, from motupan output in `kbase_ke_pangenome.pangenome`) with M22 recent-rank gain attribution per genus. It was designed as an independent-substrate cross-validation of M22. [src: gene_function_ecological_agora]

The substrate narrowed in steps:
- 18,989 P1B-qualified species representatives gave 10,856 with no_genomes ≥ 3, the multi-genome pangenome substrate. [src: gene_function_ecological_agora]
- 3,539 genera had at least one multi-genome species, and 894 had ≥3 multi-genome species (the T1 substrate). [src: gene_function_ecological_agora]
- The gain side used 7.95M M22 recent-rank gain events with depth_bin = 'recent' and non-null recipient_genus. [src: gene_function_ecological_agora]

### Results

All three atlas-wide comparisons (T1 overall, T2 regulatory-only and T2 metabolic-only) were null across 894 genera. The two targeted clade tests had positive point estimates, but their confidence intervals (CI) include zero.
- T1, atlas-wide openness vs log(recent gains), 894 genera: Pearson r = +0.017, Spearman r = −0.011, 95% CI (−0.08, +0.06); null. [src: gene_function_ecological_agora]
- T2, regulatory KOs only, n = 894: Pearson r = +0.023, Spearman r = −0.013, 95% CI (−0.08, +0.05); null. [src: gene_function_ecological_agora]
- T2, metabolic KOs only, n = 894: Pearson r = +0.010, Spearman r = −0.017, 95% CI (−0.08, +0.05); null. [src: gene_function_ecological_agora]
- T3a, Mycobacteriaceae × mycolic, n = 10: Pearson r = +0.46, Spearman r = +0.41, 95% CI (−0.43, +0.86); directional, underpowered. [src: gene_function_ecological_agora]
- T3b, Cyanobacteriia × PSII (photosystem II), n = 83: Pearson r = +0.11, Spearman r = +0.12, 95% CI (−0.10, +0.34); directional, underpowered. [src: gene_function_ecological_agora]

The report regards both targeted directions as consistent with the NB12/NB16 verdicts. It notes that neither test has the genus-count substrate to lift the CI off zero. Multi-genome species coverage limits these tests: 289 species across 10 genera in Mycobacteriaceae and 185 species across 83 genera in Cyanobacteriia. [src: gene_function_ecological_agora] See [[entities/mycobacteriaceae]] and [[concepts/pangenome-openness-and-its-correlates]].

### Interpretation: distinct phenomena

M22 recent-rank gains are between-species KO presence/absence transitions inferred by Sankoff parsimony across GTDB species representatives. A recent gain is a KO acquired by one species but absent in its sister species. Pangenome openness is within-species genome-set diversity, the fraction of non-core gene clusters across assemblies of one species. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]].

The report reads these as independent phenomena. A genus can show frequent between-species KO turnover while each species has a compact pangenome. A species can have a very open pangenome yet few M22-recent gains, because its representative shares most KOs with sister-species representatives. [src: gene_function_ecological_agora]

The report therefore concludes that openness is not a valid cross-substrate validation of M22. P4-D4 assumed the two would correlate, and they did not. The null clarifies that M22 detects lineage-level, between-species gain attribution, not within-species strain diversity. [src: gene_function_ecological_agora]

### Implications

No headline verdict changes: NB11 H1 stays REFRAMED, and NB12 H1 and NB16 H1 stay SUPPORTED. P4-D4 did not provide cross-substrate validation of M22. [src: gene_function_ecological_agora] At the time of P4-D4, the report named P4-D1 phenotype/ecology grounding as the remaining Phase 4 route, to test whether high recent acquisition in a function class correlates with the expected biomes or phenotypes. [src: gene_function_ecological_agora] The report's P4-D1 deliverable section later completed that route, so it is no longer prospective. See [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures]].

Outputs cover 3,539 genera for per-genus openness and 894 solid-substrate genera for the openness-versus-acquisition table, plus a diagnostics file. [src: gene_function_ecological_agora]

## Biome, phenotype and environmental-cluster grounding of atlas findings

The report's Phase 4 deliverable P4-D1 asked whether its pre-registered atlas findings hold up against independent ecological and phenotypic data. All three findings (NB12 mycolic-acid Innovator-Isolated, NB16 PSII (photosystem II) Innovator-Exchange and Phase 1B Bacteroidota PUL) ground in expected biomes at p < 10⁻¹¹. BacDive phenotype anchors confirm two of the three, and AlphaEarth environmental-cluster concentration confirms all three. Soil enrichment in Mycobacteriaceae was not found, and Cyanobacteriia could not be anchored with BacDive because only 4 species have records. [src: gene_function_ecological_agora] See [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures]] for the wider concept.

P4-D1 uses three independent substrates inside the KBase Data Lakehouse. The report says the newly audited `ncbi_env` and AlphaEarth embeddings, plus `kescience_mgnify` (28.4% biome coverage), give richer environmental annotation than its earlier plan suggested. It had proposed testing whether non-Cyanobacteria PSII recipients overlap photic ecosystems. [src: gene_function_ecological_agora]

### Biome enrichment (NB23)

NB23 joined biome assignments to 18,989 P1B species representatives, with MGnify first, ENVO second and isolation_source third. It ran one-sided Fisher's exact tests of clade enrichment against the atlas distribution. [src: gene_function_ecological_agora]

| Hypothesis | Clade (n) | Biome | Clade | Atlas | Fold | Fisher p | Tag |
|---|---|---|---|---|---|---|---|
| H1 NB16 PSII | Cyanobacteriia (309) | photic aquatic (marine + freshwater) | 63.8% | 23.0% | 2.77× | < 10⁻⁵² | [src: gene_function_ecological_agora] |
| H1 narrower | Cyanobacteriia (309) | marine | 35.3% | 15.1% | 2.33× | < 10⁻¹⁸ | [src: gene_function_ecological_agora] |
| H2 NB12 | Mycobacteriaceae (459) | host-pathogen | 16.6% | 2.1% | 7.88× | < 10⁻⁴⁵ | [src: gene_function_ecological_agora] |
| H2 narrower | Mycobacteriaceae (459) | soil | 12.9% | 14.5% | 0.88× | 0.87, not enriched | [src: gene_function_ecological_agora] |
| H2 combined | Mycobacteriaceae (459) | soil or host-pathogen | 29.0% | 16.4% | 1.76× | < 10⁻¹¹ | [src: gene_function_ecological_agora] |
| H3 Phase 1B PUL | Bacteroidota (2,581) | gut/rumen | 36.1% | 25.8% | 1.40× | < 10⁻³⁵ | [src: gene_function_ecological_agora] |

For [[entities/mycobacteriaceae]], the MGnify breakdown shows 53 human-skin, 16 human-vaginal, 15 human-gut and 11 chicken-gut species. The report treats the 7.88× host-pathogen enrichment as the clean anchor and attributes the failed soil enrichment to a clinical-isolate skew among the species representatives. It reads this as a refinement: the NB12 signature is concentrated in host-pathogen-niche mycobacteria, not soil mycobacteria. [src: gene_function_ecological_agora]

A phylum-level sanity check matched established ecology, according to the report: Cyanobacteriota 33.2% marine, Bacillota_A (Clostridia) 81.0% gut/rumen, Bacteroidota 36.1% gut/rumen, Verrucomicrobiota 65.6% photic, Planctomycetota 38.7% marine, Chloroflexota 47.0% photic. [src: gene_function_ecological_agora]

### BacDive phenotype anchoring (NB24)

[[entities/bacdive]] matched 6,066 P1B species representatives (32%, via a GCF→GCA fallback), and NB24 tabulated their phenotypes per focal clade. Mycobacteriaceae (n=318 BacDive species) and Bacteroidota (n=577) both showed profiles the report calls consistent with their known biology. [src: gene_function_ecological_agora]

For Mycobacteriaceae, Gram stain was positive 171 / negative 1, 194/216 records (95%) were rod-shaped and 195/196 (99%) were non-motile. 89.4% were aerobic-leaning: aerobe 40.9%, obligate aerobe 31.1%, microaerophile 17.4%. Catalase (EC 1.11.1.6) appeared 317 times, read as an aerobic marker. Top compounds tested were nitrate (552), sucrose (351), maltose (279), urea (251) and glycogen (241). [src: gene_function_ecological_agora]

For [[entities/bacteroidota]], Gram stain was negative 339 / positive 4, 344 records were rod-shaped and 78% were non-motile. 33.2% were anaerobes against 22.0% atlas-wide (1.5× enriched, despite type-strain culture bias toward aerobes), and 48.7% were aerobes. Utilization of maltose (230+), raffinose (155+), esculin (228+), cellobiose, glucose and lactose is, per the report, the strongest available BacDive anchor for the Phase 1B PUL finding. Top enzymes were leucyl-aminopeptidase (415), β-galactosidase (391), α-galactosidase (340), β-glucosidase (339) and β-N-acetylhexosaminidase (299), a profile the report calls consistent with PUL. [src: gene_function_ecological_agora]

Cyanobacteriia have BacDive coverage of only n=4 species, so phenotype anchoring is not feasible. Their anchoring rests on biome association (p < 10⁻⁵²) and environmental-cluster concentration. [src: gene_function_ecological_agora]

### AlphaEarth environmental clusters (NB25)

NB25 used k-means to group P1B species, using 64-dimension AlphaEarth embeddings, into k=10 environmental clusters. The report's final data catalog lists 5,157 rows for this clustering (p4d1_alphaearth_clusters.tsv). Cluster 0 (n=818) is marine, sponge tissue and hypoxic seawater. Cluster 4 (n=328) is sheep-rumen, stool and rumen. The table gives mean recent-gain counts per species (KOs) for six clusters. Mixed-biome clusters 5 and 8 carry the highest density, and hypersaline cluster 6 the lowest. [src: gene_function_ecological_agora]

| Cluster | n | Environment | Regulatory | Metabolic | Mixed | Tag |
|---|---|---|---|---|---|---|
| 5 | not given | mouse-gut + marine + acid mine drainage | 3,178 | 10,891 | 6,418 | [src: gene_function_ecological_agora] |
| 8 | not given | marine + human-gut + soil | 3,091 | 10,063 | 6,008 | [src: gene_function_ecological_agora] |
| 1 | 812 | chicken-gut + human-gut + activated sludge | 2,652 | 8,081 | 5,780 | [src: gene_function_ecological_agora] |
| 3 | 684 | mouse-gut + pig-gut + groundwater | 2,627 | 8,173 | 5,446 | [src: gene_function_ecological_agora] |
| 9 | 203 | soil + grassland + groundwater + meadow soil | 1,303 | 5,314 | 3,087 | [src: gene_function_ecological_agora] |
| 6 | 228 | hypersaline soda lake sediment + Microcystis lake | 490 | 1,475 | 1,100 | [src: gene_function_ecological_agora] |

The report calls this consistent with literature that environmental generalists have higher HGT (horizontal gene transfer) rates than extremophile specialists. [src: gene_function_ecological_agora]

Cyanobacteriia (n_AE=90) had 35.6% in cluster 0 and 17.8% in clusters 5+8, matching NB16 expectations. Mycobacteriaceae (n_AE=50) had 34.0% in cluster 1 and 20.0% in cluster 3, matching the NB12 host-pathogen anchor. Bacteroidota (n_AE=729) were spread across clusters 0, 1 and 3 (about 18% each), read as a wide gut and marine niche range. The report concludes that every confirmed pre-registered hypothesis is anchored to its expected biome at p < 10⁻¹¹. [src: gene_function_ecological_agora]

## Environmental data substrates, audit coverage and planned follow-up tests

The report planned a Phase 4 follow-up and audited which environmental data could support it. The audit counted coverage of 18,989 species for each substrate. It found that tables inside `kbase_ke_pangenome` give richer environmental annotation than the external sources first planned. [src: gene_function_ecological_agora]

### Planned Phase 4 follow-up tests

The report lists five planned Phase 4 deliverables. P4-D1 is phenotype/ecology grounding. It would use NMDC, MGnify, GTDB metadata, BacDive, Web of Microbes and Fitness Browser to test whether high-architectural-diversity KOs cluster in specific environments, such as gut microbiome or soil. P4-D2 would test whether high-Innovator-Exchange KOs from Phase 2 (mixed category) and Phase 3 (architectural promiscuity) are mediated by mobile genetic elements (MGE). Phage, plasmid and integron context flagging would test a mechanistic hypothesis for why pathway overlap and architectural promiscuity correlate with cross-clade flow. [src: gene_function_ecological_agora] See [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]] for that topic.

Three further deliverables are planned:
- P4-D3 would reproduce the Alm 2006 r ≈ 0.74 result. It would compare per-genome HPK count (PF00512 hits) with per-genome recent-LSE fraction derived from M22. [src: gene_function_ecological_agora]
- P4-D4 would test whether high-Innovator-Exchange clades have open pangenomes, following Tettelin 2005 and McInerney 2017. [src: gene_function_ecological_agora] See [[concepts/pangenome-openness-and-its-correlates]].
- P4-D5 would residualize annotation-density bias, to close D2. [src: gene_function_ecological_agora]

### Substrate audit for P4-D1

The audit (NB22a–22f) found two pangenome-internal substrates the earlier plan had missed. `kbase_ke_pangenome.ncbi_env` holds 4.1M rows of environment metadata in entity-attribute-value (EAV) form. `kbase_ke_pangenome.alphaearth_embeddings_all_years` holds 64-dimensional satellite-imagery environmental vectors. [src: gene_function_ecological_agora] See [[entities/ncbi-env-environmental-metadata]] and [[entities/kbase-ke-pangenome]].

The table gives coverage of the 18,989 species for each substrate. [src: gene_function_ecological_agora]

| Substrate | Coverage | Type |
|---|---|---|
| `pangenome.ncbi_env` isolation_source | 76.8% [src: gene_function_ecological_agora] | text, EAV harmonized name |
| `pangenome.ncbi_env` geo_loc_name | 88.8% [src: gene_function_ecological_agora] | country/region text |
| `pangenome.ncbi_env` env_broad_scale (ENVO) | 48.6% [src: gene_function_ecological_agora] | controlled vocabulary, standardized biome ontology |
| `pangenome.ncbi_env` lat_lon | 47.3% [src: gene_function_ecological_agora] | numeric geographic coordinates |
| `pangenome.alphaearth_embeddings_all_years` | 27.2% (5,157 species) [src: gene_function_ecological_agora] | quantitative 64-dim |
| `kescience_mgnify.species` biome_id | 28.4% (5,392 species) [src: gene_function_ecological_agora] | discrete, 18 biome categories |
| BacDive phenotype tables (GCF→GCA fallback) | 32% (6,066 species) [src: gene_function_ecological_agora] | phenotype |
| `gtdb_metadata.ncbi_isolation_source` | 74.6% non-trivial [src: gene_function_ecological_agora] | text |
| NMDC species-taxid overlap | 9.4% (1,791 species) [src: gene_function_ecological_agora] | sample-level, supplementary |
| Fitness Browser BBH | 0.18% (35 species) [src: gene_function_ecological_agora] | gene-fitness, point validation only |

Every BacDive-matched species had metabolite, physiology or enzyme rows. See [[entities/bacdive]]. The GTDB isolation-source field was redundant with `ncbi_env`. [src: gene_function_ecological_agora]

### Correction of the initial audit

The report states that its initial audit was wrong. That audit had recommended scoping P4-D1 down to 5–7 days using only GTDB metadata, BacDive, NMDC and Fitness Browser. The user pointed out that the project had not examined `kbase_ke_pangenome.ncbi_env` or `alphaearth_embeddings`, and the earlier plan had not anchored them either. The report replaced the first scoping with the second: with those substrates added, P4-D1 became a 3-day effort and, in the report's words, substantially stronger. [src: gene_function_ecological_agora]

The report recommends that future projects using `kbase_ke_pangenome` default to these internal environment tables before turning to external NMDC, MGnify or BacDive queries. Several substrates cover under a third of species. [src: gene_function_ecological_agora] See [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures]].

## Mobile genetic element context of gain events

Phase 4 deliverable P4-D2 asked how often pre-registered atlas KOs travel on mobile genetic elements (MGE), using two measurements: per-cluster MGE-machinery (does the KO itself encode an MGE protein?) and gene-neighborhood MGE-cargo (does the KO sit ±5kb from MGE machinery in genome assemblies?). The atlas-wide per-cluster result shows near-zero MGE-machinery for all three pre-registered hypothesis KO sets. The gene-neighborhood check was completed only for photosystem II (PSII), where it sits at random baseline. The Bacteroidota PUL scan was deferred for scale and the Mycobacteriaceae mycolic-acid neighborhood run never started. [src: gene_function_ecological_agora] See also [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]].

### Substrate and method

The genomad_mobile_elements table is not ingested in the KBase Data Lakehouse, as catalog verification found. The available signal is bakta_annotations.product keyword matching for phage, transposase, integrase, plasmid, IS-element, recombinase and conjugation terms across all 132M gene_clusters. The per-KO × genus MGE-machinery fraction is MGE-flagged clusters divided by KO-bearing clusters. It was tagged onto 7.95M M22 recent-gain events. [src: gene_function_ecological_agora]

The neighborhood analysis pulls all CDS features ±5kb on the same contig from kbase_genomes.feature and contig_x_feature. It maps neighbors to gene clusters through kbase_genomes.name and gene_genecluster_junction, then flags MGE through Bakta products. [src: gene_function_ecological_agora]

### Per-cluster MGE-machinery

Atlas-wide, 1.37% of KO-bearing gene_clusters carry MGE-context products (248,908 of 18,204,007). The pre-registered sets sit near zero [src: gene_function_ecological_agora]:

| Set | Recent gains | Mean MGE-machinery fraction |
|---|---|---|
| Mycobacteriaceae × mycolic-acid | 6,683 | 0.57% [src: gene_function_ecological_agora] |
| Cyanobacteriia × PSII | 236 | 0.00% [src: gene_function_ecological_agora] |
| Bacteroidota × PUL | 1,023 | 0.00% [src: gene_function_ecological_agora] |

The report reads this as showing the KOs are not themselves phage, transposase, integrase or plasmid genes. Regulatory KOs show a ~10× higher MGE-machinery rate (4.13%) than metabolic (0.37%) or mixed (0.27%) KOs, consistent with regulatory products including transposon-bound and phage-bound regulators. Biome-stratified MGE rates were similar (~1.1–2.0%), with no strong biome-specific elevation. [src: gene_function_ecological_agora]

### PSII gene-neighborhood cargo

The analysis covers Cyanobacteriia × PSII with 27,148 focal features and 218,321 neighbor pairs. The mean MGE-neighbor fraction is 1.65%, close to the atlas rate of 1.37%. 10.91% of focal features have at least one MGE neighbor within ±5kb. A Poisson baseline with p = 0.014 and about 8 neighbors predicts about 10.6%. The report finds no MGE-cargo enrichment and states that this rules out PSII gains traveling as phage/MGE cargo. [src: gene_function_ecological_agora]

Subunit rates vary from 3.5% to 22.1%, which the report takes as a hint of differential mobility within the complex. The ensemble mean stays at baseline. [src: gene_function_ecological_agora]

| KO | Subunit | Features | With MGE neighbor |
|---|---|---|---|
| K02720 | PsbZ | 1,769 | 22.1% [src: gene_function_ecological_agora] |
| K02718 | PsbX/M | 1,500 | 15.5% [src: gene_function_ecological_agora] |
| K02704 | PsbB (CP47) | 1,794 | 14.2% [src: gene_function_ecological_agora] |
| K02703 | PsbA (D1, RC) | 4,217 | 13.7% [src: gene_function_ecological_agora] |
| K02710 | PsbE (cyt b559α) | 1,188 | 12.6% [src: gene_function_ecological_agora] |
| K02716 | PsbV (cyt c550) | 1,386 | 3.5% [src: gene_function_ecological_agora] |

### Scale failures for PUL and mycolic acid

The PUL neighborhood scan was deferred because of scale. Bacteroidota has 2,581 species, 8.4× Cyanobacteriia's 309. Even the SusC/SusD canonical-only set of 2 KOs gave 723K focal features × 210K contigs. The 1.3GB serialized Stage 5 result exceeded spark.driver.maxResultSize at toPandas. Sampling 309 random Bacteroidota species still gave 80K focal features × 21K contigs. The Stage 6 pandas merge reached ~24M rows × 9 cols and ran out of memory. The Mycobacteriaceae sampled run never started. [src: gene_function_ecological_agora]

The report states that running the pipeline at scale would require batched processing in chunks of ~10K focal features, or a full-Spark Stage 6 spatial filter. It estimates either at ~1-2 days of additional engineering. The report shipped without these scans, asserting they would refine the picture but not change the headline. [src: gene_function_ecological_agora]

### Combined verdict

The report concludes that the pre-registered atlas KOs are not phage, transposase, integrase or plasmid cargo. [src: gene_function_ecological_agora] Support differs by case:

- **PSII:** verified directly at gene-neighborhood scale, 10.91% with an MGE neighbor, at random baseline. [src: gene_function_ecological_agora]
- **Mycobacteriaceae × mycolic-acid:** 0.57% per-cluster MGE-machinery, well below the atlas 1.37%. [src: gene_function_ecological_agora] The report adds literature consensus on chromosomal mycolic-acid operons (Marrakchi 2014). [src: gene_function_ecological_agora] See [[entities/mycobacteriaceae]].
- **Bacteroidota × PUL:** 0% per-cluster MGE-machinery. [src: gene_function_ecological_agora] The report adds literature consensus on Integrative Conjugative Element (ICE)-mediated transfer (Sonnenburg 2010). [src: gene_function_ecological_agora] See [[entities/bacteroidota]].

The report reads the atlas as consistent with mycolic-acid, PSII and PUL genes flowing through chromosomal recombination and ICEs, not phage-mediated transduction. [src: gene_function_ecological_agora]

### Limits and methodology

The neighborhood analysis cannot detect ICE-mediated transfer for Bacteroidota PUL. The report had already deferred that scan for scale and cited the ICE literature. Bakta keyword matching detects MGE machinery genes but not cargo genes carried on MGEs without synteny analysis. [src: gene_function_ecological_agora]

The report presents the feature × contig_x_feature × name cross-walk plus bakta keyword matching as a reusable pipeline for cargo-on-MGE measurement. Spark-Connect toPandas hits its 1GB serialized cap when joining 1B-row tables filtered to >200K elements. Pandas spatial-range merges run out of memory at ~10M+ rows. Beyond ~20K focal features × ~20K contigs, the report recommends full-Spark spatial filters collecting only per-feature aggregates, or batched MinIO-staged processing. [src: gene_function_ecological_agora] See [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

## M26 genus-rank donor inference and leaf_consistency synthesis

M26 adds an exploratory genus-rank donor-inference layer based on tree parsimony, and the leaf_consistency synthesis tests the housekeeping-versus-HGT-active (horizontal gene transfer) framework on a new axis. The M26 labels carry stated biases and stay exploratory. [src: gene_function_ecological_agora]

### M26 method and labels

M26 is tree-based parsimony donor inference at genus rank, distinct from the deferred composition-based donor inference. For each recent-rank gain event into a family F for a KO K, candidate donors are the genera in F with K present, minus the recipient genus. For each genus × KO, M26 aggregates recipient gains, donor-candidate events and a donor-recipient ratio. Donor-candidate events are computed algebraically as R_FK − self_recipient, with no exponential expansion. Labels are Open-Innovator at ratio ≥2, Broker at 0.5 ≤ ratio <2, Sink at ratio <0.5, Closed-Stable when both counts are close to zero, and Insufficient when total events <5. The layer gives the four quadrant labels (Open, Broker, Sink, Closed) that the original v2 plan promised, using tree parsimony instead of composition-based inference. [src: gene_function_ecological_agora]

### M26 label distributions

Open-Innovator is the most common label in all three clades. The Insufficient share runs from 2.5% in Mycobacteriaceae to 44.0% in Cyanobacteriia. [src: gene_function_ecological_agora]

| Clade (genus × KO tuples) | Open-Innovator | Broker | Sink | Insufficient | Source |
|---|---|---|---|---|---|
| Mycobacteriaceae (28,389) | 75.3% (21,365) | 13.0% (3,701) | 9.2% (2,619) | 2.5% (704) | [src: gene_function_ecological_agora] |
| Cyanobacteriia (54,582) | 47.9% (26,158) | 3.7% (1,999) | 4.4% (2,395) | 44.0% (24,030) | [src: gene_function_ecological_agora] |
| Bacteroidota (439,968) | 56.5% (248,581) | 4.5% (19,663) | 5.4% (23,612) | 33.7% (148,112) | [src: gene_function_ecological_agora] |

The algebraic formula counts every KO-positive genus as a potential donor for all family-mates' gains, which biases results toward Open-Innovator dominance. Composition-based confirmation (M25, deferred) would show which Open-Innovator genera are empirically donor-like and which are only parsimoniously donor-compatible. M25 was deferred because per-CDS sequence is absent from the KBase Data Lakehouse queryable schemas. [src: gene_function_ecological_agora]

### leaf_consistency and the signature plane

leaf_consistency (LC) is species-with-KO divided by total species in each rank × clade × KO grouping. It separates near-fixed (high LC) from patchy (low LC) clade signals and can reveal within-clade heterogeneity that deep-rank averaging hides. [src: gene_function_ecological_agora]

- Vertical inheritance (low recent gain, high LC): strict housekeeping classes, with RNAP core strict 0.97, tRNA-synth strict 0.94 and ribosomal strict 0.92. [src: gene_function_ecological_agora]
- HGT-active patchy (high recent gain, low LC): CRISPR-Cas (LC 0.29), AMR (0.11) and TCS HK (0.13). TCS is two-component system and HK is histidine kinase. [src: gene_function_ecological_agora]
- Middle of the plane: loose housekeeping classes, whose definitions include paralogs and weakly housekeeping members. [src: gene_function_ecological_agora]
- Ancient patchy: sparsely populated, with only paralog-inflated loose-housekeeping classes. [src: gene_function_ecological_agora]

The report calls this its cleanest independent validation of the framework, because LC was not used in any pre-registered hypothesis test. [src: gene_function_ecological_agora]

Mean LC falls monotonically with gain depth: recent 0.34, older_recent 0.30, mid 0.26, older 0.23, ancient 0.20. The report interprets this as validating M22. Recent gains have a long right tail toward 1.0, and ancient gains compress toward 0, which the report attributes to diversification and loss. It treats recent-gain attribution as clean and ancient-gain attribution as diluted by later within-clade losses. [src: gene_function_ecological_agora]

### Clade-by-function cases

The atlas reference median LC is 0.20. [src: gene_function_ecological_agora]

| Case | Focal n | Median LC | Relative to atlas | Reading | Source |
|---|---|---|---|---|---|
| Cyanobacteriia × PSII | 1,005 | 0.88 | 4.4× higher | PSII (photosystem II) KOs in 88% of species; class-defining innovation; NB16 d=1.50 sits on a near-uniform population | [src: gene_function_ecological_agora] |
| Bacteroidota × PUL | 6,070 | 0.41 | 2.0× higher | PUL KOs in 41% of species; phylum tendency with substantial within-phylum heterogeneity | [src: gene_function_ecological_agora] |
| Mycobacteriaceae × mycolic | 33,643 | 0.15 | 0.75× LOWER | mycolic KO present in only 15% of family members in gain clades | [src: gene_function_ecological_agora] |

### Mycobacteriaceae revision

The report describes mycolic-acid-positive species as a sub-clade within [[entities/mycobacteriaceae|Mycobacteriaceae]], not a uniform family-wide trait. Only a subset of species produces mycolates of the chain length characteristic of M. tuberculosis. The NB12 producer d=0.31 effect at family rank averages mycolic-positive sub-clades (the M. tuberculosis, M. leprae and M. avium complexes) with mycolic-negative or atypical members. Deep-rank Producer × Participation aggregation obscured this, and LC surfaces it. The report narrows the supported claim: sub-clades of Mycobacteriaceae are mycolic-acid Innovator-Isolated, and the family-rank effect is a population-mixture average. It attributes the 7.88× host-pathogen biome enrichment (P4-D1 NB23) mainly to mycolic-positive pathogenic sub-clades. [src: gene_function_ecological_agora]

### Methods contribution and scope

The species-level KO presence table in the KBase Data Lakehouse has 28M rows on MinIO. It supports per-(rank × clade × KO) prevalence computation with a vectorized merge of about 36 s in NB28e + 28f. NB28e merged LC onto 16.7M gain events with 97.8% coverage. The report calls its initial v3.2 deferral of LC a planning error. The synthesis also adds a cross-rank concordance and conflict analysis and a pre-registered verdict TSV. [src: gene_function_ecological_agora]

### Deferred work

- Bootstrap-based per-event uncertainty (about 50 hr of compute) was deferred, with n_leaves_under shipped as the primary proxy. [src: gene_function_ecological_agora]
- DTL reconciliation cross-validation (Liu 2021 DTLOR, Bansal 2013) remains out of scope, as REVIEW_8 I9 acknowledges. [src: gene_function_ecological_agora]

## Multiple-testing correction across test families

The report ran a family-wise multiple-testing correction pass (NB30) over its formal significance claims. Of 16 formal hypothesis tests in 3 families, 14 survive Bonferroni correction at family-specific α, and the 2 that do not were already reported as null results. The report also argues that its 26 methodology revisions (M-numbers) are not 26 hypothesis tests, so they do not enter the correction. The pass applies Bonferroni and Benjamini-Hochberg false-discovery-rate correction. [src: gene_function_ecological_agora]

### Test families and survival

Four pre-registered hypotheses form the actual hypothesis-test family. Biome enrichment and residualization replication are supporting families. [src: gene_function_ecological_agora]

| Family | Tests | Survive Bonferroni | Share |
|---|---|---|---|
| 1: Pre-registered hypotheses | 4 | 4 | 100% [src: gene_function_ecological_agora] |
| 2: P4-D1 biome enrichment | 6 | 5 | 83% [src: gene_function_ecological_agora] |
| 3: P4-D5 residualization replication | 6 | 5 | 83% [src: gene_function_ecological_agora] |
| Total formal tests | 16 | 14 | 88% [src: gene_function_ecological_agora] |

### Family 1: pre-registered hypotheses (α = 0.0125)

All 4 of 4 tests survive and keep their verdicts. The four are Bacteroidota PUL, Mycobacteriota mycolic, Cyanobacteria PSII and Alm 2006 r ≈ 0.74, tested at α = 0.05 / 4 = 0.0125. [src: gene_function_ecological_agora]

- H1, Bacteroidota PUL Innovator-Exchange: raw p=1×10⁻³; survives; qualified pass. [src: gene_function_ecological_agora]
- H2, Mycobacteriota mycolic Innovator-Isolated (family rank): raw p=1×10⁻⁶; survives; supported. [src: gene_function_ecological_agora]
- H3, Cyanobacteria PSII Innovator-Exchange (class rank): raw p=2.1×10⁻⁵; survives; supported. [src: gene_function_ecological_agora]
- H4, Alm 2006 r ≈ 0.74 reproduction: raw p=1×10⁻⁴³; survives, but the result is not reproduced. The observed r=0.10–0.29 is too small, and the significance reflects large n. [src: gene_function_ecological_agora]

### Family 2: P4-D1 biome enrichment (α = 0.00833)

Five of 6 tests survive. The one that does not is the Mycobacteriaceae soil null, which the project already reported as "0.88× — NOT enriched" and which is not a false positive. [src: gene_function_ecological_agora] See [[entities/mycobacteriaceae]].

- Cyanobacteriia × marine: p=8.3×10⁻¹⁹; survives. [src: gene_function_ecological_agora]
- Cyanobacteriia × photic aquatic: p=1.5×10⁻⁵³; survives. [src: gene_function_ecological_agora]
- Mycobacteriaceae × soil: p=0.87; does not survive; correctly null at 0.88× fold. [src: gene_function_ecological_agora]
- Mycobacteriaceae × host-pathogen: p=3.6×10⁻⁴⁶; survives. [src: gene_function_ecological_agora]
- Mycobacteriaceae × (soil OR host-pathogen): p=8.0×10⁻¹²; survives. [src: gene_function_ecological_agora]
- Bacteroidota × gut/rumen: p=3.6×10⁻³⁶; survives. [src: gene_function_ecological_agora]

### Family 3: P4-D5 residualization replication (α = 0.00833)

This family has 6 tests, and 5 of 6 survive. The one that fails is the NB11 regulatory-versus-metabolic null. The report says the project reframed it in the small-effect complexity-hypothesis direction and that it is not a false positive. [src: gene_function_ecological_agora] See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

| Test | d_residualized | p_residualized | Survives |
|---|---|---|---|
| NB11 producer_z, regulatory vs metabolic | +0.06 | 0.69 | No; original H1 d≥0.3 stays falsified and reframed [src: gene_function_ecological_agora] |
| NB12 Mycobacteriaceae × mycolic family producer_z | +0.31 | 2×10⁻⁶ | Yes [src: gene_function_ecological_agora] |
| NB12 Mycobacteriaceae × mycolic family consumer_z | −0.16 | 1.6×10⁻⁵ | Yes [src: gene_function_ecological_agora] |
| NB12 Mycobacteriales × mycolic order producer_z | +0.29 | 5×10⁻⁶ | Yes [src: gene_function_ecological_agora] |
| NB16 Cyanobacteriia × PSII producer_z (class rank) | +1.50 | 2.1×10⁻⁵ | Yes [src: gene_function_ecological_agora] |
| NB16 Cyanobacteriia × PSII consumer_z (class rank) | +0.63 | 2.3×10⁻⁵ | Yes [src: gene_function_ecological_agora] |

### Descriptive analyses outside the test families

The report treats [[entities/leaf-consistency]] as a descriptive point estimate: the fraction of clade species carrying a KO, per rank × clade × KO. It reports medians (mycolic 0.15, PSII 0.88, PUL 0.41) as observations rather than p-values, and says no correction applies. It was computed once per tuple as a per-event uncertainty proxy, so there is nothing to correct. Using it as a test statistic in future would need correction. The current synthesis does not test it against null distributions. [src: gene_function_ecological_agora]

M26 tree-based donor inference assigns each genus × KO to Open, Broker, Sink or Closed using parsimony rules and a minimum event count of ≥5. The report treats this as descriptive classification, not a null-hypothesis test. It applies no correction and reports the layer as exploratory under plan v2.16. [src: gene_function_ecological_agora]

### Why methodology revisions are not a test family

The report calls a 26-fold family-wise correction over M1–M26 a category mistake. It says these revisions are not 26 independent tests on the same data. Most are pre-registration corrections, documented for transparency rather than as alternative hypothesis tests. Examples are M1 (rank-stratified parent ranks for the consumer null), M2 (a dosage-biology pre-registration omission), M12 (relative-threshold methodology QC correcting the absolute-zero criterion), M14 (Sankoff parsimony in place of parent-rank dispersion) and M21 (strict-class housekeeping). [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]].

### Limits

Three revisions are genuine post-hoc metric changes on already-collected data: M14 Sankoff, M21 strict-class housekeeping and M23 n_neg ≥ 20. Each was triggered by a failed diagnostic and reported with that diagnostic, not as a new hypothesis attempt. The report states that its reported p-values are not corrected specifically for these three changes. It tells readers to weight findings by effect size, ecological grounding and phenotype-anchor convergence (its three-line-evidence framework), and not to treat individual p-values as corrected. [src: gene_function_ecological_agora]

The H4 case shows that surviving correction does not mean a hypothesis is supported. [src: gene_function_ecological_agora] For related discussion see [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

The outputs are data/p4_multiple_testing_correction.json, data/p4_multiple_testing_correction_summary.tsv and notebooks/30_multiple_testing_correction.py. [src: gene_function_ecological_agora]

## Pre-registration omissions and epistemic lessons

The report found three pre-registration omissions across Phases 1A and 1B and corrected each one for the next phase. All three had the same structure, and the report treats each as a criterion problem rather than a methodology failure. The evidence is the report's own account of its pilot results and its post-hoc diagnostics. It also states that one of its revisions weakens pre-registration discipline. [src: gene_function_ecological_agora] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]] for the wider discussion of this discipline.

### Negative-control criterion for housekeeping genes (Phase 1A)

The v2 negative-control criterion required a producer mean within ±1σ of zero for the ribosomal, tRNA-synthetase and RNAP core housekeeping classes. The Phase 1A pilot found all three negative controls at producer z ≈ −0.15, with confidence intervals (CIs) entirely below zero. The report revised the criterion post-hoc to "CI upper bound ≤ 0.5". [src: gene_function_ecological_agora]

The report says it anticipated the biology during plan v2 design. Dosage-constrained genes have fewer paralogs than typical genes at matched prevalence. Its quantitative consequence, a negative rather than zero producer z, was not written into the criterion. The revised expectation is that ribosomal proteins should show no paralog expansion and should show dosage-constraint suppression. [src: gene_function_ecological_agora] See [[concepts/paralog-expansion-and-gene-copy-number-constraint]] and [[entities/ribosomal-protein-families]].

An adversarial reviewer noted that changing the wording from "near zero" to "≤ 0 with CI not strongly positive" after seeing the data weakens pre-registration discipline. The report accepts this point. REVIEW_1.md and ADVERSARIAL_REVIEW_1.md are committed at the project root as the audit trail. [src: gene_function_ecological_agora]

The report's lesson is that a criterion with a known biological prior should state that prior explicitly, not the absolute-null value. [src: gene_function_ecological_agora]

### Absolute-zero Innovator-Exchange threshold (Phase 1B)

Plan v2 defined "Innovator-Exchange" as both producer and consumer 95 % CI lower bound > 0, an absolute-zero threshold. This was a null result for the criterion. All Phase 1B positive controls (β-lactamase, CRISPR-Cas, AMR, TCS HK) had strongly negative consumer z and failed it. A post-gate diagnostic (NB08b) nonetheless found that two of the positive horizontal gene transfer (HGT) classes, β-lactamase and CRISPR-Cas, were +0.6–1.2 σ less clumped than housekeeping at family rank (p << 10⁻⁷). [src: gene_function_ecological_agora]

The report judged the absolute-zero threshold over-stringent at UniRef50 resolution, because the null distribution itself is shifted there. M12 reformulated Innovator-Exchange as a relative metric: "≥ X σ less clumped than housekeeping baseline at the rank's parent", with X calibrated empirically. In the report's Phase 1B Adversarial Review 4 response, M12 applies to control-class methodology QC. The four pre-registered hypotheses keep absolute-criterion adjudication. [src: gene_function_ecological_agora] The lesson is to calibrate atlas-level criteria against an empirical baseline, such as negative controls or housekeeping classes, and not against absolute zero. This matters most at resolutions where the null is shifted. [src: gene_function_ecological_agora] See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].

### Misreading of Alm 2006 (Phase 1B)

The project's central research question framed its four-quadrant Open/Broker/Sink/Closed Innovator framework as a generalization of "the producer/consumer asymmetry observed by Alm-Huang-Arkin 2006". [src: gene_function_ecological_agora] A close reading of the original paper found three load-bearing misreadings:

- Alm 2006 never named producer/consumer or four-quadrant categories. It reported a correlation of r = 0.74 between HPK count and recent-LSE fraction. [src: gene_function_ecological_agora]
- It worked at the single-domain level (IPR005467 / COG4582), which is comparable to UniRef50 and not to family aggregation. [src: gene_function_ecological_agora]
- It used phylogenetic-tree-aware reconciliation, not parent-rank dispersion. [src: gene_function_ecological_agora]

The report therefore states that its claim that Phase 2 KO aggregation would recover Alm 2006-style signal rested on a misreading. M14 reframed the project as "Alm-2006-inspired" instead of generalizing the paper. M15 made Sankoff parsimony, a lightweight tree-aware metric, mandatory. See [[entities/sankoff-parsimony]]. The lesson is to close-read anchor papers for exact methodology before building infrastructure on extrapolations. [src: gene_function_ecological_agora]

### The pattern and the corrective discipline

Each omission began with a pre-registered criterion or framing that seemed well grounded. The data then failed to behave as predicted. A post-hoc diagnostic showed that the criterion was wrong and the methodology was not. A corrected criterion was then built into the next phase. [src: gene_function_ecological_agora]

The report's corrective rule is to run a focused diagnostic first when a result deviates from pre-registered expectations. Only after that should one invoke substrate, methodology or "we need more data" explanations. NB04b is the Phase 1A power analysis, NB08b the Phase 1B discrimination diagnostic, and NB08c the Phase 1B Sankoff diagnostic. Together they took about 3 hours to write and ran in seconds to minutes. They distinguished metric and criterion problems from methodology failures. The report says each saved the project from a wrong conclusion. [src: gene_function_ecological_agora]

## Methodology revisions and validation gates committed after adversarial review

After adversarial review, the report revised its methodology and added validation gates. Plan v2.7 froze the Phase 2 methodology, and the revisions continued afterward through M23, M24 and M26 (tree-based donor inference), and a later multiple-testing correction pass. [src: gene_function_ecological_agora] It kept absolute-criterion adjudication for its four pre-registered hypotheses. It added an independent paralog holdout, a cluster bootstrap and a minimum-sample-size rule. It also accepted that the cumulative revisions show pre-registration was not well calibrated to substrate-resolution behavior. [src: gene_function_ecological_agora] One item stays open: the external quantitative cross-validation of the M22 ratios. [src: gene_function_ecological_agora]

### Scope of the relative-threshold rule (M12)

The report concedes that M12 (plan v2.4) reframed an absolute-zero falsification as relative discrimination. Plan v2.7 therefore limits M12's relative thresholds to control-class methodology validation, meaning whether the method separates HGT-active (horizontal gene transfer) classes from housekeeping baselines. M12 does not govern hypothesis adjudication. The Bacteroidota PUL, Mycobacteriota mycolic-acid, Cyanobacteria PSII (photosystem II) and Alm 2006 TCS (two-component system) reproduction hypotheses keep absolute-criterion adjudication. The Bacteroidota PUL hypothesis remains falsified at the pre-registered absolute-zero criterion, at UniRef50. [src: gene_function_ecological_agora]

The report separates this from the CAZyme literature (Liu et al 2024; Hameleers et al 2024). That literature describes rapid CAZyme HGT at PUL/family aggregation level. The falsification was at UniRef50 sequence-cluster level, which the report treats as consistent with the literature. The weak-prior framing treats the regulatory-versus-metabolic asymmetry as something to test empirically, not assume. [src: gene_function_ecological_agora]

### Producer-null validation (M20)

The natural_expansion validation is circular. The class is selected for paralog count ≥ 3 and tested against a null designed to detect paralog expansion. M20 (plan v2.7) therefore requires an independent paralog holdout for Phase 2 producer-null validation. Its sources are Pfam clans with documented paralog families (Treangen & Rocha 2011) and KO orthogroups with cross-organism duplicates (Csurös 2010 Count framework). natural_expansion stays as a metric-direction sanity check, and the holdout becomes the load-bearing validation. [src: gene_function_ecological_agora]

### Phylogenetic non-independence (M9 retired, M19 added)

The reviewer was procedurally correct that M9 (phylogenetic independent contrasts, PIC), promoted to mandatory in plan v2.4, was never implemented. The report argues that classical Felsenstein PIC handles per-species trait non-independence. It also argues that Sankoff parsimony (M16) is already tree-aware, because per-leaf parsimony (`gain_events / n_present_leaves`) encodes tree topology. Sankoff parsimony on the GTDB-r214 tree is the primary atlas metric from Phase 2 onward. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]].

The report names a real residual concern: multiple UniRef50s within a Pfam family have related phylogenetic distributions. A Mann-Whitney test across UniRefs treats them as independent and inflates effective N. [src: gene_function_ecological_agora] Plan v2.7 bound M19 as a cluster bootstrap of UniRefs at Pfam-family granularity, with B = 200 resamples per function class, per-leaf Sankoff Cohen's d recomputed each time, and a 95% CI (confidence interval). M9 is retired in favor of M19. [src: gene_function_ecological_agora] The procedure actually run in NB09b differed from that plan. It used B = 200 with KO-level resampling within class. [src: gene_function_ecological_agora] The report says non-independence is only partially addressed. KO aggregation collapses intra-Pfam-family UniRef duplication, and M19 CIs cover function-class Cohen's d. Tuple-level CIs per clade × KO remain deferred. [src: gene_function_ecological_agora]

### Effect-size gate (M18) and its defensibility

M18 requires the Phase 2 KO atlas to reach Sankoff Cohen's d ≥ 0.3 for at least one positive HGT control class against negative housekeeping. Otherwise the substrate-hierarchy claim is falsified and M11 redesign triggers. The first-pass NB09b test gave a MARGINAL verdict before the M21 strict-class correction. [src: gene_function_ecological_agora] The report says M18 then passed at d=0.665-3.558 (NB09c). It says this was reproduced at full atlas scale, with 6/6 strict pairs passing and 95% CI lower bounds > 0. The report classifies Sankoff as a methodology element and the KO-level d=0.665–3.558 as the biological signal. [src: gene_function_ecological_agora]

The report acknowledges that the UniRef50 baseline d=0.146 is small. It argues that under Cohen 1988 conventions the Phase 2 KO values of 0.665, 0.753, 0.792, 1.905, 2.504 and 3.558 are not below biological significance. [src: gene_function_ecological_agora]

One pair raises a sample-size concern. The pos_crispr_cas versus neg_rnap_core_strict comparison has n_pos=6 versus n_neg=3, with bootstrap 95% CI [1.55, 11.58], which is wide on the upper bound. The CI lower bound is above 0 for all 6 passing pairs, so the criterion is robust to upper-bound width, although the small-n imbalance remains a defensibility concern. [src: gene_function_ecological_agora]

M23 (plan v2.10) responds by pre-registering a minimum of n_neg ≥ 20 per group for primary hypothesis tests. Pairs against neg_rnap_core_strict (n=3) and neg_ribosomal_strict (excluded under M21) become informational only. Primary tests use neg_trna_synth_strict (n=20) as the load-bearing housekeeping control. The 3 passing pairs against tRNA-synth (d=0.65, 0.79, 2.50) survive this constraint. [src: gene_function_ecological_agora]

### Reporting standards and the revision count

M24 (plan v2.10) standardizes Cohen's d plus 95% bootstrap CI as the reporting format for all primary comparisons going forward. The report accepts that effect-size reporting had been inconsistent across phases. It attributes the cumulative M1-M22 revisions to biology engagement, not data accommodation, citing M2 dosage cost, M14 Alm 2006 close-reading, M17 Pseudomonadota AMR bias and M21 ribosomal contamination. Plan v2.7 freezes methodology at M18 + M19 + M20. [src: gene_function_ecological_agora] Later, M26 added tree-based parsimony donor inference at genus rank, distinct from the deferred composition-based M25. The report treats M26 as descriptive and exploratory, with no multiple-testing correction. [src: gene_function_ecological_agora]

### Multiple-testing treatment (final state)

The Tier-1 / Tier-2 / Tier-3 multiple-testing strategy of plan v2.1 left the BH-FDR variant and effective-N undefined at that stage. [src: gene_function_ecological_agora] The final treatment is the NB30 pass. NB30 groups the formal significance claims into test families and applies family-wise Bonferroni and Benjamini-Hochberg FDR (false discovery rate) correction. [src: gene_function_ecological_agora] Of 16 formal hypothesis tests, 14 survive family-wise Bonferroni. The 2 that do not are the Mycobacteriaceae × soil and NB11 regulatory-versus-metabolic tests, which the project already reported as nulls. [src: gene_function_ecological_agora]

### Open items and completed validation anchors

- M22 recent-to-ancient ratios (CRISPR-Cas 24.5×, tRNA-synth 2.3×) are not yet quantitatively cross-validated against an independent dataset. [src: gene_function_ecological_agora]
- At plan v2.9, P4-D1 (Fitness Browser, BacDive, Web of Microbes) and P4-D3 (Alm r ≈ 0.74 reproduction) were designed as validation anchors. Both have since been carried out. The P4-D1 biome-enrichment family had 5 of 6 tests survive Bonferroni, and the one that did not was the Mycobacteriaceae-soil null. [src: gene_function_ecological_agora] P4-D3 did not reproduce Alm 2006 at GTDB scale and obtained r=0.10–0.29. [src: gene_function_ecological_agora] External validation also names NMDC and MGnify. [src: gene_function_ecological_agora]
- At Phase 2 the report proposed to verify Anantharaman 2016 and Cordero & Polz 2014 and add them when Phase 4 started. The report does not establish that these additions were made. [src: gene_function_ecological_agora]

## Reviewer errors and citation verification

The report's fourth and fifth adversarial reviews each contained findings the project traced to reviewer error, and it checked them against the project state and PubMed. The fourth review had two findings it attributes to reviewer-side errors: one critical (C1) and one important (I8). The fifth review had one important finding resting on a fabricated citation, three repeated findings (C3, I3 and I4: one critical and two important) that restated concerns already addressed, and two findings that misframed defensible methodology. [src: gene_function_ecological_agora] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]] for the wider review discipline.

### Review 4: the missing Alm 2006 reference (C1)

The report rejects reviewer finding C1, which said the project cites no reference to Alm, Huang & Arkin (2006). [src: gene_function_ecological_agora] The report gives four pieces of evidence:
- Alm 2006 is the first reference in `references.md`, at line 9 in the "Methodological anchor" section. [src: gene_function_ecological_agora]
- `DESIGN_NOTES.md` references it at least 30 times, including the v2.4 entry that documents the close-reading. [src: gene_function_ecological_agora]
- A dedicated 460-line memo, `docs/alm_2006_methodology_comparison.md`, is linked from the README. [src: gene_function_ecological_agora]
- REPORT.md cites it explicitly under M14 in the Phase 1B Diagnostic Resolution section (v1.3). [src: gene_function_ecological_agora]

The report's explanation is that the reviewer's literature-scan subagent either did not read `references.md` or hallucinated its absence. It recommends that future adversarial runs verify "Alm 2006 cited" by exact-string match before flagging the gap as critical. [src: gene_function_ecological_agora]

### Review 4: the natural-expansion comparison (I8)

The report calls reviewer finding I8 a phase-mixing error. The finding compared a natural-expansion figure of +64.5% above cohort with a recomputed +39.4%. The reviewer used Phase 1A pilot means (obs_mean = 1.77, cohort_mean = 1.27, ratio +39.4%) in a comparison that reports the Phase 1B full-scale figure. The full-scale means were obs_mean = 2.09 and cohort_mean = 1.27, a ratio of +64.5%. Notebook `08_p1b_phase_gate.ipynb` line 338 documents the underlying Phase 1B paralog values. [src: gene_function_ecological_agora] For the paralog context, see [[concepts/paralog-expansion-and-gene-copy-number-constraint]].

### Review 5: a fabricated citation

The report identifies the review's Mendoza et al. 2020 citation, "Hologenome evolution: mathematical model with horizontal gene transfer" (*Microbiome* 8:1, PMID 32160912), as fabricated. A PubMed check found that PMID 32160912 actually points to Rezaeipandari et al. (2020). That paper is a WHOQOL-OLD validation study in Persian-speaking populations, in Health and Quality of Life Outcomes 18(1):67, doi:10.1186/s12955-020-01316-0. The report calls it unrelated to horizontal gene transfer (HGT). Two PubMed searches, "Mendoza Hologenome horizontal gene transfer" and "Mendoza horizontal gene transfer regulatory metabolic mathematical model", each returned 0 results. [src: gene_function_ecological_agora]

The citation carried a specific quantitative claim: that regulatory genes show 50-fold lower transfer rates than metabolic genes. The report rejects this claim. It says the claim was the cornerstone of finding I1 and a key piece of the H1 "partially supported" verdict. [src: gene_function_ecological_agora] The same question appears in [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

### Project response

The fabricated citation required no project change. The report extended its verify-before-acting protocol, recorded in the memory file `feedback_adversarial_verify_before_acting.md`, to cover fabricated papers that carry load-bearing quantitative claims. This builds on the earlier Review 4 Alm-2006 hallucination case. The memory file now records Mendoza 2020 as the second confirmed citation-fabrication case, with an explicit protocol for verifying paper citations. `DESIGN_NOTES.md` gained a v2.6 entry that captures the C1 hallucination as a reviewer-tooling pitfall and the PIC framing correction as a generalizable lesson. [src: gene_function_ecological_agora]

## Adversarial review responses and their documentation

The report answered adversarial reviews 1, 4 and 5 with quantitative data, framing changes and new plan commitments. [src: gene_function_ecological_agora] See also [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

### Review 1 (Phase 1A, v1.1)

`ADVERSARIAL_REVIEW_1.md` raised several critiques. The report addresses them with quantitative data and explicit framing changes. The quantitative analyses are derived in `notebooks/04b_p1a_review_response.ipynb`. Raw outputs are in `data/p1a_effect_sizes_per_rank_class.tsv` and `data/p1a_alm2006_power_analysis.tsv`. [src: gene_function_ecological_agora]

The report also states that v1 was iterated, not shipped. v2 is the milestone result, and no v1 results were used in scientific claims. [src: gene_function_ecological_agora]

### Review 4 (Phase 1B, v1.5, 2026-04-27)

`ADVERSARIAL_REVIEW_4.md` raised 5 critical, 7 important and 4 suggested issues against the v1.4 milestone. The substantive concerns drove plan v2.7 commitments M19 and M20 and the retirement of M9 (PIC). The review file is preserved verbatim at `ADVERSARIAL_REVIEW_4.md`. [src: gene_function_ecological_agora]

One suggested item was to integrate alm_2006_methodology_comparison.md into the main narrative. The report says this was already done in the "Phase 1B Diagnostic Resolution" section (v1.3), in lesson M14, and in plan v2.5/v2.6. [src: gene_function_ecological_agora]

### Review 5 (Phase 2, v1.9, 2026-04-27)

`ADVERSARIAL_REVIEW_5.md` raised 4 critical, 6 important and 3 suggested issues against the v1.8 milestone. That milestone covered the Phase 2 atlas, M22 attribution and the literature synthesis. Two of the concerns were genuinely new: a small-n caveat and M22 biological-validation anchors. Both drive plan-level commitments. [src: gene_function_ecological_agora]

## Complexity hypothesis, HGT methodology and verified citations

This section covers how the project handled the complexity hypothesis and horizontal gene transfer (HGT) methodology in two adversarial-review responses, and how it checked the citations the reviewer supplied. Review 6 targeted the v2.2 Phase 2 closure milestone and Review 7 targeted the v2.4 Phase 3 closure milestone. The report verified citations against PubMed and Crossref and found one genuine literature gap in each round. [src: gene_function_ecological_agora]

### Review 6 response (v2.3): complexity hypothesis and methodology

ADVERSARIAL_REVIEW_6.md raised 5 critical, 7 important and 4 suggested issues against the v2.2 milestone, which closed Phase 2 with NB11 H1 reframed and NB12 H1 supported. The report calls the missing Jain 1999 complexity-hypothesis citation the one genuinely valuable literature contribution. It says NB11 supports that hypothesis at small effect size rather than contradicting it. It describes the rest of the review as restated issues from earlier reviews plus two factually misframed critical findings. [src: gene_function_ecological_agora]

The report checked two foundational HGT citations the reviewer flagged as missing, Lawrence & Ochman 1998 and Jain et al. 1999, using PubMed. It positions Lawrence & Ochman 1998 as the historical composition-based HGT-detection method, with [[entities/sankoff-parsimony]] (M16) as the tree-aware successor. It also separates method from biology. M16 is methodology, and the d=0.665+ at KO level is the biological signal. [src: gene_function_ecological_agora]

The report calls the KO aggregation amplification from d=0.146 to 0.665+ empirically observed. The M14 close-reading reframed it as metric correction rather than aggregation per se, because Alm 2006 worked at single-domain level, which is comparable to UniRef50. The report accepts that a mechanistic substrate-hierarchy explanation is missing. It defers a clearer interpretation to Phase 3, once architectural results are in. It also deferred verification of Daubin et al. 2003 to Phase 3 entry. Report v2.3 added the Review 6 response and made no plan-level changes, because the report says the genuine concerns were already in plan v2.10. [src: gene_function_ecological_agora]

### Review 7 response (v2.5): citation verification

ADVERSARIAL_REVIEW_7.md raised 6 critical, 8 important and 5 suggested issues against the v2.4 Phase 3 closure milestone. [src: gene_function_ecological_agora] The citation checks gave mixed results:

| Citation | Outcome |
|---|---|
| Bansal, Alm, Kellis 2013 (DTL reconciliation) | Verified, real [src: gene_function_ecological_agora] |
| Denise, Abby, Rocha 2019 (Type IV filament) | Verified, accurate quote [src: gene_function_ecological_agora] |
| Burch et al. 2023, "Empirical Evidence That Complexity Limits HGT" | Reviewer cited PMID 37279472, which points to a COVID-19 sense-of-coherence study. The real paper is PMID 37232518, DOI 10.1093/gbe/evad089. [src: gene_function_ecological_agora] |
| Koech et al. 2025, nodD-like LysR α-Proteobacteria | Self-flagged as fabricated by the reviewer [src: gene_function_ecological_agora] |

The report calls this the first round in which the reviewer explicitly flagged a fabrication of its own, noting that the DOI was not found in Crossref. It contrasts this with Reviews 4, 5 and 6, which did not self-flag. A memory note records that the Burch PMID error is a residual failure mode. Verification before acting still applies, but the report says its cost-benefit is shifting as reviewer accuracy improves. [src: gene_function_ecological_agora]

### What the verified literature changed

The report adopts the Bansal DTL (duplication-transfer-loss) reconciliation work as the principled methodology. Its own Sankoff parsimony is the lightweight, tractable alternative at GTDB scale. It reserved AleRax for sub-sample reconciliation and names Bansal 2012 as the algorithmic predecessor. [src: gene_function_ecological_agora]

Burch 2023 directly strengthens the NB11 complexity-hypothesis reframing. The report notes that Review 6 had raised the objection that regulatory-versus-metabolic asymmetry contradicts the complexity hypothesis. Report v2.3 had already framed NB11 as direction-consistent with Jain 1999. [src: gene_function_ecological_agora] See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

Denise 2019 reported that systems encoded in fewer loci were exchanged between taxa more often. The report treats this as the genome-organization analog of NB15's finding that more architectures per KO accompany more exchange. It says both frame structural-organization simplicity as a driver of cross-clade flow. The report therefore recasts NB15 architectural promiscuity as the GTDB-scale instantiation of an established pattern about modular gene families, not a novel observation. [src: gene_function_ecological_agora]

Version 2.5 added four references that were all PubMed-verified: Bansal et al. 2012 (PMID:22689773), Burch et al. 2023 (PMID:37232518, corrected from the reviewer's 37279472), Ślesak et al. 2024 (PMID:38439684) and Denise et al. 2019 (PMID:31323028). [src: gene_function_ecological_agora]

See also [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

## Effect-size thresholds, multiple testing and validation limits

The report defends its d=0.3 effect-size threshold and its per-family Bonferroni correction, and it defers biological validation of M22 to Phase 4. It also states that the atlas-wide scores are exploratory. [src: gene_function_ecological_agora] See also [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

### Effect-size thresholds

The report sets its M18 threshold at d=0.3 and defends it as a boundary between small and medium effects. It cites the Cohen 1988 conventions of d=0.2 small, d=0.5 medium and d=0.8 large. It rejects a reviewer's use of d=0.8 as a floor for biological meaning, because d=0.8 marks a "large" effect and is not the point below which findings are meaningless. [src: gene_function_ecological_agora]

Phase 2 KO results range from d=0.665 (medium-large) to d=3.56 (very large), which the report calls well within the conventionally significant range. M18 passed at d=0.665-3.56 in NB09c, and the NB10 M21 sanity rail reproduced it at full atlas scale. The report uses this to contradict the claim that Phase 2 predictions rest on insignificant foundations. [src: gene_function_ecological_agora]

The mycolic-acid result is weaker. At order rank, d=0.288 falls below the threshold. The report calls this marginal and says it was already recorded as a limitation. The test passes at family rank with d=0.309 through producer_high, consumer_low and Bonferroni-significant criteria, and the order-rank result is weaker but directionally consistent. [src: gene_function_ecological_agora] See [[concepts/clade-level-innovation-signals-and-their-rank-dependence]] and [[entities/mycobacteriaceae]].

The report also cites NB17's producer concordance of r=0.09. It reads this as showing that small effects do not survive at architectural granularity even when reported. The report documents mixed two-component system (TCS) architectural concordance in NB17 and treats Phase 3 as PASS_MIXED in Phase 4. The Bacteroidota PUL hypothesis remains falsified. [src: gene_function_ecological_agora] See [[entities/bacteroidota]].

### Multiple testing

Bonferroni correction is applied per test family. NB11, NB12 and NB16 each have 4 tests at α/4. NB11 used α/4 = 0.0125 for 4 focal tests, NB12 used the same correction, and NB09c used per-pair bootstrap confidence intervals (CIs). [src: gene_function_ecological_agora]

The atlas-wide scores are not confirmatory. The 13.7M scores are exploratory and descriptive by design, under the H0-atlas fallback in plan v2. [src: gene_function_ecological_agora]

M12 governs methodology quality control only. Hypothesis adjudication uses an absolute criterion. [src: gene_function_ecological_agora]

### Sample size and post-hoc optimization

Plan M23 requires n_neg ≥ 20 for primary tests, in response to unstable estimates at n=6 versus n=20. The 3 PASS pairs against tRNA-synth (n=20) survive M23 with stable estimates. [src: gene_function_ecological_agora]

The report answers the concern about cumulative post-hoc optimization of M1-M22 with its "Lessons captured" section, a methodology freeze in plan v2.7, and M23/M24. It says each revision has an explicit NB-diagnostic rationale and is not data accommodation. [src: gene_function_ecological_agora]

### Validation limits

M22 lacks biological validation anchors. The report defers them to Phase 4: P4-D1 (cross-validation with NMDC, MGnify and Fitness Browser) and P4-D3 (explicit reproduction of Alm r ≈ 0.74). [src: gene_function_ecological_agora]

## Cyanobacteria PSII signal across taxonomic ranks

The report's adversarial review (v2.5) examined the Cyanobacteria photosystem II (PSII) signal, which is classified differently at different taxonomic ranks. It treats the class-rank result as statistically defensible and attributes the rank gradient to how PSII is distributed across Cyanobacteria. The sample is small (n=21 PSII targets), and the report itself calls that a real concern. [src: gene_function_ecological_agora]

### Rank gradient

The report classifies Cyanobacteria PSII as STABLE at genus, family and order ranks but INNOVATOR-EXCHANGE at class rank. The v2.5 review asked for a clearer explanation of this gradient; the report subsequently addressed that request in its Phase 4 Adversarial Review 8 response (v3.1). Phase 3 reports Innovator-Exchange as joint Broker OR Open without donor distinction, because M25 was deferred. The plan documents this deferral openly. [src: gene_function_ecological_agora]

The report's explanation rests on how the analyses pool clades. The genus, family and order analyses pool 137, 42 and 19 individual Cyano clades respectively. Most individual genera do not carry the full PSII paralog repertoire, which dilutes the signal. The class rank pools all 21 PSII KOs across the single Cyanobacteriia clade. The report cautions that these are different statistical objects: many clades with variable content versus one clade with pooled content. [src: gene_function_ecological_agora]

The report reads the class-rank verdict as a class-level lineage signature. It reads the gradient as consistent with PSII being a class-wide property in Cyanobacteria, not a genus-wide one. This is the report's interpretation. [src: gene_function_ecological_agora]

### Small-sample defence

At class rank, the report gives Mann–Whitney p=2×10⁻⁵ for producers and p=2×10⁻⁴ for consumers. Both are below the Bonferroni threshold α/4=0.0125. The effect size is d=1.50. The report says the plan's M23 minimum (n_neg ≥ 20 for primary tests) does not directly apply. The PSII test compares Cyanobacteria PSII with an atlas non-housekeeping reference of n_ref ≫ 1000, so the small sample is the target. [src: gene_function_ecological_agora]

The report acknowledges that Cohen's d has higher variance at small N. It argues that a stable d=1.50 with a bootstrap-CI-positive lower bound and p=2×10⁻⁵ is a real effect detected at small N, not inflation by chance. It also says that smaller N accompanying larger d partly reflects that small-N tests need larger d to clear significance. It does not necessarily call this bias. [src: gene_function_ecological_agora]

### Literature support

The report says NB16's 7× lower ancient % in Cyanobacteria is consistent with Ślesak 2024 and Cardona 2018. It reads this as joint support for PSII donor-origin. It verified Ślesak 2024 on PSII evolution, but found a slight page-number error in the reviewer's citation. The actual pages are 1055-1067. The references now include the PubMed-verified Ślesak et al. 2024 (PMID:38439684). [src: gene_function_ecological_agora]

See also [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

## Adversarial review responses, rounds 8 and 9

Adversarial reviews 8 and 9 each raised 3 critical, 4 important and 2 suggested issues, against the v3.0 Final Synthesis and the v3.4 synthesis-complete state respectively. The report answered some issues directly and called others already addressed, deferred or out of scope. Open limits remain: no Sankoff benchmark, no PIC correction and no cross-phase error propagation. [src: gene_function_ecological_agora]

### Review 8 (v3.1)

The auto-verifier resolved 7/7 DOIs and found no reviewer fabrications. C9's numbers (n=2,350, d=0.08 at PSII (photosystem II) genus rank) were accurate per data/p3_phase_gate_decision.json line 34. C7 was already addressed. C8 was partially valid but conflates methodology-revision transparency with multiple-hypothesis testing. The response addressed two of three critical findings and one important finding directly. [src: gene_function_ecological_agora]

On I9 (duplication-transfer-loss, DTL, reconciliation), the report agreed its Sankoff parsimony approximation had no principled benchmark against modern DTL methods, and called the methodology a generation behind the state of the art. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]]. New references:

- Liu et al. (2021): the DTLOR model adds gene origin outside the sampled tree and rearrangement of syntenic regions. [src: gene_function_ecological_agora]
- Kundu and Bansal (2018): many gene trees have multiple optimal rootings. The project's approximation lacks this rooting-uncertainty quantification. [src: gene_function_ecological_agora]

The report's defences are that Sankoff parsimony is tractable at full GTDB scale (17M gain events on an 18,989-leaf tree) where exact DTL is not. It adds that Producer × Participation needs no donor inference and that M22 gives recipient-and-when signal at scale. Cross-validation against Liu 2021 DTLOR or Bansal 2012/2013 SPR-based DTL on a GTDB subset is not in scope. [src: gene_function_ecological_agora]

Items reported as out of scope:

- Mixed-category KOs have a median of 46 architectures/KO versus 1 for PSII. [src: gene_function_ecological_agora] This is exploratory and not pre-registered. AlphaFold or domain-shuffling validation is deferred. [src: gene_function_ecological_agora]
- The pipeline propagates no Phase 1 UniRef50→KO projection, Phase 2 Sankoff, Phase 3 coverage or Phase 4 residualization errors into a unified confidence interval (CI). [src: gene_function_ecological_agora] Monte Carlo propagation would take ~1-2 weeks and was deferred. The report advises weighting findings by convergence across atlas effect-size, ecology grounding and phenotype anchor. [src: gene_function_ecological_agora]
- PaperBLAST, AlphaFold and eggNOG integration is future work. [src: gene_function_ecological_agora]
- The P4-D2 caveat documents a Spark-Connect driver result-size cap (1GB serialized) and pandas spatial-merge out-of-memory thresholds. [src: gene_function_ecological_agora]

Two literature anchors were added. Benzerara et al. (2026) give direct evidence of recent Cyanobacteria → Gammaproteobacteria HGT (horizontal gene transfer) of ccyA, supporting Cyanobacteria as recent-rank donors in NB16. Yu et al. (2025) find vertical inheritance dominates Flagellimonas alginate-locus evolution, complicating "PUL = HGT". The report reads its Bacteroidota PUL result (falsified at the deep-rank absolute-zero criterion, small consumer-z signal) as consistent with more vertical than horizontal evolution at fine resolution. [src: gene_function_ecological_agora] See [[entities/bacteroidota]].

### Review 9 (v3.5)

The auto-verifier resolved 8/8 DOIs. All 4 contradictory-evidence papers were real. One carryover author error (Burch 2023, Dykhuizen DE) was corrected from references.md. [src: gene_function_ecological_agora]

New literature:

- Williams et al. 2024 is a modern reconciliation review. [src: gene_function_ecological_agora] It qualifies the "DTL doesn't scale to GTDB" framing: principled DTL is scaling, but not yet to the full 18,989-leaf tree. [src: gene_function_ecological_agora]
- López Sánchez et al. 2026 present a parallel Sankoff-Rousseau HGT algorithm using KEGG functions. [src: gene_function_ecological_agora] The report proposes benchmarking M22 against it on a shared substrate. [src: gene_function_ecological_agora]
- Gisriel et al. 2023 report within-Cyanobacteria HGT of FaRLiP photosystem I variants. [src: gene_function_ecological_agora] This qualifies but does not contradict the Cardona 2018 PSII donor-origin framing, which concerns PSII core machinery. [src: gene_function_ecological_agora]

Framing changes:

- The report separates pre-registered tests, with Cohen's d thresholds and falsification criteria, from exploratory observations. [src: gene_function_ecological_agora]
- The NB23 biome enrichments (Mycobacteriaceae 7.88× host-pathogen, Cyanobacteriia 2.77× photic aquatic, Bacteroidota 1.40× gut/rumen) show association, not causal mechanism. [src: gene_function_ecological_agora] The report replaces "ecology grounding" with "ecology consistency" or "ecology anchoring", and "grounded in" with "consistent with". [src: gene_function_ecological_agora] Three-substrate convergence does not establish causation. [src: gene_function_ecological_agora] See [[entities/mycobacteriaceae]].

Deferred items:

- M26 donor inference is exploratory. Validation against documented HGT cases is out of scope. [src: gene_function_ecological_agora]
- Bootstrap CIs on M22 attribution are deferred (~50hr compute). [src: gene_function_ecological_agora] leaf_consistency is one proxy: across n=16.7M gain events, per-depth_bin medians run from 0.05 ancient to 0.26 recent. Per-event bootstrap remains future work. [src: gene_function_ecological_agora] See [[entities/leaf-consistency]].
- The v3.4 README documents 5 computational caveats: Spark-Connect result-size cap, pandas spatial-merge OOM, autoBroadcast harmful-default, JupyterHub idle-timeout and driver heap ceiling. [src: gene_function_ecological_agora]

### Carryover items

REVIEW_9 carries forward 15 still-open items from REVIEW_1 through REVIEW_8. [src: gene_function_ecological_agora] The report's responses:

- Methodology revisions are pre-registration corrections, not 25 alternative tests. With 4 pre-registered hypotheses the Bonferroni α is 0.0125, and NB12 (p=1×10⁻⁶), NB16 (p=2.1×10⁻⁵) and P4-D1 (p<10⁻¹¹) survive. The review response itself wrote NB12 as p<10⁻⁶ and NB16 as p<10⁻⁵; the NB12 and NB16 values here are the raw p of the formal tests in the report's multiple-testing correction pass (v3.6), Family 1. [src: gene_function_ecological_agora] Only M14, M21 and M23 are genuine post-hoc metric changes. [src: gene_function_ecological_agora]
- The PSII genus-rank null is expected, since PSII is class-defining per Cardona 2018. [src: gene_function_ecological_agora]
- The parsimony approximation is positioned against Williams 2024, López Sánchez 2026, Liu 2021, Kundu 2018 and Bansal 2012. [src: gene_function_ecological_agora]
- The lineage is methodology generalization of Alm 2006, not point-estimate reproduction. [src: gene_function_ecological_agora]

Four items remain open: sample-size effect inflation, especially PSII n=21; no PIC correction for phylogenetic non-independence; unquantified cross-phase error propagation; and mixed TCS (two-component system) architectural concordance. [src: gene_function_ecological_agora]

## Adversarial review trajectory across rounds

The completed trajectory covers 9 adversarial review rounds; an earlier interim tally in the report counted 8, before REVIEW_9 was integrated in Phase 4 (v3.5, 2026-04-29). [src: gene_function_ecological_agora] Through round 8 the report states that reviewer quality improved monotonically: REVIEW_4, REVIEW_5 and REVIEW_7 contained fabricated citations that were checked via PubMed, while REVIEW_8 had 0 fabrications and 7/7 DOIs auto-verified. A later table extends the trajectory through round 9. [src: gene_function_ecological_agora] See also [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

### Fabricated citations in rounds 4 and 5

REVIEW_4 falsely claimed that Alm 2006 was not cited, although it appears in references.md line 9. REVIEW_5 fabricated a paper, "Mendoza 2020 Hologenome evolution", using a PMID taken from an unrelated quality-of-life study. The report calls plausible-looking fabricated citations a stable failure mode of the `adversarial_project.v1` system prompt under standard depth. It recommends that future milestones treat all reviewer-cited papers carrying quantitative claims as requiring PubMed verification before any project change is made on their basis. [src: gene_function_ecological_agora]

The report's later citation-count table lists the Mendoza 2020 PMID hijack under round 4. That is a slip in the table. The Phase 1B response to REVIEW_4 identifies the Alm 2006 citation-absence claim as its error, and the Phase 2 response to REVIEW_5 identifies the Mendoza PMID hijack. This section assigns Mendoza to round 5. [src: gene_function_ecological_agora]

### Convergence of concerns in rounds 4 to 6

Three rounds converged on a stable set of substantive concerns: small sample size, the cumulative M1-M22 revision pattern, and the need for M22 validation anchors. The report says all were already addressed at plan or report level. [src: gene_function_ecological_agora]

- REVIEW_4 raised 2 new concerns (PIC framing, circular producer-null), 1 fabricated citation (Alm 2006) and a reviewer phase-mixing arithmetic error. [src: gene_function_ecological_agora]
- REVIEW_5 raised 2 new concerns (small-n caveat, M22 validation) and 1 fabricated citation (Mendoza 2020, with a PMID from a Persian quality-of-life paper). [src: gene_function_ecological_agora]
- REVIEW_6 raised 1 new concern (a foundational literature gap, Lawrence 1998 and Jain 1999), had 0 fabrications, and misframed the direction of the C5 complexity hypothesis. [src: gene_function_ecological_agora]

REVIEW_4 and REVIEW_5 each contained one fabricated citation, whereas REVIEW_6 contained none. The report tentatively attributes the improvement to prompt-engineering work on the reviewer skill. The remaining issues were misframing of results (REVIEW_6 C5) and effect-size threshold disagreements (REVIEW_6 C3). The report says clearer framing in the report can address both, with no project-level changes. It concludes that the project stabilized on its supportable claims after three independent adversarial rounds. The standard /submit review (REVIEW.md, 2026-04-27) returned suggestions only, with no critical or important issues. [src: gene_function_ecological_agora]

### Round-by-round record

| Review | Critical findings | Fabrications | Self-flags | Net new value |
|---|---|---|---|---|
| 4 | 5 | 1 (Alm 2006) | 0 | medium; M19/M20 actionable [src: gene_function_ecological_agora] |
| 5 | 5 | 1 (Mendoza 2020 PMID hijack) | 0 | low; M23 actionable [src: gene_function_ecological_agora] |
| 6 | 4 | 0 | 0 | medium; Lawrence 1998 and Jain 1999 [src: gene_function_ecological_agora] |
| 7 | 6 | 1 (Koech 2025) plus 1 PMID error (Burch 2023) | 1, the first | HIGH; Burch 2023, Bansal 2013, Ślesak 2024, Denise 2019 [src: gene_function_ecological_agora] |

The report calls REVIEW_7 the strongest round to that point. It contributed 4 real verified citations directly relevant to the project, and the reviewer's self-flagging of fabrications was a process improvement. [src: gene_function_ecological_agora]

A separate table gives severity and citations by round, 4 to 9:

| Round | Severity | Citations | Note |
|---|---|---|---|
| 4 | 5 | 0 | the report's table lists Mendoza 2020 here; that is a slip, and the round-4 error was the false Alm 2006 claim [src: gene_function_ecological_agora] |
| 5 | 5 | 0 | continued fabrication patterns; Mendoza 2020 PMID hijack belongs here [src: gene_function_ecological_agora] |
| 6 | 4 | 2 (Lawrence 1998, Jain 1999) | first clean citations [src: gene_function_ecological_agora] |
| 7 | 6 | 4 (Burch, Bansal, Ślesak, Denise) plus 1 fabrication (Koech) and 1 PMID error | higher quality; introduced self-flagging [src: gene_function_ecological_agora] |
| 8 | 9 | 7 (Liu, Kundu, Marrakchi, Cardona, Burch, Benzerara, Yu) | 0 fabrications, 7/7 DOIs auto-verified [src: gene_function_ecological_agora] |
| 9 | 9 | 8 (listed as "above" plus Williams, Gisriel, López Sánchez, Gorzynski) | 0 DOI fabrications; 1 author-list hallucination (Burch authors) carried over from the consolidator; substantive flagged citations all real [src: gene_function_ecological_agora] |

### Rounds 8 and 9

The report rates REVIEW_8 the highest-quality round. It had zero fabrications, all citations resolved, all numerical claims verified against project data, and 4 new verified citations. The report acknowledges the C9 critique (PSII, photosystem II, rank-dependence) as substantively correct and now states it explicitly with biological framing. [src: gene_function_ecological_agora] See [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

REVIEW_9 contributed 3 new useful citations (Williams 2024, López Sánchez 2026, Gisriel 2023). Its I10 mycolic sub-clade prompt also produced a refined-effect-size finding. [src: gene_function_ecological_agora]

### Verification protocol

The project's verify-before-acting protocol (memory file `feedback_adversarial_verify_before_acting.md`) was established and reinforced. It caught the REVIEW_4, REVIEW_5 and REVIEW_7 fabrications. The report calls it obsolete for REVIEW_8, because the auto-verifier in the BERIL adversarial review tool catches DOI failures programmatically. The auto-verifier has a limit: it catches DOI fabrications, but author-list hallucinations still need manual verification via `mcp__pubmed__get_article_metadata`. [src: gene_function_ecological_agora]

## Phased project plan and open methodological questions

The report lays out a four-phase plan after its pilot work, with estimated durations of 4, 5, 5 and 2 weeks. Phases 1B, 2 and 3 each list a pre-registered hypothesis. Phase 1A left three methodological questions open. [src: gene_function_ecological_agora] This section describes these original plans and questions. The project later executed them and revised several. NB11 was reframed, NB12 and NB16 were supported, and P4-D3 did not reproduce Alm's r ≈ 0.74. [src: gene_function_ecological_agora]

### Phase 1B: full GTDB UniRef50 atlas (estimated 4 weeks)

The original plan scaled the analysis to all 27,690 GTDB species and the full UniRef50 pool of about 1.5 M unique UniRef50s, with multi-rank producer and consumer scoring. [src: gene_function_ecological_agora] The population actually scored was 18,989 bacterial GTDB representatives × 100,192 targeted UniRef50s, with a 10K-per-class cap. [src: gene_function_ecological_agora] The plan applies three methodological changes: M1 (rank-stratified parent ranks for the consumer null), M2 (a revised negative-control criterion) and M4 (paralog fallback with a sensitivity check). Its pre-registered hypothesis is that Bacteroidota are Innovator-Exchange on PUL CAZymes, tested at a deep-rank category. [src: gene_function_ecological_agora] See [[entities/bacteroidota]].

### Phase 2: KO-resolution functional atlas (estimated 5 weeks)

Phase 2 aggregates the UniRef50 atlas to KO functional categories. It plans a KO-level reproduction of the Alm 2006 TCS (two-component system) HK (histidine kinase) paralog expansion, one of two canonical reproductions under the v2 plan. It will test the headline regulatory-versus-metabolic asymmetry at KEGG BRITE B-level. Its pre-registered hypothesis is that Mycobacteriota are Innovator-Isolated on the mycolic-acid pathway. [src: gene_function_ecological_agora] The regulatory-versus-metabolic hypothesis (NB11) was later reframed (H1 REFRAMED), with consumer d = −0.21 supporting the direction of the Jain 1999 complexity hypothesis at small effect size. [src: gene_function_ecological_agora]

### Phase 3: Pfam architecture census and genus-rank donor inference (estimated 5 weeks)

Phase 3 plans a Pfam multidomain architecture census on the Phase 2 candidate KOs. The original plan added composition-based donor inference at genus rank to give full four-quadrant labels. [src: gene_function_ecological_agora] The report deferred that inference under M25, because per-CDS sequence is absent from the KBase Data Lakehouse queryable schemas. [src: gene_function_ecological_agora] During synthesis it delivered M26 instead, a tree-based parsimony donor inference at genus rank that gives Open, Broker, Sink and Closed labels with explicit ambiguity. [src: gene_function_ecological_agora] M26 is exploratory. Its algebraic donor formula counts every KO-positive genus as a potential donor for family-mates' gains, which biases it toward Open-Innovator dominance. [src: gene_function_ecological_agora]

The plan also called for reproducing Alm 2006 at architectural resolution. An earlier account described that as the resolution Alm 2006 used. The report's close reading corrected this: Alm 2006 worked at the single-domain level (IPR005467 / COG4582), comparable to UniRef50. [src: gene_function_ecological_agora] The architectural backtest is therefore this project's own analysis. [src: gene_function_ecological_agora]

The original Phase 3 hypothesis was that Cyanobacteria are Brokers on PSII (photosystem II) architectures, at genus rank with donor inference. [src: gene_function_ecological_agora] Under the M25 deferral, plan v2.11 reframed it as a donor-undistinguished joint Broker OR Open (Innovator-Exchange) test. [src: gene_function_ecological_agora] NB16 supported the reframed hypothesis at class rank, with producer d=1.50 and consumer d=0.70. [src: gene_function_ecological_agora] NB16 returned STABLE at genus rank, with n=2,350, producer d=+0.08 and consumer d=−0.53. [src: gene_function_ecological_agora] The report treats this genus null as expected, because PSII evolved before Cyanobacteria diversification. [src: gene_function_ecological_agora]

### Phase 4: cross-resolution synthesis (estimated 2 weeks)

Phase 4 plans a concordance and conflict analysis across the UniRef50, KO and Pfam architecture resolutions. Its deliverables are a final atlas heatmap with a directed flow network, verdicts on all four pre-registered hypotheses, and a methodological lesson book with a future-work roadmap. [src: gene_function_ecological_agora]

### Open methodological questions raised by Phase 1A

The report named three questions that Phase 1A left open. Later phases addressed each.

- **M1 at full scale:** Phase 1A asked whether M1's rank-stratified consumer-null parent ranks would reveal an AMR-typical intra-phylum HGT (horizontal gene transfer) signal at full scale, testable in the Phase 1B equivalent of NB02. [src: gene_function_ecological_agora] Phase 1B showed all positive controls, AMR included, at strongly negative consumer z. They failed the absolute Innovator-Exchange criterion. [src: gene_function_ecological_agora] The report excluded AMR from the Phase 2 positive-control panel under M17, because the bakta_amr substrate has Pseudomonadota detection bias: 49% of AMR UniRefs are >50% Pseudomonadota. [src: gene_function_ecological_agora]
- **Cross-rank consumer-z trend:** Phase 1A asked whether the trend from vertical at deep ranks to null at class holds across the full UniRef50 pool or is specific to the pilot. [src: gene_function_ecological_agora] On the targeted Phase 1B panel, M1 rank-stratified parents gave a clean monotone gradient of mean consumer z: −10.48 (genus children, family parents), −6.40 (family, order), −4.18 (order, class) and −1.84 (class, phylum). [src: gene_function_ecological_agora] This result covers the targeted panel, not the full UniRef50 pool.
- **Positive control:** Phase 1A asked whether natural_expansion is the right positive control for full-scale Phase 1B, or whether sampling should cover paralog-count distributions more broadly. [src: gene_function_ecological_agora] The later review response judged natural_expansion circular as producer-null validation, because it is selected for paralog count ≥ 3 and tested with a null designed to detect paralog expansion. The report keeps it only as a metric-direction sanity check. M20 commits Phase 2 to an independent paralog holdout as the load-bearing validation. [src: gene_function_ecological_agora]

## Producer-participation atlas: null models, gates and acquisition-depth signatures

This section covers the producer-participation atlas: the null models behind producer and consumer scores, the phase gates, and the acquisition-depth signature of gene classes. The report records gate verdicts of PASS_WITH_REVISION for Phase 1A → 1B and PASS_REFRAMED for Phase 1B → 2. Its atlas shows the recent-to-ancient gain ratio acting as a function-class signature, with CRISPR-Cas at 24.5×, strict tRNA synthetases at 2.3× and strict RNAP core at 6.4× (NB10b M22 acquisition-depth attribution). [src: gene_function_ecological_agora] The support is the report's own descriptions of its figures and data tables, and the report states the validation interpretations itself.

### Producer null
The Phase 1A pilot built the producer null from neutral-family UniRef50 paralog-count means and standard deviations. These were computed for each rank × prevalence_bin cohort. All bins had ≥30 cohort members at all 5 ranks. The report reads this as showing that producer-z scoring against this null is statistically tractable. [src: gene_function_ecological_agora]

### Consumer null and its replacement
The pilot consumer null permuted UniRef50 prevalence patterns. The consumer score was the z-versus-permutation. The report later replaced this single-rank version with the NB08c Sankoff parsimony diagnostic (M14), which uses tree-aware reconciliation. The pilot version is kept for provenance. NB08c recovers the H1 direction, and the NB08b discrimination analysis sits alongside it in Phase 1B. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]].

### Control classes in the pilot
The pilot used boxplots of paralog count per UniRef50 within control classes, on 1K species × 1.2K UniRef50. Natural_expansion showed the wide distribution expected of paralog-rich families. The AMR and CRISPR-Cas positive controls showed modest paralog inflation. Negative controls clustered tightly at 1 paralog, consistent with single-copy housekeeping. [src: gene_function_ecological_agora]

### Gates
The gate verdicts, by phase:

- **Phase 1A → 1B:** PASS_WITH_REVISION (notebook 04). [src: gene_function_ecological_agora]
- **Phase 1B → 2:** PASS_REFRAMED via a tree-aware diagnostic (notebook 08). The verdict is recorded in a 1-row summary file. [src: gene_function_ecological_agora]
- **Phase 2 amplification gate:** The KO atlas extraction and M18 amplification gate notebooks record PASS at d=0.65–3.56. [src: gene_function_ecological_agora]
- **NB11 Tier-1 regulatory-versus-metabolic diagnostic:** REFRAMED, in the complexity-hypothesis direction. [src: gene_function_ecological_agora] See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

In P4-D5, D2 annotation-density residualization preserved all hypothesis verdicts. The output is a 13.74M-row residualized atlas plus 8 replication rows. The report treats convergence across independent measurement substrates as supporting robust verdicts. [src: gene_function_ecological_agora] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

### Acquisition-depth signatures
The ratio of recent to ancient gains is itself a function-class signature. CRISPR-Cas has a 24.5× ratio, which the report characterizes as HGT-active. [src: gene_function_ecological_agora] Housekeeping classes do not all sit near 1× in the NB10b M22 attribution. Strict tRNA synthetases have a ratio of 2.3× (24.7 / 10.7), described as the most ancient-skewed and consistent with universal vertical inheritance. Strict RNAP core has a ratio of 6.4× (38.5 / 6.0). [src: gene_function_ecological_agora] The report's synthesis prose describes housekeeping classes as near 1×, and the class-specific values above do not match that wording. [src: gene_function_ecological_agora] See [[entities/crispr-cas]].

The family-rank atlas heatmap shows elevated Innovator-* fractions for AMR and CRISPR-Cas in Cyanobacteriota and Actinomycetota. Housekeeping classes show low Innovator-* fractions across the board. [src: gene_function_ecological_agora]

### leaf_consistency
Leaf_consistency is the fraction of species in a recipient clade that carry the KO. Its mean is 0.34 for recent gains and 0.20 for ancient gains, a monotonic trend. The report says this validates the M22 depth signal. It also says the signal validates the housekeeping-versus-HGT-active framework independently. The report's explanation is that deeper gains diversify with subsequent loss, while recent gains land in clades where the KO is propagated. [src: gene_function_ecological_agora] This is the report's interpretation. See [[entities/leaf-consistency]].

### Data deliverables
The deep-rank P×P atlas has 13.74M rows. By category it holds Innovator-Isolated 803K, Innovator-Exchange 50K, Sink-Broker-Exchange 742K, Stable 11.83M and Insufficient-Data 315K. [src: gene_function_ecological_agora]

The per-event uncertainty table has 17.07M M22 gain events. Their n_leaves_under has a median of 10 and a 75th percentile of 39. Leaf_consistency coverage is 97.8%. A 13.75M-row lookup holds species-with-KO over total-clade-species for each rank × clade × ko. [src: gene_function_ecological_agora]

Phase 1B data files:

- 1.54M species–UniRef50 presence and paralog rows at full GTDB scale. [src: gene_function_ecological_agora]
- 18,989 qualified species representatives. [src: gene_function_ecological_agora]
- A 100,192-row UniRef50 panel with control_class. [src: gene_function_ecological_agora]
- 1.29M per-(rank, clade, UniRef50) producer and consumer z rows. [src: gene_function_ecological_agora]

The Phase 1A pilot files hold 1K–9K rows. At the interim v3.2 pass, the NB28 synthesis had 6 data deliverables and 7 figures. [src: gene_function_ecological_agora] The final data catalog lists 11 synthesis figures from NB28d/f, which include H3-B, S7 and S8. [src: gene_function_ecological_agora]

### Caveats
The single-rank consumer null is superseded and kept only for provenance. The pilot-stage "validation" statements are the report's interpretations of its diagnostic figures. [src: gene_function_ecological_agora]

## Lineage-specific Innovator-Exchange tests and Phase 3 architecture census

This section covers the report's Mycobacteriaceae × mycolic-acid test (NB12), its Cyanobacteriia × photosystem II (PSII) Innovator-Exchange test and its Bacteroidota polysaccharide-utilization loci (PUL) Innovator-Exchange test, plus the Phase 3 architecture census. Phase 3 closes with a PASS_MIXED gate verdict. [src: gene_function_ecological_agora] Most claims here are catalog entries and figure annotations, and several give verdicts without the underlying statistics.

### Lineage-specific tests

The Mycobacteriaceae × mycolic-acid test (NB12) records H1 as SUPPORTED at family and order ranks. Its outputs hold per-rank producer d, consumer d, Mann-Whitney p and verdict, a Producer × Participation breakdown, and full test parameters with acquisition-depth profiles. The notebook ran as a script in 9.4 s. A deep-rank Bacteroidota PUL Innovator-Exchange test is a separate Phase 1B notebook. [src: gene_function_ecological_agora]

Within [[entities/mycobacteriaceae]], mycolic LC is 0.15, below the atlas reference of 0.20. The report reads this as mycolic-acid-positive species forming a sub-clade. Follow-up files answer REVIEW_9 I10: Cohen's d at family, all-genus, mycolic-positive sub-clade and mycolic-low sub-clade ranks (8 rows), per-genus mean leaf_consistency on the mycolic KO panel (13 rows), and an NB29 audit log with sub-clade composition. [src: gene_function_ecological_agora]

For Cyanobacteriia × PSII, H1 is SUPPORTED at class rank. [src: gene_function_ecological_agora] Producer Cohen's d depends strongly on rank:

| Rank | n | Producer d | Verdict |
|---|---|---|---|
| Genus | 2,350 | 0.08 | STABLE [src: gene_function_ecological_agora] |
| Class | 21 | 1.50 | INNOVATOR-EXCHANGE [src: gene_function_ecological_agora] |
| Phylum | 21 | 1.60 | INNOVATOR-ISOLATED [src: gene_function_ecological_agora] |

The report treats PSII as a class-defining innovation following Cardona 2018. Under that framing the class-rank verdict is biologically appropriate and the genus null is expected. It reads PSII LC=0.88 as confirming class-defining innovation, and PUL LC=0.41 as a phylum tendency. Per-test NB16 results are stored in a dedicated output set. [src: gene_function_ecological_agora] See [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

### Genus-rank quadrants

In the genus-rank quadrant summary, Mycobacteriaceae shows Open-Innovator dominance (75%), consistent with NB12 and the tree-proxy. [src: gene_function_ecological_agora] Open-Innovator is a plurality for Cyanobacteriia and a majority for Bacteroidota, according to the quadrant table in the report's M26 tree-based parsimony donor inference at genus rank (NB28 final synthesis outputs). Both lineages carry a Broker / Sink tail that the report interprets as environment-driven flow. [src: gene_function_ecological_agora]

### Phase 3 architecture census

Phase 3 began with a Pfam substrate audit (33 rows) that chose interproscan_domains over bakta_pfam_domains. Candidate selection took 10,750 KOs from atlas off-(low,low). The architecture census covered 4 focused subsets. It found architectural promiscuity of 46 archs/KO for the mixed set versus 1 for PSII. [src: gene_function_ecological_agora]

### Phase 4 inputs and the gate

The gate verdict is PASS_MIXED. The M26 tree-proxy donor inference at genus rank has 4.06M rows on the Phase 3 candidate set. Its labels are Open-Innovator 2.38M, Broker 153K, Sink 182K, and Closed-Stable / Insufficient 1.34M. Confidence is high for 1.36M rows, medium for 646K and low for 711K. [src: gene_function_ecological_agora]

The concordance-weighted atlas has 8.64M rows, split into agree 169K, conflict 2.55M and insufficient 5.92M. The 2.55M conflicts are per-tuple disagreements. Most are the expected "deep-stable + genus-active" rank relationship rather than real conflicts, and about 22K are real rank-dependent conflicts. [src: gene_function_ecological_agora]

## Environment, mobile-element and Alm 2006 tests of the atlas in Phase 4

The Phase 4 tests in this report cover environment grounding (P4-D1), mobile-element context (P4-D2), the Alm 2006 reproduction (P4-D3) and pangenome openness (P4-D4). The Alm 2006 r ≈ 0.74 reproduction is recorded as NOT REPRODUCED, and the pangenome-openness comparison is an informative null. The formal verdict file records H2 as SUPPORTED and H3 as SUPPORTED at class. [src: gene_function_ecological_agora] This section rests on cataloged data files, notebooks and source tables. Their quoted descriptions give dimensions and verdict labels, not full methods.

### Environment grounding substrates (P4-D1)

The report assembled several Lakehouse tables to ground species in environment and phenotype. Coverage differs by source, from 100% of genomes for BioSample mapping to 9.4% of species for NMDC. [src: gene_function_ecological_agora]

- Per-genome BioSample mapping is 100%. [src: gene_function_ecological_agora]
- The BioSample environmental metadata are a 4.1M-row EAV table. Coverage is 76.8% for isolation_source, 88.8% for geo_loc_name, 48.6% for env_broad_scale and 47.3% for lat_lon. [src: gene_function_ecological_agora]
- AlphaEarth 64-dimension environment vectors cover 27.2%. [src: gene_function_ecological_agora]
- MGnify biome labels cover 28.4% of species across 18 biomes. [src: gene_function_ecological_agora]
- BacDive phenotype anchoring covers 32% of species via a GCF→GCA fallback. [src: gene_function_ecological_agora]
- NMDC sample-level taxa enrichment covers 9.4% of species. [src: gene_function_ecological_agora]
- The Fitness Browser BBH cross-walk covers 35 species and is used for point-validation. [src: gene_function_ecological_agora]

The derived datasets follow from these sources.

- The joined per-species environment table is 18,992 × 97. It combines the ncbi_env EAV pivot, AlphaEarth, MGnify biome and isolation_source. [src: gene_function_ecological_agora]
- The BacDive metabolite, physiology and enzyme tables hold 137K, 6K and 94K rows, joined to 6,066 P1B species. [src: gene_function_ecological_agora]
- The AlphaEarth k=10 K-means clustering has 5,157 rows. [src: gene_function_ecological_agora]
- Six Fisher's exact tests cover the pre-registered Cyano/Mycobac/Bacteroidota hypotheses against expected biomes. [src: gene_function_ecological_agora]

Scripts for this work cover the feasibility audit (BacDive accession format, the MGnify catalog and the pangenome.ncbi_env audit), the environment pull with biome enrichment tests, BacDive anchoring and AlphaEarth clustering. [src: gene_function_ecological_agora] See [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures]].

### Mobile-element tests (P4-D2)

The cross-walk uses 1B feature records with start, end, strand and contig. A 1B-row name table maps pangenome gene_id to feature_id. The (KO × genus) table has 3.94M rows and an atlas baseline of 1.37% MGE-machinery fraction. A recent-gain table holds 7.95M rows with per-hypothesis breakdowns. [src: gene_function_ecological_agora]

In the PSII neighborhood table of 26,864 focal features, 10.91% have an MGE neighbor within ±5kb. The report describes this as at the Poisson baseline. The P4-D2 scripts cover MGE context and the gene-neighborhood pipeline iterations. [src: gene_function_ecological_agora] See [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]].

### Alm 2006 reproduction and openness (P4-D3, P4-D4)

The Alm 2006 reproduction failed. The P4-D3 r ≈ 0.74 result is recorded as NOT REPRODUCED, with r=0.10-0.29. The output files hold 18,989 per-species rows of HPK (histidine kinase) count versus recent-LSE, plus 4 rows for four reproduction framings. All framings have r<0.30. [src: gene_function_ecological_agora]

In contrast, the NB17 TCS HK architectural back-test reports consumer concordance r=0.67. [src: gene_function_ecological_agora]

The comparison of pangenome openness with the M22 recent-gain rate is an informative null at atlas scale. Its files hold 3,539 + 894 rows. [src: gene_function_ecological_agora] See [[concepts/pangenome-openness-and-its-correlates]].

### Verdicts

The verdict file has 5 rows covering atlas, ecology, phenotype, MGE and disposition. The verdicts are H1 qualified pass, H2 SUPPORTED, H3 SUPPORTED at class, H4 NOT REPRODUCED and NB11 REFRAMED. [src: gene_function_ecological_agora] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

## Source tables, adversarial review, methodology revisions and reproduction limits

This section covers the source tables the report draws on, its adversarial review trail, its methodology revisions and the limits on reproducing it. The report documents 25 methodology revisions and 8 preserved adversarial review files. It also gives a cold-start runtime of ~6–8 hours and lists Spark and notebook-session constraints with workarounds. [src: gene_function_ecological_agora]

### Source tables

The core scaffold comes from the KBase Data Lakehouse database [[entities/kbase-ke-pangenome]]. The `genome`, `gtdb_species_clade`, `gtdb_taxonomy_r214v1`, `gtdb_metadata` and `pangenome` tables give 293K genomes across 27,690 species, with per-genome quality, per-species pangenome size and isolation_source as the environment label. [src: gene_function_ecological_agora]

- **Cluster membership:** `gene_cluster`, `gene_genecluster_junction` and `gene` give species-specific gene cluster membership, with ~1B junction rows. [src: gene_function_ecological_agora]
- **Bakta tables:** `bakta_annotations`, `bakta_db_xrefs`, `bakta_pfam_domains` and `bakta_amr` hold the Bakta v1.12.0 reannotation of 132M cluster representatives, UniRef tier mapping, AMR-Finder products and Pfam hits. [src: gene_function_ecological_agora]
  - `bakta_db_xrefs` gives UniRef50, UniRef90 and UniRef100 mapping per gene_cluster. These are the `db = 'UniRef'` rows, with the tier embedded in the accession. [src: gene_function_ecological_agora]
  - `bakta_amr` is the source of AMR positive controls. [src: gene_function_ecological_agora]
- **eggNOG-mapper:** `eggnog_mapper_annotations` gives KO, COG, KEGG_Pathway and BRITE annotation per gene_cluster. [src: gene_function_ecological_agora] It also gives PFAMs, which serve as a domain-name fallback for control detection. [src: gene_function_ecological_agora]
- **InterProScan:** `interproscan_domains`, `interproscan_go` and `interproscan_pathways` give authoritative Pfam annotation (833M hits, 83.8% cluster coverage), GO, and MetaCyc plus KEGG pathways. [src: gene_function_ecological_agora] The report uses `interproscan_domains` for accession-based control detection. [src: gene_function_ecological_agora] `interproscan_go` gives per-cluster GO terms. [src: gene_function_ecological_agora] `interproscan_pathways` gives MetaCyc and KEGG pathway annotation. [src: gene_function_ecological_agora]
- **Phylogeny:** `phylogenetic_tree` and `phylogenetic_tree_distance_pairs` supply the GTDB-r214 species tree for Sankoff parsimony and per-species distance pairs. [src: gene_function_ecological_agora]
- **UniRef references:** `kbase_uniref50` and `kbase_uniref90` are small UniRef cluster reference tables. [src: gene_function_ecological_agora]

Most data files are gitignored and are planned for archival to `microbialdiscoveryforge` MinIO on submission. The JSON audit logs and `p1a_phase_gate_summary.md` are committed to git. [src: gene_function_ecological_agora]

### Adversarial review trail

The report keeps 8 adversarial review files, ADVERSARIAL_REVIEW_1.md through ADVERSARIAL_REVIEW_8.md, as an audit trail, with response sections in REPORT.md by phase. The deliverables tally counts 7 integrated adversarial reviews, from REVIEW_1 at plan stage through REVIEW_7 at Phase 3 closure. [src: gene_function_ecological_agora]

REVIEW_8 had 0 fabrications and 7/7 DOIs auto-verified, which the report calls its highest-quality round to date. A standard review dated 2026-04-29 called the project "exceptionally comprehensive ... model for computational reproducibility". It made 5 nice-to-have suggestions and found no critical or important issues. [src: gene_function_ecological_agora]

The report records three reviewer-side fabrications: the Mendoza 2020 PMID-hijack at REVIEW_5, Koech 2025 at REVIEW_7, and a Burch 2023 PMID error at REVIEW_7. The report also states that a verify-before-acting protocol was established and reinforced, and that reviewer self-flagging of fabrications is now active. [src: gene_function_ecological_agora] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]] for the wider discussion.

The report integrated these literature citations as biological or methodological context for the atlas findings: Phillips 2012, Marrakchi 2014, Lawrence 1998, Jain 1999, Cardona 2018, Bansal 2012/2013, Burch 2023, Ślesak 2024 and Denise 2019. [src: gene_function_ecological_agora]

### Methodology revisions

The report documents 25 revisions (M1–M25) in the RESEARCH_PLAN.md revision history, each with its rationale and triggering observation. Three were pre-registration omissions that were surfaced and corrected as project-discipline lessons: M2 dosage biology, M12 absolute-zero criterion, and M14 misreading of Alm 2006. [src: gene_function_ecological_agora]

### Reproduction and runtime limits

A cold start of the whole project takes ~6–8 hours of wall time, about 3h Spark-side and about 5h pandas-side. With cached intermediate parquets, the synthesis pass (NB28a → 28f) takes ~5 minutes. README.md#reproduction gives per-notebook runtime estimates and Spark-versus-local annotations. [src: gene_function_ecological_agora]

The report names these constraints and workarounds (see also [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]]):

| Constraint | Workaround or note |
|---|---|
| Spark-Connect driver result-size cap of 1 GB serialized [src: gene_function_ecological_agora] | MinIO staging: coalesce, write parquet, read locally [src: gene_function_ecological_agora] |
| Pandas spatial-merge out-of-memory at ~10M+ rows, hit at NB26h (Bacteroidota PUL gene neighborhood, 723K × 210K contigs) [src: gene_function_ecological_agora] | Batched processing or full-Spark Stage 6 [src: gene_function_ecological_agora] |
| Spark `autoBroadcastJoinThreshold = -1` is harmful; NB10 hung 17+ min until it was removed [src: gene_function_ecological_agora] | Remove the setting [src: gene_function_ecological_agora] |
| JupyterHub idle timeout of ~17–25 min [src: gene_function_ecological_agora] | Convert .ipynb to .py, run with nohup, use intermediate parquets (used for NB10, 10b, 26) [src: gene_function_ecological_agora] |
| Default driver heap ceiling of `-Xmx4g` [src: gene_function_ecological_agora] | Raise it via the environment for heavy coalesce writes [src: gene_function_ecological_agora] |

The report presents these as reusable patterns for future BERIL projects at similar scale: 1B-row table joins, 28M-row species-level data and 17M event attribution. [src: gene_function_ecological_agora]

## Data files, notebooks and scripts

The report provides 28 notebooks plus 6 helper and finalize scripts across Phases 1A through 4. [src: gene_function_ecological_agora] Its main data products are listed below with their roles.

The 28M-row `data/p2_ko_assignments.parquet` holds per-(species, KO) presence and is the substrate for the atlas. `data/p2_ko_atlas.parquet` holds 13.74M per-(rank × clade × KO) producer and participation rows. `data/p2_m22_gains_attributed.parquet` holds 17M Sankoff gain events with recipient-rank attribution and acquisition-depth bins. `data/p2_m22_acquisition_profile.parquet` is described as the v2.9 atlas core. `data/p4d1_env_per_species.parquet` has 18,992 species × 97 environmental attributes. `data/p4d2_ko_genus_mge.parquet` has 3.9M (KO × genus) MGE-machinery fractions. [src: gene_function_ecological_agora]

Notebooks 09–18 hold the Phase 2/3 analyses, and notebooks 19–26 hold the Phase 4 deliverables. The NB28 synthesis is reported as 5 deliverables plus 1 lookup parquet. [src: gene_function_ecological_agora]

## Caveats and Open Work

- The Alm 2006 point estimate did not survive scaling from 207 to 18,989 genomes. [src: gene_function_ecological_agora]
- The Mycobacteriaceae family-rank finding is driven by a mycolic-acid-positive sub-clade, not the whole family. [src: gene_function_ecological_agora] The consumer signal vanishes at genus rank (d=+0.006 versus d=−0.193 at family rank). [src: gene_function_ecological_agora]
- PSII support is donor-undistinguished. [src: gene_function_ecological_agora]
- Composition-based donor inference (M25) was deferred because per-CDS sequence is absent from queryable schemas. [src: gene_function_ecological_agora]
- M26 donor labels are exploratory. [src: gene_function_ecological_agora]
- AleRax / ALE does not run at full GTDB scale. Four-quadrant labels exist only at genus rank for the Phase 3 candidate set of ~10K KOs. [src: gene_function_ecological_agora]
- Gene-neighborhood analysis at scale was deferred. [src: gene_function_ecological_agora] The Bacteroidota PUL scan failed with out-of-memory errors and was deferred for scale, while the Mycobacteriaceae sampled run never started. [src: gene_function_ecological_agora] The PSII gene-neighborhood check found 10.91% with an MGE neighbor, at random baseline. [src: gene_function_ecological_agora]
- PIC correction for phylogenetic non-independence is not implemented, and cross-phase error propagation is unquantified. [src: gene_function_ecological_agora]
- The 13.7M atlas scores are exploratory and descriptive by design. [src: gene_function_ecological_agora]
- MGnify metadata was used only as categorical biome labels with 28% species coverage. [src: gene_function_ecological_agora]
- BacDive covers 32% of atlas species, and only 4 Cyanobacteriia species. [src: gene_function_ecological_agora]
- Bootstrap confidence intervals on M22 attribution are deferred (~50hr compute). [src: gene_function_ecological_agora]

## Slots Into

- [[concepts/clade-level-innovation-signals-and-their-rank-dependence]]: PSII is Innovator-Exchange at class rank but STABLE at genus, family and order ranks. [src: gene_function_ecological_agora]
- [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]]: Sankoff d=0.146 at UniRef50 amplified at KO level. [src: gene_function_ecological_agora]
- [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]]: NB11 shows a small effect, below d ≥ 0.3, which the report reads as consistent with the hypothesis. [src: gene_function_ecological_agora]
- [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures]]: all three atlas findings ground in expected biomes. [src: gene_function_ecological_agora]
- [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]]: near-zero MGE-machinery rates for the hypothesis KO sets. [src: gene_function_ecological_agora]
- [[concepts/pangenome-openness-and-its-correlates]]: openness does not correlate with recent gains across 894 genera. [src: gene_function_ecological_agora]
- [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]]: 14 of 16 tests survive Bonferroni, and 8 review rounds were integrated. [src: gene_function_ecological_agora]
