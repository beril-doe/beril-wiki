---
type: "Concept"
description: "How consistent KO assignments are between different annotation pipelines (Genome Depot versus eggNOG-mapper versus bakta) and how that limits cross-cohort comparisons."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Annotation pipeline concordance for KEGG ortholog calls

This page covers how consistent KO (KEGG ortholog) assignments are between annotation pipelines, and how that limits cross-cohort comparisons. Pooled across genomes the pipelines agree well, but genome by genome they agree much less. The direct measurement comes from one report, on 147 ENIGMA cultured genomes. [src: oak_ridge_cultivation_gap] Other reports show related pipeline gaps in single projects. See also [[concepts/annotation-source-disagreement-and-coverage]].

## Direct Genome Depot versus eggNOG-mapper comparison

The oak_ridge_cultivation_gap report compared KO calls from the ENIGMA Genome Depot pipeline with eggNOG-mapper annotations from the KBase Data Lakehouse pangenome. It used 147 ENIGMA cultured genomes matched by GCF/GCA accessions (153 ENIGMA records → 147 unique pangenome genomes). [src: oak_ridge_cultivation_gap]

Pooled across all 147 genomes, the two pipelines agree on 5,751 KOs. There are 1,505 Depot-only and 148 eggNOG-only assignments, and the pooled-set Jaccard similarity is 0.777. [src: oak_ridge_cultivation_gap]

Per genome, agreement is much lower: median Jaccard 0.140, IQR 0.057–0.400. The report attributes this to eggNOG calling a narrower KO set per genome, typically ~1,000–1,800 KOs versus ~1,500–2,200 for the Depot. That inflates the per-genome union denominator. [src: oak_ridge_cultivation_gap]

The report reads the strong pooled agreement as support for Genome Depot KOs as a reliable reference for cultivation-coverage analysis. It reads the per-genome gap as consistent with documented pipeline sensitivity differences, not systematic disagreement about which functions are present. [src: oak_ridge_cultivation_gap] This is the report's interpretation.

## Why this limits cross-cohort comparison

In the same report, cultured genomes were annotated by the Genome Depot pipeline (unknown tool version). MAG (metagenome assembled genome) KOs came from bakta via `kbase_ke_pangenome.bakta_db_xrefs`. The report warns that systematic sensitivity differences between pipelines could bias the cultured–MAG comparison. It considers KO-level comparison more robust than pathway-level comparison. [src: oak_ridge_cultivation_gap]

The cf_formulation_design report makes the same point for gene names. PROTECT genomes (annotated by GenomeDepot) and pangenome genomes (annotated by bakta/eggNOG) use different pipelines, so gene names are unreliable across the two databases. One example is ladS, which bakta detects in only 0.5% of analyzed Pseudomonas aeruginosa genomes. [src: cf_formulation_design]

The enigma_carbon_census_1 report found a related confound. With only ~9 callables across 83 compounds, its class-gradient design is underpowered. Its directional pattern is also confounded with which classes KEGG, ModelSEED and genome_depot annotate, not a clean biological degradability gradient. [src: enigma_carbon_census_1]

## Bakta versus eggNOG within the pangenome

In the pan-bacterial AMR (antimicrobial resistance) analysis, 93.0% of AMR clusters have both Bakta product annotations and eggNOG hits. The remaining 7.0% have Bakta annotations only. [src: amr_pangenome_atlas]

In the lanthanide_methylotrophy_atlas report, 2,185 genomes had no eggNOG pqq. Of these, 1,288 (59 %) have at least one bakta PQQ (pyrroloquinoline quinone) product. The report calls these pure annotation gaps where bakta detects PQQ that eggNOG misses. The same report notes that, like all annotation-based atlases, it is bounded by what eggNOG and bakta call. It would not detect novel rare-earth-element-handling enzymes that lack KEGG/RefSeq homologs. [src: lanthanide_methylotrophy_atlas]

The plant_microbiome_ecotypes report gives a method-level case. Its InterProScan-based NB10 pipeline was unaffected by the Pfam gap. The Phase 1 NB02 bakta-only Pfam query caused the original zero-hit problem. [src: plant_microbiome_ecotypes]

## Open Directions

- Repeat the Genome Depot versus eggNOG-mapper comparison with bakta KO calls on the same 147 genomes. This would show whether the cultured–MAG bias comes from the pipeline pair actually used.
- Break the per-genome Jaccard down by KO class or pathway. This would show whether the Depot-only calls concentrate in particular functions.
- Re-run the cultivation-coverage comparison at KO level and at pathway level on the same genomes. This would test the claim that KO level is more robust.
- Record the Genome Depot tool version. That removes the unknown-version limit on reproducing the comparison.
- Test whether bakta-only and eggNOG-only calls on AMR and PQQ genes hold up under a third, domain-based method.
