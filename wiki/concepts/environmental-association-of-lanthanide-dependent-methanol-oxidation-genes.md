---
type: "Concept"
description: "How xoxF carriage varies across environment classes (soil, marine, host, REE-impacted), with caveats on environmental classification and coverage."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Environmental association of lanthanide-dependent methanol oxidation genes

xoxF carriage in the KBase Data Lakehouse pangenome is enriched in soil and sediment genomes and depleted in host-associated genomes. Evidence comes from one report, [[summaries/lanthanide_methylotrophy_atlas__REPORT]]. Its rare-earth-element (REE) signal is descriptive only, because n=37 is too small to clear the FDR threshold. Environment classification and coordinate coverage limit particular results, as the caveats below describe. [src: lanthanide_methylotrophy_atlas]

## Literature Context

The one candidate paper is an experimental study of lanthanide-dependent methylotrophy in a sediment-derived community. It used a synthetic coculture of a methanotroph and two nonmethanotrophic methylotrophs, all isolated from Lake Washington sediment, with lanthanum added as the rare earth element [PMID 28028242](https://pubmed.ncbi.nlm.nih.gov/28028242/). Its gene-expression profiles and mutant analyses suggest that methanol is the dominant carbon and energy source the methanotroph provides to the nonmethanotrophs. When the nonmethanotroph was present, expression of the dominant methanol dehydrogenase (MDH) in the methanotroph shifted from the lanthanide-dependent XoxF type to the calcium-dependent MxaF type. Methanol was released into the medium only when the methanotroph expressed MxaF-type MDH [PMID 28028242](https://pubmed.ncbi.nlm.nih.gov/28028242/). The authors present this as a cross-feeding mechanism that pure-culture studies cannot reveal. The evidence comes from one defined model community, and only the abstract was available for this review. It does not address how widespread xoxF is across environments.

The corpus reports a genome-scale environmental pattern. xoxF carriage is enriched in soil_sediment (OR = 1.92, p_BH = 6.1 × 10⁻³⁹) and, more weakly, in marine genomes (OR = 1.31). It is strongly depleted in host_associated genomes (OR = 0.058). Volcanic_geothermal and mining are null results. The REE-impacted class has an elevated descriptive rate (10.8 % vs 3.7 % baseline) but only n=37 genomes and p_BH = 0.082, so that result is not significant.

The sediment enrichment is consistent with the literature paper. That paper shows XoxF-type MDH is actively used by a methanotroph from lake sediment, so sediment is a plausible habitat for lanthanide-dependent methanol oxidation [PMID 28028242](https://pubmed.ncbi.nlm.nih.gov/28028242/). The match is indirect, because the paper is a single-system laboratory experiment and does not measure carriage across environment classes. The paper's other finding is that the methanotroph switches between XoxF and MxaF depending on its partner. This suggests the hypothesis that xoxF presence in a genome does not show whether the lanthanide-dependent enzyme is the one expressed in situ. The corpus measures gene carriage only, so it cannot test this. The host depletion, the soil and marine contrasts, and the null REE-mining and volcanic results are not addressed by the candidate paper. They stand as novel, genome-wide observations that this paper neither supports nor contradicts.

The corpus's own caveats still apply: the small REE-impacted sample from a single bioproject, text-mined environment classes, and within-phylum stratification instead of a phylogeny-aware model.

## Enrichment by environment class

Soil/sediment dominates the signal, not the volcanic or REE-mining environments that first drew attention to XoxF. The report considers its hypothesis H2 partially supported, with soil/sediment the strongest broad-class enrichment. It calls this consistent with soil methanol oxidation and soil lanthanide mineral reservoirs. Soil typically holds 100–300 mg/kg total REE and is the natural habitat of the methylotroph families that carry the cassette. [src: lanthanide_methylotrophy_atlas] See [[entities/rare-earth-elements]].

The atlas ran per-class Fisher's exact tests of any_xoxF against a generic_environmental reference, with BH-FDR (Benjamini-Hochberg false discovery rate) correction. [src: lanthanide_methylotrophy_atlas]

| Class | Genomes | xoxF rate | OR | p_BH |
|---|---|---|---|---|
| generic_environmental (reference) | 21,538 | 3.69 % | 1.00 | — [src: lanthanide_methylotrophy_atlas] |
| soil_sediment | 13,779 | 6.84 % | 1.92 | 6.1 × 10⁻³⁹ [src: lanthanide_methylotrophy_atlas] |
| marine | 15,554 | 4.76 % | 1.31 | 7.8 × 10⁻⁷ [src: lanthanide_methylotrophy_atlas] |
| volcanic_geothermal | 3,450 | 3.19 % | 0.86 | 0.20 [src: lanthanide_methylotrophy_atlas] |
| mining | 1,636 | 4.10 % | 1.12 | 0.38 [src: lanthanide_methylotrophy_atlas] |
| ree_impacted | 37 | 10.81 % | 3.51 | 0.082 [src: lanthanide_methylotrophy_atlas] |
| methylotrophic | 5 | 20.0 % | 8.70 | 0.20 [src: lanthanide_methylotrophy_atlas] |
| host_associated | 107,600 | 0.22 % | 0.058 | 0.0 [src: lanthanide_methylotrophy_atlas] |

Volcanic/geothermal and mining are null results. Host-associated genomes are strongly depleted. The report reads this as consistent with no methylotrophy in the gut/host niche. [src: lanthanide_methylotrophy_atlas]

Within Acidobacteriota, the highest per-genome xoxF carrier, soil-sediment enrichment survives (within-phylum OR=2.16, p_BH=2.2 × 10⁻⁵). This suggests part of the soil signal is not pure phylogenetic confounding. [src: lanthanide_methylotrophy_atlas] See [[entities/acidobacteria]].

## REE-impacted samples

REE-impacted samples show a 3.5-fold descriptive elevation (10.8 % vs 3.7 % baseline). The sample is too small to clear the FDR threshold (p_BH = 0.082). The anchor is n=37, comes from a single bioproject, and is descriptive only. The report proposes recruiting REE-mining tailings, leachate and bioreactor metagenomes from existing sequence archives to make this signal inferential. [src: lanthanide_methylotrophy_atlas] Related: [[concepts/community-function-of-rare-earth-acid-mine-drainage-mags]].

## Comparison with other gene families

Other reports show similar environment-specific patterns for different genes. Marine MAGs (metagenome assembled genomes) are significantly depleted for metal resistance (n=13,995, prevalence 1.2 %, OR=0.20, q=9.2e-80). [src: metal_resistance_global_biogeography] Diazotrophs are depleted in soil-classified genomes relative to aquatic and host-associated ones. The report attributes this to most nitrogen fixers in the database being aquatic/marine or host-associated. [src: pgp_pangenome_ecology] Host-associated species also carry more AMR (antimicrobial resistance) genes per genome than terrestrial or aquatic species. [src: amr_strain_variation] PHB-enriched families skew toward freshwater/wastewater, and depleted families toward marine/host-associated. [src: phb_granule_ecology]

## Caveats on classification and coverage

- The ncbi_env classes come from text mining with hierarchical regex priorities, and host_associated is broad (gut, skin, oral, infections). [src: lanthanide_methylotrophy_atlas] Misclassifications are possible, but the report says the soil/sediment enrichment and host depletion survive. [src: lanthanide_methylotrophy_atlas] See [[entities/ncbi-env-environmental-metadata]].
- AlphaEarth coverage of xoxF genomes is 39.5 % (1,457 / 3,690), against a 28 % pangenome baseline. [src: lanthanide_methylotrophy_atlas] This leaves 60.5 % of xoxF carriers without environmental coordinates. [src: lanthanide_methylotrophy_atlas] Embedding-based niche analysis was scoped out, though a coverage-restricted supplement is feasible. [src: lanthanide_methylotrophy_atlas] Another report gives AlphaEarth coverage of 28.4 % of genomes, biased toward environmental isolates with lat/lon data. [src: snipe_defense_system] See [[entities/alphaearth-environmental-embeddings]].
- H2 relies on within-phylum stratified analyses, not a fully phylogeny-aware mixed model. [src: lanthanide_methylotrophy_atlas]
- Majority-vote species classification elsewhere collapses within-species variation, so a "clinical" species may include environmental strains. Sensitivity analysis at 60–90 % thresholds mitigates this. [src: amr_environmental_resistome]
- Dense sampling of soil, marine and plant environments can inflate apparent niche breadth. [src: microbeatlas_metal_ecology] NMDC studies are biased toward terrestrial/soil environments. [src: phb_granule_ecology]

## Tensions

- Environmental species (n=37, median partial correlation 0.051) did not show stronger environment–gene content correlations than human-associated species (n=93, median 0.084; one-sided Mann-Whitney U=1536, p=0.83). [src: ecotype_env_reanalysis] This is a different question from xoxF carriage, but it cautions against assuming environmental genomes always show stronger environment association.

## Open Directions

- Recruit REE-mining tailings, leachate and bioreactor metagenomes from sequence archives to test whether REE supply selects for the cassette. This would turn the n=37 descriptive signal into an inferential one.
- Fit a phylogeny-aware mixed model of xoxF against environment class, to replace the within-phylum stratification.
- Run a coverage-restricted AlphaEarth embedding analysis on the 1,457 xoxF genomes with coordinates, and compare it with the class-based result.
- Re-test the soil, marine and host classes with a stricter ncbi_env classification, for example splitting host_associated into gut, skin and oral.
