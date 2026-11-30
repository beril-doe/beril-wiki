---
type: "Concept"
description: "How annotation sources (Bakta, eggNOG, UniRef50 bridges, KO assignments) differ in coverage and reliability, including false positives for specialty marker genes, and which source to use for which analysis; stops at dark-gene biology."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/alphafold_msa_annotation__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/respiratory_chain_wiring__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Annotation source disagreement and coverage

Annotation sources differ sharply in what they cover and where they err. The strongest evidence is the Bakta versus eggNOG comparison across 132.5M gene clusters, which is summarised in the central digest [[summaries/discoveries]]. Other projects add coverage figures and marker-gene problems, including 505 eggNOG lanM false positives in unrelated gut Bacillota and a Pfam audit that found 12/22 marker Pfams missing from the Bakta table. No single source works for every analysis, so the choice depends on the question. [src: discoveries, lanthanide_methylotrophy_atlas, plant_microbiome_ecotypes]

## Coverage of Bakta versus eggNOG

The digest compares [[entities/bakta]] v1.12.0 with eggNOG-mapper ([[entities/eggnog-orthologous-groups]]) across 132.5M gene clusters. [src: discoveries] Each source wins on different annotation types.

eggNOG wins on enrichment-style annotations. Its COG (clusters of orthologous groups) coverage is 51% versus 8.2% for Bakta. Its KEGG coverage is 38.5% versus 17.3%. Its Pfam coverage is 63% versus 7.7%. [src: discoveries] A separate project reports 74,450,297 eggNOG-annotated clusters in the KO (KEGG ortholog) extraction, a 71.8% annotation rate. [src: gene_function_ecological_agora]

Bakta wins on GO (Gene Ontology) terms, at 15% versus 7.4%. It also wins narrowly on product descriptions, at 71.2% versus 70.4%. Bakta uniquely provides UniRef50 links, with 79.2% coverage. Combining the two sources raises "any functional annotation" coverage from ~70% to 77.3%. Bakta rescues 11.2M clusters (of 39.2M) that eggNOG misses entirely. [src: discoveries]

The report gives design reasons for Bakta's low COG, KEGG and Pfam coverage:
- Only ~14% of PSC entries have COG and ~19% have KEGG, because the PSC database is optimized for product descriptions. [src: discoveries]
- COG 2024 no longer provides representative sequences, so Bakta uses a lossy indirect WP accession→IPS→PSC mapping. [src: discoveries]
- HMMER runs only on hypotheticals (~7.7%), so the 92% with PSC matches never get Pfam searches. [src: discoveries]
- Bakta's PSC uses DIAMOND fast mode, while eggNOG uses HMM-based ortholog assignment, which the report describes as more sensitive. [src: discoveries]

The report attributes confirmation of this design-driven pattern to the Bakta developer across GitHub issues #350, #385, #391 and #393. It also says a benchmark paper (PMID 40811208) independently confirmed Bakta's conservative annotation transfer. eggNOG integration into PSC representatives was planned in issue #325. It may have partly happened in DB v6.0, but with limited impact. [src: discoveries]

The digest's guidance is that eggNOG remains the better source for COG, KEGG and Pfam enrichment analysis. [src: discoveries] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

### Pfam gaps in Bakta versus InterProScan

A plant-microbiome Pfam audit found 12/22 project marker Pfams silently missing from `bakta_pfam_domains`, mostly secretion-system T3SS/T4SS/T6SS markers (type III, IV and VI secretion systems), whereas InterProScan had them all. The report proposes that bakta uses a reduced "core" Pfam HMM profile set, while InterProScan uses the full Pfam-A release. This is a proposed cause. The project's refined cohort pipeline already used `interproscan_domains` signature_acc for T3SS, T4SS, T6SS and CWDE (cell wall degrading enzyme) markers. The report therefore considers its 280,193-hit recovery correct and the refined cohort assignments unaffected. [src: plant_microbiome_ecotypes]

### Pipeline sensitivity in cultured versus MAG comparisons

In the Oak Ridge cultivation-gap project, per-genome Jaccard similarity between annotation sets is low (median 0.140, IQR 0.057–0.400). The report attributes this to eggNOG calling a narrower KO set, typically ~1,000–1,800 KOs per genome versus ~1,500–2,200 for the Depot, which inflates the union denominator. The report reads the per-genome gap as consistent with pipeline sensitivity differences, not systematic disagreement on which functions are present. It still cautions that systematic sensitivity differences could bias the cultured–MAG comparison, though KO-level comparison is more robust than pathway-level. [src: oak_ridge_cultivation_gap]

## UniRef50 bridges

Only 33.3% of Bakta's 17.6M distinct UniRef50 IDs (identifiers) exist in `kbase_uniprot.uniprot_identifier` in the [[entities/kbase-data-lakehouse]]. For the IDs that do match, the bridge reaches RefSeq (71%), OrthoDB (46%), STRING (40%) and KEGG (36%). GO, EC (Enzyme Commission), InterPro and Pfam are missing from the bridge. Importing full UniProt would unlock them. [src: discoveries]

A separate AlphaFold bridge analysis has 29.3% coverage. It includes only gene clusters with a non-UPI UniProt accession. That report reads the higher coverage of domain annotation as showing that sequence-profile domain annotation reaches further into sequence space than structural homology. [src: alphafold_msa_annotation]

## Bakta in dark-gene reclassification

Of 39,532 dark genes with pangenome links, Bakta reclassifies 33,105 (83.7%) as not hypothetical. This is 58.1% of all dark genes. The report reads this as independent validation of experimental prioritization. Of the 6,427 genes still hypothetical in both the Fitness Browser (FB) and Bakta, 79.4% gain UniRef50 links and 69.1% gain UniParc/UniRef100 links. The same report gives 62.4% gaining RefSeq links, which provide cross-reference paths for literature mining even without a product description. [src: functional_dark_matter]

The truly-dark-genes report finds a similar pattern. Despite hypothetical annotations, 79.4% of truly dark genes have UniRef50 links and 84.7% have database cross-references including RefSeq and UniParc. Only 4.0% have Pfam domain hits and only 4.6% have KEGG KOs, which the report interprets as resistance to standard functional annotation methods. Across organisms, 4–96% of dark genes resist bakta annotation, with archaeal organisms at the high end. [src: truly_dark_genes] See [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]].

## Coverage in individual projects

Project-level coverage is often partial:
- The ADP1 database has functional annotations via COG/KO/Pfam/UniRef at 34-55%. [src: acinetobacter_adp1_explorer]
- KO coverage is 59% for present ADP1 dispensable genes and 49% for missing ones. [src: adp1_deletion_phenotypes]
- SEED/KEGG annotations cover only 56-79% of genes in the costly-dispensable analysis, and the unannotated fraction may have different functional profiles. [src: costly_dispensable_genes]
- In the AMR (antimicrobial resistance) atlas, 93.0% of AMR clusters have both Bakta product annotations and eggNOG hits. The remaining 7.0% have Bakta annotations only. [src: amr_pangenome_atlas]
- Zero AMR clusters have Pfam hits in [[entities/bakta-pfam-domains]]. The report suggests AMRFinderPlus and Pfam HMM scans target non-overlapping sequence space for these families. [src: amr_pangenome_atlas]
- Sparsely annotated (1-source) AMR clusters are enriched for singletons (55.4% vs 34.6%). [src: amr_pangenome_atlas]
- In annotation-gap leave-one-out cross-validation, NB04 alone resolved 22 pairs (10.9%). Bakta alternative annotations added 22 newly resolved pairs (10.9%) and yielded 1,459 Bakta EC candidate entries. [src: annotation_gap_discovery]
- Annotation-based prophage identification likely inflates prevalence by including domesticated remnants and bacterial homologs of phage genes, and its false positive rate is uncharacterized. [src: prophage_ecology]
- NDH-2 identification by gene-description text matching likely yields false positives where Complex I subunits are incompletely annotated, for example pseudo3_N2E3 with 8 "NDH-2" hits that are probably a Complex I operon. [src: respiratory_chain_wiring]
- The lanthanide atlas is bounded by eggNOG and bakta calls and would not detect genuinely novel rare-earth-element-handling enzymes that lack KEGG/RefSeq homologs. [src: lanthanide_methylotrophy_atlas]
- The same atlas found no lanthanide/methanol coverage in BacDive metabolite_utilization. [src: lanthanide_methylotrophy_atlas]

## Marker-gene disagreements and missed names

The cases below show a generic or mismatched label in one source that disagrees with the other source for specialty markers, and non-canonical names that are missed. The lanthanide report states that eggNOG and bakta calls disagree substantially for xoxJ, lanmodulin and PQQ (pyrroloquinoline quinone) biosynthesis. Its headline statistics use a calibrated source of truth per marker, with secondary union-of-sources analyses alongside. [src: lanthanide_methylotrophy_atlas] See [[concepts/limits-of-keyword-and-marker-based-functional-annotation]]. [src: discoveries, caulobacter_fur_lipida_loss]

### Cross-source agreement by marker

The lanthanide report counts genomes in a 134,578-row hit-bearing matrix. [src: lanthanide_methylotrophy_atlas]

| Marker | Both | eggNOG only | bakta only | Source trusted |
|---|---|---|---|---|
| lanmodulin | 0 | 505 | 62 | bakta only [src: lanthanide_methylotrophy_atlas] |
| xoxJ | 41 | 46,369 | 20 | bakta only [src: lanthanide_methylotrophy_atlas] |
| xoxF | 418 | 3,272 | 1,402 | eggNOG K00114 primary, bakta as union [src: lanthanide_methylotrophy_atlas] |
| mxaF | 4 | 191 | 8 | eggNOG K14028 [src: lanthanide_methylotrophy_atlas] |
| pqqA-E | varied | varied | 50–90K | eggNOG primary; bakta over-calls [src: lanthanide_methylotrophy_atlas] |

The report's calibration finds that bakta's curated product field outperforms eggNOG's Preferred_name for specialty markers such as lanmodulin and XoxJ, and calls this a generalizable pattern beyond rare-earth-element biology. [src: lanthanide_methylotrophy_atlas]

### Lanmodulin

Calibration on 134K pangenome genomes found that the two annotation sources for [[entities/lanmodulin]] disagree completely. [src: discoveries] Bakta product='Lanmodulin' flags 62 genomes, all in α-Proteobacterial methylotroph clades (Beijerinckiaceae Methylobacterium, Acetobacteraceae BOG-930, Hyphomicrobiaceae). eggNOG Preferred_name='lanM' flags 505 additional genomes, none also Bakta-validated. They concentrate in unrelated gut Bacillota: Streptococcus pneumoniae 10, Blautia_A wexlerae 9, Enterococcus faecalis 8 and Ruminococcus_B gnavus 8. [src: discoveries, lanthanide_methylotrophy_atlas] The report adds Streptococcus pyogenes (7) and says none of these are lanthanide users. The false positives are concentrated in a handful of Streptococcus, Blautia and Enterococcus species. [src: lanthanide_methylotrophy_atlas]

The report suggests the eggNOG name is a stale or seed-ortholog mislabeling, possibly a propagated misannotation, not a true homology call. This is an interpretation, not a tested result. [src: discoveries, lanthanide_methylotrophy_atlas] It thinks a single seed-ortholog label likely propagated, and proposes reporting this to the eggNOG-mapper team. It considers eggNOG lanM unusable as a marker and bakta product the trustworthy lanmodulin source. [src: lanthanide_methylotrophy_atlas] It recommends using Bakta product='Lanmodulin' exclusively for lanmodulin work in the pangenome, and treating eggNOG lanM as zero-information. [src: discoveries, lanthanide_methylotrophy_atlas]

### xoxJ and K02030

K02030 is the generic KEGG ortholog for the amino acid ABC (ATP-binding cassette) transporter substrate-binding protein family. Filtering eggNOG by KEGG_ko LIKE '%K02030%' returns 46,369 hits across nearly every phylum, almost none of them xoxJ. [src: discoveries] The report finds K02030 non-specific for xoxJ. [src: lanthanide_methylotrophy_atlas] The specific Bakta product call matches just 61 genomes. The report recommends Bakta product or eggNOG Preferred_name='xoxJ', and says K02030 should never be a xoxJ proxy. [src: discoveries]

### xoxF

Of 5,092 genomes carrying any xoxF marker, only 418 (8%) hit both eggNOG K00114 and Bakta lanthanide-dependent methanol dehydrogenase-family products. The eggNOG-only set (3,272 genomes) appears to include Bakta "Putative dehydrogenase XoxF" entries that the regex missed, plus generic dehydrogenases hitting K00114. The Bakta-only set (1,402) includes lanthanide-dependent ethanol dehydrogenase variants that the KEGG KO filter excludes. The report recommends reporting eggNOG-K00114 as the primary set and either-source as the inclusive set, disclosing the gap, and always naming the source of any xoxF count. [src: discoveries] See [[entities/xoxf-lanthanide-dependent-methanol-dehydrogenase]].

### Other detection limits

- Bakta detects ladS in only 0.5% of analyzed Pseudomonas aeruginosa genomes. [src: cf_formulation_design]
- PROTECT genomes (annotated by GenomeDepot) and pangenome genomes (annotated by bakta/eggNOG) use different pipelines. Gene names are therefore unreliable for cross-database comparison. [src: cf_formulation_design]
- NCBI annotation also yields false negatives for Caulobacter crescentus genes annotated under non-canonical names. [src: caulobacter_fur_lipida_loss]
- eggNOG cluster-level annotations propagate within ≥90% AAI clusters. Strain-level variants, such as a single non-functional dsrA in an otherwise complete operon, may be missed. [src: clay_confined_subsurface]

## Which source to use

- **COG, KEGG or Pfam enrichment:** use eggNOG. [src: discoveries]
- **GO terms, product descriptions, UniRef50 links, or clusters eggNOG misses:** use Bakta. [src: discoveries]
- **Broadest "any functional annotation" coverage:** use the union of both, which gives 77.3%. [src: discoveries]
- **Secretion-system and other Pfam-based markers:** use InterProScan domains, since the Bakta Pfam table lacked 12/22 marker Pfams. [src: plant_microbiome_ecotypes]
- **Specialty markers:** the report recommends the specific product or name over a generic KO. It names Bakta product for lanmodulin and xoxJ, and eggNOG-K00114 as the primary xoxF set, with either-source as the inclusive set. [src: discoveries]

## Open Directions

- Validate the 505 eggNOG-only lanM genomes by sequence search against known lanmodulin. This would test the stale-label explanation, which is currently only suggested.
- Import full UniProt into the KBase Data Lakehouse and remeasure the UniRef50 bridge. This would show whether GO, EC, InterPro and Pfam can then be reached.
- Re-run the xoxF comparison with the regex extended to "Putative dehydrogenase XoxF". This would show how much of the 3,272-genome eggNOG-only gap is a matching artifact.
- Test whether the Bakta and eggNOG union (77.3%) changes enrichment results relative to eggNOG alone. This would show whether Bakta's unique rescues matter for enrichment.
- Explain why zero AMR clusters have Pfam hits, for example by scanning those cluster sequences directly with Pfam HMMs.
- Compare the Bakta Pfam profile set with the full Pfam-A release to test the reduced-core-set explanation for the missing secretion-system Pfams.
