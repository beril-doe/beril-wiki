---
type: "Concept"
description: "Whether bacterial species carrying more prophage-related genes also carry more anti-phage defense systems, after controlling for genome size and phylum; stops at phylogenetically uncorrected tests."
sources: ["summaries/costly_dispensable_genes__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Defense-system burden scaling with prophage load (anti-phage arms race)

Across bacterial species, those with more prophage clusters also carry more anti-phage defense systems. The association survives control for genome size and phylum, but it has not been tested with phylogenetically corrected models. The evidence comes mainly from one report on 7,323 species, so the pattern is consistent with an arms race and is not a formal test of one. [src: phage_defense_arsenal]

## Literature Context

The candidate papers describe the bacteria–phage arms race mainly through mechanisms and models. They do not report cross-species comparative scaling. A review of bacterial anti-phage strategies lists defenses such as blocking adsorption, superinfection exclusion, restriction-modification (R-M), CRISPR-Cas and abortive infection (Abi). It pairs them with phage counter-strategies such as anti-CRISPR (Acr) proteins and modification of phage genes to evade R-M recognition, and it says this reciprocal pressure drives coevolution [PMID 36901793](https://pubmed.ncbi.nlm.nih.gov/36901793/). This is a qualitative background to the hub's premise that phage pressure should favor larger defense repertoires. It is an abstract-level review, not a test of that premise.

Two other candidates widen what counts as defense. A study of Mycobacterium smegmatis infected with phage SWU1 found that loss of non-homologous end joining (NHEJ) increased plaque counts and reduced bacterial survival. The proposed mechanism is that error-prone NHEJ repair at phage cos sites blocks replication [PMID 41603729](https://pubmed.ncbi.nlm.nih.gov/41603729/). This is a single-species experimental result. It suggests that some antiphage function comes from core DNA repair machinery, which a catalog of dedicated defense systems would not necessarily capture. A stochastic model of CRISPR-Cas carried on conjugative plasmids found robust protection against virulent phage except in limited parameter sets. In those sets, high segregation loss generates defenceless cells where phage can evolve and escape [PMID 38262608](https://pubmed.ncbi.nlm.nih.gov/38262608/). This is a modeling result, not an empirical survey. It shows that mobile elements can take part in the arms race.

The corpus finding is that, across 7,323 species, defense-system count rises with prophage clusters. The marginal Spearman ρ is 0.609 and the partial ρ is 0.301 after controlling genome size and phylum. The association is positive in all 9 major phyla. This is consistent with the arms-race framing in the review [PMID 36901793](https://pubmed.ncbi.nlm.nih.gov/36901793/). It extends that framing to a large comparative scale, which the candidate papers do not address. The hub itself cautions that the data are correlational, that phylum is the only phylogenetic control, and that the result does not formally test an arms race.

The mechanistic papers also bear on the scope of the corpus count. The Mycobacterium result [PMID 41603729](https://pubmed.ncbi.nlm.nih.gov/41603729/) shows an antiphage contribution from a repair pathway, and the hub reports the weakest effect in Actinomycetota (partial ρ = 0.18). The abstract does not link the two, so any connection stays a hypothesis. The plasmid model [PMID 38262608](https://pubmed.ncbi.nlm.nih.gov/38262608/) shows that defenses can sit on mobile elements. The candidates do not say how the corpus assigned defense systems, so they cannot show that its counts are incomplete. None of the candidates contradicts the corpus. The phylogenetically explicit test it proposes remains novel relative to this evidence.

## Main association

The marginal Spearman correlation between per-species defense-system count and n_prophage_clusters is ρ = 0.609 (p ≈ 0, n = 7,323). After residualizing on log₁₀(median genome size) and phylum, partial ρ remains 0.301 (p = 1.6 × 10⁻¹⁵³). The report compares this residual effect size to the phylogenetic-signal strength typical of labile microbial traits. The report uses n_prophage_clusters, an unbounded continuous count, as the primary predictor because the module classifier over-counts. [src: phage_defense_arsenal]

A negative-binomial GLM (generalized linear model) of defense count on prophage clusters, log₁₀ genome size and phylum gives independent contributions from both predictors. Prophage clusters have β = 2.0 × 10⁻⁴ (p < 0.001). Genome size has β = 0.755 (p < 0.001), so each 10-fold increase is associated with e^0.755 ≈ 2.1× more defense systems. [src: phage_defense_arsenal]

Genome size is also the dominant predictor of prophage burden (rho=0.717) in a separate report. That report notes that residual confounding cannot be excluded, because larger genomes have more genes of all types. [src: prophage_ecology] This **limits** how far the partial correlation can be read as specific to prophages.

## Consistency across phyla

All 9 major phyla show positive, significant partial ρ, Bonferroni-safe at 9 tests. The values range from 0.18 in Actinomycetota to 0.53 in Campylobacterota, controlling for log₁₀ genome size within each phylum. The report reads this as an effect that is not lineage-restricted. It also says this extends arms-race predictions to the 293K-genome scale of the KBase Data Lakehouse. [src: phage_defense_arsenal]

| Phylum | n species | partial ρ | p |
|---|---|---|---|
| Campylobacterota | 102 | 0.530 | 9.8×10⁻⁹ [src: phage_defense_arsenal] |
| Bacillota | 735 | 0.481 | 8.4×10⁻⁴⁴ [src: phage_defense_arsenal] |
| Bacillota_A | 1,134 | 0.419 | 2.0×10⁻⁴⁹ [src: phage_defense_arsenal] |
| Verrucomicrobiota | 129 | 0.369 | 1.6×10⁻⁵ [src: phage_defense_arsenal] |
| Patescibacteria | 191 | 0.343 | 1.2×10⁻⁶ [src: phage_defense_arsenal] |
| Pseudomonadota | 2,172 | 0.342 | 9.6×10⁻⁶¹ [src: phage_defense_arsenal] |
| Cyanobacteriota | 124 | 0.309 | 4.9×10⁻⁴ [src: phage_defense_arsenal] |
| Bacteroidota | 925 | 0.261 | 6.3×10⁻¹⁶ [src: phage_defense_arsenal] |
| Actinomycetota | 803 | 0.185 | 1.3×10⁻⁷ [src: phage_defense_arsenal] |

Effect strength varies, and the Actinomycetota effect is about 3× weaker than the Campylobacterota effect. In Actinomycetota, CRISPR-Cas is very rare in the Mycobacterium and Streptomyces gene-content data. For DISARM, the arms-race results rely on species-level presence/absence, so they survive the report's detection caveat. [src: phage_defense_arsenal]

## Related lines of evidence

Two other reports fit the same picture without testing it directly. One interprets costly, dispensable genes as horizontal-gene-transfer debris, including prophage remnants and defense systems. [src: costly_dispensable_genes] The other finds that defense COG (clusters of orthologous groups) category V differentiates gene-content ecotypes in 11/12 species. It relates this to defense islands co-localized with mobile genetic elements. [src: ecotype_functional_differentiation] A prophage report suggests that depletion of anti-defense modules in freshwater and animal-associated bacteria points to intense arms races in human-associated niches. [src: prophage_ecology] Related pages: [[concepts/prophage-anti-defense-genes-and-host-phage-arms-races]] and [[concepts/defense-system-co-occurrence-syndromes-and-defense-islands]].

## Caveats

- Requiring ≥5 genomes per species leaves 7,323 species, 26 % of 27,690 pangenome species. This biases the set toward well-sampled, culturable, high-priority organisms. [src: phage_defense_arsenal]
- Extrapolation to the full 293K-genome tree, which includes many MAGs (metagenome assembled genomes), is plausible but untested. [src: phage_defense_arsenal]
- No phylogenetically corrected regression was run. Partial correlation and the GLM control for phylum only categorically. [src: phage_defense_arsenal]
- Categorical phylum control is coarse. It leaves open whether the arms race is independent of shared ancestry or partly a within-genus pattern amplified to look cross-phylum. [src: phage_defense_arsenal]
- The GLM fixes dispersion at NegativeBinomial(alpha=1.0) and does not estimate it. [src: phage_defense_arsenal] The report expects a small effect on the two focal coefficients, both significant at p<0.001 with wide margins, but says standard errors may be slightly under- or over-stated. [src: phage_defense_arsenal] Direction and per-phylum consistency, the load-bearing pieces of the claim, are not affected. [src: phage_defense_arsenal]
- The report proposes a phylogenetic mixed-effects model with the GTDB tree as covariance structure as a stronger arms-race test. [src: phage_defense_arsenal] It suggests refitting the negative-binomial GLM that way, for example with phyr::pglmm. [src: phage_defense_arsenal]

## Open Directions

- Refit the GLM with the GTDB tree as the phylogenetic covariance structure (for example phyr::pglmm). This would test whether the association is independent of shared ancestry.
- Repeat the partial correlation within genera. This would show whether the cross-phylum pattern is amplified from within-genus structure.
- Test which covariates predict the heterogeneity in effect size between phyla, such as Actinomycetota versus Campylobacterota.
- Refit the GLM with estimated NB-2 dispersion, to check the standard errors.
- Include MAG-rich species below the 5-genome cutoff, to test whether the pattern holds beyond well-sampled species.
