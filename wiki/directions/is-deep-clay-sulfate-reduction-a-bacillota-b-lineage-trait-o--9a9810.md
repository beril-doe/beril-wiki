---
type: "Research direction"
description: "All 5 deep-clay Bacillota_B isolates carry sulfate-reduction genes versus 4 of 19 soil-baseline relatives, while Wood-Ljungdahl carriage tracks lineage. Is sulfate reduction a habitat-selected accessory trait or a genus-specific trait such as Desulfosporosinus?"
hypothesis: "Sulfate-reduction carriage is explained by genus within Bacillota_B, so deep-clay genomes are mostly Desulfosporosinus-like and soil genera of the same genus carry it too. A habitat effect would remain only if same-genus genomes from other habitats lack it."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Pathway scores, taxonomy and biosample environment tables appear in the catalog; genus-level comparison needs new computation."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gapmind_pathways", "kbase.ke_pangenome.gtdb_taxonomy_r214v1", "kbase.ke_pangenome.genome", "kbase.ke_pangenome.ncbi_env"]
findings: ["clay_confined_subsurface--ef6ee9c9", "clay_confined_subsurface--eb9811c0", "clay_confined_subsurface--76bc0636", "clay_confined_subsurface--7edbee75", "clay_confined_subsurface--0265377f"]
conflicts: ["conflict--iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities--038b1ca6", "conflict--iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities--e94338fa"]
papers: ["27739431", "31852805", "37642485", "33824425", "38780093"]
builds_on: ["findings/clay_confined_subsurface--ef6ee9c9", "findings/clay_confined_subsurface--eb9811c0", "findings/clay_confined_subsurface--76bc0636", "findings/clay_confined_subsurface--7edbee75", "findings/clay_confined_subsurface--0265377f", "conflicts/conflict--iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities--038b1ca6", "conflicts/conflict--iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities--e94338fa"]
projects: ["bacillota_b_subsurface_accessory", "clay_confined_subsurface"]
topics: ["subsurface-and-soil-community-ecology"]
---
# Is deep-clay sulfate reduction a Bacillota_B lineage trait or a habitat adaptation?

All 5 deep-clay Bacillota_B isolates carry sulfate-reduction genes versus 4 of 19 soil-baseline relatives, while Wood-Ljungdahl carriage tracks lineage. Is sulfate reduction a habitat-selected accessory trait or a genus-specific trait such as Desulfosporosinus?

## Hypothesis

Sulfate-reduction carriage is explained by genus within Bacillota_B, so deep-clay genomes are mostly Desulfosporosinus-like and soil genera of the same genus carry it too. A habitat effect would remain only if same-genus genomes from other habitats lack it.

## Why it matters

It would show whether sulfate reduction marks clay adaptation or the lineage that cultivation recovered, which sets how much the porewater-versus-rock-attached reading can lean on this marker after the iron-reduction half was withdrawn.

## How to test it

Using the KBase pangenome, assign Bacillota_B genomes to genera and compare dsrAB-aprAB-sat carriage in the same genera across clay, soil and other habitats using GapMind sulfate scores. Run a genus-level pangenome of the clay isolates to list accessory genes. Add rock-attached MAGs from Mont Terri if available.

## What would support or refute it

Support: carriage is near-uniform within genera across habitats. Refute: same-genus genomes from non-clay sources lack the genes while clay ones carry them. The deep cohort has only 5 Bacillota_B genomes, so only large contrasts can be detected.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Pathway scores, taxonomy and biosample environment tables appear in the catalog; genus-level comparison needs new computation.

## Builds on

- Finding: [[findings/clay_confined_subsurface--ef6ee9c9|Only sulfate reduction survives phylogenetic control within Bacillota_B]] (Candidate novel)
- Finding: [[findings/clay_confined_subsurface--eb9811c0|Wood–Ljungdahl carriage tracks Bacillota_B lineage, not deep-clay habitat]] (Candidate novel)
- Finding: [[findings/clay_confined_subsurface--76bc0636|Deep clay isolates are enriched for sulfate-reduction markers]] (Extends retrieved work)
- Finding: [[findings/clay_confined_subsurface--7edbee75|Corrected iron-reduction comparison shows no significant cohort differences]] (Candidate novel)
- Finding: [[findings/clay_confined_subsurface--0265377f|Cultivation captures the porewater fraction of clay communities]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities--038b1ca6|Shallow Iron-Reduction Enrichment in Clay: Original Analysis Versus Corrected Detector]]
- Conflict: [[conflicts/conflict--iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities--e94338fa|Porewater Headline Kept via Sulfate Reduction While the Iron-Reduction Half Is Withdrawn in Clay Subsurface Communities]]

## Closest published work

- [PMID 27739431](https://pubmed.ncbi.nlm.nih.gov/27739431/) Reconstructing a hydrogen-driven microbial metabolic network in Opalinus Clay rock.
- [PMID 31852805](https://pubmed.ncbi.nlm.nih.gov/31852805/) Stability of Microbial Community Profiles Associated with Compacted Bentonite from the Grimsel Underground Research Laboratory.
- [PMID 37642485](https://pubmed.ncbi.nlm.nih.gov/37642485/) Clay-associated microbial communities and their relevance for a nuclear waste repository in the Opalinus Clay rock formation.
- [PMID 33824425](https://pubmed.ncbi.nlm.nih.gov/33824425/) Evolutionary stasis of a deep subsurface microbial lineage.
- [PMID 38780093](https://pubmed.ncbi.nlm.nih.gov/38780093/) Microbial ecology of the deep terrestrial subsurface.

27739431 and 31852805 report sulfate reducers in clay and bentonite, and 37642485 finds iron reducers predominant in Opalinus Clay; none compares same-genus genomes across habitats.
