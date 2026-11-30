---
type: "Concept"
description: "How mutant growth fitness and deletion growth defects correlate and overlap across carbon-source conditions, and what that shows about shared versus condition-specific gene sets; stops at single-organism data and at model predictions."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md"]
aliases: ["Condition-specific fitness correlation across carbon sources", "Condition-specific gene importance across carbon sources"]
---
# Overlap and correlation of gene importance across carbon sources

This page covers how mutant growth fitness and deletion growth defects overlap across carbon sources. The evidence comes almost entirely from Acinetobacter baylyi ADP1 across 8 carbon sources, plus one Fitness Browser strain (FW300-N2E3). In ADP1 the overlap is moderate and incomplete, and most genes with defects have them on some conditions but not all. [src: adp1_triple_essentiality] Urea looks largely independent of the other conditions. [src: acinetobacter_adp1_explorer] Model predictions are out of scope. See [[entities/acinetobacter-baylyi-adp1]] and [[concepts/housekeeping-versus-substrate-specific-fitness-genes]].

## Literature Context

The candidate literature is thin and only partly relevant to carbon-source fitness correlation. The most relevant paper is a genome-wide fitness study in Shewanella oneidensis MR-1. It used pools of tagged transposon mutants to probe the mutant fitness of 3,355 genes in 121 diverse conditions, including different growth substrates, alternative electron acceptors, stresses and motility [PMID 22125499](https://pubmed.ncbi.nlm.nih.gov/22125499/). It found that 2,350 genes had a fitness pattern significantly different from random. Of these, 1,230 genes (37% of the total assayed) had enough signal to show strong biological correlations [PMID 22125499](https://pubmed.ncbi.nlm.nih.gov/22125499/). The authors used fitness patterns to propose specific molecular functions for 40 genes or operons that lacked specific annotations or had incomplete ones [PMID 22125499](https://pubmed.ncbi.nlm.nih.gov/22125499/). They also reported that gene expression and mutant fitness are poorly correlated [PMID 22125499](https://pubmed.ncbi.nlm.nih.gov/22125499/). Only the abstract was available, so details such as per-condition-pair correlations are not known here.

The second candidate studied Dickeya solani transcriptional units induced by plant tissues. It screened 10,000 Tn5 reporter mutants and found 210 with plant tissue-dependent expression. It then characterized 13 of them, including carbon and nitrogen source utilization phenotypes [PMID 32983224](https://pubmed.ncbi.nlm.nih.gov/32983224/). That work measures reporter induction and selected phenotypes, not pairwise fitness correlation across carbon sources. It therefore gives little direct evidence for or against the corpus's claims.

The corpus reports a moderate mean pairwise correlation of r = 0.44 across 8 ADP1 carbon sources, with urea largely independent (r = 0.11 with quinate and r = 0.12-0.28 with the other conditions). It also reports a separate mean defect correlation of 0.38 from a different analysis. The Shewanella study is consistent with the general idea that fitness profiles across many conditions carry biologically meaningful correlation structure [PMID 22125499](https://pubmed.ncbi.nlm.nih.gov/22125499/). It does not test carbon-source pairs, urea independence or the housekeeping-versus-substrate-specific split, so it neither confirms nor contradicts those results. The FW300-N2E3 observation, in which amino acid biosynthesis genes were significant in all 21 conditions, has no counterpart in the candidates. The Shewanella abstract does not report such a split.

The corpus's specific findings are therefore not covered by these papers. The ADP1 urea independence, the 8-carbon-source correlation values and the entry-point hypothesis remain novel relative to this evidence. They are single-organism results, and the entry-point explanation is an untested hypothesis. The Shewanella dataset suggests a route for testing them: apply the same pairwise analysis to a multi-condition fitness compendium, as the page's open directions propose.

## Correlation of fitness across conditions in ADP1

ADP1 mutant growth fitness correlates only moderately across carbon sources, with a few outliers. These data come from the ADP1 database, which is the only source of condition-specific fitness for this organism in the KBase Data Lakehouse because ADP1 is absent from the Fitness Browser. Coverage is 39% for mutant growth fitness on 8 carbon sources. [src: acinetobacter_adp1_explorer] See [[entities/adp1-sqlite-database-berdl-tables-db]].

- Mean pairwise r across the 8 sources is 0.44. [src: acinetobacter_adp1_explorer]
- A separate analysis of ADP1 deletion phenotypes gives a highest pairwise Pearson correlation of r = 0.58 (acetate–butanediol) and a median of r = 0.25 across all 28 pairs. [src: adp1_deletion_phenotypes]
- The strongest pairs are butanediol-acetate (r = 0.58) [src: acinetobacter_adp1_explorer] and butanediol-lactate (r = 0.53). [src: acinetobacter_adp1_explorer] The report reads these as consistent with shared central carbon metabolism. [src: acinetobacter_adp1_explorer]
- Another analysis of the deletion collection reports a mean pairwise defect correlation of 0.38 (range -0.03 to 1.0). It reads this as moderate but incomplete overlap in the genes required on different carbon sources. [src: adp1_triple_essentiality]

These means differ (0.44, 0.38). The reports state them separately. They use different measures (fitness correlation versus defect correlation), so this page does not reconcile them. [src: acinetobacter_adp1_explorer, adp1_triple_essentiality]

Urea is the clearest outlier. Its fitness is nearly uncorrelated with quinate (r = 0.11) and weakly correlated with all other conditions (r = 0.12-0.28). The report suggests urea catabolism uses a largely independent gene set. This is a suggestion from correlations, and the report proposes identifying the urea-specific genes and their pangenome conservation. [src: acinetobacter_adp1_explorer]

## Tiers of demand and gene-set overlap

Conditions differ greatly in how many genes show defects. The 8 carbon sources fall into demanding, moderate and robust tiers that hold across several thresholds. Mean growth ratios span 3.3-fold, from 0.41 for urea to 1.36 for quinate. [src: adp1_deletion_phenotypes]

- Demanding (urea, acetate, butanediol): mean growth ratio 0.41–0.65, with defects at ratio < 0.8 in 95–100% of genes. [src: adp1_deletion_phenotypes]
- Moderate (asparagine, lactate): mean growth ratio 0.80–0.82, with defects in 37–45% of genes. [src: adp1_deletion_phenotypes]
- Robust (glucarate, glucose, quinate): mean growth ratio 1.25–1.36, with defects in 0.5–2.4% of genes. [src: adp1_deletion_phenotypes]

At ratio < 0.5, 97.9% of genes show severe defects on urea, against 1.6% on quinate. [src: adp1_deletion_phenotypes]

Of 478 ADP1 genes, 333 (70%) had condition-specific defects (some but not all conditions). Ten (2%) had defects on all 8 conditions, and 135 (28%) had none. A Q25 threshold flags about 25% of genes per condition. Aggregating "any defect" over 8 conditions therefore gives a high background by design: 90% expected if conditions were independent, against 72% observed. The report attributes the gap to positive inter-condition correlation. Growth importance is condition-dependent and continuous, and neither FBA (flux balance analysis) class nor TnSeq (transposon sequencing) essentiality captures this variation. [src: adp1_triple_essentiality] See [[concepts/continuous-versus-discrete-structure-of-condition-dependent-gene-essentiality]].

## Why the sets differ

One report contrasts these largely independent requirements with correlated fitness profiles across many *E. coli* chemical-genomics conditions (Nichols et al. 2011). It proposes that the diverse metabolic entry points of the carbon sources explain the independence. [src: adp1_deletion_phenotypes] This is an explanation, not a tested result. Another report likewise attributes condition-specific growth effects to substrate-dependent pathway usage. [src: adp1_triple_essentiality]

## Shared versus specific genes in FW300-N2E3

In FW300-N2E3 Fitness Browser data, 231 genes were significant in 3 or more metabolite conditions. The top 18, significant in all 21 conditions, are amino acid biosynthesis enzymes. They include histidine, leucine, methionine and aromatic amino acid pathways. The report interprets them as housekeeping fitness, essential on any minimal medium, rather than substrate-specific metabolism. About 370 genes significant in only 1-2 conditions are called truly substrate-specific, such as carnitine transporters, lactate dehydrogenases and trehalose phosphotransferases. [src: fw300_metabolic_consistency] This is single-strain evidence.

## Tensions

- Different ADP1 summaries give mean pairwise correlations of 0.44 [src: acinetobacter_adp1_explorer] and 0.38. [src: adp1_triple_essentiality] Each is stated on its own measure.
- Gene overlap looks moderate in ADP1 (median r = 0.25) [src: adp1_deletion_phenotypes], yet the "any defect" rate of 72% is below the 90% expected under independence. [src: adp1_triple_essentiality] Both are reported, and the second shows some positive correlation.

## Caveats

- ADP1 co-fitness uses only 8 conditions (8-dimensional growth vectors), which limits resolution of gene-gene correlations. [src: aromatic_catabolism_network]
- Condition-dependent pathways, such as deoxyribose or ethanol use, may look latent in the laboratory despite ecological importance. [src: metabolic_capability_dependency]

## Open Directions

- Identify ADP1 urea-specific genes and test their pangenome conservation, as proposed.
- Test whether the entry-point explanation holds. Group the 8 sources by where each enters central metabolism and compare within-group with between-group correlations.
- Repeat the "any defect" independence test with thresholds other than Q25 to check that the 72% versus 90% gap is not threshold-driven.
- Compare the ADP1 correlation structure with Fitness Browser organisms that have many carbon-source experiments, using the same pairwise measure.
