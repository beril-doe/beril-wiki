<!-- tension-hash: 3246872a84e5f94f -->
# Conserved Amino Acid Pathways Versus Weak Community-Scale Black Queen Support

The disagreement concerns amino acid biosynthesis and the Black Queen Hypothesis (BQH), discussed in [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]]. Amino acid pathways look strongly conserved and apparently essential across several projects. Community-scale support for BQH dynamics is only weak, and it rests on a narrow statistical base. It matters because conservation and essentiality could be read as arguing against BQH-style dependence on shared metabolites. The community data are consistent with BQH, but only weakly.

## Evidence Sides

**Side A: strong conservation and apparent essentiality**

- Amino acid pathways show strong conservation and apparent essentiality. [src: cf_formulation_design, essential_metabolome, metabolic_capability_dependency, pseudomonas_carbon_ecology]
- The TENSION text gives no figures for this side. Its direction is conservation and essentiality, and it states no denominator or threshold.

**Side B: weak community-scale BQH support**

- Community-scale support for BQH dynamics is weak. [src: nmdc_community_metabolic_ecology]
- The support rests on negative correlations between community completeness and metabolite intensity. [src: nmdc_community_metabolic_ecology]
- These correlations are significant after FDR correction only for leucine and arginine. FDR is false discovery rate correction. The other pathways are therefore not significant at that threshold. [src: nmdc_community_metabolic_ecology]
- The concept context describes the support as weak but consistent in environmental soil microbiomes, from NMDC soil samples. Freshwater is untested. [src: nmdc_community_metabolic_ecology]

## Possible Reconciliations

- **Hypothesis 1: different questions.** Conservation and essentiality describe genomes and fitness. The BQH test describes community completeness against ambient metabolite intensity. Both could hold if conserved pathways are still partly offset by shared metabolites in some settings.
- **Hypothesis 2: limited power.** The weak community signal could reflect limited testable pathways or samples, so the two sides may not truly conflict. This is untested.
- **Hypothesis 3: habitat dependence.** Support may differ between soil and other habitats. Freshwater is untested. [src: nmdc_community_metabolic_ecology]

## Resolving Work

- Data: the NMDC soil samples already used. Method: per-pathway correlation of community completeness with metabolite intensity, with FDR correction. Question: do more pathways than leucine and arginine pass once power is assessed? [src: nmdc_community_metabolic_ecology]
- Data: freshwater community samples with metabolite measurements. Method: the same completeness-versus-intensity test. Question: does the weak soil signal appear in the untested habitat?
- Data: the conserved, apparently essential amino acid pathways from the four projects on Side A. Method: link per-pathway essentiality to dependence on accessory genes. Question: do the pathways that look essential also depend on accessory genes?
- Data: pathways with and without FDR-significant community correlations. Method: compare their conservation and essentiality classes. Question: does BQH-like signal track lower essentiality?
