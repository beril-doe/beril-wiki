---
type: "Concept"
description: "Covers measuring whether acquired gene families are mobile-element machinery or cargo, via per-cluster product keywords and gene-neighborhood scans, and what these measures cannot detect."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/cog_analysis__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Mobile genetic element context of horizontally acquired gene families

This page covers how the corpus asks whether acquired gene families are mobile-element machinery or cargo carried by mobile elements. The two main tools are per-cluster product keywords and gene-neighborhood scans. The atlas analysis in gene_function_ecological_agora finds near-zero machinery rates and a photosystem II (PSII) neighborhood rate at baseline. [src: gene_function_ecological_agora] Other reports offer keyword screens, inferences or caveats about mobile elements, and several rely on proxies because direct mobile-element annotation was unavailable. [src: plant_microbiome_ecotypes]

## Literature Context

The candidate papers show that horizontally acquired genes are often carried as cargo inside defined mobile genetic elements (MGEs), and that finding that cargo requires genomic-context analysis. A census of 6,549 Tn7-like transposons found that 96% carry at least one cargo gene. That cargo is significantly enriched in nested MGEs such as insertion sequences and toxin-antitoxin modules, and in recombination, anti-MGE defense and antibiotic-resistance genes. It also includes central carbon metabolism enzymes [PMID 34872347](https://pubmed.ncbi.nlm.nih.gov/34872347/). That work depended on a computational method for delineating transposon boundaries, because cargo is hard to separate from its surrounding context. In Vibrionaceae, CRISPR-Cas systems were found predominantly within MGEs (genomic islands, plasmids and transposon-like elements), and a mini type I-F system was always associated with Tn7-like transposons. Phylogenetic analysis indicated these systems were acquired by horizontal gene transfer [PMID 30717668](https://pubmed.ncbi.nlm.nih.gov/30717668/). Related work shows that mosaic integrative and conjugative elements (ICEs) can recombine and carry resistance cargo. One example is the roughly 110 kb ICESag236 from two clinical Streptococcus agalactiae strains [PMID 27621174](https://pubmed.ncbi.nlm.nih.gov/27621174/). Long-read target-enrichment sequencing (TELSeq) recovered MGEs and cargo genes flanking low-abundance resistance genes in metagenomes. Short-read metagenomics could not do this, and the authors read the flanking context as indicating possible transfer across taxa [PMID 36324140](https://pubmed.ncbi.nlm.nih.gov/36324140/). In Mycobacterium abscessus, a toxin-antitoxin system inside an MGE likely enforces retention of the MGE and its cargo. This was shown in two clinical strains, and the authors describe the mechanism as similar to postsegregational killing [PMID 42867246](https://pubmed.ncbi.nlm.nih.gov/42867246/).

The corpus's keyword results are consistent with this picture in a limited way. In the costly_dispensable_genes report, costly+dispensable genes were more likely than costly+conserved genes to carry mobile-element product keywords (OR=7.45, p=4.6e-71). That is an annotation-text enrichment, not evidence that these genes sit next to MGE machinery or inside nested MGEs. It is compatible with the enrichment of insertion sequences and recombination genes reported in Tn7-like cargo [PMID 34872347](https://pubmed.ncbi.nlm.nih.gov/34872347/), but it does not test it. The report's own proposed genomic-island and tRNA-proximity analysis would be the comparable step.

The gene_function_ecological_agora results sit in tension with how the literature establishes mobility. The report found 0.57% (Mycobacteriaceae mycolic-acid), 0.00% (PSII) and 0.00% (PUL) MGE-machinery fractions among recent gains. It concluded that these genes flow by chromosomal recombination and ICEs rather than phage transduction. The papers above show that cargo is identified through context, not through machinery keywords on the cargo itself. Absence of machinery keywords therefore does not exclude MGE carriage, and the report concedes that keywords miss cargo. Only the PSII neighborhood scan was completed, and it found 10.91% of focal features with an MGE neighbor within ±5kb, close to the Poisson expectation of about 10.6%. For PUL and mycolic acid the non-phage-borne conclusion rests on machinery absence alone, and the ICE explanation rests on literature rather than the report's own data. The ICE literature here (for example [PMID 27621174](https://pubmed.ncbi.nlm.nih.gov/27621174/)) shows ICEs carrying cargo, but it concerns streptococci and does not test PUL transfer.

The report's reading of the CRISPR-Cas recent skew as mobile-element-borne agrees with the Vibrionaceae finding that CRISPR-Cas systems sit predominantly on MGEs [PMID 30717668](https://pubmed.ncbi.nlm.nih.gov/30717668/). The corpus's per-cluster and PSII scan approach is a coarse, scalable measure. The context-based methods in the papers suggest what would extend it: ICE-aware and boundary-aware detection.

## Two measurement substrates

The gene_function_ecological_agora report (P4-D2) measures mobile genetic element (MGE) transport with two independent substrates. One is per-cluster MGE-machinery, which asks whether the KEGG ortholog (KO) encodes an MGE protein itself. The other is gene-neighborhood MGE-cargo, which asks whether the KO sits within ±5kb of MGE machinery in genome assemblies. [src: gene_function_ecological_agora]

The machinery signal uses `bakta_annotations.product` keyword matching. The keywords cover phage, transposase, integrase, plasmid, IS-element, recombinase and conjugation, applied across all 132M gene_clusters. The per-KO × genus fraction is MGE-flagged clusters divided by KO-bearing clusters. It was tagged onto 7.95M recent-gain events. Atlas-wide, 1.37% of KO-bearing gene_clusters carry MGE-context products (248,908 of 18,204,007). Biome-stratified rates were similar (~1.1–2.0%), with no strong biome-specific elevation. [src: gene_function_ecological_agora]

The neighborhood analysis pulls coding sequence features ±5kb on the same contig from `kbase_genomes.feature` and `contig_x_feature`. It maps neighbors to gene clusters through `kbase_genomes.name` and `gene_genecluster_junction`, then flags MGE by Bakta product. The report presents this cross-walk as a demonstrated method for GTDB-scale cargo analysis. It was demonstrated on PSII only. [src: gene_function_ecological_agora]

## Results for the pre-registered KO sets

Machinery rates were near zero for all three pre-registered sets, so these KOs are not themselves phage, transposase, integrase or plasmid genes. [src: gene_function_ecological_agora] The values were:

| KO set | Recent gains | Mean MGE-machinery fraction |
|---|---|---|
| Mycobacteriaceae × mycolic-acid | 6,683 | 0.57% [src: gene_function_ecological_agora] |
| Cyanobacteriia × PSII | 236 | 0.00% [src: gene_function_ecological_agora] |
| Bacteroidota × PUL (polysaccharide utilization locus) | 1,023 | 0.00% [src: gene_function_ecological_agora] |

Regulatory KOs have a ~10× higher machinery rate (4.13%) than metabolic (0.37%) or mixed (0.27%) KOs. The report calls this consistent with transposon-bound and phage-bound regulators. [src: gene_function_ecological_agora]

For PSII, 10.91% of focal features have at least one MGE neighbor within ±5kb. A Poisson baseline with p = 0.014 and about 8 neighbors predicts ≈10.6%. The report therefore finds no MGE-cargo enrichment. The mean MGE-neighbor fraction is 1.65%, close to the atlas rate of 1.37%. [src: gene_function_ecological_agora]

Individual PSII subunits vary from 3.5% to 22.1%. The report calls this biological texture suggesting differential mobility, while the ensemble mean sits at baseline. [src: gene_function_ecological_agora] The examples it gives:

| KO | Features | With MGE neighbor |
|---|---|---|
| K02720 (PsbZ) | 1,769 | 22.1% [src: gene_function_ecological_agora] |
| K02718 (PsbX/M) | 1,500 | 15.5% [src: gene_function_ecological_agora] |
| K02704 (PsbB, CP47) | 1,794 | 14.2% [src: gene_function_ecological_agora] |
| K02703 (PsbA, D1, RC) | 4,217 | 13.7% [src: gene_function_ecological_agora] |
| K02710 (PsbE) | 1,188 | 12.6% [src: gene_function_ecological_agora] |
| K02716 (PsbV) | 1,386 | 3.5% [src: gene_function_ecological_agora] |

The report concludes the atlas KOs are not phage, transposase, integrase or plasmid cargo. It confirms all three pre-registered atlas KOs as not phage-borne using per-cluster machinery (0%, 0%, 0.57%) plus the PSII neighborhood at random baseline. It states that the at-baseline PSII result rules out PSII gains travelling as phage/MGE cargo. It reads the results as consistent with literature that mycolic-acid, PSII and PUL genes flow by chromosomal recombination and integrative conjugative elements (ICEs), not phage transduction. The literature cited is Marrakchi 2014 for chromosomal mycolic-acid operons and Sonnenburg 2010 for ICE-mediated PUL transfer. The report's final synthesis calls the atlas mechanism-informed: the KOs are not phage-borne, and literature implicates ICEs and chromosomal recombination. Its headline synthesis lists non-phage-borne status among properties of 3 of 4 confirmed hypotheses that survive D2 annotation-density residualization. [src: gene_function_ecological_agora] The literature points come from the report, not from these measurements.

## Related keyword and inference evidence from other reports

Keyword screens elsewhere find mobile-element signal in other gene classes. Costly+dispensable genes are 7.45x more likely than costly+conserved genes to contain mobile-element description keywords (OR=7.45, p=4.6e-71). That report proposes genomic context analysis, looking for clustering in genomic islands, near tRNA genes or at scaffold edges. [src: costly_dispensable_genes] See [[concepts/mobile-element-origin-of-costly-non-conserved-genes]]. The cog_analysis report reads the L enrichment (+10.88%) as suggesting most genomic novelty comes from mobile elements. [src: cog_analysis] That is an interpretation of an enrichment, not a direct measurement.

Other reports infer mobility from singleton or proximity patterns. In phage_defense_arsenal, accessory-enriched defense systems had singleton fractions 1.5–1.8× above the 37.9 % background baseline. The report interprets this as consistent with active horizontal transfer of defense loci through mobile genetic elements. [src: phage_defense_arsenal] In truly_dark_genes, 12.0% of 4,394 truly dark genes in ICA (independent component analysis) organisms are within 2 genes of a mobile element. The report treats this proximity, with shorter sequences, accessory genome enrichment, higher GC deviation and narrow taxonomic breadth, as convergent evidence for recently acquired, rapidly evolving novel biology rather than annotation lag. [src: truly_dark_genes] The gene_function_ecological_agora report reads the CRISPR-Cas recent-skew (58.7% recent, 24.5× recent-to-ancient ratio) as consistent with dispersal primarily via mobile-element-borne transfers, aligning with Metcalf et al. 2014. [src: gene_function_ecological_agora] These are interpretations of indirect signals.

Some results point away from recent mobility. The Fitness Browser (FB) results suggest AMR genes in its predominantly environmental organisms are well-integrated intrinsic genes, not recently acquired mobile elements. [src: amr_pangenome_atlas] The amr_strain_variation report suggests putatively acquired AMR genes are more often clonally inherited within lineages than randomly acquired by horizontal gene transfer (HGT). [src: amr_strain_variation] In metal ecology, median NCBI mobile-element fractions were 0.000 in both double-signal KOs (n=13) and controls (n=10; p = 0.062). [src: comprehensive_metal_ecology] See [[concepts/horizontal-transfer-signatures-of-metal-resistance-genes]].

## What these measures cannot detect

- **Cargo without synteny.** Bakta product-keyword matching detects MGE machinery genes but not cargo genes carried on MGEs without synteny analysis. [src: gene_function_ecological_agora]
- **Keyword limits.** The machinery signal is keyword matching on Bakta product names, so it reflects only products annotated with those terms. [src: gene_function_ecological_agora]
- **ICE transfer.** The gene-neighborhood cargo analysis cannot detect ICE-mediated transfer for Bacteroidota PUL. [src: gene_function_ecological_agora] The PUL and mycolic neighborhood scans were not completed. [src: gene_function_ecological_agora] The report deferred the PUL scan because of scale and cited literature consensus on ICE-mediated transfer (Sonnenburg 2010). [src: gene_function_ecological_agora]
- **Proxy limits.** Without GeNomad mobile-element annotations, the plant microbiome report assessed HGT indirectly. Strong transposase co-occurrence alongside lower-than-baseline singleton enrichment illustrates proxy limitations. [src: plant_microbiome_ecotypes] It used transposase/integrase singletons and MGnify mobilome aggregates, and proposes replacing them with direct annotations when GeNomad predictions become available. [src: plant_microbiome_ecotypes]
- **Co-occurrence.** AMR gene co-occurrence in islands does not prove co-selection. It may reflect linkage on one mobile element without functional synergy. [src: amr_strain_variation]
- **Genome-level GC.** The gc_ecotype_ecology report analyzes only genome-level GC. Within-genome heterogeneity, including mobile elements, is not analyzed and might amplify or contradict the signal. [src: gc_ecotype_ecology]
- **Copy-number mechanisms.** The gene_copy_number_variation report does not test direct positive selection on copy number. One alternative it names is adaptive genes physically near mobile elements. [src: gene_copy_number_variation] Distinguishing the alternatives would require dN/dS on paralog pairs and mobile-element context data. [src: gene_copy_number_variation] The report also proposes splitting COG L clusters (COG = clusters of orthologous groups) into IS-element loci and true DNA repair loci (recA, mutL, uvr*). It would use `bakta_amr` or `genomad_mobile_elements` cross-references, if available in the current migration state, to test whether the signal is transposase-driven. [src: gene_copy_number_variation] See [[concepts/mechanisms-and-confounders-of-copy-number-variation-in-pangenomes]].
- **Missing table.** Catalog verification found `genomad_mobile_elements` is not ingested in the KBase Data Lakehouse. [src: gene_function_ecological_agora]

## Scale failures and deferred scans

The Bacteroidota PUL neighborhood scan failed. Even the SusC/SusD canonical-only set of 2 KOs gave 723K focal features × 210K contigs, and a 1.3GB serialized Stage 5 result exceeded `spark.driver.maxResultSize`. Sampling 309 random Bacteroidota species still gave 80K focal features × 21K contigs × ~105 features/contig. The Stage 6 pandas merge reached ~24M rows × 9 cols and ran out of memory on the 9GB DataFrame. The Mycobacteriaceae sampled run never started. [src: gene_function_ecological_agora] See [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses]].

The report shipped without these scans. It asserts they would refine the picture but not change the headline. It holds that the per-cluster result (0%/0.57%) suffices for the non-phage-borne conclusion. That sufficiency claim sits beside the stated limit that keyword matching cannot detect cargo. Scaling would need batched processing of ~10K focal features per chunk, or a full-Spark Stage 6 spatial filter. The report estimates ~1-2 days of additional engineering. [src: gene_function_ecological_agora]

## Open Directions

- Complete the batched or full-Spark neighborhood scan for Bacteroidota PUL and Mycobacteriaceae mycolic-acid. This would test the report's expectation that those scans leave the headline unchanged.
- Add an ICE-specific detector, such as relaxase or integrase-plus-conjugation-module neighborhoods, to the cargo scan. This would close the stated blind spot for PUL transfer.
- Examine the PSII subunits at the high end (K02720 at 22.1%) against a Poisson baseline per KO. This would show whether the spread of 3.5% to 22.1% exceeds chance.
- Split COG L clusters into IS-element loci and true DNA repair loci, using mobile-element annotation if available, to test whether the L signal is transposase-driven.
- Compute dN/dS on paralog pairs together with mobile-element context to separate the copy-number explanations.
- Replace the proxy-based HGT measures in the plant microbiome and truly dark gene analyses with direct mobile-element annotations once available, to check whether proximity and singleton signals hold.
