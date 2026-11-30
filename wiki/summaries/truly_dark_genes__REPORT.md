---
type: "Summary"
description: "Summary of the project Truly Dark Genes — What Remains Unknown After Modern Annotation?."
doc_type: "short"
full_text: "sources/truly_dark_genes__REPORT.md"
---
# Truly Dark Genes — What Remains Unknown After Modern Annotation?

This page summarises the Truly Dark Genes project, which asked what remains unknown after modern annotation. Bakta reclassifies 83.7% of linked Fitness Browser (FB) dark genes, leaving 6,427 truly dark genes. The report's structural comparisons are, in its words, consistent with biological novelty rather than database lag. It goes further and interprets the convergent signals (shorter sequences, accessory genome enrichment, higher GC deviation, mobile-element proximity, narrow taxonomic breadth) as recently acquired, rapidly evolving novel biology. [src: truly_dark_genes]

## Key Findings

### How many dark genes are truly dark

Of 39,532 FB dark genes with pangenome links, bakta v1.12.0 reclassifies 33,105 (83.7%). That leaves 6,427 truly dark genes that both pipelines call hypothetical. The report splits all 57,011 FB dark genes into three categories [src: truly_dark_genes]:

- Annotation-lag: 33,105 genes that bakta annotates, read as a database vintage problem. [src: truly_dark_genes]
- Truly dark: 6,427 genes called hypothetical by both FB and bakta. [src: truly_dark_genes]
- Unlinked: 17,479 genes with no pangenome link and unknown bakta status. [src: truly_dark_genes]

The report describes the 57,011 → 6,427 reduction as separating annotation lag from genuine novelty and giving a tractable target set. [src: truly_dark_genes]

The unlinked genes could not be assessed. The report estimates about 2,841 additional truly dark genes among them, at the 16.3% truly-dark rate. About 2,208 of these would have strong fitness phenotypes. Its ranked list covers about 69% of the estimated total truly dark population. The report states this as a 31% coverage gap in the prioritized list. It proposes extending pangenome linkage to the 17,479 unlinked genes and then running bakta. [src: truly_dark_genes]

Across organisms, 4–96% of dark genes resist bakta, and archaea sit at the high end. Methanococcus strains S2 and JJ hold 55% of truly dark genes. The report attributes this to archaea being underrepresented in annotation databases. The report states that archaea contribute 55% of truly dark genes. [src: truly_dark_genes]

### What truly dark genes look like

The report states that all structural effects exceed its pre-registered thresholds (Cohen's d ≥ 0.2 or OR ≥ 1.5). [src: truly_dark_genes] The table compares truly dark with annotation-lag genes.

| Measure | Truly dark | Annotation-lag | Statistic |
|---|---|---|---|
| Median length (aa) | 121 | 194 | d = −0.432, p < 1e-100 [src: truly_dark_genes] |
| Core genome fraction | 43.1% | 72.7% | OR = 0.284, p < 1e-100 [src: truly_dark_genes] |
| Essential fraction | 18.0% | 13.4% | OR = 1.420, p < 1e-10 [src: truly_dark_genes] |
| Mean GC content | 0.542 | 0.584 | d = −0.395, p = 2e-115 [src: truly_dark_genes] |
| Has orthologs | 29.3% | 63.7% | OR = 0.236, p < 1e-100 [src: truly_dark_genes] |
| Median ortholog breadth (organisms) | 1 | 4 | d = −1.072, p < 1e-100 [src: truly_dark_genes] |

The report reads the shorter length, lower conservation, narrower taxonomic range and lower GC as consistent with genuine novelty rather than database lag. Truly dark genes are 4.2× less likely to have cross-organism orthologs. Only 3 of 65 dark-gene ortholog groups with cross-organism concordance data contain truly dark genes. [src: truly_dark_genes]

### Horizontal gene transfer signals

GC deviation from the host genome mean is higher for truly dark genes (mean |ΔGC| = 0.047 vs 0.038, d = 0.247, p = 1.3e-43). Strong deviation (|z| > 2) affects 9.2% of truly dark genes versus 4.0% of annotation-lag genes. The report calls this consistent with recent horizontal gene transfer (HGT) outpacing annotation databases. Also, 12.0% of truly dark genes lie within 2 genes of a mobile genetic element (transposase, integrase or phage protein). The report says this further supports HGT as a source of annotation resistance. The same 12.0% figure is given for the 4,394 truly dark genes in independent component analysis (ICA) organisms. [src: truly_dark_genes]

Caveat: GC deviation is an imperfect HGT proxy, because it can also reflect gene-specific composition biases such as membrane proteins, or amelioration over time. [src: truly_dark_genes] Related background: [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]].

### Annotation resources and clue tiers

Truly dark genes carry identifiers but little functional annotation. In all, 79.4% have UniRef50 links and 84.7% have database cross-references. Among 5,870 unique truly dark clusters [src: truly_dark_genes]:

- Cross-references yield 26,917 entries for 4,971 clusters. SO, UniRef and UniParc identifiers dominate, with only 6 KEGG and 1 Enzyme Commission (EC) entry. [src: truly_dark_genes]
- Pfam gives 362 hits for 235 clusters (4.0%), and TPR repeats dominate the non-DUF hits. [src: truly_dark_genes] Separately, 56 clusters have DUF-only domains. [src: truly_dark_genes]
- Only 4.0% have Pfam hits and 4.6% have KEGG orthologs (KOs). The report reads this as resistance to standard functional annotation. [src: truly_dark_genes]
- eggNOG gives 2,551 annotations for 2,551 clusters (43.5%). [src: truly_dark_genes] Only 17.0% have COG categories. [src: truly_dark_genes]
- eggNOG-mapper gives partial signal for 43.5% of clusters, but 55.4% of clusters of orthologous groups (COG) assignments are category S, function unknown. [src: truly_dark_genes] The rest are spread across L, M, K, T, C and J with no dominant theme. [src: truly_dark_genes]
- Ortholog data cover 3,449 pairs for 1,885 genes (29.3%) across 48 FB organisms. [src: truly_dark_genes]

A 12-dimensional clue matrix finds only 246 genes (3.8%) with zero clues. The other 96.2% have combinations of sequence identifiers, eggNOG hits, orthologs, module membership or fitness phenotypes. The report provides a 41-column clue profile per truly dark gene to support hypothesis generation without a product annotation. [src: truly_dark_genes] It groups the genes into tiers:

| Tier | Genes | Share | Clues |
|---|---|---|---|
| 1: No clues | 246 | 3.8% | No sequence IDs, hits or phenotype [src: truly_dark_genes] |
| 2: Minimal | 3,867 | 60.2% | UniRef50 or RefSeq identifiers only [src: truly_dark_genes] |
| 3: Partial function | 711 | 11.1% | Pfam, COG or eggNOG description [src: truly_dark_genes] |
| 4: Phenotype only | 1,603 | 24.9% | Fitness, essential or module signal, no functional annotation [src: truly_dark_genes] |

The report treats Tier 3 and Tier 4 (2,314 genes) as the most promising for characterization, because their partial clues narrow experimental hypotheses. [src: truly_dark_genes]

Caveats: some bakta "hypothetical protein" calls may be false negatives, for genes with known functions that did not match the PSC database version tested (v6.0). Bidirectional best hit (BBH) orthologs cover only 32 of 48 FB organisms, so truly dark genes from the other 16 lack concordance and ortholog-breadth data. [src: truly_dark_genes]

### Genomic context and fitness conditions

Among the 4,394 truly dark genes in ICA organisms, 41% of neighbouring genes are also hypothetical, forming "dark islands". Also, 25.9% show operon-like cofitness (|r| ≥ 0.3) with adjacent genes. In total, 594 belong to ICA fitness modules. Guilt-by-association there points to phage integrases, metal transporters, chemotaxis systems and iron regulation. The report presents this module approach as extending Oliver's (2000) guilt-by-association principle from expression to fitness data. [src: truly_dark_genes]

The report defines dark islands as contiguous hypothetical regions. It hypothesizes that they likely represent recently acquired genomic islands consistent with HGT signatures, phage-derived regions, and species-specific neighbourhoods that arose after the last common ancestor shared with well-studied organisms. Some may be prophage remnants and others recently acquired metabolic cassettes. [src: truly_dark_genes]

The report's stress-enrichment hypothesis (H2) was not supported. Truly dark genes with strong fitness (|f| ≥ 2) are depleted in stress conditions relative to annotation-lag genes (28.7% vs 43.2%, OR = 0.53, p < 0.001). Another claim gives a stress figure of 43.3% vs 54.7% for truly dark versus annotation-lag genes with strong fitness. Carbon-source conditions are also depleted (13.7% vs 21.7%), as is motility (1.2% vs 3.2%). [src: truly_dark_genes] Truly dark genes are instead enriched in:

- mixed-community conditions (7.5% vs 0%) [src: truly_dark_genes];
- iron conditions (0.7% vs 0%) [src: truly_dark_genes];
- nutrient time-series and rich media. [src: truly_dark_genes]

The report suggests this points to novel metabolic or community-interaction functions rather than stress responses. It proposes inter-species interaction functions, novel metabolic capabilities or community-specific behaviours poorly represented in single-organism databases. [src: truly_dark_genes] Related background: [[concepts/condition-specific-fitness-of-dark-genes]].

### Prioritised candidates

A multi-criteria score ranks all 6,427 truly dark genes. Its criteria are fitness importance, annotation clues, ortholog breadth, genomic context and tractability, with a maximum score of 12. It identifies 100 top candidates (scores 8–10) across 19 organisms. Methanococcus_S2 contributes 29, DvH 13, Methanococcus_JJ 13 and MR-1 8. Of the top candidates, 34 are essential, 53 are in operons and 30 are in ICA fitness modules. [src: truly_dark_genes] Examples:

- PV4/5210953 (score 10) has a motility phenotype (|f| = 5.5), sits in an operon with TatC and belongs to ICA module M016. [src: truly_dark_genes]
- ANA3/7026383 (score 9) has a nitrogen-source phenotype (|f| = 8.6), sits in an operon with an ABC transporter (ATP-binding cassette) and belongs to module M018. [src: truly_dark_genes]
- DvH/206658 (score 9) has a stress phenotype (|f| = 5.4). eggNOG suggests trehalose synthase despite the hypothetical annotation, which could mean a mis-annotation or a novel variant. [src: truly_dark_genes]
- Methanococcus_S2/MMP_RS06570 (score 9) has 8 annotation clues, including DUF190, COG-T signal transduction and an operon with the fluoride efflux transporter CrcB. [src: truly_dark_genes]

## Link to the Literature

The report says the 16.3% truly-dark rate (6,427/39,532) aligns with bacterial ORFan prevalence estimates (10-30%; Siew & Fischer 2003), so a hard core of genuinely novel proteins persists. It says the GC deviation and mobile-element signatures agree with Daubin et al. (2003) and others on horizontally transferred genes being enriched among hypothetical proteins. It links mobile-element proximity to horizontally transferred genes often encoding community-relevant functions such as antibiotic resistance, bacteriocins and specialized metabolites. For archaea, it argues even the annotation-lag category underestimates true novelty, citing Makarova et al. (2019). It describes the 100-candidate list as enabling resource-efficient experimental campaigns. It positions its fitness-based prioritization as complementary to Pavlopoulos et al.'s metagenomic approach. [src: truly_dark_genes]

## Caveats and Open Work

- Gene length confound: short genes are harder to annotate and to measure fitness for, so the length difference (d = −0.432) may partly explain other differences between truly dark and annotation-lag genes. [src: truly_dark_genes]
- Some strong fitness phenotypes may reflect polar effects on downstream genes rather than the truly dark gene's own function. [src: truly_dark_genes]
- Proposed next step: run AlphaFold2/ESMFold on the top-100 candidates and search Foldseek for remote structural homologs. [src: truly_dark_genes] The report calls this the most promising path to annotation for sequences with no detectable sequence homology [src: truly_dark_genes], and the next frontier for these candidates. [src: truly_dark_genes]
- Proposed validation: motility assays for PV4/5210953 [src: truly_dark_genes] and nitrogen-limitation assays for ANA3/7026383. [src: truly_dark_genes] Mobile-CRISPRi could enable rapid functional testing across organisms. [src: truly_dark_genes]
- Proposed: a focused Methanococcus analysis using high cofitness signals (r > 0.97) to map operonic structure and predict functions of archaeal-specific hypothetical proteins. [src: truly_dark_genes]

## Data and Methods

The analysis used the KBase Data Lakehouse collection kescience_fitnessbrowser (tables gene and ortholog) for gene length, GC, position and orthologs. It used kbase_ke_pangenome (bakta_pfam_domains, bakta_db_xrefs, eggnog_mapper_annotations) for Pfam hits, cross-references and eggNOG annotations. Output tables include truly_dark_genes.tsv with 6,427 rows, annotation_lag_genes.tsv with 33,105, unlinked_dark_genes.tsv with 17,479, truly_dark_clue_matrix.tsv with 6,427, and top100_candidates.tsv with 100. [src: truly_dark_genes]

## Slots Into

- [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]]: bakta reclassifies 83.7% of linked dark genes and leaves 6,427 truly dark. [src: truly_dark_genes]
- [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]]: GC deviation and proximity to mobile elements are higher in truly dark genes. [src: truly_dark_genes]
- [[concepts/condition-specific-fitness-of-dark-genes]]: truly dark genes are depleted in stress conditions, contrary to H2. [src: truly_dark_genes]
