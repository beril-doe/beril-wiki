---
type: "Method"
description: "Greedy weighted set-cover algorithm selecting a minimum set of organisms covering priority-weighted dark genes, in evidence-weighted and conservation-weighted variants."
sources: ["summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md"]
aliases: ["minimum covering set"]
---
# Greedy weighted set-cover organism selection

Greedy weighted set-cover organism selection (also called the minimum covering set) is a greedy algorithm. It picks a small set of organisms that together cover priority-weighted dark genes. The functional_dark_matter report ran it in two variants, an evidence-weighted Route A and a conservation-weighted Route B. Each selects 42 organisms. [src: functional_dark_matter] The cross-project digest reports the same figures: both routes select 42 organisms covering ~95% of priority and share 39 organisms. [src: discoveries] See [[summaries/functional_dark_matter__REPORT]] and [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]].

## Key facts

- The algorithm is greedy and weighted, and it optimizes priority value × tractability × phylogenetic diversity. [src: functional_dark_matter]
- Each dark gene is assigned to exactly one organism for experimental follow-up. [src: functional_dark_matter]
- Outputs are data/minimum_covering_set.tsv, with 16,488 gene-to-organism assignments, and data/experimental_action_plan.tsv, with 42 organism action plans. [src: functional_dark_matter]

## Route A: evidence-weighted (NB09)

Route A optimizes Σ(composite_score) × tractability × phylo_diversity. It was run over the 16,488 scored dark genes. It selected 42 organisms from 28 genera, covering 95% of total priority value. It targets genes with testable hypotheses. [src: functional_dark_matter]

[[entities/shewanella-oneidensis-mr-1|MR-1]] ranks first and contributes 587 genes. Thirty-two organisms suffice for 80% coverage. The report suggests starting with MR-1 stress and nitrogen screens and *E. coli* CRISPRi (CRISPR interference) for targeted hypothesis testing. [src: functional_dark_matter]

## Route B: conservation-weighted (NB11)

Route B optimizes Σ(importance) × tractability × phylo_bonus. Phylo_bonus penalizes genus-redundant selections. Across 28,584 high-priority dark genes, it selects 42 organisms from 28 genera. These cover 95.6% of total importance-weighted priority. It targets discovery of functions for broadly conserved true knowledge gaps. The report suggests starting with *S. meliloti*, *P. putida* and MR-1 broad phenotypic screens. [src: functional_dark_matter]

## Relation between the routes

The routes share 39 organisms but order them differently, reflecting different experimental strategies. [src: discoveries, functional_dark_matter] The report calls them complementary. Route A gives mechanistic insight for genes with hypotheses, and Route B discovers functions for conserved true knowledge gaps. [src: functional_dark_matter] This lets targeted hypothesis testing and novel function discovery draw on largely the same organisms. [src: discoveries] Route B's ordering complements NB09's evidence-weighted ordering and emphasizes completely unknown functions. [src: functional_dark_matter]

## Extension to non-Fitness Browser candidates

Running the covering set with all 73 candidates gave a 50-organism set. It covers 98.7% of ortholog groups (OGs) across 6 phyla. Fitness Browser-only candidates gave 41 organisms across 4 phyla. The 50-organism set includes 16 non-Fitness Browser organisms, among them *P. aeruginosa* PAO1 (#1, 3,713 OGs), *M. tuberculosis* (#6, Actinomycetota) and *C. jejuni* (#48, Campylobacterota). [src: functional_dark_matter]

## Related

See also [[summaries/discoveries]] and [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]].
