---
type: "Research direction"
description: "Is the enrichment of flagellar motility genes among cofitness partners of antibiotic-resistance genes specific to resistance, or does it arise because both gene sets are dispensable under standard lab conditions?"
hypothesis: "If enrichment reflects shared dispensability, matching genes on mean fitness will remove it, and flagellar cofitness with resistance genes will not rise under antibiotic conditions relative to other conditions."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows Fitness Browser experiment and gene tables; the cofitness values and matched permutations must be computed, and the catalog did not show a precomputed cofitness table."
databases: ["kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.organism"]
findings: ["amr_cofitness_networks--5e805dd1", "amr_cofitness_networks--7d0cfcd7", "amr_cofitness_networks--ca058750"]
conflicts: []
papers: ["31501286", "28542589", "29769716", "23499305", "21645016"]
builds_on: ["findings/amr_cofitness_networks--5e805dd1", "findings/amr_cofitness_networks--7d0cfcd7", "findings/amr_cofitness_networks--ca058750"]
projects: ["amr_cofitness_networks"]
topics: ["gene-fitness-landscapes-and-cofitness-modules"]
---
# Do flagellar genes join antibiotic-resistance support networks only because both are dispensable in the lab?

Is the enrichment of flagellar motility genes among cofitness partners of antibiotic-resistance genes specific to resistance, or does it arise because both gene sets are dispensable under standard lab conditions?

## Hypothesis

If enrichment reflects shared dispensability, matching genes on mean fitness will remove it, and flagellar cofitness with resistance genes will not rise under antibiotic conditions relative to other conditions.

## Why it matters

It would show whether cofitness networks reveal real functional coupling between resistance and motility, as seen in Salmonella regulators, or only a lab-condition artifact, which determines how such networks are read.

## How to test it

In the Fitness Browser, for the organisms with flagellar enrichment, rebuild resistance-gene support networks. Compare them with a permutation null of genes matched on mean fitness, and with equally dispensable phage-defense or secondary-metabolite genes. Recompute cofitness separately on antibiotic experiments and on all others. Summarize flagellar knockout mean fitness across experiments to check the dispensability premise.

## What would support or refute it

Support: flagellar enrichment persists against the fitness-matched null and rises under antibiotic experiments. Refute: enrichment vanishes after matching, or appears equally for other dispensable gene classes.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows Fitness Browser experiment and gene tables; the cofitness values and matched permutations must be computed, and the catalog did not show a precomputed cofitness table.

## Builds on

- Finding: [[findings/amr_cofitness_networks--5e805dd1|Flagellar motility GO terms enriched in AMR support networks across organisms]] (Candidate novel)
- Finding: [[findings/amr_cofitness_networks--7d0cfcd7|Organism identity shapes AMR support networks more than resistance mechanism]] (Candidate novel)
- Finding: [[findings/amr_cofitness_networks--ca058750|Support-network size does not track AMR gene fitness cost]] (Candidate novel)

## Closest published work

- [PMID 31501286](https://pubmed.ncbi.nlm.nih.gov/31501286/) Multidrug Resistance Regulators MarA, SoxS, Rob, and RamA Repress Flagellar Gene Expression and Motility in Salmonella enterica Serovar Typhimurium.
- [PMID 28542589](https://pubmed.ncbi.nlm.nih.gov/28542589/) Validating regulatory predictions from diverse bacteria with mutant fitness data.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 23499305](https://pubmed.ncbi.nlm.nih.gov/23499305/) Intrinsic antibiotic resistance: mechanisms, origins, challenges and solutions.
- [PMID 21645016](https://pubmed.ncbi.nlm.nih.gov/21645016/) Metabolic regulation of antibiotic resistance.

31501286 links resistance regulators to flagellar repression in Salmonella and 28542589 and 29769716 supply the fitness methods, but none tests whether network-level flagellar enrichment survives a dispensability control.
