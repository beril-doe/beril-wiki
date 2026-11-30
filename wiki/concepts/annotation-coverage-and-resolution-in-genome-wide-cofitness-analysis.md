---
type: "Concept"
description: "How the coverage and uniformity of functional annotations (legacy SEED/KEGG versus InterProScan GO or Pfam) determine whether cofitness enrichment is detectable."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/amr_cofitness_networks__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/fitness_modules__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pitfalls.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Annotation coverage and resolution in genome-wide cofitness analysis

This page covers how the coverage and uniformity of functional annotations (legacy SEED/KEGG versus InterProScan GO or Pfam) determine whether cofitness enrichment is detectable. The strongest evidence is one project, amr_cofitness_networks, where swapping legacy annotations for InterProScan GO turned a null result into a significant one. [src: amr_cofitness_networks] The fitness_modules project adds a second case, where a change in annotation source and overlap threshold raised the share of annotated modules. [src: discoveries] Both are single-dataset results.

## Coverage and uniformity: the AMR cofitness case

In the antimicrobial resistance (AMR) cofitness networks, old SEED annotations detected no significant enrichment (0/280 tests significant). [src: amr_cofitness_networks, discoveries] InterProScan GO annotations (Gene Ontology) revealed it. [src: discoveries] The report gives InterProScan GO 68% gene coverage, 3.6× better than old SEED. [src: amr_cofitness_networks] See [[entities/interproscan-go-annotations]] and [[concepts/functional-annotation-of-amr-genes-and-mechanism-classification]].

The report states coverage in two ways. The text gives 68% gene coverage for InterProScan GO. The comparison table gives old SEED/KEGG coverage as 40–80% per organism and variable, against 60% uniform across all genes for InterProScan GO. [src: amr_cofitness_networks] The report does not say why the two InterProScan GO figures differ, so this page reports both and does not reconcile them. The table's other rows are below.

| Measure | Old annotations | InterProScan GO |
|---|---|---|
| Enrichment tests significant (FDR<0.05; false discovery rate) | 0 / 280 [src: amr_cofitness_networks] | 35 / 3,193 [src: amr_cofitness_networks] |
| GO terms in ≥3 organisms | 0 [src: amr_cofitness_networks] | 6 (flagella, amino acid biosynthesis) [src: amr_cofitness_networks] |
| Within-mechanism cross-organism Jaccard | 0.069 [src: amr_cofitness_networks] | 0.207 (3× higher) [src: amr_cofitness_networks] |
| Cross-mechanism cross-organism Jaccard | 0.249 [src: amr_cofitness_networks] | 0.375 (1.5× higher) [src: amr_cofitness_networks] |

The report concludes that genome-wide cofitness analyses need high-coverage, uniformly computed annotations, and that InterProScan on pangenome cluster representatives supplies them. It also reads the null-to-significant change as showing that legacy annotations are insufficient for functional genomics. The paired notebooks follow this design: SEED-based H1/H3 was null, while InterProScan H1 found flagellar and biosynthesis enrichment. For H4, old KEGG annotations and InterProScan GO were both run, and the GO run confirmed organism-specificity. [src: amr_cofitness_networks]

Not every old-annotation result was worse. Old KEGG annotations gave a p-value of 1.0 for cross-mechanism Jaccard exceeding within-mechanism Jaccard, against 4.3×10⁻¹³ with InterProScan GO. However, old KEGG found 2 mechanism-specific terms (lipoprotein, toluene tolerance) at FDR<0.05, and InterProScan GO found 0. [src: amr_cofitness_networks] This limits the claim that the new annotation is uniformly better.

## Granularity: the fitness_modules case

The fitness_modules project shows a related effect of annotation term size, though it does not compare granularity against coverage. In the first enrichment pipeline (KEGG + SEED + TIGRFam, min_annotated=3), only 8.2% of modules were annotated (92/1,116). [src: discoveries] The report's stated root cause was that KEGG KO groups (KEGG orthologs) average ~1.2 genes per term, so modules of 5-50 genes rarely have 3 genes sharing a KO. [src: discoveries, pitfalls] See [[concepts/fitness-modules-essential-genes-and-condition-specific-gene-function]] and [[entities/kegg]].

Adding PFam domains (814 terms with 2+ genes, against 88 for TIGRFam) and lowering the overlap threshold to 2 raised annotation to 79.7% (890/1,116). [src: discoveries, pitfalls] The fitness_modules report states the same change as 8% to 80%, unlocking 7.6x more function predictions. [src: fitness_modules] Predictions rose from 878 to 6,691, now covering all 32 organisms. Annotated families rose from 32 to 145 of 156 (93%). Three organisms (Caulo, Methanococcus_S2, Korea) went from 0 enrichments to 24-29 enriched modules. [src: discoveries]

The report says PFam is the dominant source because its domain-level labels match module granularity. [src: discoveries, fitness_modules] It says KEGG KOs are too gene-specific for module-level enrichment. [src: fitness_modules] The min_annotated threshold must be calibrated to the database's granularity. With gene-specific KOs, min_annotated=3 eliminates nearly all tests. With domain-level PFam, min_annotated=2 works well with FDR correction. The report argues that Fisher's exact test handles small counts correctly, and that validity comes from FDR correction across tests, not from large overlaps. [src: discoveries] See [[entities/pfam-domain-annotations]].

The two cases are different analyses, so this page does not rank their effects. The AMR case ties detectability to coverage and uniformity. The fitness_modules case ties it to the fit between term size and the gene set tested. The AMR report proposes Pfam domain-level enrichment, which may reveal more specific support-network functions than broad GO terms. Pfam has 88% coverage there, against 68% for GO. [src: amr_cofitness_networks] The fitness_modules report cautions that PFam annotations, despite the best coverage, are domain-level and may overcount functional associations. [src: fitness_modules]

## Where coverage gaps bias other analyses

Several other projects report coverage limits that shape their conclusions.

- In the ADP1 database, COG/KO/Pfam/UniRef annotations cover 34-55%. [src: acinetobacter_adp1_explorer]
- In costly+dispensable genes, SEED/KEGG cover only 56-79%, and the unannotated fraction may differ functionally. [src: costly_dispensable_genes] KEGG coverage is 20.0% in costly+dispensable genes versus 42.7% in costly+conserved genes. [src: costly_dispensable_genes]
- Truly dark genes show only 4.0% Pfam hits and 4.6% KEGG KOs, which the report reads as resistance to standard annotation. [src: truly_dark_genes]
- Annotation-gap resolution was higher in organisms with better-annotated reference genomes and stronger Fitness Browser coverage. [src: annotation_gap_discovery]
- The ENIGMA Carbon Census class-gradient design is underpowered, with ~9 callables across 83 compounds. Its directional pattern is also confounded with KEGG/ModelSEED/genome_depot annotation coverage. [src: enigma_carbon_census_1] See [[concepts/annotation-coverage-bias-in-chemical-class-callability]].
- The lanthanide atlas is bounded by eggNOG and bakta calls, so genuinely novel rare-earth-element-handling enzymes lacking KEGG/RefSeq homologs would not be detected. [src: lanthanide_methylotrophy_atlas]
- Missing or wrong KEGG annotations may underestimate genes per pathway. [src: pathway_capability_dependency]

## Open Directions

- Rerun the AMR enrichment with Pfam domains alongside InterProScan GO. This would test whether the 88% Pfam coverage and domain granularity recover the 2 mechanism-specific terms that old KEGG found and GO missed.
- Run the fitness_modules enrichment with InterProScan GO and the AMR design with min_annotated=2. This would separate threshold effects from coverage effects.
- Subsample InterProScan GO coverage within each organism to the old SEED/KEGG levels (40–80%). This would show whether uniformity or total coverage drives detectability.
- Compare enrichment between annotated and unannotated costly+dispensable genes. This would show whether the unannotated fraction hides a different functional profile.
- Document how the 68% and 60% InterProScan GO coverage figures were computed in the AMR project. This would settle which population each describes.
