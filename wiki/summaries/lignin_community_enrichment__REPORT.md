---
type: "Summary"
description: "Summary of the project Lignin Enrichment and Ecological Memory in Microbial Communities."
doc_type: "short"
full_text: "sources/lignin_community_enrichment__REPORT.md"
---
# Lignin Enrichment and Ecological Memory in Microbial Communities

This report asks how lignin enrichment, with and without added labile carbon, restructures bacterial and fungal communities over two enrichment rounds, and whether Round 1 carbon history persists into Round 2. Its main answer is that one lignin round almost completely replaces the starting bacterial community. Round 1 history then explains more of Round 2 composition than the Round 2 carbon source does. The bacterial evidence is strong in effect size, but the report names the n=3 per group design as its primary statistical limitation. The fungal evidence is preliminary. [src: lignin_community_enrichment]

## Key Findings

### Lignin acts as a strong selective filter, and labile carbon shifts the outcome
After one lignin round, Pseudomonas (39.3%) and Acinetobacter (25.2%) together make up more than 64% of 16S reads. Treatment explains 97.9% of bacterial variance (R²=0.979, p=0.001). Observed OTUs fall from 1,594 to 163. The report reads this as strong support for lignin as a selective filter. [src: lignin_community_enrichment] See [[concepts/selective-filtering-of-communities-by-lignin-enrichment]].

Adding labile carbon shifts the community again. Acinetobacter rises to 41.7% in LC against 25.2% in L, Pseudomonas falls to 23.0% against 39.3%, and Aeromonas reaches 20.2% against 0.1%. Shannon diversity falls from 3.16 in L to 2.41 in LC. The report suggests that labile carbon lets copiotrophic taxa co-dominate with lignin degraders, and proposes that it relaxes selection for specialist lignin degraders. These are the report's interpretations. [src: lignin_community_enrichment] See [[concepts/labile-carbon-effects-on-lignin-degrading-community-structure]].

Flavobacterium species are described as documented aromatic-compound degraders. Flavobacterium rises to 14.1% in L and falls to 1.4% in LC. The report takes this as a sign of a specialist selected by lignin-derived aromatics. [src: lignin_community_enrichment]

### Round 1 history outweighs the current carbon source (ecological memory)
Round 2 bacterial communities segregate by Round 1 history. Lignin-history groups are Pseudomonas-dominated (52–53%). Lignin-plus-labile-history groups are Acinetobacter-dominant (31–34%) with elevated Enterobacter. In the 12-sample factorial PERMANOVA, R1 history explains 58.9% of variance (p=0.002) and the R2 carbon source explains 32.7% (p=0.018). The history/R2 distance ratio is 1.15–1.59. Communities with different histories do not converge under identical R2 conditions, which the report presents as evidence for ecological memory. The report names this factorial test as its most powerful one. [src: lignin_community_enrichment] See [[concepts/ecological-memory-and-historical-contingency-in-serially-passaged-communities]].

### Fungi respond more extremely but are far less reproducible
Fungal communities restructure more sharply than bacterial ones. Fusarium dominates the base (26.5%). Malassezia dominates Round 2 L-L (63.4%) and LC-LC shows Pleurotus at 50.0%. ITS diversity collapses from 253 OTUs to 3–8 OTUs per group. Memory is a null result in fungi. Within-group Bray-Curtis distances reach 0.99–1.00 for several Round 2 groups, against 0.09 for 16S. The ITS R1-history effect is not significant (R²=0.142, p=0.090), and the report calls ITS findings preliminary. [src: lignin_community_enrichment] See [[concepts/fungal-community-responses-to-lignin-and-labile-carbon]].

### Statistical power limits what can be claimed
Global tests reach significance because they pool samples. Pairwise tests with 3 vs 3 samples cannot, because of a permutation floor near p=0.10. No individual OTU reached FDR significance. The report states that effect sizes such as CLR differences and R² stay interpretable. [src: lignin_community_enrichment] See [[concepts/small-sample-limits-in-community-amplicon-statistics]].

## Bacterial restructuring by lignin and labile carbon

One round of lignin enrichment almost completely replaced the starting bacterial community, and adding labile carbon (LC, the report's lignin-plus-labile-carbon group) shifted the result again toward a distinct, less even assemblage. The shifts are large and consistent across replicates. The differential-abundance tests are underpowered, though: with n=3 per group, no individual OTU reached significance. The explanations for the shifts are the report's interpretations. [src: lignin_community_enrichment]

### Lignin as a selective filter

The unenriched base community was dominated by unclassified taxa (Incertae Sedis, 44.3%), and Pseudomonas was below 0.1%. After a single lignin round, Pseudomonas (39.3%) and Acinetobacter (25.2%) together made up more than 64% of 16S reads. The report calls this a near-complete turnover that is consistent across replicates. PERMANOVA attributed 97.9% of community variance to treatment (R²=0.979, p=0.001). [src: lignin_community_enrichment]

Diversity collapsed. Shannon diversity fell from 6.46 (Base) to 3.16 (L). Observed OTUs fell from 1,594 to 163, a 90% reduction. The report reads the turnover and the diversity collapse as strong support for lignin acting as a selective filter (its hypothesis H1). [src: lignin_community_enrichment]

### Labile carbon co-supplementation

Adding labile carbon changed the lignin-selected community. Mean relative abundances by group, in the order Pseudomonas, Acinetobacter, Aeromonas, Enterobacter, Flavobacterium, Comamonas:

- Base: <0.1%, <0.1%, <0.1%, <0.1%, 0.1%, 0.1% [src: lignin_community_enrichment]
- L: 39.3%, 25.2%, 0.1%, 0.5%, 14.1%, 1.7% [src: lignin_community_enrichment]
- LC: 23.0%, 41.7%, 20.2%, 7.5%, 1.4%, 0.7% [src: lignin_community_enrichment]

Acinetobacter rose in LC (41.7% against 25.2% in L), Pseudomonas fell (23.0% against 39.3%), and Aeromonas emerged (20.2% against 0.1%). Shannon diversity was lower in LC (2.41) than in L (3.16), and Pielou's evenness fell to 0.49 from 0.62. [src: lignin_community_enrichment]

Differential-abundance effects are reported as CLR differences. [src: lignin_community_enrichment] The L-versus-LC comparison shows these enrichments:
- Aeromonas, described as copiotrophic and fast-growing, was enriched in LC (+6.4). [src: lignin_community_enrichment]
- Shewanella, described as a facultative anaerobe, was enriched in LC (+6.6). [src: lignin_community_enrichment]
- Peredibacter, described as a bacterial predator, was enriched in L (-7.3). [src: lignin_community_enrichment]
- Comamonas, described as an aromatic compound degrader, was enriched in L (-6.8). [src: lignin_community_enrichment]

The report interprets this as a labile-carbon-driven copiotrophic shift (its hypothesis H2). It proposes that labile carbon relaxes selection for specialist lignin degraders by supplying an alternative energy source for fast-growing copiotrophs. It reads the lower Shannon diversity in LC as stronger dominance by fewer taxa. It also suggests that labile-carbon priming of lignin degradation may operate through community composition rather than only metabolic activation, citing Waldrop & Firestone (2004, PMID: 14614618) for the priming concept. [src: lignin_community_enrichment]

### Genus-level patterns

Pseudomonas was absent in base (<0.1%) and dominant in all enriched conditions (23–53%). The report describes it as known for the beta-ketoadipate pathway and protocatechuate catabolism. [src: lignin_community_enrichment]

The Base-versus-Lignin differential-abundance table lists its own relative-abundance values for the lignin group. These differ from the group means in the composition table above (for example Acinetobacter 25.2% in L [src: lignin_community_enrichment]), and the claims do not say how the two tables relate. The table values are listed on their own. Each genus was <0.1% in Base:
- Acinetobacter: 17.0% in Lignin, CLR effect +12.3. [src: lignin_community_enrichment]
- Pseudomonas: 7.5% in Lignin, CLR effect +11.5. [src: lignin_community_enrichment]
- Flavobacterium: 9.0% in Lignin, CLR effect +11.2. [src: lignin_community_enrichment]

Other genera:
- **Flavobacterium:** It was 0.1% in base and 14.1% in L, with CLR effect +11.2 in the Base-versus-L comparison. [src: lignin_community_enrichment] The report notes documented aromatic degradation in the genus, with several strains carrying ring-hydroxylating dioxygenases and isolated from PAH-contaminated environments. [src: lignin_community_enrichment] Its fall to 1.4% in LC suggests to the report a specialist selected by lignin-derived aromatics, not a generalist copiotroph. [src: lignin_community_enrichment]
- **Comamonas:** It was 0.1% in base, and its abundances in Round 2 groups were 3.6–5.1%. [src: lignin_community_enrichment] The report describes it as known for degrading aromatic compounds including phenylpropanoids. [src: lignin_community_enrichment]
- **Aminobacter:** It was absent in base and Round 1. It appeared in Round 2 L-L (7.6%) and LC-L (6.4%). [src: lignin_community_enrichment] The report describes it as known for aromatic amine metabolism. [src: lignin_community_enrichment]
- **Rhodococcus:** It was low across conditions (0.03–0.67%) and highest in L (0.67%). [src: lignin_community_enrichment] The report also describes it as a well-characterized lignin degrader. [src: lignin_community_enrichment]
- **Sphingomonas:** It was higher in base (1.74%) than in enriched conditions. The report suggests this means lignin enrichment does not select it, despite its known aromatic catabolism. [src: lignin_community_enrichment]

### Literature context

The report links Pseudomonas and Acinetobacter dominance to Hossain et al. (2024). That study found these genera had the highest diversity of aromatic-degrading enzymes across 26 soil bacterial genomes. It links later-passage Comamonas enrichment to Kanokratana et al. (2018, PMID: 29169786), who found Comamonas a major genus in Napier-grass-enriched lignocellulose-degrading consortia. [src: lignin_community_enrichment]

### Caveat

With n=3 per group, the minimum Mann-Whitney p was 0.10, so no individual OTU reached FDR significance. [src: lignin_community_enrichment] See [[concepts/small-sample-limits-in-community-amplicon-statistics]].

## Ecological memory of Round 1 carbon history in bacterial communities

In bacterial lignin-enrichment communities, Round 1 (R1) carbon history explains more of Round 2 (R2) composition than the R2 carbon source does. The evidence is a 12-sample PERMANOVA (permutational multivariate analysis of variance), Bray-Curtis distances, OTU retention and group-level taxon abundances. The report reads this as ecological memory, because communities with different R1 histories do not converge under identical R2 conditions. [src: lignin_community_enrichment] See [[concepts/ecological-memory-and-historical-contingency-in-serially-passaged-communities]] and [[concepts/small-sample-limits-in-community-amplicon-statistics]].

### Composition by R1 history

Round 2 communities segregate by R1 history. Groups with lignin history (L-L, L-LC) are [[entities/pseudomonas|Pseudomonas]]-dominated (52–53%) with low Acinetobacter (<1–20%). Groups with lignin-plus-labile history (LC-L, LC-LC) are Acinetobacter-dominant (31–34%), with lower Pseudomonas (24–26%) and elevated [[entities/enterobacter|Enterobacter]] (2.7–18.1%). [src: lignin_community_enrichment]

Mean relative abundances per group are listed in the order Pseudomonas, Acinetobacter, Aeromonas, Enterobacter, Flavobacterium, Comamonas:

- L-L: 53.3%, 0.5%, <0.1%, 0.2%, 5.8%, 4.6%. [src: lignin_community_enrichment]
- LC-L: 24.3%, 31.0%, 5.8%, 2.7%, 2.9%, 5.1%. [src: lignin_community_enrichment]
- L-LC: 52.2%, 20.2%, 1.5%, 8.7%, 3.1%, 3.6%. [src: lignin_community_enrichment]
- LC-LC: 25.6%, 34.3%, 6.5%, 18.1%, 1.4%, 4.3%. [src: lignin_community_enrichment]

### Statistical evidence

PERMANOVA on the 12 Round 2 samples assigns 58.9% of community variance to R1 history (F=14.31, R²=0.589, p=0.002). It assigns 32.7% to the current R2 carbon source (F=4.85, R²=0.327, p=0.018). The report calls this the strongest evidence for ecological memory. [src: lignin_community_enrichment]

### Distances and memory index

Communities with different R1 histories do not converge under identical R2 conditions. [src: lignin_community_enrichment] Mean Bray-Curtis distances were:

- L-L vs LC-L (different history, same R2=L): 0.507, history signal persists. [src: lignin_community_enrichment]
- L-LC vs LC-LC (different history, same R2=LC): 0.486, history signal persists. [src: lignin_community_enrichment]
- L-L vs L-LC (same history L, different R2): 0.441, R2 condition effect. [src: lignin_community_enrichment]
- LC-L vs LC-LC (same history LC, different R2): 0.306, R2 condition effect. [src: lignin_community_enrichment]

The history/R2 ratio is 1.15 for R2=L and 1.59 for R2=LC. Values above 1 mean enrichment history affects composition more than the current carbon source. The memory index is about 0.50. Communities with different R1 histories keep roughly half of the maximum possible divergence under identical R2 conditions. [src: lignin_community_enrichment]

### Persistence of taxa

In passages from L to L-L, 81% of R1 OTUs (operational taxonomic units) were retained in R2. In passages from LC to LC-LC, 91% were retained. Core taxa were maintained throughout the passage series. [src: lignin_community_enrichment]

### Interpretation

The report calls the non-convergence consistent with priority effects and historical contingency. In this reading, a copiotrophic community established by labile carbon in R1 resists convergence with lignin-only histories. It relates the result to Hawkes & Keitt (2015), who showed that microbial composition depends on the order and timing of environmental changes. It claims controlled experimental evidence for ecological memory in lignin-degrading communities using sequential passaging. It also states that labile carbon restructures communities toward copiotrophic taxa that persist through later passages, rather than simply enhancing lignin degradation. [src: lignin_community_enrichment] These are the report's interpretations. The measurements are the PERMANOVA results, Bray-Curtis distances, OTU retention percentages and group abundances above.

## Fungal community response and ITS limitations

The report finds that fungal communities restructure more sharply across treatments than bacterial ones. The fungal data are also far less reproducible, so the report treats its ITS results as preliminary. The composition results are direct observations. Statistical tests on them are weak, and the report says so. [src: lignin_community_enrichment]

### Treatment-specific restructuring

Fungal communities show more extreme treatment-specific responses than bacteria. The base community is dominated by Fusarium (26.5%), with diverse secondary taxa, 253 OTUs and Shannon=3.50. ITS diversity collapses to 3–8 OTUs per group after enrichment. [src: lignin_community_enrichment]

- Lignin alone (L): Fusarium persists (43.4%) and Fusicolla emerges (30.3%). [src: lignin_community_enrichment] The report calls both soft-rot fungi. [src: lignin_community_enrichment]
- Lignin plus labile carbon (LC): the community is completely replaced. Chrysosporium reaches 61.4% and Aspergillus 27.2%. [src: lignin_community_enrichment] The report describes these genera as more associated with opportunistic saprotrophic growth. [src: lignin_community_enrichment]
- Round 2: Malassezia dominates L-L (63.4%) and LC-L (50.0%). [src: lignin_community_enrichment] Pleurotus emerges in LC-LC at 50.0%. [src: lignin_community_enrichment]

The report notes that Pleurotus is a known lignin-degrading white-rot fungus. It calls Pleurotus one of the most efficient lignin degraders known. Here it appears only when labile carbon is available in both rounds, which the report calls biologically notable despite the replicate problems. [src: lignin_community_enrichment]

Relative abundances (%) of selected genera by group:

| Group | Chrysosporium | Malassezia | Fusicolla | Fusarium | Preussia | Aspergillus | Pleurotus |
|---|---|---|---|---|---|---|---|
| Base | 10.9 | <0.1 | <0.1 | 26.5 | 0.4 | 3.0 | <0.1 [src: lignin_community_enrichment] |
| L | <0.1 | 4.0 | 30.3 | 43.4 | 12.9 | 2.2 | <0.1 [src: lignin_community_enrichment] |
| LC | 61.4 | 6.1 | <0.1 | <0.1 | <0.1 | 27.2 | <0.1 [src: lignin_community_enrichment] |
| L-L | <0.1 | 63.4 | <0.1 | <0.1 | <0.1 | <0.1 | <0.1 [src: lignin_community_enrichment] |
| LC-L | <0.1 | 50.0 | <0.1 | <0.1 | <0.1 | 50.0 | <0.1 [src: lignin_community_enrichment] |
| L-LC | <0.1 | <0.1 | 33.3 | <0.1 | 33.3 | <0.1 | <0.1 [src: lignin_community_enrichment] |
| LC-LC | <0.1 | 50.0 | <0.1 | <0.1 | <0.1 | <0.1 | 50.0 [src: lignin_community_enrichment] |

The report considers the dominance of Aspergillus, Fusarium and Chrysosporium consistent with their known saprotrophic capabilities (Bouws et al. 2008, PMID: 18636256). [src: lignin_community_enrichment]

### Poor replicate consistency

Replicate consistency is poor for ITS and excellent for 16S. Within-group Bray-Curtis (BC) distance is 0.09 for 16S. For ITS it averages 0.65 and reaches 0.99–1.00 for several Round 2 groups. The report says this limits statistical inference for ITS. The ITS PERMANOVA R² is lower than the bacterial value (0.582 vs 0.979). [src: lignin_community_enrichment]

Ecological memory is not statistically detectable in ITS (R1 history p=0.090). [src: lignin_community_enrichment] The fungal PERMANOVA M2 (Round 2 factorial) terms agree:

- R1 history: F=1.49, R²=0.142, p=0.090. [src: lignin_community_enrichment]
- R2 labile C: F=1.71, R²=0.160, p=0.090. [src: lignin_community_enrichment]

These are null results, and the report ties the weak ITS inference to poor replicate consistency. [src: lignin_community_enrichment] See [[concepts/ecological-memory-and-historical-contingency-in-serially-passaged-communities]] and [[concepts/small-sample-limits-in-community-amplicon-statistics]].

### Possible causes of the variability

The report says the poor consistency likely reflects a combination of factors:

- Low sequencing depth: ITS was rarefied to 5,900 reads versus 24,000 for 16S. [src: lignin_community_enrichment] Sequencing depth varied from 6,953 to 200,902 reads per sample, which contributed to variability even after rarefaction. [src: lignin_community_enrichment]
- Very low diversity in enriched groups (3–8 OTUs), which makes composition highly sensitive to stochastic variation. [src: lignin_community_enrichment]
- Exclusion of sample LL_1 (74 reads after filtering), which reduced L-L to n=2. [src: lignin_community_enrichment]
- The NCBI ITS_RefSeq_Fungi database (19,375 sequences), which may underrepresent environmental taxa. [src: lignin_community_enrichment] See [[concepts/taxonomic-resolution-and-reference-database-limits-in-amplicon-profiling]].

### Procrustes concordance test not completed

The research plan pre-registered a per-group Procrustes M² analysis to test 16S–ITS concordance. The report did not complete it. Within-group BC approaching 1.0 in Round 2 would give a poor fit whatever the biological concordance. The report concludes that at this sample size and sequencing depth fungal communities are dominated by stochastic variation. Formal concordance testing would therefore be uninformative. [src: lignin_community_enrichment]

### Proposed interpretation

The report proposes that reproducible bacterial effects and extreme fungal stochasticity at the same sample size suggest different community-assembly mechanisms. This is a suggestion, not a tested result. The report says ITS findings should be considered preliminary. [src: lignin_community_enrichment] See also [[concepts/fungal-community-responses-to-lignin-and-labile-carbon]].

## Alpha and beta diversity statistics and power limits

Enrichment sharply cut alpha diversity, and PERMANOVA (permutational multivariate analysis of variance) separated all groups. With only 3 samples per group, pairwise tests cannot reach significance. Global tests do reach it, and the report names the factorial PERMANOVA as its most powerful test. The report calls the n=3 permutation floor its primary statistical limitation. [src: lignin_community_enrichment] See also [[concepts/small-sample-limits-in-community-amplicon-statistics]].

### Alpha diversity

Enrichment dramatically reduces diversity. The Kruskal-Wallis test across all 7 groups is significant for all metrics (16S: p=0.006–0.010; ITS: p=0.015–0.041). [src: lignin_community_enrichment] The table gives bacterial (16S) observed OTUs (operational taxonomic units), Shannon and Pielou evenness, then fungal (ITS) observed OTUs and Shannon, as the report lists them with their ± values.

| Group | 16S OTUs | 16S Shannon | 16S Pielou | ITS OTUs | ITS Shannon |
|---|---|---|---|---|---|
| Base | 1,594 ± 12 | 6.46 ± 0.02 | 0.88 ± 0.00 | 253 ± 20 | 3.50 ± 0.33 [src: lignin_community_enrichment] |
| L | 163 ± 3 | 3.16 ± 0.01 | 0.62 ± 0.00 | 8 ± 1 | 1.37 ± 0.49 [src: lignin_community_enrichment] |
| LC | 133 ± 4 | 2.41 ± 0.00 | 0.49 ± 0.00 | 6 ± 1 | 0.62 ± 0.17 [src: lignin_community_enrichment] |
| L-L | 162 ± 3 | 3.19 ± 0.10 | 0.63 ± 0.02 | 6 ± 3 | 0.37 ± 0.50 [src: lignin_community_enrichment] |
| LC-L | 178 ± 2 | 3.05 ± 0.06 | 0.59 ± 0.01 | 3 ± 1 | 0.17 ± 0.14 [src: lignin_community_enrichment] |
| L-LC | 155 ± 12 | 2.85 ± 0.31 | 0.57 ± 0.05 | 4 ± 3 | 0.05 ± 0.09 [src: lignin_community_enrichment] |
| LC-LC | 153 ± 4 | 2.47 ± 0.05 | 0.49 ± 0.01 | 7 ± 2 | 0.49 ± 0.32 [src: lignin_community_enrichment] |

### Beta diversity and PERMANOVA

PCoA (principal coordinates analysis) shows clear separation of all treatment groups. PC1 and PC2 together explain 81.1% of variance for 16S and 34.0% for ITS. The analysis used a 3-tier PERMANOVA design with 999 permutations and Bray-Curtis distances. All three models were significant for both markers. [src: lignin_community_enrichment]

| Model (factor: group) | 16S F | 16S R² | 16S p | ITS F | ITS R² | ITS p |
|---|---|---|---|---|---|---|
| M3: all 7 groups | 111.35 | 0.979 | 0.001 | 3.02 | 0.582 | 0.001 [src: lignin_community_enrichment] |
| M1: Base vs R1 | 394.42 | 0.992 | 0.008 | 6.92 | 0.698 | 0.003 [src: lignin_community_enrichment] |
| M2: R2 factorial | 41.12 | 0.939 | 0.001 | 1.72 | 0.424 | 0.011 [src: lignin_community_enrichment] |

The report calls the factorial PERMANOVA (M2, n=12 for Round 2) its most statistically powered test. It yields significant results for both R1 history (p=0.002) and R2 carbon source (p=0.018). [src: lignin_community_enrichment]

### Dispersion caveat

PERMDISP (permutational analysis of multivariate dispersions) is significant for both markers (16S: p=0.0004; ITS: p=0.0001), indicating heterogeneous dispersions between groups. PERMANOVA therefore captures both location and dispersion effects. The report says group separation is real but dispersion differences contribute to the signal. [src: lignin_community_enrichment]

### Power limits

With n=3 per group, pairwise Mann-Whitney U tests have a minimum achievable p-value of 0.10, because only 10 permutations are possible for 3 vs 3. This makes FDR-corrected significance impossible for individual OTUs. Pairwise PERMANOVA with 3 vs 3 samples has a similar permutation floor of p~0.10. Global tests (Kruskal-Wallis across all 7 groups, global PERMANOVA) achieve significance because they pool more samples. Effect sizes (CLR differences, R² values) remain interpretable even when p-values are constrained. [src: lignin_community_enrichment]

The report names the n=3 permutation floor as its primary statistical limitation and recommends n>=5 per group for pairwise significance testing. It also notes there is no technical metadata on extraction or library-prep batches, so batch effects cannot be formally assessed. [src: lignin_community_enrichment]

## Sequencing data, processing, taxonomy and proposed extensions

The report's sequencing data are user-provided amplicon libraries, processed with a vsearch 97% OTU pipeline. Read quality and retention were high, and genus-level assignment was above 80% for both markers. The main limits are OTU-level resolution and the reference database used for fungi. [src: lignin_community_enrichment]

### Data and read processing

The study uses user-provided amplicon sequencing data, not KBase Data Lakehouse queries. All 21 samples (7 groups x 3 replicates) were sequenced for both 16S V3-V4 and ITS2, yielding 42 paired-end libraries (21 samples x 2 markers). Read quality was excellent, with Q30 > 0.94 for all libraries. [src: lignin_community_enrichment]

Retention at each step is below.

| Step | 16S retention | ITS retention |
|---|---|---|
| Primer trimming (cutadapt) | 91.2% [src: lignin_community_enrichment] | 98.5% [src: lignin_community_enrichment] |
| Quality filtering (fastp) | 99.8% [src: lignin_community_enrichment] | 99.8% [src: lignin_community_enrichment] |
| Paired-end merging (vsearch) | 99.8% [src: lignin_community_enrichment] | 99.3% [src: lignin_community_enrichment] |
| Total retained | ~91% [src: lignin_community_enrichment] | ~98% [src: lignin_community_enrichment] |

### OTU clustering and taxonomy

Reads were processed through vsearch (97% OTU clustering) with de novo chimera removal. 16S taxonomy used SILVA 138.2 with vsearch sintax at 80% confidence. ITS taxonomy used NCBI ITS_RefSeq_Fungi with BLASTn. The SILVA 138.2 NR99 reference holds 510,495 SSU rRNA sequences. The ITS reference holds 19,375 curated fungal ITS sequences. [src: lignin_community_enrichment]

| Metric | 16S | ITS |
|---|---|---|
| Total OTUs | 3,392 [src: lignin_community_enrichment] | 893 [src: lignin_community_enrichment] |
| After prevalence/abundance filtering | 1,793 [src: lignin_community_enrichment] | 440 [src: lignin_community_enrichment] |
| Reads per sample | 24,287 – 88,781 [src: lignin_community_enrichment] | 6,953 – 200,902 [src: lignin_community_enrichment] |
| Genus-level assignment | 86.5% [src: lignin_community_enrichment] | 81.2% [src: lignin_community_enrichment] |

See [[entities/vsearch-otu-clustering-pipeline]] and [[concepts/taxonomic-resolution-and-reference-database-limits-in-amplicon-profiling]] for related context.

### Limits of the processing

The report used 97% OTU clustering with vsearch instead of ASV-level (exact sequence variant) DADA2 because of environment constraints, which may merge closely related species. ITS assignments came from BLAST against the 19,375-sequence reference. Some may be imprecise, and genus level is more reliable. The standard UNITE database could not be downloaded. The NCBI RefSeq approach gives reliable genus-level classification but may miss rare or novel taxa. [src: lignin_community_enrichment]

### Proposed extensions

- Install DADA2 (R) for exact sequence variant analysis, which would give finer resolution than 97% OTUs. [src: lignin_community_enrichment]
- Obtain UNITE for better fungal taxonomy, especially environmental taxa the NCBI RefSeq approach missed. [src: lignin_community_enrichment]
- Build a 16S phylogenetic tree for Faith's PD and weighted and unweighted UniFrac distances. [src: lignin_community_enrichment]
- Map the lignin-enriched genera Pseudomonas, Acinetobacter and Comamonas to `kbase_ke_pangenome` for lignin-degradation gene annotations and aromatic catabolism pathway presence. [src: lignin_community_enrichment]
- Use PICRUSt2 or Tax4Fun on the 16S data to test whether the beta-ketoadipate and protocatechuate lignin catabolism pathways are enriched. [src: lignin_community_enrichment]
- Re-sequence ITS libraries at higher depth to improve replicate consistency in Round 2 groups. [src: lignin_community_enrichment]
- Add intermediate time points within each enrichment round to track the kinetics of community restructuring. [src: lignin_community_enrichment]

## Data files, notebooks and scripts

The report provides processed 16S and internal transcribed spacer (ITS) tables, statistical result files, and notebooks NB00 to NB06. [src: lignin_community_enrichment]

The 16S and ITS data each have their own tables. The 16S operational taxonomic unit (OTU) count matrix, data/16S/otu_table.tsv, is listed as 21 x 3,392. The filtered 16S table is listed as 21 x 1,793, and the rarefied table, rarefied to 24,000 reads, has the same listed size. For ITS, the filtered table excludes LL_1, which had 74 reads, and is listed as 20 x 440. The rarefied ITS table, rarefied to 5,900 reads, is also listed as 20 x 440. [src: lignin_community_enrichment]

Result files include Bray-Curtis distance matrices, mean between-group distances and differential abundance tables for 5 contrasts per marker. Two further files hold PERMANOVA (permutational multivariate analysis of variance) results from a 3-tier design and Kruskal-Wallis test results. [src: lignin_community_enrichment]

The notebooks cover these steps:
- NB00: setup and read quality control (QC). [src: lignin_community_enrichment]
- NB01: read processing, OTU clustering and taxonomy assignment. [src: lignin_community_enrichment]
- NB02: composition overview and OTU filtering. [src: lignin_community_enrichment]
- NB03: alpha diversity. [src: lignin_community_enrichment]
- NB04: PCoA (principal coordinates analysis), 3-tier PERMANOVA and PERMDISP (permutational analysis of multivariate dispersions). [src: lignin_community_enrichment]
- NB05: differential abundance. [src: lignin_community_enrichment]
- NB06: ecological memory quantification. [src: lignin_community_enrichment]

## Caveats and Open Work

- With n=3 per group, the permutation floor is the report's primary statistical limitation. It recommends n>=5 per group for pairwise testing. [src: lignin_community_enrichment]
- Significant PERMDISP for both markers means PERMANOVA captures both location and dispersion effects. [src: lignin_community_enrichment]
- The pre-registered Procrustes bacteria–fungi concordance analysis was not completed. Near-random ITS points would give a poor fit whatever the biology. [src: lignin_community_enrichment]
- Possible causes of poor ITS consistency are low depth (ITS rarefied to 5,900 reads against 24,000 for 16S), very low diversity in enriched groups, and a reference database that may underrepresent environmental taxa. [src: lignin_community_enrichment]
- The study used 97% OTU clustering rather than ASV-level resolution, which may merge closely related species. [src: lignin_community_enrichment] See [[concepts/taxonomic-resolution-and-reference-database-limits-in-amplicon-profiling]].
- ITS taxonomy came from NCBI ITS_RefSeq_Fungi (19,375 sequences) because UNITE could not be downloaded. Genus level is more reliable. [src: lignin_community_enrichment] The report recommends obtaining UNITE. [src: lignin_community_enrichment]
- Missing extraction and library-preparation batch metadata prevents formal assessment of batch effects. [src: lignin_community_enrichment]

## Slots Into

- [[concepts/selective-filtering-of-communities-by-lignin-enrichment]]: one lignin round replaced the base community with a Pseudomonas/Acinetobacter-dominated one. [src: lignin_community_enrichment]
- [[concepts/labile-carbon-effects-on-lignin-degrading-community-structure]]: LC shifted the community toward Acinetobacter and Aeromonas and lowered evenness. [src: lignin_community_enrichment]
- [[concepts/ecological-memory-and-historical-contingency-in-serially-passaged-communities]]: R1 history explained 58.9% of R2 variance against 32.7% for the R2 carbon source. [src: lignin_community_enrichment]
- [[concepts/fungal-community-responses-to-lignin-and-labile-carbon]]: fungal restructuring was extreme but the replicates were inconsistent. [src: lignin_community_enrichment]
- [[concepts/small-sample-limits-in-community-amplicon-statistics]]: the 3 vs 3 permutation floor blocked pairwise and per-OTU significance. [src: lignin_community_enrichment]
- [[concepts/taxonomic-resolution-and-reference-database-limits-in-amplicon-profiling]]: 97% OTUs and the NCBI RefSeq fungal database limit resolution. [src: lignin_community_enrichment]
