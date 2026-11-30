---
type: "Concept"
description: "Whether the condition under which a gene matters in the lab predicts the environments of genomes that carry it; covers within-species carrier tests, pre-registered lab–field concordance and its statistical caveats."
sources: ["summaries/conservation_fitness_synthesis__REPORT.md", "summaries/discoveries.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Concordance between laboratory fitness phenotypes and field environments of gene carriers

This page asks whether the condition under which a gene matters in the lab predicts the environments of genomes that carry it. The main evidence is one project on dark genes, which finds 61.7% lab–field concordance, and the pre-registered condition–environment predictions are the benchmark for it. [src: discoveries, functional_dark_matter] The two tests of that rate differ: the binomial test against 50% gives a one-sided p = 0.072, and Fisher's combined probability gives p = 0.031. Independent metagenome correlations agree in direction, but the report says compositional coupling inflates them. Separately, the report states that equivalent null controls were not run for the biogeographic and lab–field concordance analyses. [src: functional_dark_matter]

## Literature Context

The candidate papers are Tn-seq (transposon sequencing) fitness studies. Each maps gene fitness to a condition in one organism. None of them tests whether carrier genomes of a gene come from the environment where the gene matters in the lab, so they only give indirect context.

Several papers show that fitness effects depend on condition. In Staphylococcus aureus, Tn-seq under calprotectin metal limitation found that loss of clpP reduced fitness, and ClpP contributed to pathogenesis in vivo in a calprotectin-dependent manner [PMID 38920392](https://pubmed.ncbi.nlm.nih.gov/38920392/). A separate MRSA Tn-seq study found substantial differences in the genes needed in intracellular and blood environments. It also found that each mouse organ imposed unique growth constraints, and it identified 27 core genes shared across the host environments tested [PMID 40721419](https://pubmed.ncbi.nlm.nih.gov/40721419/). In Caulobacter crescentus, ppk1 was required for recovery from phosphate starvation but not for entry into starvation [PMID 42234530](https://pubmed.ncbi.nlm.nih.gov/42234530/). Proteotoxic stress screens likewise reported genetic- and environment-context-specific vulnerabilities [PMID 41575849](https://pubmed.ncbi.nlm.nih.gov/41575849/). These results agree with the premise of the hub page that lab fitness is condition-specific, and they support its emphasis on stress conditions.

Two papers bear on the plant and soil settings of the hub's examples. In a Burkholderia contaminans isolate from the International Space Station, Tn-seq found that the type II secretion system was critical for establishment in the tomato root zone. The paper reported stress-adaptation mechanisms, rather than antifungal or siderophore gene clusters, as the basis of persistence when the plant was challenged with Fusarium [PMID 41528136](https://pubmed.ncbi.nlm.nih.gov/41528136/). This is loosely consistent with the corpus finding that P. syringae genes with in planta or stress phenotypes are enriched in plant-associated genomes. It is a single-isolate lab result and does not test carrier genomes. A Pseudomonas veronii soil study is a partial caution. It found that most genes important in soil were not soil-specific, because they also affected growth in liquid minimal medium. It also found that flagella and motility mutants gained fitness in soil [PMID 36786610](https://pubmed.ncbi.nlm.nih.gov/36786610/). That finding suggests lab phenotypes do not always map cleanly to an environment. It is also relevant to the corpus's use of motility as a condition class.

The corpus's findings therefore extend this literature and are not in tension with it. The candidate papers stop at lab or host fitness in one organism. The corpus asks whether those phenotypes predict where carrier genomes occur in the pangenome. It reports 29 of 47 testable clusters (61.7%) concordant, but its binomial test is only marginal (p = 0.072). Fisher's combined probability is p = 0.031, and null controls were not run. None of the candidate papers can confirm or refute this carrier-environment link, so it remains novel and moderately supported. The P. veronii result suggests that generalist genes may weaken concordance. That is worth checking in the corpus's accessory-gene null.

## Within-species carrier tests

Carrier versus non-carrier tests that control for phylogeny give a small number of hits. One statement reports 10/137 dark-gene clusters with significant environmental enrichment (FDR, false discovery rate, < 0.05) and 1/67 with AlphaEarth embedding divergence. A separate statement reports that among 151 accessory dark gene clusters testable across 31 species, 10 showed significant environmental category enrichment (FDR < 0.05) and 1 showed significant AlphaEarth embedding divergence. The report provides a table of 151 within-species tests. The claims give different denominators for these counts (137 and 67 against 151), and I do not reconcile them. The report counts the 10/137 result as support for its biogeographic hypothesis (H1d). [src: functional_dark_matter]

The strongest within-species signals are in *Pseudomonas* and *P. syringae*. [src: functional_dark_matter] Two patterns stand out:
- *P. putida* dark genes with stress or nitrogen phenotypes are enriched in clinical or human-associated isolates. The report reads this as suggesting host-associated niche adaptation. [src: functional_dark_matter]
- *P. syringae* dark genes with in-planta or stress phenotypes are enriched in plant-associated genomes, consistent with their lab phenotypes. [src: functional_dark_matter]

| Organism | Gene | Lab phenotype | Carrier environment | OR | FDR |
|---|---|---|---|---|---|
| *P. putida* | PP_0025 | stress, abs fit 4.8 | human_clinical | 27.5 | 7e-6 [src: functional_dark_matter] |
| *P. putida* | PP_3434 | nitrogen, abs fit 3.1 | human_clinical | 28.6 | 7e-6 [src: functional_dark_matter] |
| *P. putida* | PP_0642 | nitrogen, abs fit 2.8 | human_clinical | 11.6 | 0.001 [src: functional_dark_matter] |
| *P. putida* | PP_3105 | stress, abs fit 3.7 | human_assoc | inf | 0.004 [src: functional_dark_matter] |
| *P. putida* N2C3 | AO356_11255 | nitrogen, abs fit 3.4 | freshwater | inf | 0.031 [src: functional_dark_matter] |
| *P. syringae* B728a | Psyr_0167 | in planta, abs fit 4.6 | plant_assoc | 11.9 | 0.005 [src: functional_dark_matter] |
| *P. syringae* B728a | Psyr_2830 | stress, abs fit 3.4 | plant_assoc | 10.9 | 0.031 [src: functional_dark_matter] |
| *B. thetaiotaomicron* | 354052 | stress, abs fit 2.4 | human_assoc | 0.17 | 0.005 [src: functional_dark_matter] |
| *B. thetaiotaomicron* | 350920 | stress, abs fit 2.2 | human_assoc | 0.37 | 0.031 [src: functional_dark_matter] |
| *K. oxytoca* | BWI76_RS15640 | carbon, abs fit 2.1 | human_assoc | 0.14 | 0.031 [src: functional_dark_matter] |

The top-ranked candidate, *P. putida* N2C3 AO356_11255, has carriers exclusively in freshwater/soil environments, matching its nitrogen utilization phenotype. [src: functional_dark_matter] See [[entities/pseudomonas-putida]] and [[entities/pseudomonas-syringae-b728a]].

## Pre-registered lab–field concordance

Of 47 testable dark gene clusters, 29 (61.7%) were concordant with pre-registered condition–environment predictions. Carrier genomes were enriched in the environments predicted by their lab phenotypes. [src: discoveries, functional_dark_matter] The research plan specified 7 condition–environment mappings. Stress conditions were consolidated because the Fitness Browser `expGroup` field uses broad "stress". [src: functional_dark_matter]

The two tests give different p-values. The binomial test against 50% gives a one-sided p = 0.072, with a Wilson score 95% CI of [0.474, 0.742]. The report calls this marginally above chance, and the interval includes 0.50. [src: functional_dark_matter] Fisher's combined probability across the 47 individual tests gives p = 0.031, which the report calls stronger aggregate evidence that concordance is non-random. [src: functional_dark_matter, discoveries] I report both and do not prefer either.

### Concordance by condition type

Concordance was strongest for pH-related genes (100%, n=4) and nitrogen-source genes (78%, n=9). Both groups are small. Six clusters reached FDR < 0.2 in the concordance analysis. They are listed below, with expected environments, carrier versus non-carrier fractions and odds ratios. [src: functional_dark_matter]

| Organism | Gene | Phenotype, abs fit | Expected environments | Carriers vs non-carriers | OR | FDR |
|---|---|---|---|---|---|---|
| *K. oxytoca* | BWI76_RS15525 | carbon, 2.3 | soil, freshwater, plant | 14.3% vs 2.5% | 6.6 | 0.069 [src: functional_dark_matter] |
| *K. oxytoca* | BWI76_RS15535 | carbon, 2.2 | soil, freshwater, plant | 14.3% vs 2.5% | 6.6 | 0.069 [src: functional_dark_matter] |
| *P. putida* N2C3 | AO356_12450 | carbon, 2.1 | soil, freshwater, plant | 62.5% vs 0% | inf | 0.093 [src: functional_dark_matter] |
| *P. putida* N2C3 | AO356_11255 | nitrogen, 3.4 | soil, freshwater, wastewater | 80.0% vs 8.3% | 44.0 | 0.093 [src: functional_dark_matter] |
| *P. putida* N2C3 | AO356_25185 | anaerobic, 2.7 | soil, freshwater, animal | 55.6% vs 0% | inf | 0.178 [src: functional_dark_matter] |
| *P. putida* N2C3 | AO356_24150 | nitrogen, 3.0 | soil, freshwater, wastewater | 55.6% vs 0% | inf | 0.178 [src: functional_dark_matter] |

## Independent metagenomic validation

NMDC data confirmed all 4 testable pre-registered abiotic predictions (nitrogen~nitrogen, pH~pH, anaerobic~dissolved oxygen). [src: discoveries, functional_dark_matter] Nitrogen carriers correlated with nitrogen-rich environments and pH carriers with pH-extreme environments. [src: functional_dark_matter] The validation also confirmed all 7 pre-registered trait predictions. [src: discoveries] In the NMDC analysis, 76/105 abiotic correlations reached significance. The community-level corroboration spans 6,365 metagenomic samples. The report states that compositional coupling inflates the NMDC signal. It still argues that directional agreement across independent datasets supports the inference that lab fitness reflects real ecological function. [src: functional_dark_matter] See [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance]] and [[concepts/metagenome-based-cross-validation-of-genomic-trait-predictions]].

The report concludes that genes important under stress in the lab tend to come from organisms found in stressful environments. It presents this as validating fitness data as a proxy for ecological function. [src: functional_dark_matter, discoveries] It claims novelty, to its knowledge, for this systematic test across multiple organisms and condition classes. [src: functional_dark_matter]

## Weaker or limiting results from other reports

The concordance is weak elsewhere. The genotype-to-phenotype report interprets Fitness Browser concordance as a weak positive: model features are barely more fitness-significant than random genes under matched conditions. [src: genotype_to_phenotype_enigma] In the lab–field ecology report, genera with higher lab tolerance tend to be more abundant at contaminated Oak Ridge sites. That trend is in the predicted direction, but power is limited by the small number of genera. That report claims the first test of whether Fitness Browser measurements predict field ecology at sites where many of its organisms were isolated. It lists community interactions as a reason for mismatch: field competition, cross-feeding and syntrophy are absent from single-organism lab measurements. It cites LaSarre et al. (2020), who showed coculture interactions are not necessarily predictable a priori from single-organism fitness. [src: lab_field_ecology]

The pathway-capability report adopts carbon, nitrogen and stress stratification from field_vs_lab_fitness, which found field-important genes to be 83.6% core versus a 76.3% baseline. It concludes that lab fitness is an incomplete proxy for natural selection, because every latent pathway matters under some conditions. [src: pathway_capability_dependency]

## Related results on conservation

Dark genes with strong fitness effects are dominated by stress conditions (metals, oxidative, osmotic), followed by carbon and nitrogen source utilization. The census gives 12,686 accessory pangenome-linked dark genes, of which 511 also have strong fitness effects. The report calls these 511 the prime candidates for biogeographic analysis. [src: functional_dark_matter]

A prediction that stress dark genes would be more accessory than carbon/nitrogen dark genes was rejected. Stress genes were 23.0% accessory against 25.5% for carbon/nitrogen (Fisher's exact, n=7,491; OR=1.15, p=0.013), the opposite direction. The report concludes that the link between condition specificity and conservation is more complex than a stress=accessory, metabolism=core split. [src: functional_dark_matter]

The gene sets are small (n=50-52), which limits power. DvH fitness effects vary by condition class, but conservation does not cleanly separate field from lab conditions. The report concludes that the magnitude of the fitness effect predicts conservation better than the ecological context. It suggests the core genome reflects general functional importance rather than niche-specific selection. It claims to be the first analysis to stratify RB-TnSeq (random barcode transposon sequencing) effects by ecological relevance. [src: field_vs_lab_fitness] See [[concepts/field-relevant-versus-laboratory-fitness-as-a-predictor-of-gene-conservation]].

## Caveats

- AlphaEarth embeddings cover only 28% of genomes (83K/293K), and NCBI isolation-source metadata is inconsistent. This limits the power of the biogeographic tests. [src: functional_dark_matter]
- Equivalent null controls were not run for the biogeographic and lab-field concordance analyses. [src: functional_dark_matter]
- A full null comparison with annotated accessory genes would strengthen rejection of the null but needs Spark carrier-genome queries. [src: functional_dark_matter]
- The 61.7% rate is marginal under the binomial test, and its confidence interval includes 0.50. [src: functional_dark_matter]
- Laboratory conditions are an impoverished proxy for nature. [src: conservation_fitness_synthesis]
- Whether organisms from more variable environments have more core trade-off genes remains open. The synthesis report proposes connecting laboratory fitness to AlphaEarth environmental data to address it. [src: conservation_fitness_synthesis]

## Open Directions

- Run the annotated-accessory-gene null through the same carrier-genome pipeline. This would test whether 61.7% concordance exceeds what accessory genes give by chance, and it closes the missing-null gap.
- Connect laboratory fitness to AlphaEarth environmental data for organisms from variable environments. This would test whether they hold more core trade-off genes.
- Rerun NMDC validation with a control for compositional coupling, to see how much of the 76/105 significant correlations survive.
- Extend carrier tests to genomes with better isolation-source metadata, to reduce the power loss from sparse coverage.
- Tabulate the 137/67 and 151 test sets side by side, to clarify which clusters each count covers.
- Add more pH and nitrogen-source dark genes to the concordance test, since the 100% (n=4) and 78% (n=9) rates rest on few genes.
