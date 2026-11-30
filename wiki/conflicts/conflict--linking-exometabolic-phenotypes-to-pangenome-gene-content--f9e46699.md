<!-- tension-hash: f9e46699f2266e86 -->
# Does Pangenome Openness Bear on Gene Content Drivers and Exometabolic Phenotypes?

A null result on pangenome openness sits beside a proposed link between de novo production and openness. The pangenome_openness report found that the open/closed distinction describes gene content variability but does not predict its ecological versus phylogenetic drivers. The proposed link between de novo production and openness comes from the Web of Microbes work. The two address different questions, so it is unclear how far the null result reaches. This matters because exometabolite-derived phenotypes could be cross-referenced to pangenome gene content, as described in [[concepts/linking-exometabolic-phenotypes-to-pangenome-gene-content]].

## Evidence Sides

**Side A: openness does not predict drivers (null result)**

- The pangenome_openness report found a null result. It suggests the open/closed distinction describes gene content variability but does not predict its ecological versus phylogenetic drivers. [src: pangenome_openness]
- Another report cites that project as finding no correlation between openness and environment or phylogeny effect sizes. [src: pathway_capability_dependency]
- This is a null result. It is not evidence of a relationship in the opposite direction.

**Side B: a proposed link between de novo production and openness**

- The proposed link between de novo production and openness is a different question from the one the null result addresses. [src: webofmicrobes_explorer]
- The Web of Microbes (WoM) project proposed the association test but did not report one. [src: webofmicrobes_explorer]
- Pangenome context is available at genus level for every WoM organism genus. Species-level matching requires a strain-to-genome mapping that the WoM project did not attempt. [src: webofmicrobes_explorer]
- This side is a proposal, not a measured result.

## Possible Reconciliations

- **Hypothesis: different questions.** The null concerns openness against environment and phylogeny effect sizes. The proposal concerns de novo production against openness. Because the questions differ, the null does not rule the link out. [src: webofmicrobes_explorer]
- **Hypothesis: the link is untested rather than refuted.** WoM did not report the association test, so neither support nor refutation exists yet. [src: webofmicrobes_explorer]
- **Hypothesis: genus-level context is too coarse.** Species-level matching needs a strain-to-genome mapping that was not attempted, so a test at genus level may not match the species-level question. [src: webofmicrobes_explorer]

## Resolving Work

- Data: WoM organism genera with genus-level pangenome context. Method: association test of the fraction of metabolites produced de novo against pangenome openness. Question: is there any association, and in which direction?
- Data: a strain-to-genome mapping for WoM organisms. Method: species-level matching to pangenome records. Question: does the genus-level result hold at species level?
- Data: the effect-size tables from pangenome_openness. Method: re-test the openness correlation using the same organisms as the WoM set. Question: does the null hold within the WoM organisms?
- Data: de novo production calls and environment or phylogeny effect sizes. Method: compare the two sets of correlations side by side. Question: does de novo production track the drivers of gene content even though openness does not?
