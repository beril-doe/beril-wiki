---
type: "Concept"
description: "How T4SS-CAZy co-occurrence is distributed across environmental biomes (marine sediment, crop rhizospheres) and how robust that enrichment is to validation splits and pending null baselines; stops at the biome-level association."
sources: ["summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/ecotype_analysis__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/soil_frontier_genomics__REPORT.md", "summaries/t4ss_cazy_environmental_hgt__REPORT.md"]
---
# Environmental biome enrichment of mobile CAZy gene content

The T4SS (type IV secretion system) and CAZy (carbohydrate-active enzyme) co-occurrence analysis reports enrichment in marine sediment and in barley and maize rhizospheres. The analysis is preliminary. The enrichment patterns replicate across an internal 70/30 discovery/validation split, but threshold validation and the null baselines are still pending. [src: t4ss_cazy_environmental_hgt]

## Literature Context

The candidate papers give examples of horizontal gene transfer (HGT) involving carbohydrate-active enzyme (CAZy) genes or carbohydrate-metabolism genes in several organisms and settings. They do not show how often CAZy genes are acquired horizontally in general, and they do not test whether acquisition varies by habitat. In the soil invertebrate Folsomia candida, a glycosyl hydrolase family 43 gene was likely acquired from a bacterial donor. The expressed protein was active against p-nitrophenyl-α-L-arabinofuranoside [PMID 36011312](https://pubmed.ncbi.nlm.nih.gov/36011312/). In rumen protozoa, codon usage analysis suggested that many expressed CAZymes were acquired from rumen bacteria [PMID 32411103](https://pubmed.ncbi.nlm.nih.gov/32411103/). The Entodinium caudatum macronuclear genome likewise contains many CAZymes that were likely acquired through HGT [PMID 33722656](https://pubmed.ncbi.nlm.nih.gov/33722656/). Some catalytic domains of anaerobic fungal cellulosomes also appear to have originated by HGT from gut bacteria [PMID 28555641](https://pubmed.ncbi.nlm.nih.gov/28555641/).

Several studies tie mobile or horizontally acquired content to a particular environment. In pit-mud Clostridium (30 pit mud-associated and 100 non-pit mud-associated strains), GH4 and GH13 genes were enriched in the pit-mud strains. HGT analysis separately found that multiple carbohydrate and amino-acid metabolism genes had moved from Bacillus to Clostridium. The abstract does not say that the enriched CAZymes were the transferred genes [PMID 35491831](https://pubmed.ncbi.nlm.nih.gov/35491831/). A survey of 2458 ruminant metagenomes found 4,764,110 mobile genetic elements. GH1-carrying plasmids predominated in the stomach of a validation cohort and responded to forage-based diets [PMID 40652256](https://pubmed.ncbi.nlm.nih.gov/40652256/). Daqu metagenomes show phage-to-bacteria HGT, but the abstract links it to flavour and community regulation, not to CAZy content [PMID 37814055](https://pubmed.ncbi.nlm.nih.gov/37814055/). In infant guts, acquired resistance genes increased with age alongside more HGT. Shifts in carbohydrate metabolism were reported separately, so the abstract does not show enrichment of horizontally acquired CAZy content [PMID 38882494](https://pubmed.ncbi.nlm.nih.gov/38882494/). Bifidobacterium breve work is a cautionary example. A resistance gene sits in a putative genomic island, yet conjugation experiments detected no transfer in vitro [PMID 29500262](https://pubmed.ncbi.nlm.nih.gov/29500262/).

Against this background, the corpus reports that marine sediment (OR=5.5, q<10⁻⁹⁸), barley rhizosphere (OR=10.4) and maize rhizosphere (OR=4.1) show enriched T4SS-CAZy co-occurrence. This is consistent in general direction with the candidate papers: mobile elements and CAZy-related HGT are linked to specific environments there too. The corpus differs in kind from those studies. It uses a type IV secretion system (T4SS) co-occurrence signal measured across biomes. The candidates mostly use genome comparisons, metagenomic surveys or single-gene functional work, and none addresses T4SS or these biomes. The biome findings therefore go beyond these papers, and the candidate set neither confirms nor contradicts them. The hub's own caveats still apply. The analysis is preliminary and observational. The housekeeping-gene null baseline, the synteny threshold permutation test and the θ factorisation are pending. The 70/30 discovery/validation replication is the only robustness check reported so far.

The ruminant plasmid result is the closest analogue to the hub's mobile-CAZy hypothesis [PMID 40652256](https://pubmed.ncbi.nlm.nih.gov/40652256/). Even there, the evidence is an enrichment pattern in metagenomes. It does not show a transfer mechanism.

## Biome enrichment of T4SS-CAZy co-occurrence

The environmental T4SS–CAZy analysis reports odds ratios (OR) by biome. Marine sediment has OR=5.5 with q<10⁻⁹⁸. Barley rhizosphere has OR=10.4. Maize rhizosphere has OR=4.1. The report states these enrichment patterns replicate across a 70/30 discovery/validation split, and it interprets this as confirming robustness. [src: t4ss_cazy_environmental_hgt] See [[concepts/horizontal-transfer-of-carbohydrate-active-enzymes-via-conjugative-machinery]] for the mechanism side.

## Related biome patterns in other reports

These reports address related questions and do not test T4SS-CAZy co-occurrence itself.

In the bacterial CAZyme dataset, all 6 non-zero CAZy classes differed across 18 biomes (Kruskal-Wallis, all p < 10^-150 after Benjamini-Hochberg false discovery rate correction). Glycosyl transferase (GT) genes were enriched in soil (22.8) and rhizosphere (20–25) relative to gut biomes (~11–13). The report describes this as consistent with exopolysaccharide and biofilm biosynthesis demands. Total CAZyme load spans 3.5× across biomes, from barley-rhizosphere (68.5) to marine (21.9). That report says it extends a comparison from 37 sediment sites to 18 biomes at 49K-genome scale. [src: cazyme_pangenome_ecology] This **supports** the idea that rhizosphere and soil biomes carry distinct CAZy content, though that analysis does not involve T4SS. See [[concepts/biome-level-carbohydrate-active-enzyme-repertoire-differentiation]].

In MGnify, T3SS (type III secretion system) prevalence was roughly 2× higher in crop rhizosphere biomes (tomato: 24.0%, maize: 21.6%, barley: 22.3%) than in bulk soil (12.3%). The report states that integrating KBase Data Lakehouse pangenome data with MGnify independently validates mobilome patterns. These results concern T3SS, not T4SS-CAZy, so they do not test the T4SS-CAZy biome enrichment. [src: plant_microbiome_ecotypes]

## Limits on robustness

- All associations in the T4SS–CAZy report are observational, and mechanistic confirmation requires experimental validation. [src: t4ss_cazy_environmental_hgt]
- Core analyses are complete (NB01–NB04). Threshold validation (NB05) and manuscript figures (NB06) are pending. [src: t4ss_cazy_environmental_hgt]
- The synteny threshold permutation test is pending and requires Spark unfiltered data. [src: t4ss_cazy_environmental_hgt]
- A housekeeping gene null baseline is pending. [src: t4ss_cazy_environmental_hgt]
- Biome enrichment factorisation, θ = OR(T4SS-CAZy) / [OR(T4SS) × OR(CAZy)], is pending. [src: t4ss_cazy_environmental_hgt]
- A related report found no detectable preferential groundwater enrichment of metal-diverse genera beyond their global baseline, although it confirmed a prevalence association. [src: microbeatlas_metal_ecology]
- In the plant microbiome report, horizontal gene transfer was assessed indirectly without GeNomad annotations. Strong transposase co-occurrence came with lower-than-baseline singleton enrichment, which the report says shows the limits of proxy approaches. [src: plant_microbiome_ecotypes]
- Another report concludes that for most bacterial species, phylogenetic history predicts gene content better than environmental similarity does. [src: ecotype_analysis]
- Bootstrap 95% confidence intervals on biome-level Genomic Discovery Index rankings are pending and require a raw-data rerun. [src: soil_frontier_genomics]

## Open Directions

- Run the θ factorisation to test whether the marine sediment, barley and maize ORs exceed what separate T4SS and CAZy enrichment predicts.
- Run the housekeeping-gene null baseline and the synteny permutation test on Spark unfiltered data. Check whether the ORs of 5.5, 10.4 and 4.1 hold against them.
- Add bootstrap confidence intervals to the biome ORs. Test them with phylogeny-aware controls.
- Check the T4SS-CAZy biome pattern in MGnify, as was done for T3SS, to give an independent replication beyond the internal 70/30 split.
