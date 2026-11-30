---
type: "Concept"
description: "Covers using measured carbon-source fitness experiments in reference organisms to call compound utilization independently of genome-annotation filters, and its limits for target isolates."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md"]
---
# Measured fitness as independent evidence of carbon utilization

The evidence is one compound in one project, and it does not extend to the target isolates. [src: enigma_carbon_census_1]

## The measured-fitness route in the ENIGMA Carbon Census

The census defines a compound as callable if it has an ENIGMA-isolate utilizer call or a Tier-1 measured RB-TnSeq (random barcode transposon sequencing) carbon-source fitness experiment. It uses [[entities/fitness-browser]] carbon-source experiments as its Tier 1 measured-utilization channel. A structural re-match (name to PubChem to InChIKey) of Tier-1 experiments was run in notebook NB02c. That re-match found one match, for lauric acid. [src: enigma_carbon_census_1]

Lauric acid became the ninth callable compound because it has a Tier-1 measured carbon-source growth experiment, confirmed by the InChIKey re-match. It is the 9th callable on an independent measured-fitness basis, and the catabolic-direction filter does not apply to it. [src: enigma_carbon_census_1] See [[concepts/catabolic-direction-filtering-and-mis-scored-carbon-calls]] for that filter.

## Related evidence from another project

This is a separate point from the census result. In the ADP1 triple-essentiality report, growth measurements did not validate flux balance analysis (FBA) predictions as a tie-breaker and supplied genuinely independent information. [src: adp1_triple_essentiality] That shows independence from model predictions, not from the catabolic-direction filter. Compare [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]].

## Limits for target isolates

The Fitness Browser organism for lauric acid is a reference bacterium, not an ENIGMA isolate, so the isolate deliverable is unchanged. The census table lists lauric acid (necromass, Fatty acids, T1_measured) with 0 strains, 0 high-certainty strains, 0 genera and 0 field genera. It has no ENIGMA-isolate or field rows and is absent from deliverable (a). It contributes no ENIGMA-isolate phylogenetic prediction. It is necromass-sourced but adds nothing to the source contrast. Adding it makes Fatty acids coverage 1/10 but does not change the verdict against formal support for a class gradient. The census classes it as a Fatty acid callable on a measured_fitness basis only. [src: enigma_carbon_census_1]

## General caveats on fitness as evidence

- The ADP1 report found RB-TnSeq systematically disagreed with knockout experiments (κ<0 across all thresholds). It attributes this to RB-TnSeq measuring fitness cost rather than lethality. [src: adp1_triple_essentiality] See [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality]].
- Across 14 Fitness Browser organisms and 18 carbon sources, candidate genes with confidence scoring were assigned to 96 (47.8%) of 201 gapfilled enzymatic reaction-organism pairs. [src: annotation_gap_discovery]
- The annotation_gap_discovery report mapped 109 Fitness Browser carbon-source condition names to ModelSEED compound identifiers by hand. Mapping errors would produce spurious false negatives. [src: annotation_gap_discovery]
- In that report, gene fitness significance depends on the |fitness| threshold and experiment count. Organisms with fewer carbon-source experiments have less statistical power. [src: annotation_gap_discovery]
- Ortholog-transferred fitness mixes signals from several Fitness Browser organisms with different respiratory-chain architectures. Direct single-organism measurements on aromatic substrates would be more definitive. [src: aromatic_catabolism_network]
- The functional_dark_matter report's evidence-weighted approach limits conservation assessment to the 48 Fitness Browser organisms. [src: functional_dark_matter] The metabolic_capability_dependency report notes that only 48 organisms were fitness-tested, which may inflate apparent conservation of pathways in untested clade members. [src: metabolic_capability_dependency]
- Single-organism laboratory fitness omits field competition, cross-feeding and syntrophy. [src: lab_field_ecology]

## Open Directions

- Test whether the reference-organism lauric acid call transfers to ENIGMA isolates. Run growth assays on the isolates, or check their genomes for orthologs of the genes that carry the measured fitness. This would close the gap between a reference-bacterium call and an isolate call.
- Run the InChIKey re-match across all Fitness Browser carbon-source experiments and count how many other compounds gain measured-fitness calls. This would show whether lauric acid is an exception.
- Audit the 109 manual condition-to-compound mappings against structural identifiers. This would measure how many false negatives the mapping creates.
- Compare measured-fitness calls with annotation-filtered calls for the same compounds. This would show how much each route adds to the other.
