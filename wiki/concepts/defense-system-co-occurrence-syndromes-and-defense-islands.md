---
type: "Concept"
description: "Whether anti-phage defense systems co-occur in species more than expected under a phylum-preserving null, including the R-M Type II × Gabija pairing; stops at mechanism."
sources: ["summaries/amr_strain_variation__REPORT.md", "summaries/cog_analysis__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Defense-system co-occurrence syndromes and defense islands

Anti-phage defense systems co-occur in bacterial species far more often than a phylum-preserving null predicts. [src: phage_defense_arsenal] The evidence comes from one pan-bacterial analysis. Other reports mention defense islands, but the claims here do not show that they ran this co-occurrence test. [src: phage_defense_arsenal, ecotype_functional_differentiation, snipe_defense_system] The strongest pairing, R-M Type II × Gabija, is a statistical association, and the report treats its mechanism as a hypothesis to test. [src: phage_defense_arsenal] See also [[concepts/pan-bacterial-prevalence-phylum-distribution-and-mobility-of-anti-phage-defense-systems]].

## Literature Context

The one candidate paper bears on this page only indirectly, but it does address the co-occurrence logic the page relies on. Using a co-occurrence analysis of VSP genes in >200,000 bacterial genomes, the authors built gene networks to infer the functions encoded in the Vibrio cholerae El Tor genomic islands VSP-1 and VSP-2 [PMID 35817890](https://pubmed.ncbi.nlm.nih.gov/35817890/). The network showed that dncV, a component of the anti-phage system CBASS (cyclic-oligonucleotide-based anti-phage signalling system), co-occurs with an uncharacterized gene. They renamed that gene avcD, for anti-viral cytidine deaminase [PMID 35817890](https://pubmed.ncbi.nlm.nih.gov/35817890/). They showed that AvcD is a deoxycytidylate deaminase. A non-coding RNA named AvcI inhibits its activity post-translationally. AvcID and its bacterial homologues protect bacterial populations against phage invasion by depleting free deoxycytidine nucleotides during infection, which decreases phage replication [PMID 35817890](https://pubmed.ncbi.nlm.nih.gov/35817890/). The abstract reports this as a defense mechanism. It does not test a phylum-preserving null or pairwise syndromes.

This paper is consistent with the corpus's broad premise that defense genes are non-randomly associated and that co-occurrence can point to function. It places a defense gene in a genomic island and finds the gene through co-occurrence with another defense system. That fits the defense-island framing the hub cites from Rocha and Bikard and from Tesson et al. The fit is conceptual. The paper does not test any of the pairs in the hub's table, and it does not use species-level counts.

The paper is also relevant to the hub's mechanistic hypothesis for R-M Type II × Gabija. The hub notes that Gabija is triggered by nucleotide-pool depletion, and it proposes layered defense. The candidate paper shows that depleting deoxynucleotides is a defense strategy in its own right [PMID 35817890](https://pubmed.ncbi.nlm.nih.gov/35817890/). That gives some plausibility to nucleotide-pool-based defenses, but it does not bear on the R-M Type II pairing itself. It does not mention Gabija or restriction-modification in its abstract. The corpus's findings are therefore novel relative to this candidate. The 27 of 28 significant pairs, the R-M Type II × Gabija pairing (OR = 24, z = 46), and the CRISPR-Cas × CBASS null result (z = 0.21) are neither confirmed nor contradicted by it. The layered-defense reading stays a hypothesis, and the phage-challenge experiments the report proposes would still be needed to test it. The CBASS link in the candidate also does not conflict with the CRISPR-Cas × CBASS null. The candidate describes co-occurrence of dncV with avcD, not with CRISPR-Cas.

## Co-occurrence beyond a phylum-preserving null

Under a phylum-stratified column-permutation null (N = 1,000 permutations), 27 of 28 tested defense-system pairs showed significant positive co-occurrence at BH-FDR (Benjamini-Hochberg false discovery rate) q < 0.05. The report reads this as direct support for the defense-island framework. Rocha and Bikard proposed defense islands as the ecological unit of defense diversity. Tesson et al. reported that defense systems tend to co-cluster in prokaryotic genomes. [src: phage_defense_arsenal]

The table gives eight pairs from the report's bacterial panel, with observed and null-mean co-occurrence counts. [src: phage_defense_arsenal]

| Pair | Observed | Null mean | z | OR |
|---|---|---|---|---|
| R-M Type II × Gabija | 2,429 | 1,555 | 46.1 | 24.0 [src: phage_defense_arsenal] |
| BREX × DISARM | 4,968 | 4,629 | 31.1 | 8.2 [src: phage_defense_arsenal] |
| BREX × Retron | 5,021 | 4,681 | 29.7 | 8.6 [src: phage_defense_arsenal] |
| DISARM × Retron | 4,280 | 3,844 | 28.4 | 5.2 [src: phage_defense_arsenal] |
| R-M Type I × DISARM | 4,970 | 4,673 | 27.5 | 8.4 [src: phage_defense_arsenal] |
| R-M Type I × BREX | 5,963 | 5,732 | 26.9 | 8.7 [src: phage_defense_arsenal] |
| R-M Type II × DISARM | 3,424 | 2,981 | 24.4 | 4.1 [src: phage_defense_arsenal] |
| R-M Type II × BREX | 3,929 | 3,637 | 23.0 | 6.4 [src: phage_defense_arsenal] |

R-M Type I × R-M Type II was also significant: observed 3,948, null mean 3,665, z = 22.5, OR 7.6. [src: phage_defense_arsenal] OR is odds ratio.

The one exception is CRISPR-Cas × CBASS (z = 0.21, p_emp = 0.98). It pairs the systems with the largest prevalence gap (96 % vs 7 %), and CBASS is essentially independent of CRISPR-Cas presence. The report interprets BREX × DISARM (OR = 8.2) as consistent with published defense-island patterns and with a framework predicting co-clustering on mobile genetic elements. [src: phage_defense_arsenal]

## R-M Type II × Gabija

R-M Type II × Gabija is the strongest syndrome in the panel, with OR = 24 and z = 46. The two systems co-occur in 2,429 of 4,096 R-M Type II-carrying species (59 %), against an expected 1,555 (38 %). The report calls this, to its knowledge, a novel pan-bacterial finding at this scale. It says the specific pairing has not been named in the defense-syndrome literature. [src: phage_defense_arsenal]

The report suggests the pairing may reflect complementary layered defense against different phage life-cycle stages. To test this, it proposes comparing species with only R-M Type II against those with both systems. It would then run phage-challenge experiments in Escherichia coli or Bacillus subtilis to see whether Gabija adds a quantitative fitness advantage. [src: phage_defense_arsenal]

## Related mentions of defense islands in other reports

The following reports invoke defense islands in other ways. Their quotes do not say whether they tested co-occurrence under the phylum-preserving null. [src: cog_analysis, ecotype_functional_differentiation, snipe_defense_system]

- The ecotype report finds that defense COG (clusters of orthologous groups) category V differentiates gene-content ecotypes in 11/12 species. It relates this to defense islands co-localized with mobile genetic elements, as described by Millman et al. (2022). [src: ecotype_functional_differentiation]
- The cog_analysis report suggests that composite COG enrichment reflects functional modules such as mobile defense islands. [src: cog_analysis]
- In SNIPE clusters, 86.7% are accessory or singleton. The report reads this as strong support for defense island mobility, with typical gain or loss rather than vertical inheritance. [src: snipe_defense_system] See [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]].

## Related co-occurrence outside defense

Resistance islands show very tight within-island co-occurrence, with a mean phi coefficient of 0.827. The report suggests that selection favors co-maintaining complementary resistance strategies, and 88% of islands combine multiple mechanisms. [src: amr_strain_variation] See [[concepts/resistance-islands-and-co-occurrence-of-amr-genes]].

Prophage modules show a mixed picture. In 15 phylogenetically stratified species, 44/95 module-species tests (46.3%) were significantly above chance (z > 1.96, one-tailed). The E. Integration module did not co-occur: 1/15 species tests were significant and the mean Z-score was -1.93, which the report expects for integrases. [src: prophage_ecology] See [[concepts/modular-architecture-and-co-occurrence-of-prophage-genes]].

## Tensions

- Nearly all defense pairs co-occur, yet CRISPR-Cas × CBASS does not. [src: phage_defense_arsenal]

## Open Directions

- Identify species carrying only R-M Type II versus both R-M Type II and Gabija, then run phage-challenge experiments in a tractable host. This would test whether Gabija adds a fitness advantage.
- Test whether co-occurring pairs sit within a short genomic distance of each other. This would separate true defense islands from species-level co-presence.
- Rerun the null with finer taxonomic strata than phylum, to check whether the odds ratios survive.
- Compare CRISPR-Cas × CBASS with the other pairs after controlling for prevalence, to explain the lone non-significant pair.
