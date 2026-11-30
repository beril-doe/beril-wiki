---
type: "Concept"
description: "How method choice (multivariate versus univariate) must match sample size when linking gene presence to metabolite production or consumption in a handful of strains; it stops at growth-phenotype prediction."
sources: ["summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Gene-metabolite association discovery in small exometabolomic datasets

In a handful of strains, the choice of method decides whether gene-metabolite links can be found at all. In the ENIGMA-linked Web of Microbes (WoM) analysis, multivariate gradient boosted decision trees (GBDT) failed at n=6, while univariate per-metabolite correlation recovered 940 associations. [src: genotype_to_phenotype_enigma] The evidence for this comes from one report, [[summaries/genotype_to_phenotype_enigma__REPORT]], on one six-strain dataset. Other reports add caveats about small samples: no Harvard Forest metabolite passed BH-FDR at the available sample size [src: harvard_forest_warming], and the WoM explorer report calls its 37 organisms (20 experimental) too few for statistical analyses across organism groups. [src: webofmicrobes_explorer]

## Multivariate failure and univariate success at n=6

Exometabolomic prediction for WoM (6 strains, 105 metabolites) failed under multivariate GBDT but succeeded under univariate per-metabolite correlation. The GBDT result was an AUC (area under curve) of 0.500. Univariate point-biserial correlation between KO (KEGG ortholog) presence and metabolite production found 940 strong associations (|r| > 0.7). They covered all 62 variable metabolites. [src: genotype_to_phenotype_enigma]

The feature set was small and focused. It held 156 KOs with significant rich-media fitness effects in Pseudomonas Fitness Browser (FB) anchor organisms, filtered to those variable across the 6 WoM strains. [src: genotype_to_phenotype_enigma]

The report's notebook NB08 records the same result: GBDT failure at n=6 and 940 KO-metabolite associations across 62/62 variable metabolites. [src: genotype_to_phenotype_enigma]

## What the associations look like

The 940 associations split into 454 production associations and 486 consumption associations. In a production association, KO presence accompanies metabolite production. In a consumption association, it accompanies consumption or degradation. [src: genotype_to_phenotype_enigma]

Examples of production links:
- K01048 (PAPS synthase) with taurine. [src: genotype_to_phenotype_enigma]
- K05710 (thymidine phosphorylase) with thymine. [src: genotype_to_phenotype_enigma]

Examples of consumption links:
- K02613 (lactate permease) with lactate. [src: genotype_to_phenotype_enigma]
- K07334 (xanthine oxidase) with hypoxanthine. [src: genotype_to_phenotype_enigma]

The report calls these associations mechanistic. [src: genotype_to_phenotype_enigma]

## Matching method to sample size

The report concludes that the method must match the sample size and biological resolution. For cross-genus growth prediction (n=46K pairs), multivariate GBDT identifies condition-specific features. For within-genus metabolite prediction (n=6 strains), univariate correlation recovers signal that multivariate models miss. The report therefore holds that gene content explains both growth and metabolite production when the method fits the data. [src: genotype_to_phenotype_enigma]

The two feature sets differ. Growth-predictive cross-genus KOs and metabolite-production-associated within-genus KOs are different sets (Spearman rho=0.043). The report says they answer different questions. [src: genotype_to_phenotype_enigma]

## Related limits from other reports

Small samples limit inference in other datasets too. In the Harvard Forest warming data, no individual metabolite passed BH-FDR (Benjamini-Hochberg false discovery rate) at the available sample size. Several had nominal Fisher p<0.10. [src: harvard_forest_warming] The WoM explorer report calls its 37 organisms (20 experimental) too few for statistical analyses across organism groups. [src: webofmicrobes_explorer]

Matching metabolites to genome predictions is also partial. The FW300-N2E3 comparison matched 13/58 (22%) WoM metabolites to GapMind pathway predictions. [src: fw300_metabolic_consistency]

Metabolite pools reflect production minus consumption plus dietary and host inputs. Pool measurements and flux measurements are therefore not interchangeable. [src: ibd_phage_targeting] See also [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]] and [[entities/web-of-microbes]].

The NMDC community metabolic ecology report proposes pairing metatranscriptomics with metabolomics in a subset of NMDC samples. The aim is to compare expressed pathway completeness, genomic potential and metabolite abundance. It would test whether expression, not just gene presence, drives the Black Queen Hypothesis signal. [src: nmdc_community_metabolic_ecology]

## Open Directions

- Permutation-test the 940 associations against random KO sets of the same size. This would show how many |r| > 0.7 hits arise by chance with 6 strains.
- Apply a multiple-testing correction, as in [[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]]. This would show how many of the 940 associations survive.
- Add strains and re-run both GBDT and univariate correlation. This would show the n at which multivariate models begin to work.
- Validate the top links, such as K02613 with lactate, with knockout or growth assays.
