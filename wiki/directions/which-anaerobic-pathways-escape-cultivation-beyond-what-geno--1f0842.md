---
type: "Research direction"
description: "Cultured Oak Ridge isolates lack Wood-Ljungdahl markers and dsrAB relative to subsurface MAGs, yet aprAB shows no difference and NiFe-hydrogenase is enriched in culture. Which of these gaps remain after genome size and taxonomy are matched?"
hypothesis: "After matching cultured genomes and MAGs on genome size and phylum, Wood-Ljungdahl and dsrAB depletion persist while aerobic respiration enrichment disappears. The NiFe-hydrogenase enrichment will reverse once KOs are split by hydrogenase group."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Genome-level KO and pathway tables appear in the catalog; stratified tests need new computation."
databases: ["enigma.genome_depot_enigma", "kbase.ke_pangenome"]
tables: ["enigma.genome_depot_enigma.browser_protein_kegg_orthologs", "enigma.genome_depot_enigma.browser_genome", "kbase.ke_pangenome.gapmind_pathways", "kbase.ke_pangenome.gtdb_taxonomy_r214v1"]
findings: ["oak_ridge_cultivation_gap--37f120d2", "oak_ridge_cultivation_gap--5b9b603e", "oak_ridge_cultivation_gap--baa1a885", "oak_ridge_cultivation_gap--0d068908", "oak_ridge_cultivation_gap--0f40c24a"]
conflicts: []
papers: ["22303444", "32655506", "28396823", "38902796", "40815474"]
builds_on: ["findings/oak_ridge_cultivation_gap--37f120d2", "findings/oak_ridge_cultivation_gap--5b9b603e", "findings/oak_ridge_cultivation_gap--baa1a885", "findings/oak_ridge_cultivation_gap--0d068908", "findings/oak_ridge_cultivation_gap--0f40c24a"]
projects: ["oak_ridge_cultivation_gap"]
topics: ["subsurface-and-soil-community-ecology"]
---
# Which anaerobic pathways escape cultivation beyond what genome size explains?

Cultured Oak Ridge isolates lack Wood-Ljungdahl markers and dsrAB relative to subsurface MAGs, yet aprAB shows no difference and NiFe-hydrogenase is enriched in culture. Which of these gaps remain after genome size and taxonomy are matched?

## Hypothesis

After matching cultured genomes and MAGs on genome size and phylum, Wood-Ljungdahl and dsrAB depletion persist while aerobic respiration enrichment disappears. The NiFe-hydrogenase enrichment will reverse once KOs are split by hydrogenase group.

## Why it matters

It would separate true cultivation blind spots, such as obligate anaerobic lifestyles, from size artefacts. That would tell isolation efforts which metabolisms need new media.

## How to test it

Compare 3,102 ENIGMA Genome Depot isolates with the 2,279 subsurface MAGs by KO prevalence within genome-size bins and phylum strata. Use GapMind pathway scores as an independent pathway-level readout. Split hydrogenase KOs by group using protein annotations.

## What would support or refute it

Support: Wood-Ljungdahl and dsrAB gaps stay within strata and aprAB stays null. Refute: all gaps shrink to near zero within size-matched strata. MAG incompleteness (mean 78.7%) can mimic depletion, so completeness is a covariate.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Genome-level KO and pathway tables appear in the catalog; stratified tests need new computation.

## Builds on

- Finding: [[findings/oak_ridge_cultivation_gap--37f120d2|Wood-Ljungdahl markers are depleted in cultured genomes relative to subsurface MAGs]] (Candidate novel)
- Finding: [[findings/oak_ridge_cultivation_gap--5b9b603e|Sulfate-reduction aprAB shows no significant prevalence difference]] (Candidate novel)
- Finding: [[findings/oak_ridge_cultivation_gap--baa1a885|NiFe-hydrogenase was cultured-enriched, contrary to predicted depletion]] (Candidate novel)
- Finding: [[findings/oak_ridge_cultivation_gap--0d068908|Aerobic respiration markers are strongly enriched in cultured genomes]] (Insufficient literature evidence)
- Finding: [[findings/oak_ridge_cultivation_gap--0f40c24a|Most KOs differ in prevalence between cultured isolates and subsurface MAGs]] (Insufficient literature evidence)

## Closest published work

- [PMID 22303444](https://pubmed.ncbi.nlm.nih.gov/22303444/) A deeply branching thermophilic bacterium with an ancient acetyl-CoA pathway dominates a subsurface ecosystem.
- [PMID 32655506](https://pubmed.ncbi.nlm.nih.gov/32655506/) Single-Cell Genomics of Novel Actinobacteria With the Wood-Ljungdahl Pathway Discovered in a Serpentinizing System.
- [PMID 28396823](https://pubmed.ncbi.nlm.nih.gov/28396823/) Genomic comparisons of a bacterial lineage that inhabits both marine and terrestrial deep subsurface systems.
- [PMID 38902796](https://pubmed.ncbi.nlm.nih.gov/38902796/) Genome streamlining in Parcubacteria transitioning from soil to groundwater.
- [PMID 40815474](https://pubmed.ncbi.nlm.nih.gov/40815474/) Genetic exchange shapes ultra-small Patescibacteria metabolic capacities in the terrestrial subsurface.

22303444 and 32655506 describe Wood-Ljungdahl in single uncultivated lineages, and 38902796 links genome size to habitat; none compares cultured genomes with MAGs after size and taxonomy matching.
