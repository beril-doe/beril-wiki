---
type: "Concept"
description: "Under-tested metals (critical minerals, rare earths) and organisms in barcode transposon fitness data and the experiments that would close those gaps."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md"]
---
# Metal coverage gaps and proposed validation experiments

This page covers under-tested metals (critical minerals, rare earths) and organisms in barcode transposon fitness data, and the experiments that would close those gaps. Six USGS (United States Geological Survey) critical minerals are tested in only 1-2 organisms. The [[summaries/metal_fitness_atlas__REPORT]] proposes specific experiments to fill the gaps. [src: metal_fitness_atlas] The evidence is descriptive counts of what exists, plus proposals and projected outcomes.

## Which metals are under-tested

The [[entities/metal-fitness-atlas]] report states that six metals on the USGS critical minerals list are tested in only 1-2 organisms. [src: metal_fitness_atlas] A separate report classified 452 metal experiments across 37 organisms and 14 metals (Al, Cd, Co, Cr, Cu, Fe, Hg, Mn, Mo, Ni, Se, U, W, Zn). In that report, organisms range from 3 to 112 metal experiments, which limits the reliability of its per-organism matrices. [src: metal_cross_resistance] Another report found manganese, cadmium, selenium, mercury, iron, molybdenum and tungsten tested in only 1 organism (DvH), so their overlap statistics have no cross-organism replication. [src: counter_ion_effects] [[entities/rare-earth-elements]] have no experiments at all in the Fitness Browser. [src: metal_fitness_atlas]

| Metal | Current coverage | Result so far |
|---|---|---|
| Manganese | 1 organism (DvH) [src: metal_fitness_atlas] | 100% core enrichment, delta=+0.198 [src: metal_fitness_atlas] |
| Chromium | 2 organisms (DvH, psRCH2) [src: metal_fitness_atlas] | none stated |
| Uranium | 2 organisms (DvH, psRCH2) [src: metal_fitness_atlas] | delta=+0.035, not significant, p=0.34 [src: metal_fitness_atlas] |
| Tungsten | 1 organism (DvH) [src: metal_fitness_atlas] | strong core enrichment, delta=+0.145 [src: metal_fitness_atlas] |

The uranium result is a null that cannot be interpreted yet. More organisms would show whether uranium fitness genes are truly neutral or the effect was underpowered. [src: metal_fitness_atlas]

## Under-tested organisms and taxa

*Pseudomonas putida* KT2440 has fitness matrices in the Fitness Browser but zero metal experiments. It is the only Fitness Browser organism with no metal data. It is a workhorse for bioremediation and metabolic engineering. Two atlas organisms each have 54 novel metal candidate genes but have been tested only against iron. They are *Methanococcus maripaludis* S2 and JJ. [src: metal_fitness_atlas]

Taxonomic gaps appear in the functional dark matter report's table of Fitness Browser coverage. Firmicutes have 1 organism and 5 top-500 genes, and the report rates the gap critical. Cyanobacteria have 1 organism and 2 top-500 genes, rated moderate. Archaea have 2 organisms and 0 top-500 genes, rated severe. Actinobacteria have 0 organisms, rated critical. [src: functional_dark_matter]

Other limits come from single reports:
- The two Ralstonia organisms have zero Fitness Browser co-fitness data and were excluded, although their high phylogenetic diversity and low average nucleotide identity (ANI) would likely make them most informative. [src: cofitness_coinheritance]
- The Caulobacter compendium has zero iron-limitation experiments, so the iron-flux arm of one hypothesis could not be tested. [src: caulobacter_fur_lipida_loss]
- The atlas cannot validate predictions for organisms without random barcode transposon sequencing (RB-TnSeq) libraries. [src: metal_fitness_atlas]
- No TnSeq data exists for any *Acidithiobacillus* species. [src: metal_fitness_atlas]

Two analysis limits sit alongside these gaps. BacDive validation at Fitness Browser organism scale (n = 26) lacks the power of the Metal Fitness Atlas validation at pangenome scale (42K strains). [src: metal_cross_resistance] The "metal tolerance score" is a crude aggregate, and the lab/field ecology report suggests condition-specific scores such as uranium-only fitness would be more informative. [src: lab_field_ecology]

## Proposed validation experiments

The atlas report proposes experiments by metal [src: metal_fitness_atlas]:

- **Manganese:** RB-TnSeq in MR-1, Keio, Cup4G11, Putida and Caulo. Manganese is a USGS critical mineral, and *Shewanella* MR-1 can reduce Mn(IV), so the test would show whether metal reducers differ in conservation patterns. [src: metal_fitness_atlas]
- **Chromium:** MR-1, Cup4G11, Keio and pseudo3_N2E3. Chromium is a DOE priority contaminant. [src: metal_fitness_atlas] Oak Ridge FW300 *Pseudomonas* strains came from Cr-contaminated groundwater but have never been tested against chromate. [src: metal_fitness_atlas]
- **Uranium:** MR-1, ANA3, PV4 and Cup4G11. Uranium is the central ENIGMA contaminant, and MR-1 can reduce U(VI). [src: metal_fitness_atlas]
- **Tungsten:** Methanococcus_S2, Methanococcus_JJ and Keio, to test whether tungsten dependence is unique to sulfate reducers. [src: metal_fitness_atlas] Tungsten is a USGS critical mineral and an essential cofactor for some enzymes. [src: metal_fitness_atlas]
- **Archaea:** Ni, Co, Cu, Zn, W and Mo in *M. maripaludis* S2. [src: metal_fitness_atlas] This methanogen needs Ni for hydrogenase and W/Mo for formylmethanofuran dehydrogenase. [src: metal_fitness_atlas] Strain JJ would get the same panel to reveal strain-specific adaptation. [src: metal_fitness_atlas] See [[entities/methanococcus-maripaludis]].
- **Putida:** a full panel of Co, Ni, Cu, Zn, Al, Cr and U. This would link the atlas to the *P. putida* engineering literature and test its 5th-highest metal gene repertoire score among Fitness Browser organisms (0.707). [src: metal_fitness_atlas]
- **Rare earths:** lanthanum chloride at 0.1-1 mM in Putida, Cup4G11, Keio and Marino, to identify the first genome-wide rare earth tolerance gene set. [src: metal_fitness_atlas] Cerium chloride at 0.1-1 mM would use the same panel to separate shared from element-specific tolerance genes. [src: metal_fitness_atlas]
- **Lanthanide atlas:** a separate report also proposes targeted RB-TnSeq with lanthanum / cerium chloride, following the atlas's Priority 2 wet-lab proposal. [src: lanthanide_methylotrophy_atlas] It expects the first transposon-validated rare earth tolerance gene set in xoxF-carrying *Pseudomonas putida*, *Cupriavidus*, *Sphingomonas* and similar soil organisms. [src: lanthanide_methylotrophy_atlas]
- **Bioleaching and metal-reducing species:** new libraries for key bioleaching species would bridge the atlas and industrial applications. [src: metal_fitness_atlas] In *Acidithiobacillus ferrooxidans*, Fe, Cu, Co, Ni and Zn would give the first genome-wide map of bioleaching gene requirements. [src: metal_fitness_atlas] In *Geobacter sulfurreducens*, Fe(III), Mn(IV) and U(VI) reduction conditions would identify extracellular electron transfer and metal transformation genes. [src: metal_fitness_atlas] In *Leptospirillum ferrooxidans*, Fe(II) oxidation and acid conditions would show why the genus specializes in bioleaching environments. [src: metal_fitness_atlas]

If these were run, the atlas would grow from 14 to 16+ metals by adding rare earths. It would grow from 24 to 27+ organisms with fitness data. Critical-metal coverage would rise from 1-2 organisms to 5+. The report says cross-species power for manganese, chromium, uranium and tungsten would move from suggestive to definitive. [src: metal_fitness_atlas] This is the report's projection, not a result.

## Context from metal specificity

The metal specificity report analyzed fully 24 of 31 organisms with metal data. Metal experiments were 559 (8.6%) of its dataset. Its per-module z-normalization gave max |z| below 2.0 for most metal experiments, because metal experiments are a small fraction of each organism's experiments. [src: metal_specificity]

## Open Directions

- Run the proposed Mn, Cr, U and W RB-TnSeq panels in the named organisms. Then repeat the core-enrichment test, to see whether the uranium null reflects neutrality or low power.
- Run the La/Ce panel in Putida, Cup4G11, Keio and Marino. Compare the La and Ce profiles to test shared versus element-specific tolerance.
- Add the standard metal panel for the two *M. maripaludis* strains, to validate the 54 novel candidates per strain and the archaeal gap.
- Build libraries for *Acidithiobacillus*, *Geobacter* and *Leptospirillum*, to remove the no-TnSeq-data gap for validating bioleaching predictions.
- Add iron-limitation conditions to the Caulobacter compendium. This would allow the untested iron-flux hypothesis arm to be tested.
