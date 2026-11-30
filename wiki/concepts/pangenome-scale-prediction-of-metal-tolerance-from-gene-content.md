---
type: "Concept"
description: "Whether gene-repertoire signatures from metal fitness data predict metal tolerance across species, including bioleaching taxa and normalization issues."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md"]
---
# Pangenome-scale prediction of metal tolerance from gene content

Gene-content scores from metal fitness data carry a signal of metal tolerance across species. The signal is clearest for isolation environment. [src: bacdive_metal_validation] Bioleaching genera as a group are not significantly enriched after normalization, although individual specialist genera rank high. [src: metal_fitness_atlas] Direct prediction of fitness or growth from gene presence fails. [src: metal_fitness_atlas, genotype_to_phenotype_enigma] Most results are genome-based predictions, not measured tolerance. [src: bacdive_phenotype_metal_tolerance] See [[entities/metal-fitness-atlas]] for the atlas itself.

## Environmental signal in predicted tolerance

Bacteria isolated from metal-contaminated environments carry more metal tolerance gene content than bacteria from uncontaminated environments. The report reads the dose-response order (heavy metal > waste > contamination > industrial) as support: environments with higher expected metal concentrations yield isolates with higher predicted tolerance. [src: bacdive_metal_validation] The cross-resistance report says the prior bacdive_metal_validation project showed that this kind of prediction needs pangenome-scale analysis (42K strains, Cohen's d = +1.0) to reach statistical power. [src: metal_cross_resistance]

Metal tolerance genes are 88% core, which seems to conflict with an environmental signal. The report resolves this: core enrichment is a within-species pattern, while between-species variation in total gene counts creates the environmental signal. [src: bacdive_metal_validation] See [[concepts/isolation-environment-validation-of-genome-predicted-metal-tolerance]].

## Normalization and genome size

Without genome-size normalization, the environmental signal could partly reflect genome size rather than metal gene content. Normalizing metal clusters by annotated clusters reduces this effect but does not remove it, because metal-tolerance functions correlate with total metabolic complexity. [src: bacdive_metal_validation] In the atlas, unnormalized scores are dominated by species with large open pangenomes (K. pneumoniae, P. aeruginosa), which reflects genome size rather than metal biology. [src: metal_fitness_atlas]

## Bioleaching taxa and the atlas

The atlas scores 27,702 species. It used a signature of 1,286 KEGG KO (KEGG ortholog) terms derived from conserved metal gene families. [src: metal_fitness_atlas] After normalization (metal clusters / total KEGG-annotated clusters), the specialist bioleaching genera rank as follows:

| Genus | Percentile |
|---|---|
| Leptospirillum | 91st [src: metal_fitness_atlas] |
| Acidithiobacillus | 77th [src: metal_fitness_atlas] |
| Marinobacter | 75th [src: metal_fitness_atlas] |
| Sulfobacillus | 71st [src: metal_fitness_atlas] |

The report names Leptospirillum the highest-scoring bioleaching genus after normalization. Geobacter sulfurreducens, a model metal-reducing bacterium, sits at the 53rd percentile. [src: metal_fitness_atlas]

This limits any specialist story. Bioleaching genera as a group are not significantly enriched over background after normalization (Mann-Whitney p=0.17). That points to broadly distributed metal-tolerance genes, not specialist concentration. [src: metal_fitness_atlas]

## Where prediction fails

The atlas repertoire prediction failed validation. Simple gene presence/absence does not predict metal tolerance, and the report says a regulatory or expression-based model is needed. The report says this echoes Rosconi et al. (2022): gene essentiality is context-dependent and cannot be predicted from presence alone. [src: metal_fitness_atlas] Binary growth on metals, antibiotics or nitrogen is not predictable from KO content alone. In the full ENIGMA/CSP (carbon source phenotypes) model, metals reach AUC (area under curve) 0.605 across 232 pairs, but this is trivial because of a 98% growth rate. [src: genotype_to_phenotype_enigma] The atlas also cannot validate predictions for organisms without RB-TnSeq (random barcode transposon sequencing) libraries. [src: metal_fitness_atlas] See [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content]].

## Related associations

Across 1,574 bacterial genera, Tier 1+2 metal-gene KO density per Mb (140 KOs) negatively predicts standardised Levins' niche breadth (β = −0.021, FDR (false discovery rate) p = 6.4×10⁻⁸, PGLS (phylogenetic generalized least squares) Pagel's λ = 0.757). It survives correction for genome size, GC content, isolation source and dominant biome. [src: comprehensive_metal_ecology]

In BacDive, the Gram-negative hypothesis H1a is supported univariately (d = -0.61) but phylogenetically confounded. The advantage is real but predictively indistinguishable from being a Proteobacterium. The atlas gene count (n_metal_clusters) explains more variance than all phenotype features combined, and substantially more than taxonomy alone. However, atlas scores are genome-based predictions, so these associations are phenotype-to-genome, not phenotype-to-phenotype. [src: bacdive_phenotype_metal_tolerance]

## Proposed next tests in the reports

The cross-resistance report proposes pangenome-scale H3 validation: predict multi-metal tolerance across 27K species from cross-resistance gene signatures using the atlas KEGG/PFAM mapping, then validate against BacDive polymetallic isolation environments. It says a proper H3 test needs exactly that mapping applied across 27K species. [src: metal_cross_resistance] The atlas report proposes replacing count-based scores with per-species hypergeometric enrichment tests that control for total functional annotation content. It also notes that Pseudomonas putida has the 5th-highest repertoire score among Fitness Browser organisms (0.707), so a full metal panel would validate or refute the prediction. [src: metal_fitness_atlas]

## Tensions

- Gene content separates isolation environments [src: bacdive_metal_validation], yet bioleaching genera as a group are not enriched after normalization. [src: metal_fitness_atlas]
- Gene count explains more tolerance variance than phenotype or taxonomy [src: bacdive_phenotype_metal_tolerance], yet repertoire prediction failed validation against metal fitness. [src: metal_fitness_atlas] The first rests on genome-based scores. [src: bacdive_phenotype_metal_tolerance]

## Open Directions

- Run the H3 test across 27K species and check it against BacDive polymetallic isolation environments, closing the gap that the 27K-species cross-resistance prediction is untested.
- Apply per-species hypergeometric enrichment and check whether the environmental dose-response survives, closing the residual genome-size confound.
- Measure P. putida on a full metal panel to test the atlas's top-ranked Fitness Browser prediction.
- Build a regulatory or expression-based model and compare it with presence/absence on the same validation set.
