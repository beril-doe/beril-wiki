---
type: "Method"
description: "Genome annotation tool whose alternative EC and product annotations were queried for dark reactions."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
aliases: ["Bakta v1.12.0", "bakta v1.12.0"]
---
# Bakta

Bakta is a genome annotation tool whose alternative EC (Enzyme Commission) and product annotations were queried for dark reactions. [src: annotation_gap_discovery] Other names: Bakta v1.12.0, bakta v1.12.0. Its reannotation of pangenome clusters was also used to reclassify Fitness Browser dark genes. [src: functional_dark_matter]

## Key facts

- Schwengers et al. (2021, Microbial Genomics) describes the bakta annotation pipeline. [src: lanthanide_methylotrophy_atlas]
- The bakta_reannotation report compares bakta v1.12.0 with eggNOG-mapper across 132.5M gene clusters. [src: discoveries]
- The functional dark matter report cross-referenced Bakta v1.12.0 (DB v6.0) annotations for 132.5M pangenome cluster representatives against its 57,011 dark-gene catalog. [src: functional_dark_matter]

## Alternative annotations for dark reactions

The annotation-gap report ran a Bakta step that queried alternative EC numbers and product-name matches for dark reactions. It added 22 newly resolved pairs (10.9%) and yielded 1,459 Bakta EC candidate entries. It wrote data/bakta_ec_alternatives.tsv with 1,459 rows of alternative EC annotations for dark or unmatched reactions. It also wrote data/uniref_ids_for_blast.tsv with 54,549 rows of UniRef IDs extracted from Bakta for target gene clusters. [src: annotation_gap_discovery] See [[summaries/annotation_gap_discovery__REPORT]] and [[entities/uniref]].

## Bakta versus eggNOG coverage

In the bakta_reannotation comparison, eggNOG wins on enrichment-style annotations: COG (clusters of orthologous groups) coverage is 51% vs 8.2% for Bakta. Bakta wins on GO (Gene Ontology) terms (15% vs 7.4%). Bakta also leads on product descriptions (71.2% vs 70.4%). Bakta uniquely provides UniRef50 links, at 79.2% coverage. [src: discoveries] See [[entities/eggnog-orthologous-groups]] and [[concepts/annotation-source-disagreement-and-coverage]].

The report attributes confirmation of the design-driven lower COG, KEGG and Pfam coverage to the Bakta developer, Oliver Schwengers, across GitHub issues #350, #385, #391 and #393. [src: discoveries] It gives these reasons:

- The PSC database is optimized for product descriptions rather than functional categories. Only ~14% of PSC entries have COG and ~19% have KEGG. [src: discoveries]
- COG 2024 no longer provides representative sequences, which forces a lossy indirect WP accession→IPS→PSC mapping. [src: discoveries]
- Bakta runs HMMER only on hypotheticals (~7.7%), so the 92% with PSC matches never get Pfam searches. [src: discoveries]
- Bakta's PSC uses DIAMOND fast mode, while eggNOG uses HMM-based ortholog assignment. [src: discoveries]
- The developer planned to integrate eggNOG into PSC representatives (issue #325). That may have partly happened in DB v6.0, with limited impact. [src: discoveries]

The report also states that the Arche benchmark paper (Alonso-Reyes & Albarracin 2025, PMID 40811208) independently confirmed Bakta's conservative annotation transfer relative to other tools. [src: discoveries]

## Reclassifying dark genes

Bakta reclassified most Fitness Browser dark genes. Of 39,532 dark genes with pangenome links, it reclassifies 33,105 (83.7%) as not hypothetical. It does this by assigning product descriptions through its PSC/PSCC pipeline. This is 58.1% of all dark genes. [src: functional_dark_matter] The truly_dark_genes report gives the same count and leaves 6,427 "truly dark" genes that both pipelines call hypothetical. That report labels the 33,105 genes "annotation-lag", a database vintage problem. [src: truly_dark_genes] See [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]] and [[entities/fitness-browser]].

All 100 top prioritized candidates gained Bakta product descriptions. [src: functional_dark_matter] Examples:

- Homogentisate 1,2-dioxygenase HmgA (MR-1 rank 8). [src: functional_dark_matter]
- Cell division proteins ZapE/ZapC (MR-1 ranks 13/16). [src: functional_dark_matter]
- N-acetylglucosamine kinase (MR-1 rank 26). [src: functional_dark_matter]
- BolA family iron metabolism protein IbaG (Keio rank 31). [src: functional_dark_matter]

The report reads these annotations as independent validation of the experimental prioritization. Its reasoning is that dark genes with the strongest fitness effects tend to be annotated in UniProt but absent from the Fitness Browser's annotation vintage. [src: functional_dark_matter] This is the report's interpretation.

Other results from that report:

- Bakta's AMRFinderPlus assigns AMR (antimicrobial resistance) annotations to 5 dark genes. [src: functional_dark_matter] See [[entities/amrfinderplus]].
- Of the 6,427 genes hypothetical in both Fitness Browser and Bakta, 79.4% still gain UniRef50 links. [src: functional_dark_matter]
- Adding has_bakta_annotation as a 7th evidence flag changed darkness tiers for 18,019 genes. The largest shifts were from T4 Penumbra to T5 Dawn. [src: functional_dark_matter]

Caveat: some Bakta "hypothetical protein" calls may be false negatives. These would be genes with known functions that did not match the PSC database at the version tested (v6.0). [src: truly_dark_genes]

## Lanmodulin and specialty markers

Bakta product='Lanmodulin' flags 62 genomes. All lie in α-Proteobacterial methylotroph clades: Beijerinckiaceae Methylobacterium, Acetobacteraceae BOG-930 and Hyphomicrobiaceae. [src: discoveries, lanthanide_methylotrophy_atlas] The lanthanide report recommends using the bakta product field exclusively for lanmodulin work in the KBase Data Lakehouse pangenome. It calls bakta product the trustworthy lanmodulin source, because eggNOG Preferred_name='lanM' is unusable. Its calibration finds that bakta's curated product field outperforms eggNOG's Preferred_name for specialty markers such as lanmodulin and XoxJ. The report calls this pattern generalizable beyond rare-earth-element biology. [src: lanthanide_methylotrophy_atlas] See [[entities/lanmodulin]] and [[summaries/lanthanide_methylotrophy_atlas__REPORT]].
