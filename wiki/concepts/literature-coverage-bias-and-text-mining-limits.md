---
type: "Concept"
description: "How research attention in text-mined gene-literature collections concentrates on a few organisms and genes, and how text-mining methods, open-access restriction, curated subsets and heuristic classification limit what literature counts mean."
sources: ["summaries/enigma_carbon_census_1__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/paperblast_explorer__REPORT.md"]
---
# Literature coverage bias and text-mining limits

This page covers how research attention in the text-mined gene-literature collection [[entities/paperblast]] concentrates on a few organisms and genes, and how text mining limits what a paper count means. The concentration evidence comes from one report, [[summaries/paperblast_explorer__REPORT]], and it describes PaperBLAST only. It does not show the same pattern in other collections. Text mining, open-access restriction, partial curated coverage and heuristic classification all limit what a paper count means. [src: paperblast_explorer] Two other reports, [[summaries/ibd_phage_targeting__REPORT]] and [[summaries/enigma_carbon_census_1__REPORT]], show related limits for literature-based gaps.

## Literature Context

Only one of the three candidate papers bears on text-mining limits. [PMID 42754603](https://pubmed.ncbi.nlm.nih.gov/42754603/) describes PubMind, a large-language-model framework that extracts variant-function-disease associations from biomedical text. It was applied to >41 million PubMed abstracts and >5 million full-text articles and produced a database of ~1.3 million unique variants. The authors say curated resources such as ClinVar and HGMD are limited by coverage, submission bias, update frequency and sparse annotation. Only ~10% of PubMind variants overlap with ClinVar, and >80% of those overlapping variants have concordant pathogenicity labels. The benchmark reports >90% accuracy for variant recognition and 99% precision for disease extraction. Those figures describe the quality of what was extracted. The abstract gives no recall or coverage measure, so it does not show how much literature or how many findings the mined collection misses. The other two candidates, a study of online negative emotions in an urban relocation ([PMID 39550506](https://pubmed.ncbi.nlm.nih.gov/39550506/)) and a Bayesian risk-stratification model for substance use disorder ([PMID 20169014](https://pubmed.ncbi.nlm.nih.gov/20169014/)), do not address gene-literature coverage and are not used here.

The hub's findings come from a single report on [[entities/paperblast]]. The report finds heavy concentration: Homo sapiens accounts for 46.7% of gene-paper records, and 65.6% of the 841K genes with a text-mined link have exactly 1 paper. Its caution that curated subsets are partial fits the PubMind authors' view that curated resources have coverage and submission bias. The report notes that PaperBLAST includes approximately 19% of SwissProt, and PubMind's low overlap with ClinVar (~10%) likewise suggests that mined and curated collections capture different material. These are different domains, human variants versus gene-paper links, so this is consistent in spirit only and is not a direct replication.

The report's central caveat is that it has no negative controls. It cannot separate genuinely unstudied genes from genes whose literature was missed by text mining. PubMind's accuracy and precision figures do not close that gap, because they say nothing about missed records. Recall against a gold-standard set would be needed. The candidates therefore leave the hub's claims about organism and gene concentration, open-access restriction and heuristic domain classification untested. Those claims remain novel to this corpus and rest on one report. The Open Directions proposal for a negative-control gene set stays unmet by this literature.

## Concentration of attention

In PaperBLAST, the report measured near-total inequality across organisms and strong inequality across genes. The organism-level Gini coefficient is 0.967, where 1.0 is perfect inequality. The gene-level Gini is 0.669, which the report calls very high. The report compares this to wealth inequality in economics. [src: paperblast_explorer]

Organisms:
- Homo sapiens alone accounts for 46.7% of all gene-paper records. [src: paperblast_explorer]
- The top 5 organisms capture 72.8% of records. They are H. sapiens, M. musculus, R. norvegicus, A. thaliana and D. melanogaster. [src: paperblast_explorer]
- Of 20,723 organisms with any literature, the top 1,000 capture 94.2%. The remaining 19,723 share 5.8%. [src: paperblast_explorer]
- Among 15,312 bacterial organisms, the top 100 capture 44.3% of bacterial literature. [src: paperblast_explorer]
- The top 3 bacteria are well-known pathogens or model organisms. They are [[entities/mycobacterium-tuberculosis]] H37Rv with 9,079 papers [src: paperblast_explorer], [[entities/escherichia-coli]] K-12 with 8,860 [src: paperblast_explorer], and [[entities/pseudomonas-aeruginosa-pao1]] with 5,928. [src: paperblast_explorer]
- Environmental and non-pathogenic organisms are dramatically underrepresented. [src: paperblast_explorer]

Genes:
- Just 6% of genes (50K) account for 57.7% of all gene-paper links. [src: paperblast_explorer]
- The top 50 most-referenced genes are all human. p53 leads with 9,988 papers [src: paperblast_explorer], followed by TNF with 6,002 [src: paperblast_explorer] and EGFR with 5,895. [src: paperblast_explorer]
- Of 841K genes with any text-mined paper link, 551K (65.6%) have exactly 1 paper. [src: paperblast_explorer] The median is 1 and the mean is 3.8. [src: paperblast_explorer]
- The papers-per-gene histogram is extremely right-skewed. Its tail reaches nearly 10,000 papers for p53. [src: paperblast_explorer]

The report reads this through Stoeger et al. (2018). That work showed that the most-studied human genes keep attracting the most new research, a self-reinforcing "rich-get-richer" dynamic. It also showed that gene attention can be predicted from chemical, physical and biological properties, so the bias is systematic rather than random. The report finds its top 50 genes are exclusively human cancer/disease genes, which it regards as consistent with that analysis. [src: paperblast_explorer]

## Scale and domain composition

PaperBLAST's 1.1M genes span 27,718 organisms across all domains of life. In total, 845K genes link to 1.1M unique papers through 3.2M many-to-many associations. Each gene averages 3.8 papers and each paper mentions 2.9 genes. The report calls the similar gene and paper counts somewhat coincidental. It attributes them to most genes having few papers and most papers mentioning few genes. The papers span 1951 to 2026. Publications peak around 2020–2021, and 30.6% of records are from 2020 onwards. The 2025 data has 125,438 records from 22,271 papers. The 1,425 records from 2026 suggest a snapshot taken in early 2026. [src: paperblast_explorer]

The report states that bacteria dominate by organism count (6,000) and Eukarya dominate by gene count (291K), owing to over-representation of human and model-organism genes. The domain table gives the exact counts behind those figures: 5,997 bacterial organisms and 290,537 Eukarya genes. [src: paperblast_explorer] The text figures are the same counts stated approximately.

| Domain | Organisms | Genes | Share of genes |
|---|---|---|---|
| Bacteria | 5,997 | 397,544 | 35.0% [src: paperblast_explorer] |
| Unknown | 14,798 | 397,511 | 35.0% [src: paperblast_explorer] |
| Eukarya | 822 | 290,537 | 25.6% [src: paperblast_explorer] |
| Virus | 5,730 | 27,199 | 2.4% [src: paperblast_explorer] |
| Archaea | 371 | 22,575 | 2.0% [src: paperblast_explorer] |

## Limits of text mining and coverage

Several features of the method limit what a paper count means.

- **Incidental mentions.** A gene mentioned in a paper may be tangential to the study. The 65.6% of genes with one paper likely include many incidental mentions. [src: paperblast_explorer]
- **Open-access restriction.** PaperBLAST mines full text only from PubMed Central. It misses paywalled papers, which biases against fields and journals with lower open-access rates. [src: paperblast_explorer]
- **Partial curated coverage.** Only 19% of [[entities/swiss-prot]] is in PaperBLAST, likely because many entries lack matching PMC full text. [src: paperblast_explorer] The report puts this at about 19% of ~570K reviewed entries as of 2024, the subset matched to PMC open-access literature. [src: paperblast_explorer] Curated knowledge therefore exists for proteins that PaperBLAST cannot connect to. [src: paperblast_explorer]
- **Genes with no paper link.** In the gene table, 25.6% of genes (290K) have no text-mined paper link. They rely solely on curated or GeneRIF annotations. [src: paperblast_explorer]
- **No negative controls.** The report cannot easily distinguish genuinely unstudied genes from genes whose literature text mining missed. [src: paperblast_explorer] This limits any literature-defined "dark" gene set; see [[concepts/unstudied-protein-families-and-the-literature-defined-dark-proteome]].
- **Heuristic domain classification.** The organism-to-domain mapping classified 35% of organisms as Unknown, and the report says a formal taxonomy lookup would improve accuracy. [src: paperblast_explorer] In all, 14,798 organisms were Unknown, so name heuristics alone cannot classify many of them. [src: paperblast_explorer] The domain shares above are therefore approximate. The report proposes replacing the heuristic with NCBI taxonomy lookup to quantify Bacteria/Archaea/Eukarya/Virus coverage accurately. [src: paperblast_explorer]

The report also proposes tracking literature concentration over time. That analysis would show whether a broader or narrower set of genes is studied each year. [src: paperblast_explorer]

## Literature gaps in applied projects

Literature-based gaps also need independent checks. In the IBD phage report, the curated literature layer (NB12) identified phage gaps for H. hathewayi and F. plautii. HMP2 fact_viromics had no observations of phages targeting H. hathewayi, M. gnavus, F. plautii, E. lenta or E. bolteae. The report says this confirms the gut-anaerobe phage coverage gap from the literature-curation side. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

The same report warns that no single source is enough. It says phage-cocktail design should triangulate across literature curation, experimental host-range data and in-vivo phageome observation. All three are necessary and none is sufficient. The other 5 actionable Tier-A species are absent from [[entities/phagefoundry]]'s phagefoundry_strain_modelling. Their phage availability rests on ref_phage_biology literature curation alone. [src: ibd_phage_targeting]

A shallow search can also produce a false zero. The ENIGMA Carbon Census literature-rescue channel (NB02b) returned zero only because it used a shallow PubMed-title screen. The report calls this a method floor rather than evidence of absence. [src: enigma_carbon_census_1] Related limits appear in [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]] and [[concepts/reference-database-coverage-and-phylogenetic-bias-in-annotation-gap-estimates]].

## Open Directions

- Replace the heuristic domain classification with an NCBI taxonomy lookup. This would quantify domain coverage accurately and show how many of the 14,798 Unknown organisms can be assigned.
- Run a temporal trend analysis of literature concentration. It would show whether a broader or narrower set of genes is studied each year.
- Build a negative-control set, such as genes with known characterization in non-PMC sources. It would estimate how often text mining misses real literature.
- Repeat the ENIGMA literature-rescue channel with abstract or full-text screening instead of titles only. It would test whether the zero result survives a deeper search.
- Compare PaperBLAST counts for environmental bacteria with curated sources such as Swiss-Prot. This would size the open-access bias.
- Apply the same Gini and top-share measures to other gene-literature collections. This would test whether the concentration seen in PaperBLAST is general.
