<!-- tension-hash: 1df092570c4eef03 -->
# Weak Environment Correlation Versus Within-Family Environment Effects on Gene Content

Two results bear on how environment relates to gene content. In species-level ecotype correlations, the environment signal is weak against phylogeny: median partial correlation 0.0025 for environment vs 0.0143 for phylogeny. [src: discoveries] Yet 20/141 families show within-family environment effects on AMR. [src: amr_environmental_resistome] The TENSION notes that the two use different genes, ranks and tests. This matters because the stakes are how far an observed environment association should be read as negligible, and whether it is confined to particular families or gene classes. The framing comes from [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]].

## Evidence Sides

**Side A: environment is weak against phylogeny at species level**

- Species-level ecotype correlations give a median partial correlation of 0.0025 for environment against 0.0143 for phylogeny. [src: discoveries]
- The direction is that environment is weak relative to phylogeny. The TENSION gives no threshold for this comparison. [src: discoveries]
- The comparison is at species level, and the TENSION notes that it differs from Side B in genes, ranks and tests. [src: discoveries]

**Side B: environment effects appear within families on AMR**

- 20/141 families show within-family environment effects on AMR. [src: amr_environmental_resistome]
- The denominator is 141 families, and the unit is the family rather than the species. The TENSION gives no threshold for calling an effect present. [src: amr_environmental_resistome]
- The gene set is AMR. The TENSION notes it differs from the genes in Side A. [src: amr_environmental_resistome]

## Possible Reconciliations

- **Hypothesis: scale.** Environment effects may be visible within families but diluted in species-level correlations. This is untested here.
- **Hypothesis: gene class.** AMR genes may behave differently from the genes in the ecotype analysis, so the two results need not conflict. The TENSION says only that the genes differ.
- **Hypothesis: test and rank.** The different ranks and tests may give different sensitivity. Neither result is shown to be an artefact of this.
- Neither side is preferred, and the figures are not averaged or merged.

## Resolving Work

- Data: the ecotype-analysis species and the AMR families. Method: run the same test and the same rank on both gene sets. Question: does the weak environment signal persist when the genes are AMR?
- Data: the AMR gene content of the 141 families. Method: compute species-level partial correlations for environment and phylogeny. Question: does the species-level environment signal stay weak for AMR?
- Data: the ecotype-analysis gene content grouped by family. Method: repeat the within-family environment test used for AMR. Question: do non-AMR genes show within-family effects in a comparable share of families?
- Data: the 20/141 families with effects against the rest. Method: compare their lineages and sampling. Question: do the effects concentrate in particular lineages?
- Data: both analyses under one threshold for calling an effect present. Method: sensitivity analysis across thresholds. Question: does the apparent disagreement change with the threshold?
