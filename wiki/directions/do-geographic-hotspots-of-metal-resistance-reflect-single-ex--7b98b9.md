---
type: "Research direction"
description: "Does the Atacama/Andean metal-resistance hotspot persist when MAGs are weighted by distinct studies?"
hypothesis: "The hotspot is driven by few sampling projects, and after one-study-per-cell weighting its enrichment drops greatly."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows the MAG and biosample tables, but the metal-resistance annotations and study mapping were not shown."
databases: ["nmdc.ncbi_biosamples", "nmdc.results"]
tables: ["nmdc.results.gtdbtk_bacterial_summary", "nmdc.ncbi_biosamples.biosamples_ids"]
findings: ["metal_resistance_global_biogeography--181dc531"]
conflicts: []
papers: ["30523276", "12829273"]
builds_on: ["findings/metal_resistance_global_biogeography--181dc531"]
projects: ["metal_resistance_global_biogeography"]
topics: ["sampling-coverage-and-statistical-confounding"]
---
# Do geographic hotspots of metal resistance reflect single expeditions rather than regional biology?

Does the Atacama/Andean metal-resistance hotspot persist when MAGs are weighted by distinct studies?

## Hypothesis

The hotspot is driven by few sampling projects, and after one-study-per-cell weighting its enrichment drops greatly.

## Why it matters

It would show whether the hotspot is regional biology or a sampling artifact, and guide field sampling.

## How to test it

Join MAG records to sample accessions and study identifiers in the NMDC and NCBI biosample tables. Count distinct studies per hotspot cell, then recompute enrichment with study as a random effect or by leave-one-study-out.

## What would support or refute it

Support: enrichment collapses when the dominant study is removed. Refute: enrichment persists across several independent studies.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows the MAG and biosample tables, but the metal-resistance annotations and study mapping were not shown.

## Builds on

- Finding: [[findings/metal_resistance_global_biogeography--181dc531|Atacama/Andean Chile is the top metal-resistance hotspot]] (Candidate novel)

## Closest published work

- [PMID 30523276](https://pubmed.ncbi.nlm.nih.gov/30523276/) The selective pressures on the microbial community in a metal-contaminated aquifer.
- [PMID 12829273](https://pubmed.ncbi.nlm.nih.gov/12829273/) Efflux-mediated heavy metal resistance in prokaryotes.
