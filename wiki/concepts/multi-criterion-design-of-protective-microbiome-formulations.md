---
type: "Concept"
description: "Optimization of defined commensal consortia under niche coverage, inhibition, engraftability and safety criteria, including size comparisons, uncertainty and tradeoffs; stops at pathogen biology."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Multi-criterion design of protective microbiome formulations

This page covers how defined commensal consortia are designed against several criteria at once: niche coverage, inhibition, engraftability and safety. Nearly all the evidence comes from one report, cf_formulation_design, which designed formulations against Pseudomonas aeruginosa PA14 for cystic fibrosis (CF) airways ([[summaries/cf_formulation_design__REPORT]]). The optimum was confirmed by exhaustive search, but sizes k=2 to k=5 are statistically indistinguishable, and all rankings rest on an untested additive-interaction assumption. [src: cf_formulation_design]

## Criteria and scoring

The report required formulations to cover the pathogen's metabolic niche, avoid internal metabolic competition, persist in the airway, be FDA-acceptable as live biotherapeutic products, and ideally combine metabolic competition with direct antagonism. Its scoring function evaluated formulations of 1–5 organisms on PA14 niche coverage, internal complementarity, mean inhibition, engraftability and FDA safety. The framework integrates inhibition, metabolism, kinetics, engraftability, safety and interaction data in one score. The report says this addresses the lack of rational strain selection that Anderson et al. (2017) blamed for inconclusive CF probiotic trials. [src: cf_formulation_design]

Its headline result is a five-organism FDA-safe formulation (Neisseria mucosa, Streptococcus salivarius, Micrococcus luteus, Rothia dentocariosa, Gemella sanguinis) with 100% coverage of PA14's amino acid niche and 78% mean inhibition. [src: cf_formulation_design]

## Safety filters

The report ran two stages: a permissive filter excluding only well-known pathogens, and a strict filter that also excluded all Pseudomonas, Enterobacteriaceae and Staphylococcus. The permissive filter favoured highly inhibiting organisms judged clinically problematic: Leclercia adecarboxylata (102%), Pseudomonas_E juntendi (94%) and S. epidermidis (99%). The report states that the strict filter costs roughly 15% of the inhibition ceiling but doubles engraftability. It also argues for strict filtering and species-specific validation over generic "probiotic" organisms. [src: cf_formulation_design]

## Formulation size

The strict-safe optimum differs by size k. Bootstrap 95% confidence intervals (CIs) came from resampling the raw inhibition measurements 1,000 times. [src: cf_formulation_design]

- k=1, N. mucosa ASMA-3643: composite 0.753, 18% coverage, 88% inhibition, engraftability 1.595; CI [0.753, 0.753]. [src: cf_formulation_design]
- k=2, R. dentocariosa ASMA-2935 + N. mucosa: composite 0.588, 18% coverage, 84% mean inhibition, engraftability 0.820; CI [0.514, 0.588]. [src: cf_formulation_design]
- k=3, M. luteus ASMA-2965 + N. mucosa + S. salivarius ASMA-737: composite 0.562, 100% PA niche coverage, 75% mean inhibition, engraftability 0.140; CI [0.551, 0.562]. [src: cf_formulation_design]
- k=4, k=3 members + R. dentocariosa: composite 0.578, 100% coverage, 76% inhibition, engraftability 0.185; CI [0.534, 0.578]. [src: cf_formulation_design]
- k=5, k=4 members + G. sanguinis ASMA-3044: composite 0.587, 100% coverage, 78% mean inhibition, engraftability 0.188; CI [0.520, 0.587]. [src: cf_formulation_design]

All k=2 to k=5 intervals overlap, so those sizes cannot be told apart on composite score. This supports k=2 as the practical primary candidate. N. mucosa is the best single organism, but its low coverage limits monotherapy. The k=3 community is the "minimum viable formulation" as the first size with full niche coverage. R. dentocariosa is added for lung tropism and direct antagonism depth, and the full five-species set is described as giving maximum redundancy and inhibition depth. [src: cf_formulation_design]

Exhaustive enumeration checked that restricting the search did not miss better sets. It scored 127,598 valid unique-species formulations from C(97,3) = 147,440 triples. The same M. luteus + N. mucosa + S. salivarius triple was the global optimum at 0.562. The report reads the recurrence of the five-species core across sizes as a robust solution, not an optimization artifact. N. mucosa is the anchor at every size, with near-additive pairwise interactions. [src: cf_formulation_design] See [[entities/neisseria-mucosa]], [[entities/rothia-dentocariosa]] and [[entities/streptococcus-salivarius]].

A digest of the project reports that the strongest FDA-safe inhibitors (S. salivarius, N. mucosa, G. sanguinis) show 57-74% more PA14 inhibition than metabolic overlap predicts. It concludes that dual-mechanism organisms are the best candidates. See [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]]. The same digest says competitive exclusion needs community-level coverage by 3+ organisms. [src: discoveries] See [[concepts/community-level-niche-coverage-and-resource-depletion-for-competitive-exclusion]].

## Tradeoffs: coverage versus engraftability

The report finds a design tension: the species most important for metabolic coverage, M. luteus, is least likely to persist in the lung. The k=2 pair's combined engraftability (0.820) is nearly 6× the k=3 value (0.140). Both k=2 species are naturally lung-adapted (33–38% respiratory genomes in the pangenome). The k=2 pair achieves only 18% PA niche coverage. The report hypothesizes that direct antagonism may matter more than coverage, and says a mouse model can test this. [src: cf_formulation_design] See [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals]].

The report weighed three paths. [src: cf_formulation_design]
- Test k=3 in mice, since M. luteus's broad carbon use may compensate for low prevalence at sufficient dose.
- Prioritize k=2, sacrificing coverage for colonization reliability.
- Search lung-adapted species for a replacement broad-spectrum metabolizer.

It recommends k=2 as the primary clinical candidate for CF airways. It treats k=3 as an aspirational second-line candidate, contingent on showing M. luteus lung engraftment in vivo. [src: cf_formulation_design] A digest also names R. dentocariosa and N. mucosa as the anchors of the FDA-safe formulation. [src: discoveries]

## Proposed tests

The report proposes chronic PA14 lung infection mouse tests of k=2, k=3 and k=5 formulations, with and without xylitol + xylose supplementation. The k=2 versus k=3 comparison asks whether 100% niche coverage outperforms a lung-adapted pair with only 18% coverage, which addresses the M. luteus engraftment question. The k=5 arm tests whether additional species give in vivo benefit. To replace M. luteus, the report proposes screening oral/respiratory Actinobacteria such as Kocuria, Dermacoccus or other Micrococcaceae with respiratory isolation records against the PA14 carbon utilization panel. [src: cf_formulation_design] See [[concepts/selective-prebiotics-for-commensal-consortia]].

## Uncertainty

Scoring assumes additive inhibition, meaning a combination's effect equals the mean of its members. Synergy would then be underestimated and antagonism overestimated. The full 10-pair interaction matrix for the five-species core is a critical gap, so additive scoring stays provisional. A single antagonistic interaction between untested members could invalidate the design, and all rankings in notebooks NB05 and NB05b depend on this assumption. [src: cf_formulation_design] See [[concepts/pairwise-interaction-among-commensals-in-competition-assays]].

## Related work in other projects

The IBD phage report describes a design framework for a different target. Its thesis describes a state-dependent hybrid-cocktail design framework built on 6 actionable Tier-A pathobionts and 2 corroborated mechanisms. See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]]. In that report, a confound-free stopping criterion of ≥ 3 of 6 engraftment pathobionts was met by 5/5 tested at cohort level. [src: ibd_phage_targeting] The plant microbiome report is not a design framework. It identifies 17 genera present across tomato, maize and barley rhizospheres as a candidate core for crop-agnostic biocontrol, which is candidate identification rather than formulation optimization. [src: plant_microbiome_ecotypes]

## Open Directions

- Measure the full 10-pair interaction matrix for the five-species core. This would test the additive-scoring assumption and could re-rank the formulations.
- Run the proposed mouse comparison of k=2, k=3 and k=5 to test coverage against engraftability.
- Screen Micrococcaceae and other respiratory Actinobacteria for a lung-adapted replacement for M. luteus.
- Re-run the bootstrap with uncertainty in engraftability as well as inhibition, to see whether sizes separate once both are varied.
