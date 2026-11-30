---
type: "Research direction"
description: "Does NDH-2 compensate for Complex I on glucose and lactate, or is Complex I need set by carbon-source NADH flux?"
hypothesis: "With ortholog-based NDH-2 calls, NDH-2 presence does not predict Complex I dispensability on any substrate, and Complex I need tracks NADH flux instead."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "Annotation analysis can start from catalog tables, but the ADP1 NDH-2 growth data and NADH ratios do not exist yet."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.keggmember", "kescience.fitnessbrowser.besthitkegg", "kescience.fitnessbrowser.gene", "kbase.ke_pangenome.eggnog_mapper_annotations", "kbase.ke_pangenome.gene_cluster"]
findings: ["respiratory_chain_wiring--9b5eb386", "respiratory_chain_wiring--29e88a09", "respiratory_chain_wiring--4e28db67", "respiratory_chain_wiring--6d65c6de"]
conflicts: ["conflict--substrate-dependent-complex-i-requirement-and-ndh-2-compensation--4ee2cef5"]
papers: ["18319726", "25374488"]
builds_on: ["findings/respiratory_chain_wiring--9b5eb386", "findings/respiratory_chain_wiring--29e88a09", "findings/respiratory_chain_wiring--4e28db67", "findings/respiratory_chain_wiring--6d65c6de", "conflicts/conflict--substrate-dependent-complex-i-requirement-and-ndh-2-compensation--4ee2cef5"]
projects: ["aromatic_catabolism_network", "respiratory_chain_wiring"]
topics: ["gene-essentiality-and-perturbation-assay-validity"]
---
# Does NDH-2 presence predict Complex I dispensability once misannotation is removed?

Does NDH-2 compensate for Complex I on glucose and lactate, or is Complex I need set by carbon-source NADH flux?

## Hypothesis

With ortholog-based NDH-2 calls, NDH-2 presence does not predict Complex I dispensability on any substrate, and Complex I need tracks NADH flux instead.

## Why it matters

It decides whether NDH-2 presence can predict which substrates need Complex I. It would also test whether ADP1's flux-based wiring holds beyond one organism.

## How to test it

Call NDH-2 (K03885) and Complex I (K00330-K00343) with annotation tables across Fitness Browser organisms and pangenome species. Compare Complex I fitness on each substrate with NDH-2 presence, including organisms that lack NDH-2. In ADP1, delete the NDH-2 genes and compare growth on quinate, glucose and acetate. Measure NADH/NAD+ ratios per carbon source.

## What would support or refute it

Support: no link between NDH-2 and Complex I fitness per substrate, and ratios track the flux ranking. Refute: organisms lacking NDH-2 show clearly larger Complex I deficits on glucose or lactate, or the ADP1 NDH-2 deletion changes Complex I need.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. Annotation analysis can start from catalog tables, but the ADP1 NDH-2 growth data and NADH ratios do not exist yet.

## Builds on

- Finding: [[findings/respiratory_chain_wiring--9b5eb386|NDH-2 presence does not predict Complex I dispensability on aromatics]] (Insufficient literature evidence)
- Finding: [[findings/respiratory_chain_wiring--29e88a09|Respiratory wiring appears passive and flux-based, not a transcriptional switch]] (Candidate novel)
- Finding: [[findings/respiratory_chain_wiring--4e28db67|Complex I is most needed on the lowest-NADH-yield substrate]] (Candidate novel)
- Finding: [[findings/respiratory_chain_wiring--6d65c6de|ADP1 uses qualitatively different respiratory configurations on different carbon sources]] (Candidate novel)
- Conflict: [[conflicts/conflict--substrate-dependent-complex-i-requirement-and-ndh-2-compensation--4ee2cef5|Does NDH-2 compensate for Complex I on glucose and lactate, or not?]]

## Closest published work

- [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/) A complete collection of single-gene deletion mutants of Acinetobacter baylyi ADP1.
- [PMID 25374488](https://pubmed.ncbi.nlm.nih.gov/25374488/) Novel metabolic features in Acinetobacter baylyi ADP1 revealed by a multiomics approach.

PMIDs 18319726 and 25374488 phenotype ADP1 on several carbon sources but do not address respiratory dehydrogenase wiring or NDH-2 compensation.
