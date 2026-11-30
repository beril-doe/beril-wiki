---
type: "Concept"
description: "How common each defense family (including SNIPE) is across bacterial species pangenomes and phyla, how detection method changes prevalence, and what core/accessory/singleton splits imply about horizontal transfer; stops at distribution, not mechanism."
sources: ["summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Pan-bacterial prevalence, phylum distribution and mobility of anti-phage defense systems

Defense systems are common across bacterial pangenomes, and most families sit mainly in the accessory and singleton fractions. The report reads the elevated singleton fractions of accessory-enriched systems as consistent with horizontal gene transfer (HGT). [src: phage_defense_arsenal] SNIPE is patchily spread across many phyla and families, and the SNIPE report reads this as consistent with HGT of defense islands. [src: snipe_defense_system] Prevalence depends strongly on detection method: CRISPR-Cas is inflated by permissive annotation matching. [src: phage_defense_arsenal] The evidence comes mainly from one pangenome-wide survey of seven defense families [[summaries/phage_defense_arsenal__REPORT]] and one survey of SNIPE [[summaries/snipe_defense_system__REPORT]].

## Prevalence across species pangenomes

Defense detection covered 27,626 of 27,690 species-level pangenomes (99.8 %). It gave 930,573 marker hits across 825,476 unique gene clusters. After strict/stringent filtering, 27,565 species have at least one defense system. [src: phage_defense_arsenal]

Species-level prevalence among the 27,626 species with at least one defense hit runs from 7.2 % to 96.1 %, as the table shows. [src: phage_defense_arsenal]

| Family | Species prevalence |
|---|---|
| CBASS | 7.2 % [src: phage_defense_arsenal] |
| Gabija | 22.8 % [src: phage_defense_arsenal] |
| R-M Type II | 38.9 % [src: phage_defense_arsenal] |
| Retron | 54.7 % [src: phage_defense_arsenal] |
| DISARM (strict) | 58.4 % [src: phage_defense_arsenal] |
| R-M Type I | 76.8 % [src: phage_defense_arsenal] |
| BREX | 80.1 % [src: phage_defense_arsenal] |
| CRISPR-Cas | 96.1 % [src: phage_defense_arsenal] |

For context, Vassallo et al. reported about 5 defense systems per bacterial genome on average, with substantial variation across phyla. The report cites this as a prediction that it did not test directly at pangenome scale. [src: phage_defense_arsenal]

## Phylum distribution

Phylum-level patterns were analysed for the 9 phyla with at least 100 species in the ≥5-genome set of 7,323 species. They were consistent with the pan-bacterial totals. The ≥5-genome set is used because reliable core/accessory calls need at least five genomes per species. [src: phage_defense_arsenal]

- R-M Type I is nearly ubiquitous in Pseudomonadota and Bacillota (>80 %). [src: phage_defense_arsenal]
- CBASS stays sparse in all phyla (<20 %, except Bacteroidota at about 10–15 %). [src: phage_defense_arsenal]
- Gabija is enriched in Bacillota (30–40 %) relative to Actinomycetota (<10 %). [src: phage_defense_arsenal]
- CRISPR-Cas is very rare in Mycobacterium and Streptomyces gene-content data. [src: phage_defense_arsenal]

### SNIPE

The SNIPE report's null hypothesis was that SNIPE domain genes are rare or absent in the pangenome and randomly distributed with respect to phylum, habitat and pangenome status. Its alternative was that homologues occur across phyla, are mostly accessory and are enriched in environmental isolates with high phage pressure. [src: snipe_defense_system] A survey of the 293K-genome pangenome found the SNIPE domain DUF4041 (PF13250) in 4,572 gene clusters across 1,696 species and 33 bacterial and archaeal phyla. [src: snipe_defense_system, discoveries] The report states that this exceeds the >500 reported in the original paper. A separate InterPro/UniProt query (IPR025280) gave 1,612 SNIPE proteins across 1,373 species. [src: snipe_defense_system]

The pangenome survey gave species, family and genus counts for eight SNIPE-bearing phyla. [src: snipe_defense_system]

| Phylum | Species | Families | Genera |
|---|---|---|---|
| Pseudomonadota | 556 [src: snipe_defense_system] | 54 [src: snipe_defense_system] | 183 [src: snipe_defense_system] |
| Actinomycetota | 334 [src: snipe_defense_system] | 30 [src: snipe_defense_system] | 105 [src: snipe_defense_system] |
| Bacillota_A | 275 [src: snipe_defense_system] | 28 [src: snipe_defense_system] | 151 [src: snipe_defense_system] |
| Bacillota | 206 [src: snipe_defense_system] | 37 [src: snipe_defense_system] | 83 [src: snipe_defense_system] |
| Bacteroidota | 114 [src: snipe_defense_system] | 32 [src: snipe_defense_system] | 61 [src: snipe_defense_system] |
| Nitrospirota | 45 [src: snipe_defense_system] | 2 [src: snipe_defense_system] | 12 [src: snipe_defense_system] |
| Cyanobacteriota | 28 [src: snipe_defense_system] | 13 [src: snipe_defense_system] | 22 [src: snipe_defense_system] |
| Planctomycetota | 22 [src: snipe_defense_system] | 10 [src: snipe_defense_system] | 18 [src: snipe_defense_system] |

The report rejects random distribution for taxonomy and environmental niche. It concludes the alternative is supported on all four axes (evolutionary rationale, prevalence, accessory status, niche), and that SNIPE is widespread, predominantly mobile and tied to specific ecological contexts. [src: snipe_defense_system] See [[entities/snipe]].

## Detection method changes prevalence

CRISPR-Cas prevalence of 96 % is inflated by permissive eggNOG description matching. The specific Cas1 Pfam (PF01867) is present in only about 55 % of species. The report puts the over-count at about 40 percentage points on the same pangenome. It warns that cross-study CRISPR comparisons must name the detection method. The report therefore treats its prevalence numbers as upper bounds. The combined eggNOG-or-Pfam set favors recall. [src: phage_defense_arsenal] See [[concepts/domain-based-marker-detection-and-annotation-method-bias]] and [[entities/crispr-cas]].

## Core, accessory and singleton splits

Six of seven defense systems are strongly enriched in the auxiliary and singleton pangenome. The background is 46.8 % core and 37.9 % singleton across 132,531,501 gene clusters. Every system differs from the core baseline, with χ² p ≈ 0. The report adds that R-M Type II is 9 % core and 68 % singleton at pangenome scale. [src: phage_defense_arsenal]

| System | Core % | Singleton % | Class |
|---|---|---|---|
| Retron | 8.2 | 65.8 | Strong accessory [src: phage_defense_arsenal] |
| Gabija | 9.1 | 68.8 | Strong accessory [src: phage_defense_arsenal] |
| R-M Type II | 9.4 | 68.2 | Strong accessory [src: phage_defense_arsenal] |
| R-M Type I | 9.8 | 65.3 | Strong accessory [src: phage_defense_arsenal] |
| CBASS | 11.8 | 61.1 | Strong accessory [src: phage_defense_arsenal] |
| BREX | 20.7 | 55.8 | Moderate accessory [src: phage_defense_arsenal] |
| CRISPR-Cas | 27.4 | 47.2 | Mild accessory [src: phage_defense_arsenal] |
| DISARM | 40.6 | 42.3 | Near baseline [src: phage_defense_arsenal] |

For SNIPE, 86.7 % of genes are accessory or singleton. [src: discoveries, snipe_defense_system] Among DUF4041-containing gene clusters, core clusters are 13.3 % (604 clusters). Accessory non-core, non-singleton clusters are 30.7 % (~1,402 clusters). Singleton clusters make up 56.1 % (2,566 clusters). The report reads this as strong support for defense-island mobility. Only 13.3 % are core, so SNIPE is typically gained or lost rather than vertically inherited. [src: snipe_defense_system]

## What the splits imply about transfer

The report interprets singleton fractions 1.5–1.8× above the 37.9 % background in accessory-enriched systems as consistent with active HGT through mobile genetic elements. It links this to the defense-islands hypothesis of Rocha & Bikard 2022. [src: phage_defense_arsenal] It reads SNIPE's patchy spread across many phyla and families as support for HGT. [src: discoveries, snipe_defense_system] The report also notes that defense COG (clusters of orthologous groups) category V differentiates gene-content ecotypes in 11/12 species. It relates this to defense islands co-localized with mobile elements. [src: ecotype_functional_differentiation] A separate report interprets costly, non-conserved genes, including defense systems, as HGT debris. [src: costly_dispensable_genes] Known mobile AMR (antimicrobial resistance) elements blaTEM, tet(C) and ant(2'')-Ia are 0 % core. [src: amr_pangenome_atlas] See [[concepts/defense-system-co-occurrence-syndromes-and-defense-islands]].

## Tensions

- These are indirect inferences from core/accessory status, not from mobile-element annotation. A plant-microbiome report notes that without GeNomad mobile-element annotations, HGT is assessed through proxies. It saw strong transposase co-occurrence but lower-than-baseline singleton enrichment. [src: plant_microbiome_ecotypes]
- DISARM sits near the pangenome baseline (40.6 % core, 42.3 % singleton), unlike the other systems. [src: phage_defense_arsenal] The report's HGT reading is given for the accessory-enriched systems, so it does not extend to DISARM. [src: phage_defense_arsenal]
- In a report on Fitness Browser (FB) species, the median is 9 genomes, so the ≥95 % core threshold is imprecise. That report advises caution with core-versus-accessory null results for species with fewer than 20 genomes. [src: amr_fitness_cost]
- The planned comparison of COG V defense density in SNIPE versus non-SNIPE species could not be completed via the REST (representational state transfer) API (application programming interface). The 93M × 132M row join needs Spark Connect. [src: snipe_defense_system]

## Open Directions

- Recompute the prevalence of every family with family-specific Pfam markers, as was done for Cas1, to bound the annotation-driven inflation.
- Run the SNIPE versus non-SNIPE COG V density comparison with Spark Connect.
- Add mobile-element annotations such as GeNomad to test whether low-core defense clusters sit near mobile elements.
- Repeat the core/accessory splits per phylum, restricted to species with at least 20 genomes.
