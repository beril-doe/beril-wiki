---
type: "Concept"
description: "How genes missing from a deletion collection differ from those present in length, annotation and pangenome conservation, and how this biases essentiality and dispensability calls; stops at one species' collection."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/respiratory_chain_wiring__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Coverage gaps in deletion collections and their link to pangenome conservation

Among Acinetobacter baylyi ADP1 TnSeq (transposon sequencing)-dispensable genes, those missing from the deletion collection are shorter, less annotated and less conserved than those with deletion-collection data. [src: adp1_deletion_phenotypes, discoveries] The report concludes that the collection is biased toward well-characterized, conserved genes. [src: discoveries] The evidence is one species and one collection. A significance value is quoted for the pangenome-core difference and for the enrichment of hypothetical proteins. No test is quoted for the length or annotation differences. [src: adp1_deletion_phenotypes, discoveries] See [[entities/acinetobacter-baylyi-adp1]] and [[summaries/adp1_deletion_phenotypes__REPORT]].

## Literature Context

The single candidate paper is a comparative transposon-sequencing study of 13 sequenced high-density transposon mutant libraries from five genera of the Enterobacteriaceae [PMID 39207104](https://pubmed.ncbi.nlm.nih.gov/39207104/). The study is only available here as an abstract. It treats the Keio *E. coli* single-gene deletion library as a gold standard that is often relied on for essential gene sets. It then asks how essentiality varies between related strains and species. The authors assess essentiality prediction approaches and the effect of transposon density. They also identify biases in transposon insertion sequencing data, and they build a new classifier for gene essentiality [PMID 39207104](https://pubmed.ncbi.nlm.nih.gov/39207104/).

Their main findings are these. They define a core essential genome of 201 universally essential genes. They report that approximately a third of the genes essential in any particular strain are non-essential in another related strain. They find no evidence for genus-specific essential genes, and they describe a large cohort of variably essential genes whose essentiality is gained or lost rapidly during evolution. They conclude that essentiality depends on genomic context rather than being immutable [PMID 39207104](https://pubmed.ncbi.nlm.nih.gov/39207104/). The abstract does not examine genes missing from deletion collections, so it says nothing directly about coverage gaps.

The hub's central finding is a direct measurement in one species. In *Acinetobacter baylyi* ADP1, the 272 TnSeq-dispensable genes lacking deletion-collection data are shorter, less annotated and less core than the 2,321 present dispensable genes. The core fraction is 76.5% against 93.3%, with p = 1.4×10⁻²⁰. This is largely novel relative to the candidate paper, because the paper does not address which genes a deletion library fails to capture. The two are compatible in a limited sense. The paper's point that essentiality calls carry method-specific biases, and that deletion libraries are often taken as a benchmark, fits the hub's view that a collection biased toward well-characterized, conserved genes is an imperfect reference [PMID 39207104](https://pubmed.ncbi.nlm.nih.gov/39207104/).

The paper also bears on the hub's interpretation, though more loosely. Rapid turnover of essentiality across related strains is consistent with the hub's suggestion, which is not a tested mechanism, that dispensability and pangenome status are linked through evolutionary retention pressure. It supports the caution that essentiality is strain-dependent. The abstract does not link essentiality to pangenome conservation or to collection coverage. It also covers Enterobacteriaceae, not *Acinetobacter*. The ADP1 association therefore remains a single-species result. It extends, but is not confirmed by, the broader literature, and it is not in tension with it.

## How missing genes differ from present genes

Of 2,593 TnSeq-dispensable genes, 272 (10.5%) lack deletion-collection growth data, while 2,321 present dispensable genes have data. The missing dispensable genes differ systematically from the present dispensable genes. [src: adp1_deletion_phenotypes, discoveries]

| Property | Present dispensable | Missing dispensable |
|---|---|---|
| Mean length | 981 bp [src: adp1_deletion_phenotypes] | 813 bp [src: adp1_deletion_phenotypes] |
| RAST annotated | 100% [src: adp1_deletion_phenotypes] | 91% [src: adp1_deletion_phenotypes] |
| KO (KEGG ortholog) annotated | 59% [src: adp1_deletion_phenotypes] | 49% [src: adp1_deletion_phenotypes] |
| Pangenome core | 93.3% [src: adp1_deletion_phenotypes] | 76.5% [src: adp1_deletion_phenotypes] |

The core difference is significant (p = 1.4×10⁻²⁰). Missing dispensable genes are also enriched for completely unannotated proteins (25 genes, q = 2.4×10⁻²⁵) and for genes annotated as "hypothetical protein" (48 genes, q = 3.0×10⁻⁴). [src: adp1_deletion_phenotypes, discoveries]

One example is NDH-2 (ACIAD_RS16420). It is TnSeq-dispensable but has no growth data because it is missing from the collection. [src: respiratory_chain_wiring] See [[entities/alternative-nadh-dehydrogenase-ndh-2]].

## Link to pangenome conservation

The report says the least conserved genes are also the ones most likely to be missed when a deletion collection is built. Its cross-reference with KBase Data Lakehouse pangenome data shows the missing dispensable genes are less conserved across Acinetobacter species. The report suggests that dispensability and pangenome status are linked through evolutionary retention pressure. It cites Rosconi et al. (2022), who showed that pangenome variation makes essentiality strain-dependent and evolvable. [src: adp1_deletion_phenotypes]

A separate ADP1 explorer analysis points the same way for essential genes. 33% of essential genes have COG (clusters of orthologous groups) assignments, against 5% of dispensable genes. Essential genes are also more likely to be in the core pangenome. [src: acinetobacter_adp1_explorer] A related annotation-poor pattern appears elsewhere: KEGG coverage is 20.0% in costly+dispensable genes and 42.7% in costly+conserved genes. [src: costly_dispensable_genes] See [[concepts/annotation-and-pangenome-correlates-of-gene-essentiality]].

## Biases in essentiality and dispensability calls

The collection's coverage gaps and the TnSeq method each skew the calls. The report states that the complete matrix is biased toward dispensable genes with successful deletion mutants, and that the original study was limited because TnSeq misses most truly essential genes. [src: adp1_deletion_phenotypes, adp1_triple_essentiality]

The 313 uncertain-class genes are even more distinctive. They have a 361 bp mean length, 42% annotation coverage and 31% core membership. The report calls this consistent with gene fragments or pseudogenes rather than true essential genes. [src: adp1_deletion_phenotypes]

The complete ADP1 matrix of 2,034 genes excludes essential genes (499) and genes with incomplete data (316). It is therefore biased toward dispensable genes with successful deletion mutants. [src: adp1_deletion_phenotypes]

TnSeq has its own biases:
- Essential genes are slightly shorter on average, consistent with some transposon insertion bias. [src: conservation_vs_fitness]
- In truly dark genes, short genes are harder to annotate and harder to measure fitness for. The report says the length difference (d = −0.432) may partly explain other observed differences. [src: truly_dark_genes]
- RB-TnSeq (random barcode transposon sequencing) and complete deletion capture different biology, because transposon insertion is not gene deletion. [src: adp1_triple_essentiality] The report suggests that the 211 knockout-essential genes TnSeq calls dispensable likely tolerate partial function from transposon-disrupted genes. [src: adp1_triple_essentiality]
- The original ADP1 study analyzed only TnSeq-dispensable genes (n=478). The report calls this limiting because TnSeq misses most truly essential genes. [src: adp1_triple_essentiality]

## Caveats

The core/accessory status comes from the species-level A. baylyi pangenome in the KBase Data Lakehouse. It may have limited resolution compared with a population-level analysis. [src: adp1_deletion_phenotypes]

## Open Directions

- Test whether the 272 missing genes are enriched for short length and low annotation after controlling for each, for example with a logistic model. This would separate the effect of length from the effect of conservation.
- Repeat the missing-versus-present comparison in another species with a deletion collection and a pangenome. This would show whether the bias is general or specific to ADP1.
- Recompute core status with a population-level ADP1 pangenome. This would address the species-level resolution limit.
- Re-examine the 313 uncertain-class genes for fragment or pseudogene structure. This would test the report's interpretation.
