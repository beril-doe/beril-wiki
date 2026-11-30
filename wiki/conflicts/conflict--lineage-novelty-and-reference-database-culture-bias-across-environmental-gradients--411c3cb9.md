<!-- tension-hash: 411c3cb94809e0b7 -->
# Sampling Effort or Culture Bias: Why Do Alkaline Soils Look Under-Represented in Reference Databases?

Two projects point to a pattern linking soil pH to gaps in reference genomes, and they disagree about the cause. The soil frontier report measures a pH discovery bias of +0.8 units and suggests alkaline soils may have fewer database genomes because they were sequenced less. [src: soil_frontier_genomics] The NEON report favors a database culture-bias explanation for its pH trend over true novelty, without ruling novelty out. [src: neon_mag_functional_discovery] The two explanations compete. [src: neon_mag_functional_discovery, soil_frontier_genomics] Which one holds decides whether the remedy is more sampling, better culturing or better assembly. The concept page is [[concepts/lineage-novelty-and-reference-database-culture-bias-across-environmental-gradients]].

## Evidence Sides

**Sampling-effort explanation (soil frontier report)**

- The report finds a pH discovery bias of +0.8 units. This is the measured gap. [src: soil_frontier_genomics]
- The sampling-effort reading of that gap is a hypothesis, not a measured result. The report warns that alkaline soils may have fewer database genomes because they were sequenced less, not because the microbes are harder to assemble or less studied. [src: soil_frontier_genomics]
- The report itself flags the cause of the +0.8 units gap as needing a reverse-causality check. [src: soil_frontier_genomics]

**Culture-bias explanation (NEON report)**

- In NEON soil metagenome assembled genomes (MAGs), the fraction with no genus call rises with soil pH. [src: neon_mag_functional_discovery]
- That direction is opposite the literature prior. [src: neon_mag_functional_discovery]
- The report favors database culture bias over true novelty and does not rule out the latter. [src: neon_mag_functional_discovery]
- The two explanations compete. [src: neon_mag_functional_discovery, soil_frontier_genomics]

## Possible Reconciliations

- **Hypothesis: both processes contribute.** Under-sampling of alkaline soils and a culture-biased reference could both reduce database coverage. The input gives no partition between them, so this is untested.
- **Hypothesis: the two measures capture different gaps.** The +0.8 units gap concerns database genome coverage by sampling location. The NEON measure concerns genus calls for MAGs. Both track pH but may not reflect the same gap. This is untested.
- **Hypothesis: true novelty remains.** The NEON report does not rule out true novelty. [src: neon_mag_functional_discovery] Neither sampling effort nor culture bias would then fully explain the pattern.

## Resolving Work

- **Data:** the number of 16S samples in each pH bin. **Method:** control for it before computing the discovery index, as the soil frontier report suggests. **Question:** does the +0.8 units gap persist once sampling effort is held constant? [src: soil_frontier_genomics]
- **Data:** the NEON soil MAGs with their genus calls and soil pH. **Method:** repeat the pH analysis while adjusting for per-pH sampling depth in the reference database. **Question:** does the rise in no-genus calls with pH survive that adjustment? [src: neon_mag_functional_discovery]
- **Data:** both projects' soil samples placed on one pH axis. **Method:** compare the two pH trends directly, with the same pH bins and the same denominator. **Question:** do the two reports describe the same gap?
- **Data:** MAG assembly and annotation quality across pH. **Method:** test whether alkaline-soil microbes are harder to assemble. **Question:** is any gap an assembly or annotation gap rather than a sampling gap? [src: soil_frontier_genomics]
- **Data:** culture-collection representation of lineages from high-pH and low-pH soils. **Method:** compare cultured and uncultured lineage share across pH. **Question:** does culture bias predict the no-genus-call trend, or does novelty remain? [src: neon_mag_functional_discovery]
