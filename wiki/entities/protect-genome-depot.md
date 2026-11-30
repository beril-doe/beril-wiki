---
type: "Dataset"
description: "ARPA-H PROTECT MIND pathogen genome depot (protect_genomedepot)."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/pitfalls.md"]
aliases: ["PROTECT", "PROTECT Gold", "PROTECT MIND", "protect_genomedepot"]
---
# PROTECT genome depot

PROTECT genome depot (`protect_genomedepot`; also PROTECT, PROTECT Gold, PROTECT MIND) is the ARPA-H PROTECT MIND pathogen genome depot in the KBase Data Lakehouse. It holds genome, gene and protein browser tables. The evidence comes from two reports and two digests: a platform audit ([[summaries/berdl_data_atlas__REPORT]]) and a cystic fibrosis (CF) formulation study ([[summaries/cf_formulation_design__REPORT]]). The platform audit finds it small and little reused across projects [src: berdl_data_atlas], while the CF study draws on it for [[entities/pseudomonas-aeruginosa]] work. [src: cf_formulation_design]

## Key facts

- ARPA-H (PROTECT) contributes 4% of the KBase Data Lakehouse tables. [src: berdl_data_atlas] It spans 6 topics [src: berdl_data_atlas], with entropy 2.37, and the report says it punches above its size. [src: berdl_data_atlas]
- The inventory lists 4,923 PROTECT MIND genomes. [src: berdl_data_atlas]
- The `protect_genomedepot` tables `browser_genome`, `browser_gene` and `browser_protein` make up the pathogen depot. [src: berdl_data_atlas] The CF study used `browser_genome` and `browser_gene_sampled` for isolate genome annotations and reference-genome linkage. [src: cf_formulation_design]
- A second Protect-tenant database, `protect_integration`, exists beyond `protect_genomedepot`. [src: discoveries]
- The atlas recommends `protect_genomedepot` for MIND classification of pathogens. It suggests joining to environmental abundance via `ncbi_taxon_id`. [src: berdl_data_atlas]

## Platform reuse

PROTECT appears in 2 audited BERIL projects. DOE BRaVE PhageFoundry and ARPA-H PROTECT each appear in fewer than 8 projects, although they span relevant topics. [src: berdl_data_atlas] See [[concepts/realized-versus-theoretical-cross-collection-data-reuse]] and [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform]].

The `nmdc ↔ protect` bridge shares 10 keys but had zero realized use at audit time. Use case UC4 proposes it to ask where clinically relevant pathogens live in the environment and what biogeochemistry tracks them. [src: berdl_data_atlas] See [[concepts/untapped-cross-program-synergy-use-cases-for-environmental-and-clinical-microbiology]].

## PROTECT CF Synbiotic Cocktail Study data

The CF formulation report combined the PROTECT study with the Data Lakehouse pangenome of 293,000 genomes and GapMind metabolic pathway predictions. [src: cf_formulation_design]

### Collection contents

- The study produced 23 structured tables with 30.5M total rows. [src: cf_formulation_design] They cover 4,949 isolates from 211 species across 175 patient samples (133 CF, 41 NCFB, 43 subjects, 4 clinical states). [src: cf_formulation_design]
- The report uses PROTECT Gold at `~/protect/gold/`. It holds 23 tables (30.5M rows) of isolate catalog, inhibition, carbon utilization, growth kinetics, patient metagenomics and pairwise interactions. [src: cf_formulation_design]
- The collection is dominated by *P. aeruginosa* (655 isolates), *S. aureus* (379) and *Rothia dentocariosa* (318). [src: cf_formulation_design] See [[entities/rothia-dentocariosa]].
- The patient metagenomics covers 175 samples. [src: cf_formulation_design]
- Genome quality is high, with mean completeness 99.8% and median contamination 0.08%. [src: cf_formulation_design]

### Assays

- Planktonic inhibition of PA14 was tested with 220 isolates. [src: cf_formulation_design] See [[entities/pseudomonas-aeruginosa-pa14]].
- Carbon source utilization profiling covers 430 isolates on 21 substrates. [src: cf_formulation_design]
- Growth kinetics cover 32 isolates with full time-series curves. [src: cf_formulation_design]
- The core cohort with both inhibition and carbon utilization data has 142 isolates from 62 species. [src: cf_formulation_design]

### P. aeruginosa virulence profile

See [[concepts/pseudomonas-aeruginosa-strain-diversity-and-representativeness-of-reference-strains]] for the wider question of reference strains.

- The report profiled 643 annotated PROTECT P. aeruginosa genomes for 32 virulence genes. They span T3SS (type III secretion system) effectors, biofilm operons, alginate biosynthesis, quorum sensing, iron acquisition and T6SS (type VI secretion system). [src: cf_formulation_design]
- Isolates were classed as PAO1-like, PA14-like or intermediate from ExoU/ExoS status, biofilm architecture and ladS presence. [src: cf_formulation_design]
- Of the 643, 304 (47%) are PAO1-like (ExoS+) [src: cf_formulation_design] and 48 (7%) are PA14-like (ExoU+). [src: cf_formulation_design]
- The other 291 (45%) are intermediate, because GenomeDepot lacks clear T3SS annotation for them. [src: cf_formulation_design] This is an annotation coverage gap. [src: cf_formulation_design]
- Among classifiable isolates, 86% are PAO1-like, which the report takes to mean PA14 is not representative of the PROTECT CF collection. [src: cf_formulation_design]
- In the 651-genome collection, 47% carry exoS and 7% carry exoU. [src: cf_formulation_design]
- Strain groups are uniformly PAO1-like or uniformly PA14-like. The report interprets this as clonal inheritance of T3SS effector type. [src: cf_formulation_design]
- The isolates are spread across lung P. aeruginosa diversity, which the report reads as sampling the breadth of CF variation. [src: cf_formulation_design]
- All 15 strain groups keep the same core amino acid catabolism pathways, with 97%+ conservation. [src: cf_formulation_design]
- Genome sizes range from 6.1–7.4 Mb, with 24% gene content variation. [src: cf_formulation_design] See [[concepts/pathogen-metabolic-adaptation-in-the-lung-and-stability-of-competition-targets]].

## Pitfalls

- GenomeDepot and bakta/eggNOG use different annotation pipelines. Gene names are therefore unreliable for comparing PROTECT and pangenome genomes. [src: cf_formulation_design] See [[concepts/annotation-source-disagreement-and-coverage]].
- `browser_genome` has no `species` column. Species filtering needs a join through `browser_taxon`. [src: pitfalls] The report's query joins `browser_gene.genome_id` to `browser_genome.id`, then `browser_genome.taxon_id` to `browser_taxon.id`. [src: pitfalls]
- `protect_genomedepot` uses sampled variants (`browser_gene_sampled`, `browser_annotation_sampled`). Query those, not the unsuffixed names. [src: pitfalls]
- In GenomeDepot-based databases, pslA-pslO genes are rarely annotated with canonical names. Only PAO1's reference genome has them. [src: pitfalls] See [[concepts/annotation-based-gene-detection-limits-in-pangenome-trait-surveys]].
