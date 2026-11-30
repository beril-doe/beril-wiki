---
type: "Research direction"
description: "Desulfovibrio vulgaris alone among seven organisms lacks a complete serine pathway call. Is it a true auxotroph that saves energy by relying on available serine, or does it use a divergent enzyme set that GapMind misses?"
hypothesis: "D. vulgaris has a non-canonical serine route, so its growth without serine persists and its fitness data implicate genes outside the canonical pathway."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "Annotation and fitness queries use catalog tables, but the serine-omission growth test is a new measurement."
databases: ["kbase.ke_pangenome", "kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.gene", "kescience.fitnessbrowser.seedannotation", "kbase.ke_pangenome.gapmind_pathways"]
findings: ["essential_metabolome--b2b186cc", "essential_metabolome--04b688de", "essential_metabolome--be48dd15"]
conflicts: []
papers: ["15077118", "32576650", "29769716", "24910088"]
builds_on: ["findings/essential_metabolome--b2b186cc", "findings/essential_metabolome--04b688de", "findings/essential_metabolome--be48dd15"]
projects: ["essential_metabolome"]
topics: ["metabolic-models-and-pathway-level-evidence"]
---
# Is apparent serine auxotrophy in Desulfovibrio vulgaris genomic economy or a missed divergent pathway?

Desulfovibrio vulgaris alone among seven organisms lacks a complete serine pathway call. Is it a true auxotroph that saves energy by relying on available serine, or does it use a divergent enzyme set that GapMind misses?

## Hypothesis

D. vulgaris has a non-canonical serine route, so its growth without serine persists and its fitness data implicate genes outside the canonical pathway.

## Why it matters

It would tell whether amino acid prototrophy can be called as ancestral from annotation alone. It would also set how far annotation-based auxotrophy calls can be trusted.

## How to test it

Grow D. vulgaris Hildenborough in defined medium with and without serine. Check Fitness Browser data for genes whose loss impairs growth without serine and compare with lower-confidence GapMind steps and serine hydroxymethyltransferase or glycine routes. Compare serine-gap frequency across GTDB species in related Desulfovibrio clades.

## What would support or refute it

Support for a hidden pathway: growth without serine, plus fitness genes outside the canonical route. Support for economy: no growth without serine and no compensating genes. Mixed results would leave the ancestral-prototrophy claim open.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. Annotation and fitness queries use catalog tables, but the serine-omission growth test is a new measurement.

## Builds on

- Finding: [[findings/essential_metabolome--b2b186cc|Genomic economy may explain apparent serine auxotrophy in Desulfovibrio vulgaris]] (Candidate novel)
- Finding: [[findings/essential_metabolome--04b688de|Desulfovibrio vulgaris alone lacks a complete serine biosynthesis pathway]] (Insufficient literature evidence)
- Finding: [[findings/essential_metabolome--be48dd15|Amino acid prototrophy may be the ancestral state in free-living bacteria]] (Candidate novel)

## Closest published work

- [PMID 15077118](https://pubmed.ncbi.nlm.nih.gov/15077118/) The genome sequence of the anaerobic, sulfate-reducing bacterium Desulfovibrio vulgaris Hildenborough.
- [PMID 32576650](https://pubmed.ncbi.nlm.nih.gov/32576650/) GapMind: Automated Annotation of Amino Acid Biosynthesis.
- [PMID 29769716](https://pubmed.ncbi.nlm.nih.gov/29769716/) Mutant phenotypes for thousands of bacterial genes of unknown function.
- [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/) Less is more: selective advantages can explain the prevalent loss of biosynthetic genes in bacteria.

24910088 argues biosynthetic gene loss can be advantageous and 32576650 supplies the annotation tool; neither tests serine loss in D. vulgaris.
