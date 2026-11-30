---
type: "Concept"
description: "Whether amino acid biosynthesis is near-universally complete in free-living bacteria per GapMind, including the single serine gap in Desulfovibrio vulgaris; stops short of experimental essentiality."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Conservation of amino acid biosynthesis pathways across bacteria

In a seven-organism GapMind analysis, amino acid biosynthesis was near-universally complete, with one serine gap in Desulfovibrio vulgaris. The evidence is a small, mostly Proteobacterial sample, so it supports "near-universal" and not "universal". [src: essential_metabolome] Other reports show more variation across larger sets of species. This page covers GapMind predictions only and stops short of experimental essentiality. See [[entities/gapmind]] for the tool.

## Literature Context

The most directly relevant candidate is a genome-scale survey of amino acid auxotrophy. It predicted the biosynthetic capabilities of 26,277 unique bacterial genomes spanning 12 phyla, using a metabolic pathway model validated with empirical data [PMID 37993466](https://pubmed.ncbi.nlm.nih.gov/37993466/). Auxotrophy is widespread across phyla, but the authors conservatively estimate that the majority of taxa (78.4%) can synthesize all amino acids. Auxotrophies were more prevalent in obligate intracellular parasites and in free-living taxa with genomic attributes characteristic of 'streamlined' life history strategies. Auxotrophic taxa were more abundant in host-associated environments, including the human oral cavity and gut, and in fermented foods. They were relatively rare in soil and aquatic systems [PMID 37993466](https://pubmed.ncbi.nlm.nih.gov/37993466/). These are computational predictions, not growth tests.

A second candidate is a review of proline biosynthesis. Pathway reconstruction from genome data for hundreds of eubacterial genomes showed that the glutamate-derived route is the most prevalent pathway. It also showed that alternative routes via the arginine pathway intermediate ornithine exist, and that in some organisms they contribute to or could fully account for proline synthesis [PMID 25367752](https://pubmed.ncbi.nlm.nih.gov/25367752/). This shows that a single amino acid can be made by variant routes. That bears on how a reference-based tool might score a pathway as incomplete. The other candidates cover phosphonate natural products, secretion systems, the cytoskeleton, sterol modification, cytochrome P450 and other unrelated topics. They do not bear on this page, so I do not use them.

The hub's seven-organism GapMind result is consistent with the broad survey. In the hub, 17 of 18 pathways are complete in every organism, and the only exception is serine in Desulfovibrio vulgaris. That fits the survey's finding that most bacteria can make all amino acids, and that auxotrophy is rarer in free-living, non-streamlined taxa [PMID 37993466](https://pubmed.ncbi.nlm.nih.gov/37993466/). The hub's own limits still apply. The sample is mostly Proteobacteria plus one Deltaproteobacterium, and the result cannot be generalized pan-bacterially. The larger survey gives a better-powered picture, but the hub does not test it directly.

The serine gap in D. vulgaris is a single observation. It sits comfortably with the survey's link between auxotrophy and particular lifestyles. However, the survey does not examine this organism or serine in the material available here, so I make no claim that it supports the gap. The hub's artefact explanation is a non-canonical or divergent pathway missing from GapMind's reference database. The proline review shows that alternative routes are real for at least one amino acid [PMID 25367752](https://pubmed.ncbi.nlm.nih.gov/25367752/). That makes the artefact explanation plausible, though it remains a hypothesis. The hub's proposed serine-free growth test would extend the literature, because the candidates offer no experimental check of this organism. The hub's remark that completeness is near-universal rather than strictly universal is consistent with the survey's figure of 78.4%, not 100%. The two figures come from very different sample sizes and methods, so they should not be reconciled numerically. The wider pan-bacterial GapMind comparison and the Black Queen link are not addressed by these candidates.

## Conservation in seven organisms

The essential_metabolome report found 17 of 18 amino acid biosynthesis pathways present in all 7 organisms, which is 100% within this sample. The conserved complete pathways are arg, asn, chorismate, cys, gln, gly, his, ile, leu, lys, met, phe, pro, thr, trp, tyr and val. The report reads this conservation as a minimal metabolic repertoire for independent growth. It also reads it as suggesting that amino acid prototrophy is the ancestral state for free-living bacteria. [src: essential_metabolome]

Six organisms have 18/18 pathways complete: Caulobacter vibrioides, Shewanella oneidensis, Pseudomonas aeruginosa, Pseudomonas putida, Sinorhizobium meliloti and Azospirillum brasilense. Desulfovibrio vulgaris has 17/18, or 94.4%. [src: essential_metabolome]

## The serine gap in Desulfovibrio vulgaris

Serine biosynthesis is present in only 6 of 7 organisms (85.7%). Desulfovibrio vulgaris is the only one lacking a complete serine pathway under GapMind's complete or likely_complete categories. The report also states that no pathways are truly universal (100%) even in this small sample. That blanket statement sits awkwardly beside the result that 17 of 18 amino acid pathways are present in all seven organisms. The report does not reconcile the two in the quotes available here. The report judges the hypothesis of a universally complete core of pathways to be partially supported with significant caveats. [src: essential_metabolome] See [[entities/desulfovibrio-vulgaris-hildenborough]].

The report lists the niches of D. vulgaris as anaerobic sediments, biofilms and intestinal tracts. It describes the organism as living in anaerobic, organic-rich environments. [src: essential_metabolome] The report offers hypotheses for the gap:
- **Genuine auxotrophy.** The organism may truly depend on external serine. [src: essential_metabolome] Environmental protein degradation could supply serine. [src: essential_metabolome]
- **Genomic economy.** Losing energetically costly genes could pay off when the product is freely available. [src: essential_metabolome] Streamlining could also help when nutrients are abundant. [src: essential_metabolome]

The gap may also be a GapMind artifact. These alternatives are all untested:
- The organism may use a non-canonical serine pathway that is absent from GapMind's reference database. [src: essential_metabolome]
- It may use divergent enzymes that fall below GapMind's homology threshold. [src: essential_metabolome]
- The genes may be present but unannotated in the assembly. [src: essential_metabolome]

The report proposes three checks. It suggests looking at lower-confidence GapMind predictions for a serine pathway with "steps_missing" status in D. vulgaris. It suggests a literature review of whether serine auxotrophy is documented experimentally. It proposes testing growth on serine-free minimal media to confirm auxotrophy. [src: essential_metabolome]

## Variation beyond this sample

Other reports show that pathway completeness varies more across wider sets of species, so the seven-organism result should not be generalized. The report itself says its limited phylogenetic diversity prevents generalization to a pan-bacterial scale. It says that among organisms with experimental essential gene data, some metabolic diversity exists, likely reflecting ecological adaptation and nutrient availability. [src: essential_metabolome]

A separate GapMind analysis lists asparagine biosynthesis gaps in 24 organisms across diverse phyla. [src: functional_dark_matter] This **contrasts** with asn being complete in all seven organisms above. [src: essential_metabolome] The reports use different samples, so the two results do not directly conflict.

Valine/leucine biosynthesis (heterogeneity 0.60), tryptophan (0.51) and lysine/threonine (0.49) were the most heterogeneous pathways across species. The report reads this as some populations keeping biosynthetic independence while others lose it, consistent with Ramoneda et al. (2023) across 26,277 bacterial genomes. It also interprets amino acid biosynthesis pathways as largely essential, because organisms cannot scavenge all amino acids in all growth conditions tested. The same report finds carbon source utilization pathways 3.7× more likely to be latent than amino acid biosynthesis pathways (24.3% vs 6.5%). It proposes that amino acid genes are kept under stronger purifying selection. [src: metabolic_capability_dependency] See [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]].

In the pan-bacterial GapMind comparison, completeness is lower when only core genes are counted:

| Pathway | All genes | Core only | Gap |
|---|---|---|---|
| Leucine | 0.614 | 0.468 | 0.146 [src: pathway_capability_dependency] |
| Valine | 0.614 | 0.468 | 0.146 [src: pathway_capability_dependency] |
| Arginine | 0.613 | 0.472 | 0.141 [src: pathway_capability_dependency] |
| Lysine | 0.804 | 0.664 | 0.140 [src: pathway_capability_dependency] |
| Threonine | 0.803 | 0.663 | 0.140 [src: pathway_capability_dependency] |

## Caveats

GapMind covers about 80 carbon and amino acid pathways, not full metabolism. [src: annotation_gap_discovery] Pathway completeness measures gene presence, not expression, so transcriptomics would be needed to link expressed biosynthesis to metabolite pools. [src: nmdc_community_metabolic_ecology] Auxotrophs would depend on external nutrients or on symbiotic or commensal relationships. [src: essential_metabolome]

## Tensions

- The seven-organism result shows 17 of 18 pathways at 100% [src: essential_metabolome], while the same report states that no pathways are truly universal (100%) in its small sample. [src: essential_metabolome] The quotes do not say how the two statements fit together.
- The seven-organism result shows 17 of 18 pathways at 100%. [src: essential_metabolome] The wider comparisons show heterogeneity in valine/leucine, tryptophan and lysine/threonine biosynthesis. [src: metabolic_capability_dependency] They also show pan-bacterial completeness well below 1. [src: pathway_capability_dependency] The reports use different samples and measures, so they are not averaged here.

## Open Directions

- Check lower-confidence GapMind predictions for a D. vulgaris serine pathway with "steps_missing" status. This would test whether the gap is a threshold artifact.
- Review the literature on whether D. vulgaris serine auxotrophy is documented.
- Grow D. vulgaris on serine-free minimal media to confirm or reject auxotrophy.
- Repeat the completeness survey on a phylogenetically broader genome set, to test the "ancestral prototrophy" interpretation beyond Proteobacteria.
