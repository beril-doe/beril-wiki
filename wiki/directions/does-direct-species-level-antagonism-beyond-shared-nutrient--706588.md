---
type: "Research direction"
description: "Beyond competition for the same nutrients, do some commensal genera inhibit the P. aeruginosa reference strain PA14 through direct antagonism that metabolic overlap cannot capture?"
hypothesis: "Genus identity explains inhibition of PA14 beyond metabolic overlap because specific genera secrete antagonistic factors, so the extra explanatory power from taxonomy will survive out-of-sample testing and map to identifiable genes in top inhibitors."
approach: "analysis then experiment"
readiness: "needs compute"
readiness_basis: "Genome and pathway tables appear in the catalog, but the inhibition data and supernatant assays come from the formulation project and the wet lab."
databases: ["kbase.ke_pangenome"]
tables: ["kbase.ke_pangenome.genome", "kbase.ke_pangenome.gtdb_species_clade", "kbase.ke_pangenome.gapmind_pathways"]
findings: ["cf_formulation_design--46e12861", "cf_formulation_design--951bde52"]
conflicts: []
papers: ["27881418", "37010413", "35174108", "17873029"]
builds_on: ["findings/cf_formulation_design--46e12861", "findings/cf_formulation_design--951bde52"]
projects: ["cf_formulation_design"]
topics: ["translational-microbiome-and-phage-therapeutics"]
---
# Does direct species-level antagonism, beyond shared nutrient use, drive commensal inhibition of Pseudomonas aeruginosa?

Beyond competition for the same nutrients, do some commensal genera inhibit the P. aeruginosa reference strain PA14 through direct antagonism that metabolic overlap cannot capture?

## Hypothesis

Genus identity explains inhibition of PA14 beyond metabolic overlap because specific genera secrete antagonistic factors, so the extra explanatory power from taxonomy will survive out-of-sample testing and map to identifiable genes in top inhibitors.

## Why it matters

If direct antagonism matters, formulations should be chosen for inhibitory mechanisms and not only niche overlap, changing how lung-commensal consortia are designed.

## How to test it

Cross-validate the taxonomy-augmented inhibition model across the 142-isolate cohort, holding out whole genera. Then compare genomes of the strongest inhibitors with low-inhibition members of the same species, using the pangenome tables, to find candidate secreted factors. Test cell-free supernatants of top isolates against PA14 in culture, with and without nutrient replenishment.

## What would support or refute it

Support: genus still adds explanatory power on held-out genera, and supernatants inhibit PA14 despite nutrient replenishment. Refute: the genus gain vanishes out of sample and supernatant activity disappears when nutrients are replenished, pointing to nutrient competition.

## Data

Approach: analysis then experiment. Readiness: needs compute. Genome and pathway tables appear in the catalog, but the inhibition data and supernatant assays come from the formulation project and the wet lab.

## Builds on

- Finding: [[findings/cf_formulation_design--46e12861|Taxonomy adds explanatory power beyond metabolism, suggesting direct antagonism]] (Candidate novel)
- Finding: [[findings/cf_formulation_design--951bde52|Metabolic overlap predicts PA14 inhibition but only partially]] (Candidate novel)

## Closest published work

- [PMID 27881418](https://pubmed.ncbi.nlm.nih.gov/27881418/) Environmental Pseudomonads Inhibit Cystic Fibrosis Patient-Derived Pseudomonas aeruginosa.
- [PMID 37010413](https://pubmed.ncbi.nlm.nih.gov/37010413/) Rothia from the Human Nose Inhibit Moraxella catarrhalis Colonization with a Secreted Peptidoglycan Endopeptidase.
- [PMID 35174108](https://pubmed.ncbi.nlm.nih.gov/35174108/) Commensal Bacteria in the Cystic Fibrosis Airway Microbiome Reduce P. aeruginosa Induced Inflammation.
- [PMID 17873029](https://pubmed.ncbi.nlm.nih.gov/17873029/) Nutritional cues control Pseudomonas aeruginosa multicellular behavior in cystic fibrosis sputum.

Papers 27881418 and 37010413 show antagonism of pathogens by Pseudomonas and Rothia, but none partitions genus effects from metabolic overlap for PA14 inhibition.
