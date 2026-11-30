---
type: "Summary"
description: "Summary of the project Prophage-AMR Co-mobilization Atlas."
doc_type: "short"
full_text: "sources/prophage_amr_comobilization__REPORT.md"
---
# Prophage-AMR Co-mobilization Atlas

This report asked whether antimicrobial resistance (AMR) genes sit near prophages in bacterial pangenomes, and whether prophage density predicts AMR breadth across species. It finds that over half of AMR gene instances in the top-100 AMR-burdened species share contigs with prophage markers. Close proximity is rarer, and the link to accessory status is modest and threshold-dependent. At the species level, prophage density correlates strongly with AMR breadth, but this association does not prove phage-mediated transfer. The fitness-cost question (H3) could not be tested because Fitness Browser organisms overlap little with GTDB species. Prophages were identified by annotation keyword and Pfam matching, which carries stated caveats such as false positives and missed divergent prophages. [src: prophage_amr_comobilization]

## Key Findings

### Census of AMR and prophage markers

The pangenome inventory holds many more prophage marker clusters than AMR clusters, and both are mostly accessory. [src: prophage_amr_comobilization]

- The inventory contains 83,008 AMR gene clusters and 3.47 million prophage marker clusters. [src: prophage_amr_comobilization] The census reports 1,261,929 strict and 3,465,244 broad prophage marker clusters. [src: prophage_amr_comobilization]
- Prophage markers are 83.8% accessory and 53.8% singleton. [src: prophage_amr_comobilization] AMR genes are 69.7% accessory and 36.1% singleton. [src: prophage_amr_comobilization]
- Of 27,702 species, 14,669 (52.9%) carry both AMR and prophage markers. [src: prophage_amr_comobilization]
- Core/accessory labels depend on species-level pangenome calling with motupan, so the same gene can have different conservation status in different species. [src: prophage_amr_comobilization]

### Co-localization in gene neighborhoods

Co-residence on a contig is common, but tight proximity is not. The strict prophage markers are terminase, phage structural proteins and holin/lysin. The neighborhood dataset covers 36,041 AMR gene instances in 100 species, with 20 genomes sampled per species and 1,953 genomes in total. The report calls this the first pangenome-scale analysis of its kind. [src: prophage_amr_comobilization]

| Distance from a prophage marker | AMR instances | Share of total |
|---|---|---|
| On a prophage contig | 20,073 | 55.7% [src: prophage_amr_comobilization] |
| Within 50 genes | 12,026 | 33.4% [src: prophage_amr_comobilization] |
| Within 20 genes | 7,137 | 19.8% [src: prophage_amr_comobilization] |
| Within 10 genes | 3,731 | 10.4% [src: prophage_amr_comobilization] |
| Within 5 genes | 1,991 | 5.5% [src: prophage_amr_comobilization] |

Among co-localized AMR genes, the median distance to the nearest prophage marker is 34 genes. The 10.4% within 10 genes is stated for all AMR genes. [src: prophage_amr_comobilization]

### H1: proximity and accessory status

Proximal AMR genes are slightly more often accessory, but the effect is modest, depends on the threshold and varies between species. [src: prophage_amr_comobilization]

- Proximal instances (≤10 genes) number 2,523 accessory and 1,208 core, which is 67.6% accessory. [src: prophage_amr_comobilization] Distal instances (>10 genes) number 21,158 accessory and 11,152 core, which is 65.5% accessory. [src: prophage_amr_comobilization]
- The one-sided Fisher's exact test gives OR=1.10 (odds ratio), p=0.005, with a bootstrap 95% confidence interval of [1.024, 1.185]. [src: prophage_amr_comobilization]
- The effect depends on the threshold. It reverses at very close range (OR=0.78 at 3 genes, OR=0.92 at 5 genes). [src: prophage_amr_comobilization] It strengthens at broader thresholds (OR=1.19 at 15 genes, OR=1.28 at 50 genes). [src: prophage_amr_comobilization]
- The report hypothesizes that the reversal at 3–5 genes reflects core phage components next to structural genes rather than recently acquired cargo. [src: prophage_amr_comobilization] It says prior contig-level studies missed this nuance. [src: prophage_amr_comobilization]
- The report also hypothesizes that the stronger effect at 15–50 genes captures genomic islands that hold both phage remnants and laterally transferred genes. [src: prophage_amr_comobilization]
- Caveat: the effect is a 2.1 percentage point difference in accessory fraction and is heterogeneous across species. [src: prophage_amr_comobilization] Only 33 of 74 testable species have OR>1, and the median species-level OR is 0.85. [src: prophage_amr_comobilization]

### H2: prophage density and AMR breadth across species

Prophage density correlates strongly with AMR repertoire breadth across species, and the association holds in every major phylum tested. [src: prophage_amr_comobilization] See [[concepts/prophage-density-and-amr-repertoire-breadth-across-species]].

- Across 4,770 species, Spearman rho=0.572 with p<10^-300. [src: prophage_amr_comobilization] The prophage/genome versus AMR/genome correlation is rho=0.608. [src: prophage_amr_comobilization]
- The log-log slope is 0.823 (SE=0.018, standard error) with R²=0.30. A 10-fold rise in prophage density predicts a ~6.6-fold rise in AMR breadth. [src: prophage_amr_comobilization]
- The result holds after controlling for genome count (partial Spearman rho=0.464, p=1.0×10^-253). [src: prophage_amr_comobilization]
- It is significant in five phyla: Pseudomonadota (rho=0.54) [src: prophage_amr_comobilization], Bacillota_A (rho=0.55) [src: prophage_amr_comobilization], Bacillota (rho=0.40) [src: prophage_amr_comobilization], Bacteroidota (rho=0.59) [src: prophage_amr_comobilization] and Actinomycetota (rho=0.29). [src: prophage_amr_comobilization] The report reads this consistency as arguing against phylogenetic confounding. [src: prophage_amr_comobilization]
- The report states that prophage density explains 30% of variance in AMR breadth and calls it a stronger predictor than previously documented. [src: prophage_amr_comobilization]
- The report offers two non-exclusive mechanisms: direct mobilization of resistance genes by specialized or generalized transduction [src: prophage_amr_comobilization], and high recombination potential in species with many prophages that also acquire genes from other mobile elements. [src: prophage_amr_comobilization] These are proposals, not tested results.
- Caveat: the association does not prove phage-mediated AMR transfer, because species with open pangenomes may independently accumulate both prophages and AMR genes. [src: prophage_amr_comobilization]

### H3: fitness cost

The H3 fitness cost comparison could not be tested and stays open for expanded fitness datasets. The fitness browser covers only 48 model organisms with RB-TnSeq (random barcode transposon sequencing) data. They overlap poorly with the GTDB pangenome species analyzed. The attempted comparison used the kescience_fitnessbrowser tables genefitness, gene and organism. [src: prophage_amr_comobilization] See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]].

### Literature context

The report draws its literature context from PubMed articles. [src: prophage_amr_comobilization]

- It says its H2 result aligns with Rendueles et al. (2018), who showed that capsule-encoding bacteria have more prophages and more resistance genes across >100 pangenomes. [src: prophage_amr_comobilization] The report extends this to 4,770 species versus ~100 and controls for genome count rather than capsule presence. [src: prophage_amr_comobilization]
- It cites Chen et al. (2018), who found ARG–mobile genetic element co-occurrence, including prophage associations, on river-metagenome contigs. [src: prophage_amr_comobilization] The report says its analysis confirms that the association is encoded in reference genomes, not just environmental assemblies. [src: prophage_amr_comobilization]
- It cites Bearson & Brunelle (2015), who showed that fluoroquinolone exposure induces prophage in multidrug-resistant Salmonella and enables transduction of resistance plasmids. [src: prophage_amr_comobilization]
- It cites Fisarova et al. (2021), who showed high-frequency transduction of resistance plasmids by S. epidermidis phages. [src: prophage_amr_comobilization]

## Data and Methods

- AMR and prophage markers come from the kbase_ke_pangenome tables bakta_amr, bakta_annotations and bakta_pfam_domains. [src: prophage_amr_comobilization] Gene coordinates and cluster membership come from gene, gene_genecluster_junction and gene_cluster. [src: prophage_amr_comobilization] Species membership, genome counts and taxonomy come from genome, pangenome and gtdb_taxonomy_r214v1. [src: prophage_amr_comobilization]
- Generated tables: data/amr_clusters.csv has 83,008 rows. [src: prophage_amr_comobilization] data/prophage_marker_clusters.csv has 3,465,244 rows from keyword and Pfam detection. [src: prophage_amr_comobilization] data/amr_prophage_species_summary.csv has 27,702 rows. [src: prophage_amr_comobilization] data/amr_prophage_distances.csv has 36,041 rows of per-instance distances to the nearest prophage marker. [src: prophage_amr_comobilization]
- The analysis steps were a census across all species [src: prophage_amr_comobilization], gene-level co-localization distances for the top-100 species [src: prophage_amr_comobilization], an H1 Fisher's exact test of proximity × conservation [src: prophage_amr_comobilization], an H2 regression of AMR breadth on prophage density [src: prophage_amr_comobilization], and an H3 attempt plus synthesis. [src: prophage_amr_comobilization]

## Caveats and Open Work

- Distances are ordinal gene positions parsed from gene_id, not base pairs, so true genomic distances may differ. [src: prophage_amr_comobilization]
- Prophages are identified by keyword/Pfam matching on bakta_annotations, not by tools such as PHASTER or geNomad. This may include false positives such as phage-defense systems and miss divergent prophages. [src: prophage_amr_comobilization]
- Co-localization sampled 20 genomes per species. The report says exhaustive analysis of all 293K genomes would strengthen the findings. [src: prophage_amr_comobilization]
- The H1 effect is modest and heterogeneous, as described above. [src: prophage_amr_comobilization]
- H3 needs expanded fitness datasets. [src: prophage_amr_comobilization]
- Proposed next steps from the report:
  - Apply geNomad or PHASTER to genomes in the KBase Data Lakehouse and ingest a new table, to replace keyword detection with a validated tool and reduce false positives. [src: prophage_amr_comobilization]
  - Use scaffoldseq contig sequences to calculate true genomic distances instead of ordinal gene positions. [src: prophage_amr_comobilization]
  - Revisit H3 as Fitness Browser coverage expands, to test whether prophage-proximal AMR genes have distinct fitness costs. [src: prophage_amr_comobilization]
  - Use pangenome-level co-localization data to distinguish AMR genes mobilized by prophages, plasmids and ICEs. [src: prophage_amr_comobilization]
  - Analyze the WHO priority pathogen subset (K. pneumoniae, A. baumannii, P. aeruginosa, E. coli) in greater depth with all available genomes. [src: prophage_amr_comobilization]

## Slots Into

- [[concepts/prophage-proximity-and-amr-gene-conservation]]: proximal AMR genes are 67.6% accessory versus 65.5% distal (OR=1.10), with a reversal at ≤5 genes. [src: prophage_amr_comobilization]
- [[concepts/prophage-density-and-amr-repertoire-breadth-across-species]]: rho=0.572 across 4,770 species, robust to genome count. [src: prophage_amr_comobilization]
- [[concepts/fitness-cost-of-antimicrobial-resistance-genes]]: the fitness cost test was not possible with the available data. [src: prophage_amr_comobilization]
- [[concepts/annotation-based-prophage-detection-prevalence-and-domesticated-remnants]]: prophage calls rest on annotation keywords and may include false positives. [src: prophage_amr_comobilization]
