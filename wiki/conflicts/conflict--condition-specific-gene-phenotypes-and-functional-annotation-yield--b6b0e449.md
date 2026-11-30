<!-- tension-hash: b6b0e44908c5d1a7 -->
# Condition-Specific Growth Defects in ADP1: 70% Versus 31% Reported

Two ADP1 analyses report different shares of genes with condition-specific growth importance. The original ADP1 study reports 70% of genes with condition-specific growth defects [src: adp1_triple_essentiality]. The deletion-phenotype analysis reports 31% (625 genes) with specificity ≥ 1.0 [src: adp1_deletion_phenotypes]. The claims do not state that the two figures use the same population or threshold, so this page does not relate them. It matters because both reports bear on how widely condition-specific phenotypes occur, and a reader who sets the two figures side by side could take them as a contradiction when the source text does not support that. See [[concepts/condition-specific-gene-phenotypes-and-functional-annotation-yield]].

## Evidence Sides

**Original ADP1 study**

- The original ADP1 study reports 70% of genes with condition-specific growth defects [src: adp1_triple_essentiality].
- Another report says its analysis supports that finding [src: adp1_triple_essentiality].
- The text gives no population or threshold for this figure that matches the other side's.

**Deletion-phenotype analysis**

- The deletion-phenotype analysis reports 31% (625 genes) with specificity ≥ 1.0 [src: adp1_deletion_phenotypes].
- The threshold is a specificity of at least 1.0, and the figure is a share of genes with that score [src: adp1_deletion_phenotypes].
- The concept context describes genes whose growth importance concentrates on one carbon source as recovering the expected metabolic pathways, and as adding annotation value beyond single-condition screens [src: adp1_deletion_phenotypes]. The strongest evidence is one deletion collection in one organism, so these are single-organism results.

## Possible Reconciliations

- **Hypothesis: different populations.** The two figures may be computed over different sets of genes. The TENSION text does not state either denominator in a way that allows comparison.
- **Hypothesis: different thresholds.** The 70% figure may use a different criterion for "condition-specific" than the specificity ≥ 1.0 cutoff. The text does not say.
- **Hypothesis: different definitions of condition-specific.** One measure may count any defect pattern limited to some conditions, while the other counts concentration on one carbon source. This is untested.

## Resolving Work

- Data: the gene lists behind both figures. Method: compare the denominators and inclusion rules. Question: do the two analyses draw on the same population of genes?
- Data: the growth measurements underlying [src: adp1_triple_essentiality]. Method: apply the specificity ≥ 1.0 threshold from [src: adp1_deletion_phenotypes] to them. Question: what share of genes is condition-specific under that threshold?
- Data: the deletion-phenotype measurements. Method: recompute the share using the defect criterion of the original study. Question: does the 31% (625 genes) figure change under that criterion?
- Data: the overlap between the genes flagged on each side. Method: set intersection and comparison of the two flagged sets. Question: do the two criteria flag the same genes?
- Data: other organisms and datasets named in related reports. Method: apply both criteria in parallel. Question: do the figures diverge outside this single deletion collection?
