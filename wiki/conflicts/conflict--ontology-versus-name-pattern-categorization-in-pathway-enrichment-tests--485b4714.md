<!-- tension-hash: 485b47143a5ad8fe -->
# Coverage Figures for Class-Based Pathway Categorization: Differing Denominators Left Unexplained

The concept [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]] argues that the choice of category schema can reverse a pathway-enrichment verdict on identical data. Reports state how much of the pathway set a class-based schema covers, but they give different figures on different denominators. The claims do not explain the difference. This matters because a reader cannot tell whether the figures describe the same categorization, the same pathway set or different filters. Until that is clear, the coverage figures cannot be compared with one another or used to judge the categorization.

## Evidence Sides

**Side A: coverage counted among entries with class data**

- The cross-project digest gives 357/409 with class data. [src: discoveries]
- The denominator here is 409, the entries that have class data. The numerator is 357. [src: discoveries]

**Side B: coverage counted among all pathways in the project**

- The ibd_phage_targeting project gives 514/575 categorized. [src: ibd_phage_targeting]
- The same project states 90 % of 575. [src: ibd_phage_targeting]
- The denominator here is 575, and the figure is reported as categorized pathways. [src: ibd_phage_targeting]

The two sides differ in numerator and denominator. The claims do not say whether 409 and 575 are different pathway sets, different filters or different stages of one analysis. They also do not say why 357 and 514 differ. Neither side is set aside here, and the figures are not averaged or merged.

## Possible Reconciliations

Each item below is a hypothesis. No source in the tension tests any of them.

- **Hypothesis: different pathway universes.** The 409 and the 575 may count different sets of pathways, so the two ratios are not measuring the same thing.
- **Hypothesis: different definitions of covered.** "With class data" and "categorized" may use different criteria for what counts as covered.
- **Hypothesis: different stages of filtering.** One figure may be taken before a filter and the other after it, so the denominators differ.

## Resolving Work

- **Data:** the full pathway list behind the digest figure and the project figure. **Method:** a row-by-row comparison of the two lists. **Question:** are the 409 and the 575 nested, overlapping or disjoint sets?
- **Data:** the categorization output of the ibd_phage_targeting project. **Method:** recount the pathways with a class assignment under each stated definition. **Question:** do 357/409 and 514/575 come from the same definition of coverage?
- **Data:** the provenance of the digest statement. **Method:** trace it back to the project report and its notebooks. **Question:** does the digest restate the project figure on a different denominator, or is it a separate calculation?
- **Data:** the pathways left uncategorized under each count. **Method:** list them and check whether they share a feature, such as missing class data. **Question:** does the choice of denominator change which pathways are counted as unclassified?
