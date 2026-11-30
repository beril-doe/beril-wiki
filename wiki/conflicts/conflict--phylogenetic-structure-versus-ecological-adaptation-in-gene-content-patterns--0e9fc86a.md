<!-- tension-hash: 0e9fc86a1143e5dc -->
# Phylogeny-dominated gene content versus ecology surviving phylogenetic control: a tension

Two projects ask whether ecology or phylogeny better explains genomic patterns, and their headline results point in different directions. Cross-species partial correlations find phylogeny dominant in 60.5% of species and environment effects significant in few. [src: ecotype_analysis] Within-species GC tests find ecological effects surviving phylogenetic control in 82% of testable species. [src: gc_ecotype_ecology] The two use different data, tests and response variables, so they are not directly comparable. The question matters because it decides whether gene-content ecotypes and lifestyle-pathway profiles are read as niche adaptation or as phylogenetic and demographic substructure. See [[concepts/phylogenetic-structure-versus-ecological-adaptation-in-gene-content-patterns]].

## Evidence Sides

**Phylogeny dominates gene content (ecotype_analysis)**

- Cross-species partial correlations find phylogeny dominant in 60.5% of species. [src: ecotype_analysis]
- Environment effects are significant in few species. [src: ecotype_analysis]
- The response variable is gene content, and the analysis is a correlation across species. [src: ecotype_analysis]

**Ecology survives phylogenetic control (gc_ecotype_ecology)**

- Within-species GC tests find ecological effects surviving phylogenetic control in 82% of testable species. [src: gc_ecotype_ecology]
- The response variable is GC content, and the tests are run within species. [src: gc_ecotype_ecology]

## Possible Reconciliations

- **Hypothesis: scale of analysis.** Phylogeny may dominate in comparisons across species, while ecology acts within species after phylogenetic control. Neither report tests this directly.
- **Hypothesis: response variable.** Gene content and GC content may respond differently to environment, so the two results would describe different traits rather than conflict.
- **Hypothesis: test sensitivity.** Different tests and controls may differ in how much ecological signal they can detect. This is untested here.

## Resolving Work

- Run the within-species phylogenetic-control test from gc_ecotype_ecology with gene content as the response, and ask whether the ecological effect survives for gene content.
- Run the cross-species partial-correlation design from ecotype_analysis with GC content as the response, and ask whether phylogeny still dominates.
- Apply both designs to the same species set, and ask whether the species counted as phylogeny-dominated overlap with those showing ecological effects after phylogenetic control.
