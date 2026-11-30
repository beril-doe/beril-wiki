<!-- tension-hash: 8f6273966b262e07 -->
# Metal resistance and T4SS: Co-Occurring in GT2 Genomes or Not Uniformly Co-Distributed?

Two reports disagree, or appear to, about how metal resistance relates to mobile gene-transfer machinery in environmental genomes. One report finds that genomes with glycosyl transferase family 2 (GT2) genes near type IV secretion system (T4SS) genes carry 11× more metal resistance genes. [src: t4ss_cazy_environmental_hgt] Another report finds that across the 22,356 coordinate MAGs, metal resistance and T4SS are not uniformly co-distributed. [src: metal_resistance_global_biogeography] The difference matters because the association is linked to the metal resistance niche-breadth hypothesis, so a reader needs to know how far it generalizes. The concept page [[concepts/metal-resistance-co-occurrence-with-mobile-gene-transfer-hubs]] therefore stops at association.

## Evidence Sides

**Side A: GT2–T4SS genomes are enriched for metal resistance**

- GT2–T4SS genomes carry 11× more metal resistance genes. [src: t4ss_cazy_environmental_hgt]
- The report links this to the metal resistance niche-breadth hypothesis. [src: t4ss_cazy_environmental_hgt]
- The evidence is one observational association, so it does not establish a mechanism. [src: t4ss_cazy_environmental_hgt]

**Side B: metal resistance and T4SS are not uniformly co-distributed**

- Across the 22,356 coordinate MAGs, metal resistance and T4SS are not uniformly co-distributed. [src: metal_resistance_global_biogeography]
- The denominator is the set of 22,356 coordinate MAGs. [src: metal_resistance_global_biogeography]

The two sides use different comparisons. Side A compares GT2–T4SS genomes with other genomes. Side B describes the spatial distribution of metal resistance and T4SS across the coordinate MAGs. Neither result is a null result against the other, and neither is preferred here.

## Possible Reconciliations

- **Hypothesis: different subsets.** The GT2–T4SS enrichment may hold within a subset of genomes, while the wider coordinate MAG set is patchy. Both findings could then be true at once.
- **Hypothesis: different questions.** Co-occurrence within genomes (Side A) and co-distribution across sampling locations (Side B) are different properties. One need not predict the other.
- **Hypothesis: sampling structure.** Uneven distribution across the coordinate MAGs may reflect where samples were taken. This would need testing before it is treated as biology.

## Resolving Work

- **Data:** the 22,356 coordinate MAGs, with GT2–T4SS status and metal resistance gene counts for each. **Method:** repeat the 11× comparison inside this set. **Question:** does the enrichment survive in the coordinate subset?
- **Data:** the same MAGs with their coordinates. **Method:** a spatial test of metal resistance against T4SS, correcting for sampling effort. **Question:** is the uneven co-distribution robust to sampling bias?
- **Data:** GT2–T4SS genomes and other genomes, grouped by environment. **Method:** stratified comparison of metal resistance gene counts. **Question:** is the enrichment consistent across environments, or driven by a few?
- **Data:** metal resistance gene calls from both reports. **Method:** compare the definitions and thresholds each report used. **Question:** do the two reports measure metal resistance in the same way?
