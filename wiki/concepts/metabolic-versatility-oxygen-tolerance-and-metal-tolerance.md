---
type: "Concept"
description: "Tests of whether anaerobiosis, metabolic breadth or H2S production relate to metal tolerance; stops at BacDive-derived associations."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
---
# Metabolic versatility, oxygen tolerance and metal tolerance

Within the BacDive-derived tests, neither anaerobiosis, metabolite breadth nor H2S production gives a reliable association with metal tolerance. Oxygen tolerance and metabolite breadth are null or trivial, and the H2S result is too underpowered to interpret. Enzyme breadth is the one breadth measure with a statistically significant, small negative association. [src: bacdive_phenotype_metal_tolerance]

## Literature Context

The candidate papers are mostly case studies of individual organisms. None of them tests the BacDive-wide association between oxygen tolerance, metabolic breadth and metal tolerance that the hub reports. They give mechanistic and ecological context, and they point in different directions.

Several papers describe metabolic versatility alongside metal handling in single organisms. The genome of the Gram-positive anaerobe Desulfitobacterium hafniense DCB-2 contains genes for metal reduction, dehalogenation, N2 and CO2 fixation and oxygen tolerance, which the authors read as versatility in adaptive and reductive capacities [PMID 22316246](https://pubmed.ncbi.nlm.nih.gov/22316246/). Rhodococcus aetherivorans BCP1 is described as metabolically versatile and tolerant of arsenic oxyanions. Arsenate at 30 mM boosted its growth, and the transcriptomic response included rearranged central and energetic metabolism [PMID 35311511](https://pubmed.ncbi.nlm.nih.gov/35311511/). In antimony-contaminated groundwater, antimony-oxidizing bacteria carried sulfur-oxidation, CO2-fixation and N2-fixation genes together with oxidative stress tolerance genes. The authors link these to versatile energy acquisition and survival under oxygen fluctuations [PMID 40425065](https://pubmed.ncbi.nlm.nih.gov/40425065/). These are single-habitat or single-strain observations. They show that versatility and metal tolerance can co-occur, but they do not test an association across species.

On oxygen, the literature suggests the anaerobe/aerobe boundary is not sharp for metal-related physiology. Microbacterium deferre A1-JKT reduces Fe(III) while also reducing oxygen, which challenges the view that Fe(III) reduction is restricted to anaerobic conditions [PMID 40615380](https://pubmed.ncbi.nlm.nih.gov/40615380/). Analysis of Saanich Inlet identified putative mercury-methylating groups, including Marinimicrobia. Terminal oxidases from aerobic respiratory chains were associated with several of these putative novel methylators, and the authors suggest a greater oxygen tolerance than previously recognized [PMID 33504941](https://pubmed.ncbi.nlm.nih.gov/33504941/). The methylation role there is inferred from hgc gene expression and homology modelling, not shown directly. Anaerobic metal stress is also real. ClpXP protease is required for anaerobic Fe2+ resistance in Shewanella oneidensis, and E. coli lacking clpX or clpP shows increased anaerobic Fe2+ sensitivity [PMID 29378887](https://pubmed.ncbi.nlm.nih.gov/29378887/).

The corpus finding that anaerobes and aerobes do not differ in metal tolerance (d = -0.016, p = 0.55, among 3,751 species) is consistent with this blurred boundary. Oxygen status may simply not predict tolerance. This is an interpretation, since none of these papers measured that comparison. The corpus's small negative enzyme-breadth association (rho = -0.058) and its null metabolite-breadth result (rho = -0.013) have no direct counterpart in the candidates. The case studies imply that versatility can support metal handling in particular organisms, so the corpus is not contradicted. The corpus also does not confirm that idea at the level of species-wide data.

The H₂S result stays unresolved. The only H₂S paper among the candidates is a tomato seedling study, in which endogenous H2S mediated nitric oxide-induced Cr(VI) tolerance [PMID 32738579](https://pubmed.ncbi.nlm.nih.gov/32738579/). It is a plant study and does not bear on bacterial H₂S producers. The corpus's underpowered estimate (8 H₂S-negative species) is therefore neither supported nor refuted by these papers, and the proposed sulfate-reducing bacteria challenge would be new work.

## Oxygen tolerance

Anaerobes show no meaningful advantage in metal tolerance. Among 3,751 BacDive species with oxygen tolerance data, the anaerobe–aerobe difference is negligible (d = -0.016, p = 0.55). Facultative anaerobes have the highest mean metal score (0.221), versus aerobes (0.216) and anaerobes (0.215). A Kruskal-Wallis test across the three groups is marginally significant (H = 8.53, p = 0.014), but the report calls the effect biologically trivial. Hypothesis H1b, that anaerobes tolerate redox metals better, is not supported (d = -0.02, ns). [src: bacdive_phenotype_metal_tolerance]

One check against Fitness Browser data cannot help here. The single anaerobe, *Methanococcus*, has only 1 metal tested versus 4–5 for aerobes, and the report considers n = 1 not interpretable. [src: bacdive_phenotype_metal_tolerance] (See [[entities/methanococcus-maripaludis]].)

## Metabolic breadth

Metabolite breadth and acetate utilization show no association in the BacDive analysis, while enzyme breadth shows a small negative one. Metabolite breadth is not significant (rho = -0.013, n = 3,930, p = 4.2e-01, FDR q = 4.7e-01; FDR is false discovery rate). Acetate utilization is also not significant (d = +0.005, n = 422, p = 7.9e-01, FDR q = 7.9e-01). Enzyme breadth is the exception: rho = -0.058, n = 3,746, p = 4.1e-04, FDR q = 8.2e-04. That rho is small and negative, so it does not support greater tolerance with broader metabolism. [src: bacdive_phenotype_metal_tolerance]

Hypothesis H1c, that broader metabolism gives higher scores, is not supported (rho = -0.01, ns). The related hypothesis that metabolically versatile organisms harbor more resistance genes was likewise not supported. The report tentatively attributes the lack of correlation to metabolic versatility operating in different genomic neighborhoods than metal resistance. [src: bacdive_phenotype_metal_tolerance]

## H2S production

The H2S result is inconclusive. H2S production is not significant (d = -0.867, n = 880, p = 5.8e-02, FDR q = 7.3e-02). Only 8 H2S-negative species are in the matched set, so the report calls d = -0.87 unreliable. It likely inflates the effect through small-sample bias. The report calls the hypothesis underpowered and proposes testing it with sulfate-reducing bacteria under zinc/copper challenge. [src: bacdive_phenotype_metal_tolerance]

## Genome size and shared drivers

Two caveats limit any breadth association. Normalizing metal clusters by annotated clusters reduces but does not eliminate genome-size effects, because metal tolerance functions correlate with total metabolic complexity. [src: bacdive_metal_validation] A separate report proposes a shared-driver scenario in which genome size, metabolic versatility or biofilm capacity independently promotes both broad niches and diverse metal tolerance repertoires. [src: microbeatlas_metal_ecology]

## Tensions

- The BacDive analysis finds no link between metabolite breadth and metal tolerance. [src: bacdive_phenotype_metal_tolerance] The MicrobeAtlas report finds a positive association between metal type diversity and niche breadth (β = +0.021 SD per SD, Bonferroni-corrected; SD is standard deviation), which it calls consistent with a metabolic versatility hypothesis linking diverse repertoires to broader ecological ranges. [src: microbeatlas_metal_ecology] The two tests measure different things. The MicrobeAtlas β reflects covariation of inferred niche breadth and inferred metal tolerance capacity, not confirmed physiology. [src: microbeatlas_metal_ecology] See [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].
- A related caution comes from the field. The lab_field_ecology report proposes that variation in pH, redox potential, carbon sources, sulfate and nitrate can disconnect lab tolerance from field abundance, because tolerant organisms may lack site-specific metabolic capabilities. [src: lab_field_ecology]

## Open Directions

- Challenge sulfate-reducing bacteria with zinc and copper, alongside H2S-negative controls, to test H2S → chalcophilic metal tolerance. More negatives than 8 would close the power gap.
- Rerun the oxygen-tolerance comparison with more anaerobes in the Fitness Browser–BacDive validation, to replace the n = 1 *Methanococcus* case.
- Fit enzyme-breadth models with genome size and phylogeny as covariates, to test whether the small negative association survives. See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].
- Test the shared-driver scenario by adding genome size, versatility and biofilm capacity to the niche-breadth PGLS (phylogenetic generalized least squares) model.
