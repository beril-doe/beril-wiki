---
type: "Concept"
description: "Whether prophage lineages defined by terminase large-subunit (TerL) clustering show environment-specific enrichment beyond what host phylogeny predicts; covers lineage clustering, specialist/generalist classes and sensitivity to identity threshold."
sources: ["summaries/clay_confined_subsurface__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Environmental specificity of prophage terminase lineages

Prophage lineages defined by terminase large subunit (TerL) clustering show no detectable environment-specific enrichment beyond what host phylogeny predicts. The evidence comes from one report, prophage_ecology, whose constrained-permutation test found 0 of 500 lineages enriched after false discovery rate (FDR) correction. Lineages still differ in niche breadth, and gene modules behave differently from whole lineages. [src: prophage_ecology]

## Literature Context

The candidate papers give context on how temperate phages and prophages are distributed across hosts, but none tests terminase lineages against environment, so none bears directly on the enrichment test. A comparative genomic study of 337 fully sequenced tailed phages infecting Enterobacteriaceae grouped them into 56 clusters (32 lytic and 24 temperate). It found that 78% of the subclusters correlate with host genus [PMID 25240328](https://pubmed.ncbi.nlm.nih.gov/25240328/). That is a single bacterial family, and it did not test environment. It does show that phage relatedness tracks host taxonomy.

In the human gut, an analysis of 43,942 bacterial genomes (439 species of 12 phyla) found 105,613 prophage regions in ~92% of the genomes. About 4% of prophages could integrate across genera, and ~17% showed broad predicted host ranges (2-35 genera) [PMID 39679618](https://pubmed.ncbi.nlm.nih.gov/39679618/). A cultivation study of gut phages isolated 32 temperate phages. These had higher prevalence in the human gut than lytic gut phages, and most carried diversity-generating retroelements and may have a broad host range [PMID 41362956](https://pubmed.ncbi.nlm.nih.gov/41362956/). Both are drawn from one habitat. They indicate that host range varies a lot between prophages, and the cultivation study is an abstract-level result from an isolate collection.

The corpus's finding is that no individual TerL lineage showed environment-specific enrichment beyond host phylogeny. This is consistent with the host-genus structure of phage clusters in [PMID 25240328](https://pubmed.ncbi.nlm.nih.gov/25240328/). The report's explanation is that lineage ecology mirrors host ecology, and the host-range findings in [PMID 39679618](https://pubmed.ncbi.nlm.nih.gov/39679618/) are compatible with it. These papers do not test the null directly, because they analyze neither environmental enrichment nor TerL lineages. So the corpus result is not confirmed by them. It stays a null result from one report, obtained with permutations that preserved host family composition.

The corpus's specialist and generalist classes, 325 and 499 lineages among 824 lineages with at least 5 species, extend this picture. The candidates give no comparable lineage-level niche-breadth measure, so that classification is novel relative to them. The broad host ranges of gut temperate phages ([PMID 41362956](https://pubmed.ncbi.nlm.nih.gov/41362956/)) and the cross-genus prophages ([PMID 39679618](https://pubmed.ncbi.nlm.nih.gov/39679618/)) parallel the generalist class. They do not show that generalists span environments. The tension with Paez-Espino et al. (2016) on habitat specificity, noted on the hub page, is not addressed by any candidate paper. The candidates also cannot settle whether the null depends on the identity threshold.

## Lineage clustering and threshold sensitivity

The report clustered 38,085 TerL protein sequences from 11,789 species at 70% amino acid identity using [[entities/mmseqs2|MMseqs2]]. This gave 10,991 lineages. The size distribution is highly skewed, with a median of 1 and a maximum of 1,094 members across 869 species. The largest lineage, L_SFJM01000051.1_13, is described as a cosmopolitan prophage type. Singletons number 6,921 (63%) and are described as species-specific prophage types. [src: prophage_ecology]

Lineage count depends strongly on the identity threshold. It scaled from 4,001 at 50% AAI to 16,283 at 80% AAI. [src: prophage_ecology]

## Enrichment test

No individual TerL lineage showed significant environment-specific enrichment after FDR correction (0/500 tests). The report states that hypothesis H1b, environment-specific enrichment of lineages, was not supported at the individual lineage level. The permutations preserved host family composition. The report concludes that lineage distribution is well explained by host phylogeny alone. [src: prophage_ecology]

This result contrasts with Paez-Espino et al. (2016), who found strong habitat-type specificity for most viral groups. The report's explanation is the constrained null. It cites Mavrich & Hatfull (2017), who showed that temperate phage evolution is shaped mainly by host range rather than environmental selection. [src: prophage_ecology]

## Specialists and generalists

A Shannon entropy analysis covered 824 lineages with at least 5 species. It found 325 specialist lineages, defined by Shannon < 1.0 or a dominant environment above 80%. These were concentrated in animal_associated, freshwater and marine environments. It also found 499 generalist lineages spread across 3 or more environments. The report concludes that niche breadth varies substantially, even though no single lineage's enrichment exceeds the constrained null. [src: prophage_ecology]

The report reads this as lineage ecology mirroring host ecology rather than independent environmental adaptation. It links this to the high and low gene flux modes of temperate phage evolution. [src: prophage_ecology]

## Lineages versus modules

The report found that modules show environment effects beyond phylogeny but lineages do not. It suggests modular exchange rather than whole-phage adaptation to environments. [src: prophage_ecology] See [[concepts/environmental-structuring-of-prophage-gene-modules-beyond-host-phylogeny]].

## Parallels in other projects

- Anaerobic-toolkit gene content in deep-clay isolates is read as a phylum-level signature, not in-situ adaptation. [src: clay_confined_subsurface] See [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]].
- Plant-associated functional enrichment is real but partly confounded by phylogeny. [src: plant_microbiome_ecotypes] A subclade result is read as supporting horizontal acquisition of accessory gene clusters across phylogenetic backgrounds. [src: plant_microbiome_ecotypes]
- In metal ecology, genera with broader metal-resistance repertoires have broader ecological ranges beyond phylogeny, robustly. [src: microbeatlas_metal_ecology] The report suggests that antimicrobial resistance (AMR) is more labile than ecological range, likely because of mobile genetic elements. [src: microbeatlas_metal_ecology] Track A did not detect preferential groundwater enrichment of metal-diverse genera beyond the global baseline. [src: microbeatlas_metal_ecology]
- Specialists are enriched in metal-processing genes beyond genome-size-driven compaction. [src: comprehensive_metal_ecology]
- Within-species tests controlling for phylogeny found significant environmental enrichment in 10/137 dark-gene clusters (FDR < 0.05). [src: functional_dark_matter] In Burkholderia vietnamiensis, GC content carries a non-trivial ecological signal beyond intra-species phylogeny. [src: gc_ecotype_ecology]
- Ecotypes are statistical gene-content tendencies, not sharply defined lineages. [src: ecotype_functional_differentiation]

## Open Directions

- Rerun the constrained-permutation enrichment test at 50% and 80% AAI. This would show whether the null result depends on the lineage definition, since counts range from 4,001 to 16,283.
- Test the 325 specialist lineages separately against a host-family-matched null. This would show whether their concentration in animal_associated, freshwater and marine environments exceeds host ecology.
- Apply the same constrained null to modules and to TerL lineages in the same genomes. This would test directly whether modules and lineages decouple.
- Reanalyse the 6,921 singleton lineages by pooling them at a coarser threshold. They have too few members for enrichment tests at 70%.
