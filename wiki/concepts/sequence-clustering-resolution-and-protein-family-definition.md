---
type: "Concept"
description: "How clustering thresholds (90/50/30% identity) shape the redundancy and family structure of a protein sequence collection, including the arbitrariness of cutoffs."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/paperblast_explorer__REPORT.md"]
---
# Sequence clustering resolution and protein family definition

This page covers how clustering thresholds (90/50/30% identity) shape redundancy and family structure in a protein sequence collection. In PaperBLAST, counts of clusters fall from 628K at 90% to 215K at 30%. [src: paperblast_explorer] The cutoffs are conventional, and the unit of clustering changes what a result means. [src: paperblast_explorer, gene_function_ecological_agora] The counts come from one dataset. The cautions come from several reports.

## Literature Context

The candidate papers show that identity thresholds are widely used to define protein groupings, and that the thresholds are chosen by convention and differ between fields. One paper states that classification of proteins in general is bedevilled with the need for subjective thresholds to define group membership, and that this arbitrariness has practical consequences, for example in choosing structural genomics targets [PMID 11391012](https://pubmed.ncbi.nlm.nih.gov/11391012/). It describes an alternative that clusters proteins without an a priori threshold, using dynamic programming. Separately, it investigated the relationship between sequence weights and sequence identity for 168 HOMSTRAD families. Only an abstract was available, so the detail of that analysis is not assessed here.

The other papers show the same dependence on cutoffs in specific families. In cytochrome P450s, families are defined by amino acid identity thresholds, with thresholds as low as 40% in some families. Inter-family identities below 30% give poor alignments and weakly supported phylogenies [PMID 40973623](https://pubmed.ncbi.nlm.nih.gov/40973623/). In the plant MATE transporters, subgroups were assigned by a four-step process that used 60% protein sequence identity, with a threshold of 1E-05 and different sequence-length conditions, or retention in similar synteny blocks [PMID 35371145](https://pubmed.ncbi.nlm.nih.gov/35371145/). In a study of an arylsulfatase and phosphonate monoester hydrolase family, sequence networks allowed the identity threshold to be chosen, which clustered members that presumably have more similar functions [PMID 34727710](https://pubmed.ncbi.nlm.nih.gov/34727710/). Taxonomic work also uses ad hoc cutoffs. One study proposed 70% amino acid identity as a genus boundary in Erythrobacteraceae [PMID 32726199](https://pubmed.ncbi.nlm.nih.gov/32726199/). Another cited a genus demarcation range of 60-85% [PMID 40833889](https://pubmed.ncbi.nlm.nih.gov/40833889/). Virus reports likewise rely on species demarcation thresholds, which differ by family [PMID 36653663](https://pubmed.ncbi.nlm.nih.gov/36653663/), [PMID 39636458](https://pubmed.ncbi.nlm.nih.gov/39636458/), [PMID 31784911](https://pubmed.ncbi.nlm.nih.gov/31784911/).

The corpus's caution that the 50% identity "protein family" cutoff is conventional and not a biological boundary is consistent with this literature. The cutoffs in the candidate papers range from 40% (some P450 families) to 70% (the Erythrobacteraceae genus boundary), so no single value is universal. The corpus's counts are descriptive of one dataset and one tool. MMseqs2 clustered 815,571 PaperBLAST sequences into 628K clusters at 90%, 345K at 50% and 215K at 30% identity. Singletons made up 83.3%, 67.5% and 62.8% of clusters at those thresholds. None of the candidates measure singleton shares or cluster counts in a comparable sequence collection, so those figures are novel here and cannot be checked against these papers.

The corpus does not test the threshold-free approach described in [PMID 11391012](https://pubmed.ncbi.nlm.nih.gov/11391012/). Its open directions, which include re-clustering at intermediate thresholds and comparing 50% clusters with curated family databases, would address the arbitrariness problem that paper raises. They would extend it to a large, mostly singleton collection.

## Cluster counts across thresholds

MMseqs2 ([[entities/mmseqs2]]) clustered 815,571 PaperBLAST protein sequences at three identity thresholds. The report reads the 90% level as low strain-level redundancy, the 50% level as protein-family level, and the 30% level as superfamily level. [src: paperblast_explorer]

| Identity | Clusters | Report's reading | Singleton share |
|---|---|---|---|
| 90% | 628K (77%) [src: paperblast_explorer]; file has 628,441 rows [src: paperblast_explorer] | low strain-level redundancy [src: paperblast_explorer] | 83.3% [src: paperblast_explorer] |
| 50% | 345K [src: paperblast_explorer]; file has 344,981 rows [src: paperblast_explorer] | protein family level [src: paperblast_explorer] | 67.5% [src: paperblast_explorer] |
| 30% | 215K [src: paperblast_explorer]; file has 214,534 rows [src: paperblast_explorer] | superfamily level [src: paperblast_explorer] | 62.8% [src: paperblast_explorer] |

At 90% identity most sequences are already non-redundant at the strain level. A majority of clusters are still singletons at 30%. [src: paperblast_explorer]

## Large clusters

The largest 90% cluster is actin, with 212 members. At 50% identity the largest families are housekeeping proteins: HSP70/BiP with 650 members, GAPDH with 609, enolase with 552 and GroEL with 443. At 30% identity, cumulative capture curves show that relatively few large superfamily clusters capture a substantial fraction of sequences. A long tail of singleton families accounts for the remainder. [src: paperblast_explorer]

## Cutoffs are arbitrary

The 50% cutoff for "protein family" is conventional. It does not match a universal biological boundary. [src: paperblast_explorer] Cutoffs can also miss real biology. The core_gene_tradeoffs report cautions that a 90% identity threshold for DIAMOND matching may miss rapidly evolving genes. [src: core_gene_tradeoffs] The alphafold_msa_annotation report notes a related limit: it looked up multiple sequence alignment (MSA) depth only for each gene cluster's representative. That ignores within-cluster diversity, so the representative may have higher or lower MSA depth than the typical member. [src: alphafold_msa_annotation]

## Cluster unit versus family unit

The gene_function_ecological_agora report shows that sequence-cluster resolution can fail to reproduce a family-level result. It did not reproduce Alm 2006 at sequence-cluster resolution. It calls this a negative result, not a methodology failure. Alm, Huang & Arkin (2006) counted distinct histidine kinase (HK) genes per genome at the HK family level. Each UniRef50 typically corresponds to a single HK protein variant, so it cannot aggregate to the family. The negative result rules out the simpler view that any sequence-cluster-level method will reproduce Alm 2006. [src: gene_function_ecological_agora]

The same report separates its UniRef50-level falsification of carbohydrate-active enzyme (CAZyme) horizontal gene transfer (HGT) from literature (Liu et al 2024; Hameleers et al 2024). That literature describes rapid CAZyme HGT at polysaccharide utilization locus (PUL) or family aggregation level. The report expects that aggregating UniRef50s into KEGG ortholog (KO) families will give much larger effect sizes. This remains a prediction for the next phase, not a result. [src: gene_function_ecological_agora] See also [[concepts/paralog-expansion-and-gene-copy-number-constraint]] and [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].

## Open Directions

- Re-run the PaperBLAST clustering at more thresholds, for example 40% and 70%. Check whether singleton fractions and the largest families change smoothly or jump. This would test how much the 50% cutoff shapes family counts.
- Aggregate the UniRef50 HK clusters to HK family level and repeat the Alm 2006 test. This would show whether the lost signal comes from the cluster unit.
- Carry out the planned KO aggregation of the HGT analysis. Compare its effect sizes with the UniRef50 ones to test the stated expectation.
- Measure within-cluster MSA depth variation, not just the representative's depth. This would size the representative-sequence bias.
- Compare the 90% DIAMOND matches with a looser threshold for fast-evolving genes. This would show how many genes the 90% cutoff misses.
