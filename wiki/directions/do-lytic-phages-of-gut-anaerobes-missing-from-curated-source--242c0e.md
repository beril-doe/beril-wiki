---
type: "Research direction"
description: "Do viral catalogs contain lytic phages of M. gnavus, H. hathewayi and F. plautii, or is the gap in phage coverage real?"
hypothesis: "Large environmental and gut viral collections hold predicted phages for these anaerobes, mostly temperate for M. gnavus, so the gap reflects curation and not biology."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "Viral catalog tables appear in the catalog, but host prediction and lifestyle calls need computation."
databases: ["kbase.ke_pangenome", "refdata.jgi_virus"]
tables: ["refdata.jgi_virus.imgvr_sequence_info", "refdata.jgi_virus.metavr_main", "kbase.ke_pangenome.genome"]
findings: ["ibd_phage_targeting--010a1be1", "ibd_phage_targeting--d7f80dce"]
conflicts: []
papers: ["28130329", "39188957"]
builds_on: ["findings/ibd_phage_targeting--010a1be1", "findings/ibd_phage_targeting--d7f80dce"]
projects: ["ibd_phage_targeting"]
topics: ["translational-microbiome-and-phage-therapeutics"]
---
# Do lytic phages of gut anaerobes missing from curated sources exist in large viral catalogs?

Do viral catalogs contain lytic phages of M. gnavus, H. hathewayi and F. plautii, or is the gap in phage coverage real?

## Hypothesis

Large environmental and gut viral collections hold predicted phages for these anaerobes, mostly temperate for M. gnavus, so the gap reflects curation and not biology.

## Why it matters

Finding lytic candidates would let ecotype-targeted cocktails use phages alone for some patients, rather than non-phage alternatives.

## How to test it

Query the IMG/VR and JGI virus tables for UViGs with host predictions for these species, and screen for lifestyle, completeness and absence of lysogeny genes. Check CRISPR-spacer links against genomes from the pangenome tables.

## What would support or refute it

Support: complete, apparently lytic genomes are found for at least some targets. Refute: hits are only temperate or incomplete, supporting engineering routes.

## Data

Approach: lakehouse analysis. Readiness: needs compute. Viral catalog tables appear in the catalog, but host prediction and lifestyle calls need computation.

## Builds on

- Finding: [[findings/ibd_phage_targeting--010a1be1|M. gnavus dominates dysbiosis shift in one longitudinal patient]] (Candidate novel)
- Finding: [[findings/ibd_phage_targeting--d7f80dce|E1 Tier-A candidates largely replicate in independent HMP2 cohort]] (Insufficient literature evidence)

## Closest published work

- [PMID 28130329](https://pubmed.ncbi.nlm.nih.gov/28130329/) Bacteriophages Targeting Adherent Invasive Escherichia coli Strains as a Promising New Treatment for Crohn's Disease.
- [PMID 39188957](https://pubmed.ncbi.nlm.nih.gov/39188957/) The involvement of oral bacteria in inflammatory bowel disease.

Paper 28130329 targets AIEC with phages, but it does not address phage availability for these other anaerobes.
