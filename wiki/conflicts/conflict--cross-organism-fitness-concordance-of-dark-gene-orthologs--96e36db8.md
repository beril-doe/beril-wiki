<!-- tension-hash: 96e36db8bd76b64d -->
# Does a Null Result on Dark-Gene Concordance Support Functionality, or Show Nothing?

The disagreement concerns how to read one comparison in [[concepts/cross-organism-fitness-concordance-of-dark-gene-orthologs]]. A test of 65 ortholog groups found a null result (p=0.17), which the report reads as support for H1. [src: functional_dark_matter] Another report argues that a non-significant difference alone does not show dark genes are functional, and that the truly dark subset is nearly absent from the tested groups. [src: truly_dark_genes] It matters because the claim that dark genes behave like functional genes rests on this single analysis.

## Evidence Sides

**Side A: the null supports H1**

- The 65-group null (p=0.17) is read as support for H1. [src: functional_dark_matter]
- The result is a null: it shows no detectable difference between dark and annotated genes. [src: functional_dark_matter]
- The concept context describes it as a single analysis from one report, tested in the Fitness Browser. [src: functional_dark_matter]

**Side B: the null is not enough**

- A non-significant difference alone does not show that dark genes are functional. [src: truly_dark_genes]
- The truly dark subset is nearly absent from the tested groups. [src: truly_dark_genes]
- So the null may not speak to the genes that remain unknown after modern annotation. [src: truly_dark_genes]

## Possible Reconciliations

- **Hypothesis 1:** The null holds for dark genes that are partly annotatable, and says nothing about truly dark genes. Both reports would then be correct about different gene sets.
- **Hypothesis 2:** The comparison is underpowered, so a real difference could be missed. Absence of significance would then be uninformative in either direction.
- **Hypothesis 3:** Concordance in the tested groups reflects a shared property of genes with orthologs in several organisms. That property would make dark and annotated genes look alike regardless of function.

None of these is established. Each needs testing before either reading is preferred.

## Resolving Work

- **Data:** the 65 ortholog groups, each labelled truly dark or not. **Method:** count how many fall in the truly dark subset. **Question:** is that subset absent, as truly_dark_genes states?
- **Data:** the Fitness Browser ortholog groups that include truly dark genes. **Method:** repeat the dark-versus-annotated concordance comparison on this subset. **Question:** does concordance differ from annotated genes once truly dark genes are properly represented?
- **Data:** the existing 65-group comparison. **Method:** an equivalence test or confidence interval on the concordance difference, in place of a significance test. **Question:** can the data rule out a meaningful difference, or only fail to detect one?
- **Data:** annotated genes matched for ortholog breadth and condition class. **Method:** a matched comparison against the dark set. **Question:** does concordance reflect gene function or ortholog presence?
- **Data:** the KBase Data Lakehouse tables holding both reports' gene classifications. **Method:** cross-tabulate the two classifications. **Question:** how much do the two definitions of dark genes overlap?
