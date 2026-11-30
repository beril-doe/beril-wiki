<!-- tension-hash: c7886090cfe00dac -->
# Expanded Gene Content Versus Biosynthetic Completeness in Deep-Subsurface Bacteria

The disagreement concerns whether biosynthetic self-sufficiency, proposed as the canonical deep-subsurface adaptation, is supported by the evidence. Expanded gene content in deep-clay Bacillota_B fits self-sufficiency, but direct GapMind completeness is not higher in the clay-confined cohort. The two measures point in different directions. Which one is taken as the test of self-sufficiency decides whether the adaptation is supported. The parent concept is [[concepts/biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation]].

## Evidence Sides

**Side 1: gene-content expansion fits self-sufficiency**

- Deep-clay Bacillota_B show +25% orthogroups, and this expanded gene content fits self-sufficiency. [src: bacillota_b_subsurface_accessory]
- This is an indirect signal. It is a measure of gene content, not a direct measure of pathway completeness. The tension text does not report a threshold or a denominator beyond the +25% orthogroups comparison. [src: bacillota_b_subsurface_accessory]

**Side 2: direct completeness is not higher**

- Direct GapMind completeness is not higher in the clay cohort. This is a null result for the self-sufficiency prediction, not evidence of the opposite. [src: clay_confined_subsurface]
- Completeness is lower after CheckM filtering. [src: clay_confined_subsurface]
- The concept context adds that the clay-confined cohort does not show higher amino-acid pathway completeness than soil baselines in cultured genomes of the KBase Data Lakehouse. It describes the evidence as weak in power and limited by a ceiling in the metric. [src: clay_confined_subsurface]

## Possible Reconciliations

- **Hypothesis: the expansion is not in biosynthesis.** The extra orthogroups may lie in other functions, so they would raise gene content without raising amino-acid pathway completeness. This is untested here.
- **Hypothesis: the metric ceiling hides a real difference.** If the completeness metric is capped, a true gain could be invisible. The concept context names a ceiling and weak power, so a null result does not exclude a difference.
- **Hypothesis: the cohorts differ in scope.** One side compares within a phylum, Bacillota_B, and the other compares the clay cohort with soil baselines. The contrast may come from different comparison sets, not from biology.
- **Hypothesis: CheckM filtering changes the sample.** The lower completeness after filtering may reflect which genomes remain. This is untested.

## Resolving Work

- Run GapMind on the Bacillota_B deep-clay and soil genomes. Method: compare amino-acid pathway completeness within the same phylum. Question: does the +25% orthogroup expansion coincide with higher completeness?
- Annotate the expanded orthogroups by function. Method: enrichment against the soil congeners. Question: do they include biosynthesis genes or other categories?
- Test the metric ceiling. Data: GapMind scores for the cohorts. Method: a power analysis, plus a finer-grained or continuous completeness score. Question: can the metric detect a difference if one exists?
- Repeat the completeness comparison with and without CheckM filtering. Method: a sensitivity analysis on the same genomes. Question: does filtering alone produce the lower completeness?
- Extend beyond the cultured clay cohort to uncultivated lineages. Data: genomes from deep-subsurface lineages. Method: the same completeness and gene-content measures. Question: does the pattern hold outside cultured isolates?
