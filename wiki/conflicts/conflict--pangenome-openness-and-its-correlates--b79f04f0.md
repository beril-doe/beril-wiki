<!-- tension-hash: b79f04f0b8f6d0b6 -->
# Pangenome Openness: Null Against Genus-Level M22 Gains, Yet Correlated With Species-Level Pathway Variability

Two projects report different relationships between pangenome openness and gene-content signals. One finds openness null against genus-level M22 gains [src: gene_function_ecological_agora]. The other finds that pathway variability correlates with openness at species level [src: pathway_capability_dependency]. The M22 report treats the two as measuring distinct phenomena [src: gene_function_ecological_agora]. This matters because [[concepts/pangenome-openness-and-its-correlates]] asks which gene-content signals go with open pangenomes, and the two results point in different directions for that question.

## Evidence Sides

**Side A: openness is null against genus-level M22 gains**

- Openness is null against genus-level M22 gains [src: gene_function_ecological_agora].
- The M22 report treats this result and the pathway-variability result as measuring distinct phenomena [src: gene_function_ecological_agora]. The input does not say whether that distinction was tested.
- The null stays a null result here. It is not read as a weak positive or as evidence against the other side.

**Side B: pathway variability correlates with openness at species level**

- Pathway variability correlates with openness at species level [src: pathway_capability_dependency].
- The comparison is made at species level, whereas the null on the other side is stated at genus level.
- The direction is a positive association between pathway variability and openness. The input gives no figure for it in this tension.

## Possible Reconciliations

- **Hypothesis: different rank.** The species-level and genus-level analyses may differ because the taxonomic rank differs, so a signal at one rank need not appear at the other.
- **Hypothesis: different quantity.** Pathway variability and M22 gains may measure different things, as the M22 report suggests [src: gene_function_ecological_agora]. Both results could then hold together.
- **Hypothesis: different covariate handling.** The two analyses may treat covariates such as genome count differently, which could produce a signal in one and a null in the other.

## Resolving Work

- Data: the same set of species with both a pathway-variability score and an M22 gain score. Method: compute both correlations with openness on identical taxa. Question: does the disagreement remain when the taxa are the same?
- Data: the pathway-variability data aggregated to genus level. Method: repeat the openness correlation at genus rank. Question: does the species-level correlation survive at the rank where M22 gains are null?
- Data: M22 gains computed at species level. Method: correlate with openness using the same setup as the pathway analysis. Question: is the null specific to genus rank?
- Data: the definitions of the pathway-variability and M22 gain measures. Method: a direct comparison of what each one counts. Question: do they measure distinct phenomena, as the M22 report states?
