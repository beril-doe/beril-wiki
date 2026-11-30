---
type: "Concept"
description: "Whether functional enrichment in cofitness neighborhoods reflects genuine co-regulation or shared laboratory dispensability of genes, and the permutation tests that would separate them; stops at AMR-specific mechanism comparisons."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/counter_ion_effects__REPORT.md"]
---
# Shared dispensability as a confound in cofitness enrichment

Cofitness enrichment may reflect shared laboratory dispensability rather than co-regulation. The evidence comes from one report, [[summaries/amr_cofitness_networks__REPORT]], on antimicrobial resistance (AMR) genes. It raises the confound as an unresolved caveat and proposes tests, but it did not run them. [src: amr_cofitness_networks] Related reports offer parallel cautions about shared-stress and phylogenetic confounds. [src: counter_ion_effects, cofitness_coinheritance]

## The confound

AMR cofitness neighborhoods are enriched for flagellar motility and amino acid biosynthesis. The report cautions that this may reflect shared dispensability under lab conditions rather than mechanistic co-regulation. It offers two competing interpretations of the enrichment. [src: amr_cofitness_networks]

**Interpretation A (co-regulation).** The report hypothesizes that AMR genes are embedded in regulatory programs that co-control resistance, motility and biosynthesis, through shared transcription factors or signaling cascades. [src: amr_cofitness_networks]

**Interpretation B (shared dispensability).** AMR, flagellar and biosynthetic genes are metabolic burdens under standard lab conditions, so knockouts give modestly positive fitness across most experiments. On this view, the signal reflects membership in a lab-dispensable gene class, not a mechanistic link. [src: amr_cofitness_networks]

The report grounds B in the [[entities/fitness-browser]] (FB) conditions. Nearly all FB experiments use shaken liquid culture, where flagella are useless. Most use rich or defined media with amino acid supplements, where biosynthesis is redundant. The report holds that AMR genes are similarly dispensable without antibiotics. [src: amr_cofitness_networks]

The enriched categories are the ones expected to be dispensable in shaken flask culture: motility, chemotaxis and amino acid biosynthesis. Energy metabolism was not enriched (0/25 organisms, fold 0.91 from the permutation test). The report attributes this to energy metabolism being useful in lab conditions. The PMF (proton motive force) competition model would also explain efflux–flagellar correlation, but shared dispensability could produce the same signal. [src: amr_cofitness_networks]

### Why the confound is not obviously fatal

Pearson r subtracts each gene's mean fitness, so uniformly slightly positive fitness alone would give zero correlation. Cofitness therefore needs condition-specific covariation. Dispensable genes could still covary without co-regulation, for example by responding alike to nutrient richness or starvation. Even without this confound, high cofitness implies shared fitness phenotypes, not direct transcriptional co-regulation. [src: amr_cofitness_networks]

## What the existing permutation did not control

The AMR support-network permutation matched random genes by conservation class but not by mean fitness level. The report suggests flagellar enrichment might disappear if random genes shared the slightly-positive fitness distribution of AMR genes. It calls a fitness-matched permutation the key unresolved test. [src: amr_cofitness_networks]

## Tests that would separate the interpretations

- **Fitness-matched permutation.** Draw random non-AMR genes matched on mean fitness (−0.05 to +0.05). If they also show flagellar or biosynthesis enrichment, the enrichment is a shared-dispensability artifact. [src: amr_cofitness_networks]
- **Reading the result.** Enrichment unique to AMR genes among fitness-matched genes would support co-regulation. [src: amr_cofitness_networks]
- **Condition split.** Compute cofitness separately for antibiotic conditions and standard growth. Antibiotic-specific elevation of AMR–flagella cofitness would support a regulatory connection. [src: amr_cofitness_networks]
- **Flagellar knockout fitness.** Check mean fitness of flagellar knockouts across FB experiments. Positive values make shared dispensability plausible. Near-zero or negative values strengthen co-regulation. [src: amr_cofitness_networks]
- **Other gene classes.** Test phage defense, secondary metabolite and other condition-specific genes for AMR-like patterns. A match would make the signal general to lab-dispensable genes, not AMR-specific. [src: amr_cofitness_networks]

## Wider implications

The report generalizes the caveat. Functional enrichment in cofitness neighborhoods can reflect shared experimental context rather than biological co-regulation. Genes dispensable under experimental conditions may show artifactual co-regulation in any cofitness study of lab-grown organisms. The report says its cofitness analysis identifies functional categories, but whether the AMR–motility signal is regulation or shared dispensability stays open. [src: amr_cofitness_networks]

Other reports show the same pattern of a shared-condition confound, with different outcomes. In the metal work, shared osmotic-stress machinery could in principle inflate core enrichment. After removing about 40% shared-stress genes, core enrichment was fully preserved for 12 of 14 metals. The report concludes the finding is not an artifact. That classification was not formally tested for functional enrichment, and the SEED annotation comparison is descriptive. [src: counter_ion_effects] See [[concepts/metal-tolerance-determinants-and-shared-stress-confounding]]. For the phylogenetic analogue, the cofitness–coinheritance report notes that the lack of a far stratum limits separating functional coupling from phylogenetic signal. [src: cofitness_coinheritance]

## Tensions

- Co-regulation is hypothesized to link resistance, motility and biosynthesis through shared regulators. [src: amr_cofitness_networks] The shared-dispensability reading predicts the same enrichment from lab-useless gene classes alone. [src: amr_cofitness_networks] The report leaves this unresolved. [src: amr_cofitness_networks]

## Open Directions

- Run the mean-fitness-matched permutation (−0.05 to +0.05) on the AMR support networks. This would show whether flagellar and biosynthesis enrichment is AMR-specific.
- Split cofitness by antibiotic versus standard conditions. This would test whether AMR–flagella cofitness is elevated only under antibiotic stress.
- Summarize flagellar knockout mean fitness across FB experiments. This would check whether the dispensability premise holds.
- Apply the same matched-permutation design to phage defense and secondary metabolite genes. This would show whether the signal is general to dispensable genes.
