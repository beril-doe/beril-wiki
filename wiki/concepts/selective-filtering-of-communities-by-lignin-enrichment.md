---
type: "Concept"
description: "How a single lignin enrichment round collapses diversity and replaces a base community with a few aromatic-tolerant taxa; limited to bacterial community-level responses."
sources: ["summaries/lignin_community_enrichment__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
---
# Selective filtering of communities by lignin enrichment

A single round of lignin enrichment sharply reduces bacterial diversity and replaces the unclassified-dominated base community with a few taxa, mainly Pseudomonas and Acinetobacter. The evidence comes from one report, [[summaries/lignin_community_enrichment__REPORT]], and is strong statistically, with consistent replicates. [src: lignin_community_enrichment] This page covers bacterial community-level responses only. A second report offers a loosely analogous interpretation in groundwater, but that case is a hypothesis. [src: microbeatlas_metal_ecology]

## Literature Context

The candidate papers show that lignin and lignin-derived aromatics commonly enrich bacterial consortia, but they are mostly studies of different systems, and none repeats the single-round design of this corpus. Enrichment on lignin as sole carbon source recovered sixteen isolates from decaying Tilia cordata wood, including Pseudomonas, Bacillus, Stenotrophomonas and Enterobacteriaceae, and all of them showed ligninolytic potential in a methylene blue decolorization assay [PMID 41753552](https://pubmed.ncbi.nlm.nih.gov/41753552/). An acetosyringone-enriched consortium was predominantly Pseudomonas rhizophila [PMID 41589901](https://pubmed.ncbi.nlm.nih.gov/41589901/). Kraft lignin enrichment of ruminal bacteria gave consortia enriched in the genus Dickeya [PMID 38850683](https://pubmed.ncbi.nlm.nih.gov/38850683/). Soil microcosms receiving p-hydroxybenzoate or vanillate selected several aromatic degraders. Lignin itself produced more extensive responses in bacterial diversity and composition than its constituents [PMID 37356789](https://pubmed.ncbi.nlm.nih.gov/37356789/). Acinetobacter appears among isolates carrying the aromatic ring-cleavage gene pcaH in salt marsh enrichments [PMID 11722937](https://pubmed.ncbi.nlm.nih.gov/11722937/).

The candidates also indicate that the outcome depends on the substrate. In an in situ coastal enrichment, consortia on woody lignocellulose were more diverse than those on herbaceous substrate, with substrate-dependent taxonomic groups [PMID 37417747](https://pubmed.ncbi.nlm.nih.gov/37417747/). That study also reported increasing alpha diversity over time. Other work on lignin enrichment was done under denitrifying conditions, where metagenomics of eight enrichments on five lignins recovered 62 metagenome-assembled genomes [PMID 41881888](https://pubmed.ncbi.nlm.nih.gov/41881888/). That is a difference between studies, not a tested comparison of oxygen status.

The corpus finding that one lignin round lets Pseudomonas (39.3%) and Acinetobacter (25.2%) replace a base community in which Pseudomonas was below 0.1% is consistent with these reports. Pseudomonas and Acinetobacter are recurrent aromatic-tolerant or aromatic-degrading enrichment taxa [PMID 41753552](https://pubmed.ncbi.nlm.nih.gov/41753552/), [PMID 41589901](https://pubmed.ncbi.nlm.nih.gov/41589901/), [PMID 11722937](https://pubmed.ncbi.nlm.nih.gov/11722937/). The corpus's reading of lignin as a selective filter is therefore plausible. It rests on direct 16S measurement, not on the isolate or functional evidence in those papers.

The corpus extends the literature in the size of the diversity collapse. It reports Shannon diversity falling from 6.46 to 3.16 and observed OTUs falling from 1,594 to 163, a 90% reduction, with PERMANOVA R²=0.979. The candidates give no matching quantification. The coastal study, which reports diversity rising over time, differs in setting and design, so it is not a direct contradiction [PMID 37417747](https://pubmed.ncbi.nlm.nih.gov/37417747/). The lack of Sphingomonas enrichment, despite its known aromatic catabolism, is not addressed by any candidate and is novel here. The soil microcosm study also cautions that effects of lignin may reflect regulation of the wider microbiome, not individual taxa [PMID 37356789](https://pubmed.ncbi.nlm.nih.gov/37356789/). This supports the corpus's open call for isolate growth tests and no-lignin passage controls before taxon-level metabolism is inferred.

## Turnover of the base community

The base community is dominated by unclassified taxa (Incertae Sedis, 44.3%), with Pseudomonas below 0.1%. After one lignin round, [[entities/pseudomonas|Pseudomonas]] (39.3%) and Acinetobacter (25.2%) together make up more than 64% of 16S reads. The report reads this near-complete turnover as strong support for lignin acting as a selective filter. The shift is consistent across replicates. [src: lignin_community_enrichment]

| Genus | Base | L |
|---|---|---|
| Pseudomonas | <0.1% | 39.3% [src: lignin_community_enrichment] |
| Acinetobacter | <0.1% | 25.2% [src: lignin_community_enrichment] |
| Aeromonas | <0.1% | 0.1% [src: lignin_community_enrichment] |
| Enterobacter | <0.1% | 0.5% [src: lignin_community_enrichment] |
| Flavobacterium | 0.1% | 14.1% [src: lignin_community_enrichment] |
| Comamonas | 0.1% | 1.7% [src: lignin_community_enrichment] |

Pseudomonas is dominant in all enriched bacterial conditions (23–53%). In the Base-versus-Lignin differential-abundance table, Acinetobacter rose from <0.1% to 17.0% (CLR effect +12.3), Pseudomonas from <0.1% to 7.5% (+11.5) and Flavobacterium from <0.1% to 9.0% (+11.2). [src: lignin_community_enrichment]

[[entities/sphingomonas|Sphingomonas]] does not follow this pattern. It is higher in base (1.74%) than in enriched conditions, so lignin enrichment does not appear to select it despite its known aromatic catabolism. [src: lignin_community_enrichment] See [[concepts/taxonomic-distribution-of-aromatic-compound-catabolism]] for the wider picture of who degrades aromatics.

## Diversity collapse

Bacterial Shannon diversity falls from 6.46 (Base) to 3.16 (L). Observed OTUs (operational taxonomic units) fall from 1,594 to 163, a 90% reduction. The report reads this as consistent with strong selection for a few taxa able to metabolize lignin-derived aromatics. This is an interpretation, not a tested mechanism. [src: lignin_community_enrichment]

| Group | Bacterial OTUs | Shannon | Pielou evenness | Fungal OTUs | Fungal Shannon |
|---|---|---|---|---|---|
| Base | 1,594 ± 12 | 6.46 ± 0.02 | 0.88 ± 0.00 | 253 ± 20 | 3.50 ± 0.33 [src: lignin_community_enrichment] |
| L | 163 ± 3 | 3.16 ± 0.01 | 0.62 ± 0.00 | 8 ± 1 | 1.37 ± 0.49 [src: lignin_community_enrichment] |

Kruskal-Wallis tests across all 7 groups were significant for all metrics (16S: p=0.006–0.010; ITS: p=0.015–0.041). The fungal figures are shown for comparison only. Bacterial 16S communities keep interpretable structure with excellent replicate consistency (within-group Bray-Curtis = 0.09). [src: lignin_community_enrichment]

## Community-level statistics

Principal coordinates analysis separates all treatment groups. The first two axes explain 81.1% of 16S variance and 34.0% of ITS variance. PERMANOVA ([[entities/permanova]]) shows treatment explains 97.9% of bacterial community variance (R²=0.979, p=0.001). The all-7-group model gave F=111.35, R²=0.979, p=0.001. The Base versus R1 model gave F=394.42, R²=0.992, p=0.008. [src: lignin_community_enrichment]

## Related selection ideas elsewhere

A different report suggests that carbon amendment progressively selects metal-diverse communities in PRJNA1084851, possibly by creating reducing conditions that shift speciation of redox-active U, Fe and S. It interprets the temporal rise in community weighted mean as active ecological selection under geochemical stress. This is a different system, metal diversity rather than aromatic tolerance, and it is a suggestion, not a measured filter. [src: microbeatlas_metal_ecology] See [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure]]. For effects of added labile carbon on lignin degraders, see [[concepts/labile-carbon-effects-on-lignin-degrading-community-structure]].

## Open Directions

- Test whether the Pseudomonas/Acinetobacter takeover is lignin-specific. Enrich the same base community on a non-aromatic carbon source and compare 16S profiles. This would separate aromatic selection from general selection for fast growers.
- Resolve the Sphingomonas result. Measure aromatic catabolic gene content and abundance across rounds to see why a known aromatic degrader declines.
- Track the 163 surviving OTUs across rounds to learn whether the filter tightens further or stabilizes after the first passage.
- Check the base community's rare Pseudomonas and Acinetobacter for lignin-derived aromatic catabolism genes, which would show whether selection acts on pre-existing rare members.
