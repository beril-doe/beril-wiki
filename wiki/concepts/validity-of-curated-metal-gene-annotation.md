---
type: "Concept"
description: "How reliable curated KEGG-ortholog lists and curated HMMs are for annotating metal processing and resistance genes, including cross-reactivity, weak 'other' categories, category overlaps, substrate-binding transporter gaps and absence of manual validation."
sources: ["summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md"]
---
# Validity of curated metal-gene annotation

This page covers how reliable curated KEGG-ortholog (KO) lists and curated HMMs are for annotating metal processing and resistance genes. Direct structural support is thin: 10/140 primary KOs were confirmed by metal-binding clan membership or metal-binding singleton Pfams, and the report still argues the pattern validates its list. [src: comprehensive_metal_ecology] Other reports state that manual or formal validation was not done. [src: microbeatlas_metal_ecology]

## Literature Context

The two candidate papers are single-strain genome reports. They are modest, indirect context for this page, and neither tests the validity of metal-gene annotation.

The first paper mined the genome of one soil Bacillus cereus isolate, VLR6. It used Bakta annotation with keyword screening, CARD-RGI for antibiotic resistance, and antiSMASH for biosynthetic gene clusters [PMID 42968907](https://pubmed.ncbi.nlm.nih.gov/42968907/). Annotation-based mining reported a heavy-metal-resistance gene set. The set included a zntA-annotated Pb(II)/Cd(II)/Zn(II)-class P-type ATPase homologue, a complete ars operon (arsRBC) and two czcR-family regulators [PMID 42968907](https://pubmed.ncbi.nlm.nih.gov/42968907/). The calls came from annotation text and keyword screening. The abstract does not say how reliable those calls are. Its stated caveat is that phenotypic lead-MIC determination and metabolomic or transcriptomic validation are still required before any bioactivity can be attributed to the strain or its predicted metabolites [PMID 42968907](https://pubmed.ncbi.nlm.nih.gov/42968907/). That caveat is about bioactivity, not about the metal-gene calls.

The second paper describes Burkholderia gladioli YNK-FB0053, a rapeseed rhizosphere strain. Its multi-database annotation identified genes linked to zinc homeostasis, iron acquisition and siderophore-related processes, and heavy metal resistance, among other traits [PMID 42495130](https://pubmed.ncbi.nlm.nih.gov/42495130/). The abstract does not name the metal-resistance genes or the annotation method behind them. It says that genome-based predictions for nitrogen metabolism, iron acquisition and siderophore-related traits, phytohormone biosynthesis, antibiotic resistance and biosafety need targeted biochemical validation. Heavy-metal resistance is not on that list [PMID 42495130](https://pubmed.ncbi.nlm.nih.gov/42495130/). Its confirmed phenotypes were biofilm formation, root colonization and plant growth promotion, not metal resistance [PMID 42495130](https://pubmed.ncbi.nlm.nih.gov/42495130/).

These papers fit the corpus only loosely. They show that single-genome studies report metal-resistance gene sets from annotation-based screening. They are consistent with the corpus's concern that annotation-derived calls rest on unvalidated sources. The microbeatlas_metal_ecology report did only spot checks and no manual validation of a subset, and the hub page records that. Neither paper checks metal-gene calls by BLAST against reference sequences or reports a false-positive rate. They therefore neither support nor contradict the hub's specific claims. Those claims are the 10/140 KOs (7.1%) with metal-binding clan support, the substrate-binding transporter gap for ZnuA and MntH, the 83/382 cofactor overlap, the 17% "other" category and the cross-reactivity risk. The corpus's proposed 100-cluster BLAST audit and rerun without the "other" category address questions that these abstracts leave open, so that work remains novel relative to these candidates.

## Structural-domain audit of a curated KO list

The comprehensive_metal_ecology report audited its 140 primary KOs against Pfam/InterPro domains and found that few carry metal-coordination clans. It argues this is the expected pattern. [src: comprehensive_metal_ecology]

The audit used KEGG representational state transfer (REST), UniProt and InterPro application programming interface (API) lookups. It confirmed metal-binding clan membership or metal-binding singleton Pfams for 10/140 KOs (7.1%). The clans were HMA CL0704, 4Fe-4S CL0344, Fer2/2Fe-2S CL0486, C2H2-zf CL0361 and MBB CL0193. The remaining 130 KOs had Pfam annotations but no metal-coordination clan. [src: comprehensive_metal_ecology]

Of those 130, 113 carry ATP-binding cassette (ABC) transporter scaffolds (PF00005/PF00950/PF01032), MerR/CusR/ZntR sensor Pfams, or outer-membrane efflux proteins. The report calls them mechanistically correct metal-processing proteins whose domains are substrate-binding or transport scaffolds. The report concludes that this expected pattern validates the gene-list architecture. [src: comprehensive_metal_ecology]

### Substrate-binding transporter gap

Two examples show the gap. ZnuA (K02035), a Zn²⁺ ABC importer substrate-binding component, has PF13377/PF12838 Zn-binding clusters but no curated metal-binding InterPro clan. MntH (K03322), a Mn²⁺/Fe²⁺ NRAMP transporter, has a PF07690 MFS scaffold and no metal-coordination residue motif in its Pfam family record. The report reads the missing clan evidence as an annotation gap for substrate-binding metal transporters, not a gene-list problem. [src: comprehensive_metal_ecology]

## Overlap with cofactor and vitamin categories

The report's cofactor audit finds the overlap does not threaten its specificity interpretation. It cross-referenced all 382 KEGG cofactors-and-vitamins KOs against the 730-KO curated metal list (all 5 evidence tiers), BacMet2 and Pfam clan coverage. It found 83 shared KOs. Twelve are in the primary 140 and were already excluded from the 370-KO non-metal comparison set. [src: comprehensive_metal_ecology]

The other 71 come from Tiers 3–5 or BacMet2. They sit in heme, cobalamin/cobamide, molybdopterin and biotin biosynthesis. The gene families named are hemA/B/C/D/E/G/H/J/L/N and hemQ, cobA–Q and cbiA–T, moaA/C, and bioA/B/D/F/I/U/W. The report calls them mechanistically non-metal cofactors that make cofactors for other enzymes. It says their presence in the comparison set does not alter interpretation. The effect size β is −0.029 for the full 382-KO set and for the 370-KO set. [src: comprehensive_metal_ecology]

The metal panel itself includes borderline choices. Sulfur KOs mostly encode Fe–S cluster biogenesis proteins (iscS, iscU, sufB, nifU). The report justifies aluminum by documented bacterial toxicity and dedicated resistance systems. See [[entities/aluminum]]. The list has 730 rows over 5 tiers and 24 metals. The global panel covers metals with ≥34 KOs. The Australian replication tests only the 5 metals available in NGSA geochemistry. [src: comprehensive_metal_ecology]

## HMM-based annotation and cross-reactivity

The microbeatlas_metal_ecology report relied on [[entities/amrfinderplus]] HMM detection against the NCBI Bacterial AMR Reference Gene Database. For metals, the HMMs are built from experimentally validated references such as merA/merB, arsABCDR and copABCD. Gathering thresholds balance sensitivity and specificity, with no extra identity threshold, because HMM scores are not identity values. [src: microbeatlas_metal_ecology] See also [[entities/mercury-resistance-mer-genes]] and [[entities/arsenic-resistance-ars-genes]].

The report cautions that structurally similar metalloproteases or ABC transporters could be misclassified as metal resistance proteins. It says AMRFinderPlus taxon-specific cutoffs reduce this risk. [src: microbeatlas_metal_ecology]

### Weak "other" categories

The "other" metal category holds 17% of annotated clusters. It captures metal-associated genes outside the 7 primary types and may include weaker hits. Excluding it would leave a 6-metal analysis (Hg, As, Cu, Zn, Cd, Cr, Ni only). [src: microbeatlas_metal_ecology]

Other reports show a similar pattern. The amr_pangenome_atlas "Other/Unclassified" category is 22.2%. It includes products matching no keyword set, such as ribosomal protection proteins with non-standard names and novel mechanisms. The report proposes CARD Antibiotic Resistance Ontology (ARO) mapping to reduce it. [src: amr_pangenome_atlas] See [[concepts/functional-annotation-of-amr-genes-and-mechanism-classification]].

In gene_function_ecological_agora, the "other" KO category (off-target ko04xxx and ko05xxx pathways) has the most ancient-skewed profile. The report describes this as consistent with older or eukaryotic-derived annotations passing through PROKKA → eggNOG mapping by accident. [src: gene_function_ecological_agora] In ibd_phage_targeting NB10a, 95 % of FDR-passing genes are unclassified by the gene-symbol regex. The curated 13-category classifier captures only annotated roles, so enrichment applies to the classified subset. [src: ibd_phage_targeting] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

## Reference annotation agreement

The oak_ridge_cultivation_gap report reads strong pooled annotation agreement as supporting Genome Depot KOs as a reliable reference for cultivation-coverage analysis. It notes that the per-genome gap is consistent with annotation-pipeline sensitivity differences rather than systematic disagreement on which functions are present. [src: oak_ridge_cultivation_gap] This concerns a different annotation source from the metal HMMs above.

## Absence of validation

Several reports state that validation was missing, partial or inconclusive.

- microbeatlas_metal_ecology performed no manual validation of a subset. [src: microbeatlas_metal_ecology] It performed only spot checks, not formal AMRFinderPlus validation. [src: microbeatlas_metal_ecology]
- The spot checks of arsD and merP showed expected distributions, high in contaminated-environment genera and lower in strict aerobes. The report counts this as informal support. [src: microbeatlas_metal_ecology]
- That report also argues that leave-one-metal-out analysis S1 shows multiple metal types contribute, so one category's spurious annotations would not explain the result. [src: microbeatlas_metal_ecology]
- metal_specificity did not complete its planned validation against the [[entities/fitness-browser]] specificphenotype table's condition-specificity annotations. [src: metal_specificity]
- amr_fitness_cost could not validate macrolide, glycopeptide and polymyxin classes. [src: amr_fitness_cost]
- bacdive_metal_validation was inconclusive on metal-utilization phenotypes because only 24 records matched. [src: bacdive_metal_validation]
- pgp_pangenome_ecology did not functionally validate annotated pqqC clusters or filter truncations, frameshifts and pseudogenization. [src: pgp_pangenome_ecology]
- metal_fitness_atlas found that repertoire prediction failed validation. Gene presence/absence does not predict metal tolerance, and the report says a regulatory or expression-based model is needed. [src: metal_fitness_atlas]

## Tensions

- The comprehensive_metal_ecology report counts the low clan coverage as validation of its gene list. [src: comprehensive_metal_ecology] Only 10/140 KOs were confirmed by clan membership or metal-binding singleton Pfams. [src: comprehensive_metal_ecology]

## Open Directions

- Run the proposed 100-cluster BLAST sample of AMRFinderPlus metal annotations, stratified by metal type, to measure the false positive rate that is currently unquantified.
- Re-run the metal analyses with and without the "other" category and report the effect on the 6-metal result.
- Add substrate-binding transporter evidence (for example curated ZnuA and MntH family models) to the structural audit, to close the gap for transporters without metal clans.
- Map the 22% Other/Unclassified AMR class to CARD ARO terms and check how many entries are reassigned.
- Complete the Fitness Browser specificphenotype comparison to validate condition specificity.
