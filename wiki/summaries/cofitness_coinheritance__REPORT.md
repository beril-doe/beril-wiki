---
type: "Summary"
description: "Summary of the project Co-fitness and Co-inheritance in Bacterial Pangenomes."
doc_type: "short"
full_text: "sources/cofitness_coinheritance__REPORT.md"
---
# Co-fitness and Co-inheritance in Bacterial Pangenomes

This report asked whether genes whose knockouts have correlated fitness (co-fit pairs) are also inherited together across genomes of a species. It found a weak but consistent positive co-occurrence signal for co-fit pairs. It also found positive within-module co-occurrence for independent component analysis (ICA) modules, largest in accessory modules. The aggregate pairwise effect is small, and the across-organism test is not significant. [src: cofitness_coinheritance] See [[concepts/co-fitness-as-a-predictor-of-gene-co-inheritance-in-pangenomes]] for the wider question.

## Key Findings

### Pairwise co-occurrence: weak but consistent

Across 9 organisms, 2,253,491 cofit pairs were compared with 22,534,910 random pairs. Random pairs were prevalence-matched: 10 per cofit pair, with each cluster's prevalence matched independently (tolerance +/-5%). Cofit pairs were mapped to pangenome cluster pairs through fb_pangenome_link.tsv, deduplicated, and scored by phi computed from binary genome-by-cluster presence vectors. Overall mean phi was 0.092 for cofit pairs and 0.089 for random pairs. The mean delta phi (cofit minus random) was +0.011 across organisms. Seven of 9 organisms were positive, and 8 of 9 were significant at p<0.05 (Mann-Whitney, two-sided). The report summarizes this as weak but consistent prediction of co-inheritance, with aggregate p=1.66e-29. The aggregate delta was only +0.003 (Mann-Whitney p=1.66e-29). The report concludes that lab-measured functional coupling explains only a tiny fraction of co-inheritance patterns. The Wilcoxon signed-rank test across organisms was not significant (W=9, p=0.13), reflecting high inter-organism variance. [src: cofitness_coinheritance]

Per-organism results (cofit pairs, mean phi cofit vs random, delta, two-sided p):

- Ddia6719: 16,957 pairs, 0.182 vs 0.089, delta +0.093, p<1e-300. [src: cofitness_coinheritance]
- pseudo3_N2E3: 31,959 pairs, 0.458 vs 0.433, delta +0.026, p 6.6e-16. [src: cofitness_coinheritance]
- Phaeo: 14,728 pairs, 0.231 vs 0.222, delta +0.009, p 6.5e-4. [src: cofitness_coinheritance]
- SyringaeB728a: 129,385 pairs, 0.049 vs 0.043, delta +0.006, p 2.9e-4. [src: cofitness_coinheritance]
- Koxy: 162,160 pairs, 0.041 vs 0.038, delta +0.003, p 3.3e-2. [src: cofitness_coinheritance]
- Smeli: 230,516 pairs, 0.029 vs 0.026, delta +0.002, p<1e-17. [src: cofitness_coinheritance]
- Btheta: 242,676 pairs, 0.067 vs 0.067, delta +0.001, p<1e-6. [src: cofitness_coinheritance]
- Putida: 205,323 pairs, 0.171 vs 0.171, delta -0.000, p 0.41. [src: cofitness_coinheritance]
- Korea: 7,994 pairs, 0.447 vs 0.489, delta -0.042, p<1e-6. [src: cofitness_coinheritance]

Ddia6719 gave the strongest signal (delta=+0.093). The report says it did so despite being near-clonal (ANI 99.47%, where ANI is average nucleotide identity), because it kept enough accessory gene variation to detect co-inheritance. pseudo3_N2E3 (ANI 99.66%) also had a positive delta (+0.026). The report names Ddia6719 and pseudo3_N2E3, the species with more gene-content diversity, as having the largest positive deltas. Their high baseline phi makes absolute phi values less interpretable. The report states that the analysis is most informative for species with substantial auxiliary gene content. Putida showed no difference. [src: cofitness_coinheritance]

Two checks limit these results. Korea's negative delta is an artefact: 95.2% of its cofit pairs had NaN phi (not a number), because both genes were at 100% prevalence across 72 genomes, giving zero-variance vectors. Only about 8,000 of 166,601 Korea pairs were computable, and the report attributes the negative delta to statistical noise, not biology. Gene adjacency does not drive the result: only 0.7% of cofit pairs were adjacent (within 5 genes), and excluding them did not change the pattern. Adjacency was defined from Fitness Browser (FB) gene coordinates as within 5 loci on the same scaffold. [src: cofitness_coinheritance]

### Module-level co-occurrence

The module analysis used a different population and test from the pairwise one: it compared within-module mean phi with 1000 prevalence-matched random gene sets, with Benjamini-Hochberg false discovery rate (FDR) correction. Across 6 organisms, 195 ICA modules had within-module mean phi=0.229 against a prevalence-matched null of 0.177 (1000 permutations). The delta was +0.053, and 51/195 modules (26%) were significant at p<0.05. After FDR correction, 21/195 modules (11%) stayed significant at q<0.05. The six organisms were Koxy, Btheta, Putida, Korea, Phaeo and pseudo3_N2E3. [src: cofitness_coinheritance]

Accessory modules had the largest mean delta phi. By core fraction:

- Accessory (<50% core), n=11: mean delta phi +0.108; 8/11 (73%) significant at p<0.05; 4/11 (36%) at FDR q<0.05. [src: cofitness_coinheritance]
- Core (>90% core), n=120: mean delta phi +0.059; 29/120 (24%) at p<0.05; 13/120 (11%) at FDR q<0.05. [src: cofitness_coinheritance]
- Mixed (50-90%), n=64: mean delta phi +0.031; 14/64 (22%) at p<0.05; 4/64 (6%) at FDR q<0.05. [src: cofitness_coinheritance]

The accessory-versus-core difference only trended toward significance (Mann-Whitney p=0.051). [src: cofitness_coinheritance]

Per-organism module results (modules, significant, mean phi, null mean):

- Koxy: 44 modules, 14 (32%) significant, 0.079 vs 0.040. [src: cofitness_coinheritance]
- Btheta: 36 modules, 22 (61%), 0.192 vs 0.086. [src: cofitness_coinheritance]
- Putida: 38 modules, 6 (16%), 0.266 vs 0.202. [src: cofitness_coinheritance]
- Korea: 29 modules, 0 (0%), 0.357 vs 0.308. [src: cofitness_coinheritance]
- Phaeo: 37 modules, 3 (8%), 0.108 vs 0.095. [src: cofitness_coinheritance]
- pseudo3_N2E3: 40 modules, 4 (10%), 0.444 vs 0.409. [src: cofitness_coinheritance]

Btheta had the strongest module-level signal (61% significant). Korea, which the report calls its best pairwise organism, had 0% significant modules. The report notes that all Korea modules are >90% core with prevalence near 1.0. [src: cofitness_coinheritance]

The report interprets the module result as suggesting that coordinated regulation across multiple genes, not just pairwise functional similarity, most strongly constrains co-inheritance. It reasons that co-fitness captures pairwise relationships, while ICA modules capture multi-gene coordinated regulation that may better reflect the selective units constraining co-inheritance. It describes the 48 accessory modules from the module_conservation project as functionally coherent units that travel together through the pangenome. [src: cofitness_coinheritance] See [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]].

### Co-fitness strength, prevalence and phylogeny

Stronger co-fitness scores weakly predicted lower phi (Spearman rho=-0.109, p<1e-300, across 1.04M pairs). The report suggests this reflects a prevalence ceiling effect: the strongest co-fitness pairs are core genes with near-universal prevalence, which leaves little variance for detecting co-occurrence. This is the report's interpretation, not a direct test. More generally, most FB genes map to core clusters (>95% prevalence), where phi approaches 0 for both cofit and random pairs because there is almost no variance, which attenuates the pairwise signal. [src: cofitness_coinheritance]

Cofit pair phi was higher among near genomes (mean=0.102) than medium genomes (mean=0.067), as expected from shared ancestry. Most species had no genomes in the far stratum (>0.05 branch distance). Stratification was computed for 7 of 9 organisms. The lack of a far stratum limits how well functional coupling can be separated from phylogenetic signal. [src: cofitness_coinheritance] See [[concepts/phylogenetic-confounding-of-gene-co-occurrence]].

### Functions of high-phi, high-cofit pairs

Among pairs in the top quartile of both phi and co-fitness, the most common SEED categories by gene count were:

- Metabolism, 15,936. [src: cofitness_coinheritance]
- Transport, 11,940. [src: cofitness_coinheritance]
- Regulation, 6,339. [src: cofitness_coinheritance]
- Motility, 2,929. [src: cofitness_coinheritance]
- Mobile elements, 2,716. [src: cofitness_coinheritance]
- DNA (deoxyribonucleic acid) metabolism, 2,490. [src: cofitness_coinheritance]

### Relation to published work

The report cites Hall et al. (2021), who found that Escherichia coli accessory genes co-occur by function and via mobile genetic elements, consistent with the module-level result (PMID: 34499026). Whelan et al. (2020) developed Coinfinder to detect pangenome gene associations while controlling for phylogeny; the report asks whether fitness-measured coupling predicts those associations (PMID: 32100706). Choudhury et al. (2025) showed that Pseudomonas aeruginosa phylogroups have distinct co-occurrence networks, reinforcing lineage-specific accessory-genome structure (PMID: 40304385). Price et al. (2018) established the Fitness Browser co-fitness data used here; co-fitness identifies genes in the same pathway or complex (PMID: 29769716). [src: cofitness_coinheritance]

## Data and Methods

The report analyzed 11 target species. Presence matrices were extracted with Spark by joining gene_genecluster_junction and gene, two billion-row tables. BROADCAST hints on small filter tables cut query time to about 210 s per organism. Inputs were Fitness Browser top-20 co-fitness partners per gene from the cofit table, genome-by-cluster presence matrices from gene_genecluster_junction and gene, and pairwise genome distances from phylogenetic_tree_distance_pairs, all via Spark. Other inputs were the FB-pangenome link table with 177K gene-to-cluster links, ICA fitness modules, module conservation statistics, and SEED functional-category assignments. [src: cofitness_coinheritance]

Extracted datasets (genomes, clusters, cofit pairs, phylogenetic tree):

- Koxy: 399, 4,942, 423,936, tree yes. [src: cofitness_coinheritance]
- Btheta: 287, 4,649, 328,455, tree yes. [src: cofitness_coinheritance]
- Smeli: 241, 6,004, 528,699, tree yes. [src: cofitness_coinheritance]
- RalstoniaUW163: 141, 4,413, 0, tree yes. [src: cofitness_coinheritance]
- Putida: 128, 5,409, 458,688, tree yes. [src: cofitness_coinheritance]
- SyringaeB728a: 126, 4,999, 371,004, tree yes. [src: cofitness_coinheritance]
- Korea: 72, 4,075, 230,724, tree yes. [src: cofitness_coinheritance]
- RalstoniaGMI1000: 70, 4,723, 0, tree yes. [src: cofitness_coinheritance]
- Phaeo: 43, 3,790, 192,138, no tree. [src: cofitness_coinheritance]
- Ddia6719: 66, 4,694, 250,488, tree yes. [src: cofitness_coinheritance]
- pseudo3_N2E3: 40, 5,513, 507,828, no tree. [src: cofitness_coinheritance]

Outputs include binary presence matrices for 11 species, per-organism cofit pairs, gene coordinates for adjacency, phylogenetic distances for 9 species, per-organism and combined phi results, organism summaries, module co-inheritance scores, and phylogenetically stratified phi. Four notebooks cover Spark extraction, local phi and prevalence analysis, module co-inheritance, and cross-organism meta-analysis with figures. The report lists v1 (2026-02) as the initial report, and v2 (2026-02) added inline figures, notebook provenance, Data and References sections, and renamed Visualizations to Figures. [src: cofitness_coinheritance]

## Caveats and Open Work

- Ralstonia UW163 and GMI1000 were excluded from the primary analysis. They have zero Fitness Browser co-fitness data despite being in its organism table. [src: cofitness_coinheritance] Their high phylogenetic diversity and low ANI would likely make them the most informative. [src: cofitness_coinheritance]
- The pairwise effect is small, and the across-organism test is not significant. [src: cofitness_coinheritance]
- Korea's negative delta reflects noise from mostly uncomputable pairs. [src: cofitness_coinheritance]
- The accessory-module advantage is only a trend. [src: cofitness_coinheritance]
- The lack of far-stratum genomes limits phylogenetic separation. [src: cofitness_coinheritance]
- The prevalence ceiling attenuates the pairwise signal. [src: cofitness_coinheritance]

The report proposes these next steps:

- Re-analyze using only pairs where both clusters are auxiliary (<95% prevalence) to maximize presence/absence variance. [src: cofitness_coinheritance]
- Calculate pairwise Pearson correlations from raw genefitness data for Ralstonia and other organisms lacking pre-computed co-fitness. [src: cofitness_coinheritance]
- Resolve the reference genome mapping to enable phylogenetic distance stratification. [src: cofitness_coinheritance]
- Build module co-transfer networks across species and test whether co-fitness predicts cross-module co-inheritance. [src: cofitness_coinheritance]
- Target additional organisms with >30% auxiliary genes and existing co-fitness data. [src: cofitness_coinheritance]

## Slots Into

- [[concepts/co-fitness-as-a-predictor-of-gene-co-inheritance-in-pangenomes]]: a weak pairwise signal, a separate positive module-level signal, and a negative link between co-fitness strength and phi that the report attributes to a prevalence ceiling. [src: cofitness_coinheritance]
- [[concepts/phylogenetic-confounding-of-gene-co-occurrence]]: near-genome phi exceeds medium-genome phi, and far genomes are mostly missing. [src: cofitness_coinheritance]
- [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]]: accessory modules show the largest delta phi, and all-core Korea modules show no significant modules. [src: cofitness_coinheritance]
