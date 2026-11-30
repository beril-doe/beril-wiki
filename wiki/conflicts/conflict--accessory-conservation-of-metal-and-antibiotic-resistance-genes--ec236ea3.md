<!-- tension-hash: ec236ea3c8241820 -->
# Accessory or Core: Do Metal and Antibiotic Resistance Genes Sit Outside the Conserved Genome?

This page records a disagreement about whether genes tied to heavy-metal and antibiotic stress are less conserved across genomes, as acquisition on mobile elements would predict. The *Desulfovibrio vulgaris* Hildenborough (DvH) report read low core fractions as an accessory, mobile-element signature. The Pan-Bacterial Metal Fitness Atlas found the opposite direction when it looked at all metal-important genes. The answer matters because it decides whether metal tolerance can be treated as an acquired, horizontally transferred trait or mostly as a feature of conserved cellular machinery. The wider topic is covered in [[concepts/accessory-conservation-of-metal-and-antibiotic-resistance-genes]].

## Evidence Sides

**Side A: low core fractions indicate accessory, mobile-element traits (DvH)**

- The DvH report reads low core fractions for heavy-metal and antibiotic genes as accessory, mobile-element traits. [src: field_vs_lab_fitness]
- That trend was not significant. [src: field_vs_lab_fitness] This is a null result, so the accessory reading is an interpretation of a trend that did not reach significance, not an established finding.
- The data come from a single organism, DvH.

**Side B: metal-important genes are more core, not less (atlas)**

- The atlas found the opposite direction for all metal-important genes. [src: metal_fitness_atlas]
- Its denominator is every gene with metal-related fitness importance, not only the heavy-metal and antibiotic genes the DvH report discussed. This is a broader gene definition than the DvH comparison uses.

**Context from the concept page**

The concept page notes that the results come from different projects, organisms and gene definitions, so the answer depends on how "resistance gene" is defined. [src: metal_fitness_atlas] The two sides may therefore not be measuring the same set of genes.

## Possible Reconciliations

- **Hypothesis 1: gene definition drives the sign.** Genes with any metal fitness defect may mostly reflect conserved cellular processes, while narrowly defined resistance genes lean accessory. Both directions would then be correct for different gene sets. It is untested here.
- **Hypothesis 2: organism scope.** The DvH pattern may be particular to one organism, while the atlas direction reflects pooling across many organisms. A per-organism comparison would show whether DvH is an outlier.
- **Hypothesis 3: the DvH trend is noise.** Because the DvH trend was not significant, the accessory reading may simply lack support, leaving the atlas direction unopposed for the broad gene set. This does not by itself say anything about narrower, annotation-defined resistance genes.

## Resolving Work

- **Data:** DvH fitness data with the atlas's metal-important gene definition. **Method:** recompute the core fraction against the same baseline the atlas uses. **Question:** does the DvH direction stay non-significant, or move toward the atlas direction?
- **Data:** atlas genes split into metal-specific genes and genes with any metal fitness defect. **Method:** compare core fractions between these definitions within each organism. **Question:** does narrowing the definition move genes toward accessory?
- **Data:** annotated resistance genes alongside fitness-defined metal and antibiotic genes. **Method:** test overlap between the annotation-based and fitness-based sets. **Question:** do the sets identify the same genes, or different ones?
- **Data:** per-organism atlas results plus DvH. **Method:** a leave-one-organism-out comparison of core enrichment. **Question:** is any single organism, DvH included, responsible for the disagreement in direction?
- **Data:** mobile-element annotations on metal-important genes. **Method:** test whether mobile-element location predicts low core fraction. **Question:** does gene-level evidence support the mobile-element explanation?
