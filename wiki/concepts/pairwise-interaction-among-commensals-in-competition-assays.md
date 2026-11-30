---
type: "Concept"
description: "Evidence on synergy or antagonism between commensal pairs against the pathogen and data limitations that make additive scoring provisional."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/pitfalls.md"]
---
# Pairwise interaction among commensals in competition assays

Commensal pairs tested against Pseudomonas aeruginosa PA14 in the cf_formulation_design report are on average mildly antagonistic, but *Neisseria mucosa* pairs are near-additive. The evidence is thin: 8 comparisons across 5 unique pairs, so the additive scoring used to rank formulations is provisional. [src: cf_formulation_design] See [[summaries/cf_formulation_design__REPORT]] and [[concepts/multi-criterion-design-of-protective-microbiome-formulations]] for context.

## Literature Context

The candidate papers show that pairwise outcomes are common currency in microbiome work, but that they are an uncertain guide to larger communities. In larval zebrafish, two-species competition outcomes failed to predict species abundances in communities of up to five species. Interbacterial interactions became weaker when more species were present, which the authors read as higher-order interactions that stabilize complex communities [PMID 33051365](https://pubmed.ncbi.nlm.nih.gov/33051365/). In the Hydra system, frequency-dependent, nonlinear growth rates of two commensals went beyond simple pairwise competition. This agreed with the synergistic anti-fungal activity seen in vivo [PMID 26236827](https://pubmed.ncbi.nlm.nih.gov/26236827/).

Pairwise co-culture screens of other commensal collections give a mixed picture. In a gut co-culture study, most validated taxon pairs were neutralism (51.67%), then commensalism (21.67%), amensalism (18.33%), competition (5%) and exploitation (3.33%). The authors conclude that positive relationships tend to be overestimated [PMID 38600293](https://pubmed.ncbi.nlm.nih.gov/38600293/). In upper respiratory isolates from 3 healthy adults and 3 chronic rhinosinusitis patients, antagonism among healthy-donor isolates was limited to corynebacterial inhibition of staphylococci. Coaggregation was rare (2/153 pairwise interactions) [PMID 28857734](https://pubmed.ncbi.nlm.nih.gov/28857734/). Nasal species also modulated S. aureus growth in a strain- and community-specific way, with nutrient-dependent interactions as key drivers [PMID 42920146](https://pubmed.ncbi.nlm.nih.gov/42920146/). Among Neisseria, pairwise biofilms of meningococcal strains, and of meningococcal and Neisseria lactamica strains, showed coexistence. No competition was observed even under nutrient limitation. Some combinations showed commensalism or cooperative behavior [PMID 28382026](https://pubmed.ncbi.nlm.nih.gov/28382026/). In Coreoidea stinkbugs, pairwise co-culture infections revealed host-specific selectivity among Caballeronia strains, even though each strain colonized alone [PMID 41230826](https://pubmed.ncbi.nlm.nih.gov/41230826/). Methodological papers add that interaction parameters can be estimated from kinetic data, though only in a simulated and a limited experimental setting [PMID 38083503](https://pubmed.ncbi.nlm.nih.gov/38083503/). Metabolic models can also predict pairwise interaction classes in anaerobic digestion [PMID 32905861](https://pubmed.ncbi.nlm.nih.gov/32905861/). None of these studies used the PA14 competition assay.

The corpus finding of a mildly antagonistic mean synergy of −5.8% across commensal pairs against PA14 is consistent with the literature in one respect. Pairwise outcomes vary by pair and context, and neutral or near-additive results are common [PMID 38600293](https://pubmed.ncbi.nlm.nih.gov/38600293/). The near-additive Neisseria mucosa pairs (+5.3% and −2.2%) fit the coexistence seen in Neisseria biofilms [PMID 28382026](https://pubmed.ncbi.nlm.nih.gov/28382026/). That comparison is loose, because the biofilm work measured coexistence and not inhibition of a pathogen. The corpus's rests on 8 comparisons across 5 unique pairs, so it is too thin to confirm or contradict these studies.

The zebrafish and Hydra results bear on the report's main caveat. They suggest the hypothesis that additive scoring of 5-species formulations could fail through higher-order effects, even after all 10 pairs are measured [PMID 33051365](https://pubmed.ncbi.nlm.nih.gov/33051365/) [PMID 26236827](https://pubmed.ncbi.nlm.nih.gov/26236827/). Those are other host systems, so this is an extrapolation. The corpus's proposed 10-pair matrix would close only the pairwise gap. The PA14 competition data themselves are novel within this candidate set, as none of these papers tests commensal pairs against P. aeruginosa.

## Pair-level results

Pairwise testing found near-additive PA14 inhibition for *N. mucosa* combinations and modest antagonism in some other pairs. The report describes its competition assay as testing 3 commensal pairs against PA14 at multiple inoculation densities. That count differs from the 8 comparisons across 5 unique pairs reported elsewhere in the same report, and the report states both without reconciling them. [src: cf_formulation_design] The table lists the five pair results given, including the synergy figure for each pair.

| Pair | Mean pair inhibition | Mean single best inhibition | Synergy |
|---|---|---|---|
| *N. mucosa* + ASMA-2260 | 47% | 42% | +5.3% [src: cf_formulation_design] |
| ASMA-3913 + ASMA-2260 | 52% | 51% | +1.4% [src: cf_formulation_design] |
| *N. mucosa* + ASMA-2464 | 40% | 42% | −2.2% [src: cf_formulation_design] |
| ASMA-3913 + ASMA-2464 | 37% | 51% | −14.2% [src: cf_formulation_design] |
| ASMA-1478 + ASMA-1197 | −3% | 17% | −19.8% [src: cf_formulation_design] |

Overall mean synergy was −5.8%, which the report reads as mildly antagonistic on average. The *N. mucosa* pairs were near-additive (+5.3% and −2.2%). The report takes this to support *N. mucosa* as a formulation anchor that does not interfere with partners. [src: cf_formulation_design] See [[entities/neisseria-mucosa]].

## Why additive scoring is provisional

Formulation scoring assumes the combination effect equals the mean of its members. If members synergize, this underestimates the effect. If they antagonize, it overestimates it. The report found some strongly antagonistic pairs, down to −19.8% synergy. The data cover only 5 of the 10 possible pairs in the 5-species formulation. A single antagonistic interaction between untested core members could invalidate the formulation design. The additive assumption behind all NB05 and NB05b formulation rankings stays provisional until the full matrix is measured. [src: cf_formulation_design]

## Data limitations

- The conclusions rest on only 8 comparisons across 5 unique pairs, which the report calls underpowered. [src: cf_formulation_design] The report holds these as `data/pairwise_synergy.tsv`, with 8 rows. [src: cf_formulation_design]
- Only 3 A × 3 B isolate combinations were tested, which limits prediction of interactions for the full formulation. [src: cf_formulation_design]
- The `fact_pairwise_interaction` table is identical to `fact_carbon_utilization` (correlation = 1.0, mean difference = 0.0). [src: cf_formulation_design, pitfalls] The endpoint optical density (OD) data therefore do not capture co-culture metabolic interactions. Per-substrate analysis is not possible with current data. [src: cf_formulation_design, pitfalls]
- NB08 therefore pivoted to the RFU-based competition assay alone, which does capture pairwise effects. [src: cf_formulation_design, pitfalls]

## Proposed validation

The report's highest-priority experiment measures all 10 pairwise combinations of the 5 core species in the PA14 competition assay at multiple inoculation densities. It expects a complete 10-pair matrix to validate or correct additive formulation scores, identify combinations to avoid, and guide selection of 3- and 4-member subsets for mouse models. [src: cf_formulation_design]

## Open Directions

- Run the 10-pair matrix to close the gap of 5 untested pairs, then compare measured pair effects with the additive scores and correct the NB05 and NB05b rankings.
- Use the full matrix to pick the 3- and 4-member subsets to advance to mouse models.
- Obtain true per-substrate co-culture data, because the current carbon-utilization table duplicates the interaction table.
- Clarify whether the 3 pairs in the assay description or the 5 unique pairs in the synergy table define the tested set.
- Related design questions for phage cocktails are in [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].
