---
type: "Research direction"
description: "Is the tendency for communities with more complete amino-acid biosynthesis to have less ambient amino acid a general ecological pattern or an artifact of one study?"
hypothesis: "Negative completeness-to-metabolite relationships reflect leaky, shared amino acid supply (Black Queen) and will persist in additional paired taxonomy and metabolomics studies, including freshwater, after controlling for study and soil properties."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Metabolomics and taxonomy tables are in the catalog, but how many studies have paired data was not shown, and 95% of the current subset comes from one study."
databases: ["kbase.nmdc_arkin", "nmdc.metadata"]
tables: ["kbase.nmdc_arkin.metabolomics_gold", "kbase.nmdc_arkin.kraken_gold", "kbase.nmdc_arkin.centrifuge_gold", "kbase.nmdc_arkin.study_table", "nmdc.metadata.biosample_set"]
findings: ["nmdc_community_metabolic_ecology--ddb1a444", "nmdc_community_metabolic_ecology--33da3819", "nmdc_community_metabolic_ecology--821653f8", "nmdc_community_metabolic_ecology--55f1c6f8"]
conflicts: []
papers: ["35085485", "31316056", "33311510"]
builds_on: ["findings/nmdc_community_metabolic_ecology--ddb1a444", "findings/nmdc_community_metabolic_ecology--33da3819", "findings/nmdc_community_metabolic_ecology--821653f8", "findings/nmdc_community_metabolic_ecology--55f1c6f8"]
projects: ["nmdc_community_metabolic_ecology"]
topics: ["data-infrastructure-provenance-and-research-practice"]
---
# Do Black Queen dynamics make community amino-acid pathway completeness track ambient amino acids across studies?

Is the tendency for communities with more complete amino-acid biosynthesis to have less ambient amino acid a general ecological pattern or an artifact of one study?

## Hypothesis

Negative completeness-to-metabolite relationships reflect leaky, shared amino acid supply (Black Queen) and will persist in additional paired taxonomy and metabolomics studies, including freshwater, after controlling for study and soil properties.

## Why it matters

A replicated pattern would let community genomes predict metabolite exchange and auxotrophy. A failure would show the leucine and arginine signals were cohort-specific.

## How to test it

Using NMDC metabolomics and read-based taxonomy tables, recompute pathway completeness and ambient intensity for each amino acid in every study with paired data. Fit mixed models with study as a random effect and test whether the negative sign holds within studies. Include abiotic fields only where measured.

## What would support or refute it

Support: negative slopes appear within multiple independent studies for most of the 13 pathways. Refute: slopes are near zero or mixed in sign once study is modelled, and arginine remains non-robust as in the soil-only subset.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Metabolomics and taxonomy tables are in the catalog, but how many studies have paired data was not shown, and 95% of the current subset comes from one study.

## Builds on

- Finding: [[findings/nmdc_community_metabolic_ecology--ddb1a444|Most amino acid pathways show negative completeness-metabolite correlations, as Black Queen predicts]] (Candidate novel)
- Finding: [[findings/nmdc_community_metabolic_ecology--33da3819|Leucine completeness negatively tracks ambient leucine after FDR correction]] (Candidate novel)
- Finding: [[findings/nmdc_community_metabolic_ecology--821653f8|Arginine completeness negatively tracks ambient arginine after FDR correction]] (Candidate novel)
- Finding: [[findings/nmdc_community_metabolic_ecology--55f1c6f8|Arginine signal loses FDR significance in Soil-only test]] (Insufficient literature evidence)

## Closest published work

- [PMID 35085485](https://pubmed.ncbi.nlm.nih.gov/35085485/) Genomic structure predicts metabolite dynamics in microbial communities.
- [PMID 31316056](https://pubmed.ncbi.nlm.nih.gov/31316056/) Predictive metabolomic profiling of microbial communities using amplicon or metagenomic sequences.
- [PMID 33311510](https://pubmed.ncbi.nlm.nih.gov/33311510/) Using metacommunity ecology to understand environmental metabolomes.

35085485, 31316056 and 33311510 predict or model metabolites from communities but do not test Black Queen predictions with ambient amino acid intensity.
