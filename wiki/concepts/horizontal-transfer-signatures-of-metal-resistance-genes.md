---
type: "Concept"
description: "Evidence for horizontal gene transfer of metal-related genes from phylogenetic randomness (Fritz and Purvis D versus Pagel's lambda), plasmid fractions across databases and environmental enrichment; stops at functional consequences for niche breadth."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/t4ss_cazy_environmental_hgt__REPORT.md"]
---
# Horizontal transfer signatures of metal-resistance genes

This page covers evidence for horizontal gene transfer (HGT) of metal-related genes from phylogenetic randomness (Fritz and Purvis D versus Pagel's lambda), plasmid fractions across databases and environmental enrichment. The evidence is suggestive, not firm: the double-signal plasmid tests are marginal and rest on very few genes. [src: comprehensive_metal_ecology] A second line of evidence, from Pagel's λ in bacteria, finds metal AMR more labile than niche breadth, and the report reads this as a sign of mobile-element exchange. [src: microbeatlas_metal_ecology] See also [[summaries/comprehensive_metal_ecology__REPORT]].

## Literature Context

The candidate papers describe the general machinery by which metal-related genes can move between bacteria. They do not test the hub's specific statistics. Reviews describe plasmids and integrative conjugative elements as carriers of traits such as antibiotic and metal resistance. For such traits, the compounds involved may directly induce conjugative transfer [PMID 28438469](https://pubmed.ncbi.nlm.nih.gov/28438469/). Plasmids also carry metal resistance in plant-associated bacteria [PMID 30070649](https://pubmed.ncbi.nlm.nih.gov/30070649/). Acinetobacter plasmids are reported to spread heavy-metal detoxification systems alongside antibiotic resistance genes [PMID 32656745](https://pubmed.ncbi.nlm.nih.gov/32656745/). The Listeria plasmidome contains adaptive genes for resistance to heavy metals and metalloids [PMID 34638661](https://pubmed.ncbi.nlm.nih.gov/34638661/).

Several papers describe co-location of metal resistance with other resistance genes on mobile elements. Oxazolidinone resistance genes sit on mobile elements that often also carry metal and biocide resistance, so metals may co-select for them [PMID 34076490](https://pubmed.ncbi.nlm.nih.gov/34076490/). IncHI2 plasmids in swine Salmonella carried complex class 1 integrons containing antimicrobial and heavy metal genes [PMID 38695519](https://pubmed.ncbi.nlm.nih.gov/38695519/). Neomycin-resistance plasmids in Danish pig E. coli, apart from one multicopy ColRNAI plasmid, also carried genes for other antimicrobials or heavy metals, which the authors say highlights co-selection risk [PMID 37787538](https://pubmed.ncbi.nlm.nih.gov/37787538/). An environmental review likewise names heavy metals as a co-selection driver of resistome expansion through mobile elements [PMID 42308338](https://pubmed.ncbi.nlm.nih.gov/42308338/). In Cupriavidus metallidurans, laboratory culture isolated from the horizontal transfer network led to loss of genomic islands, and some strains lost key metal-resistance determinants without continuous selection [PMID 34910578](https://pubmed.ncbi.nlm.nih.gov/34910578/). That suggests metal-resistance gene content is selection-dependent and labile.

The corpus findings are consistent with this general picture and do not conflict with it. The hub's resistance KOs are enriched on plasmids. This holds in NCBI (median plasmid fraction 0.00043 vs 0.00016 for metal-dependent metabolism KOs, p = 0.023). It was not reproduced in BV-BRC (p = 0.118). Its double-signal plasmid test is marginal (p = 0.045 and p = 0.044) and underpowered, and the mer operon gene merD drives it. The mer result fits the literature's view of plasmids and integrons as vehicles for metal resistance. The null BV-BRC category comparison means the corpus cannot confirm the broader claim of plasmid enrichment across databases. The literature's idea that metal resistance tracks current selection, as in C. metallidurans, is compatible with the report's argument that resistance-gene abundance follows present selective pressure rather than ecological specialisation. That C. metallidurans evidence is a single-organism laboratory result.

The corpus extends this literature with a quantitative, genome-scale approach. It pairs Fritz and Purvis D with Pagel's λ to nominate 13 double-signal KOs, and it tests plasmid fractions and environmental enrichment. None of the candidate papers uses these measures, so the double-signal framework and its link to niche breadth are novel here and remain exploratory. D is an indirect proxy for gene-tree discordance, and the candidate papers do not validate it.

## Phylogenetic randomness: D versus λ

D and λ measure different things. Across 275 KOs (KEGG orthologs) present in both datasets, genome-level D and genus-level λ are weakly negatively correlated (Spearman ρ = −0.041, p = 0.49). The report reads this as two partially independent evolutionary signals. It also says the near-orthogonality validates that the metrics capture independent signals. [src: comprehensive_metal_ecology]

The report defines the strongest HGT candidates as KOs with D > 0.2 (random genome distribution) and λ < 0.3 (no conserved genus-level signal). Thirteen KOs meet this double-signal criterion. [src: comprehensive_metal_ecology] The table lists those the claims give; the list is partial.

| KO | Gene | Class | D | λ | n genomes |
|---|---|---|---|---|---|
| K07785 | nrsD | Resistance | 0.821 | 0.089 | 59 [src: comprehensive_metal_ecology] |
| K19057 | merD | Resistance | 0.701 | 0.165 | 156 [src: comprehensive_metal_ecology] |
| K19594 | gesB | Resistance | 0.597 | 0.156 | 89 [src: comprehensive_metal_ecology] |
| K19595 | gesA | Resistance | 0.458 | 0.161 | 103 [src: comprehensive_metal_ecology] |
| K25119 | shp | Resistance | 0.385 | 0.000 | 123 [src: comprehensive_metal_ecology] |
| K19592 | golS | Sensing | 0.265 | 0.135 | 144 [src: comprehensive_metal_ecology] |
| K05908 | doxDA | Other | 0.254 | 0.000 | 241 [src: comprehensive_metal_ecology] |
| K14974 | nicC | Transport | 0.224 | 0.000 | 382 [src: comprehensive_metal_ecology] |
| K15585 | nikB | Transport | 0.202 | 0.000 | 448 [src: comprehensive_metal_ecology] |

In an exploratory prokaryotic analysis, double-signal KOs had higher D than controls (median 0.385 versus −0.077; MWU (Mann-Whitney U) U = 123, p = 1.81×10⁻⁴). The control KOs (cusA, cusC, cobN, cobT, zntR, oprJ, mexI, cnrR, cbiH60, fre) all have λ > 0.7 and D < 0.3. They are dominated by metal homeostasis and cofactor-related genes. [src: comprehensive_metal_ecology]

All 13 double-signal KOs are resistance, transport or sensing genes, and none is a cofactor biosynthesis gene. The report calls this consistent with cofactor genes being constitutively required and vertically inherited. It interprets resistance genes with the highest D as most likely horizontally acquired. [src: comprehensive_metal_ecology]

### Pagel's λ in bacteria: niche breadth versus metal AMR

In bacteria, niche breadth and habitat range are more phylogenetically conserved than metal AMR traits (λ_niche ≈ 0.79–0.91 versus λ_AMR ≈ 0.26–0.44). The report suggests that ecological range is canalized by lineage identity, while metal AMR is more labile, likely because AMR genes sit on mobile genetic elements (MGE) and are exchanged among distant taxa. It uses this λ partitioning as a framework to separate vertically inherited resistance repertoires from HGT-driven accessory acquisition. [src: microbeatlas_metal_ecology]

Within metal AMR, the ordering core fraction λ > type diversity λ > cluster count λ is read as consistent with mainly vertical inheritance of constitutive (core) resistance. Accessory accumulation and metal type expansion are then shaped by horizontal transfer and local metal exposure. The report treats the intermediate λ (0.26–0.44) as consistent with Hemme et al. (2016), who demonstrated recombinational hotspots for metal resistance gene acquisition in contaminated groundwater. It treats core fraction λ above total cluster count λ as consistent with Gillieatt & Coleman (2024), who reviewed the mechanisms of AMR gene transfer by MGEs under metal co-selection. [src: microbeatlas_metal_ecology]

## Plasmid fractions across databases

Plasmid fractions give modest support for mobility of resistance genes. Two databases converge only at marginal significance. [src: comprehensive_metal_ecology]

- **NCBI Entrez:** double-signal resistance KOs (n = 3: merD 4.3%, aoxB 0.4%, norB 0.1%) had a median of 0.0042 against 0.0004 for background resistance KOs (MWU U = 122, p = 0.045). [src: comprehensive_metal_ecology]
- **BV-BRC:** validation with 84,446 plasmid accessions gave p = 0.044 (n_double = 2: merD 7.2%, norB 0.3%; n_background = 48 after arsC KO deduplication). [src: comprehensive_metal_ecology] A confirmatory test gave U = 84, p = 0.047 (n = 2 vs n = 49). [src: comprehensive_metal_ecology]

Caveats limit both results. The result is driven mainly by merD, from the Tn21-family mer operon (see [[entities/mercury-resistance-mer-genes]]), and the test is underpowered. gesA and gesB (n = 1 in both databases) and nrsD (n = 16) are untestable. High-plasmid-fraction background KOs (pcoB 6.8%, merA 4.5%, tetA 4.1%) fail the D or λ threshold. The report says this makes the test conservative. [src: comprehensive_metal_ecology]

### Resistance versus other categories

NCBI medians by category are below. Resistance is highest. [src: comprehensive_metal_ecology]

| Category | n | Median plasmid fraction |
|---|---|---|
| Resistance/Detoxification | 54 | 0.00043 [src: comprehensive_metal_ecology] |
| Sensing/Regulation | 21 | 0.00020 [src: comprehensive_metal_ecology] |
| Metal-dependent Metabolism | 14 | 0.00016 [src: comprehensive_metal_ecology] |
| Cofactor Biosynthesis | 2 | 0.00012 [src: comprehensive_metal_ecology] |

Resistance exceeded metabolism (n = 54 vs 14; medians 0.00043 vs 0.00016; p = 0.023). It also exceeded all non-resistance KOs (n = 54 vs 86; 0.00043 vs 0.00022; p = 0.020). The comparison with cofactor KOs was underpowered and not significant (p = 0.082, n_cofactor = 2). Cofactor KOs have plasmid fractions ≤ 0.023%, which the report reads as strict chromosomal location. Cofactor KOs are near zero in both databases, with hemH ≤ 0.07%. The report says the NCBI gradient (resistance > transport ≈ sensing > metabolism > cofactor) mirrors the λ gradient. [src: comprehensive_metal_ecology]

BV-BRC (n ≥ 50) medians were 0.00057 for Resistance/Detoxification (n = 51), 0.00052 for Transport/Homeostasis (n = 46), 0.00033 for Metal-dependent Metabolism (n = 12) and 0.00035 for Cofactor Biosynthesis (n = 2). The one-sided test found no significant resistance enrichment over all non-resistance KOs (U = 2347, p = 0.118, n = 51 vs 82). It also found none over metabolism (p = 0.129) or transport (p = 0.271). [src: comprehensive_metal_ecology]

The report attributes the discordance partly to BV-BRC Transport/Homeostasis containing functional resistance genes (aph at 7.1%; czcA/czcB), which collapses the gap with resistance. It adds that BV-BRC sampling estimates for large-n genes add noise. [src: comprehensive_metal_ecology]

Mobile-element co-annotation in NCBI was directionally consistent but not significant between double-signal and control KOs (DS n = 13 vs ctrl n = 10; p = 0.062). Both medians were 0.000. [src: comprehensive_metal_ecology]

## Environmental enrichment

Five of the eight double-signal KOs with MGnify data are significantly enriched for environmental metals at FDR (false discovery rate) q < 0.1: nicC (q = 5.6×10⁻⁵), nikB (q = 2.8×10⁻⁵), gesA (q = 9.4×10⁻⁵), iucD (q = 1.1×10⁻⁴) and norB (q = 7.1×10⁻²). Five double-signal KOs (nrsD, merE, merD, shp, doxDA) are absent from that dataset and cannot be assessed this way. [src: comprehensive_metal_ecology] See [[entities/kescience-mgnify]].

A separate report links transfer hubs to metal resistance: it interprets metal resistance enrichment in environmental GT2 transfer hubs as an independent link between CAZy–T4SS (type IV secretion system) synteny and the metal resistance niche breadth hypothesis. [src: t4ss_cazy_environmental_hgt]

## Wider context on resistance acquisition

Other reports bear on how much AMR (antimicrobial resistance) is truly horizontally acquired. One report asserts that clinical and human gut species acquired AMR overwhelmingly by HGT, while soil and aquatic species keep more ancient chromosomal resistance. [src: amr_environmental_resistome] A second suggests the hypothesis that niche breadth enables resistance accumulation through more opportunities for horizontal transfer (rho = 0.466 between environmental diversity and AMR count). [src: amr_pangenome_atlas] A third suggests that putatively acquired AMR genes are more often inherited clonally within lineages than randomly acquired by HGT. [src: amr_strain_variation] This **limits** a simple reading of gene presence as transfer.

Literature cited in the reports adds context. Gios et al. (2025) is cited as showing that per-Mb HGT rates in Patescibacteria are independent of genome size (1.1 HT genes/Mb) and that metal-linked ABC (ATP-binding cassette) cation transporters are preferentially acquired. [src: comprehensive_metal_ecology] Peng et al. (2022) is cited as finding that Oak Ridge *Rhodanobacter* strains acquired heavy metal resistance via HGT. [src: lab_field_ecology]

## Tensions

- Resistance plasmid enrichment holds in NCBI (p = 0.020 against non-resistance) [src: comprehensive_metal_ecology] but not in BV-BRC (p = 0.118). [src: comprehensive_metal_ecology] The report ascribes this to category misclassification and sampling noise. [src: comprehensive_metal_ecology]
- HGT-mobile resistance genes are described as decoupled from ecological specialisation, at category level (β ≈ 0, p = 0.66) [src: comprehensive_metal_ecology] and at individual-KO level. [src: comprehensive_metal_ecology] One report explains the non-significant resistance category (β ≈ 0) by HGT decoupling resistance content from vertical inheritance [src: comprehensive_metal_ecology], and reads a constant per-Mb HGT rate as making resistance abundance track current selective pressure, predicting this null. [src: comprehensive_metal_ecology] Yet the AlphaEarth result suggests that niche breadth enables resistance accumulation. [src: amr_pangenome_atlas] Another report finds that metal-type PGLS (phylogenetic generalized least squares) β stays significant after phylogenetic control, and reads it as HGT-driven metal type expansion covarying with niche breadth beyond relatedness. [src: microbeatlas_metal_ecology] It asserts that the HGT-labile diversity component is what covaries with ecological range. [src: microbeatlas_metal_ecology]
- Putatively acquired AMR genes may be clonal rather than randomly transferred [src: amr_strain_variation], while another report stresses HGT in clinical species. [src: amr_environmental_resistome]

## Open Directions

- Test double-signal resistance KOs with more plasmid-bearing genomes, so that merD no longer drives the result and gesA, gesB and nrsD become testable.
- Reclassify efflux transporters such as czcA/czcB and aph in BV-BRC, then rerun the category comparison to see if the NCBI result is reproduced.
- Add the five double-signal KOs missing from MGnify (nrsD, merE, merD, shp, doxDA) to environmental enrichment tests.
- Check whether clonal inheritance within lineages explains low λ, by comparing D and λ against strain-level lineage structure.
- Reconcile the null category-level niche-breadth result with the significant metal-type PGLS result by running both on one phylogeny and trait set.
