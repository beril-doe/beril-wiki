---
type: "Concept"
description: "How over-representation of well-studied taxa, representative-only sampling and reference-genome annotation quality bias estimates of the bacterial annotation gap and its resolution across organisms; stops at the specific analyses' caveats."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Reference-database coverage and phylogenetic bias in annotation-gap estimates

This page covers how reference-database coverage and phylogenetic bias affect estimates of the bacterial annotation gap. Several reports show that well-studied taxa are over-represented and that reference-genome annotation quality changes how many gaps resolve. [src: alphafold_msa_annotation, annotation_gap_discovery] One report also keeps only gene clusters that map to a non-UPI UniProt accession. [src: alphafold_msa_annotation] The evidence is mostly author-stated caveats plus one organism-level comparison of 14 organisms, so it shows the direction of bias more than its size. [src: annotation_gap_discovery]

## Coverage of the reference bridge

The AlphaFold-based analysis starts from 132,531,501 gene clusters in the KBase Data Lakehouse table kbase_ke_pangenome.gene_cluster. Of these, 38,804,903 (29.3%) have a real UniProt accession via bakta_annotations.uniref100. Also out of the 132,531,501 total clusters, 38,051,842 (28.7%) bridge to kescience_alphafold.alphafold_msa_depths (MSA = multiple sequence alignment). The remaining 70.7% lack UniRef100 IDs (IDs = identifiers) or carry UniParc-only (UPI-prefixed) identifiers with no AlphaFold entry. Only clusters with a non-UPI UniProt accession enter the analysis. [src: alphafold_msa_annotation]

The covered share is not random. Organisms with established reference proteomes, such as E. coli, Pseudomonas and Bacillus, are over-represented in UniProt, so the analysis favours better-studied diversity. The report suggests the gap for the remaining 70.7% is likely larger. It also says the 71% without AlphaFold entries skews toward poorly characterised organisms. [src: alphafold_msa_annotation]

Two further limits affect the same estimate. MSA depth comes from the cluster representative only, which may have higher or lower depth than a typical member. The AlphaFold database is a single version-6 snapshot, so new UniProt entries may change depths. [src: alphafold_msa_annotation]

## Over-representation of well-studied taxa

The pattern recurs in other datasets. The 293K genomes are imbalanced, with Pseudomonas and E. coli over-represented, which affects core gene counts and MSA depth distributions. [src: alphafold_msa_annotation] A separate genome dataset has 57K clinical genomes against 384 plant_microbiome genomes. [src: gc_ecotype_ecology] See [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]]. A copy-number study chose 24 species for 50–300-genome coverage, which oversamples clinically important and well-studied taxa. [src: gene_copy_number_variation] BacDive phenotype testing is likewise dense for Pseudomonas and E. coli and sparse for poorly studied species. [src: bacdive_phenotype_metal_tolerance] PaperBLAST has more bacterial organisms (6,000), but Eukarya dominate by gene count (291K) because human and model-organism genes are over-represented. [src: paperblast_explorer]

## Annotation depth varies by organism

Dark genes are not evenly spread. Some Fitness Browser species have more than 35% hypothetical genes and others fewer than 15%. The report attributes this to annotation depth, not true functional content. Its 24.9% dark gene fraction matches published estimates of 25–40% hypothetical genes in typical bacterial genomes. The dark-gene count (57,011) probably overestimates uncharacterised genes, because databases such as UniProt, InterPro and recent NCBI updates were not checked. [src: functional_dark_matter]

Archaea show the strongest case. Methanococcus strains S2 and JJ account for 55% of truly dark genes. The report attributes this to archaeal proteins being systematically underrepresented in reference databases compared to bacteria. It argues that even the "annotation lag" category underestimates true novelty in archaea, citing Makarova et al. (2019). Some bakta "hypothetical protein" calls may be false negatives that failed to match the PSC database version tested (v6.0). [src: truly_dark_genes] See [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]] and [[concepts/statistical-power-and-database-coverage-gap-for-archaeal-trait-analyses]].

## Annotation quality and gap resolution across organisms

In the annotation-gap discovery report, resolution ranged from 20% in Bacteroides thetaiotaomicron to 71% in Klebsiella michiganensis. Organisms with better-annotated reference genomes and stronger Fitness Browser coverage had higher resolution. [src: annotation_gap_discovery]

| Organism | Gaps | Resolved | Rate |
|---|---|---|---|
| K. michiganensis (Koxy) | 7 | 5 | 71.4% [src: annotation_gap_discovery] |
| Marinobacter (Marino) | 12 | 8 | 66.7% [src: annotation_gap_discovery] |
| Azospirillum brasilense (azobra) | 21 | 13 | 61.9% [src: annotation_gap_discovery] |
| Herbaspirillum seropedicae (HerbieS) | 17 | 10 | 58.8% [src: annotation_gap_discovery] |
| E. coli Keio | 7 | 4 | 57.1% [src: annotation_gap_discovery] |
| B. thetaiotaomicron (Btheta) | 15 | 3 | 20.0% [src: annotation_gap_discovery] |

The report links the lowest rate to B. thetaiotaomicron's divergent Bacteroidetes metabolism and its phylogenetic distance from the proteobacterial majority. This is consistent with a phylogenetic effect but rests on one organism. Twelve of the 14 organisms are Proteobacteria, which limits generalizability. The sole Bacteroidetes had the lowest rate, which suggests the approach may work less well for distant clades with divergent metabolism. Per-organism counts are small. Fitness significance also depends on the |fitness| threshold and experiment count, so organisms with fewer carbon-source experiments have less power. The report proposes that extending the pipeline to all 48 Fitness Browser organisms would increase statistical power for pangenome co-occurrence analysis and may resolve more gaps through phylogenetic proximity. [src: annotation_gap_discovery] See [[entities/bacteroides-thetaiotaomicron]] and [[entities/klebsiella-michiganensis]].

A related caution comes from the pathway-dependency report. It attributes a small conservation gap between pathway categories to its 7 Fitness Browser organisms being well-studied models with near-complete, well-annotated core genomes. It reads 24 of 161 pathways (14.9%) that GapMind scores incomplete, yet whose mapped genes are fitness-important, as suggesting annotation gaps or salvage routes. [src: pathway_capability_dependency] In the metal-ecology report, missing Pfam clan evidence for ZnuA and MntH reflects an annotation gap for substrate-binding metal transporters, not a gene-list problem. [src: comprehensive_metal_ecology]

## Gaps that depend on the annotation tool

Some "gaps" are specific to one annotation source. Of 2,185 genomes with no eggNOG pqq, 1,288 (59%) have at least one bakta PQQ (pyrroloquinoline quinone) product, which the report identifies as annotation gaps. The remaining ~24% of xoxF carriers genuinely lack PQQ evidence and are candidates for further study. [src: lanthanide_methylotrophy_atlas] See [[concepts/pqq-cofactor-biosynthesis-support-in-xoxf-bearing-genomes]]. Similarly, 45% of 651 Pseudomonas aeruginosa genomes in PROTECT are unannotated for T3SS (type III secretion system) effectors because of a GenomeDepot gene-name coverage gap. [src: cf_formulation_design] Genus-level functional annotation in the ENIGMA SSO data covers only 21% of total reads (65 of 1,038 genera), so process abundance estimates are lower bounds. [src: enigma_sso_asv_ecology]

## Open Directions

- Re-run the AlphaFold MSA depth analysis with a taxonomically balanced subsample, or with weights by genus, to see how much the 29.3% bridge coverage shifts the depth distributions.
- Compare annotation-gap resolution rates in a larger, non-Proteobacterial organism set, such as all 48 Fitness Browser organisms. This would test whether Bacteroides thetaiotaomicron's 20% is a clade effect.
- Characterise the 70.7% of clusters without a UniRef100 bridge by taxon, to test the claim that they skew toward poorly characterised organisms.
- Re-check dark genes in Methanococcus and other archaea against UniProt, InterPro and newer bakta database versions to separate annotation lag from real novelty.
- Use more than the representative sequence per cluster when looking up MSA depth, to measure the representative-sequence bias.
