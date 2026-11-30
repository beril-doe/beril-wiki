---
type: "Concept"
description: "How few organisms with genome-wide fitness data carry a given defense gene or architecture, and what that means for testing its phenotype; stops at the Fitness Browser and PhageFoundry collections."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/discoveries.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Fitness-data coverage gaps for defense genes

For the SNIPE defense system, genome-wide fitness data are thin: only one Fitness Browser organism, Methanococcus maripaludis JJ, carries the full two-domain SNIPE architecture. [src: snipe_defense_system] Other reports show further coverage limits from missing organisms and taxonomic skew. [src: acinetobacter_adp1_explorer, functional_dark_matter] The scope stops at the Fitness Browser and PhageFoundry collections.

## SNIPE: one archaeal carrier

The Fitness Browser queried here holds 48 organisms, 228K genes and 27M fitness scores. [src: snipe_defense_system] Only Methanococcus maripaludis JJ (locus MMJJ_RS01635) carries SNIPE (DUF4041, PF13250) with both PF13250 and PF13455 (Mug113/GIY-YIG nuclease), plus PF10544 (DUF2525). [src: snipe_defense_system, discoveries] The protein has 129 fitness experiments. [src: snipe_defense_system] The report calls it the first SNIPE homologue with genome-wide knockout phenotypes. [src: discoveries, snipe_defense_system] It also calls M. maripaludis the first organism with both a confirmed SNIPE protein and genome-wide fitness data. [src: snipe_defense_system]

Seven genes carry the nuclease domain PF13455. They sit in 6 organisms: Azospirillum brasilense, Bacteroides thetaiotaomicron, Cupriavidus, Desulfovibrio vulgaris, Paraburkholderia kururiensis and M. maripaludis. Only M. maripaludis has the full two-domain architecture. [src: snipe_defense_system]

This single carrier gives a limited phenotype. The gene shows mild defects under specific conditions (minimum fitness = -1.16 on formate/acetate). It is dispensable under most conditions. M. maripaludis is an archaeon, so its phage biology context differs significantly from the Enterobacterales phage lambda system. [src: snipe_defense_system] See [[entities/snipe]] and [[entities/methanococcus-maripaludis]].

## Klebsiella: annotation without fitness data

PhageFoundry's Klebsiella genome browser has 1 DUF4041 annotation, covering 3 proteins at 558 aa, the same length as Escherichia coli SNIPE. It also has 4,619 PTS_EIIC (PF02378/ManY family) annotations. Klebsiella is the only PhageFoundry species with both SNIPE and the ManX-family domain PF00358. [src: discoveries] No Klebsiella strain in the Fitness Browser carries ManXYZ by gene name. [src: snipe_defense_system]

PhageFoundry offers genome annotations only, in GenomeDepot format, with no fitness or TnSeq (transposon sequencing) tables. So this analysis has no Klebsiella-specific SNIPE or ManYZ fitness data. Generating such data would need new mutant libraries in natural SNIPE carriers such as K. pneumoniae NCTC9140 or HS11286. The report developed a plan to curate external K. pneumoniae Tn-Seq datasets to address this gap. [src: snipe_defense_system] See [[entities/phagefoundry]] and [[entities/klebsiella-pneumoniae]].

## Wider coverage limits

- The Fitness Browser is heavily skewed toward Gammaproteobacteria, with 21/48 organisms and 78% of top-500 dark genes. [src: functional_dark_matter]
- Organisms outside the Fitness Browser lack its condition profiling. Their dark genes get only broad phenotypic screens, not condition-specific experiments. [src: functional_dark_matter]
- Acinetobacter baylyi ADP1 is absent from the Fitness Browser. Its ADP1 database is the only source of condition-specific fitness data for it in the KBase Data Lakehouse, covering 8 carbon sources. [src: acinetobacter_adp1_explorer]
- The two Ralstonia organisms have zero Fitness Browser co-fitness data and were excluded from a co-inheritance analysis. They were likely the most informative, being the most phylogenetically diverse with the lowest ANI (average nucleotide identity). [src: cofitness_coinheritance]
- For antimicrobial resistance (AMR) genes, 28 organisms had both AMR genes and fitness matrices. Of these, 25 qualified for per-organism tests requiring ≥5 AMR genes. [src: amr_fitness_cost] Among 801 AMR genes with fitness data, 769 (96%) have ≥1 extra-operon cofitness partner at |r| > 0.3. [src: amr_cofitness_networks]
- Singleton or novel genes may lack fitness data because of poor transposon coverage, not true neutrality. [src: fitness_effects_conservation]
- The Fitness Browser API (application programming interface) was having a 503 outage during the SNIPE analysis. [src: snipe_defense_system]

## Open Directions

- Curate and analyze the external K. pneumoniae Tn-Seq datasets. This would give the first bacterial SNIPE and ManYZ fitness phenotypes and address the Klebsiella gap.
- Screen all 6 PF13455-carrying Fitness Browser organisms for condition-specific phenotypes. This would test whether the nuclease-domain-only genes behave like the M. maripaludis gene.
- Tally, for other defense systems, how many Fitness Browser organisms carry each one. This would show which systems can be tested at all, and whether the SNIPE gap is typical.
- Check whether phage-challenge conditions are missing from the 129 M. maripaludis experiments. Their absence could explain the mild phenotype.
