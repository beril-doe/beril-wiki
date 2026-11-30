---
type: "Concept"
description: "Genes without viable transposon mutants have no fitness profiles, so fitness-based prioritization misses them; covers how essential dark genes are ranked from non-fitness evidence and tested by CRISPRi knockdown."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pitfalls.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Essential genes as a blind spot of transposon fitness screens

Genes without viable transposon mutants have no fitness profiles, so fitness-based prioritization misses them. Evidence comes from several projects. The most detailed is functional_dark_matter, which ranks essential dark genes from non-fitness evidence and proposes CRISPR interference (CRISPRi) tests. [src: functional_dark_matter] The CRISPRi tests are proposals, not results. Other reports show the same blind spot: ICA modules contain no essential genes, and conservation estimates are biased toward core enrichment. [src: module_conservation, metal_specificity] See also [[concepts/limits-of-transposon-based-essentiality-calls]] and [[entities/crispr-interference-knockdown]].

## Why essential genes drop out of fitness analyses

Essential genes lack transposon insertions and fitness data, so they are excluded or invisible in many analyses. [src: discoveries, field_vs_lab_fitness, counter_ion_effects]

- Independent component analysis (ICA) fitness modules capture only the non-essential part of the genome's functional architecture. [src: discoveries] In module_conservation, 0 essential genes appear in the 1,116 fitness modules across 32 organisms. [src: discoveries] The report states that ICA modules capture only non-essential genes with measurable fitness variation and transposon insertions, and that essential genes are invisible to ICA because they have no fitness data. [src: module_conservation]
- In a Desulfovibrio vulgaris Hildenborough (DvH) analysis, 678 essential genes (80.1% core) were excluded for lacking transposon mutants. [src: field_vs_lab_fitness] Including them would raise the overall baseline slightly. It would not change condition-class comparisons, which use only non-essential genes. [src: field_vs_lab_fitness]
- A counter-ion analysis excluded putative essentials, ~14.3% of protein-coding genes. These are 82% core, and excluding them affects the original and corrected conservation analyses equally. [src: counter_ion_effects]
- In metal_specificity, the report states that ~14% of protein-coding genes (~82% core) are putatively essential and absent from fitness data. This biases all categories toward core enrichment. The report says the true baseline core fraction is likely lower than 81%, making the reported deltas conservative. [src: metal_specificity]
- In the Fitness Browser bacterial analysis, essential genes with no viable mutants number 27,693 and are 82% core. [src: fitness_effects_conservation]
- Only 4.6% of antimicrobial resistance (AMR) genes were absent from fitness matrices and so putatively essential. A prior analysis with a different organism set estimated a ~14% background essential rate. [src: amr_fitness_cost]

### How to include them

The pitfalls digest, drawing on conservation_vs_fitness, reports that none of the 45 tables in kescience_fitnessbrowser has an explicit essentiality column, insertion count or has-fitness-data flag. Putative essentials are found by comparing the gene table (type='1') against genefitness. Genes absent from genefitness had no viable transposon mutants, which is an upper bound on true essentiality. In fitness_effects_conservation, querying only genefitness misses ~14.3% of protein-coding genes. The report states that fitness-versus-conservation analyses must include these genes or acknowledge that the most extreme fitness category is missing. [src: pitfalls]

## Caveats on calling essentiality

Absence of insertions is an upper bound on essentiality. Genes without fitness data may lack insertions because they are short, in low-complexity regions or at scaffold edges. Essential genes are slightly shorter on average, consistent with some insertion bias. [src: conservation_vs_fitness]

In Acinetobacter baylyi ADP1, transposon sequencing (TnSeq) and gene deletion capture different biology, because transposon insertion is not gene deletion. The 211 knockout-essential genes that TnSeq calls dispensable likely tolerate partial function from transposon-disrupted genes. Among knockout-essential genes, only 7.9% (18/229) are caught by TnSeq at the optimal threshold. The original study analyzed only TnSeq-dispensable genes (n=478). The report calls this limiting, because TnSeq misses most truly essential genes. TnSeq-essential genes have no viable deletion mutants, so they cannot have growth-rate measurements. [src: adp1_triple_essentiality]

## What is known about essential genes' function

Essential genes tend to be well-characterized housekeeping genes. The ADP1 essential genes without KEGG ortholog (KO) annotation (~8%) are therefore potential novel essential functions. [src: acinetobacter_adp1_explorer] Among strain-specific essentials with no pangenome cluster match, 1,259 "essential-unmapped" genes are the least characterized category (44.7% hypothetical). [src: conservation_vs_fitness]

The essential_genome report counts 8,297 hypothetical essential genes across 48 organisms, 20.2% of all essentials. Of these, 3,912 have orthologs and are predictable by its module-transfer method. 4,385 are orphans and are not predictable. The report says its cross-organism essentiality analysis enables function prediction for essential genes outside the reach of fitness profiling. [src: essential_genome]

In truly_dark_genes, the essential fraction is 18.0% for truly dark genes versus 13.4% for annotation-lag genes (OR = 1.420, p < 1e-10). Among the top truly dark candidates, 34 are essential, 53 are in operons and 30 are in ICA fitness modules. [src: truly_dark_genes]

## Ranking essential dark genes without fitness data

In the Fitness Browser census, 9,557 dark genes (16.8%) are essential. Of the 17,344 scored dark genes, 9,557 (55%) are essential. They are invisible to standard RB-TnSeq, with zero rows in genefitness. They make up 55% of phenotype-bearing dark genes but are systematically missed by fitness-based scoring. [src: functional_dark_matter]

None appear in the NB05 top 100. Their fitness importance scores sit at the essentiality bonus floor, and the tractability dimension penalizes them as non-knockable. The report therefore scores them separately, so they are not penalized for lacking fitness data they structurally cannot have. This NB07 scoring uses five dimensions, weighted as follows: gene neighbor context (0.25), cross-organism conservation (0.20), phylogenetic breadth (0.20), domain annotations (0.15) and CRISPRi tractability (0.20). [src: functional_dark_matter]

The top 50 candidates score 0.740–0.875 and span 15 organisms. These scores exceed the fitness-active top 100 (0.624–0.715), which the report attributes to stronger conservation and neighborhood signals. All top-50 candidates have high-confidence hypotheses derived from operon context. The report says scores are high where several evidence lines converge. These are detectable domains, widely conserved ortholog groups, conserved neighborhoods with annotated partners, and CRISPRi-amenable organisms. [src: functional_dark_matter]

Top ten candidates, all with high hypothesis confidence:

| Rank | Organism | Locus | Score | Domains | Operon context |
|---|---|---|---|---|---|
| 1 | E. coli Keio | 14796 | 0.875 | YbeY, TIGR00043 | ion transport + NTP hydrolase [src: functional_dark_matter] |
| 2 | Shewanella MR-1 | 200382 | 0.874 | RimP_N, DUF150_C | tRNA-Met + NusA [src: functional_dark_matter] |
| 3 | K. oxytoca | BWI76_RS08540 | 0.865 | OmpA, TIGR02802 | TolB + CpoB (cell division) [src: functional_dark_matter] |
| 4 | P. putida N2C3 | AO356_29395 | 0.838 | Peptidase_M20 | ABC transporter + peptidase [src: functional_dark_matter] |
| 5 | Shewanella MR-1 | 201473 | 0.835 | EarP, TIGR03837 | EF-P + flavodoxin [src: functional_dark_matter] |
| 6 | E. coli Keio | 14768 | 0.833 | DUF493 | lipoate biosynthesis + PBP5 [src: functional_dark_matter] |
| 7 | Shewanella MR-1 | 200359 | 0.833 | YbeY, TIGR00043 | CorC + PhoH [src: functional_dark_matter] |
| 8 | P. putida | PP_1910 | 0.828 | YceD | 50S ribosomal L32 + PlsX [src: functional_dark_matter] |
| 9 | P. putida | PP_5002 | 0.828 | GBBH-like_N | HslVU protease + PhaC1 [src: functional_dark_matter] |
| 10 | E. coli Keio | 11474 | 0.825 | DUF4109 | tRNA-Met + translation [src: functional_dark_matter] |

A second table in the report adds predictions for the top three. Gene 14796 in E. coli K-12 is conserved in 5+ phyla, sits in a synteny-confirmed operon and is predicted to mediate ion transport. Gene 200382 in S. oneidensis MR-1 is a predicted ribosome assembly factor in a conserved neighborhood. BWI76_RS08540 in K. oxytoca is predicted to act in cell division and is conserved across Enterobacteriaceae. The report names these three as its highest-priority CRISPRi targets: Keio:14796 (YbeY domain, score 0.875), MR-1:200382 (RimP_N/DUF150_C, score 0.874) and Koxy:BWI76_RS08540 (OmpA/TIGR02802, score 0.865). [src: functional_dark_matter]

The ranking is sensitive to weights. Dropping tractability retains only 18/50 (36%) of the top candidates, and dropping neighbor context retains 24/50 (48%). Six remain always in the top 50 and 19 always in the top 100 across weight choices. [src: functional_dark_matter]

## CRISPRi as the proposed test

The report proposes CRISPRi because it offers an experimental path that transposon mutagenesis cannot. Gene neighborhood analysis recovers context for 97.2% of these genes. The covering set holds 8,900 essential genes that cannot be studied by transposon knockout. It assigns them to specific organisms for CRISPRi-based approaches. The action plan recommends CRISPRi approaches for them. Candidates are genes with no viable knockout but with usable neighborhood, conservation and domain evidence. [src: functional_dark_matter]

The recommended approach is CRISPRi knockdown with growth curves under standard and stress conditions. It uses Mobile-CRISPRi for non-model organisms. Specific designs for the top 50 are in NB07. [src: functional_dark_matter] The truly_dark_genes report likewise suggests that Mobile-CRISPRi could enable rapid functional testing across organisms. [src: truly_dark_genes] Each design gives target organism, sgRNA target, growth condition, expected phenotype and validation strategy. For the top candidate, Keio:14796, the report predicts ion transport from operon context. It proposes knockdown in E. coli Keio on varied carbon/nitrogen sources, monitoring OD600 for growth defects. A proposed E. coli K-12 experiment knocks down the top 20 essential dark genes. It leverages the highest tractability (0.9) and mature tools. [src: functional_dark_matter] The essential_genome report separately proposes testing its 1,382 module-transfer predictions by CRISPRi under conditions predicted from module context. [src: essential_genome]

Output tables are data/gene_neighbor_context.tsv (57,011 neighbor profiles), data/essential_dark_scored.tsv (9,557 scored essentials) and data/essential_prioritized_candidates.tsv (top 50 with designs). [src: functional_dark_matter]

## Open Directions

- Run the proposed E. coli K-12 CRISPRi knockdown of the top 20 essential dark genes. This would test whether operon-context hypotheses, such as ion transport for Keio:14796, predict growth defects.
- Compare the 211 knockout-essential, TnSeq-dispensable ADP1 genes with CRISPRi knockdown. This would test the partial-function explanation.
- Repeat the dark-gene ranking with varied weights and check how the 6 always-top-50 genes fare experimentally. The top 50 depend on tractability and neighbor weights.
- Estimate how much of the essential set reflects short-gene insertion bias rather than true essentiality. This would calibrate the upper-bound definition.
- Seek non-orthology evidence for the 4,385 orphan hypothetical essentials that the module-transfer method cannot predict.
- Test whether the higher essential fraction of truly dark genes (18.0% vs 13.4%) holds when essentiality is called by a method other than absence from genefitness.
