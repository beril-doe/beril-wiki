---
type: "Concept"
description: "Why metal cofactor-biosynthesis genes track niche breadth like housekeeping genes while resistance, regulatory and non-metal transporter gene sets show null associations; covers true-negative categories, split-magnitude permutations and jackknives."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/t4ss_cazy_environmental_hgt__REPORT.md"]
---
# Constitutive versus inducible gene classes in niche-breadth associations

This page asks why some gene classes track niche breadth (the range of environments a genus occupies) and others do not. In the comprehensive_metal_ecology analysis, metal cofactor-biosynthesis genes show the strongest negative association, equal to the housekeeping baseline. Resistance genes, two-component (regulatory) systems and non-metal ABC transporters show nulls. The contrast is permutation-tested and jackknifed. It comes from one report, and the resistance null cannot exclude small effects. [src: comprehensive_metal_ecology] See also [[concepts/metal-gene-density-and-ecological-niche-breadth]].

## The internal split of the metal-gene set

The report calls the split, not the overall effect size, the distinctive feature of the metal-gene set. Resistance genes have β ≈ 0, while cofactor biosynthesis has β = −0.033. Resistance/detoxification genes (106 KOs, KEGG orthologs) show no association (β ≈ 0, p = 0.66). Cofactor biosynthesis (7 KOs: Fe–S cluster, molybdopterin) shows the strongest signal (β = −0.033, FDR p = 5.2×10⁻⁹). The cofactor effect is the largest metal functional-category effect and equals the housekeeping baseline. Other metal categories are also negative: Transport/Homeostasis (213 KOs) β = −0.022, FDR p = 2.8×10⁻⁵, and Metal-dependent Metabolism (54 KOs) β = −0.021, FDR p = 1.2×10⁻⁴. The report states that this contrast is not a general feature of functionally heterogeneous gene categories. [src: comprehensive_metal_ecology]

Metal-specific sets are all negative, which the report reads as arguing against any single element driving the signal [src: comprehensive_metal_ecology]:

- Tl (45 KOs): β = −0.027, BH-FDR p = 1.1×10⁻⁸. [src: comprehensive_metal_ecology]
- Ni (84 KOs): β = −0.025, BH-FDR p = 1.9×10⁻⁷. [src: comprehensive_metal_ecology]
- Al (34 KOs): β = −0.023, BH-FDR p = 8.8×10⁻⁶. [src: comprehensive_metal_ecology]
- Co (101 KOs): β = −0.022, BH-FDR p = 3.9×10⁻⁶. [src: comprehensive_metal_ecology]
- Cu (71 KOs): β = −0.019, BH-FDR p = 7.7×10⁻⁵. [src: comprehensive_metal_ecology]

## Breadth, not depth, of the repertoire

A separate global PGLS (phylogenetic generalized least squares) analysis in microbeatlas_metal_ecology points the same way. It finds that metal type diversity, not gene count or core fraction, predicts niche breadth. Total AMR gene cluster count and core AMR fraction do not predict niche breadth in the simple or multi-predictor models. The report reads this as breadth of the metal resistance repertoire, rather than depth (many genes for few metals), being associated with ecological versatility. The positive diversity–niche breadth association is β = +0.021 SD per SD (Bonferroni-corrected), which the report calls consistent with a metabolic versatility hypothesis. It also says this fits metal resistance breadth being one of several phylogenetically structured predictors, not the sole driver. [src: microbeatlas_metal_ecology]

A related caveat comes from phb_granule_ecology: its H1b niche breadth association is largely a genome-size artefact, with a 56.3% effect reduction after controlling. [src: phb_granule_ecology] In t4ss_cazy_environmental_hgt, a housekeeping gene null baseline remains pending for the environmental T4SS–CAZy analysis. [src: t4ss_cazy_environmental_hgt]

## True-negative categories

The report treats resistance genes as a precise null, not an intermediate effect. Resistance/detoxification genes fall among five confirmed true-negative categories, described as variable, inducible, horizontally-transferred-mobile gene sets with no constitutive coupling to genome size. The report also lists these resistance genes as near-null within the metal set. All 13 double-signal KOs are resistance, transport or sensing genes, which matches the null for resistance. [src: comprehensive_metal_ecology]

The five categories in the NB18 analysis are non-metal ABC (ATP-binding cassette) transporters, AMR (antimicrobial resistance, beta-lactam), glycan biosynthesis, cell motility and two-component systems. All have |β| < 0.006 and q > 0.45. [src: comprehensive_metal_ecology] Examples from the functional landscape:

- Non-metal ABC transporters: 475 KOs, β = −0.006, q_BH = 0.457, inducible and substrate-specific. [src: comprehensive_metal_ecology]
- Peptidoglycan glycan biosynthesis: 73 KOs, β = +0.001, q_BH = 0.767, near-universal and niche-independent. [src: comprehensive_metal_ecology]
- AMR beta-lactam: 112 KOs, 1,073 genera, β = −0.004, q = 0.505. [src: comprehensive_metal_ecology]
- Cell motility: 153 KOs, 1,063 genera, β = +0.004, q = 0.505. [src: comprehensive_metal_ecology]
- Two-component systems: 521 KOs, 1,073 genera, β = +0.006, q = 0.457. [src: comprehensive_metal_ecology] The functional landscape also calls them a confirmed true negative and an inducible regulatory network (β = +0.006, q_BH = 0.457). [src: comprehensive_metal_ecology]

A standalone PGLS run reproduces these. For AMR, β = −0.00387, SE 0.00546, raw p = 0.478. For cell motility, β = +0.00397, SE 0.00545, raw p = 0.466. All five categories are non-significant (p > 0.36, |β| < 0.006) and match NB18 exactly. [src: comprehensive_metal_ecology]

The report notes that housekeeping controls are streamlining indicators, not true negatives. A valid negative control must have a per-Mb density that does not scale with specialisation. [src: comprehensive_metal_ecology]

The same report finds some non-metal signal at finer resolution, in exploratory analyses:

- **AMR efflux pumps:** β = +0.018, q = 0.016. This is positive, not negative, and significant. [src: comprehensive_metal_ecology]
- **AMR target modification:** β = +0.009, q = 0.19, not significant. [src: comprehensive_metal_ecology]
- **Two-component sensor kinases:** β = +0.008, q = 0.25, not significant. [src: comprehensive_metal_ecology]
- **Two-component phosphotransfer:** β = +0.003, q = 0.68, not significant. [src: comprehensive_metal_ecology]
- **ABC transporters:** the sole significantly negative subcategory is Lipid/LPS export (β = −0.030, q = 3.3×10⁻⁵), which the report reads as constitutive outer-membrane maintenance. Other substrates are near-zero or positive (q > 0.25). [src: comprehensive_metal_ecology]

Other projects give an ecological reading of a similar constitutive/variable split. The amr_environmental_resistome report attributes core efflux genes to constitutive service in host-associated organisms. It attributes accessory metal resistance to variable environmental metal exposure. [src: amr_environmental_resistome] The amr_pangenome_atlas report proposes, as a hypothesis, that niche breadth enables resistance accumulation through horizontal transfer (AlphaEarth rho = 0.466). [src: amr_pangenome_atlas] In metal_specificity, all gene specificity categories are significantly core-enriched above baseline, and metal-specific genes are the least enriched. The report concludes that specialized metal resistance genes are slightly more likely to be accessory than general stress genes, a modest difference. [src: metal_specificity] See [[concepts/accessory-conservation-of-metal-and-antibiotic-resistance-genes]].

## Split-magnitude permutations and jackknives

The split is far larger than chance. In NB25, 1,000 random partitions of the 140-KO metal set into groups of 106 and 7 gave a null median Δβ = −0.006 (SD = 0.007). The observed Δβ = 0.035259 exceeded all of them (p < 0.001, 0/1,000 permutations), about 6 SD above the null. [src: comprehensive_metal_ecology]

Comparison families have smaller splits: ABC transporter (Lipid/LPS versus all others) Δβ = 0.032, AMR Δβ = 0.012, TCS (two-component system) Δβ = 0.006, all below the metal set's 0.035. The report summarises these as Δβ < 0.033. The ABC value is close to the metal value. The report says the metal contrast, Δβ ≈ 0.036 across five subcategories, is not replicated in AMR, TCS or ABC transporters at the same resolution (NB19). From this it concludes that metal-cofactor dependence, not stress-response capacity, is the mechanistic driver most consistent with the patterns. [src: comprehensive_metal_ecology]

The NB26 leave-one-KO-out jackknife on 4 assignable cofactor KOs keeps all models significant. β ranges from −0.016 to −0.029, all p < 0.001, with no sign changes, so no single KO drives the association. [src: comprehensive_metal_ecology] Individual runs, each excluding one KO:

- K01772 excluded: β = −0.016, p = 0.000222. [src: comprehensive_metal_ecology]
- K02225 excluded: β = −0.027, p = 1.4×10⁻⁹. [src: comprehensive_metal_ecology]
- K22225 excluded: β = −0.028, p = 8.2×10⁻⁹. [src: comprehensive_metal_ecology]
- K03635 excluded: β = −0.029, p = 1.3×10⁻¹⁰. [src: comprehensive_metal_ecology]

Three of the seven cofactor KOs were absent from the MGnify MAG (metagenome-assembled genome) dataset, so the jackknife used only four. A cofactor/vitamin overlap audit identified 12 KOs in the primary 140. [src: comprehensive_metal_ecology]

## Caveats

Resistance-null confidence intervals do not exclude small effects. The report reads the null as the absence of a substantial phylogenetically conserved association. [src: comprehensive_metal_ecology]

## Open Directions

- Test whether the cofactor signal holds when the three KOs absent from the MGnify data are measured in a dataset that detects them. This would close the gap left by the four-KO jackknife.
- Run the NB25-style permutation on the efflux-pump subcategory, which is positive and significant, to see whether it is a real exception to the inducible-null pattern.
- Estimate resistance-null confidence intervals with a power analysis, to bound the small effects the current null cannot exclude.
- Compare the ABC Lipid/LPS split (Δβ = 0.032) with the metal split directly, using the same permutation scheme, since the two values are close.
- Add a housekeeping-gene null baseline to the environmental T4SS–CAZy analysis, and test whether genome-size control shrinks the metal-diversity effect as it did the PHB H1b association.
