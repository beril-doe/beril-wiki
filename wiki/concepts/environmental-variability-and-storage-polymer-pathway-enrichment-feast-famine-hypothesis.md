---
type: "Concept"
description: "Whether carbon-storage pathways such as PHB synthesis are enriched in temporally variable environments and depleted in stable or host-associated ones; stops at genomic association, not fitness measurement."
sources: ["summaries/conservation_fitness_synthesis__REPORT.md", "summaries/ecotype_analysis__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Environmental variability and storage-polymer pathway enrichment (feast/famine hypothesis)

The feast/famine hypothesis asks whether carbon-storage pathways such as polyhydroxybutyrate (PHB) synthesis are enriched in temporally variable environments and depleted in stable or host-associated ones. The evidence is a genomic association from one report, `phb_granule_ecology`, across 27,690 species, and it does not measure fitness. The report states strong support for the hypothesis, but it does not treat the hypothesis as the sole driver, and it lists caveats about metadata and phylogeny. [src: phb_granule_ecology]

## The hypothesis and the main test

The classical feast/famine hypothesis (Dawes & Senior 1973) proposes that PHB is most advantageous under temporal carbon fluctuation. The report calls its analysis the first pan-bacterial genomic test of this hypothesis. The analysis covers 27,690 species with classified primary environments. [src: phb_granule_ecology]

PHB presence is associated with environmental variability category (chi2 = 1,656.36, p ~ 0, dof = 2). The report reads this as strong support for H1a: PHB pathway genes are enriched in clades from temporally variable environments and depleted in stable or host-associated ones. [src: phb_granule_ecology]

## Prevalence gradient by environment

PHB prevalence falls along an expected-variability gradient. Plant and soil species sit at the high end, and clinical and animal species sit at the low end. The difference between the extremes is more than 10-fold. [src: phb_granule_ecology]

| Primary environment | Species | phaC prevalence | Expected variability |
|---|---|---|---|
| Plant-associated | 625 | 44.0% | High [src: phb_granule_ecology] |
| Soil | 1,484 | 43.6% | High [src: phb_granule_ecology] |
| Wastewater/engineered | 1,124 | 34.5% | High [src: phb_granule_ecology] |
| Freshwater | 3,263 | 25.5% | Moderate [src: phb_granule_ecology] |
| Sediment | 1,020 | 20.1% | Moderate [src: phb_granule_ecology] |
| Marine | 3,010 | 18.7% | Low [src: phb_granule_ecology] |
| Human associated | 1,237 | 11.1% | Low [src: phb_granule_ecology] |
| Human clinical | 2,472 | 7.4% | Low [src: phb_granule_ecology] |
| Animal associated | 3,711 | 3.3% | Low [src: phb_granule_ecology] |

The report reads the plant-to-animal contrast as genomic evidence for the hypothesis at evolutionary timescales. [src: phb_granule_ecology]

Family-level patterns point the same way. PHB-enriched families skew toward freshwater and wastewater, and depleted families skew toward marine and host-associated environments. Enriched families skew toward freshwater (5/41) and wastewater (3/41). Depleted families skew toward marine (18/62) and host-associated (12/62). [src: phb_granule_ecology]

## Robustness to genome size

The enrichment holds within all four genome-size quartiles, with fold enrichment of 1.4–4.6x and all p < 1e-11. The report interprets this as environmental selection that operates independently of genome size. It also calls this a specific selective force, not a consequence of metabolic versatility. [src: phb_granule_ecology] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]] for the general problem.

## Context from other work

The report places its result next to other studies.
- It extends feast/famine observations from individual species, such as *Cupriavidus necator* competition experiments, to a tree-of-life-scale pattern. It calls the result genomic evidence that environmental variability has been a major selective driver of PHB pathway maintenance and acquisition. [src: phb_granule_ecology]
- Mason-Jones et al. (2023) found that intracellular carbon storage, including PHB, in soil is 0.19-0.46x extractable microbial biomass. [src: phb_granule_ecology]
- Viljakainen & Hug (2021) mapped PHA depolymerase genes across 3,078 metagenomes. They found the highest frequency in wastewater and the lowest in marine environments. [src: phb_granule_ecology] The report says its synthesis-gene analysis shows the same gradient from the production side. [src: phb_granule_ecology]
- Obruca et al. (2018, 2020) and Muller-Santos et al. (2021) documented PHB-mediated resistance to UV, osmotic, oxidative, temperature and freezing stresses. [src: phb_granule_ecology] PHB therefore serves functions beyond carbon storage, including stress resistance, redox balance and cryoprotection. [src: phb_granule_ecology]

## Related host-association signals

Other reports show depletion in host-associated niches for different traits. These results are consistent with the pattern but do not test PHB.
- In the lanthanide methylotrophy atlas, host-associated environments (107,600 genomes) have an xoxF rate of 0.22 %, with OR (odds ratio) 0.058 and BH-FDR (Benjamini-Hochberg false discovery rate) p_BH of 0.0. [src: lanthanide_methylotrophy_atlas] The report reads this as consistent with absent methylotrophy in the gut/host niche. [src: lanthanide_methylotrophy_atlas] See [[concepts/environmental-association-of-lanthanide-dependent-methanol-oxidation-genes]].
- Among *Pseudomonas* species with at least 5 genomes, free-living and plant-associated species have a median of 57 carbon pathways complete in more than 50% of genomes. Host-associated species have a median of 55. [src: pseudomonas_carbon_ecology] The report considers pathway loss in host-associated clades strongly supported. [src: pseudomonas_carbon_ecology] Host-associated and free-living subgenera differ by more than 50 percentage points for 7 pathways and more than 10 points for 15 pathways. [src: pseudomonas_carbon_ecology] See [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism]].

## Tensions and caveats

- The ecotype analysis found no significant difference in environment effects between free-living environmental bacteria and host-associated bacteria (p=0.66). That null result concerns a different analysis from the PHB test, so it does not directly contradict the PHB gradient. [src: ecotype_analysis]
- Environment metadata are sparse. 34.9% of species have "other_unknown" as primary environment, and the report says the enrichment may underestimate the true signal. [src: phb_granule_ecology] In the family analysis, "other_unknown" dominates (30/41 enriched, 26/62 depleted), which limits interpretation. [src: phb_granule_ecology]
- The H1a result is robust to genome-size stratification, but the report says phylogenetically controlled analyses, such as phylogenetic logistic regression, would strengthen it by accounting for shared ancestry. [src: phb_granule_ecology]
- The report calls the hypothesis supported but not necessarily the sole driver. [src: phb_granule_ecology]
- A separate synthesis report leaves open whether organisms from more variable environments have more core trade-off genes. It proposes connecting laboratory fitness to AlphaEarth environmental data. [src: conservation_fitness_synthesis]

## Open Directions

- Run phylogenetic logistic regression of PHB presence on environment category. This would test whether the gradient survives shared ancestry, the gap the report itself names.
- Improve environment labels for the "other_unknown" species. See [[concepts/harmonizing-free-text-isolation-source-and-environment-metadata]]. Then recompute prevalence and the chi-squared test to see whether the signal grows.
- Link PHB-carrying organisms to laboratory fitness data under fluctuating versus constant carbon. This would move from genomic association to fitness measurement.
- Test whether stress-resistance roles, not carbon fluctuation, explain the enrichment in soil and plant environments. This would address the multiple-selective-pressure caveat.
