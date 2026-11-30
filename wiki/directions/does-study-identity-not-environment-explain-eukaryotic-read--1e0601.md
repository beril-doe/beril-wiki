---
type: "Research direction"
description: "When whole studies are held out, does any environmental variable predict the share of eukaryotic reads in prokaryote-targeted metagenomes, or is study or batch the real driver?"
hypothesis: "Most apparent environment effects on eukaryotic read fraction are batch effects from study-specific sample handling. In a many-study collection, environment will add little predictive power beyond study identity, while within one soil study local environment will still predict the fraction."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "NMDC tables are in the catalog, but the catalog did not show whether a many-study eukaryotic-fraction source exists, so broader data may need derivation."
databases: ["nmdc.metadata", "nmdc.results", "refdata.spire"]
tables: ["nmdc.results.gottcha2_classification_report", "nmdc.metadata.biosample_set", "nmdc.metadata.biosample_set_associated_studies", "nmdc.metadata.study_set", "refdata.spire.genome_metadata"]
findings: ["euk_in_prok_correlates--c74ec1ab", "euk_in_prok_correlates--d08fdf8f", "euk_in_prok_correlates--6bab0d6d"]
conflicts: []
papers: ["41854267", "33169036", "39456104", "40708004"]
builds_on: ["findings/euk_in_prok_correlates--c74ec1ab", "findings/euk_in_prok_correlates--d08fdf8f", "findings/euk_in_prok_correlates--6bab0d6d"]
projects: ["euk_in_prok_correlates"]
topics: ["data-infrastructure-provenance-and-research-practice"]
---
# Does study identity, not environment, explain eukaryotic read fractions across NMDC metagenomes?

When whole studies are held out, does any environmental variable predict the share of eukaryotic reads in prokaryote-targeted metagenomes, or is study or batch the real driver?

## Hypothesis

Most apparent environment effects on eukaryotic read fraction are batch effects from study-specific sample handling. In a many-study collection, environment will add little predictive power beyond study identity, while within one soil study local environment will still predict the fraction.

## Why it matters

If true, contamination or eukaryote-content correlates drawn from single-study biomes are unreliable, and metagenome filtering rules should be set per study rather than per biome.

## How to test it

Compute eukaryotic fraction from GOTTCHA2 classification reports for NMDC runs and join to biosample environment and study. Fit leave-one-study-out models with and without study identity. Repeat on a broader many-study collection such as SPIRE metadata, if eukaryotic fraction can be derived there, and compare with the within-study NEON soil result.

## What would support or refute it

Support: leave-study-out performance stays at or below predicting the mean while within-study prediction stays positive, in both NMDC and the broader collection. Refute: environment predicts held-out studies once enough independent studies are included.

## Data

Approach: lakehouse analysis. Readiness: needs compute. NMDC tables are in the catalog, but the catalog did not show whether a many-study eukaryotic-fraction source exists, so broader data may need derivation.

## Builds on

- Finding: [[findings/euk_in_prok_correlates--c74ec1ab|Environment does not generalize across studies beyond study identity]] (Candidate novel)
- Finding: [[findings/euk_in_prok_correlates--d08fdf8f|Environment predicts eukaryotic fraction within one soil study but not across studies]] (Candidate novel)
- Finding: [[findings/euk_in_prok_correlates--6bab0d6d|Platform and sequencing depth metadata add no out-of-study predictive power]] (Candidate novel)

## Closest published work

- [PMID 41854267](https://pubmed.ncbi.nlm.nih.gov/41854267/) Large-scale estimation of bacterial and archaeal DNA prevalence in metagenomes reveals biome-specific patterns.
- [PMID 33169036](https://pubmed.ncbi.nlm.nih.gov/33169036/) A genomic catalog of Earth's microbiomes.
- [PMID 39456104](https://pubmed.ncbi.nlm.nih.gov/39456104/) Ruminant microbiome data are skewed and unFAIR, undermining their usefulness for sustainable production improvement.
- [PMID 40708004](https://pubmed.ncbi.nlm.nih.gov/40708004/) First island-wide, single-day soil collection study on Crete reveals environmental drivers of microbial diversity.

41854267 estimates prokaryotic fractions by biome across 136,284 metagenomes but does not test study-level confounding or leave-study-out generalization.
