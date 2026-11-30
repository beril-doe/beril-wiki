---
type: "Concept"
description: "Whether Crohn's-associated pathobionts co-cluster in single ecological modules, and whether coupling to butyrate-producing commensals reflects cross-feeding or shared environment; covers consequences for multi-target cocktails and collateral depletion."
sources: ["summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md"]
---
# Pathobiont co-occurrence modules versus cross-feeding with commensals

This page asks two linked questions from the IBD phage-targeting project. Do Crohn's disease (CD)-associated pathobionts sit in one co-occurrence module? Is their coupling to the butyrate-producer Anaerostipes caccae cross-feeding, or just a shared environment? The module result repeats across subnets. The cross-feeding idea was proposed and then not supported by paired sample-level data, so shared environment is the current reading and the more parsimonious one. [src: ibd_phage_targeting] All of this comes from one project. See [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]] and [[summaries/ibd_phage_targeting__REPORT]].

## Pathobionts co-cluster in one module

In every NB06 subnet, 4–5 of 6 actionable Tier-A candidates fell into a single pathobiont module of 57–84 nodes. The networks used centered log-ratio (CLR) transformation, Spearman correlation and Louvain clustering. They gave 3–7 modules per subnet. The report reads this as one ecologically linked co-occurrence module within CD ecotypes. It concludes that multi-target cocktails are appropriate. [src: ibd_phage_targeting]

Network sizes and pathobiont modules:

- E1_all: 2,601 samples, 318 nodes, 28,730 edges, 6 modules. [src: ibd_phage_targeting] Pathobiont module 1 had size 84 and held E. lenta, E. bolteae, F. plautii, H. hathewayi and M. gnavus. [src: ibd_phage_targeting]
- E1_CD: pathobiont module 0 had size 75 with the same actionable set. [src: ibd_phage_targeting]
- E3_all: 1,364 samples, 296 nodes, 30,453 edges, 3 modules. [src: ibd_phage_targeting]
- E3_CD: 605 samples, 252 nodes, 19,909 edges, 7 modules. [src: ibd_phage_targeting] Pathobiont module 1 had size 57 and held E. lenta, E. coli, H. hathewayi and M. gnavus. [src: ibd_phage_targeting]

The per-ecotype target lists are E1_CD module 0 (H. hathewayi, F. plautii, E. bolteae, E. lenta, M. gnavus) and E3_CD module 1 (E. lenta, H. hathewayi, E. coli, M. gnavus). [src: ibd_phage_targeting]

A caveat limits the result. The raw mean of actionable species per module was 1.38 on E1_all plus E3_all, below the plan's bar of ≥ 2. The report says the signal is not spread evenly across modules. [src: ibd_phage_targeting]

Membership depends on ecotype. F. plautii is in the main pathobiont module in E1 but in the generalist module in E3. E. coli is in the pathobiont module only in E3. The report considers this consistent with AIEC (adherent-invasive Escherichia coli) being more characteristic of severe, Bacteroides-expanded E3. The report flags this as relevant to per-patient cocktail specificity. [src: ibd_phage_targeting]

A second method points the same way. All 6 actionable Tier-A species load positive (CD direction) on HMP2 CC1, a canonical correlation analysis (CCA) factor. The report calls this an independent rediscovery of the module structure. Ecotype structure is implicit in the loadings: E1 and E3 species load positive and E0-commensal species load negative. [src: ibd_phage_targeting]

The report suggests that shared conditions, likely bile-acid dysregulation and low-oxygen inflammation, favour these species. It also suggests a cocktail hitting 3+ of them would have compounding effects. [src: ibd_phage_targeting] This is an interpretation, not a measured effect. Co-occurrence is also only correlation and does not prove direct interaction. [src: genotype_to_phenotype_enigma]

## Cross-feeding with butyrate-producing commensals

The cross-feeding idea was reasonable at first and was then not supported. NB07c found strong A. caccae coupling with pathobionts in E1_CD: ρ +0.39 with E. bolteae, +0.33 with H. hathewayi, +0.31 with M. gnavus and +0.29 with F. plautii. The report read this pattern as butyrate-producer cross-feeding on pathobiont-released mucin sugars, bile-acid metabolites and lactate. It also argued that the mechanism is not iron-mediated. A. caccae has a mean iron-pathway correlation of +0.13 over 15 pathways, against +0.45 for E. coli. [src: ibd_phage_targeting]

NB07c itself could not separate cross-feeding from shared-environment co-response. It deferred that question to NB09c. NB09c then rejected cross-feeding, with only 7 strict triangles. Lactate had opposite signs for A. caccae and the pathobionts. None of the 7 candidates was a butyrogenic intermediate. The report states that paired sample-level data do not support the cross-feeding hypothesis. It reframes the coupling as shared-environment co-occurrence in healthy or normobiotic samples. [src: ibd_phage_targeting]

A cohort-level result is inconclusive rather than confirming either side. In HMP2 subject-level CD versus nonIBD, 0 of 14 SCFAs were differentially abundant, and butyrate did not reach FDR<0.10. The report says this means cross-feeding cannot be confirmed through cohort-level butyrate differential abundance. It notes that depleting A. caccae might not change cohort-level butyrate, and that the within-sample paired test is the right test for the causal claim. [src: ibd_phage_targeting]

A weak butyrate signal adds a limit. The significant HMP2 butyrate × A. caccae association is +0.10, which the report calls very weak, although it is consistent with A. caccae producing butyrate at the population level. The report attributes the weakness partly to methods, since HMP2 liquid chromatography-mass spectrometry (LC-MS) undersamples short-chain fatty acids and detected only butyrate and propionate. It also attributes it partly to a gut butyrate pool dominated by Faecalibacterium and Roseburia. [src: ibd_phage_targeting]

### Ecotype limits

The coupling is clean only in E1_CD. NB07c judged H3a-new partially supported: 4 strong-positive, sign-concordant A. caccae pairs in E1_CD, but no metabolic-coupling structure among E3_CD anchors. In E3_CD only Lactonifactor × E. lenta is strong, at ρ_meta = +0.27. The oral Actinomyces anchors couple weakly, at ~ρ=0.17–0.19. The report treats the cocktail implication as E1-specific. It suggests UC Davis E3 patients (31 % of the cohort) may need a different module-anchor design framework. The report attributes the PARTIAL verdicts (H3e, H3a-new) to single-cohort data scope, not biological refutation. Bacteroides nordii × M. gnavus coupling was negative (−0.21), read as niche competition. [src: ibd_phage_targeting]

## Consequences for cocktails and collateral depletion

Butyrate producers share the pathobiont niche. Butyricicoccus pullicaecorum and A. caccae are top-degree hubs in the E3 pathobiont module, not in a separate healthy-commensal module. They are CD-depleted in most pooled analyses. In E1_all module 1 the top-degree non-Tier-A hubs were Firmicutes bacterium CAG 110, Collinsella massiliensis and Phascolarctobacterium sp CAG 266. The report therefore cautions against "preserve butyrate-producers" as a naive goal, since they may track with pathobionts. [src: ibd_phage_targeting]

The collateral-cost concern was raised before the cross-feeding rejection. The report proposed a per-target ecological-cost annotation because depleting pathobionts might remove anti-inflammatory commensals through substrate loss. It warned that incidental loss of A. caccae, the only genuine butyrate producer among the module-anchor commensals, could partly offset the cocktail's benefit. After NB09c, the primary annotation became a bile-acid coupling cost. [src: ibd_phage_targeting] A general rule from the digest is that target depletion should not be the only optimization criterion. Losses of 7α-dehydroxylation or butyrogenesis count as costs. [src: discoveries] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]].

A related caution from another project is that high trait-condition correlations may reflect compositional coupling from shared genera rather than independent validation. [src: functional_dark_matter]

## Open Directions

- Test the shared-environment reading directly. Fit the E1_CD A. caccae × pathobiont pairs with covariates for inflammation, bile-acid and oxygen proxies, and see whether the coupling disappears.
- Repeat the paired sample-level triangle test in a second cohort. This would tell whether the NB09c null is a single-cohort data-scope limit.
- Measure butyrate with a targeted short-chain fatty acid assay in paired samples. This would show whether the weak HMP2 butyrate signal comes from LC-MS undersampling.
- Test whether E3 modules show metabolic structure with oral-taxa-aware or stratified analysis. This would settle whether E1-specific cocktail rules fail in E3.
- Check the ecotype switching of F. plautii and E. coli with bootstrapped module stability. This would show whether per-patient cocktail specificity is robust.
- Quantify collateral depletion by simulating removal of 3+ module members and tracking A. caccae and bile-acid transformers in the network.
