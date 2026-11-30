---
type: "Concept"
description: "Asks how well genome-derived carbon pathway profiles associate with or predict isolation environment and lifestyle within a genus; stops at species-level classification and does not cover phylogenetic modelling."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Carbon pathway profiles as predictors of environment and lifestyle

Genome-derived carbon pathway profiles carry a real but modest signal about isolation environment within [[entities/pseudomonas|Pseudomonas]]. Profiles differ significantly between environments, but they classify environment only moderately well. [src: discoveries, pseudomonas_carbon_ecology] The evidence comes mostly from one genus-wide Pseudomonas analysis. Other reports add related observations, but none of them tests carbon-profile prediction in the same way.

## Association with isolation environment in Pseudomonas

Among 54 free-living and plant-associated Pseudomonas species (at least 5 genomes, at least 60% majority environment agreement), a [[entities/permanova|PERMANOVA]]-like permutation test with 999 permutations gave p = 0.006. Between-group mean distance (2.054) exceeded within-group mean distance (1.890). The between/within ratio was 1.087. [src: pseudomonas_carbon_ecology] The central digest reports the same association among free-living species. [src: discoveries] The report reads this as evidence of metabolic niche partitioning within the genus. [src: pseudomonas_carbon_ecology]

In a [[entities/principal-component-analysis|principal component analysis]] of these species, the first 5 components captured 74.9% of variance. PC1 explained 31.2% and PC2 explained 17.9%. [src: pseudomonas_carbon_ecology]

## Predictive accuracy is modest

A [[entities/random-forest-classification|Random Forest]] separated 4 environment classes (soil 13, freshwater 13, plant_surface 19, rhizosphere 6; n = 51). It reached balanced accuracy 0.408 +/- 0.169 in 5-fold stratified cross-validation, against a 0.250 chance baseline. [src: pseudomonas_carbon_ecology] The digest gives the same result as 0.41 versus 0.25. [src: discoveries] The report calls the profiles not strongly predictive, though they carry ecological signal. It judged the hypothesis of ecology prediction from carbon profiles partially supported. It also concluded that profiles are insufficient alone to discriminate fine-grained environment types among free-living species. [src: pseudomonas_carbon_ecology]

The report offers three likely reasons for the moderate accuracy: small classes, overlap between related environments such as soil and rhizosphere, and the coarse resolution of 62 GapMind pathways. See [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]] for pathway-prediction limits. Majority-vote environment labels may add to the problem. They hide generalist species that live in several environments. The report names *P. fluorescens* and *P. putida* as isolated from multiple environments. [src: pseudomonas_carbon_ecology]

## Which pathways discriminate

D-serine, arabinose, rhamnose and fucose are the most discriminating pathways. [src: discoveries] The classifier importances were:

| Pathway | Importance | Report's description |
|---|---|---|
| D-serine | 0.132 | associated with rhizosphere niches [src: pseudomonas_carbon_ecology] |
| Arabinose | 0.094 | plant-derived pentose sugar [src: pseudomonas_carbon_ecology] |
| Rhamnose | 0.086 | plant cell wall component [src: pseudomonas_carbon_ecology] |
| Fucose | 0.085 | plant/animal glycan sugar [src: pseudomonas_carbon_ecology] |
| Xylose | 0.070 | hemicellulose-derived sugar [src: pseudomonas_carbon_ecology] |

The report cites Ghirardi et al. (2012), who associated rhizosphere competence in fluorescent pseudomonads with catabolic profile diversity. The report calls this consistent with D-serine, arabinose and rhamnose as top discriminators. It also cites Saati-Santamaria et al. (2022), who found niche-dependent functional divergence in 3,274 Pseudomonas genomes. The report claims to be the first systematic quantification of standardized carbon pathway profiles across 433 species and 12,732 genomes. [src: pseudomonas_carbon_ecology]

## Lifestyle: richness differences are small

Across species with at least 5 genomes, free-living and plant-associated species had median richness of 57 pathways complete in more than 50% of genomes. Host-associated species had a median of 55. Within Pseudomonas_E the ordering held, but the gaps were small. Plant-associated species averaged 56.7 pathways, free-living 56.1 and host-associated 55.2. The lifestyle categories overlap substantially there, so lifestyle variation is subtler than the deep phylogenetic divide. [src: pseudomonas_carbon_ecology]

## Related signals in other reports

Plant-association markers show a genus-scale pattern. The plant microbiome report reads most marker-level signals as genus-scale. Marker presence does not reliably separate plant-associated from non-plant species within genera. Within-genus permutation found 3 of 15 markers significant at species level. [src: plant_microbiome_ecotypes] These are markers, not carbon profiles. See [[concepts/phylogenetic-structure-versus-ecological-adaptation-in-gene-content-patterns]].

At community scale, carbon utilization pathways rather than amino acid pathways dominate PC1 in the NMDC ecosystem analysis. The report suggests carbon substrate availability is the primary axis of ecosystem metabolic type, with amino acid biosynthesis secondary at PC2. [src: nmdc_community_metabolic_ecology] See [[concepts/ecosystem-differentiation-of-community-metabolic-potential]].

In the ENIGMA/CSP (carbon source phenotypes) binary-growth model, carbon sources had AUC (area under curve) 0.695 across 8,965 pairs, interpreted as moderately predictable. [src: genotype_to_phenotype_enigma]

In lung isolates ("lung PA" in the cystic fibrosis formulation report), the main variation (PC1 = 79%) lay in sorbitol, mannitol and gluconate pathways. The formulation does not target these substrates. [src: cf_formulation_design]

## Open Directions

- Replace majority-vote labels with multi-label or habitat-fraction labels for generalist species such as *P. fluorescens* and *P. putida*. Then repeat the Random Forest. This tests whether label noise limits the 0.408 accuracy.
- Add finer pathway or gene-level features beyond the 62 GapMind pathways. This tests the coarse-resolution explanation.
- Run the environment classifier within single genera, using the within-genus permutation approach of the plant study. This would show whether the signal is genus-scale or species-scale.
- Merge sparse classes such as rhizosphere (6 species) or add more genomes. This tests the small-sample explanation.
- Test lifestyle (free-living, host-associated, plant-associated) as a classification target from carbon profiles. The richness comparison alone does not show whether lifestyle is predictable.
