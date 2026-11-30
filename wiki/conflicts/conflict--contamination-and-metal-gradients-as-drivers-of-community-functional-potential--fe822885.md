<!-- tension-hash: fe8228855a187bf8 -->
# Metal-Linked Gene Content in Isolates and Soil Versus Null Community Tests in ENIGMA

Whether contamination or metal gradients shift the stress-related functional potential of microbial communities gets different answers by data type, as discussed in [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential]]. BacDive isolates and soil data show metal-linked gene content [src: bacdive_metal_validation, soil_metal_functional_genomics], whereas ENIGMA confirmatory community tests are null [src: enigma_contamination_functional_potential]. The comparison matters because the two kinds of evidence differ in scale and data type: isolates and soil COG profiles on one side, genus-aggregated site scores on the other. The source page does not resolve them, and neither does this one.

## Evidence Sides

**Metal-linked gene content in isolates and soil**

- BacDive isolates and soil data show metal-linked gene content. [src: bacdive_metal_validation, soil_metal_functional_genomics]
- The soil metal–COG associations are observational. [src: soil_metal_functional_genomics]
- Isolate-level and soil-wide data show metal-linked functional signal. [src: bacdive_metal_validation, soil_metal_functional_genomics]
- The data type here is isolates and soil COG profiles.

**Null confirmatory results in ENIGMA communities**

- ENIGMA confirmatory community tests are null. [src: enigma_contamination_functional_potential]
- The ENIGMA (Oak Ridge) community subset shows a null confirmatory result. [src: enigma_contamination_functional_potential]
- Its exploratory associations are mostly in defense and depend on coverage adjustment, with one exploratory stress-score exception. [src: enigma_contamination_functional_potential]
- The data type here is genus-aggregated site scores.

## Possible Reconciliations

- **Hypothesis: scale.** Metal-linked signal may be visible in isolates and soil COG profiles but not after aggregation to genus-level site scores. This is untested here.
- **Hypothesis: data type.** The difference may reflect the data type (COG profiles versus site scores) rather than a real difference in how communities respond. This is untested here.
- **Hypothesis: coverage dependence.** Because the ENIGMA exploratory associations depend on coverage adjustment [src: enigma_contamination_functional_potential], the apparent disagreement may partly reflect how coverage is handled. This is untested here.

## Resolving Work

- **Data:** ENIGMA community samples and soil COG profiles. **Method:** apply the same functional-potential scoring to both. **Question:** does the metal-linked signal survive when the data type is matched?
- **Data:** the ENIGMA genus-aggregated site scores. **Method:** repeat the analysis with COG profiles in place of genus aggregation. **Question:** does the null confirmatory result depend on genus aggregation?
- **Data:** the ENIGMA exploratory defense associations. **Method:** test them with and without coverage adjustment. **Question:** is the exploratory signal an artifact of adjustment?
- **Data:** BacDive isolates matched to contaminated sites. **Method:** compare isolate-level metal-linked gene content with the community scores from the same sites. **Question:** does isolate-level signal predict the community-level result at the same site?
