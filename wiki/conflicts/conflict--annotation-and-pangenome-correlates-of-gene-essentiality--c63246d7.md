<!-- tension-hash: c63246d720293f72 -->
# Narrow Candidate Prioritization versus a Broad Tier of Unannotated Genes with Signal

The tension concerns how to frame unannotated genes that carry fitness, essentiality or module signal. One framing prioritizes dark essential genes by convergent evidence and ranks a small CRISPRi-amenable set. The other counts a broader tier of genes with signal but no functional annotation. The two framings use different selection criteria, so a reader could take them as disagreeing about how many dark genes are worth pursuing. This matters because it shapes which genes get experimental follow-up. The tension sits within [[concepts/annotation-and-pangenome-correlates-of-gene-essentiality]].

## Evidence Sides

**Side A: dark essential genes can be prioritized by convergent evidence**

- Candidates score highest where detectable domains, widely conserved ortholog groups, conserved neighborhoods with annotated partners and CRISPRi (CRISPR interference) amenability converge. [src: functional_dark_matter]
- A separate notebook ranks 50 essential candidates amenable to CRISPRi knockdown. [src: functional_dark_matter]

**Side B: a broader tier of unannotated genes has signal**

- A tier of 1,603 truly dark genes (24.9%) has fitness, essentiality or module signal but no functional annotation. [src: truly_dark_genes]
- The tier is defined by signal of any of these kinds. The TENSION does not say every gene in it is essential.

## Possible Reconciliations

- **Hypothesis: nested sets.** The 50 ranked candidates may be a small, tractable subset of the broader tier of 1,603 genes, selected by extra criteria such as CRISPRi amenability. The TENSION does not state this overlap.
- **Hypothesis: different questions.** The first framing ranks genes for knockdown follow-up. The second counts genes lacking annotation despite phenotype signal. Both could hold without conflict.
- **Hypothesis: different denominators.** The 24.9% is the share given for the broader tier. The 50 candidates are given as a count with no denominator, so the two may not be directly comparable.

## Resolving Work

- Data: the 50 ranked candidates and the 1,603-gene tier. Method: set intersection by gene identifier. Question: are the 50 contained in the tier, or do they come from outside it?
- Data: the 1,603 genes split by signal type (fitness, essentiality, module). Method: tabulate each type. Question: how many have essentiality signal specifically, and how many have only fitness or module signal?
- Data: the convergent-evidence scores for all tier genes. Method: apply the scoring used for the 50 candidates. Question: do other tier genes score highly, or is the ranking specific to essential genes?
- Data: CRISPRi amenability annotations across the tier. Method: filter and compare. Question: how much of the broader tier could be tested by knockdown?
- Data: the two projects' selection criteria and thresholds. Method: side-by-side comparison of definitions. Question: does any difference in definition of dark or unannotated explain the different counts?
