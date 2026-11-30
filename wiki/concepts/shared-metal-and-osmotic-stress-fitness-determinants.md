---
type: "Concept"
description: "How much of the gene-level fitness response to metals overlaps with the response to NaCl (osmotic/ionic stress), how it varies by metal and organism, and what mechanisms explain it; stops short of conservation consequences."
sources: ["summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/pitfalls.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Shared metal and osmotic stress fitness determinants

Metal stress and NaCl (sodium chloride) stress share about 40% of their gene-level fitness determinants. The counter_ion_effects report measured this across 19 organisms and argues it is real shared biology, not counter-ion contamination. [src: counter_ion_effects] The overlap varies strongly by metal. The main hierarchy comes from one organism, so the mechanistic explanations are interpretations, and some are hypotheses. A second analysis (metal_specificity) finds a much lower overlap with a stricter threshold, and a pitfalls digest shows that the 39.8% figure is sensitive to NaCl experiment counts. See also [[concepts/counter-ion-confounding-in-metal-fitness-assays]] and [[summaries/counter_ion_effects__REPORT]].

## Size of the overlap

Across 19 organisms and 14 metals (86 organism × metal pairs), 4,304 of 10,821 metal-important gene records (39.8%) were also important under NaCl stress. [src: counter_ion_effects] The counter_ion_effects project reports the same 39.8% overlap between metal-important and NaCl-stress genes. [src: metal_specificity] The other 6,517 records (60.2%) were metal-specific, meaning important for metals but not NaCl. The report offers this as a gene-classification framework that partitions metal fitness genes into shared-stress (40%) and metal-specific (60%) classes. The analysis found 71 NaCl experiments across 25 organisms and 4,648 NaCl-important genes, a mean of 186 per organism. Nineteen of the 25 organisms entered the overlap analysis. The overlap exists for every metal tested, from 9.2% for molybdenum to 57.6% for manganese. The hypothesis of more than 20% overlap was supported. The report calls this the first systematic quantification of metal-salt overlap in genome-wide fitness data. [src: counter_ion_effects] The discoveries digest repeats the 39.8% figure. After removing the overlapping genes, core-genome enrichment persisted for 12 of 14 metals. [src: discoveries] See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].

### A lower estimate from metal_specificity

The metal_specificity analysis finds 14.7% of metal-important genes sick under osmotic stress, which it calls a 2.7x discrepancy from counter_ion_effects. The report attributes the difference to method: it uses a stricter threshold (fit < -1 AND |t| > 4), while counter_ion_effects used fit < -1 only, and the organism sets also differ partially. The report reads the directional agreement, substantial overlap between metal and osmotic stress genes, as supporting the validity of both analyses. [src: metal_specificity] The two figures are therefore not a like-for-like comparison, and the page does not choose between them.

## Variation by metal in DvH

In DvH ([[entities/desulfovibrio-vulgaris-hildenborough]]), the most extensively profiled organism, 13 metals and 6 NaCl experiments gave a clear hierarchy of whole-genome fitness correlations with NaCl. The report ranks them Zn > Mn > Cu > Co > Hg > Ni > Al > Mo > U > Se > Cr > W > Fe. [src: counter_ion_effects]

| Metal | r with NaCl |
|---|---|
| Zinc | 0.715 [src: counter_ion_effects] |
| Manganese | 0.545 [src: counter_ion_effects] |
| Copper | 0.532 [src: counter_ion_effects] |
| Cobalt | 0.498 [src: counter_ion_effects] |
| Mercury | 0.478 [src: counter_ion_effects] |
| Nickel | 0.446 [src: counter_ion_effects] |
| Aluminum | 0.420 [src: counter_ion_effects] |
| Molybdenum | 0.396 [src: counter_ion_effects] |
| Uranium | 0.350 [src: counter_ion_effects] |
| Selenium | 0.342 [src: counter_ion_effects] |
| Chromium | 0.318 [src: counter_ion_effects] |
| Tungsten | 0.298 [src: counter_ion_effects] |
| Iron | 0.086 [src: counter_ion_effects] |

The discoveries digest gives the same ordering at two decimals. [src: discoveries] Manganese, cadmium, selenium, mercury, iron, molybdenum and tungsten were tested only in DvH. Their overlap statistics therefore lack cross-organism replication. [src: counter_ion_effects]

DvH had 495 unique metal-important genes. Of these, 73 (14.7%) were shared-stress and 422 (85.3%) were metal-specific. Shared-stress genes were important across a mean of 4.1 metals per gene, against 2.5 for metal-specific genes. [src: counter_ion_effects]

## Proposed mechanisms

The report reads the hierarchy as a gradient from general to pathway-specific toxicity. [src: counter_ion_effects] It follows toxicity mechanism. [src: counter_ion_effects, discoveries] This is the report's interpretation.

- High overlap (r > 0.4) for Zn, Mn, Cu, Co, Hg and Ni: these metals broadly displace cofactors and disrupt many systems, which resembles general ionic stress. [src: counter_ion_effects]
- Low overlap (r < 0.4) for Mo, U, Se, Cr, W and Fe: these metals target specific pathways, such as molybdopterin, iron-sulfur clusters and selenoprotein biosynthesis. [src: counter_ion_effects]
- Iron (r=0.086) stands apart because iron limitation affects specific Fe-dependent enzymes rather than causing general damage. [src: counter_ion_effects]
- The report says the hierarchy aligns with Nies (2003): broad damage by Fenton chemistry (Cu, Fe) or cofactor displacement (Zn, Co, Ni), against specific targets (Mo, W, Se). [src: counter_ion_effects]
- The report reads the overlap as general cellular vulnerability shared by metal and osmotic/ionic stress. [src: counter_ion_effects] It sees it as consistent with the RpoS-dependent general stress response (Battesti et al. 2011). [src: counter_ion_effects]

The report hypothesizes that shared genes include cell envelope integrity, DNA repair and ion homeostasis functions. Cell envelope genes are sensitive to divalent cation imbalance and osmolarity. DNA repair links metal-induced oxidative damage to NaCl stress. Ion homeostasis reflects metal influx competing with Na⁺/K⁺/Cl⁻ transporters. [src: counter_ion_effects] The discoveries digest repeats this attribution. [src: discoveries] A related report likewise attributes metal-fitness core enrichment to vulnerable core processes rather than specialized resistance. [src: metal_fitness_atlas]

In DvH, metal-specific genes are more often annotated in SEED (90.5%) than shared-stress genes (78.1%). The report suggests the metal-specific set includes Ni/Fe-hydrogenase, nitrogenase regulators and metal transporters, while shared-stress genes include more uncharacterized general stress proteins. This comparison is descriptive. The classification was not tested for functional enrichment with hypergeometric tests. [src: counter_ion_effects] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

A separate soil report leaves a related question open. It is unresolved whether individual COG-metal associations are metal-specific or reflect a generic stress response to multi-metal contamination, and partial correlation models (NB05) are pending. [src: soil_metal_functional_genomics]

## Robustness and caveats

The report concludes the overlap is genuine biology, not a counter-ion artifact. [src: counter_ion_effects] The metal_cross_resistance report says the counter_ion_effects project showed the DvH hierarchy follows toxicity mechanism, not counter-ion identity. It also says its own metal-metal correlations across 28 organisms reproduce the same mechanistic grouping. That report cannot separate universal cross-resistance from general stress without non-metal controls. Counter_ion_effects only partly addresses this. [src: metal_cross_resistance]

- **Outlier organism.** *Synechococcus elongatus* ([[entities/synechococcus-elongatus]]) was an outlier at 88.6% shared-stress (565/638 genes). It had 12 NaCl dose-response experiments spanning 0.5–250 mM, against 1–6 for other organisms. [src: counter_ion_effects, discoveries] The pitfalls digest says it flags 32.6% of genes as NaCl-important, 3× higher than the next organism. [src: pitfalls] The n_sick >= 1 threshold is easier to meet with more experiments. [src: counter_ion_effects, discoveries] The next-highest organisms were Korea 58.6%, Phaeo 56.4% and Pedo557 53.0%, each with typical NaCl experiment counts. [src: counter_ion_effects] Excluding it lowered overlap from 39.8% to 36.7% (3,739/10,183), so the finding is not driven by it. [src: counter_ion_effects, discoveries, pitfalls] The report recommends accounting for experiment count when setting NaCl importance thresholds. [src: discoveries]
- **Experiment-count bias.** Defining NaCl importance as n_sick >= 1 (at least one NaCl experiment with fit < -1) is biased by the number of NaCl experiments per organism. [src: pitfalls] Unequal counts inflate cross-condition overlap statistics, as in the SynE 88.6% figure. [src: pitfalls] The digest recommends requiring n_sick >= 2 or using mean_fit < threshold, or reporting results with and without outlier organisms. [src: pitfalls]
- **Threshold dependence.** The 39.8% depends on the NaCl-importance threshold (fit < -1 or n_sick ≥ 1). A stricter threshold would reduce overlap and a more permissive one would increase it. [src: counter_ion_effects]
- **No dose normalization.** The Metal Fitness Atlas report notes that metal concentrations vary across organisms, for example nickel at 0.01-2.0 mM. [src: metal_fitness_atlas]
- **Validation gap.** The metal_specificity report says matching the counter_ion_effects methodology exactly would strengthen cross-validation. [src: metal_specificity] It proposes replicating the fit < -1 threshold without |t| > 4. [src: metal_specificity]

## Open Directions

- Test the proposed mechanisms directly. Run hypergeometric functional enrichment on shared-stress versus metal-specific genes, to replace the descriptive SEED comparison.
- Replicate the hierarchy for Mn, Cd, Se, Hg, Fe, Mo and W in organisms beyond DvH. This would give cross-organism replication.
- Re-estimate overlap across a range of NaCl thresholds, including n_sick >= 2 and mean_fit, with experiment count normalized. This would show how far 39.8% depends on the threshold.
- Run the metal_specificity replication with fit < -1 and no |t| > 4 on matched organisms, to test whether the 14.7% and 39.8% figures converge.
- Compare dose-matched metal and NaCl experiments, to see whether overlap depends on the concentration relative to tolerance.
- Run the pending partial correlation models on the soil COG-metal associations, to separate metal-specific from generic stress signals.
