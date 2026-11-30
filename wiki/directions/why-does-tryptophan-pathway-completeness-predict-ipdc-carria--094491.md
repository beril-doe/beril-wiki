---
type: "Research direction"
description: "Across species, tryptophan completeness associates with ipdC (auxin synthesis), but within soil and rhizosphere species it reverses, while nifH shows no link to ipdC. What explains the reversal?"
hypothesis: "In soil species, ipdC carriage is tied to tryptophan uptake or scavenging from root exudates, not to biosynthetic completeness, so the reversal reflects tryptophan-incomplete species importing it."
approach: "lakehouse analysis"
readiness: "data in the lakehouse"
readiness_basis: "Tryptophan GapMind calls, annotations and environment metadata appear in the catalog for the species set."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gapmind_pathways", "kbase.ke_pangenome.eggnog_mapper_annotations", "kbase.ke_pangenome.gtdb_species_clade", "kbase.ke_pangenome.ncbi_env"]
findings: ["pgp_pangenome_ecology--e6a258a2", "pgp_pangenome_ecology--7e9e60f9", "pgp_pangenome_ecology--5c6dd1c3"]
conflicts: []
papers: ["18757531", "40130845", "38743630", "24905353"]
builds_on: ["findings/pgp_pangenome_ecology--e6a258a2", "findings/pgp_pangenome_ecology--7e9e60f9", "findings/pgp_pangenome_ecology--5c6dd1c3"]
projects: ["pgp_pangenome_ecology"]
topics: ["metabolic-models-and-pathway-level-evidence"]
---
# Why does tryptophan pathway completeness predict ipdC carriage in general but reverse in soil species?

Across species, tryptophan completeness associates with ipdC (auxin synthesis), but within soil and rhizosphere species it reverses, while nifH shows no link to ipdC. What explains the reversal?

## Hypothesis

In soil species, ipdC carriage is tied to tryptophan uptake or scavenging from root exudates, not to biosynthetic completeness, so the reversal reflects tryptophan-incomplete species importing it.

## Why it matters

It would show that plant-growth-promotion traits follow nutrient acquisition strategy rather than metabolic self-sufficiency, informing inoculant choice.

## How to test it

Within soil and rhizosphere species, test ipdC carriage against tryptophan transporter and tryptophan-degradation genes, after controlling for genus. Use pangenome gene clusters and GapMind tryptophan calls, and repeat in genus-stratified subsets to check that the reversal is not driven by one lineage. Treat the low ipdC prevalence as a power limit.

## What would support or refute it

Support: ipdC carriage tracks uptake genes in tryptophan-incomplete soil species. Refutation: the reversal disappears under genus stratification or no uptake-gene association exists.

## Data

Approach: lakehouse analysis. Readiness: data in the lakehouse. Tryptophan GapMind calls, annotations and environment metadata appear in the catalog for the species set.

## Builds on

- Finding: [[findings/pgp_pangenome_ecology--e6a258a2|Tryptophan-ipdC association reverses within soil species]] (Candidate novel)
- Finding: [[findings/pgp_pangenome_ecology--7e9e60f9|nifH shows no association with ipdC]] (Candidate novel)
- Finding: [[findings/pgp_pangenome_ecology--5c6dd1c3|acdS is strongly enriched in soil and rhizosphere species]] (Candidate novel)

## Closest published work

- [PMID 18757531](https://pubmed.ncbi.nlm.nih.gov/18757531/) Aromatic amino acid-dependent expression of indole-3-pyruvate decarboxylase is regulated by TyrR in Enterobacter cloacae UW5.
- [PMID 40130845](https://pubmed.ncbi.nlm.nih.gov/40130845/) Indole-3-acetic acid (IAA) protects Azospirillum brasilense from indole-induced stress.
- [PMID 38743630](https://pubmed.ncbi.nlm.nih.gov/38743630/) Bacterial lifestyle shapes pangenomes.
- [PMID 24905353](https://pubmed.ncbi.nlm.nih.gov/24905353/) New insights into 1-aminocyclopropane-1-carboxylate (ACC) deaminase phylogeny, evolution and ecological significance.

18757531 shows tryptophan induces ipdC in one strain via TyrR; this direction tests the species-level pattern and its soil reversal.
