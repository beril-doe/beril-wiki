---
type: "Concept"
description: "Whether no single commensal outcompetes a pathogen on its substrates and communities must jointly cover its niche, with growth-kinetics and lag evidence; stops at specific formulation rankings."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Community-level niche coverage and resource depletion for competitive exclusion

This page covers whether any single commensal can outcompete *Pseudomonas aeruginosa* PA14 on its substrates, or whether communities must jointly cover its niche. The report cf_formulation_design finds that no single commensal wins and that a 3–5 organism consortium covers the niche. Its lab growth data are the core support, and the resource-depletion mechanism is a working theory, not a tested result. [src: cf_formulation_design] See [[entities/pseudomonas-aeruginosa-pa14]] and [[summaries/cf_formulation_design__REPORT]].

## Literature Context

The one candidate paper bears on the hub's central idea, which is competitive exclusion through resource limitation, but only indirectly. It studied nasal bacteria, not CF airway communities. It reports that coagulase-negative staphylococci (CoNS) were sensitive to growth inhibition by nasal Actinobacteria, while Staphylococcus aureus isolates were resistant [PMID 30578265](https://pubmed.ncbi.nlm.nih.gov/30578265/). Corynebacterium species varied in how strongly they inhibited CoNS. Three Corynebacterium propinquum isolates inhibited strongly, and seven other Corynebacterium isolates inhibited only weakly [PMID 30578265](https://pubmed.ncbi.nlm.nih.gov/30578265/). Comparative genomics found that the C. propinquum genomes were enriched in iron-acquisition genes and carried a siderophore biosynthetic gene cluster that the weakly inhibitory genomes lacked. The siderophore was identified as dehydroxynocardamine. Iron supplementation rescued CoNS from inhibition, which suggests the inhibition came from iron restriction [PMID 30578265](https://pubmed.ncbi.nlm.nih.gov/30578265/). The authors also report that the cluster is expressed in vivo, based on human nasal metatranscriptomes. They frame this as exploitation competition, in which bacteria deplete or block access to scarce nutrients, as opposed to interference competition through antimicrobials [PMID 30578265](https://pubmed.ncbi.nlm.nih.gov/30578265/). This is an abstract-level summary, and the evidence is in vitro coculture plus genomics and metatranscriptomics.

The corpus's working theory in [[concepts/community-level-niche-coverage-and-resource-depletion-for-competitive-exclusion]] is also a resource-competition argument. It holds that commensals could limit P. aeruginosa by consuming its preferred amino acids in CF sputum. This is **consistent in principle** with the nasal study. Both treat exclusion as nutrient limitation and not as direct antagonism, and both start from the premise that nutrients are scarce in the host niche [PMID 30578265](https://pubmed.ncbi.nlm.nih.gov/30578265/).

The two differ in mechanism and in what they test. In the nasal study the contested resource is iron. Three C. propinquum isolates restrict it through a specialized siderophore trait that most other Corynebacterium isolates lack. This is a species-associated trait of particular organisms, so it is not a property of the community. The corpus instead argues that no single commensal outgrows PA14 on any tested substrate. It reports that commensals beat PA14's maximum growth rate in only 13.8% of substrate comparisons. It also reports that a 3–5 organism consortium covers 100% of PA14's metabolic niche, which it calls an emergent community property. The nasal paper therefore does not support or contradict the community-coverage claim. It shows that single-organism exploitation competition can work when a specialized trait exists, whereas the corpus finds no such individual advantage for carbon substrates.

The corpus's claims about carbon-source depletion, the 1.5× collective depletion argument and the lag advantage (commensals starting before PA14 in 43.1% of comparisons) have no counterpart in the candidate paper. They remain untested against this literature. The nasal paper suggests the hypothesis that iron competition could add to carbon-niche coverage in a CF formulation. That is an extrapolation across body sites and has not been tested.

## The working theory

The report's working theory is that commensal communities can exclude *P. aeruginosa* by consuming its carbon sources, mainly proline, histidine, ornithine, glutamate, aspartate and arginine, which are abundant in cystic fibrosis (CF) sputum. It hypothesizes that if commensals collectively deplete these substrates faster than the pathogen can use them, the pathogen's growth is resource-limited. The report presents its community-level niche coverage model as a way to turn this ecological competition into therapeutic design. [src: cf_formulation_design]

## No single commensal wins

PA14 is generally the faster grower. The report finds no individual commensal outgrows PA14 on any tested substrate. PA14 outgrows the average commensal on every tested substrate in the prebiotic analysis. [src: cf_formulation_design] A digest of the same work states that PA14 outgrows the average commensal on all 20 tested amino acids plus glucose and lactate, with selectivity ratio <1.0 for all. [src: discoveries] Commensals beat PA14's maximum growth rate on only 13.8% of substrate comparisons. The report reads this as PA's catabolic enzyme efficiency, not ribosomal translation rate, driving its advantage on amino acids, and attributes it to specialized amino acid catabolic enzymes. It treats the lab growth data, which directly measure competition on the relevant substrates, as ground truth. [src: cf_formulation_design]

## Community coverage

Individual inferiority does not rule out exclusion. A 3–5 organism consortium collectively covers 100% of PA14's metabolic niche, which the report calls an emergent community property not predictable from individual profiles. The report concludes exclusion must work through community-level resource depletion rather than individual substrate advantage. [src: cf_formulation_design] The digest repeats that this requires 3+ organisms. [src: discoveries] The report presents this as a demonstration of community-level competitive exclusion in which no individual dominates but combinations achieve complete coverage. [src: cf_formulation_design]

*Micrococcus luteus* is the keystone for coverage. Adding it at k=3 achieves 100% PA substrate coverage. It grows on 9 of PA14's 11 preferred substrates, including proline, histidine, glutamate, aspartate, arginine and glucose, and drives the 18% → 100% jump. It has the widest carbon utilization profile among strict-safe candidates. The k=2 formulation reaches only 18% niche coverage. The report argues that full coverage neutralizes PA's fast growth on any single substrate, because all substrates are contested at once. It also argues a 3-organism consortium, each growing at half PA14's rate, still depletes resources 1.5× faster collectively. [src: cf_formulation_design] This is an argument, not a measured depletion.

## Lag and kinetics

Endpoint optical density (OD) shows whether an organism can grow on a substrate, not how fast. The report therefore extracted maximum growth rate, lag time, carrying capacity and area under the curve (AUC) from 676,000 fitted curve points across 32 isolates. These parameters correlate moderately with endpoint OD (r ≈ 0.40) but are not redundant. For the 29 isolates with all three assay types, adding kinetic features to the metabolic overlap model improves prediction to R² = 0.311. [src: cf_formulation_design]

Commensals have one edge: they start growing before PA14 in 43.1% of substrate comparisons (lag advantage > 0). The report suggests delivering commensals before pathogen exposure, or boosting them first with prebiotics, could exploit this window. It adds that pre-establishing commensals could matter more than raw growth rate. [src: cf_formulation_design] Both are suggestions, not tests.

## Limits and related niche evidence

- The k=2 result is a caveat: with only 18% coverage and high per-organism inhibition (84% mean), the report suggests direct antagonism may matter more than niche coverage, a hypothesis for the mouse model. [src: cf_formulation_design] See [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]].
- Single-organism laboratory measures leave out field competition, cross-feeding and syntrophy. [src: lab_field_ecology]
- In an unrelated plant dataset, a PGP–pathogen exclusion C-score analysis was not feasible, because the data held 0 PGP-dominant and 2 pathogen-dominant genera, with 67 dual-nature. [src: plant_microbiome_ecotypes] PGP means plant growth promoting.
- In the IBD report, *Butyricicoccus pullicaecorum* and *Anaerostipes caccae* are hubs in the pathobiont module, sharing the pathobiont niche. [src: ibd_phage_targeting] The report reads negative *B. nordii* coupling with *M. gnavus* and *F. plautii* as consistent with niche competition for polysaccharide substrates. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].
- The nmdc_community_metabolic_ecology report states that community-level amino acid biosynthesis completeness negatively predicts ambient amino acid concentrations, even in noisy cross-study data. [src: nmdc_community_metabolic_ecology] This is community-scale evidence from a different context.

## Open Directions

- Measure resource depletion directly in co-culture. Track amino acid concentrations over time in PA14 plus k=2, k=3 and k=5 consortia, to test whether collective depletion outpaces PA14 as the 1.5× argument predicts.
- Test lag exploitation. Pre-establish the commensals for varied intervals before adding PA14, to test whether the 43.1% lag advantage translates into exclusion.
- Compare niche coverage against direct antagonism, using k=2 versus k=3 in the proposed mouse model.
- Repeat coverage in sputum-like medium, since the substrate list comes from CF sputum literature and planktonic lab growth.
