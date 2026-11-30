<!-- tension-hash: 4ee2cef5acf7a505 -->
# Does NDH-2 compensate for Complex I on glucose and lactate, or not?

The disagreement concerns whether cross-species data support NDH-2 compensation on glucose and lactate. One report states that they do. [src: aromatic_catabolism_network] The corrected NDH-2 analysis states that they do not. [src: discoveries, respiratory_chain_wiring] The tension is recorded within a single concept page, [[concepts/substrate-dependent-complex-i-requirement-and-ndh-2-compensation]], which asks whether NDH-2 presence predicts Complex I dispensability. It matters because the answer decides whether NDH-2 presence can be used to predict which substrates need Complex I.

## Evidence Sides

**Side A: cross-species data support NDH-2 compensation on glucose and lactate**

- The report states that cross-species data support NDH-2 compensation on glucose and lactate. [src: aromatic_catabolism_network]
- The TENSION text gives no figure, denominator or threshold for this claim, so none is stated here.

**Side B: the corrected NDH-2 analysis does not support compensation**

- The corrected NDH-2 analysis does not support compensation. [src: discoveries, respiratory_chain_wiring]
- The concept context describes the cross-species Fitness Browser (FB) test as not supporting NDH-2 compensation once misannotated hits are removed. This is a null result for compensation, not evidence against it. [src: respiratory_chain_wiring]
- In ADP1 the flux-rate idea fits the data, but it rests on theoretical stoichiometry and one organism. [src: respiratory_chain_wiring]

The TENSION text notes that the report states both positions. This page does not average them or prefer either.

## Possible Reconciliations

- **Hypothesis: the uncorrected and corrected analyses differ.** The compensation claim may come from a version that kept misannotated hits, and the corrected analysis removed them. The TENSION text does not confirm this.
- **Hypothesis: the two statements answer different questions.** One may describe an observed pattern on glucose and lactate, and the other a test of whether NDH-2 presence predicts Complex I dispensability. Nothing in the TENSION text establishes this.
- **Hypothesis: the claims differ in scope.** One may rest on a single organism and the other on cross-species data. The concept context says only that the ADP1 flux-rate idea rests on one organism.

## Resolving Work

- Data: the aromatic_catabolism_network cross-species hits behind the compensation claim. Method: trace each hit to its annotation and compare it with the corrected set. Question: do the misannotated hits account for the claim?
- Data: the Fitness Browser cross-species fitness data. Method: repeat the NDH-2 test with and without misannotated hits removed. Question: does the null result depend on the filter?
- Data: glucose and lactate growth data for ADP1. Method: test Complex I dispensability against NDH-2 presence. Question: does presence predict dispensability on each substrate separately?
- Data: the discoveries log and respiratory_chain_wiring text. Method: a side-by-side reading of the wording of each claim. Question: is the report's statement of both positions an unresolved inconsistency or a wording difference?
- Data: organisms other than ADP1. Method: an independent test of the flux-rate idea beyond theoretical stoichiometry. Question: does the idea hold outside one organism?
