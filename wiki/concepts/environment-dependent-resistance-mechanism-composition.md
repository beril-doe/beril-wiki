---
type: "Concept"
description: "How the mix of AMR mechanisms (metal resistance, target modification, efflux, enzymatic inactivation) differs across environments and what selective pressures it is thought to reflect; stops at gene-level conservation."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/metal_specificity__REPORT.md"]
---
# Environment-dependent resistance mechanism composition

Across 14,723 species, the mix of antimicrobial resistance (AMR) mechanisms differs strongly by environment. [src: discoveries] Enzymatic inactivation is the largest share in host-associated species (44.1%). The evidence comes mainly from one report, [[summaries/amr_environmental_resistome__REPORT]], and the selective-pressure explanations are the report's interpretation, not a tested result. [src: amr_environmental_resistome] See also [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance]].

## Mechanism fractions by environment

All four mechanisms show significant environment-dependent composition (all q ~ 0 after Benjamini-Hochberg false discovery rate, BH-FDR). Effect sizes (η²) rank metal resistance highest, then target modification, efflux and enzymatic inactivation. The assembled resistome has 26,220 enzymatic-inactivation, 22,223 metal-resistance, 11,067 target-modification and 5,224 efflux clusters. [src: amr_environmental_resistome]

Percent of AMR per environment, in the order clinical, human gut, host-associated, soil, aquatic, other, then η²:

| Mechanism | Fractions and η² | Source |
|---|---|---|
| Metal resistance | 19.7%, 6.1%, 12.7%, 44.0%, 45.0%, 24.9%; η² 0.107 | [src: amr_environmental_resistome] |
| Target modification | 27.5%, 43.6%, 22.8%, 10.1%, 6.2%, 25.1%; η² 0.100 | [src: amr_environmental_resistome] |
| Efflux | 6.1%, 7.0%, 3.7%, 2.0%, 1.1%, 2.7%; η² 0.055 | [src: amr_environmental_resistome] |
| Enzymatic inactivation | 28.2%, 24.1%, 44.1%, 34.3%, 41.2%, 33.6%; η² 0.019 | [src: amr_environmental_resistome] |

Metal resistance is 45% of aquatic AMR and 44% of soil AMR, but only 6% in human gut, the largest environment effect. [src: amr_environmental_resistome, discoveries] Target modification is 44% of human gut AMR and 28% of clinical AMR, but 6% of aquatic AMR. [src: amr_environmental_resistome] The digest also reports efflux at 21% of AMR in human gut species versus 1% in aquatic (η²=0.127). [src: discoveries] That figure differs from the table's 7.0% gut efflux and η² of 0.055. The sources do not reconcile the two, so I give both. Enzymatic inactivation, including beta-lactamases, is the most uniform mechanism: present everywhere and dominant nowhere. [src: amr_environmental_resistome]

Kruskal-Wallis (KW) tests per mechanism, for bacterial species:

- Metal resistance: H=1498.4, η²=0.107. [src: amr_environmental_resistome]
- Target modification: H=1394.9, p=1.7×10⁻²⁹⁹, η²=0.100. [src: amr_environmental_resistome]
- Efflux: H=768.0, p=9.8×10⁻¹⁶⁴, η²=0.055. [src: amr_environmental_resistome]
- Enzymatic inactivation: H=266.0, p=2.0×10⁻⁵⁵, η²=0.019. [src: amr_environmental_resistome]

See [[entities/kruskal-wallis-test-with-eta-squared-effect-size]].

## Proposed selective pressures

The report reads the pattern as different ecological niches selecting fundamentally different resistance strategies. Soil and aquatic bacteria devote 44-45% of AMR to metal resistance, which it interprets as natural heavy-metal exposure. Clinical and gut bacteria devote 15-21% to efflux pumps and 19-29% to target modification, which it interprets as antibiotic selection pressure. These ranges differ from the table values above, and the report states both. The report describes these results as consistent with the proposed pressures. [src: amr_environmental_resistome]

A related report suggests that selection may also favour combining mechanisms: 88% of resistance islands are multi-mechanism. [src: amr_strain_variation] See [[concepts/resistance-islands-and-co-occurrence-of-amr-genes]].

## Classification caveats

Mechanism fractions exclude 18.7% of AMR clusters (15,550), which could not be classified from gene name or product annotation. This could bias results if the unclassified genes are unevenly spread across environments. Tetracycline resistance is split: tet(A-E,K,L) counts as efflux and tet(M,O,Q,W) ribosomal protection as target modification. [src: amr_environmental_resistome] See [[concepts/functional-annotation-of-amr-genes-and-mechanism-classification]].

## Related evidence on mechanism

In a global MGnify metagenome-assembled genome (MAG) niche-breadth analysis, exploratory AMR subcategories were all positive. Efflux pumps were significant (β = +0.018, q = 0.016). Enzymatic inactivation (β = +0.006, q = 0.21) and target modification (β = +0.009, q = 0.19) were not significant. The same report suggests that emrB, a multidrug efflux gene, associates with diverse metals through broad efflux selectivity, not primary metal resistance. [src: comprehensive_metal_ecology]

## Tensions

- Mechanism may predict conservation, but not cost. Metal resistance is 44% accessory versus 13% for efflux, yet core and accessory genes show no cost difference. The report suggests conservation reflects acquisition history. [src: amr_fitness_cost] Vogwill & MacLean (2015) found little systematic variation in cost by mechanism, and emphasized environment-dependence. [src: amr_fitness_cost]
- Organism versus mechanism. One report concludes that organism regulatory wiring shapes AMR support networks far more than the type of resistance mechanism. [src: amr_cofitness_networks] That concerns cofitness networks, not environmental composition. See [[concepts/organism-specific-versus-mechanism-specific-wiring-of-amr-support-networks]].
- Metal-specific genes are the least core-enriched of the gene classes, consistent with a modest accessory tendency. [src: metal_specificity]

## Open Directions

- Test whether the 15,550 unclassified clusters are spread evenly across environments, for example by re-running the fractions with a sensitivity bound. This would close the classification-bias gap.
- Control for phylogeny, sampling bias and metadata sparsity in the environment effects, to separate niche selection from taxon composition.
- Measure metal and antibiotic concentrations in matched environments to test the proposed selective pressures directly.
- Reconcile the two efflux figures (table versus digest) by checking how the environment groups were defined.
- Link mechanism composition to gene-level conservation with the pangenome data.
