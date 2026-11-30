---
type: "Research direction"
description: "How much of the unexplained variation in cross-study metagenome results would shrink if extraction kit, host depletion and abiotic measurements were recorded?"
hypothesis: "Adding extraction kit and protocol extracted from source publications for a subset of studies will cut study-level variance in eukaryotic fraction, whereas sequencing platform and depth will not."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "The catalog showed no populated extraction-kit fields, so protocols must be curated from publications."
databases: ["nmdc.metadata", "nmdc.results"]
tables: ["nmdc.results.gottcha2_classification_report", "nmdc.metadata.study_set", "nmdc.metadata.material_processing_set", "nmdc.metadata.biosample_set"]
findings: ["euk_in_prok_correlates--6bab0d6d", "euk_in_prok_correlates--20d8ac8c", "nmdc_community_metabolic_ecology--7793112a"]
conflicts: []
papers: ["41373768", "29482639", "41078118", "41560914"]
builds_on: ["findings/euk_in_prok_correlates--6bab0d6d", "findings/euk_in_prok_correlates--20d8ac8c", "findings/nmdc_community_metabolic_ecology--7793112a"]
projects: ["euk_in_prok_correlates", "nmdc_community_metabolic_ecology"]
topics: ["data-infrastructure-provenance-and-research-practice"]
---
# Do missing wet-lab and abiotic metadata, rather than biology, limit cross-study inference in NMDC?

How much of the unexplained variation in cross-study metagenome results would shrink if extraction kit, host depletion and abiotic measurements were recorded?

## Hypothesis

Adding extraction kit and protocol extracted from source publications for a subset of studies will cut study-level variance in eukaryotic fraction, whereas sequencing platform and depth will not.

## Why it matters

It would show which metadata fields repositories must require to make cross-study comparisons meaningful.

## How to test it

Pick NMDC studies with the most runs, extract kit and protocol from their publications, and add them as covariates to leave-study-out models of eukaryotic fraction from GOTTCHA2 reports. Compare variance explained with and without kit. Also count studies with nonzero abiotic fields after recoding zeros as missing.

## What would support or refute it

Support: kit explains a clear share of study variance and held-out prediction improves. Refute: study variance stays unexplained, pointing to sampling or biology.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. The catalog showed no populated extraction-kit fields, so protocols must be curated from publications.

## Builds on

- Finding: [[findings/euk_in_prok_correlates--6bab0d6d|Platform and sequencing depth metadata add no out-of-study predictive power]] (Candidate novel)
- Finding: [[findings/euk_in_prok_correlates--20d8ac8c|Most NMDC prokaryote-targeted metagenomes carry detectable eukaryotic reads]] (Insufficient literature evidence)
- Finding: [[findings/nmdc_community_metabolic_ecology--7793112a|Soil and Freshwater communities separate sharply in pathway completeness space]] (Insufficient literature evidence)

## Closest published work

- [PMID 41373768](https://pubmed.ncbi.nlm.nih.gov/41373768/) Benchmarking Cost-Effective DNA Extraction Kits for Diverse Metagenomic Samples.
- [PMID 29482639](https://pubmed.ncbi.nlm.nih.gov/29482639/) Improving saliva shotgun metagenomics by chemical host DNA depletion.
- [PMID 41078118](https://pubmed.ncbi.nlm.nih.gov/41078118/) Advancing Plant Microbiome Research Through Host DNA Depletion Techniques.
- [PMID 41560914](https://pubmed.ncbi.nlm.nih.gov/41560914/) Efficient recovery and DNA extraction for algae-associated microbial communities.

41373768, 29482639 and 41078118 benchmark kits and host depletion in other samples but not as covariates of NMDC cross-study variation.
