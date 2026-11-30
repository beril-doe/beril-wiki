<!-- tension-hash: 368b8f7c66907e31 -->
# Metabolic Versatility and Metal Tolerance: No Link in BacDive, Positive Association in MicrobeAtlas

Two projects ask whether broad metabolic or resistance repertoires go with metal tolerance or ecological range, and they report different results. The BacDive analysis finds no link between metabolite breadth and metal tolerance. [src: bacdive_phenotype_metal_tolerance] The MicrobeAtlas report finds a positive association between metal type diversity and niche breadth (β = +0.021 SD per SD, Bonferroni-corrected). It calls this consistent with a metabolic versatility hypothesis. [src: microbeatlas_metal_ecology] The disagreement matters because the two results bear on whether versatile organisms are also metal tolerant. The tests measure different things, so the results may not actually be in conflict. Concepts: [[concepts/metabolic-versatility-oxygen-tolerance-and-metal-tolerance]] and [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].

## Evidence Sides

**Side A: no link between metabolite breadth and metal tolerance (BacDive)**

- The BacDive analysis finds no link between metabolite breadth and metal tolerance. This is a null result. [src: bacdive_phenotype_metal_tolerance]
- The concept context adds that, within the BacDive-derived tests, neither anaerobiosis, metabolite breadth nor H2S production gives a reliable association with metal tolerance. Oxygen tolerance and metabolite breadth are null or trivial, and the H2S result is too underpowered to interpret. [src: bacdive_phenotype_metal_tolerance]
- Enzyme breadth is the one breadth measure with a statistically significant, small negative association. [src: bacdive_phenotype_metal_tolerance]

**Side B: positive association between metal type diversity and niche breadth (MicrobeAtlas)**

- The MicrobeAtlas report finds a positive association between metal type diversity and niche breadth (β = +0.021 SD per SD, Bonferroni-corrected; SD is standard deviation). It calls this consistent with a metabolic versatility hypothesis linking diverse repertoires to broader ecological ranges. [src: microbeatlas_metal_ecology]
- The β reflects covariation of inferred niche breadth and inferred metal tolerance capacity, not confirmed physiology. [src: microbeatlas_metal_ecology]

**Shared caveat:** the two tests measure different things. [src: microbeatlas_metal_ecology]

## Possible Reconciliations

- **Hypothesis 1: different outcomes.** BacDive tests metabolite breadth against metal tolerance. MicrobeAtlas tests metal type diversity against niche breadth. Both can hold if metabolite breadth and metal resistance repertoires are separate traits.
- **Hypothesis 2: inference versus phenotype.** The MicrobeAtlas association rests on inferred niche breadth and inferred metal tolerance capacity. It may not appear in measured phenotypes, which would explain the BacDive null result.
- **Hypothesis 3: breadth measure matters.** BacDive finds a small negative association for enzyme breadth, so the result may depend on which breadth measure is used. This is untested here.

None of these is established, and neither side is preferred or averaged with the other.

## Resolving Work

- **Data:** species or genera present in both BacDive and MicrobeAtlas. **Method:** compare both outcomes on the same taxa. **Question:** does the direction of each result hold on the shared set?
- **Data:** MicrobeAtlas niche breadth and BacDive metabolite breadth. **Method:** test metabolite breadth against niche breadth directly. **Question:** does the metabolic versatility hypothesis hold when metabolic breadth is measured rather than inferred?
- **Data:** measured metal tolerance phenotypes for MicrobeAtlas genera. **Method:** replace inferred metal tolerance capacity with measured tolerance and repeat the Bonferroni-corrected test. **Question:** does the positive association survive?
- **Data:** the BacDive H2S measurements. **Method:** a power analysis and a larger sample. **Question:** can the underpowered H2S result be interpreted?
