---
type: "Method"
description: "Sequence-profile-based domain annotation (Pfam, Gene3D, SUPERFAMILY, PANTHER) used to count domain hits per gene cluster."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
aliases: ["IPR domain hits", "InterProScan", "interproscan_domains"]
---
# InterProScan domain annotation

This page covers InterProScan domain annotation, also called IPR domain hits or `interproscan_domains`. It covers sequence-profile domain annotation used to count domain hits per gene cluster. Across three reports it shows broad coverage and fewer gaps than bakta-based Pfam tables. [src: alphafold_msa_annotation, plant_microbiome_ecotypes]

## Key facts

- In the bacterial dataset, 111,035,431 gene clusters (83.8% of all clusters) have at least one domain annotation. [src: alphafold_msa_annotation]
- For annotated clusters, mean hits = 7.5 and mean distinct IPR families = 3.3. [src: alphafold_msa_annotation]
- The alphafold_msa_annotation report notes this coverage is higher than the AlphaFold bridge coverage (29.3%). It reads this as showing that sequence-profile annotation reaches further into sequence space than structural homology. [src: alphafold_msa_annotation]
- The same report reasons that MSA (multiple sequence alignment) depth reflects detectable evolutionary relatives, and those relatives generated the Pfam, Gene3D, SUPERFAMILY and PANTHER profiles. [src: alphafold_msa_annotation]
- That report used the [[entities/kbase-ke-pangenome]] tables `gene_cluster`, `bakta_annotations` and `interproscan_domains` for cluster classification, annotation quality, a UniRef100 bridge and domain hits. [src: alphafold_msa_annotation] Its NB02 notebook counts domain hits per gene cluster with Spark. [src: alphafold_msa_annotation] See [[summaries/alphafold_msa_annotation__REPORT]] and [[concepts/shallow-alphafold-msa-depth-and-annotation-of-conserved-core-genes]].
- The gene_function_ecological_agora report treats `interproscan_domains` as the authoritative Pfam annotation source for accession-based control detection. [src: gene_function_ecological_agora] See [[summaries/gene_function_ecological_agora__REPORT]].

## Use as a check on bakta Pfam tables

The plant_microbiome_ecotypes audit found InterProScan far more complete than [[entities/bakta-pfam-domains]] for marker Pfams. Twelve of 22 marker Pfams were completely absent from `bakta_pfam_domains` despite being abundant in `interproscan_domains`. The 10 marker Pfams that were present, mostly nitrogen fixation, CWDEs (cell wall degrading enzymes) and a few others, returned only 10–35% of the InterProScan hit count. [src: plant_microbiome_ecotypes]

The silent-gap set was dominated by secretion-system components. InterProScan hit counts for the missing Pfams were:

| System | Pfam (InterProScan hits) |
|---|---|
| T3SS (type III secretion system) | PF00771 (18.6K) [src: plant_microbiome_ecotypes]; PF01313 (13.6K) [src: plant_microbiome_ecotypes]; PF01514 (15.0K) [src: plant_microbiome_ecotypes]; PF02579 (16.8K) [src: plant_microbiome_ecotypes]; PF04610 (15.6K) [src: plant_microbiome_ecotypes]; PF07916 (8.4K) [src: plant_microbiome_ecotypes]; PF09599 (0.3K) [src: plant_microbiome_ecotypes]; PF01312 (22.0K) [src: plant_microbiome_ecotypes] |
| T4SS (type IV secretion system) | PF03135 (11.0K) [src: plant_microbiome_ecotypes]; PF03743 (17.5K) [src: plant_microbiome_ecotypes] |
| T6SS (type VI secretion system) | PF05936, Hcp tube (7.5K) [src: plant_microbiome_ecotypes]; PF04183 (7.5K) [src: plant_microbiome_ecotypes] |

## Use in the plant microbiome report

The report's marker pipeline already used `interproscan_domains` (`signature_acc`) for T3SS, T4SS, T6SS and CWDE markers. It therefore considers its 280,193-hit recovery correct and its refined cohort assignments unaffected by the bakta gap. The Pfam LIKE recovery in NB13 Cell 3 confirmed InterProScan numbers for secretion-system Pfams rather than expanding them. [src: plant_microbiome_ecotypes]

InterProScan found 280,193 marker domain hits across 24,595 species. It recovered 2,804 additional species with CWDE cellulase/pectinase domains (PF00150, PF00544) that the Phase 1 bakta-only search missed. [src: plant_microbiome_ecotypes]

For Phase 2, NB09 annotated all 50 plant-enriched OGs (ortholog groups) using eggNOG descriptions, InterProScan domain hits across 18 databases, GO (Gene Ontology) terms and MetaCyc pathways. Coverage was 50/50 for InterProScan domains. The tables used were `interproscan_domains`, `interproscan_go` and `interproscan_pathways`. [src: plant_microbiome_ecotypes] See [[summaries/plant_microbiome_ecotypes__REPORT]], [[concepts/domain-based-marker-detection-and-annotation-method-bias]] and [[concepts/functional-characterization-of-plant-enriched-gene-families]].
