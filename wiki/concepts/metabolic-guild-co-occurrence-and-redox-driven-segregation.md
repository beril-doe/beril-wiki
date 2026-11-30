---
type: "Concept"
description: "Covers correlations among metabolic guilds across wells and their interpretation as syntrophy, predation or redox exclusion; stops at causal demonstration."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md"]
---
# Metabolic guild co-occurrence and redox-driven segregation

Correlations among metabolic guilds across wells are read in three ways: as syntrophy, as predator–prey tracking, and as redox exclusion. The guild-level correlations come from one well-grid study, enigma_sso_asv_ecology, which used 9 wells. [src: enigma_sso_asv_ecology] Every interpretation rests on Spearman co-occurrence, which suggests shared or exclusive niches but does not prove direct interaction. [src: genotype_to_phenotype_enigma] This page therefore stops short of causal demonstration.

## Guild assignment and the SSO wells

The SSO analysis assigned 65 annotated genera to 11 metabolic guilds. It found distinct functional assemblages at each well. Guild co-occurrence was then computed across the 9 wells (see [[entities/subsurface-observatory-well-grid]]). [src: enigma_sso_asv_ecology]

## Positive couplings

- **Nitrifier × iron oxidizer, ρ = +0.95.** Both guilds are concentrated at U3, the inferred plume entry. [src: enigma_sso_asv_ecology] The report calls them chemolithotrophs exploiting plume-borne NH₄⁺ and Fe²⁺. [src: enigma_sso_asv_ecology] Separately, the discoveries digest reports that Candidatus Nitrosotalea and [[entities/sideroxydans|Sideroxydans]] co-occur almost perfectly across the 9 SSO wells (ρ=+0.95), concentrated at U3. [src: discoveries] It describes both as chemolithotrophs exploiting reduced compounds in the plume. [src: discoveries] It suggests a shared niche at the oxic plume fringe. [src: discoveries]
- **Syntroph × fermenter, ρ = +0.55.** The report calls this classic anaerobic food web coupling. [src: enigma_sso_asv_ecology] It says the coupling is consistent with established syntrophic theory. [src: enigma_sso_asv_ecology] Syntrophic fatty acid degradation needs the fermentation products H₂, acetate and formate kept at low concentrations, which creates obligate partnerships. [src: enigma_sso_asv_ecology] Fermenters produce organic acids and H₂, and syntrophs consume them in partnership with sulfate reducers or methanogens. [src: enigma_sso_asv_ecology]
- **Fermenter × Bdellovibrio predator, ρ = +0.85.** The report reads this as predators tracking prey biomass, which is highest where fermentation supports dense populations. [src: enigma_sso_asv_ecology]

## Redox exclusion

Negative couplings are read as spatial segregation along the redox gradient.

- **Denitrifier × syntroph, ρ = −0.67.** The report calls this mutual exclusion across the redox gradient. [src: enigma_sso_asv_ecology] It maps onto canonical redox zonation of contaminated aquifers, where electron acceptor availability segregates guilds. [src: enigma_sso_asv_ecology] Denitrifiers thrive where nitrate is available under oxidizing conditions, whereas syntrophs need strictly anaerobic conditions. [src: enigma_sso_asv_ecology]
- **Sulfate reducer × aerobic heterotroph, ρ = −0.75.** The report calls this textbook redox separation, with the guilds at opposite ends of the electron acceptor hierarchy. [src: enigma_sso_asv_ecology]

The report proposes that the +0.95 and −0.67 pairs together form a functional network that overlays the spatial redox gradient. [src: enigma_sso_asv_ecology] This is an interpretation of the correlations, not a measured mechanism. [src: enigma_sso_asv_ecology, genotype_to_phenotype_enigma]

## Guilds beyond the SSO wells

Other reports find guild structure in different settings.

- A global pH-driven niche partition connects local Oak Ridge co-occurrence to 464K global 16S samples. The same report finds 8 metabolic guilds across 123 strains. [src: genotype_to_phenotype_enigma] See [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities]].
- In plant-associated genomes, nifH-bearing nitrogen fixers form a separate guild with different co-occurrence partners and environmental distribution. [src: pgp_pangenome_ecology] Diazotrophs are described as ecologically separate from pqqC/acdS-bearing rhizobacteria. [src: pgp_pangenome_ecology] See [[concepts/co-occurrence-of-plant-growth-promoting-genes-and-trait-guilds]].
- In soil, the report considers preferential co-occurrence among metal-processing genera consistent with a metal-tolerance guild. [src: comprehensive_metal_ecology] **Limit:** the guild is not strictly assortative among specialists. The within-top-50 correlation (ρ = 0.284, p = 0.045) is weaker than the across-all-100 correlation (ρ = 0.604). [src: comprehensive_metal_ecology] See [[concepts/co-occurrence-network-structure-and-metal-tolerance-guilds]].
- NMDC trait correlations demonstrate ecological co-occurrence rather than causal gene-phenotype links. [src: functional_dark_matter]

## Alternatives to metabolic partnership

Co-occurrence need not mean metabolic partnership. In Crohn's disease (CD) gut communities, the ibd_phage_targeting report reads oral Actinomyces module membership as shared inflammation-driven ectopic colonization, not metabolic coupling. It also proposes that CD Escherichia coli face metabolic competition from co-abundant Klebsiella or other Enterobacteriaceae. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

## Tensions

- Positive co-occurrence is read as metabolic coupling in the SSO wells. [src: enigma_sso_asv_ecology] In the CD gut, the same kind of pattern is read as shared colonization rather than metabolic partnership. [src: ibd_phage_targeting]

## Open Directions

- Test the syntroph–fermenter pairing with metagenomic or metatranscriptomic evidence of H₂, formate and acetate exchange genes. This would move the +0.55 coupling beyond correlation.
- Measure nitrate, oxygen and sulfate directly along the plume at each well. This would test whether the −0.67 and −0.75 exclusions track electron acceptor availability.
- Sample more than 9 wells, or repeat over time, to give the guild correlations more statistical power. Compare them with a null model that accounts for plume-entry position.
- Check whether the Bdellovibrio–fermenter coupling holds after correcting for total biomass or compositional effects.
