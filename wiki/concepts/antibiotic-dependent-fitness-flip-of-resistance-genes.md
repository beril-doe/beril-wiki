---
type: "Concept"
description: "Whether knocking out resistance genes becomes more harmful when matching or any antibiotic is present, and how mechanism breadth (efflux versus enzymatic) modulates it; stops at baseline cost."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/discoveries.md"]
---
# Antibiotic-dependent fitness flip of resistance genes

This page covers whether knocking out antimicrobial resistance (AMR) genes costs more when an antibiotic is present, and whether efflux versus enzymatic mechanisms differ. The any-antibiotic result is strong (N = 797). The class-matched result is not significant (p = 0.14), so the matching-antibiotic claim rests on weaker evidence. [src: amr_fitness_cost] See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]] for baseline cost, which this page does not cover.

## Literature Context

The candidate papers do not test genome-wide knockout fitness, so none directly replicates the hub's central result. They do bear on the idea that the fitness effect of a resistance gene depends on whether antibiotic is present. They are mostly experiments on single strains or plasmids, or on small sets of strains, and they are not pooled knockout screens.

Several studies find that the cost of carrying resistance shrinks or disappears under antibiotic exposure. In engineered E. coli carrying different trimethoprim resistance genes (dfr), strains with the introduced genes grew slower than sensitive ones at 0 and 10 µg/L. A significant reduction in cost was found already at 10 µg/L [PMID 32890888](https://pubmed.ncbi.nlm.nih.gov/32890888/). In E. coli carrying prophages with or without resistance genes, the resistance genes were more beneficial upon antibiotic exposure, and the benefits of prophages and of resistance genes peaked in different environments [PMID 33347602](https://pubmed.ncbi.nlm.nih.gov/33347602/). For the mcr-1 IncI2 plasmid pBD110, strong colistin selection (4 mg/L) increased plasmid abundance. Moderate pressure (2 mg/L) led to fitness costs and reduced plasmid copy number, and the plasmid was stably maintained for 120 passages without colistin [PMID 41257606](https://pubmed.ncbi.nlm.nih.gov/41257606/). These are laboratory experiments on a few constructs, and the direction of the effect depends on concentration.

Other reports describe amplification of resistance genes. In a single patient's pre- and post-treatment E. coli strains, IS26-mediated blaCTX-M-65 amplification did not impose fitness costs and was associated with faster growth under high antibiotic concentrations [PMID 37802302](https://pubmed.ncbi.nlm.nih.gov/37802302/). In a hypervirulent Klebsiella pneumoniae isolate, a two-copy blaKPC-14 arrangement gave high-level cross-resistance without appreciable fitness cost [PMID 42435862](https://pubmed.ncbi.nlm.nih.gov/42435862/). Both are single-isolate observations. A review of last-resort resistance genes likewise notes that persistence relies on compensatory evolution and context-dependent fitness costs [PMID 41621305](https://pubmed.ncbi.nlm.nih.gov/41621305/).

The corpus finds that 57% of AMR genes show a flip under any antibiotic (Wilcoxon p = 0.0001, N = 797). The stricter class-matched test, with 157 gene-antibiotic pairs, is not significant (p = 0.14). The papers above support the general direction. Resistance genes are less costly, or more useful, when antibiotic is present, so the any-antibiotic result is **consistent with** the literature. They tested matching antibiotics in targeted designs, whereas the corpus's matched test did not reach significance. That gap is not resolved by these papers, and the class-matched result should stay null.

The mechanism-breadth finding is not addressed by any candidate. The corpus reports that efflux genes flip more strongly than enzymatic inactivation genes (+0.094 vs −0.001, MWU p = 0.007). No candidate compares efflux with enzymatic genes, so this finding is **novel** relative to this evidence. It has not been confirmed or contradicted here. The corpus's mean flips are small (+0.045 for any-antibiotic). The papers describe cost changes in different units, such as growth rate and competition, so the numbers cannot be compared directly.

## The flip under any antibiotic

Under any antibiotic, 57% of AMR genes become relatively more important when knocked out than under non-antibiotic conditions (Wilcoxon signed-rank p = 0.0001, N = 797). The mean flip is +0.045 (noabx − abx fitness), which the report reads as a shift from slight burden to slight importance. The report calls this analysis much better powered and highly significant. It suggests the 43% of genes that do not flip likely reflect narrow-spectrum resistance tested against non-matching antibiotics, not non-functional genes. [src: amr_fitness_cost]

## Class-matched validation

The class-matched set is smaller and does not confirm the flip significantly. It has 157 gene-antibiotic pairs, a 54.8% flip rate, a mean flip of +0.113 and a Wilcoxon p of 0.14. The any-antibiotic set has 797 pairs and a 57.0% flip rate. The report attributes the null result likely to small N per class and to organism heterogeneity, with strong flips in some organisms and near-zero flips in others. [src: amr_fitness_cost]

Only four classes had matched antibiotic experiments: beta-lactam, aminoglycoside, chloramphenicol and tetracycline. Macrolide, glycopeptide and polymyxin classes could not be validated. Within the matched set, chloramphenicol resistance genes show the expected flip in 6/6 (100%) cases. Beta-lactam genes (105 pairs across 10 organisms) show a 50% flip rate, which the report considers consistent with many being tested against non-carbenicillin beta-lactams. The report classified 6,804 experiments, of which 443 were antibiotic experiments. [src: amr_fitness_cost]

The amr_pangenome_atlas report proposes using the full link table between the fitness data and the pangenome to test AMR fitness costs under antibiotic stress, not only standard lab media. [src: amr_pangenome_atlas] See [[entities/fitness-browser]].

## Mechanism breadth

The flip depends on mechanism. Efflux genes flip more strongly than enzymatic inactivation genes: +0.094 versus −0.001 (MWU, Mann-Whitney U, p = 0.007). [src: amr_fitness_cost, discoveries] The report states the broader pattern as broad-spectrum mechanisms showing stronger antibiotic-dependent importance than narrow-spectrum ones. Its explanation is that broad-spectrum efflux pumps protect against many antibiotics, so they matter under any antibiotic. Narrow-spectrum enzymes such as beta-lactamases matter only with the matching antibiotic. See [[entities/efflux-pumps]] and [[entities/enzymatic-inactivation-of-antibiotics]]. The report calls this a previously undescribed pattern: the flip is mechanism-dependent although baseline cost is not. [src: amr_fitness_cost]

A related report found that support-network size does not track fitness cost within any mechanism (efflux rho = −0.049, enzymatic rho = +0.038, metal rho = −0.031; all p > 0.4). That report concludes that organism regulatory wiring shapes AMR support networks far more than resistance mechanism does. [src: amr_cofitness_networks]

## Tensions

- The any-antibiotic flip is significant (p = 0.0001), but the class-matched flip is not (p = 0.14). The report ascribes this to power and heterogeneity, not to a real absence. [src: amr_fitness_cost]
- The mechanism contrast rests on any-antibiotic data. The report explains that enzymatic genes flip only under their matching antibiotic, but the matched data are small. [src: amr_fitness_cost]

## Open Directions

- Run the full link-table analysis of AMR fitness under antibiotic stress, to widen the matched sample.
- Re-run the class-matched test per organism, to see which organisms drive the strong and the near-zero flips.
- Split beta-lactam pairs by the exact antibiotic used, to test whether the 50% flip rate reflects non-carbenicillin beta-lactams.
- Find matched experiments for macrolide, glycopeptide and polymyxin classes, which could not be validated.
