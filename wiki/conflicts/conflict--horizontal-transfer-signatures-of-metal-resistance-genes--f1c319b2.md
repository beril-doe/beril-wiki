<!-- tension-hash: f1c319b205146c1d -->
# Does Horizontal Transfer Decouple Metal Resistance from Niche Breadth, or Tie It to Niche Breadth?

Reports in this corpus read horizontal gene transfer (HGT) of metal-resistance genes in two directions. One reads HGT as decoupling resistance content from ecological specialisation, with a null category-level result (β ≈ 0, p = 0.66) [src: comprehensive_metal_ecology]. Another reads HGT-driven metal type expansion as covarying with niche breadth beyond relatedness [src: microbeatlas_metal_ecology]. This matters because the same mechanism is used to explain both a null and a significant association, so HGT alone cannot be treated as evidence for either. The framing concept is [[concepts/horizontal-transfer-signatures-of-metal-resistance-genes]], whose evidence the page itself calls suggestive, not firm.

## Evidence Sides

**Side A: HGT decouples resistance from ecological specialisation**

- HGT-mobile resistance genes are described as decoupled from ecological specialisation, at category level (β ≈ 0, p = 0.66) [src: comprehensive_metal_ecology] and at individual-KO level. [src: comprehensive_metal_ecology]
- The non-significant resistance category (β ≈ 0) is explained by HGT decoupling resistance content from vertical inheritance. [src: comprehensive_metal_ecology]
- A constant per-Mb HGT rate is read as making resistance abundance track current selective pressure, which predicts this null. [src: comprehensive_metal_ecology]

**Side B: HGT-labile diversity covaries with ecological range**

- Metal-type PGLS (phylogenetic generalized least squares) β stays significant after phylogenetic control. It is read as HGT-driven metal type expansion covarying with niche breadth beyond relatedness. [src: microbeatlas_metal_ecology]
- The report asserts that the HGT-labile diversity component is what covaries with ecological range. [src: microbeatlas_metal_ecology]
- The AlphaEarth result suggests that niche breadth enables resistance accumulation. [src: amr_pangenome_atlas]

## Possible Reconciliations

- **Hypothesis: different measures.** Side A concerns resistance gene content in the resistance category. Side B concerns metal type diversity. HGT could leave the first unrelated to niche breadth while the second tracks it. Neither report tests this directly.
- **Hypothesis: different scales of niche breadth.** The null and the positive association may reflect different niche-breadth definitions or data sources. This is untested.
- **Hypothesis: accumulation versus abundance.** Niche breadth might enable accumulation of resistance types without changing resistance abundance. The AlphaEarth suggestion would fit this reading, but it is itself only a suggestion. [src: amr_pangenome_atlas]

## Resolving Work

- Data: the genera shared by the comprehensive_metal_ecology and microbeatlas_metal_ecology analyses. Method: run both metrics (category-level density and metal type diversity) on the same genera with the same phylogenetic control. Question: does the null or the significant association persist on identical taxa?
- Data: per-KO mobility labels and niche breadth. Method: test whether HGT-mobile KOs differ from non-mobile KOs in their association with niche breadth. Question: is the HGT-labile component the one that covaries with range?
- Data: the AlphaEarth niche-breadth measure alongside the 16S atlas measure. Method: refit the same PGLS models with each niche-breadth definition. Question: does the choice of definition flip the result?
- Data: per-Mb HGT rates across lineages. Method: test directly whether the rate is constant. Question: does the constant-rate premise behind the predicted null hold?
