---
type: "Concept"
description: "Using confident prediction errors, model uncertainty and field relevance to rank new growth experiments, and how such a ranking is to be validated; it stops at wet-lab outcomes."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md"]
---
# Active learning for selecting growth experiments from model errors

This page covers how confident prediction errors, model uncertainty and field relevance can rank new growth experiments, and how such a ranking is to be validated. The only worked case is one report, genotype_to_phenotype_enigma, which delivers a ranking and a 50-experiment proposal. The report calls its active-learning hypothesis (H6) only partially supported, and the formal test against random selection is not yet done. [src: genotype_to_phenotype_enigma] The page stops at wet-lab outcomes.

## Where the errors come from

The full-corpus genus-blocked holdout audited 42,771 per-pair growth predictions and gave overall accuracy of 65.1%. It had 7,844 false positives, where the model predicted growth but none occurred. It had 7,101 false negatives, where the model predicted no growth but growth occurred. This audit is the NB09 notebook. [src: genotype_to_phenotype_enigma]

Restricting to predictions with |p − 0.5| > 0.25 leaves 1,276 high-confidence errors. These are cases where the model commits to a wrong answer, not borderline calls. They concentrate in genus × condition-class cells. Examples are Methylobacterium on amino acids, Sphingomonas on other carbon sources and [[entities/microbacterium|Microbacterium]] on nucleosides. [src: genotype_to_phenotype_enigma]

The report reads confident errors as the most informative signal for active learning. It offers three possible causes. One is a missing feature, such as a gene family absent from the KO (KEGG ortholog) ontology. Another is a regulatory mismatch. The third is a genuine biological oddity. It does not establish which applies. [src: genotype_to_phenotype_enigma]

Other projects show model errors in other settings. In Acinetobacter baylyi ADP1, growth defect rates are uniform across flux balance analysis (FBA) classes, so growth data do not separate FBA-essential from FBA-blocked predictions. Almost all discordant aromatic degradation genes were FBA-under-predicted: the model gave zero flux, yet deletion impaired growth. Glucarate flux correlated positively with growth, opposite to prediction, which suggests condition-specific model inaccuracies. [src: adp1_triple_essentiality] Draft models from automated RAST annotations carry systematic errors. Their 42.5% baseline FBA accuracy is dominated by false positives from overly permissive growth predictions. [src: annotation_gap_discovery] These reports do not themselves propose experiments from these mismatches. See [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]] and [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]].

## The ranking

Pairing high-confidence errors with uncertainty-rich regions produces the candidate ranking used in NB10. The 343 testable conditions are scored by error rate × model uncertainty × field relevance weight. Field relevance doubles the weight for conditions matching [[entities/oak-ridge-reservation|Oak Ridge]] geochemistry. These are nitrogen sources including nitrate, organic acids tied to necromass decomposition, low-pH-compatible substrates and aromatic compounds. The report ties this to nitric-acid-driven pH decline and organic acid accumulation in plume sediments. The weighting turns generic machine-learning uncertainty into bioremediation priorities. [src: genotype_to_phenotype_enigma]

The top 10 conditions are fumaric acid, melibionic acid, fumarate, itaconic acid, 2-hydroxypropanoic acid (lactic acid), hydroxy-glutaric acid γ-lactone, difumarate, L-glutamic acid, nitrate and pyruvic acid. The ranking yields a 50-condition list that prioritizes organic acids (fumaric, melibionic, itaconic), nitrate and low-pH-relevant substrates. [src: genotype_to_phenotype_enigma]

For genus choice, Prescottella (16% growth rate across tested conditions) and Microbacterium (23%) are the most informative subjects. Their predictions are among the least reliable, and new data would improve cross-genus generalization. Combining genus and condition rankings gives a 50-experiment proposal for ENIGMA's next growth screens. [src: genotype_to_phenotype_enigma]

## Validation

The report's retrospective argument is that the proposed 50 experiments correspond to 7,844 prediction failures. It says resolving even a fraction would move accuracy from 65.1% toward the per-class ceiling of ~78% seen on amino acids and nucleosides. [src: genotype_to_phenotype_enigma] This is a projection, not a measured gain.

The formal test is still to do. It would add experiments in active-learning-ranked versus random order, using held-out current data. It would measure accuracy gain per labeled pair. Until then the ranking is in place and actionable, but H6 is only partially supported. Wet-lab execution is an ENIGMA experimental decision, not an analytical one. [src: genotype_to_phenotype_enigma]

## Related prioritization schemes

Other projects rank experiments by different criteria, with no error-driven ranking. The functional_dark_matter roadmap ranks MR-1 first, with 61 candidates (47 fitness-active and 14 essential), 83 synteny-validated pairs and 31 cofit-validated pairs. See [[entities/shewanella-oneidensis-mr-1]]. It also reports 61.7% lab-field concordance across 47 testable dark gene clusters. A separate prioritization of essential dark genes gives 50 ranked candidates amenable to CRISPRi (CRISPR interference) knockdown. [src: functional_dark_matter] The metal_fitness_atlas report says its 149 novel gene candidates could be validated directly in organisms where they are predicted to matter. That report's repertoire prediction failed validation, because gene presence/absence does not predict metal tolerance. It says a regulatory or expression-based model is needed. [src: metal_fitness_atlas]

## Open Directions

- Run the retrospective subsampling on held-out ENIGMA data. Compare accuracy gain per labeled pair for ranked versus random addition. This closes the gap in H6.
- Test whether the three explanations for confident errors (missing feature, regulatory mismatch, biological oddity) can be told apart. One way is to check whether the KO ontology lacks the relevant gene family in the high-error genus × condition cells.
- Ablate the field-relevance doubling. This would show how much of the top 50 comes from error and uncertainty and how much from the Oak Ridge weight.
- Add FBA-model disagreements, such as the ADP1 under-predicted aromatic genes, as a second error source in the ranking. Then compare the resulting lists.
