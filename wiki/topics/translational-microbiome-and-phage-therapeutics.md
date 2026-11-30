---
type: "Topic"
description: "This topic asks how microbiome measurements become interventions: which species to remove or displace, in which patients, with what evidence that the intervention will work and what it will cost the community."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Translational Microbiome and Phage Therapeutics

This topic asks how microbiome measurements become interventions: which species to remove or displace, in which patients, with what evidence that the intervention will work, and what it will cost the community. The corpus speaks to it through two worked cases: phage cocktails for Crohn's disease (CD), a form of inflammatory bowel disease (IBD), and defined commensal consortia against *Pseudomonas aeruginosa* PA14 in cystic fibrosis (CF) airways. A third strand covers the receptor and defense determinants of phage host range. Almost every claim rests on one project per case, so most results are hypotheses for validation. [src: ibd_phage_targeting, cf_formulation_design, snipe_defense_system]

## What the Corpus Shows

**Targets are scored, then cut down hard.** The IBD project scored candidates and named six actionable Tier-A species: H. hathewayi, M. gnavus, E. coli, E. lenta, F. plautii and E. bolteae. [src: ibd_phage_targeting] A later rigor repair cut per-ecotype Tier-A (the ecotype being a patient microbiome cluster) from 33 candidates to 3, all in ecotype E3. In E1, 0 of 18 candidates passed all three filters, and the report calls the ones that passed two filters ecotype markers, not CD drivers. [src: discoveries] The surviving E3 species are M. gnavus, F. plautii and Blautia wexlerae. See [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]]. Cross-cohort replication is weak, so these are hypotheses. [src: ibd_phage_targeting]

**For the E. coli target, the subset matters.** Iron acquisition and genotoxin gene clusters mark the adherent-invasive E. coli (AIEC) subset, not all CD pathobionts. Iron/heme pathways were the dominant CD-up theme (OR = 8.1, FDR 7e-6), and the other Tier-A species had 0 iron and 0 genotoxin matches in the gene-cluster comparison. [src: ibd_phage_targeting, discoveries] This is why the report wants strain-resolved targeting. See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

**Phage supply is weakest where the need is greatest.** E. coli has trial-stage phages. H. hathewayi (score 4.0) and M. gnavus (3.8) have the weakest phage availability: H. hathewayi has no known phages and all 6 known M. gnavus phages are temperate. [src: ibd_phage_targeting] A 5-phage E. coli cocktail reaches 95 % coverage of 188 PhageFoundry strains. [src: ibd_phage_targeting] The report calls the gap the structural ceiling on cocktail completeness. See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

**Host range is probably receptor-driven.** In an E. coli panel of 188 strains and 96 phages, the source paper identifies adsorption factors, not defense systems, as the primary predictors of infection. [src: snipe_defense_system] Myoviridae infect 43.4 % of pairs and Siphoviridae 9.7 %. Lambda infects 1 of 188 strains, which the report reads as consistent with ManYZ variation or loss, an untested interpretation. [src: snipe_defense_system] The Klebsiella SNIPE (a defense that acts at the injection step) proposal rests on annotation counts alone. See [[concepts/adsorption-receptors-versus-defense-systems-as-determinants-of-phage-host-range]].

**Per-patient design is exploratory.** In the UC Davis cohort, 14 of 23 patients receive concrete drafts. Hybrid strategies are proposed because pure phage cocktails are not feasible for E1 patients. Dosing rules draw on one longitudinal patient (6967), whose M. gnavus rose 14.0× between visits. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

**The CF case shows the displacement side.** Metabolic overlap with PA14 predicts inhibition (R² = 0.274), but cross-validated R² is 0.145 ± 0.142. Genus adds a further 8.6 %, read as direct antagonism. [src: cf_formulation_design] The strongest FDA-safe inhibitors show 57-74% more inhibition than metabolic overlap predicts. [src: discoveries] See [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]]. The formulation scoring weighs coverage, inhibition, engraftability and safety. Sizes k=2 to k=5 have overlapping intervals. [src: cf_formulation_design] See [[concepts/multi-criterion-design-of-protective-microbiome-formulations]]. Engraftability is an inferred score; N. mucosa scores 1.595 and M. luteus was never detected in patient metagenomes. [src: cf_formulation_design] See [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals]].

**Helpers are untested.** Growth assays found no selective prebiotic among tested substrates. Genomics proposes xylitol, myoinositol, arabinose and xylose, awaiting growth tests. [src: cf_formulation_design] See [[concepts/selective-prebiotics-for-commensal-consortia]]. The pairwise data are thin: 8 comparisons across 5 unique pairs, mean synergy −5.8 %. [src: cf_formulation_design] See [[concepts/pairwise-interaction-among-commensals-in-competition-assays]].

## Tensions and Caveats

- **Receptor primacy versus defense relevance.** The E. coli panel favours receptors, yet SNIPE is proposed to matter for Klebsiella therapy. The latter is a hypothesis from annotation presence, not an infection test. [src: snipe_defense_system]
- **Species-level signal versus rigor repair.** The original Tier-A lists were replaced after the repair, and E3 rests on one study. [src: discoveries, ibd_phage_targeting]
- **Headline versus out-of-sample effect.** Training R² of 0.274 against CV R² of 0.145 ± 0.142. The report gives the closer-to-15 % estimate. [src: cf_formulation_design]
- **Inconsistent counts.** The pairwise assay is described as 3 pairs in one place and 8 comparisons across 5 unique pairs in another, unreconciled. [src: cf_formulation_design] The digest says the anchors have the highest inhibition, but S. salivarius shows 98 % against 88 % and 79 %. [src: discoveries, cf_formulation_design]
- **Additivity is assumed.** One antagonistic untested pair could invalidate the formulation design. [src: cf_formulation_design]
- **Coverage is not patient coverage.** The 95 % figure is for PhageFoundry strains. The cohort has no per-patient AIEC diagnostic. E. coli appears in only 8 of 23 patients. [src: ibd_phage_targeting]
- **Scope.** Binary susceptibility data carry no titer or burst size. [src: ibd_phage_targeting] Lung isolation-source metadata are sparse (21 lung genomes). [src: cf_formulation_design]

## Where to Go Deeper

- [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]] — start here for how targets are chosen and cut.
- [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]] — why E. coli needs subset targeting.
- [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]] — where phages exist and where they do not.
- [[concepts/adsorption-receptors-versus-defense-systems-as-determinants-of-phage-host-range]] — what limits infection.
- [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]] — per-patient drafts and dosing.
- [[concepts/multi-criterion-design-of-protective-microbiome-formulations]] — the CF design framework.
- [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]], [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals]], [[concepts/pairwise-interaction-among-commensals-in-competition-assays]] and [[concepts/selective-prebiotics-for-commensal-consortia]] — the mechanisms and gaps behind the consortium.

Key entities: [[entities/phagefoundry]], [[entities/snipe]], [[entities/escherichia-coli]], [[entities/neisseria-mucosa]], [[entities/xylitol]].

Reports: [[summaries/ibd_phage_targeting__REPORT]], [[summaries/cf_formulation_design__REPORT]], [[summaries/snipe_defense_system__REPORT]].
