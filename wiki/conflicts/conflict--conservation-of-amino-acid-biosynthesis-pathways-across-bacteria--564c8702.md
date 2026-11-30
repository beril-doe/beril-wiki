<!-- tension-hash: 564c87020a7485ae -->
# Near-Universal Amino Acid Biosynthesis Versus Heterogeneity Across Wider Samples

Reports on amino acid biosynthesis pathway conservation across bacteria point in different directions. A seven-organism analysis finds 17 of 18 pathways at 100% [src: essential_metabolome], while wider comparisons show heterogeneity in some pathways and pan-bacterial completeness well below 1 [src: metabolic_capability_dependency] [src: pathway_capability_dependency]. This matters because the claim of a conserved, minimal biosynthetic repertoire depends on which sample and measure is used. The reports use different samples and measures, so they are not averaged here. The framing concept is [[concepts/conservation-of-amino-acid-biosynthesis-pathways-across-bacteria]], which covers GapMind predictions only and stops short of experimental essentiality.

## Evidence Sides

**Side A: near-universal completeness in a small sample**

- The seven-organism result shows 17 of 18 pathways at 100%. [src: essential_metabolome]
- The concept context notes the sample is small and mostly Proteobacterial, so it supports "near-universal" and not "universal". The one serine gap is in Desulfovibrio vulgaris. [src: essential_metabolome]

**Side B: heterogeneity in wider comparisons**

- The wider comparisons show heterogeneity in valine/leucine, tryptophan and lysine/threonine biosynthesis. [src: metabolic_capability_dependency]
- They also show pan-bacterial completeness well below 1. [src: pathway_capability_dependency]

No figure is shared between the sides beyond the seven-organism result, and the tension text gives no common denominator or threshold. Neither side is preferred.

## Possible Reconciliations

- **Hypothesis: sample composition.** The seven organisms are a small, mostly Proteobacterial set, so their near-universality may not extend to broader taxa. This would let both results hold.
- **Hypothesis: measure differences.** The reports use different samples and measures, so completeness within a small sample and pan-bacterial completeness may not be directly comparable. A shared definition could show whether the gap is real or definitional.
- **Hypothesis: pathway-specific variation.** Heterogeneity may concentrate in the named pathways (valine/leucine, tryptophan, lysine/threonine), while the other pathways remain conserved broadly.

## Resolving Work

- Data: GapMind predictions for the seven organisms and the wider sets. Method: apply one completeness definition and threshold to all sets. Question: does 17 of 18 pathways at 100% survive in larger samples?
- Data: the wider-comparison pathway calls for valine/leucine, tryptophan and lysine/threonine. Method: stratify by taxonomic group. Question: is the heterogeneity driven by lineages absent from the seven-organism sample?
- Data: pan-bacterial completeness values from the pathway_capability_dependency analysis. Method: recompute them restricted to the seven organisms. Question: do the two measures agree on the same organisms?
- Data: the Desulfovibrio vulgaris serine gap. Method: check it against genome annotation and, separately, fitness evidence. Question: is the gap a true absence or a prediction artifact?
- Data: the same pathways across sample sizes. Method: subsample the wider sets to seven organisms repeatedly. Question: how often does a small sample look near-universal by chance?
