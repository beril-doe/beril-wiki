---
type: "Dataset"
description: "Complete-gene-deletion knockout collection of Acinetobacter baylyi ADP1 with essentiality calls and growth on carbon sources, as combined with TnSeq calls."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md"]
aliases: ["ADP1 single-gene deletion collection", "de Berardinis 2008 deletion collection", "de Berardinis knockout collection"]
---
# de Berardinis et al. 2008 ADP1 deletion mutant collection

This page covers the de Berardinis et al. 2008 ADP1 deletion mutant collection, a complete-gene-deletion knockout collection of Acinetobacter baylyi ADP1 ([[entities/acinetobacter-baylyi-adp1]]). It has essentiality calls and growth on carbon sources, and the reports combine it with TnSeq (transposon sequencing) calls. Two reports reuse it: one for growth on carbon sources, and one as essentiality ground truth. [src: adp1_triple_essentiality] The evidence is descriptive and comes from one organism.

## Key facts

- The collection is cited as "A complete collection of single-gene deletion mutants of *Acinetobacter baylyi* ADP1" (Molecular Systems Biology 4:174). The ADP1 triple-essentiality report uses it as ground truth for essentiality in both of its studies. [src: adp1_triple_essentiality]
- Knockout experiments in this setting measure lethality, with a binary lethal/viable output. They rest on complete gene deletion and viable colony formation. [src: adp1_triple_essentiality] The reports ask whether the organism can survive without the gene. [src: adp1_triple_essentiality]
- The knockout experiments use defined LB or minimal media. [src: adp1_triple_essentiality]
- The essentiality calls were extracted from `user_data/berdl_tables.db`, which was originally assembled in the `acinetobacter_adp1_explorer` project. [src: adp1_triple_essentiality] See [[entities/adp1-sqlite-database-berdl-tables-db]].
- The refined study used the knockout data as biological ground truth. [src: adp1_triple_essentiality]

## Growth on carbon sources

The mutant growth dataset covers deletion mutant growth on 8 carbon sources: glucose, acetate, asparagine, butanediol, glucarate, lactate, pyruvate and succinate. [src: adp1_triple_essentiality] The ADP1 deletion-phenotype report builds on the original data and says its analysis adds three insights the original data did not give. [src: adp1_deletion_phenotypes]

Growth ratios are mutant/wild-type ratios. Values below 1.0 indicate growth defects. Values above 1.0 indicate no defect, or a slight growth advantage from experimental normalization. In the deletion-phenotype report, mean growth ratio spans a 3.3-fold range across conditions, from 0.41 for urea to 1.36 for quinate. [src: adp1_deletion_phenotypes] That range is reported for the report's conditions, which include urea and quinate. These are not among the 8 carbon sources listed above. [src: adp1_deletion_phenotypes, adp1_triple_essentiality]

The complete growth matrix has 2,034 genes with growth ratios on all 8 carbon sources. The complete matrix excludes essential genes (499) and genes with incomplete data (316). This biases it toward dispensable genes with successful deletion mutants. [src: adp1_deletion_phenotypes]

Of 2,593 TnSeq-dispensable genes, 272 (10.5%) lack growth data from the deletion collection. The other 2,321 dispensable genes have data. [src: adp1_deletion_phenotypes] For more on this gap, see [[concepts/coverage-gaps-in-deletion-collections-and-their-link-to-pangenome-conservation]].

## Essentiality calls

The refined study merges two sets of calls. It prioritizes `essentiality_minimal` and falls back to `essentiality_lb`. This gives a minimal-media ground truth of 3,092 genes, 499 of them essential. [src: adp1_triple_essentiality]

The rich-media (LB) data cover 2,953 genes. Of these, 346 are essential and 2,607 are dispensable. [src: adp1_triple_essentiality]

## Derived data tables

- The `genome_features` table in `berdl_tables.db` supplies growth ratios, TnSeq essentiality and functional annotations for 5,852 ADP1 genes. [src: adp1_deletion_phenotypes]
- `data/growth_matrix_complete.csv` has 2,034 genes with growth data on all 8 conditions. [src: adp1_deletion_phenotypes]
- `data/growth_matrix_all.csv` has 2,350 genes with growth data on any condition. [src: adp1_deletion_phenotypes]
- `data/all_genes_annotated.csv` has 5,852 genes with annotations and TnSeq classification. [src: adp1_deletion_phenotypes]

## Caveats

Growth ratios are single-timepoint measurements with unknown technical noise. The condition-specificity analysis assumes that variation across conditions is biological and not measurement error. [src: adp1_deletion_phenotypes]

See also [[summaries/adp1_deletion_phenotypes__REPORT]] and [[summaries/adp1_triple_essentiality__REPORT]].
