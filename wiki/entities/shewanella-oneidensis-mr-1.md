---
type: "Organism"
description: "Fitness Browser organism with deep condition coverage that dominates dark-gene prioritization."
sources: ["summaries/discoveries.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
aliases: ["MR-1", "MR1", "Shewanella MR-1"]
---
# Shewanella oneidensis MR-1

Shewanella oneidensis MR-1 (also MR-1, MR1, Shewanella MR-1) is a Fitness Browser organism. Its deep condition coverage makes it dominate dark-gene prioritization in the functional dark matter analysis. [src: discoveries] The report itself cautions that this reflects coverage depth rather than inherent biology. [src: functional_dark_matter] See also [[summaries/functional_dark_matter__REPORT]] and [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]].

## Key facts

- MR-1 contributes 25/100 top fitness-active dark gene candidates and has 587 scored dark genes. [src: discoveries]
- It covers 20.8% of the top-500 in just 3 experiments (stress, nitrogen, carbon). [src: discoveries] The functional dark matter report says these experiments would cover 111 top-500 candidates and make MR-1 the single highest-value organism for dark gene characterization. [src: functional_dark_matter]
- The top 100 candidates span 22 organisms with scores of 0.624–0.715. MR-1 has 25 of them, *P. putida* N2C3 has 18, and Marinobacter has 9. [src: functional_dark_matter]
- The report attributes this to 121 conditions, a large dark gene complement, and 142 genes with |fit| >= 4. [src: discoveries, functional_dark_matter]
- 544 MR-1 dark genes have specific condition recommendations (stress, nitrogen, carbon). [src: functional_dark_matter]
- Deutschbauer et al. (2011) pioneered genome-wide fitness profiling for function prediction in MR-1. They used 121 conditions to propose functions for 40 previously hypothetical genes. [src: functional_dark_matter]
- The report calls the dominance consistent with MR-1's status as a model organism with extensive condition coverage and a large hypothetical gene complement. [src: functional_dark_matter]

## Organism selection routes

Route A prioritizes MR-1 for deep condition evidence. Route B prioritizes Sinorhizobium meliloti for the most kingdom-level dark gene gaps. [src: discoveries]

- **Route A:** MR-1 is selected first, with 587 genes, tractability 0.8, and 121 historical conditions. It has 172 T5 Dawn genes and 257 T4 Penumbra genes. [src: functional_dark_matter]
- **Route B:** MR-1 is third, with 805 OGs (ortholog groups), 105 kingdom gaps and tractability 0.8. Route B weights conservation breadth over condition-specific evidence depth. [src: functional_dark_matter] In the conservation-weighted set it follows *P. putida*. [src: functional_dark_matter]
- **Set cover:** MR-1 ranks first in the dark-gene minimum covering set. [src: functional_dark_matter] In the weighted set-cover analysis, MR-1 also ranks first and contributes 587 genes. [src: functional_dark_matter] See [[entities/greedy-weighted-set-cover-organism-selection]].
- **Evidence-weighted roadmap:** MR-1 ranks first with 61 candidates (47 fitness-active and 14 essential), 83 synteny-validated pairs and 31 cofit-validated pairs. *P. putida* N2C3 has 35 candidates and *P. putida* has 24. [src: functional_dark_matter]

## Top candidate genes

The table gives rank, gene, |fit|, condition, module prediction, domains and score for MR-1 genes among the prioritized dark genes. [src: functional_dark_matter]

| Rank | Gene | \|fit\| | Condition | Module | Domains | Score |
|---|---|---|---|---|---|---|
| 2 | 202463 | 6.4 | stress | PF01145 | YGGT | 0.698 [src: functional_dark_matter] |
| 3 | 199738 | 5.5 | nitrogen | K03306 | Gcw_chp, TIGR02001 | 0.698 [src: functional_dark_matter] |
| 4 | 203545 | 4.0 | nitrogen | K03306 | DUF4124 | 0.694 [src: functional_dark_matter] |
| 5 | 202450 | 3.9 | nitrogen | K03306 | Gly_transporter | 0.693 [src: functional_dark_matter] |
| 8 | 201124 | 5.0 | nitrogen | PF01144 | HgmA_N, HgmA_C | 0.685 [src: functional_dark_matter] |
| 10 | 203247 | 4.6 | stress | PF01145 | GBBH-like_N | 0.685 [src: functional_dark_matter] |
| 11 | 203720 | 4.5 | nitrogen | none | Ser_hydrolase | 0.680 [src: functional_dark_matter] |
| 13 | 203026 | 3.5 | carbon | none | AFG1_ATPase | 0.677 [src: functional_dark_matter] |
| 15 | 201809 | 4.4 | stress | none | PG_binding_3, Glyco_hydro_108 | 0.674 [src: functional_dark_matter] |
| 16 | 201731 | 4.0 | motility | TIGR00254 | ZapC | 0.674 [src: functional_dark_matter] |
| 18 | 202474 | 7.1 | carbon | PF00460 | YggL_50S_bp | 0.672 [src: functional_dark_matter] |

All of these genes have core status. The top 5 fitness-active candidates (4 in MR-1, 1 in *P. putida* N2C3) are described as immediately testable via RB-TnSeq (random barcode transposon sequencing) under their predicted condition classes. [src: functional_dark_matter] See [[entities/random-barcode-transposon-sequencing]].

### Hypotheses

These are the report's suggestions, not established findings.

- **K03306 trio.** Genes 199738, 203545 and 202450 carry K03306 predictions with different domain architectures. This suggests paralogous members of a conserved nitrogen-responsive system. [src: functional_dark_matter] Gene 203545 has the same module but a different domain from 199738, which suggests subfunctionalization. [src: functional_dark_matter] The glycine transporter domain of 202450 suggests a nitrogen/amino acid link. [src: functional_dark_matter] Comparing single and double mutants would test functional redundancy. [src: functional_dark_matter]
- **PF01145 stress family.** Genes 202463 and 203247 both predict PF01145 under stress, pointing to a stress-responsive YGGT/GBBH-like membrane protein family. [src: functional_dark_matter] Gene 203631 (|fit|=4.5) also carries PF01145. [src: functional_dark_matter] Gene 202463 has the highest fitness magnitude among top candidates, a YGGT domain and a co-regulated module. [src: functional_dark_matter]
- **Carbon targets.** Genes 202474 (|fit|=7.1) and 202608 (|fit|=7.3) have the highest fitness magnitudes in the entire top-100. [src: functional_dark_matter]

## Proposed experiments

- The roadmap gives priority 1 to MR-1 under stress. That screen addresses 57 dark genes, 10.7% of the Top 500. [src: functional_dark_matter]
- The Route A stress screen uses RB-TnSeq under 5 stress conditions (oxidative, osmotic, metal, heat, pH). It addresses 161 hypothesis-bearing dark genes, including gene 202463. [src: functional_dark_matter]
- The nitrogen screen uses nitrogen limitation and amino acid supplements. It addresses 74 total dark genes, including the K03306 family with fits of 3.9–5.5. [src: functional_dark_matter]
- The report recommends starting Route A with MR-1 stress/nitrogen screens and *E. coli* CRISPRi (CRISPR interference). [src: functional_dark_matter]
- Specific targets are 202463 under multiple stress conditions, and the 199738/203545/202450 family under nitrogen limitation with single and double mutants. [src: functional_dark_matter]

## Pathway data

MR1 is among the 7 Fitness Browser organisms in the Tier 1 analysis that have GapMind pathway data. [src: pathway_capability_dependency] Shewanella oneidensis (MR1) has 18/18 amino acid pathways complete (100%). Its genome is GCF_000146165.2, with 694 GapMind predictions. [src: essential_metabolome] See [[concepts/conservation-of-amino-acid-biosynthesis-pathways-across-bacteria]].
