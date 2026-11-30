<!-- tension-hash: 317a66f81cc8ca44 -->
# Phylogenetic confounding in lineage-level comparisons: does consistency across lineages rule it out?

Projects disagree about how far phylogenetic confounding limits lineage-level genome-content comparisons. One report reads a pattern's consistency across the tree as arguing against confounding. A second says confounding is possible when no explicit correction is made. A third could not fit genus-adjusted models at all. The question matters because lineage-level comparisons are already limited by small cohorts, genus clumping, taxonomy mismatches and cohort construction, as described in [[concepts/small-cohort-and-phylogenetic-confounding-in-lineage-level-comparisons]].

## Evidence Sides

**Consistency argues against confounding**

- The prophage–AMR report (antimicrobial resistance) reads the pan-phylogenetic consistency of the prophage density–AMR breadth association as arguing against phylogenetic confounding. [src: prophage_amr_comobilization]
- The TENSION text gives no figures for this side. The claim is an interpretation of consistency, not a result of an explicit correction.

**Confounding remains possible without correction**

- The metabolic-dependency report says confounding is possible without explicit correction. [src: metabolic_capability_dependency]
- The plant report could not fit genus-adjusted models. [src: plant_microbiome_ecotypes] This is a limit on what could be tested. It is not a finding that confounding is present or absent.

## Possible Reconciliations

- **Hypothesis: the claims address different questions.** Consistency across lineages may speak to whether one association recurs. Explicit correction may speak to whether genus-level structure drives each association. Neither claim would then override the other.
- **Hypothesis: the difference comes from cohort size.** The prophage–AMR report may have enough lineages to judge consistency. The plant report may have too few within each genus to fit adjusted models. This is untested.
- **Hypothesis: consistency is a weaker check than adjustment.** If so, the prophage–AMR reading would need a genus-adjusted model to be confirmed. The same model might also address the metabolic-dependency caveat. This is untested.

## Resolving Work

- **Data:** the prophage density and AMR breadth values behind the prophage–AMR association. **Method:** refit them with genus as an explicit adjustment term. **Question:** does the association remain once genus is modelled?
- **Data:** the metabolic-dependency pathway classifications. **Method:** repeat the comparisons with an explicit phylogenetic correction. **Question:** do the reported patterns change when correction is applied?
- **Data:** the plant-microbiome marker data. **Method:** find which genera or cohort sizes prevent genus-adjusted fitting, then try a simpler structure or pooled genera. **Question:** can any adjusted model be fitted at all?
- **Data:** all three projects' lineage assignments. **Method:** compare taxonomy and cohort-construction choices side by side. **Question:** do differences in clumping or taxonomy mismatch explain why the reports interpret confounding differently?
