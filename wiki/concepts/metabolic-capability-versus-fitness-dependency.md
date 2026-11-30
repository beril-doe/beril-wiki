---
type: "Concept"
description: "Whether genomically complete pathways are needed for growth, comparing GapMind predictions with growth and RB-TnSeq fitness, incl. pathway-to-gene mapping, coverage limits, thresholds and pathway category; stops at evolutionary inference."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
aliases: ["Latent metabolic capability versus fitness dependency"]
---
# Metabolic capability versus fitness dependency

This page asks whether pathways that a genome encodes completely are actually needed for growth. It compares [[entities/gapmind]] predictions with growth and random barcode transposon sequencing (RB-TnSeq) fitness. Two analyses carry the evidence. metabolic_capability_dependency covered 48 Fitness Browser (FB) organisms and 1,695 pathway-organism pairs. pathway_capability_dependency classified 161 pairs from 7 FB organisms. Both find that genomic completeness is an imperfect proxy for functional importance: "genomic capability and metabolic dependency are distinct". [src: metabolic_capability_dependency, pathway_capability_dependency] The size of the latent fraction depends on the threshold chosen, on the noisy pathway-to-gene mapping, [src: metabolic_capability_dependency] and on laboratory conditions that only partly capture natural selection. [src: pathway_capability_dependency]

## Literature Context

Of the two candidate papers, only one bears on this page. The other, on epidermal resident memory T cell fitness in mouse skin [PMID 41468295](https://pubmed.ncbi.nlm.nih.gov/41468295/), concerns immune-cell persistence, not bacterial pathways. It says nothing about GapMind, pathway completeness or gene dependency, so it is not used here.

The relevant paper is a transposon-insertion sequencing (Tn-Seq) study of Geobacter sulfurreducens [PMID 28674067](https://pubmed.ncbi.nlm.nih.gov/28674067/). It built libraries with >33,000 unique insertions and an average of 9 insertions/kb. These allowed each gene's fitness to be assessed in a single experiment. With soluble fumarate as the electron acceptor, mutations in 1,214 different genomic features impaired growth. The authors also resolved the significance of 270 genes whose annotation was unclear because of one or more functional homologs. With a poised electrode as the acceptor, a subset of genes caused at least a 50% reduction in apparent growth rate. Some of these genes were not required for Fe(III) oxide reduction. The extABCD conduit complex and the esnABCD sensing network are examples. The authors conclude that electrode respiration and Fe(III) oxide respiration rely on distinct mechanisms [PMID 28674067](https://pubmed.ncbi.nlm.nih.gov/28674067/). This is a single organism, and the abstract reports no pathway-completeness comparison.

This result is consistent with the hub's central claim that genomic capability and fitness dependency are distinct. The same organism, with the same genome, shows different gene requirements under different electron-acceptor conditions. That supports the condition-specific reanalysis in pathway_capability_dependency, where all 66 Latent Capability pairs became fitness-important under at least one condition type. It also fits the reading of "latent" as conditionally active, not as genomic baggage. The Geobacter paper's treatment of homolog-obscured genes parallels the corpus's explanations for divergence, which are redundant pathways and paralogs. It is only an analogy, because that paper does not test pathways.

The corpus goes beyond this paper in scale and method. It compares GapMind completeness with RB-TnSeq fitness across 48 Fitness Browser organisms and 1,695 pathway-organism pairs, and it reports a 15.8% latent fraction. The Geobacter study offers no equivalent quantification. Its Tn-Seq data neither confirm nor contradict the corpus's threshold-sensitivity or pathway-category findings. The literature candidates therefore give only indirect, single-organism support. The 15.8% figure, the carbon versus amino acid contrast and the 41.0% seven-organism latent share remain novel relative to these papers.

## How much complete-pathway capability is fitness-neutral

Across 1,695 pathway-organism pairs from 48 FB organisms, 15.8% of genomically complete pathways were latent capabilities. These are pathways with no detectable fitness importance under the tested conditions. The counts were 881 active (51.9%), 547 intermediate (32.3%) and 267 latent (15.8%). An additional 32.3% of complete pathways fell in the intermediate zone. The report defines the latent capability fraction as the fraction of complete-but-fitness-neutral pathways. It claims, to its knowledge, the first systematic quantification of this fraction across diverse bacterial species using genome-wide fitness data. [src: metabolic_capability_dependency]

The latent fraction varied by organism, from 0 to 31.6% with a mean of 15.0%. It was highest in Pseudomonas syringae strains and Klebsiella michiganensis. [src: metabolic_capability_dependency]

### Seven-organism four-category classification

A separate four-category classification used 7 FB organisms × 23 GapMind pathways. It gave 35.4% Active Dependencies (complete and fitness-important) and 41.0% Latent Capabilities (complete but fitness-neutral in rich media). It also gave 14.9% Incomplete but Important and 8.7% Missing. [src: discoveries] These figures come from a different set of organisms and pathways, with different framing, so they are not directly comparable with the 48-organism numbers.

The classification yields 161 organism-pathway pairs. Only 7 of 48 FB organisms have matching GapMind genome data. Pathways were called complete when GapMind predicts completeness in >50% of conspecific genomes. They were called fitness-important when a composite importance score exceeded a data-driven median threshold. [src: pathway_capability_dependency]

| Class | Definition | Pairs |
|---|---|---|
| Active Dependency | complete + important; the organism needs and uses the pathway [src: pathway_capability_dependency] | 57 (35.4%) [src: pathway_capability_dependency] |
| Latent Capability | complete + not important; encoded but dispensable under tested conditions [src: pathway_capability_dependency] | 66 (41.0%) [src: pathway_capability_dependency] |
| Incomplete but Important | not complete + important; dependence GapMind misses, likely annotation gaps or salvage routes [src: pathway_capability_dependency] | 24 (14.9%) [src: pathway_capability_dependency] |
| Missing | not complete + not important; absent and unneeded [src: pathway_capability_dependency] | 14 (8.7%) [src: pathway_capability_dependency] |

Latent Capability is the largest single category. These pathways are genomically complete but their genes show no significant fitness defects under standard conditions. The report reads the 41% rate as suggesting that nearly half of complete pathways are conditionally, but not permanently, dispensable. [src: pathway_capability_dependency]

### Condition-specific reanalysis

Condition-type stratification separates fitness effects into nitrogen source, carbon source, stress and other conditions. All 66 Latent Capability pairs became fitness-important under at least one condition type. [src: pathway_capability_dependency] The digest also states that all Latent Capabilities became fitness-important under condition-specific analysis, such as nitrogen limitation, stress or carbon source shifts. [src: discoveries] Nitrogen limitation, stress and carbon limitation most often trigger reclassification. The report therefore reads "Latent Capability" as "conditionally active" rather than "genomic baggage". [src: pathway_capability_dependency] It reads this as support for the core_gene_tradeoffs finding that laboratory fitness underestimates natural selection on metabolic genes. [src: discoveries]

This result has a limit. The median threshold splits pathways about 50/50 by construction. With enough condition types, some pathways will inevitably cross it, so "all become important" should be read with that in mind. [src: pathway_capability_dependency]

## Pathway category

Pathway category strongly predicted dependency class (χ²=163.6, df=4, p=2.5×10⁻³⁴). [src: metabolic_capability_dependency]

| Category | Active | Intermediate | Latent | Total |
|---|---|---|---|---|
| Amino acid biosynthesis | 467 (63.5%) | 220 (29.9%) | 48 (6.5%) | 735 [src: metabolic_capability_dependency] |
| Carbon source utilization | 355 (39.8%) | 320 (35.9%) | 217 (24.3%) | 892 [src: metabolic_capability_dependency] |
| Other | 59 (86.8%) | 7 (10.3%) | 2 (2.9%) | 68 [src: metabolic_capability_dependency] |

Carbon utilization pathways were 3.7× more likely to be latent than amino acid biosynthesis pathways (24.3% vs 6.5%). The report reads the gap as reflecting distinct selective pressures. It argues that amino acid biosynthesis is largely essential because organisms cannot scavenge all amino acids in all tested conditions. It offers a testable prediction: organisms in nutrient-rich environments should disproportionately lose carbon-pathway genes over evolutionary time, while amino acid biosynthesis genes stay under stronger purifying selection. [src: metabolic_capability_dependency]

It cautions that condition-dependent carbon pathways, such as deoxyribose or ethanol utilization, may look latent in the laboratory despite ecological importance. It calls its reading consistent with Ramoneda et al. (2023), who found auxotrophies widespread but concentrated in nutrient-rich environments, including host-associated organisms. It also calls it consistent with D'Souza et al. (2014), who reported a ~13% fitness benefit from biosynthetic gene loss when neighbors supply the metabolites. Its first hypothesis (H1) aligns with D'Souza et al., suggesting many complete pathways in nutrient-rich environments may already be functionally neutral. The report reads the most variable amino acid pathways as retained biosynthetic independence in some populations and loss in others, consistent with Ramoneda et al. (2023) across 26,277 bacterial genomes. [src: metabolic_capability_dependency] These are literature-consistency arguments, not tests. For the conservation side, see [[concepts/conservation-of-amino-acid-biosynthesis-pathways-across-bacteria]].

## Thresholds and importance score

In metabolic_capability_dependency, the report defined active pathways as mean |t-score| > 2.0 OR >20% essential genes. It defined latent pathways as mean |t-score| < 1.0 AND <5% essential genes. Intermediate pathways fall between the two. [src: metabolic_capability_dependency]

The latent fraction is threshold-sensitive. Varying the active threshold ±25% (1.5–2.5) and the latent threshold ±25% (0.75–1.25) gave latent fractions of 4.7% to 21.1% (SD = 5.9 percentage points across 16 threshold combinations). The report attributes this to the large intermediate zone (32.3%). Across the full range, the qualitative conclusion held: a non-trivial fraction of complete pathways were fitness-neutral, with carbon pathways most affected. [src: metabolic_capability_dependency]

The pathway_capability_dependency score is composite: 40% essentiality (fraction of pathway genes that are putative essentials), 30% fitness breadth (fraction of conditions with significant phenotype) and 30% fitness magnitude (severity of the worst fitness defect). The report calls for calibration against an independent validation set, such as known essentials from essential_metabolome, to give a more defensible threshold. [src: pathway_capability_dependency]

## Pathway-to-gene mapping and coverage limits

The analysis computed pathway fitness metrics for 48 organisms spanning proteobacteria, firmicutes and other phyla. It used SEED subsystem annotations as a proxy to map GapMind pathway members to FB genes. [src: metabolic_capability_dependency] See [[entities/seed-subsystems]] and [[entities/fitness-browser]].

- The proxy introduces noise: related-subsystem genes are false positives that dilute the fitness signal and may misclassify pathways. [src: metabolic_capability_dependency]
- The report proposes using GapMind per-step gene assignments instead, to improve precision and reduce false positives. [src: metabolic_capability_dependency]
- The 7-organism analysis instead maps FB genes through FB-native KEGG annotations (besthitkegg to keggmember to EC to KEGG map to GapMind pathway), not the pangenome link table. [src: pathway_capability_dependency] Missing or incorrect KEGG annotations cause genes to be missed and may underestimate genes per pathway. [src: pathway_capability_dependency]
- Only 7 of 48 FB organisms have GapMind data. This limits Tier 1 to model organisms whose near-complete core genomes compress the conservation validation signal. [src: pathway_capability_dependency]
- That analysis does not assess cofactor biosynthesis, lipid metabolism or secondary metabolism. [src: pathway_capability_dependency]
- Condition-type stratification only partially addresses the inability of laboratory RB-TnSeq to capture natural selective pressures. [src: pathway_capability_dependency]
- Deoxyribonate and myoinositol had no matching SEED role descriptions and are absent from all analyses. [src: metabolic_capability_dependency]
- Full-name phenylalanine and tyrosine lacked SEED coverage, but the phe and tyr entries were included through abbreviation-based matching. [src: metabolic_capability_dependency]
- Alanine was excluded for all organisms because fewer than 3 SEED-annotated genes met the minimum coverage. [src: metabolic_capability_dependency]
- The attempt to link FB organisms to GapMind species clades through NCBI taxonomy IDs returned zero matches. The relevant column held boolean strings, not numeric taxids. [src: metabolic_capability_dependency]
- Downstream analyses therefore use organism-level aggregates, which may reduce the precision of the H2a conservation comparison. [src: metabolic_capability_dependency]
- GapMind covers ~80 carbon and amino acid pathways, not full metabolism, so many gapfilled reactions fall outside it. [src: annotation_gap_discovery]
- GapMind's 62 carbon pathways miss genus-specific capabilities, particularly toluene, naphthalene and benzoate degradation central to Pseudomonas putida ecology. [src: pseudomonas_carbon_ecology] They may also be too coarse for strain-level niche differences within environmental Pseudomonas species. [src: pseudomonas_carbon_ecology]
- Pathway completeness measures gene presence, not expression. Transcriptomics would be needed to test whether expressed biosynthesis correlates more strongly with metabolite pools. [src: nmdc_community_metabolic_ecology]
- Coverage of 48 organisms is small against the 293,000 genomes with pathway predictions, so results may not generalize across taxa. [src: metabolic_capability_dependency]
- Laboratory-biased experiments may inflate the latent fraction. [src: metabolic_capability_dependency]

See also [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

## Agreement of GapMind with growth in one organism

In Pseudomonas FW300-N2E3, GapMind predicted complete pathways for 13 metabolites. These were lactate, valine, alanine, arginine, aspartate, glutamic acid, glycine, phenylalanine, proline, trehalose, tryptophan, malate and lysine. All 13 also showed growth in FB experiments. The report calls this perfect agreement a validation of GapMind's accuracy and utility for this organism. It cites Price et al. (2022) for high accuracy against fitness data. It adds that GapMind 2024 improved amino acid biosynthesis annotations and that pangenome-level predictions inherit this. [src: fw300_metabolic_consistency]

This is a single organism, and it tests growth, not dependency. Agreement on growth does not show that a pathway is needed. The same report notes that GapMind predicts complete tryptophan biosynthesis, while 0 of 50 P. fluorescens strains in BacDive use tryptophan as a carbon source. It deferred the planned NB04 mapping of fitness genes to GapMind pathway steps, which would show whether the tryptophan fitness genes are biosynthetic, catabolic or regulatory and so separate overflow from active catabolism. [src: fw300_metabolic_consistency]

## Why fitness and capability can diverge

In the bacterial analysis, a genome that encodes a complete pathway does not necessarily depend on it. [src: pathway_capability_dependency] A cross-genus growth-predictive gene may show no within-strain disruption defect, because of redundant pathways or differences between laboratory conditions and growth assays. [src: genotype_to_phenotype_enigma] The essential_genome report interprets variable essentiality as depending on genomic context: paralogs, alternative pathways or compensatory accessory-genome functions. [src: essential_genome] See [[concepts/universal-versus-variable-gene-essentiality-across-bacteria]].

The essential_metabolome report lists limits that apply to reading rich-media essentiality as pathway need:
- Its RB-TnSeq data come from rich media. [src: essential_metabolome]
- Supplementation may make biosynthetic genes appear non-essential. [src: essential_metabolome]
- It cannot separate essentiality for biosynthesis from essentiality for viability. [src: essential_metabolome]

It leaves open whether complete pathways are essential for viability and which pathways are essential only under specific conditions. [src: essential_metabolome]

Model-based prediction has a similar limit. In Acinetobacter baylyi ADP1, flux balance analysis (FBA) is a threshold classifier. It predicts whether a knockout reduces growth to zero, not the size of the reduction. For rich-media RB-TnSeq (0.05 threshold) versus KO in ADP1, 1,933 genes were compared. There were 18 true positives, 293 false positives, 211 false negatives and 1,411 true negatives. [src: adp1_triple_essentiality] Gene presence encodes capability, not kinetic rate, which the genotype_to_phenotype_enigma report treats as a fundamental limit on predicting continuous growth kinetics. [src: genotype_to_phenotype_enigma]

Across 44 FB-linked species, GapMind found 1,256 organism-pathway pairs with nearly-complete pathways (steps_missing_low) where dark genes with strong fitness effects co-occur. [src: functional_dark_matter]

## Open Directions

- Redo the dependency classification with GapMind per-step gene assignments in place of SEED proxies. This tests whether the 15.8% latent fraction and the category contrast survive less noisy mapping.
- Link FB organisms to GapMind clades through a correct taxonomy key. This would allow a clade-level H2a conservation comparison.
- Recompute latent fractions using only condition-matched experiments, for example carbon-source assays for carbon pathways. This would show how much laboratory bias inflates the latent fraction.
- Run the deferred NB04 pathway-step mapping for FW300-N2E3 tryptophan. This would separate biosynthetic, catabolic and regulatory fitness genes.
- Apply one threshold set and one pathway list to both the 7-organism classification and the 48-organism analysis. This would show whether their latent shares can be compared.
- Calibrate the importance threshold against known essentials from essential_metabolome, and test whether "all latent pathways become important" survives a null that applies the median threshold to random condition subsets.
