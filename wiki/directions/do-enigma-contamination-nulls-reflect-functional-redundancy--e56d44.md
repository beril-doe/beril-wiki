---
type: "Research direction"
description: "Metal-linked gene content appears in isolates and soils, but ENIGMA community tests show no robust contamination shift in stress potential, apart from a coverage-dependent defense signal. Is that null real redundancy or an artefact of genus-level mapping?"
hypothesis: "Using species-level gene content from pangenomes for the mapped genera will reveal a contamination-linked shift in metal-resistance and defense genes that broad COG fractions hid. If the null is real, finer gene sets will also show none."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Pangenome annotation tables are in the catalog; the Oak Ridge abundance and contamination tables were not shown, so they need locating."
databases: ["enigma.coral", "kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.gene_cluster", "kbase.ke_pangenome.bakta_annotations", "kbase.ke_pangenome.gtdb_taxonomy_r214v1", "kbase.ke_pangenome.genome"]
findings: ["enigma_contamination_functional_potential--606b2ef6", "enigma_contamination_functional_potential--c3c42952", "enigma_contamination_functional_potential--394f18d0", "enigma_contamination_functional_potential--3a0aaf98", "soil_metal_functional_genomics--0fa4f389"]
conflicts: ["conflict--contamination-and-metal-gradients-as-drivers-of-community-functional-potential--fe822885", "conflict--contamination-and-metal-gradients-as-drivers-of-community-functional-potential--a39d0c33"]
papers: ["26583008", "40296156", "30523276", "38800128", "37105465"]
builds_on: ["findings/enigma_contamination_functional_potential--606b2ef6", "findings/enigma_contamination_functional_potential--c3c42952", "findings/enigma_contamination_functional_potential--394f18d0", "findings/enigma_contamination_functional_potential--3a0aaf98", "findings/soil_metal_functional_genomics--0fa4f389", "conflicts/conflict--contamination-and-metal-gradients-as-drivers-of-community-functional-potential--fe822885", "conflicts/conflict--contamination-and-metal-gradients-as-drivers-of-community-functional-potential--a39d0c33"]
projects: ["bacdive_metal_validation", "enigma_contamination_functional_potential", "soil_metal_functional_genomics"]
topics: ["subsurface-and-soil-community-ecology"]
---
# Do ENIGMA contamination nulls reflect functional redundancy or genus-level blurring?

Metal-linked gene content appears in isolates and soils, but ENIGMA community tests show no robust contamination shift in stress potential, apart from a coverage-dependent defense signal. Is that null real redundancy or an artefact of genus-level mapping?

## Hypothesis

Using species-level gene content from pangenomes for the mapped genera will reveal a contamination-linked shift in metal-resistance and defense genes that broad COG fractions hid. If the null is real, finer gene sets will also show none.

## Why it matters

It would show whether contaminated aquifers truly turn over taxa without changing functional potential, or whether the tools are too coarse. That decides how much weight isolate and soil metal signals carry for groundwater.

## How to test it

For the 530 mapped genera (150 with a unique clade), build gene-level resistance and defense profiles from pangenome annotations. Weight them by Oak Ridge abundance and test against uranium-only and combined contamination indices. Compare restriction to the 150 unique-clade genera, and repeat with coverage as a covariate.

## What would support or refute it

Support: gene-level profiles track contamination while COG fractions do not. Refute: gene-level results are also null. The 862 of 1,392 unmapped genera may bias either result, so test mapped-genus subsets.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Pangenome annotation tables are in the catalog; the Oak Ridge abundance and contamination tables were not shown, so they need locating.

## Builds on

- Finding: [[findings/enigma_contamination_functional_potential--606b2ef6|Confirmatory nulls hold across all contamination-index variants, including uranium-only]] (Candidate novel)
- Finding: [[findings/enigma_contamination_functional_potential--c3c42952|Contamination gradient does not robustly shift inferred stress functional potential]] (Insufficient literature evidence)
- Finding: [[findings/enigma_contamination_functional_potential--394f18d0|Coverage-adjusted defense association is positive and survives FDR in relaxed mode]] (Insufficient literature evidence)
- Finding: [[findings/enigma_contamination_functional_potential--3a0aaf98|Most ENIGMA genera lack a unique clade mapping]] (Insufficient literature evidence)
- Finding: [[findings/soil_metal_functional_genomics--0fa4f389|Many soil COG-metal associations are significant across nine metals]] (Insufficient literature evidence)
- Conflict: [[conflicts/conflict--contamination-and-metal-gradients-as-drivers-of-community-functional-potential--fe822885|Metal-Linked Gene Content in Isolates and Soil Versus Null Community Tests in ENIGMA]]
- Conflict: [[conflicts/conflict--contamination-and-metal-gradients-as-drivers-of-community-functional-potential--a39d0c33|Coverage-adjusted defense signal in ENIGMA communities: nominally significant or attenuated under global FDR?]]

## Closest published work

- [PMID 26583008](https://pubmed.ncbi.nlm.nih.gov/26583008/) Comparative metagenomics reveals impact of contaminants on groundwater microbiomes.
- [PMID 40296156](https://pubmed.ncbi.nlm.nih.gov/40296156/) Modest functional diversity decline and pronounced composition shifts of microbial communities in a mixed waste-contaminated aquifer.
- [PMID 30523276](https://pubmed.ncbi.nlm.nih.gov/30523276/) The selective pressures on the microbial community in a metal-contaminated aquifer.
- [PMID 38800128](https://pubmed.ncbi.nlm.nih.gov/38800128/) Mixed waste contamination selects for a mobile genetic element population enriched in multiple heavy metal resistance genes.
- [PMID 37105465](https://pubmed.ncbi.nlm.nih.gov/37105465/) Copper and cadmium co-contamination affects soil bacterial taxonomic and functional attributes in paddy soils.

26583008 and 40296156 report contamination effects on Oak Ridge community and functional composition; this direction tests whether finer gene-level resolution changes the null.
