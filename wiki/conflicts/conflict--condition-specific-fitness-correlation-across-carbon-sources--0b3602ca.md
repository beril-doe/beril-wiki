<!-- tension-hash: 0b3602ca042a202d -->
# Mean Pairwise Correlation Across ADP1 Carbon Sources: 0.44 or 0.38?

Two ADP1 summaries report a mean pairwise correlation across carbon sources, and the values differ: 0.44 [src: acinetobacter_adp1_explorer] and 0.38 [src: adp1_triple_essentiality]. The TENSION text says each is stated on its own measure. This matters because the number is used to describe how far gene importance overlaps between conditions. It feeds the page [[concepts/condition-specific-fitness-correlation-across-carbon-sources]], where the overlap is described as moderate and incomplete. A reader who sees both numbers needs to know whether they are two estimates of one quantity or two different quantities.

## Evidence Sides

**Side A: the acinetobacter_adp1_explorer summary**

- One ADP1 summary gives a mean pairwise correlation of 0.44 [src: acinetobacter_adp1_explorer].
- It is stated on its own measure, as the TENSION text notes. The concept context places this evidence in mutant growth fitness across 8 carbon sources.
- The same project is cited for urea looking largely independent of the other conditions [src: acinetobacter_adp1_explorer].

**Side B: the adp1_triple_essentiality summary**

- A different ADP1 summary gives a mean pairwise correlation of 0.38 [src: adp1_triple_essentiality].
- It is also stated on its own measure. The concept context describes this evidence as overlap of deletion growth defects, where most genes with defects have them on some conditions but not all [src: adp1_triple_essentiality].

Neither side reports a null result. Both describe moderate overlap, and the two figures are kept separate here, not averaged.

## Possible Reconciliations

- **Hypothesis: different measures.** The 0.44 figure may come from mutant growth fitness and the 0.38 figure from deletion growth defects. Two measures of different quantities would be expected to give different means.
- **Hypothesis: different condition or gene sets.** The two summaries may have been computed over different sets of conditions or genes. This is not confirmed by the TENSION text.
- **Hypothesis: different correlation methods.** The two summaries may have used different correlation methods or handling of missing values. This is untested.

## Resolving Work

- Data: the per-gene tables behind both summaries. Method: recompute the mean pairwise correlation from one shared table. Question: do 0.44 and 0.38 persist when the input is identical?
- Data: the stated measure in each project, fitness versus defect. Method: side-by-side comparison of definitions and thresholds. Question: are the two quantities the same one?
- Data: the list of conditions and genes used by each summary. Method: restrict both analyses to the shared intersection. Question: does the gap shrink, persist or vanish?
- Data: per-condition-pair correlations from each project. Method: pair-by-pair comparison. Question: is the difference spread evenly or driven by a few pairs, such as those involving urea?
- Data: any other ADP1 summaries that report a mean correlation. Method: tabulate each value with its measure. Question: do the values cluster by measure?
