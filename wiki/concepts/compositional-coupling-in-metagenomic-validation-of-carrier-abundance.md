---
type: "Concept"
description: "Independent metagenome-based validation of lab-derived predictions using genus-level taxon bridges, and how abundant ubiquitous genera inflate correlations; stops at the NMDC-based tests in this report."
sources: ["summaries/enigma_carbon_census_1__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md"]
---
# Compositional coupling in metagenomic validation of carrier abundance

Metagenome-based validation of lab-derived predictions maps community taxa to carrier genera through a genus-level bridge. The functional_dark_matter report found that all pre-registered NMDC predictions came out in the expected direction. It also states that abundant, ubiquitous genera inflate the wider correlation sets through compositional coupling. [src: functional_dark_matter] Pre-registered directional tests are the stronger evidence. The mass of exploratory significance is weak evidence. This page stops at the NMDC-based tests in these reports.

## Literature Context

The candidate papers say little about the central issue here, which is compositional coupling between genus-level carrier abundance and community trait or abiotic correlations. One paper is indirectly relevant. Readsynth is a simulation tool for reduced metagenomic sequencing, a middle ground between amplicon and whole-metagenome sequencing. It was built to examine composition biases in that approach [PMID 38750423](https://pubmed.ncbi.nlm.nih.gov/38750423/). The authors report that restriction enzyme choice and size selection in library preparation are non-trivial decisions that bias downstream profiling and quantification [PMID 38750423](https://pubmed.ncbi.nlm.nih.gov/38750423/). Their fixed length taxonomic ratios improved quantification accuracy of simulated human gut communities compared with mean or median coverage [PMID 38750423](https://pubmed.ncbi.nlm.nih.gov/38750423/). The study is a simulation and covers only reduced-representation libraries, so it does not describe the NMDC samples used in the functional_dark_matter report.

The general lesson is that relative-abundance estimates from metagenomes carry method-dependent biases. This is consistent with the report's caution that genus abundance scores are not clean measurements of independent gene-phenotype links. It is only loosely related, though. Readsynth concerns bias introduced by library preparation and read assignment. The report's concern is different: abundant, ubiquitous genera such as Pseudomonas, Klebsiella and Bacteroides contribute to both the carrier abundance score and the community trait score. Readsynth neither tests nor contradicts that mechanism.

The tobacco bacterial wilt metagenome study is not relevant to the hub's claims. It compares rhizosphere communities of symptomatic and asymptomatic plants and does not examine genus bridges, trait-score correlations or compositional coupling. It does report enrichment of Pseudomonas among opportunistic taxa in symptomatic rhizospheres [PMID 42063498](https://pubmed.ncbi.nlm.nih.gov/42063498/). That finding is a different setting and says nothing about the NMDC correlations, so I draw no inference from it.

The corpus findings therefore sit largely outside what these candidates cover. The pre-registered directional confirmations are not tested against any candidate paper: 4 of 4 abiotic predictions and 7 of 7 trait predictions. The same holds for the ~20× inflation estimate for exploratory tests (441/449 significant vs. 22.5 expected), the partial null approximations, and the PHB-high versus PHB-low genus comparison (Mann-Whitney p = 8.41 x 10^-22). The retrieved literature does not support or challenge these figures. The report's own caveat stands: the correlations show ecological co-occurrence, not causal gene-phenotype validation. A permutation null on the raw NMDC per-sample matrices, as listed in the open directions, remains the way to settle how much signal survives coupling. See [[concepts/metagenome-based-cross-validation-of-genomic-trait-predictions]] for related framing.

## The genus bridge

The functional_dark_matter report used a two-tier taxonomy bridge (gtdb_metadata ncbi_taxid plus a taxonomy_dim fallback). It mapped 5 of 6 dark-gene carrier genera to 47 NMDC taxon columns across 6,365 metagenomic samples. Genus resolution may miss species-specific dark-gene signals. [src: functional_dark_matter] See [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits]].

In nmdc_community_metabolic_ecology, a different bridge to GTDB pangenome species had mean coverage of 94.6%. All 220 samples passed the 30% quality control (QC) threshold. 92% of samples mapped ≥85% of community abundance to GTDB pangenome species. [src: nmdc_community_metabolic_ecology]

In phb_granule_ecology, 693 genera were matched between pangenomes and NMDC metagenomes. PHB-high genera (≥50% phaC prevalence) had higher NMDC abundance than PHB-low genera (Mann-Whitney p = 8.41 x 10^-22). [src: phb_granule_ecology]

## Abiotic validation

The four testable pre-registered abiotic predictions were all confirmed. The report calls these independent confirmations, because the NMDC samples are separate from the pangenome-based carrier analysis. [src: functional_dark_matter]

| Carrier class | Variable | rho | n | FDR |
|---|---|---|---|---|
| nitrogen source | total nitrogen content | +0.109 | 1,231 | 2.3e-4 [src: functional_dark_matter] |
| nitrogen source | ammonium nitrogen | +0.231 | 1,230 | 8.0e-16 [src: functional_dark_matter] |
| pH | pH | +0.157 | 4,366 | 7.4e-25 [src: functional_dark_matter] |
| anaerobic | dissolved oxygen | -0.298 | 272 | 1.5e-6 [src: functional_dark_matter] |

Beyond these, 76 of 105 correlation tests reached false discovery rate (FDR) < 0.05 (72.4%). The report likely attributes this high rate to confounding. The carrier genera Pseudomonas, Klebsiella and Bacteroides are abundant and ubiquitous, so they correlate with many abiotic variables whatever the condition class. It also notes that common genera dominate both datasets. The report treats the 4/4 pre-registered rate as the more meaningful metric, because it tests specific directional hypotheses. [src: functional_dark_matter]

## Trait-condition validation

The same bridge was used to correlate carrier-genera abundance with 76 functional_group trait columns across 6,365 samples. All 7 pre-registered predictions linking carrier genera to matching community functional traits were confirmed at FDR < 10⁻²¹. [src: functional_dark_matter] Examples:

- Nitrogen-source carriers correlated with nitrogen_fixation (ρ=0.60) [src: functional_dark_matter] and nitrate_denitrification (ρ=0.52). [src: functional_dark_matter]
- Carbon-source carriers correlated with aerobic_chemoheterotrophy (ρ=0.73) [src: functional_dark_matter] and fermentation (ρ=0.59). [src: functional_dark_matter]
- Anaerobic carriers correlated with fermentation (ρ=0.59) [src: functional_dark_matter] and iron_respiration (ρ=0.45). [src: functional_dark_matter]

A further 441/449 exploratory tests reached FDR < 0.05. [src: functional_dark_matter]

The report says these correlations likely reflect compositional coupling. Genera abundant in a sample contribute to both the carrier abundance score and the community trait score. The correlations show ecological co-occurrence, not causal gene-phenotype links. The report still says the directional agreement across independent datasets supports the inference that lab fitness phenotypes reflect real ecological function. It describes the NMDC correlations as community-level corroboration. [src: functional_dark_matter]

### Partial null approximations

NB10 offers partial null checks. A sign test on 7/7 trait directions gives p = 0.0078, and a sign test on 4/4 abiotic directions gives p = 0.0625, which the report takes as confirming non-random directionality. Fisher's combined probability across the 11 pre-registered tests gives p ≈ 0. The exploratory tests show an inflation factor of about 20× (441/449 significant against 22.5 expected), which quantifies the coupling. A full permutation test shuffling sample labels remains future work. It needs Spark access to raw per-sample matrices. [src: functional_dark_matter]

## Related inflation problems

The enigma_carbon_census_1 report shows the same problem in a different test. All 83 genera in a soil-versus-freshwater comparison reached q<0.05, many at q~1e-70. The report calls these p/q-values exploratory and uncalibrated. Rank tests treated each metagenome as independent, though abundances are compositional and zero-inflated and the samples are not independent. Its denominator was the 3825 taxonomy-bearing covstats files, not the ~6700 sample_file_lookup rows. The larger count would deflate relative abundances by ~1.75×. It detected 83/86 implicated genera in 1719 metagenomes. [src: enigma_carbon_census_1]

Other reports describe the same problem in other forms:

- gene_function_ecological_agora: UniRef-cluster non-independence within Pfam families inflates the effective N in Mann-Whitney tests across UniRefs. [src: gene_function_ecological_agora]
- ibd_phage_targeting: clustering samples on taxon abundance and then testing the same taxa within clusters inflates effects for the cluster-defining taxa. [src: ibd_phage_targeting]
- ibd_phage_targeting: divergent taxon-name formats across cohorts produced log₂FC ≈ 28 artifacts in a naive pivot. [src: ibd_phage_targeting]
- lab_field_ecology: the lab-tolerance trend at contaminated sites has limited power because there are few genera. [src: lab_field_ecology] Desulfovibrio is rare in the amplicon data (max 0.09% relative abundance), so its correlation analysis is unreliable. [src: lab_field_ecology] Its H2 is partially supported, with 5 of 11 tested Fitness Browser (FB) genera associated with uranium after FDR correction (q<0.05). [src: lab_field_ecology]

## Not yet used

The report did not use NMDC proteomics (346K observations) or metabolomics (3.1M observations). It proposes that correlating dark gene carrier abundance with metabolite or protein profiles could give more direct functional evidence than abiotic correlations alone. The data/nmdc_validation.tsv file holds the 105 abiotic correlations. [src: functional_dark_matter]

## Open Directions

- Run the full label-shuffling permutation test on per-sample matrices. It would give a calibrated null for the 441/449 and 76/105 exploratory rates.
- Re-test each carrier genus after removing it from the community trait score. This would separate compositional coupling from real association.
- Correlate carrier abundance with NMDC metabolite or protein profiles to get more direct functional evidence.
- Repeat the abiotic correlations with a control set of equally abundant, ubiquitous non-carrier genera. The inflation would then be measured directly.
- Rerun the soil-versus-freshwater contrast with sample-aware or compositional methods. The q-values would then be calibrated.
