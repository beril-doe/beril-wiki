---
type: "Summary"
description: "Summary of the project The 5,526 Costly + Dispensable Genes."
doc_type: "short"
full_text: "sources/costly_dispensable_genes__REPORT.md"
---
# The 5,526 Costly + Dispensable Genes

This report asks what the genes are that are costly to a bacterium in the lab (fitness improves when they are deleted) and are also not conserved in the pangenome. Its main answer is that the 5,526 costly+dispensable genes are overwhelmingly associated with mobile genetic elements. The analysis covers 142,190 genes across 43 bacteria. [src: costly_dispensable_genes]

## Key Findings

### Mobile-element origin

Costly+dispensable genes are far more likely than costly+conserved genes to carry mobile-element signals. [src: costly_dispensable_genes] See [[concepts/mobile-element-origin-of-costly-non-conserved-genes]].

- Genes are 7.45x more likely to contain mobile-element keywords (transposase, integrase, phage, IS element, recombinase, prophage; OR=7.45, p=4.6e-71). [src: costly_dispensable_genes]
- The SEED category "Phages, Prophages, Transposable elements, Plasmids" is 11.7x enriched (FDR=1.3e-17) versus costly+conserved genes. [src: costly_dispensable_genes]
- The SEED "Virulence" category is 26.7x enriched (FDR=5.6e-14). [src: costly_dispensable_genes] This rests on small counts, 21 vs 4 genes. [src: costly_dispensable_genes]
- In costly+dispensable genes, 14 SEED top-level categories are significantly depleted (FDR < 0.05). They include Protein Metabolism, Respiration, Carbohydrates, Amino Acids, Cofactors/Vitamins, Motility, Stress Response, and RNA Metabolism. [src: costly_dispensable_genes]
- The report concludes that these genes are almost exclusively mobile-element debris, not degrading metabolic pathways. It suggests HGT-mediated genome expansion is the primary source of costly non-conserved genes. [src: costly_dispensable_genes] It describes them as the genomic debris of horizontal gene transfer: insertion sequences, prophage remnants, transposases and defense systems. [src: costly_dispensable_genes]

### Hallmarks of recent acquisition

The report interprets the genes as having the hallmarks of recently acquired DNA. It treats the hypotheses on taxonomic restriction and on short, poorly annotated genes as confirmed. [src: costly_dispensable_genes]

- **Annotation:** 50.8% have SEED annotations versus 74.9% for costly+conserved. [src: costly_dispensable_genes] 20.0% have KEGG annotations versus 42.7%. [src: costly_dispensable_genes]
- **Orphans:** 44.5% are orphan genes with no ortholog group, versus 13.1% for costly+conserved. [src: costly_dispensable_genes]
- **Ortholog breadth:** the median is 15 organisms sharing the ortholog group, versus 31 (Mann-Whitney p=4.0e-99, rank-biserial r=0.233). [src: costly_dispensable_genes]
- **Singletons:** 24.2% are found in only 1 genome, and no costly+conserved genes are singletons. [src: costly_dispensable_genes] This is partly structural, because core genes cannot be singletons by definition. [src: costly_dispensable_genes] Within dispensable genes, costly genes are only slightly more likely than neutral genes to be singletons (OR=1.09, p=0.02). [src: costly_dispensable_genes]
- **Length:** the median is 615 bp versus 765 bp (p=4.2e-75, rank-biserial r=0.170), consistent with IS elements and gene fragments. [src: costly_dispensable_genes]

### Contrast with costly+conserved genes

The report identifies 28,017 costly+conserved genes. They are enriched in Protein Metabolism, Respiration and Motility. The report reads these as costly functions kept by purifying selection for natural environments that lab experiments do not capture. Several of these categories are among those depleted in costly+dispensable genes. The report also says the lab-measured burden of these core functions is offset by natural selection. [src: costly_dispensable_genes] See [[concepts/costly-but-conserved-genes-laboratory-burden-versus-conservation]].

### Pseudomonas stutzeri RCH2 outlier

In the report, Pseudomonas stutzeri RCH2 is called psRCH2. [[entities/pseudomonas-stutzeri-rch2]] has 21.5% of its genes in the costly+dispensable category. The next organism, B. thetaiotaomicron, has 14.0%. The report suggests a recent mobile-element invasion or strain-specific genomic expansion. It cautions that this may reflect strain-specific features, not a general pattern. [src: costly_dispensable_genes]

### Persistence, loss and the Black Queen Hypothesis

Condition-specific phenotypes occur in 14.1% of costly+dispensable genes versus 16.7% of costly+conserved genes. Neutral+dispensable genes show 2.7%. The report suggests costly+dispensable genes are therefore not inert and may keep fitness effects that slow their loss. [src: costly_dispensable_genes]

- The report proposes the genes are candidates for ongoing gene loss after horizontal acquisition. They will likely be purged unless they give an environment-specific advantage. [src: costly_dispensable_genes]
- It suggests a subset may persist if the conditions behind their phenotypes are met often enough. [src: costly_dispensable_genes]
- It suggests that, in free-living organisms, they may be early stages of genome degradation. [src: costly_dispensable_genes] It cites Armitage et al. (2025) on pseudogenization and gene loss in symbiotic cyanobacteria under relaxed selection. [src: costly_dispensable_genes]
- It cites Rosconi et al. (2022) on strain-dependent gene essentiality in S. pneumoniae, with the accessory genome modulating which genes are required. [src: costly_dispensable_genes]
- The Black Queen Hypothesis of Morris et al. (2012) holds that costly genes can be lost when community members supply their functions as public goods. [src: costly_dispensable_genes] See [[entities/black-queen-hypothesis]] and [[concepts/gene-loss-and-black-queen-hypothesis-tests]]. The report proposes the genes as candidates for this process. It notes they are mostly selfish elements, not metabolic genes, and may represent an earlier stage before loss. [src: costly_dispensable_genes]

### Novelty claims

The report claims the first systematic characterization of genes that are both burdensome and not conserved in the pangenome. It says mobile-element burden has been studied in single organisms, but the scale (142,190 genes across 43 bacteria) and the pangenome dimension are new. It adds pangenome conservation to [[entities/fitness-browser]] data from Price et al. (2018) to separate evolutionarily stable phenotypic genes from transient ones. [src: costly_dispensable_genes]

## Data and Methods

The analysis uses the KBase Data Lakehouse collection kescience_fitnessbrowser (tables genefitness, gene, exps). It also uses kbase_ke_pangenome (gene_cluster, gene_genecluster_junction, eggnog_mapper_annotations). The derived table data/gene_quadrants.tsv has 142,190 gene rows with fitness statistics, conservation status and quadrant assignment. See [[entities/gene-quadrant-dataset]]. Three notebooks cover quadrant definition, functional characterization, and evolutionary context. [src: costly_dispensable_genes]

## Caveats and Open Work

### Caveats

- Burden is defined as max_fit > 1 in any experiment. One experiment can therefore classify a gene as burdensome, so the classification is sensitive to noise in the fitness data. [src: costly_dispensable_genes]
- SEED/KEGG annotations cover only 56-79% of genes, and the unannotated fraction may have different functional profiles. [src: costly_dispensable_genes]
- The pangenome core/auxiliary classification is binary. The fraction of genomes carrying a gene would give more resolution. [src: costly_dispensable_genes]
- The 90% identity DIAMOND threshold for linking Fitness Browser genes to the pangenome may miss recently acquired genes with low sequence similarity. [src: costly_dispensable_genes]
- Ortholog groups come from BBH (bidirectional best hit) across 48 organisms. Genes with orthologs outside this set would be misclassified as orphans. [src: costly_dispensable_genes]
- Condition-specific phenotype data are biased toward lab-testable conditions. [src: costly_dispensable_genes]
- The psRCH2 outlier may be strain-specific. [src: costly_dispensable_genes]

### Proposed next analyses

- Characterize the psRCH2 outlier: is it a recent phage invasion, IS element expansion, or genomic island acquisition? [src: costly_dispensable_genes]
- Test whether the genes cluster in genomic islands, near tRNA genes, or at scaffold edges, which are hallmarks of HGT. [src: costly_dispensable_genes]
- Track the genes across multiple sequenced strains and close relatives to test whether they are being lost over evolutionary time. [src: costly_dispensable_genes]
- Use ENIGMA CORAL community composition data to test whether organisms with more costly+dispensable genes co-occur with organisms that could supply the lost functions. [src: costly_dispensable_genes]
- Replace binary core/accessory status with the fraction of species genomes carrying each gene cluster, to separate "almost core" from "rare accessory" genes. [src: costly_dispensable_genes]

## Slots Into

- [[concepts/mobile-element-origin-of-costly-non-conserved-genes]]: costly+dispensable genes are overwhelmingly associated with mobile genetic elements, with a 7.45x keyword odds ratio. [src: costly_dispensable_genes]
- [[concepts/gene-loss-and-black-queen-hypothesis-tests]]: the genes are proposed as Black Queen candidates, though they are mostly selfish elements. [src: costly_dispensable_genes]
- [[concepts/costly-but-conserved-genes-laboratory-burden-versus-conservation]]: the 28,017 costly+conserved genes are enriched in core metabolism categories (Protein Metabolism, Respiration, Motility), several of which are depleted in costly+dispensable genes. [src: costly_dispensable_genes]
