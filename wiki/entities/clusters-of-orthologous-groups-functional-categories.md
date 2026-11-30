---
type: "Other"
description: "The COG functional classification scheme (single-letter categories such as J, L, V, S) used to compare gene classes."
sources: ["summaries/cog_analysis__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
aliases: ["COG", "COG categories"]
---
# Clusters of Orthologous Groups functional categories

This page covers the Clusters of Orthologous Groups functional categories.

A 32-species bacterial analysis using them finds a consistent "two-speed genome". [src: cog_analysis] A soil analysis also used COGs and reported 2,355 significant COG-metal associations across 9 metals. [src: soil_metal_functional_genomics]

## Key facts

Category letters as the reports use them: J translation, L mobile elements or replication/recombination/repair, V defense, S unknown function, C energy production, E amino acid metabolism, F nucleotide metabolism, H coenzyme metabolism, G carbohydrate metabolism, P inorganic ion transport. [src: cog_analysis, ecotype_functional_differentiation]

Composite assignments exist. In the cog_analysis report, "LV" means mobile plus defense, and "EGP" means amino acid plus carbohydrate plus inorganic ion. That report states composite assignments in multi-function genes are not annotation artifacts. It counts each composite category once per gene rather than splitting it. [src: cog_analysis]

## Core versus novel genes

A COG analysis of 32 species across 9 phyla (357,623 genes) finds a consistent "two-speed genome". [src: cog_analysis] See [[summaries/cog_analysis__REPORT]] and [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]].

Novel/singleton genes are enriched in these categories:

| Category | Enrichment | Consistency across species |
|---|---|---|
| L (mobile elements) | +10.88%, the strongest signal | 100% [src: cog_analysis] |
| V (defense) | +2.83% | 100% [src: cog_analysis] |
| S (unknown function) | +1.64% | 69% [src: cog_analysis] |
| LV (mobile+defense) | +0.34% | 76% [src: cog_analysis] |

Core genes are enriched in the following categories, reported as negative values in the same comparison:

| Category | Enrichment | Consistency |
|---|---|---|
| J (translation) | -4.65%, the strongest depletion | 97% [src: cog_analysis] |
| F (nucleotide metabolism) | -2.09% | 100% [src: cog_analysis] |
| H (coenzyme metabolism) | -2.06% | 97% [src: cog_analysis] |
| E (amino acid metabolism) | -1.81% | 81% [src: cog_analysis] |
| C (energy production) | -1.75% | 88% [src: cog_analysis] |

The report calls the J and C enrichment consistent with Charlesworth & Jensen (2022) and minimal-genome literature. [src: cog_analysis] See also [[entities/cog-category-l-replication-recombination-and-repair]] and [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]].

## Ecotype differentiation

Across 12 bacterial species, several categories differed significantly between ecotypes. S, E and V each differed in 11/12 species (91.7%). G differed in 10/12 (83.3%). The least differentiated were A (RNA processing, 1/9), B (chromatin, 1/8) and Z (cytoskeleton, 2/6). [src: ecotype_functional_differentiation]

Adaptive categories had a significance rate of 79.8% (67/84), against 68.8% (33/48) for housekeeping categories, a ratio of 1.16x. Mean effect size was 0.0136 for adaptive and 0.0064 for housekeeping categories, a ratio of 2.13x. The two largest mean effects were S (0.039, significant in 11/12 species) and L (0.034, significant in 9/12). The report says this confirms P (9/12 species) and S (11/12, largest effect) as highly differentiated, extending a single-species finding to 12 species. [src: ecotype_functional_differentiation]

| COG | Class | Significant species | Rate | Mean effect |
|---|---|---|---|---|
| E amino acid | Adaptive | 11/12 | 0.917 | 0.0120 [src: ecotype_functional_differentiation] |
| S unknown | Other | 11/12 | 0.917 | 0.0392 [src: ecotype_functional_differentiation] |
| V defense | Adaptive | 11/12 | 0.917 | 0.0078 [src: ecotype_functional_differentiation] |
| G carbohydrate | Adaptive | 10/12 | 0.833 | 0.0176 [src: ecotype_functional_differentiation] |
| M cell wall | Adaptive | 9/12 | 0.750 | 0.0155 [src: ecotype_functional_differentiation] |
| L replication/repair | Other | 9/12 | 0.750 | 0.0337 [src: ecotype_functional_differentiation] |
| C energy | Housekeeping | 9/12 | 0.750 | 0.0095 [src: ecotype_functional_differentiation] |
| P inorganic ion | Adaptive | 9/12 | 0.750 | 0.0170 [src: ecotype_functional_differentiation] |
| Q secondary metabolites | Adaptive | 9/12 | 0.750 | 0.0112 [src: ecotype_functional_differentiation] |
| K transcription | Adaptive | 8/12 | 0.667 | 0.0141 [src: ecotype_functional_differentiation] |
| J translation | Housekeeping | 8/12 | 0.667 | 0.0051 [src: ecotype_functional_differentiation] |
| F nucleotide | Housekeeping | 8/12 | 0.667 | 0.0041 [src: ecotype_functional_differentiation] |
| H coenzyme | Housekeeping | 8/12 | 0.667 | 0.0069 [src: ecotype_functional_differentiation] |

Related: [[summaries/ecotype_functional_differentiation__REPORT]], [[concepts/functional-differentiation-of-gene-content-ecotypes-across-cog-categories]].

## Multi-copy genes

Species-level median multi-copy rates differ by category. L is 1.12%, V 0.11%, M 0.11% and K 0.12%. F is 0.062% and H is 0.041%. [src: gene_copy_number_variation]

J behaves as "mixed", not housekeeping, in the report's pangenome COG classification. A pilot (NB01) found J at 2.07% multi-copy, 5th of 21 categories, driven by ribosomal protein paralogs, tRNA duplications and rRNA operon multiplicity. The analysis reclassified J as mixed alongside C, which has the same issue through cytochrome paralogs. NB01b then classified F and H as housekeeping, L, V, M and K as adaptive, and C and J as mixed categories tracked separately. The report argues that housekeeping = {F, H} is stricter than the textbook informational-versus-operational divide, because J is intermediate rather than strictly dosage-constrained. [src: gene_copy_number_variation] See [[concepts/paralog-expansion-and-gene-copy-number-constraint]].

## Plant-enriched OGs

Among 50 plant-enriched ortholog groups (OGs), S (unknown function) accounts for 19/50 (38%), C (energy production) for 7/50 (14%), P (inorganic ion transport) for 6/50 (12%) and G (carbohydrate metabolism) for 4/50 (8%). Secondary metabolite biosynthesis (Q) accounts for 3/50 (6%). [src: plant_microbiome_ecotypes]

## Soil COG-metal associations

The soil analysis found 2,355 significant COG-metal associations at FDR (false discovery rate) < 0.05 across 9 metals (Cu, Co, Cr, Ni, Zn, Pb, As, Cd, Hg) in 51,748 soil samples. Transporters (ABC, ATP-binding cassette, and RND) and biosynthesis genes dominate the top hits. [src: soil_metal_functional_genomics] See [[summaries/soil_metal_functional_genomics__REPORT]].

With 9 metals × 435 COGs = 3,915 tests, the report calls a 60% discovery rate high. Spearman ρ effect sizes have not been systematically reported across all 2,355 associations, and many may be statistically significant but biologically small. Mechanistic classification of significant COGs into resistance, stress, membrane, energy and unknown categories is still pending. [src: soil_metal_functional_genomics]

## Caveats

- Only about 38% of gene clusters have COG annotations (from NB01), as stated in the ecotype_functional_differentiation report. [src: ecotype_functional_differentiation]
- eggNOG v6 annotations may differ from original COG assignments. [src: cog_analysis]
- In the ENIGMA subset, contamination gradients produced no robust community-level shift in inferred stress-related functional potential when broad COG categories were aggregated at genus resolution. [src: enigma_contamination_functional_potential]
- That analysis depends on GTDB and eggNOG conventions, and genus-level broad COG-style signals can dilute pathway-specific metal-response effects. [src: enigma_contamination_functional_potential]
- The COG-fraction proxies there are coarse summaries, not curated resistance pathways. [src: enigma_contamination_functional_potential] See [[concepts/coarse-cog-fraction-proxies-versus-pathway-level-stress-evidence]].
