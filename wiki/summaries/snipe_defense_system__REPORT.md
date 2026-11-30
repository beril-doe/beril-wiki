---
type: "Summary"
description: "Summary of the project SNIPE Defense System in the KBase Data Lakehouse Pangenome."
doc_type: "short"
full_text: "sources/snipe_defense_system__REPORT.md"
---
# SNIPE Defense System in the KBase Data Lakehouse Pangenome

This report asks where SNIPE defense homologues occur across the KBase Data Lakehouse pangenome, which domains define them, and how they relate to the ManXYZ mannose transporter that phage lambda uses for entry. It reports SNIPE homologues in 1,696 species across 33 phyla and says the results strongly support its hypothesis H1. The evidence is a Pfam survey of the pangenome, Fitness Browser queries run locally on a downloaded database, a phage-host interaction dataset in the Lakehouse, and published results cited from outside the Lakehouse. The report says all notebooks were executed 2026-03-01 and the analysis is complete. It is based on Saxton DS et al., Nature, 2026 (PMID 41741653, DOI 10.1038/s41586-026-10207-1). [src: snipe_defense_system] See also [[entities/snipe]].

## Key Findings

### Hypotheses and verdict

The null hypothesis H0 is that SNIPE domain genes are rare or absent in the KBase Data Lakehouse pangenome and randomly distributed with respect to phylum, habitat and pangenome status. The alternative H1 is that SNIPE homologues occur across bacterial phyla, are predominantly accessory (consistent with defense island mobility), and are enriched in environmental/non-clinical isolates where phage pressure is high. The report concludes H1 is supported on all four axes of evolutionary rationale, prevalence, accessory status and environmental niche. It rejects H0 (random distribution) for taxonomic distribution and environmental niche association. On evolutionary rationale, it concludes that SNIPE resolves the ManYZ phage resistance versus metabolic cost trade-off by providing phage defense without sacrificing transporter function. That is the report's interpretation, not a measurement. On prevalence, it detects SNIPE in 1,696 species across 33 phyla, exceeding the >500 reported in the original paper. [src: snipe_defense_system]

### Distribution, mobility and niche

SNIPE homologues are widespread, mostly mobile, and tied to particular environments. The survey of the 293K-genome pangenome used Pfam domain annotations. It found SNIPE in 1,696 species across 33 phyla, against >500 reported in Saxton et al. 2026. The diagnostic domain DUF4041 (PF13250, InterPro IPR025280) was detected in 4,572 gene clusters across 1,696 species spanning 33 bacterial and archaeal phyla, and the report says this substantially expands the >500 homologues in the original paper. SNIPE homologues were identified by the DUF4041 (PF13250 / IPR025280) Pfam domain in eggNOG annotations. The survey filtered Pfam columns for DUF4041 in kbase_ke_pangenome.eggnog_mapper_annotations and joined gene_cluster and genome tables for taxonomy. The pangenome dataset (`kbase_ke_pangenome`) holds 293K genomes, 93M eggNOG annotations with Pfam domains, and 132M gene clusters with core/accessory/singleton status. Among DUF4041-containing clusters, 2,109 have the description T5orf172, the gene family name for DUF4041. A separate InterPro/UniProt (IPR025280) query gave 1,612 SNIPE proteins across 1,373 species. [src: snipe_defense_system]

Species counts by phylum in the survey:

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

The report reads the patchy distribution across many phyla and families as consistent with horizontal gene transfer of defense islands. [src: snipe_defense_system]

Of SNIPE genes, 86.7% are accessory or singleton, consistent with mobile defense island carriage. The pangenome status comes from the gene_cluster pangenome_class column for the 4,572 DUF4041 clusters, taken from the Lakehouse gene_cluster table. Core clusters are 13.3% (604 clusters), accessory non-core non-singleton clusters are 30.7% (~1,402 clusters), and singletons are 56.1% (2,566 clusters). The report says the combined 86.7% strongly supports the defense island mobility hypothesis and that SNIPE is typically gained or lost rather than vertically inherited. [src: snipe_defense_system]

SNIPE-bearing species occupy statistically distinct niches in 22/64 AlphaEarth dimensions (p < 0.05, Bonferroni-corrected). The comparison was between SNIPE-bearing species (n=1,069) and non-SNIPE species (n=13,977). It used Welch's t-test with Bonferroni correction for 64 tests, and effect sizes as Cohen's d with pooled standard deviation. The largest difference was dimension A19 (Cohen's d = 0.26, p = 5.0e-14). Effect sizes were small-to-medium (|d| = 0.11–0.26), which the report reads as a modest environmental shift rather than strict habitat segregation. PCA (principal component analysis) shows SNIPE species broadly distributed with a detectable environmental bias. AlphaEarth dimensions derive from satellite remote-sensing imagery at sample collection coordinates and capture signals such as vegetation, temperature, precipitation and land cover. The analysis used the alphaearth_embeddings table (64 dimensions, 83K genomes) joined to SNIPE species labels. AlphaEarth Embeddings provide 64-dimensional environmental vectors for 83K genomes (28.4% coverage). Two limits apply. The analysis does not map individual dimensions to named environmental variables. AlphaEarth covers 28.4% of genomes and is biased toward environmental isolates with latitude/longitude data. [src: snipe_defense_system]

SNIPE was also detected in *Klebsiella*, a key phage therapy target. The report reads these results as strongly supporting H1: SNIPE homologues are widespread, predominantly mobile, and associated with specific ecological contexts. [src: snipe_defense_system]

### Functional annotation of DUF4041 clusters and false positives

The annotation analysis used the description and COG_category columns of the eggnog_mapper_annotations table for the 4,572 DUF4041-containing clusters. Beyond T5orf172 (2,109), 1,566 clusters are described as Domain of unknown function (DUF4041), 319 as Histidine kinase and 238 as seryl-tRNA aminoacylation. COG (clusters of orthologous groups) categories were D (cell cycle) 1,533, T (signal transduction) 1,118, J (translation) 1,066 and M (cell wall/membrane) 834. The report considers the membrane-associated COG M category aligned with SNIPE's inner membrane localization. [src: snipe_defense_system]

The report estimates that the T5orf172 and DUF4041 descriptions, accounting for 3,675/4,572 clusters (80.4%), are bona fide SNIPE-family proteins. The remaining ~20% (897 clusters) have unrelated primary annotations. The report suggests DUF4041 is a secondary or minor domain there, and that they likely represent annotation noise rather than functional SNIPE proteins. The report states that a stricter filter on T5orf172 or DUF4041 would keep ~80% of clusters as a high-confidence set without substantially affecting the 86.7% accessory rate or taxonomic patterns. It also cautions that DUF4041 (T5orf172) is strongly associated with SNIPE but some hits may represent non-SNIPE proteins. [src: snipe_defense_system]

## Domain Definitions and Search Strategy

The report separates the SNIPE domains from canonical GIY-YIG. The original paper named "DUF4041" and "GIY-YIG" without Pfam accessions. [src: snipe_defense_system]

| Domain | Pfam | Notes |
|---|---|---|
| DUF4041 | PF13250 | InterPro IPR025280, renamed "SNIPE associated domain"; 1,612 proteins, 2,466 species [src: snipe_defense_system] |
| SNIPE nuclease (Mug113) | PF13455 | In GIY-YIG clan CL0418 but not the canonical GIY-YIG family [src: snipe_defense_system] |
| Canonical GIY-YIG | PF01541 | InterPro IPR000305; 68,148 proteins (restriction enzymes, DNA repair); not the SNIPE nuclease [src: snipe_defense_system] |

The *E. coli* SNIPE protein A0A0A1A5Z2 is 558 aa. InterPro annotates PF13250 at positions 232–333 and PF13455 at positions 443–520. The DUF4041 / SNIPE domain is a DNA/TMP-binding domain, and the Mug113 (GIY-YIG clan) domain is the nuclease. InterPro has renamed IPR025280 from "Domain of unknown function DUF4041" to "SNIPE associated domain", based on the SNIPE paper's functional characterization. The report queried GIY-YIG (PF01541) independently and found it was the wrong Pfam family for the SNIPE nuclease. Searching for PF01541 co-occurrence with DUF4041 gives zero hits. The report attributes this to genuinely different Pfam families, not annotation artifacts. InterPro/UniProt analysis identifies the SNIPE nuclease domain as PF13455 (Mug113, "Meiotically up-regulated gene 113"), not PF01541. Both belong to GIY-YIG clan CL0418, which explains the paper's superfamily-level description of the nuclease as GIY-YIG. The 74,686 PF01541 clusters found are therefore not SNIPE nucleases, but restriction enzymes, DNA repair enzymes and other family members. Among the 4,572 DUF4041 clusters, 54 carry the description "Meiotically up-regulated gene 113", consistent with full-length SNIPE proteins annotated with both domains. The report says this low co-annotation suggests many SNIPE nuclease domains go undetected. Co-occurrence used eggnog_mapper_annotations Pfam columns, and the *E. coli* architecture was verified through InterPro and UniProt REST (representational state transfer) APIs (application programming interfaces). The correct search therefore uses PF13250 (or the names DUF4041 / T5orf172) for the binding domain and PF13455 for the nuclease. [src: snipe_defense_system] This bears on [[concepts/domain-based-marker-detection-and-annotation-method-bias]].

## ManXYZ Fitness in E. coli

Saxton et al. (2026) showed that SNIPE sits constitutively in the inner membrane and cleaves phage DNA as it passes through the ManYZ mannose transporter pore. The report's fitness data come from the Fitness Browser SQLite database (feba.db, from Figshare), queried locally. It used the GeneDomain and GeneFitness tables, and the data are also available as kescience_fitnessbrowser in the KBase Data Lakehouse. The Lakehouse Fitness Browser API was experiencing a 503 outage during the analysis. Scores are log2 ratios from RB-TnSeq (random barcode transposon sequencing). Carbon-source conditions were identified by `condition_1` and `expGroup = 'carbon source'`. The database has 48 organisms, 228K genes, 27M fitness scores and 7,552 experiments (Price et al. 2018). Among those 48 organisms, ManXYZ is present only in *E. coli* K-12 (Keio collection), with full data for 168 conditions. [src: snipe_defense_system]

| Gene | Experiments | Worst fitness | Avg fitness | Conditions fit < -1 | Conditions fit < -2 |
|---|---|---|---|---|---|
| manX | 168 | -3.93 | -0.249 | 6 | 4 [src: snipe_defense_system] |
| manY | 168 | -3.82 | -0.171 | 10 | 4 [src: snipe_defense_system] |
| manZ | 168 | -4.14 | -0.082 | 7 | 4 [src: snipe_defense_system] |

The three genes are tightly co-fitness correlated: manX↔manZ r=0.851, manX↔manY r=0.705, manY↔manZ r=0.725. The report takes this as confirming a single operon. [src: snipe_defense_system]

Mean fitness on selected conditions (the first three are sole carbon sources; sodium chlorite is a stress condition):

| Condition | manX | manY | manZ |
|---|---|---|---|
| D-glucosamine (sole C) | -3.79 [src: snipe_defense_system] | -2.79 [src: snipe_defense_system] | -3.63 [src: snipe_defense_system] |
| D-mannose (sole C) | -2.75 [src: snipe_defense_system] | -3.00 [src: snipe_defense_system] | -2.74 [src: snipe_defense_system] |
| D-trehalose (sole C) | -1.27 [src: snipe_defense_system] | -1.49 [src: snipe_defense_system] | not shown [src: snipe_defense_system] |
| Sodium chlorite | -1.47 [src: snipe_defense_system] | -1.32 [src: snipe_defense_system] | -1.08 [src: snipe_defense_system] |

UniProt annotates ManX as a "fructose-specific" PTS component. The fitness data contradict that label. Mannose fitness is -2.75 (manX), -3.00 (manY), -2.74 (manZ) and -0.06 (fruA). Glucosamine fitness is -3.79, -2.79, -3.63 and -1.02 in the same order. Fructose fitness is -0.22, +0.15, -0.07 and -1.44 in that order. ManXYZ mutants grow normally on fructose (fitness ≈ 0) but are crippled on mannose and glucosamine. FruA, the actual fructose PTS, shows the opposite pattern: essential for fructose, dispensable for mannose. The report concludes that ManYZ is a mannose/glucosamine-specific transporter, consistent with its role as the phage lambda entry receptor. [src: snipe_defense_system] See [[concepts/substrate-specificity-of-the-mannose-pts-manxyz-from-genome-wide-fitness]].

## Resistance, Cost and Phage-Host Data

### Resistance versus metabolic cost

The knockout and coevolution studies behind this part are published work, not from the KBase Data Lakehouse. The phage lambda phenotypes come from Burmeister et al. 2021 (PMID 34032565, the *E. coli* BW25113 Keio collection). In that study, manY (JW1807) gives zero phage growth after 24h, with loss of mannose transport and a partial glucose transport defect. manZ (JW1808) gives a 5 orders of magnitude reduction in phage growth, with the same metabolic cost. The report attributes specific fitness defects on D-mannose and D-glucosamine to manX (b1817), citing Price et al. 2018. It describes direct RB-TnSeq ManXYZ measurements in *E. coli* K-12 over 168 experiments, citing Price et al. 2018. In coevolution experiments, man mutants sweep to >95% frequency under phage pressure. They decline sharply when phages evolve alternative injection mechanisms. The report proposes that SNIPE resolves the trade-off. SNIPE-bearing strains keep full transporter function and gain the resistance benefit of man knockouts without the metabolic cost. [src: snipe_defense_system] This is the report's interpretation, not a measurement. See [[concepts/phage-resistance-versus-metabolic-cost-trade-off-at-receptor-transporters]].

### Phage-host interaction data

The previously unexplored phagefoundry_strain_modelling database contains the complete phage-host interaction dataset from Gaborieau et al. 2024 in Nature Microbiology. It had been overlooked, documented as "timed out during discovery", and has 18 tables of experimental phage-host phenotype data. The report used the strainmodelling_interaction, strainmodelling_organism, strainmodelling_organism_metadata and strainmodelling_experiment_metric tables. The dataset includes 188 *Escherichia coli* strains (ECOR, NILS, and clinical/environmental isolates) × 96 phages (41 Podoviridae, 32 Myoviridae, 23 Siphoviridae), with 17,672 binary infection outcomes. The overall infection rate is 22% (3,929 positive / 13,743 negative). The machine-learning model reached AUC (area under curve) = 0.883 and accuracy = 84.3%, trained on 1,582 gene cluster presence/absence features with SHAP (Shapley additive explanations) importance scores. [src: snipe_defense_system]

| Family | Infection rate | Report's reading |
|---|---|---|
| Myoviridae | 43.4% (2,531/5,828) | Broad host range, tail fibers, not ManYZ-dependent [src: snipe_defense_system] |
| Podoviridae | 13.0% (978/7,520) | Moderate host range [src: snipe_defense_system] |
| Siphoviridae | 9.7% (420/4,324) | Narrow host range [src: snipe_defense_system] |

Lambdavirus 411_P1 infects only 1 of 188 strains (NILS06), a 0.5% infection rate, the lowest of any phage in the dataset. The report says this is consistent with widespread ManYZ variation/loss conferring near-universal lambda resistance. The report states that Gaborieau et al. identify adsorption factors (surface receptors), not antiphage defense systems, as the primary predictors of phage-host interaction. It argues this supports SNIPE's niche. SNIPE targets the adsorption/injection step by cleaving DNA during ManYZ transit. [src: snipe_defense_system] See [[concepts/adsorption-receptors-versus-defense-systems-as-determinants-of-phage-host-range]].

## Klebsiella and Archaeal SNIPE

### Klebsiella in PhageFoundry

PhageFoundry Genome Browsers comprise 4 species-specific databases: *Acinetobacter*, *Klebsiella*, *P. aeruginosa* and *P. viridiflava*. The report queried the PhageFoundry `browser_eggnog_description` and `browser_annotation` tables for ManYZ-related terms and Pfam domains. The defense-term search used browser_eggnog_description across 4 species. *Klebsiella* is the only PhageFoundry species with both SNIPE and the PF00358 ManX-family PTS domain by exact Pfam accession. [src: snipe_defense_system]

| Feature | Klebsiella | Acinetobacter | P. aeruginosa | P. viridiflava |
|---|---|---|---|---|
| DUF4041 (SNIPE) | 1 description, 3 proteins (558 aa each) [src: snipe_defense_system] | 0 [src: snipe_defense_system] | 0 [src: snipe_defense_system] | 0 [src: snipe_defense_system] |
| PF02378 / PTS_EIIC (ManY family) | 4,619 [src: snipe_defense_system] | 891 [src: snipe_defense_system] | 1,067 [src: snipe_defense_system] | 260 [src: snipe_defense_system] |
| PF00358 / PTS_EIIA_1 (ManX family) | 571 [src: snipe_defense_system] | 0 [src: snipe_defense_system] | 0 [src: snipe_defense_system] | 0 [src: snipe_defense_system] |

The defense-term search gave these counts:

| Species | DUF4041 | GIY-YIG | Nuclease | Restriction | Abortive infection |
|---|---|---|---|---|---|
| Klebsiella | 1 [src: snipe_defense_system] | 1 [src: snipe_defense_system] | 98 [src: snipe_defense_system] | 42 [src: snipe_defense_system] | 2 [src: snipe_defense_system] |
| Acinetobacter | 0 [src: snipe_defense_system] | 3 [src: snipe_defense_system] | 91 [src: snipe_defense_system] | 33 [src: snipe_defense_system] | 2 [src: snipe_defense_system] |
| P. aeruginosa | 0 [src: snipe_defense_system] | 2 [src: snipe_defense_system] | 125 [src: snipe_defense_system] | 54 [src: snipe_defense_system] | 2 [src: snipe_defense_system] |
| P. viridiflava | 0 [src: snipe_defense_system] | 0 [src: snipe_defense_system] | 90 [src: snipe_defense_system] | 41 [src: snipe_defense_system] | 1 [src: snipe_defense_system] |

The defense-gene hits across the 4 PhageFoundry species are in `phagefoundry_defense_hits.csv`. *Klebsiella* also has 28 proteins with mannose PTS IID (ManZ) eggNOG annotations and 1 with a mannose PTS IIA (ManX) annotation. The three DUF4041 proteins (JJW41_17025, KFB13_RS08150, KFB31_RS01490) are all 558 aa, matching *E. coli* SNIPE A0A0A1A5Z2. This strongly suggests full-length two-domain SNIPE proteins. The report reads the co-occurrence as consistent with SNIPE defending ManYZ pores that provide a phage entry route. That is an inference from co-occurrence. The report proposes that SNIPE could affect phage therapy efficacy in *Klebsiella*. No *Klebsiella* strain in the Fitness Browser carries ManXYZ by gene name. PhageFoundry provides genome annotations only (GenomeDepot format), with no fitness/TnSeq tables, so no *Klebsiella*-specific SNIPE or ManYZ fitness data exist in this analysis. Generating them would require new mutant libraries in natural SNIPE carriers such as *K. pneumoniae* NCTC9140 or HS11286. A plan for curating external *K. pneumoniae* Tn-Seq (transposon sequencing) datasets has been developed to address this gap. [src: snipe_defense_system]

### Archaeal SNIPE with fitness data

The Fitness Browser holds one archaeal SNIPE protein, from *Methanococcus maripaludis* JJ (MMJJ_RS01635). It has the DUF4041 and Mug113 nuclease domains and 129 experiments, and the report calls it the first SNIPE homologue with genome-wide knockout phenotypes. It carries PF13250, PF13455 and PF10544 (DUF2525). Across the 48 organisms, 7 genes carry PF13455, in 6 organisms: *Azospirillum brasilense*, *Bacteroides thetaiotaomicron*, *Cupriavidus*, *Desulfovibrio vulgaris*, *Paraburkholderia kururiensis* and *M. maripaludis*. Only *M. maripaludis* has the full two-domain architecture. The gene shows mild condition-specific defects, with minimum fitness -1.16 on formate/acetate. It is dispensable under most conditions. The report calls it the first organism with both a confirmed SNIPE protein and genome-wide fitness data. As an archaeon, its phage biology differs significantly from the Enterobacterales phage lambda system. [src: snipe_defense_system]

## Other Datasets and Outputs

The report also drew on NMDC (National Microbiome Data Collaborative) metagenome annotations. The outputs include `duf4041_clusters.csv` with 4,572 gene clusters, `snipe_taxonomy.csv` with taxonomy for 1,696 SNIPE species, `snipe_species_embed_labels.csv` with SNIPE labels for 15,046 species with embeddings, and `snipe_both_domains.csv`. The last holds all 4,572 DUF4041 clusters used as the primary SNIPE marker, despite its original "both domains" query name, because the co-occurrence analysis showed zero DUF4041+PF01541 overlaps. [src: snipe_defense_system]

## Caveats and Open Work

- eggNOG Pfam annotations may miss divergent SNIPE homologues. [src: snipe_defense_system]
- Only 54/4,572 DUF4041 clusters show Mug113 co-annotation, suggesting many SNIPE nuclease domains go undetected. [src: snipe_defense_system]
- Some DUF4041 hits may represent non-SNIPE proteins. [src: snipe_defense_system]
- AlphaEarth genome coverage is 28.4% and skewed toward environmental isolates. [src: snipe_defense_system]
- The planned comparison of COG V defense gene density in SNIPE versus non-SNIPE species could not be completed via REST API, because the 93M × 132M row join requires Spark Connect. [src: snipe_defense_system]
- The NMDC metagenome ecosystem breakdown was limited, because only 2 samples matched the API query format. The report suggests interactive MCP tool queries would improve coverage. [src: snipe_defense_system]

## Slots Into

- [[concepts/pan-bacterial-prevalence-phylum-distribution-and-mobility-of-anti-phage-defense-systems]]: SNIPE is found in 1,696 species across 33 phyla, and 86.7% of its genes are accessory or singleton. [src: snipe_defense_system]
- [[concepts/environmental-niche-association-of-defense-system-carriers]]: SNIPE-bearing species differ in 22/64 AlphaEarth dimensions. [src: snipe_defense_system]
- [[concepts/fitness-data-coverage-gaps-for-defense-genes]]: Only *M. maripaludis* in the Fitness Browser has full two-domain SNIPE, and ManXYZ is present only in *E. coli* K-12. [src: snipe_defense_system]
- [[concepts/phage-resistance-versus-metabolic-cost-trade-off-at-receptor-transporters]]: The report proposes that SNIPE avoids the metabolic cost of man knockouts. [src: snipe_defense_system]
- [[concepts/domain-based-marker-detection-and-annotation-method-bias]]: PF13250 and PF13455 must be searched, not canonical GIY-YIG PF01541. [src: snipe_defense_system]
- [[concepts/adsorption-receptors-versus-defense-systems-as-determinants-of-phage-host-range]]: The report states that adsorption factors, not defense systems, are the primary predictors in the Gaborieau dataset. [src: snipe_defense_system]
