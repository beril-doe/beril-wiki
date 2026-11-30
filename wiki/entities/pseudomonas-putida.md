---
type: "Organism"
description: "Fitness Browser organism (Putida) with null pairwise co-inheritance delta."
sources: ["summaries/cofitness_coinheritance__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/respiratory_chain_wiring__REPORT.md", "summaries/thermodynamic_impact__REPORT.md"]
aliases: ["KT2440", "P. putida", "P. putida KT2440", "Putida"]
---
# Pseudomonas putida

Pseudomonas putida KT2440 (also P. putida, Putida) is a Fitness Browser (FB) organism that appears in several BERIL projects. Its cofitness result is null, and it has no metal fitness data. [src: metal_fitness_atlas, cofitness_coinheritance]

## Key facts

- Pseudomonas putida KT2440 is a workhorse for bioremediation and metabolic engineering. [src: metal_fitness_atlas]
- It is a well-studied aromatic degrader that channels diverse aromatic compounds through the β-ketoadipate pathway ([[entities/ketoadipate-pathway]]). [src: respiratory_chain_wiring]
- Its genome is GCF_000007565.2, with 1,041 GapMind predictions. [src: essential_metabolome]
- The Tier 1 analysis of Fitness Browser organisms with GapMind pathway data includes Putida. [src: pathway_capability_dependency]

## Cofitness and co-inheritance

Putida shows no co-inheritance signal for cofit pairs. 205,323 cofit pairs had mean phi 0.171, against 0.171 for random pairs. The delta was -0.000 and the two-sided p-value 0.41. The extracted dataset held 128 genomes, 5,409 clusters and 458,688 cofit pairs, with a phylogenetic tree. The module analysis listed 38 modules, of which 6 (16%) were significant. Mean phi was 0.266 and the null mean 0.202. [src: cofitness_coinheritance] See [[concepts/co-fitness-as-a-predictor-of-gene-co-inheritance-in-pangenomes]] and [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]].

## Pathways and metabolism

GapMind found 18/18 amino acid pathways complete (100%) in Putida. [src: essential_metabolome] The 62 GapMind carbon pathways miss genus-specific capabilities, notably toluene, naphthalene and benzoate degradation. One report hypothesizes that aromatic degradation pathways likely carry stronger environmental signal. The same report cites Belda et al. (2016) for 92 catabolic pathways in the re-annotated KT2440 genome. It cites Nikel & de Lorenzo (2018) for broad use of sugars, organic acids and aromatics. [src: pseudomonas_carbon_ecology] A separate report states that its P. putida aromatic fitness data align with published knowledge of Pseudomonas aromatic catabolism. [src: respiratory_chain_wiring]

The thermodynamics report lists a KT2440 model as Proteobacteria, GramNeg template, with 1,350 genes, 1,494 reactions and growth 0.1667. Its TMFA (thermodynamics-based metabolic flux analysis) impact table gives 1,018 constrained reactions and 24 flux-changed reactions (percentage column 1.61). It also gives 14 newly blocked, 9 newly active and 0 reversed reactions, and 17 Marvin-versus-OPAM2 differences. [src: thermodynamic_impact]

## Dark gene prioritization

P. putida ranks well for dark gene follow-up. In the evidence-weighted roadmap it comes after P. putida N2C3, with 24 candidates. In the conservation-weighted covering set it follows Sinorhizobium meliloti, with 1,043 genes and 172 kingdom gaps. The report also gives 1,043 ortholog groups (OGs) and 172 kingdom gaps. In Route B it is second, with tractability 0.8, combining high tractability with deep conserved-unknown coverage. [src: functional_dark_matter] See [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]].

The report lists four P. putida genes with fitness phenotypes and carrier environments (see [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers]]). [src: functional_dark_matter]

- PP_0025: stress phenotype, |fit| 4.8, carrier environment human_clinical, odds ratio 27.5, FDR (false discovery rate) 7e-6, module prediction PF13193. [src: functional_dark_matter]
- PP_3434: nitrogen phenotype, |fit| 3.1, carrier environment human_clinical, odds ratio 28.6, FDR 7e-6. [src: functional_dark_matter]
- PP_0642: nitrogen phenotype, |fit| 2.8, carrier environment human_clinical, odds ratio 11.6, FDR 0.001, universal breadth. [src: functional_dark_matter]
- PP_3105: stress phenotype, |fit| 3.7, carrier environment human_assoc, odds ratio inf, FDR 0.004. [src: functional_dark_matter]

## Metal data gap

Putida has FB fitness matrices but zero metal experiments. It is the only FB organism with no metal data. It has the 5th-highest metal gene repertoire score among FB organisms (0.707). The report proposes a full panel (Co, Ni, Cu, Zn, Al, Cr, U) to link the atlas to the P. putida engineering literature and to validate or refute the predicted tolerance. [src: metal_fitness_atlas] See [[concepts/metal-coverage-gaps-and-proposed-validation-experiments]].
