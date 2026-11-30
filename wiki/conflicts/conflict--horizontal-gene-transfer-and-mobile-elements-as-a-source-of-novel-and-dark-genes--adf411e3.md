<!-- tension-hash: adf411e3af73b5ac -->
# Does Accessory Status Imply Transfer? Intrinsic Integration and Clonal Inheritance Versus Horizontal Acquisition of AMR Genes

The concept page [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]] relies on proxy evidence: composite COG (clusters of orthologous groups) categories, GC deviation, mobile-element proximity and dark islands. That evidence does not prove transfer. Two AMR reports add a further limit. One suggests environmental organisms carry integrated intrinsic AMR genes; the other suggests lineage-wise clonal inheritance. Both limit the claim that accessory status implies transfer. This matters because treating accessory genes as horizontally acquired could overstate how much novel and dark gene content comes from mobile elements.

## Evidence Sides

**Side 1: Intrinsic, well-integrated AMR genes in environmental organisms**

- Environmental organisms in the Fitness Browser appear to carry well-integrated intrinsic AMR genes rather than recently acquired mobile elements. [src: amr_pangenome_atlas]
- Implication: accessory status in these organisms does not by itself indicate recent mobile-element acquisition.

**Side 2: Clonal inheritance within lineages**

- The AMR strain-variation report suggests putatively acquired AMR genes are more often inherited clonally within lineages than acquired randomly by HGT. [src: amr_strain_variation]
- Implication: variable presence across strains does not by itself indicate transfer; lineage structure may explain it.

The TENSION text gives no figures for either side. Both statements are suggestive ("appear", "suggests"), not established findings, and neither is a null result about HGT itself.

## Possible Reconciliations

- **Hypothesis: different gene classes.** Intrinsic genes and putatively acquired genes may be separate sets, so the two reports describe different parts of the AMR repertoire and do not conflict directly.
- **Hypothesis: transfer followed by clonal spread.** A gene may have been acquired once by HGT and then inherited clonally, so lineage-wise inheritance would not rule out an ancient transfer.
- **Hypothesis: sampling context.** The Fitness Browser environmental organisms and the strain-variation collection may differ in ecology, so each result may hold only in its own context.

None of these is supported by the TENSION text. Each remains untested.

## Resolving Work

- **Data:** AMR genes from both projects, labelled intrinsic or putatively acquired. **Method:** cross-tabulate the labels against accessory status. **Question:** do accessory genes fall mainly in the putatively acquired class?
- **Data:** strain phylogenies for the species in the strain-variation report. **Method:** test gene presence against lineage structure, for example by comparing gene gain events with the tree. **Question:** is presence better explained by clonal descent than by independent acquisition?
- **Data:** flanking regions of AMR genes in Fitness Browser organisms. **Method:** check mobile-element proximity and GC deviation. **Question:** do the integrated intrinsic genes lack the proxy signals of transfer?
- **Data:** the same gene sets scored with several proxies (COG categories, GC deviation, mobile-element proximity, dark islands). **Method:** compare the proxies' agreement. **Question:** do the proxies agree on which genes were transferred?
