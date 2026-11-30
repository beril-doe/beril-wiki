---
type: "Research direction"
description: "When labile carbon is added with lignin, are the dominant Acinetobacter and Aeromonas degrading lignin-derived aromatics, or are they cross-feeding on the by-products of others?"
hypothesis: "Acinetobacter and Aeromonas enriched under lignin plus labile carbon grow poorly on lignin-derived aromatics alone, so they are co-dominant copiotrophs that depend on other members for aromatic breakdown."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "Pathway calls are in the catalog, but isolate growth assays on aromatics are new measurements; the enrichments had 3 replicates per group."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gapmind_pathways", "kbase.ke_pangenome.gtdb_taxonomy_r214v1", "kbase.ke_pangenome.genome"]
findings: ["lignin_community_enrichment--237f0536", "lignin_community_enrichment--aa7c506d", "lignin_community_enrichment--e9004837"]
conflicts: []
papers: ["14614618", "29169786", "41045130", "26042112"]
builds_on: ["findings/lignin_community_enrichment--237f0536", "findings/lignin_community_enrichment--aa7c506d", "findings/lignin_community_enrichment--e9004837"]
projects: ["lignin_community_enrichment"]
topics: ["metabolic-traits-auxotrophy-and-community-dependence"]
---
# Does labile carbon turn lignin enrichments into copiotroph communities that no longer degrade aromatics?

When labile carbon is added with lignin, are the dominant Acinetobacter and Aeromonas degrading lignin-derived aromatics, or are they cross-feeding on the by-products of others?

## Hypothesis

Acinetobacter and Aeromonas enriched under lignin plus labile carbon grow poorly on lignin-derived aromatics alone, so they are co-dominant copiotrophs that depend on other members for aromatic breakdown.

## Why it matters

If true, community composition under mixed carbon cannot be read as degradation capacity. Lignin bioconversion consortia would need to be designed with aromatic specialists protected from labile carbon.

## How to test it

Isolate Acinetobacter, Aeromonas and Pseudomonas from the lignin-only and lignin-plus-labile-carbon enrichments. Grow each alone on lignin-derived aromatics and in pairs, and measure growth and substrate loss. Map the enriched genera to the pangenome for aromatic pathway completeness using GapMind pathway calls.

## What would support or refute it

Support: the Acinetobacter and Aeromonas isolates grow on aromatics only in co-culture, or lack complete aromatic pathways. Refute: they grow well alone on aromatics and carry complete pathways, so labile carbon shifts dominance without changing function.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. Pathway calls are in the catalog, but isolate growth assays on aromatics are new measurements; the enrichments had 3 replicates per group.

## Builds on

- Finding: [[findings/lignin_community_enrichment--237f0536|Labile carbon shifts lignin communities toward Acinetobacter and Aeromonas]] (Candidate novel)
- Finding: [[findings/lignin_community_enrichment--aa7c506d|One lignin passage turns the bacterial community over almost completely]] (Insufficient literature evidence)
- Finding: [[findings/lignin_community_enrichment--e9004837|Earlier enrichment history explains most later bacterial community variance]] (Candidate novel)

## Closest published work

- [PMID 14614618](https://pubmed.ncbi.nlm.nih.gov/14614618/) Microbial community utilization of recalcitrant and simple carbon compounds: impact of oak-woodland plant communities.
- [PMID 29169786](https://pubmed.ncbi.nlm.nih.gov/29169786/) Characterization of cellulolytic microbial consortium enriched on Napier grass using metagenomic approaches.
- [PMID 41045130](https://pubmed.ncbi.nlm.nih.gov/41045130/) Temperature mediates biodiversity and metabolism of culturable lignocellulose-degrading consortia from intertidal wetlands.
- [PMID 26042112](https://pubmed.ncbi.nlm.nih.gov/26042112/) Two decades of warming increases diversity of a potentially lignolytic bacterial community.

Papers 14614618 and 29169786 describe carbon use and lignocellulose consortia, but do not test whether taxa favoured by labile carbon can use aromatics alone.
