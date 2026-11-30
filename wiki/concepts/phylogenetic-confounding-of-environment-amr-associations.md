---
type: "Concept"
description: "Whether environment–AMR associations survive control for taxonomy at phylum and family level, and what limits that control."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md"]
---
# Phylogenetic confounding of environment-AMR associations

This page covers whether environment–AMR (antimicrobial resistance) associations survive control for taxonomy at phylum and family level, and what limits that control. In the main source report they survive both controls. The control is partial: most families cannot be tested, effect sizes are modest, and environment and phylogeny stay entangled. [src: amr_environmental_resistome] See also [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance]] and [[summaries/amr_environmental_resistome__REPORT]].

## Literature Context

Several candidate papers bear on whether resistomes track phylogeny or environment. A soil study using functional metagenomic selections for resistance to 18 antibiotics from 18 agricultural and grassland soils found that distinct soil types harbour distinct resistomes. Resistome composition also correlated with microbial phylogenetic and taxonomic structure, both across and within soil types, and the authors concluded that community composition is the primary determinant of soil ARG content [PMID 24847883](https://pubmed.ncbi.nlm.nih.gov/24847883/). An analysis of over 6000 sequenced genomes found significant enrichment of resistance functions by both ecology and phylogeny, and concluded that resistance functions are largely constrained by ecology [PMID 25003965](https://pubmed.ncbi.nlm.nih.gov/25003965/). Other habitats point the same way on phylogeny. In composting, microbial phylogeny was the key determinant of the transcriptional response of the resistome [PMID 28814344](https://pubmed.ncbi.nlm.nih.gov/28814344/). In the phyllosphere along an elevational gradient, bacterial community composition, rather than plant traits or abiotic factors, significantly affected ARG abundance [PMID 39572861](https://pubmed.ncbi.nlm.nih.gov/39572861/). Antarctic MAGs showed resistome composition that was site-specific and associated with geochemical variables such as cobalt and iron [PMID 42599548](https://pubmed.ncbi.nlm.nih.gov/42599548/). Wastewater work reports that shifts in bacterial community composition correlated with ARGs across 18 plants, and that bacterial phylogeny can shape the activated-sludge resistome [PMID 31133267](https://pubmed.ncbi.nlm.nih.gov/31133267/).

Some papers report decoupling. In Namib Desert soils, horizontally acquired ARGs co-occurring with mobile genetic elements were thought to decouple community composition from ARG profiles [PMID 37968548](https://pubmed.ncbi.nlm.nih.gov/37968548/). In migratory birds, Procrustes analysis showed that microbial community structure was not correlated with the resistome [PMID 32122398](https://pubmed.ncbi.nlm.nih.gov/32122398/). Host taxonomy can also matter for single genes. Burkholderiales, and Comamonadaceae in particular, were predicted as the original environmental hosts of dfrB [PMID 39658215](https://pubmed.ncbi.nlm.nih.gov/39658215/). Arsenic-related genes were common in 922 soil genomes and 38 metagenomes but not universal, and their types and proportions differed across soils [PMID 31146755](https://pubmed.ncbi.nlm.nih.gov/31146755/).

The amr_environmental_resistome corpus is consistent with the view that ecology and phylogeny both structure resistomes [PMID 25003965](https://pubmed.ncbi.nlm.nih.gov/25003965/). Its significant within-phylum effects in 5 of 6 major phyla, and within-family effects in 20 of 141 testable families (14%), agree with the soil finding that resistome differences persist within types and taxa [PMID 24847883](https://pubmed.ncbi.nlm.nih.gov/24847883/). Its explicit family-level test extends these mostly community-level studies. Its caveats stay in place. Most families cannot be tested, effect sizes are modest (η² = 0.02–0.13), and phylogeny likely explains more variance than environment. This is compatible with papers that emphasise phylogeny. It is in some tension with the bird and Namib reports of decoupling, though those studies are single-habitat and use different methods. The metal-ecology genus-level result, which finds that breadth of metal resistance relates to niche breadth beyond phylogenetic expectation, has no direct counterpart among these candidates. The arsenic survey concerns gene distribution rather than niche breadth [PMID 31146755](https://pubmed.ncbi.nlm.nih.gov/31146755/). That part of the corpus is therefore novel relative to this evidence.

## Phylum-level control

Five of six major phyla show significant within-phylum environment effects on AMR: Pseudomonadota, Bacillota_A, Actinomycetota, Bacteroidota and Bacillota. Chloroflexota is the only one that is not significant. Bacteroidota has the largest within-phylum effect (η² = 0.130). [src: amr_environmental_resistome]

## Family-level control

Within-family environment effects are significant in 20 of 141 testable families (14%) after FDR (false discovery rate) correction. The top families are Enterobacteriaceae (q = 3×10⁻²¹), Bacteroidaceae (q = 1.3×10⁻¹⁷), Lachnospiraceae (q = 2.5×10⁻¹²) and Pseudomonadaceae (q = 3.9×10⁻¹²). [src: amr_environmental_resistome]

The report concludes that the pattern is not a phylogenetic artifact. Species in different environments carry different AMR profiles even within one family. [src: amr_environmental_resistome] The cross-project digest repeats that all findings survive family-level control. [src: discoveries] A separate report on AMR in many species says variable repertoires, resistance islands and phylogenetic signal are general features of bacterial AMR, not limited to clinical species. [src: amr_strain_variation]

## Limits of the control

- The report calls the 14% of families with significant within-family effects its most convincing evidence. Most families do not span enough environments to be tested. [src: amr_environmental_resistome]
- Environment and phylogeny stay deeply entangled. Some families, such as many Enterobacteriaceae, are almost entirely clinical. [src: amr_environmental_resistome]
- All tests are highly significant (p ~ 0), but effect sizes are modest (η² = 0.02–0.13). Environment explains 2-13% of variance in AMR composition, and phylogeny likely explains much more. [src: amr_environmental_resistome]
- A different report finds AMR is the closest current consumer-null control, but its parent-phylum anchor masks intra-phylum HGT (horizontal gene transfer). That report found strongly negative consumer z (−4.4 to −4.8) at genus, family and order ranks. [src: gene_function_ecological_agora]

## Parallel cases in other reports

These cases show how far taxonomic control reaches for other gene sets.

- **Plant association.** The odds ratio (OR) for COG3569 fell from 8.92 to 6.01 after phylum-level control. [src: plant_microbiome_ecotypes] The report reads this as partial confounding with a substantial ecological signal remaining. [src: plant_microbiome_ecotypes] Family-level regression found too little within-family variation for all 10 orthologous groups tested, so plant association is clustered by family. [src: plant_microbiome_ecotypes] Only the 50 groups surviving control are candidate plant-interaction genes. [src: plant_microbiome_ecotypes]
- **Lanthanide xoxF.** Within Acidobacteriota, soil-sediment enrichment survives (within-phylum OR=2.16, p_BH=2.2 × 10⁻⁵). This suggests part of the soil signal is not pure confounding. [src: lanthanide_methylotrophy_atlas] The report's per-phylum binomial framework does not formally control phylogenetic non-independence. [src: lanthanide_methylotrophy_atlas]
- **Metal resistance.** Genus-level metal resistance breadth is associated with ecological range beyond what phylogeny predicts. [src: microbeatlas_metal_ecology] The raw correlation is modest (r ≈ 0.21), which the report attributes to baseline phylogenetic structure. [src: microbeatlas_metal_ecology]
- **Phage defense.** The report uses no phylogenetically corrected regression. Its controls handle phylum categorically but not finer structure. [src: phage_defense_arsenal]
- **Prophage and AMR.** The report argues that the association's consistency across phyla speaks against confounding. [src: prophage_amr_comobilization]
- **Ecotypes.** In Salmonella and Phenylobacterium, environment–cluster links may be confounded by phylogeny without explicit correction. [src: metabolic_capability_dependency]
- **Subsurface genomics.** One report warns that phylum control changes which signals survive. [src: clay_confined_subsurface]

## Open Directions

- Fit a phylogenetically corrected model of AMR composition on environment, using a tree rather than categorical taxonomy. This would test whether the family-level result holds with finer structure.
- Partition AMR variance between phylogeny and environment. This would test the report's statement that phylogeny likely explains much more.
- Find families that span several environments but are not mostly clinical, and test them. Most families were untestable for lack of environment spread.
- Repeat the within-family test using a within-phylum HGT-aware null. This would address the masking by the parent-phylum anchor.
