---
type: "Research direction"
description: "Does the carbon-source-specific need for Complex I and ACIAD3522 in ADP1 follow NADH flux, with NDH-2 compensating, rather than any transcriptional switch?"
hypothesis: "An NDH-2 deletion will cause a growth defect on substrates where Complex I is dispensable, and Complex I need will track measured NADH/NAD+ ratio across carbon sources, not the theoretical NADH yield per carbon."
approach: "experiment"
readiness: "needs new measurements"
readiness_basis: "The catalog showed no growth data for NDH-2 deletions or NADH measurements; these need new strains and assays."
databases: ["kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.ortholog", "kescience.fitnessbrowser.gene"]
findings: ["respiratory_chain_wiring--29e88a09", "respiratory_chain_wiring--4e28db67", "respiratory_chain_wiring--6d65c6de", "respiratory_chain_wiring--d117b49e", "aromatic_catabolism_network--3a51f6c6", "aromatic_catabolism_network--7d6bd2aa"]
conflicts: ["conflict--condition-dependent-respiratory-chain-configuration--7a23447a"]
papers: ["18319726", "25374488"]
builds_on: ["findings/respiratory_chain_wiring--29e88a09", "findings/respiratory_chain_wiring--4e28db67", "findings/respiratory_chain_wiring--6d65c6de", "findings/respiratory_chain_wiring--d117b49e", "findings/aromatic_catabolism_network--3a51f6c6", "findings/aromatic_catabolism_network--7d6bd2aa", "conflicts/conflict--condition-dependent-respiratory-chain-configuration--7a23447a"]
projects: ["aromatic_catabolism_network", "respiratory_chain_wiring"]
topics: ["gene-fitness-landscapes-and-cofitness-modules"]
---
# Is Acinetobacter ADP1 respiratory wiring set by NADH flux rather than transcriptional switching?

Does the carbon-source-specific need for Complex I and ACIAD3522 in ADP1 follow NADH flux, with NDH-2 compensating, rather than any transcriptional switch?

## Hypothesis

An NDH-2 deletion will cause a growth defect on substrates where Complex I is dispensable, and Complex I need will track measured NADH/NAD+ ratio across carbon sources, not the theoretical NADH yield per carbon.

## Why it matters

The quinate result, where Complex I is most needed on the lowest-NADH-yield substrate, contradicts a simple yield model. Settling it shows whether respiratory wiring is passive and flux-based, with consequences for metabolic models that predict no Complex I essentiality.

## How to test it

Build ADP1 NDH-2 deletion and double deletions with Complex I, and measure growth on quinate, glucose, acetate and succinate. Measure the NADH/NAD+ ratio on each substrate. Assay NADH-linked quinone reduction in cell extracts for ACIAD3522 on acetate-grown cells. Compare with Fitness Browser ortholog fitness for Complex I in an organism with and without NDH-2.

## What would support or refute it

Support: NDH-2 loss sensitizes growth where Complex I is dispensable, and Complex I need rises with NADH/NAD+ ratio. Refute: no NDH-2 effect, or Complex I need unrelated to the ratio, pointing to regulation or other roles.

## Data

Approach: experiment. Readiness: needs new measurements. The catalog showed no growth data for NDH-2 deletions or NADH measurements; these need new strains and assays.

## Builds on

- Finding: [[findings/respiratory_chain_wiring--29e88a09|Respiratory wiring appears passive and flux-based, not a transcriptional switch]] (Candidate novel)
- Finding: [[findings/respiratory_chain_wiring--4e28db67|Complex I is most needed on the lowest-NADH-yield substrate]] (Candidate novel)
- Finding: [[findings/respiratory_chain_wiring--6d65c6de|ADP1 uses qualitatively different respiratory configurations on different carbon sources]] (Candidate novel)
- Finding: [[findings/respiratory_chain_wiring--d117b49e|ACIAD3522 is lethal on acetate, dispensable on quinate and glucose]] (Candidate novel)
- Finding: [[findings/aromatic_catabolism_network--3a51f6c6|Complex I defects are largest on non-aromatic high-NADH substrates]] (Candidate novel)
- Finding: [[findings/aromatic_catabolism_network--7d6bd2aa|FBA predicts no Complex I essentiality despite higher flux]] (Candidate novel)
- Conflict: [[conflicts/conflict--condition-dependent-respiratory-chain-configuration--7a23447a|Quinate Complex I Dependency: Respiratory Architecture With NDH-2 Compensation, or an Untested Proposal?]]

## Closest published work

- [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/) A complete collection of single-gene deletion mutants of Acinetobacter baylyi ADP1.
- [PMID 25374488](https://pubmed.ncbi.nlm.nih.gov/25374488/) Novel metabolic features in Acinetobacter baylyi ADP1 revealed by a multiomics approach.

18319726 and 25374488 describe the ADP1 deletion collection and multiomic shift to quinate, but neither tests flux-based wiring or NDH-2 compensation.
