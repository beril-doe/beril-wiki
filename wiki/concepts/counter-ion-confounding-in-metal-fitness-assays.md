---
type: "Concept"
description: "Whether the anion delivered with a metal salt (e.g. chloride) drives measured metal fitness effects, tested by dose-response, chloride-free salts and within-metal salt comparisons; stops at metal-NaCl gene overlap interpretation."
sources: ["summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md"]
---
# Counter-ion confounding in metal fitness assays

Counter-ion confounding asks whether the anion delivered with a metal salt (for example chloride) drives measured metal fitness effects. In the counter_ion_effects report, metal–NaCl (sodium chloride) gene overlap did not scale with the chloride delivered by the metal salt, and zinc sulfate, a chloride-free salt, showed higher overlap than several chloride metals. The evidence is correlational, drawn from 86 organism × metal pairs. Not every chloride-free salt ranks high: uranium acetate has 37.2% overlap, below several chloride metals. The only within-metal salt comparison is confounded. The report's wording of "definitive" rejection is stronger than its verdict of "partially supported" for H0, the hypothesis that counter ions are negligible. [src: counter_ion_effects]

## Dose-response test

Overlap is uncorrelated with effective chloride concentration across 86 organism × metal pairs. The report asked whether overlap scales with chloride delivered by the metal salt and answered no. It rejected H1b (dose-dependent Cl⁻) because ZnSO₄ with 0 Cl⁻ exceeds most chloride metals. Chloride metals as a group (mean 41.6%) barely differ from non-chloride metals (37.8%). [src: counter_ion_effects]

## Chloride-free salts

Zinc sulfate, with 0 mM Cl⁻, showed 44.6% NaCl overlap. That exceeds cobalt (41.3%, up to 500 mM Cl⁻), copper (41.0%) and nickel (39.3%). Zinc ranked 4th, above 10 of 14 metals. Uranium as acetate, with zero chloride, ranked 8th. Its 37.2% overlap is below cobalt, copper and nickel chloride, so chloride-free salts as a class do not uniformly exceed chloride salts. [src: counter_ion_effects] Zinc sulfate also had the highest NaCl profile correlation, r=0.715 in DvH. [src: counter_ion_effects, discoveries] See [[entities/zinc-sulfate]] and [[entities/desulfovibrio-vulgaris-hildenborough]].

Per-metal mean NaCl overlap, with the anion, number of organisms and mean maximum Cl⁻ (mM):

| Metal | Anion | Overlap | Organisms | Max Cl⁻ (mM) |
|---|---|---|---|---|
| Manganese | chloride | 57.6% | 1 | 200 [src: counter_ion_effects] |
| Cadmium | chloride | 50.5% | 1 | not reported [src: counter_ion_effects] |
| Aluminum | chloride | 46.1% | 12 | 8 [src: counter_ion_effects] |
| Zinc | sulfate | 44.6% | 12 | 0 [src: counter_ion_effects] |
| Cobalt | chloride | 41.3% | 18 | 28 [src: counter_ion_effects] |
| Copper | chloride | 41.0% | 16 | 2 [src: counter_ion_effects] |
| Nickel | chloride | 39.3% | 17 | 2 [src: counter_ion_effects] |
| Uranium | acetate | 37.2% | 2 | 0 [src: counter_ion_effects] |
| Iron | media comp. | 33.3% | 1 | 0 [src: counter_ion_effects] |
| Chromium | media comp. | 29.2% | 2 | 0 [src: counter_ion_effects] |
| Selenium | media comp. | 26.8% | 1 | 0 [src: counter_ion_effects] |
| Mercury | chloride | 23.4% | 1 | 20 [src: counter_ion_effects] |
| Tungsten | media comp. | 10.8% | 1 | 0 [src: counter_ion_effects] |
| Molybdenum | media comp. | 9.2% | 1 | 0 [src: counter_ion_effects] |

Cobalt chloride delivers up to 500 mM Cl⁻ yet overlaps less than zinc sulfate. [src: counter_ion_effects]

## Within-metal comparison in psRCH2

psRCH2 is the only organism tested with copper as both CuCl₂ (anaerobic, 3 replicates) and CuSO₄ (aerobic, 3 replicates). The cross-salt correlation was r=0.439, below the within-replicate correlations (CuCl₂ r=0.720; CuSO₄ r=0.859). This comparison is severely confounded by aerobic versus anaerobic growth, since hundreds of genes differ between these conditions independent of copper. Chloride-free CuSO₄ correlated more with NaCl (r=0.450) than CuCl₂ did (r=0.212). The report reads this as arguing against chloride confounding and as suggesting shared aerobic stress mechanisms. [src: counter_ion_effects] The confound limits how far this result can be pushed. See [[entities/pseudomonas-stutzeri-rch2]].

## Interpretation

The report attributes the overlap to shared stress biology: cell-envelope damage, ion-homeostasis disruption and general stress response. [src: counter_ion_effects] The discoveries digest gives 39.8% of metal-important genes also NaCl-important across 19 organisms and 14 metals, with the same attribution. [src: discoveries] The report calls this a definitive rejection using zinc sulfate as a natural control. It scores H0 only as partially supported: counter ions are negligible, but shared stress biology is real, though it does not undermine the atlas conclusions. [src: counter_ion_effects] The metal_cross_resistance report cites this result as showing that DvH's metal–NaCl correlation hierarchy follows toxicity mechanism, not counter ion identity. [src: metal_cross_resistance] Related pages: [[concepts/shared-metal-and-osmotic-stress-fitness-determinants]] and [[concepts/metal-tolerance-determinants-and-shared-stress-confounding]].

The report cites Danilova et al. (2020) for 2.5-fold CuSO₄–CuCl₂ toxicity differences at 0.5 M, where osmotic effects dominate. It infers that counter-ion effects would be proportionally smaller at typical RB-TnSeq (random barcode transposon sequencing) concentrations of 0.05–2 mM. [src: counter_ion_effects] That is an inference, not a measurement.

## Cross-report check

The metal_specificity report cites a 39.8% overlap from counter_ion_effects. Its own analysis found 14.7% of metal-important genes sick under osmotic stress, a 2.7x discrepancy. It attributes the gap to a stricter threshold (fit < -1 AND |t| > 4, versus fit < -1 only) and partially different organism sets. It reads the directional agreement as supporting both analyses. It also says that matching the counter_ion_effects methodology exactly would strengthen the validation. [src: metal_specificity] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

## Caveats

- NaCl is not a pure chloride control. It also delivers sodium toxicity and osmotic stress. [src: counter_ion_effects]
- H1d, which asked whether chloride and oxyanion functional profiles differ, was dropped and not tested. [src: counter_ion_effects]
- The Pan-Bacterial Metal Fitness Atlas lacks dose-response normalization. Concentrations vary across organisms (for example nickel 0.01-2.0 mM), and effects depend on concentration relative to each organism's tolerance. [src: metal_fitness_atlas]

## Proposed follow-ups in the reports

The report proposes comparing metal–choline chloride overlap with metal–NaCl overlap, since several Fitness Browser organisms have choline chloride experiments. It proposes RB-TnSeq with matched metal chloride and sulfate concentrations in one organism under identical growth conditions, to remove the psRCH2 aerobic/anaerobic confound. Its proposed salt pairs are CuCl₂ 0.5 mM versus CuSO₄ 0.5 mM in MR-1 or DvH, ZnCl₂ 0.2 mM versus ZnSO₄ 0.2 mM in MR-1, and CoCl₂ 0.1 mM versus CoSO₄ 0.1 mM in DvH. It also proposes NaCl dose-response at 0.1, 1, 10, 100 and 500 mM in DvH for dose-matching. [src: counter_ion_effects] The metal_specificity report proposes replicating the threshold fit < -1 without |t| > 4. [src: metal_specificity]

## Open Directions

- Compare metal–choline chloride overlap with metal–NaCl overlap in Fitness Browser organisms with choline chloride experiments. This would separate chloride from osmotic confounding.
- Run RB-TnSeq with matched metal chloride and sulfate concentrations in one organism under identical growth conditions. This removes the aerobic/anaerobic confound.
- Test the copper, zinc and cobalt chloride/sulfate pairs in MR-1 or DvH. These give direct within-metal tests of the null.
- Run NaCl dose-response in DvH to allow dose-matching against effective Cl⁻ from metal salts.
- Rerun the overlap with the counter_ion_effects threshold to settle the 39.8% versus 14.7% gap.
