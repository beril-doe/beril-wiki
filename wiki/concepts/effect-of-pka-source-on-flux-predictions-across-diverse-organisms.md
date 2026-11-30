---
type: "Concept"
description: "Whether Marvin versus OPAM2 deltaG changes alter TMFA flux distributions, blocked reactions, or growth across phylogenetically diverse models; stops at experimental validation."
sources: ["summaries/thermodynamic_impact__REPORT.md"]
---
# Effect of pKa source on flux predictions across diverse organisms

This page asks whether swapping the pKa source behind the deltaG values (Marvin versus OPAM2) changes thermodynamics-based metabolic flux analysis (TMFA) results across phylogenetically diverse models. In the one report behind it, the effect is small: TMFA changed 0–1.6% of reaction fluxes in 10 organisms spanning 6 phyla, and growth was preserved. Marvin and OPAM2 gave nearly identical flux balance analysis (FBA) solutions. [src: thermodynamic_impact] The evidence is computational only, from a single report, and the page stops at experimental validation. See also thermodynamic constraint formulation in flux balance models and [[summaries/thermodynamic_impact__REPORT]].

## Literature Context

Thermodynamics-based metabolic flux analysis (TMFA) adds linear thermodynamic constraints to the usual mass-balance constraints. Its aim is flux distributions with no thermodynamically infeasible reactions or pathways, and it also reports free-energy and metabolite-activity ranges [PMID 17172310](https://pubmed.ncbi.nlm.nih.gov/17172310/). In the genome-scale E. coli model that paper analysed, metabolite activities and reaction deltaG' reached a wide range of values at optimal growth. It also flagged dihydroorotase as a possible thermodynamic bottleneck [PMID 17172310](https://pubmed.ncbi.nlm.nih.gov/17172310/). That paper's abstract does not state whether TMFA leaves the unconstrained growth rate unchanged. That question is separate from its feasibility aim, and the corpus report addresses it.

Other candidates show the same direction of work. Thermo-Flux automates the conversion of stoichiometric models into thermodynamic-stoichiometric models. It handles Gibbs energies and their uncertainties, and it was applied to 87 BiGG models. It improved flux predictions for one yeast model, iMM904 [PMID 42399466](https://pubmed.ncbi.nlm.nih.gov/42399466/). Thermodynamic constraints have also been combined with expression constraints in yETFL for S. cerevisiae [PMID 34373465](https://pubmed.ncbi.nlm.nih.gov/34373465/). They have been combined with enzyme constraints in a Zymomonas mobilis model, whose predictions agreed better with 13C flux data than earlier models did, although some branches still disagreed [PMID 43107218](https://pubmed.ncbi.nlm.nih.gov/43107218/). Thermodynamically infeasible cycles, which satisfy mass balance but violate the second law, are another concern. Localized loopless constraints cut loopless FVA time by a factor of 10-150 relative to the original loopless constraints [PMID 29868725](https://pubmed.ncbi.nlm.nih.gov/29868725/). None of these abstracts compares pKa sources such as Marvin and OPAM2, so the abstracts give no direct benchmark for that choice.

Against this background, the corpus report's main finding is that TMFA changed 0–1.6% of reaction fluxes in 10 organisms spanning 6 phyla. All 10 kept their unconstrained growth, and Marvin and OPAM2 differed by 0–25 reactions per organism. This extends the single-organism E. coli analysis [PMID 17172310](https://pubmed.ncbi.nlm.nih.gov/17172310/) to a phylogenetically broader set. It is consistent with the view that thermodynamic constraints can be added without wrecking growth predictions. It does not conflict with the improvements reported for yeast [PMID 42399466](https://pubmed.ncbi.nlm.nih.gov/42399466/), because the report tests growth and flux change, not agreement with experiment. The comparison of pKa sources across diverse organisms looks novel relative to these candidates. The candidates do not test it, so it rests on this one computational report.

The report's models were gapfilled on complete media, and the report notes this may mask infeasibilities. The candidate papers do not resolve that caveat. The report's reading that gapfilled models are approximately thermodynamically consistent by construction is an interpretation, and nothing in the candidates tests it. The unreconciled mismatch between unchanged blocked-reaction counts under LP-relaxed FVA and the newly blocked reactions in the TMFA table, for example 14 in P. putida, also has no counterpart in the candidates.

## Growth and flux changes under TMFA

The report expanded its analysis to 10 organisms spanning 6 phyla and diverse metabolic lifestyles to test whether the TMFA findings generalize. All 10 kept their unconstrained growth rate under TMFA to machine precision (deltas < 10^-13), and neither Marvin nor OPAM2 caused growth reduction. For example, [[entities/escherichia-coli]] grew at 0.5625 unconstrained, with TMFA+Marvin and with TMFA+OPAM2, with 1,210 constrained reactions. [[entities/bacillus-subtilis-168]] grew at 0.5000 in all three conditions, with 941 constrained reactions. [src: thermodynamic_impact]

Six of 10 organisms show some TMFA flux changes, all below 2%. Four show none: B. subtilis, S. aureus, M. tuberculosis and Synechocystis. The report reads this as full compatibility of the TMFA constraints with the unconstrained solution. [src: thermodynamic_impact]

| Organism | Reactions | Constrained | Flux-changed | % column | Newly blocked | Newly active | Reversed | Marvin vs OPAM2 differences |
|---|---|---|---|---|---|---|---|---|
| E. coli | 1,765 | 1,210 | 18 | 1.02 | 4 | 12 | 2 | 25 [src: thermodynamic_impact] |
| B. subtilis | 1,345 | 941 | 0 | 0.00 | 0 | 0 | 0 | 0 [src: thermodynamic_impact] |
| P. putida | 1,494 | 1,018 | 24 | 1.61 | 14 | 9 | 0 | 17 [src: thermodynamic_impact] |
| S. enterica | 1,683 | 1,153 | 20 | 1.19 | 3 | 13 | 4 | 10 [src: thermodynamic_impact] |
| K. pneumoniae | 1,793 | 1,243 | 6 | 0.33 | 0 | 5 | 1 | 6 [src: thermodynamic_impact] |
| S. aureus | 1,128 | 775 | 0 | 0.00 | 0 | 0 | 0 | 8 [src: thermodynamic_impact] |
| M. tuberculosis | 1,150 | 797 | 0 | 0.00 | 0 | 0 | 0 | 0 [src: thermodynamic_impact] |
| C. acetobutylicum | 1,066 | 708 | 10 | 0.94 | 4 | 6 | 0 | 0 [src: thermodynamic_impact] |
| Synechocystis | 980 | 684 | 0 | 0.00 | 0 | 0 | 0 | 0 [src: thermodynamic_impact] |
| D. radiodurans | 1,070 | 757 | 5 | 0.47 | 0 | 4 | 1 | 0 [src: thermodynamic_impact] |

Flux changes were not random. They concentrate in exchange reactions, polyphosphate kinase rxn00499 (consistently across Proteobacteria), transport-coupled reactions rxn08527, rxn08793 and rxn09188, and reversible central-carbon reactions near thermodynamic equilibrium. The report interprets the small range across aerobes, anaerobes, phototrophs and extremophiles as meaning that gapfilled ModelSEED models are approximately thermodynamically consistent by construction. [src: thermodynamic_impact] That is an interpretation, not a tested result.

## Marvin versus OPAM2 specifically

The pKa source has real but minor downstream effects. Under TMFA, 0–25 reactions per organism differ between Marvin and OPAM2. These are mainly alternate optimal pathways, where deltaG shifts of 1–10 kJ/mol tip the MILP solver toward different equivalent optima. Differences can appear even where TMFA itself changes no fluxes: S. aureus shows 8 differences with 0 flux-changed reactions. B. subtilis shows 0 differences, so the OPAM2 changes do not affect its optimal flux distribution. [src: thermodynamic_impact]

E. coli has the most differences, 25 reactions. [src: thermodynamic_impact]
- 6 reactions with large differences (|delta| = 999-1000), from alternate routing through reactions with extreme flux bounds and different MILP optima. [src: thermodynamic_impact]
- 7 reactions with small differences (|delta| = 0.25-1.0) in amino acid biosynthesis, cofactor metabolism and transport. [src: thermodynamic_impact]
- 12 reactions with unit differences (|delta| = 1.0), described as binary on/off switches in non-essential pathways. [src: thermodynamic_impact]

## Blocked reactions and directionality

With binary variables relaxed to continuous [0,1], flux variability analysis (FVA) shows 0 directionality classification changes between Marvin and OPAM2 for E. coli or B. subtilis. Blocked-reaction counts are unchanged: E. coli has 1,139 at baseline, under TMFA+Marvin and under TMFA+OPAM2, and B. subtilis has 1,007 in each. The report states the counts are identical for all organisms and concludes that network connectivity, not thermodynamics, determines blocked reactions. The LP relaxation is an outer bound on the MILP-feasible range. The report therefore reads the deltaG differences as changing which alternate optimum is selected, not which reactions can carry flux. [src: thermodynamic_impact]

In the TMFA impact table, some organisms do show newly blocked reactions under TMFA, for example 14 in P. putida. [src: thermodynamic_impact] The page does not reconcile these two results.

## Caveats

All models were gapfilled on complete media. This may mask thermodynamic infeasibilities that would emerge under minimal media. [src: thermodynamic_impact]

## Open Directions

- Repeat the 10-organism comparison on minimal-media gapfilled models, to test whether the complete-media caveat hides larger Marvin-versus-OPAM2 effects.
- Report LP-relaxed FVA blocked-reaction counts for all 10 organisms in a table. Only E. coli and B. subtilis are tabulated, and this would settle the apparent mismatch with the newly blocked reactions seen in P. putida.
- Enumerate alternate optima, for example by sampling, for E. coli and P. putida. This would test whether the 1–10 kJ/mol deltaG shifts only select between equivalent optima.
- Check rxn00499 and the transport-coupled reactions in non-Proteobacteria. This would test whether the recurring affected reactions are specific to one lineage.
