---
type: "Research direction"
description: "At Oak Ridge, Caulobacter is less abundant and Herbaspirillum more abundant at high-uranium sites, while Desulfovibrio shows no link. Do these patterns reflect uranium, or acidity that co-varies with uranium?"
hypothesis: "Caulobacter decline and Herbaspirillum rise follow site pH more than uranium: Caulobacter's global distribution favors less acidic environments, and its link to uranium will weaken once pH is accounted for. Lab metal tolerance will remain a weak predictor of field abundance."
approach: "analysis then experiment"
readiness: "needs compute"
readiness_basis: "MicrobeAtlas tables with sample metadata appear in the catalog, but the Oak Ridge geochemistry covariates and the growth grid are not shown there."
databases: ["arkinlab.microbeatlas", "enigma.coral"]
tables: ["arkinlab.microbeatlas.otu_counts_long", "arkinlab.microbeatlas.enriched_metadata_gee", "arkinlab.microbeatlas.otu_metadata"]
findings: ["lab_field_ecology--7268dc9b", "lab_field_ecology--c4028be7", "lab_field_ecology--94b20be5", "lab_field_ecology--0a8de054", "genotype_to_phenotype_enigma--1a8f4af3"]
conflicts: []
papers: ["30523276", "33471994", "17905881", "17948804", "20729318"]
builds_on: ["findings/lab_field_ecology--7268dc9b", "findings/lab_field_ecology--c4028be7", "findings/lab_field_ecology--94b20be5", "findings/lab_field_ecology--0a8de054", "findings/genotype_to_phenotype_enigma--1a8f4af3"]
projects: ["genotype_to_phenotype_enigma", "lab_field_ecology"]
topics: ["subsurface-and-soil-community-ecology"]
---
# Is the uranium signal in Caulobacter and Herbaspirillum abundance really a pH effect?

At Oak Ridge, Caulobacter is less abundant and Herbaspirillum more abundant at high-uranium sites, while Desulfovibrio shows no link. Do these patterns reflect uranium, or acidity that co-varies with uranium?

## Hypothesis

Caulobacter decline and Herbaspirillum rise follow site pH more than uranium: Caulobacter's global distribution favors less acidic environments, and its link to uranium will weaken once pH is accounted for. Lab metal tolerance will remain a weak predictor of field abundance.

## Why it matters

It would show whether field abundance of metal-tolerant genera can be read as a uranium response or whether acid niche preference is mistaken for metal selection. This affects how lab fitness data are used to explain contaminated aquifers.

## How to test it

Use MicrobeAtlas global samples to place Caulobacter, Brevundimonas, Sphingomonas, Rhodanobacter and Herbaspirillum along pH and temperature. Then redo the Oak Ridge genus-uranium correlations with pH and other measured geochemistry as covariates. Follow with Caulobacter growth in defined medium across a pH-by-uranium grid.

## What would support or refute it

Support: global pH niches match the Oak Ridge direction and the uranium link falls away once pH is controlled. Refute: the uranium link holds at fixed pH or growth falls with uranium at every pH. Genus-level 16S resolution limits any species claim.

## Data

Approach: analysis then experiment. Readiness: needs compute. MicrobeAtlas tables with sample metadata appear in the catalog, but the Oak Ridge geochemistry covariates and the growth grid are not shown there.

## Builds on

- Finding: [[findings/lab_field_ecology--7268dc9b|Caulobacter abundance falls strongly at high-uranium sites]] (Candidate novel)
- Finding: [[findings/lab_field_ecology--c4028be7|Herbaspirillum is enriched at high-uranium sites]] (Candidate novel)
- Finding: [[findings/lab_field_ecology--94b20be5|Desulfovibrio shows no uranium correlation despite ENIGMA model status]] (Candidate novel)
- Finding: [[findings/lab_field_ecology--0a8de054|Lab metal tolerance does not significantly predict field abundance at contaminated sites]] (Extends retrieved work)
- Finding: [[findings/genotype_to_phenotype_enigma--1a8f4af3|Oak Ridge co-occurrence clusters separate along a global pH gradient]] (Insufficient literature evidence)

## Closest published work

- [PMID 30523276](https://pubmed.ncbi.nlm.nih.gov/30523276/) The selective pressures on the microbial community in a metal-contaminated aquifer.
- [PMID 33471994](https://pubmed.ncbi.nlm.nih.gov/33471994/) Influence of Uranium Concentration and pH on U-Phosphate Biomineralization by Caulobacter OR37.
- [PMID 17905881](https://pubmed.ncbi.nlm.nih.gov/17905881/) Caulobacter crescentus as a whole-cell uranium biosensor.
- [PMID 17948804](https://pubmed.ncbi.nlm.nih.gov/17948804/) Inhibition of a U(VI)- and sulfate-reducing consortia by U(VI).
- [PMID 20729318](https://pubmed.ncbi.nlm.nih.gov/20729318/) Significant association between sulfate-reducing bacteria and uranium-reducing microbial communities as revealed by a combined massively parallel sequencing-indicator species approach.

30523276 links Rhodanobacter to uranium in the same aquifer, and 33471994 and 17905881 study Caulobacter and uranium in isolates; none separates uranium from pH for field abundance.
