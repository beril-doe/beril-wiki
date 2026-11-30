---
type: "Concept"
description: "Local co-occurrence clusters of genera in Oak Ridge groundwater communities and whether they reflect a global pH and temperature niche axis; it stops at causal microbial interactions."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
---
# pH-driven niche partitioning and genus co-occurrence in contaminated subsurface communities

This page covers local co-occurrence clusters of genera in Oak Ridge groundwater communities and whether they reflect a global pH and temperature niche axis. One report finds that they do, with pH as the clearest axis. The evidence is correlational and genus-level, and it does not reach causal microbial interactions. [src: genotype_to_phenotype_enigma] A second report gives a separate genus-level pH signal linked to metal-gene density. [src: comprehensive_metal_ecology]

## Literature Context

The one candidate paper is a field study at the Oak Ridge Integrated Field Research Challenge site. It examined groundwater communities across the site during two seasonal sampling events, and it examined sediment from two boreholes, one in the most heavily contaminated area and one in a low-contamination area. The methods were quantitative PCR of rRNA and nitrite reductase genes, community fingerprinting and high-throughput pyrotag sequencing. The authors report that pH is a major driver of subsurface community structure. They also report that denitrifying Rhodanobacter (class Gammaproteobacteria) dominate at low pH. Rhodanobacter relative abundance was positively correlated with lower-pH conditions, and the genus was abundant and active in the most highly contaminated areas. Nitrogen species concentration, oxygen level and sampling season did not appear to strongly influence its distribution. The authors conclude these organisms are acid-tolerant denitrifiers suited to acidic, nitrate-rich conditions [PMID 22179233](https://pubmed.ncbi.nlm.nih.gov/22179233/). The abstract does not give sample counts, so the strength of these correlations cannot be judged here.

The corpus's local co-occurrence result is consistent with this. Cluster B (Rhodanobacter, Ralstonia, Dyella, Serratia and Comamonas) is anti-correlated with Cluster A (Brevundimonas, Caulobacter, Sphingomonas, Variovorax and Sphingobium) across 587 communities, and Rhodanobacter is the genus the paper ties to low pH and contamination [PMID 22179233](https://pubmed.ncbi.nlm.nih.gov/22179233/). The paper's pH result is independent evidence. It does not show that the corpus's anti-correlated clusters reflect a pH axis, and the hub notes that the Oak Ridge field analysis did not control for pH. The paper also does not address the other cluster members, so Ralstonia, Dyella, Serratia, Comamonas and the Cluster A genera are not supported by it.

The corpus extends the paper in one respect. The paper is a single-site study, and the hub's report reads the same pattern across 464K global 16S samples. There, Cluster B environments average pH 5.4, against 6.8 for Cluster A, and are 6.9°C warmer. This global claim, the temperature difference and the genus-level partition are not tested in the candidate paper, so they are novel relative to it. The paper's finding that oxygen and nitrogen species did not strongly shape Rhodanobacter distribution also fits the corpus's pH emphasis. It sits beside the hub's caveat that these variables were not controlled in the corpus's own analysis, so the two are not directly comparable.

The corpus's causal reach stays limited. The paper shows an association of Rhodanobacter with pH and contamination, and it argues acid tolerance and denitrification from abundance and activity data. It does not test interactions between genera. The corpus's clusters likewise remain correlational and genus-level. Whether Cluster B strains differ in pH-dependent growth is a hypothesis the hub leaves untested.

## Local co-occurrence clusters

Spearman correlation across 587 Oak Ridge 100-Well-Survey communities identifies two anti-correlated genus clusters with 47 significant pairs (|rho| > 0.2, p < 0.01). Cluster A is Brevundimonas, Caulobacter, Sphingomonas, Variovorax and Sphingobium, with strongest pair rho = +0.56. Cluster B is Rhodanobacter, Ralstonia, Dyella, Serratia and Comamonas, with rho = +0.40. The clusters are negatively correlated with each other (Brevundimonas–Rhodanobacter rho = -0.34). [src: genotype_to_phenotype_enigma]

This fits earlier work on [[entities/rhodanobacter]]. Green et al. (2012), as cited in one report, showed that Rhodanobacter accounts for up to 45% of 16S sequences in low-pH, high-nitrate wells. [src: enigma_sso_asv_ecology] A separate report cites Carlson et al. (2019): low pH with elevated uranium and metals selectively inhibits non-Rhodanobacter taxa. That report also finds Caulobacter and Sphingomonas depleted at high-uranium sites, which is consistent with this pressure. The same report notes that top genera differ between high- and low-uranium sites, with rare-biosphere taxa and subsurface specialists more prominent at contaminated sites. [src: lab_field_ecology]

## A global pH niche partition

The Oak Ridge pattern is recapitulated across 464K global 16S samples as a pH-driven niche partition (pH 5.4 vs 6.8). Worldwide, the Rhodanobacter-Ralstonia-Dyella cluster occupies environments 1.35 pH units more acidic and 6.9°C warmer than the Brevundimonas-Caulobacter-Sphingomonas cluster. Cluster B environments average pH 5.4, 1.35 units more acidic than Cluster A's 6.8, and are 6.9 degrees C warmer. [src: genotype_to_phenotype_enigma]

| Measure | Cluster A | Cluster B | Difference |
|---|---|---|---|
| Mean pH | 6.78 [src: genotype_to_phenotype_enigma] | 5.43 [src: genotype_to_phenotype_enigma] | -1.35 [src: genotype_to_phenotype_enigma] |
| Mean temperature | 15.7 C [src: genotype_to_phenotype_enigma] | 22.6 C [src: genotype_to_phenotype_enigma] | +6.9 C [src: genotype_to_phenotype_enigma] |
| Exclusive samples (global) | 179,023 [src: genotype_to_phenotype_enigma] | 3,720 [src: genotype_to_phenotype_enigma] | 48x rarer [src: genotype_to_phenotype_enigma] |
| Dominant environments | aquatic 33%, plant 23%, soil 22% [src: genotype_to_phenotype_enigma] | aquatic 39%, soil 23%, plant 18% [src: genotype_to_phenotype_enigma] | |

The report reads this as mirroring the Oak Ridge gradient, where nitric acid leachate lowers pH in plume wells. It concludes the pattern is not site-specific but a global pH-driven partition. It describes Cluster B as acid-tolerant generalists enriched in contamination sites, peatlands and acidic soils. It describes Cluster A as preferring neutral, cooler conditions typical of uncontaminated groundwater. It calls this a fundamental microbial niche axis rather than site-specific adaptation, and argues that pH tolerance is a first-order phenotype for genotype-to-phenotype models. [src: genotype_to_phenotype_enigma]

## A related genus-level pH signal

In an exploratory phylogenetic generalized least squares (PGLS) analysis of 1,195 genera, z-scored metal-gene density (KEGG ortholog per Mb) predicts narrower soil pH niche width (β = −0.760, SE = 0.233, p = 0.001, λ = 0.11). Temperature range is not predicted (β = +0.079, SE = 0.886, p = 0.929). This is a different measure from the cluster pH means above, so the numbers are not directly comparable. The report attributes the pH specificity to pH-dependent metal speciation. It notes the temperature null contrasts with its primary thermal-stability framework. It predicts that metal-gene-rich genera cluster at lower pH, where Cr(VI)/Cu²⁺ speciation is most reactive. It also suggests pH and mafic-geology signals may reflect a shared soil-chemistry axis. [src: comprehensive_metal_ecology] See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]] for the wider context.

## Caveats

- Co-occurrence is correlation, not causation. Spearman co-occurrence suggests shared or exclusive niches but does not prove direct interaction. [src: genotype_to_phenotype_enigma] Another report likewise says its trait correlations show ecological co-occurrence rather than causal links. [src: functional_dark_matter]
- The biogeography is genus-level at 16S resolution. [src: genotype_to_phenotype_enigma] Genus-aggregated niche breadth can reflect species in different habitats rather than a true generalist. [src: microbeatlas_metal_ecology]
- Genus-level global co-occurrence matrices are near-saturated. The positive-partner signal is relative enrichment within a highly connected network, not exclusive association. [src: comprehensive_metal_ecology]
- The Oak Ridge field analysis did not control for pH, dissolved oxygen or carbon sources. [src: lab_field_ecology]
- There is no geochemistry linkage yet. Per-well uranium, nitrate and metal concentrations exist in CORAL bricks 10/80, but sample-to-location name resolution is incomplete. [src: genotype_to_phenotype_enigma]
- The report hypothesizes, without testing, that Cluster B strains have different pH-dependent growth profiles and that distinguishing genomic features predict pH tolerance. [src: genotype_to_phenotype_enigma]

## Proposed next analyses in the report

The report proposes compositionally aware SparCC analysis on the full 100WS ASV matrix (amplicon sequence variant) to strengthen the co-occurrence findings. It also proposes linking strain-isolation-well coordinates in coral_strain_locations.tsv to per-well geochemistry. This would test whether acid-tolerant Cluster B strains come from higher-contamination wells locally. [src: genotype_to_phenotype_enigma]

## Open Directions

- Run compositionally aware SparCC on the full 100WS ASV matrix to test whether the two clusters survive.
- Resolve sample-to-location names and link strain-isolation wells to per-well geochemistry, closing the local-versus-global gap.
- Measure pH-dependent growth of Cluster A and B strains, and test whether genomic features predict pH tolerance.
- Test whether metal-gene-rich genera cluster at lower pH, using the speciation prediction.
