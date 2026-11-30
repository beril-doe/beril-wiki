---
type: "Research direction"
description: "Why is the link between nearby prophages and accessory resistance genes absent or reversed at very short distances but stronger at broader windows?"
hypothesis: "Resistance genes immediately adjacent to prophages are mostly intrinsic or domesticated and stay conserved, while genes a few to tens of genes away sit in mobile islands that are accessory. Defining proximity by predicted mobile-element boundaries rather than gene counts should remove the reversal."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows AMR and mobilome tables, but gene-coordinate columns for the pangenome side were not shown, so the join needs checking and compute."
databases: ["kbase.ke_pangenome", "kescience.mgnify"]
tables: ["kbase.ke_pangenome.bakta_amr", "kescience.mgnify.gene_mobilome", "kescience.mgnify.gene_amr", "kbase.ke_pangenome.gtdb_taxonomy_r214v1"]
findings: ["prophage_amr_comobilization--6abb4f27", "prophage_amr_comobilization--78c6cbde"]
conflicts: ["conflict--horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes--adf411e3"]
papers: ["30453138", "30576310", "26078016", "33980677", "30068738"]
builds_on: ["findings/prophage_amr_comobilization--6abb4f27", "findings/prophage_amr_comobilization--78c6cbde", "conflicts/conflict--horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes--adf411e3"]
projects: ["amr_pangenome_atlas", "amr_strain_variation", "prophage_amr_comobilization"]
topics: ["resistance-defense-systems-and-mobile-elements"]
---
# Does prophage proximity mark mobilized resistance genes only beyond a minimum distance?

Why is the link between nearby prophages and accessory resistance genes absent or reversed at very short distances but stronger at broader windows?

## Hypothesis

Resistance genes immediately adjacent to prophages are mostly intrinsic or domesticated and stay conserved, while genes a few to tens of genes away sit in mobile islands that are accessory. Defining proximity by predicted mobile-element boundaries rather than gene counts should remove the reversal.

## Why it matters

If true, gene-count windows misclassify mobilization, and claims that prophages carry resistance genes need element-boundary evidence.

## How to test it

Using pangenome AMR annotations and gene positions, recompute the association of prophage proximity with accessory status at several distances. Repeat with mobile-element calls from the MGnify mobilome table for MGnify genomes. Split by resistance mechanism and by species, and compare the species-level scaling of AMR breadth with prophage density.

## What would support or refute it

Support: boundary-based proximity gives a consistent positive association at all ranges, with the close-range reversal tied to adjacent conserved genes. Refute: the reversal persists with boundary-based calls, or the density scaling vanishes within families.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows AMR and mobilome tables, but gene-coordinate columns for the pangenome side were not shown, so the join needs checking and compute.

## Builds on

- Finding: [[findings/prophage_amr_comobilization--6abb4f27|Prophage proximity and accessory AMR status reverse at very close range]] (Candidate novel)
- Finding: [[findings/prophage_amr_comobilization--78c6cbde|Tenfold higher prophage density predicts much broader AMR repertoires]] (Candidate novel)
- Conflict: [[conflicts/conflict--horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes--adf411e3|Does Accessory Status Imply Transfer? Intrinsic Integration and Clonal Inheritance Versus Horizontal Acquisition of AMR Genes]]

## Closest published work

- [PMID 30453138](https://pubmed.ncbi.nlm.nih.gov/30453138/) A metagenomic analysis framework for characterization of antibiotic resistomes in river environment: Application to an urban river in Beijing.
- [PMID 30576310](https://pubmed.ncbi.nlm.nih.gov/30576310/) Genetic exchanges are more frequent in bacteria encoding capsules.
- [PMID 26078016](https://pubmed.ncbi.nlm.nih.gov/26078016/) Fluoroquinolone induction of phage-mediated gene transfer in multidrug-resistant Salmonella.
- [PMID 33980677](https://pubmed.ncbi.nlm.nih.gov/33980677/) Staphylococcus epidermidis Phages Transduce Antimicrobial Resistance Plasmids and Mobilize Chromosomal Islands.
- [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Mobile Genetic Elements Associated with Antimicrobial Resistance.

30453138, 30576310 and 26078016 link prophages or phage transduction to resistance genes, but none tests how the association changes with distance.
