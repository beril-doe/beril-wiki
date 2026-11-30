---
type: "Research direction"
description: "Does lineage novelty of NEON soil MAGs rise with pH because of true novelty or because GTDB references are sparse for alkaline soils?"
hypothesis: "The pH-novelty trend mostly reflects reference sparsity, so it will weaken when novelty is measured against an expanded reference set and when matched for genome quality."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "GTDB-Tk and biosample tables are in the catalog, but ANI to SPIRE genomes must be computed."
databases: ["nmdc.metadata", "nmdc.results", "refdata.spire"]
tables: ["nmdc.results.gtdbtk_bacterial_summary", "nmdc.metadata.biosample_set", "refdata.spire.genome_metadata"]
findings: ["neon_mag_functional_discovery--3778a969", "neon_mag_functional_discovery--3849de7c"]
conflicts: []
papers: ["25909973", "33169036"]
builds_on: ["findings/neon_mag_functional_discovery--3778a969", "findings/neon_mag_functional_discovery--3849de7c"]
projects: ["neon_mag_functional_discovery"]
topics: ["data-infrastructure-provenance-and-research-practice"]
---
# Is high MAG novelty in alkaline soils real biology or a reference-database coverage gap?

Does lineage novelty of NEON soil MAGs rise with pH because of true novelty or because GTDB references are sparse for alkaline soils?

## Hypothesis

The pH-novelty trend mostly reflects reference sparsity, so it will weaken when novelty is measured against an expanded reference set and when matched for genome quality.

## Why it matters

It would show whether acidic-soil novelty priors hold and how reference bias distorts novelty claims.

## How to test it

Using GTDB-Tk summaries for NEON soil MAGs and NMDC biosample pH, compare novelty (ANI and alignment fraction to nearest reference) against pH. Add SPIRE genomes as extra references and test whether the slope shrinks. Check quality-matched subsets.

## What would support or refute it

Support: slope drops sharply with more references. Refute: slope remains with SPIRE references, favouring real novelty.

## Data

Approach: lakehouse analysis. Readiness: needs compute. GTDB-Tk and biosample tables are in the catalog, but ANI to SPIRE genomes must be computed.

## Builds on

- Finding: [[findings/neon_mag_functional_discovery--3778a969|Soil MAG novelty rises with pH, opposite the acidic-soil prior]] (Insufficient literature evidence)
- Finding: [[findings/neon_mag_functional_discovery--3849de7c|Field MAGs carry hundreds of accessory KOs absent from cultured relatives]] (Insufficient literature evidence)

## Closest published work

- [PMID 25909973](https://pubmed.ncbi.nlm.nih.gov/25909973/) Non-symbiotic Bradyrhizobium ecotypes dominate North American forest soils.
- [PMID 33169036](https://pubmed.ncbi.nlm.nih.gov/33169036/) A genomic catalog of Earth's microbiomes.
