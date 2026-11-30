---
type: "Concept"
description: "How many genes labelled hypothetical are resolved by newer annotation pipelines versus remain unannotated, the properties of those that resist, and where archaeal and database-coverage bias enters; stops short of experimental function assignment."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/alphafold_msa_annotation__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Reannotation lag versus genuinely unannotatable dark genes

This page covers how many genes labelled hypothetical are resolved by newer annotation pipelines and how many remain unannotated. In the functional_dark_matter analysis, a newer pipeline (Bakta) assigns product descriptions to most dark genes that have pangenome links, and a smaller residue stays hypothetical. [src: functional_dark_matter, discoveries] The truly_dark_genes report decomposes the 57,011 Fitness Browser (FB) dark genes into annotation-lag, truly dark and unlinked categories. Archaeal coverage bias enters through that decomposition: Methanococcus strains dominate the truly dark set. [src: truly_dark_genes]

## Literature Context

The one candidate paper bears on the hub's subject, which is how much of the hypothetical fraction of genomes can be given a function. It reports that the function of about 35% of genes in a genome is currently unknown, and it calls this fraction "genomic dark matter" [PMID 24728961](https://pubmed.ncbi.nlm.nih.gov/24728961/). The authors screened the genomes of more than 5,500 microorganisms for hypothetical proteins located near known cellulases. They synthesized and expressed 17 putative cellulase genes. These genes had too little sequence similarity to known cellulases for traditional similarity-based annotation to identify them. Eleven of the 17 (65%) showed significant activity towards at least one cellulose or lignocellulosic substrate [PMID 24728961](https://pubmed.ncbi.nlm.nih.gov/24728961/). This is a small set of enzymes, tested in vitro, and the paper is an abstract-level source here. It still shows that gene context can assign function to genes that sequence similarity cannot [PMID 24728961](https://pubmed.ncbi.nlm.nih.gov/24728961/).

The corpus findings are consistent with that paper's framing and extend it in a different direction. The paper's roughly 35% unknown fraction is a general genome-level estimate. The corpus gives a measured decomposition for Fitness Browser dark genes. Bakta v1.12.0 reclassifies 33,105 (83.7%) of 39,532 dark genes that have pangenome links. 6,427 stay hypothetical in both pipelines, and 17,479 unlinked genes could not be assessed. This suggests that much of the dark fraction reflects reannotation lag in databases rather than a lack of any signal. The two sources do not conflict, because they measure different things. The paper's approach is a context-based, experimental route to function for genes that resist similarity annotation. The corpus counts what newer similarity-based pipelines resolve and stops short of experimental function assignment.

The residue that resists is where the paper's method is most relevant. The corpus reports that 41% of neighbors of truly dark genes are also hypothetical. It also reports that only 246 of 6,427 (3.8%) truly dark genes have zero annotation clues. Genomic neighborhood is therefore an available signal for these genes. The corpus's proposal to use high cofitness (r > 0.97) to map operonic structure in Methanococcus follows the same logic as the paper's neighborhood strategy. The paper did not test that proposal, and it did not test archaeal genes. The paper's 65% success rate comes from cellulase candidates only. It should not be assumed to carry over to the truly dark set, which is shorter and less conserved. The corpus's archaeal database-coverage bias claim, and its horizontal-gene-transfer interpretation of the residue, have no support or challenge in this candidate and remain novel relative to it.

See also [[concepts/annotation-source-disagreement-and-coverage]].

## How much is annotation lag

Bakta v1.12.0 (DB v6.0) annotations for 132.5M pangenome cluster representatives were cross-referenced against the 57,011 dark-gene catalog. [src: functional_dark_matter] Of 39,532 dark genes with pangenome links, 33,105 (83.7%) are reclassified by Bakta as not hypothetical. Its PSC/PSCC pipeline gives them a product description where the FB had only "hypothetical protein". [src: functional_dark_matter, discoveries, truly_dark_genes] This represents 58.1% of all dark genes. [src: functional_dark_matter] These two percentages have different denominators: 83.7% is of dark genes with pangenome links, and 58.1% is of all dark genes. The digest headline that only 16.3% of "dark matter" resists modern annotation pairs with the 83.7% figure of the linked genes [src: discoveries], so it should not be read as a share of all dark genes. All 100 top prioritized candidates gain Bakta product descriptions. Examples are Homogentisate 1,2-dioxygenase HmgA (MR-1 rank 8), Cell division proteins ZapE/ZapC (MR-1 ranks 13/16), N-acetylglucosamine kinase (MR-1 rank 26) and BolA family iron metabolism protein IbaG (Keio rank 31). [src: functional_dark_matter] See [[entities/bakta]].

### Three-way decomposition

The truly_dark_genes report splits the 57,011 dark genes into three categories [src: truly_dark_genes]:

| Category | Genes | Meaning |
|---|---|---|
| Annotation-lag | 33,105 | Bakta v1.12.0 provides annotation, read as a database vintage problem [src: truly_dark_genes] |
| Truly dark | 6,427 | Both FB and Bakta call them hypothetical [src: truly_dark_genes] |
| Unlinked | 17,479 | No pangenome link, so Bakta status is unknown [src: truly_dark_genes] |

The report says the 57,011 → 6,427 reduction separates annotation lag from genuine novelty and gives a tractable experimental target set. The sparse annotation landscape comprises 5,870 unique truly dark gene clusters. [src: truly_dark_genes] The functional_dark_matter report reads the Bakta results as independent validation of its experimental prioritization. It states that dark genes with the strongest fitness effects tend to be annotated in UniProt but absent from the FB annotation vintage. Adding has_bakta_annotation as a 7th evidence flag changed the darkness tier of 18,019 genes. The largest shifts were from T4 Penumbra to T5 Dawn, as genes gained their final missing evidence line. [src: functional_dark_matter]

Bakta's AMRFinderPlus (antimicrobial resistance, AMR, annotation) assigns AMR annotations to 5 dark genes. They are a MerF mercury resistance transport protein in Marinobacter, a YbtP yersiniabactin transporter in Klebsiella oxytoca, an Asr acid resistance protein in K. oxytoca, an HdeD-GI heat resistance membrane protein in Pseudomonas stutzeri and an S8 family peptidase in PV4. [src: functional_dark_matter] See [[entities/amrfinderplus]].

## What resists

Just 6,427 genes are truly dark, with both FB and Bakta calling them hypothetical protein. [src: discoveries] They are structurally distinct from the comparison genes:
- They are shorter, at 121 vs 194 aa. [src: discoveries]
- They are less conserved, at 43% vs 73% core. [src: discoveries]
- They have fewer orthologs, at 29% vs 64%. [src: discoveries]
- They have higher GC deviation, d=0.247. [src: discoveries]

The report calls these properties consistent with recent horizontal gene transfer (HGT) outpacing annotation databases. In support, 41% of their neighbors are also hypothetical, and 12% are within 2 genes of mobile elements such as transposases, integrases and phage proteins. The report suggests dark genes concentrate in recently acquired genomic islands, which is a hypothesis. [src: discoveries] See [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]] and [[concepts/sequence-composition-and-conservation-of-unannotatable-genes]].

The truly dark rate of 16.3% (6,427/39,532) aligns with bacterial ORFan prevalence estimates of 10-30% (Siew & Fischer 2003). The report concludes that a hard core of genuinely novel proteins persists even as databases grow. [src: truly_dark_genes]

Other costly-gene work fits this pattern. Costly+dispensable genes are 20% shorter (r=0.170) and 24pp less likely to have SEED annotations. [src: costly_dispensable_genes] In ADP1, 33% of essential genes have COG (clusters of orthologous groups) assignments, against 5% of dispensable genes. [src: acinetobacter_adp1_explorer] Those SEED/KEGG annotations cover only 56-79% of genes, so the unannotated fraction may differ in function. [src: costly_dispensable_genes]

## Truly dark is not clueless

Truly dark genes usually still carry clues. Only 246/6,427 (3.8%) have zero annotation clues. 84.7% have database cross-references. 43.5% have eggNOG hits, though 55% of COG assignments are "S"/unknown. 29.3% have cross-organism orthologs. 9.5% are in independent component analysis (ICA) fitness modules. [src: discoveries]

The functional_dark_matter report agrees for genes that stay hypothetical in both FB and Bakta. They still gain UniRef50 links (79.4%), UniParc/UniRef100 links (69.1%) and RefSeq links (62.4%). These give cross-reference paths for literature mining without a product description. [src: functional_dark_matter]

The broader dark-gene classification agrees. Only 4,273 of 57,011 genes (7.5%) are T1 Void with zero evidence. T4 Penumbra holds 22,500 (39.5%), with 3-4 converging evidence lines. The report concludes that the bottleneck is targeted experimental validation, not computational inference. [src: discoveries] The T1 Void genes lack all evidence, so structure-based prediction is their only remaining computational strategy. The report proposes AlphaFold2 predictions for the top 100 candidates and especially the 1,853 T5 Dawn genes, which are nearly characterized. [src: functional_dark_matter] See [[concepts/census-and-evidence-depth-classification-of-functionally-dark-genes]].

Truly dark genes with strong fitness phenotypes are depleted in stress conditions (OR=0.53, p<0.001), contrary to expectation. They are enriched in nutrient, mixed community and iron conditions. The report suggests novel metabolic or inter-species interaction functions rather than stress responses. [src: discoveries]

## Conserved but unannotated

Resistance is not only a matter of rare genes. 55.9% of dark gene ortholog groups (OGs) are kingdom-level, present across multiple phyla. Across 27,690 species, species counts per OG range from 1 to 27,482 (median 135). COG0468, COG0443 and COG0491 are present in virtually all sequenced bacterial genomes yet have zero functional evidence. [src: discoveries]

A similar split appears with multiple sequence alignment (MSA) depth. Core genes have lower hypothetical rates than accessory genes, which appears to contradict H2 as literally stated. But core genes with msa_depth < 10 have a 68.9% hypothetical rate, versus 3.8% for all core genes. The report separates an MSA-depth-driven gap from a pangenome-class gap in accessory and singleton genes. These proteins have near-zero EC (Enzyme Commission)/KEGG coverage. The report prioritizes them for structural work because deep conservation implies importance. [src: alphafold_msa_annotation] See [[concepts/shallow-alphafold-msa-depth-and-annotation-of-conserved-core-genes]].

## Database and pipeline bias

Annotation labels depend on the pipeline. PROTECT genomes (annotated by GenomeDepot) and pangenome genomes (annotated by bakta/eggNOG) use different pipelines, so gene names are unreliable across them. [src: cf_formulation_design] A sister project flags KEGG ortholog (KO) assignment as unreliable for niche genes without canonical KOs, including omcS, mtrCAB and MGE-borne resistance cassettes. [src: clay_confined_subsurface] Another report notes that systematic sensitivity differences between annotation pipelines could bias its cultured–MAG comparison, though KO-level comparison is more robust than pathway-level. [src: oak_ridge_cultivation_gap] See [[concepts/annotation-source-disagreement-and-coverage]].

### Archaeal and database-coverage bias

Truly dark genes are concentrated in specific organisms. Methanococcus strains S2 and JJ account for 55% of them, which the report attributes to archaea being underrepresented in annotation databases. The report calls this a well-known bias: archaeal proteins are systematically underrepresented in reference databases compared to bacteria. Across organisms, 4–96% of dark genes resist Bakta annotation, with archaeal organisms at the high end. The report argues that even the annotation-lag category underestimates true novelty in archaea, citing Makarova et al. (2019) on large, unexplored archaeal genomic dark matter. [src: truly_dark_genes] A separate report finds that adequate archaeal power for AMR analysis needs at least 200 genera with AMR data. That requires expanded archaeal pangenome sequencing and annotation in kbase_ke_pangenome. [src: microbeatlas_metal_ecology] See [[concepts/statistical-power-and-database-coverage-gap-for-archaeal-trait-analyses]].

## Caveats

- The dark-gene count (57,011) likely overestimates functionally uncharacterized genes, because databases not checked (UniProt, InterPro, recent NCBI updates) may annotate some hypothetical genes. [src: functional_dark_matter]
- Some Bakta "hypothetical protein" calls may be false negatives: known-function genes that did not match the PSC database version tested (v6.0). [src: truly_dark_genes]
- 17,479 dark genes (31%) lack pangenome links and could not be assessed. [src: truly_dark_genes] An estimated ~2,841 of them may be truly dark, a 31% coverage gap in the prioritized list. [src: truly_dark_genes] The report proposes extending pangenome linkage to these genes, then running Bakta to find additional truly dark candidates. [src: truly_dark_genes]

## Open Directions

- Re-run the Bakta reclassification on the 6,427 truly dark genes with a newer database release, to see whether the residue keeps shrinking.
- Check whether reclassified product descriptions are specific or generic, such as "putative" or DUF names. This would test how much of the 83.7% is real resolution.
- Test the genomic-island hypothesis by mapping truly dark genes against island predictions, not only the 12% near mobile elements.
- Repeat the resolved-versus-resistant comparison on archaeal genomes beyond Methanococcus. That would measure the database-coverage bias.
- Extend pangenome linkage to the 17,479 unlinked dark genes and run Bakta on them. That would show whether the 83.7% rate holds outside the linked subset.
