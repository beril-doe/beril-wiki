---
type: "Organism"
description: "Alphaproteobacterium with all 18 amino acid pathways complete in GapMind."
sources: ["summaries/amr_fitness_cost__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/discoveries.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
aliases: ["S. meliloti", "Smeli"]
---
# Sinorhizobium meliloti

Sinorhizobium meliloti (also written S. meliloti, abbreviated Smeli) is an alphaproteobacterium. In GapMind it has all 18 amino acid pathways complete. [src: essential_metabolome] It is one of the Fitness Browser organisms in the pathway capability and dependency work. [src: pathway_capability_dependency]

## Key facts

- Smeli is one of the Fitness Browser organisms studied in the pathway capability and dependency work, which lists it with six others. [src: pathway_capability_dependency] Its Tier 1 analysis covers seven Fitness Browser organisms with GapMind pathway data, including Smeli. [src: pathway_capability_dependency]
- The genome is GCF_000006965.1. It has 1,735 GapMind predictions and is present in the collection. [src: essential_metabolome]
- Smeli has 18/18 amino acid pathways complete (100%) in GapMind. [src: essential_metabolome] See [[concepts/conservation-of-amino-acid-biosynthesis-pathways-across-bacteria]].
- The AMR (antimicrobial resistance) conservation analysis names S. meliloti, with 241 genomes, as a well-sampled species. [src: amr_fitness_cost] See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]].

## Co-fitness and co-inheritance

The extracted Smeli dataset held 241 genomes, 6,004 clusters and 528,699 cofit pairs, plus a phylogenetic tree. For 230,516 Smeli cofit pairs, mean phi was 0.029, against 0.026 for random pairs. The delta was +0.002 and the two-sided p-value was <1e-17. [src: cofitness_coinheritance] See [[concepts/co-fitness-as-a-predictor-of-gene-co-inheritance-in-pangenomes]].

## Dark gene prioritization

S. meliloti ranks first when dark genes are prioritized by conservation (Route B). It has 1,630 OGs (ortholog groups) and 195 kingdom-level gaps, because it covers more conserved unknowns. [src: discoveries] The functional dark matter report also ranks it first in the conservation-weighted covering set, giving 1,630 genes and 195 kingdom-level gaps in one place and 1,630 ortholog groups and 195 kingdom gaps in another. That report places P. putida next with 1,043 OGs and 172 kingdom gaps, and S. oneidensis MR-1 with 805 OGs and 105 kingdom gaps. Bacteroides thetaiotaomicron has the highest raw count, 1,382 genes and 267 kingdom gaps, but was deprioritized by its 0.3 tractability. [src: functional_dark_matter]

Route B chose S. meliloti first, with tractability 0.6. Its dark genes span the most kingdom-level true knowledge gaps, meaning broadly conserved genes with zero functional evidence. [src: functional_dark_matter]

Route A prioritizes by a different criterion, and its top organism is Shewanella oneidensis MR-1. MR-1 is chosen for deep condition coverage and many converging evidence lines. S. meliloti ranks third in Route A, with 570 genes and tractability 0.6. It covers Alphaproteobacteria, a distinct lineage, with 316 T4 Penumbra and 90 T5 Dawn genes. [src: functional_dark_matter] See [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]].

## Related pages

- [[summaries/essential_metabolome__REPORT]]
- [[summaries/functional_dark_matter__REPORT]]
- [[summaries/cofitness_coinheritance__REPORT]]
- [[summaries/pathway_capability_dependency__REPORT]]
- [[summaries/amr_fitness_cost__REPORT]]
- [[summaries/discoveries]]
