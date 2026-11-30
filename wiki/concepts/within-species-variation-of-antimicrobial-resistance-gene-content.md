---
type: "Concept"
description: "How AMR gene prevalence is distributed across strains within a species (fixed, variable, rare), how it relates to pangenome class and openness, and where it stops: not co-occurrence or phylogeny."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/pangenome_openness__REPORT.md"]
---
# Within-species variation of antimicrobial resistance gene content

Within a species, most antimicrobial resistance (AMR) gene occurrences are rare or variable across strains, and few are fixed. The main evidence is one survey of 1,305 species and 180,025 genomes. Its prevalence classes line up with the atlas pangenome classes (core, auxiliary, singleton). [src: amr_strain_variation] This page covers prevalence across strains and its link to pangenome class and openness. It does not cover co-occurrence or phylogeny; see [[concepts/resistance-islands-and-co-occurrence-of-amr-genes]] and [[concepts/phylogenetic-signal-of-gene-content-and-traits]].

## Literature Context

The candidate papers are single-species or small-cohort genomic studies. They broadly agree that resistance genes sit mostly in the accessory genome, with exceptions for intrinsic genes. In a culture-enriched gut microbiome study, *E. cloacae* contigs carried resistance genes that belonged to the core genome. *E. coli* had a large accessory resistome near mobile elements [PMID 30953542](https://pubmed.ncbi.nlm.nih.gov/30953542/). That fits the hub's split between intrinsic genes as core residents and acquired genes as accessory. In *Clostridium paraputrificum*, 15 antimicrobial resistance genes were identified among 42 global strains. The authors report that the majority of clinically relevant genes, especially drug-resistance genes, were accessory and likely acquired by horizontal transfer [PMID 41318693](https://pubmed.ncbi.nlm.nih.gov/41318693/). In *Elizabethkingia anophelis* (540 genomes), resistance factors were found in both the core and accessory genomes. The accessory ones were often tied to mobile elements within specific lineages [PMID 39472795](https://pubmed.ncbi.nlm.nih.gov/39472795/). Reports for *Morganella* (166 isolates) and *C. perfringens* describe acquired resistance genes carried on mobile elements or plasmids [PMID 35196820](https://pubmed.ncbi.nlm.nih.gov/35196820/), [PMID 32975504](https://pubmed.ncbi.nlm.nih.gov/32975504/).

Several papers also tie resistance variation to pangenome openness and lineage. *C. perfringens* has a very open pangenome, and its ARG number increased with isolation time in a correlation analysis [PMID 32975504](https://pubmed.ncbi.nlm.nih.gov/32975504/). Another *C. perfringens* study reported an open pangenome with 18.28% core genes and 81.72% accessory genes [PMID 41038457](https://pubmed.ncbi.nlm.nih.gov/41038457/). Among *Salmonella* serovars, the more closed typhoidal pangenomes carried fewer antimicrobial genes per genome in Paratyphi A than in Typhi. Resistance content therefore differs even between closely related lineages [PMID 40394957](https://pubmed.ncbi.nlm.nih.gov/40394957/). Similar accessory-gene dynamics are described for *S. aureus* [PMID 15276614](https://pubmed.ncbi.nlm.nih.gov/15276614/) and for multiresistant *P. paraeruginosa* (82 strains), where most differences lie in regions of genomic plasticity [PMID 40709931](https://pubmed.ncbi.nlm.nih.gov/40709931/).

The corpus's central findings are consistent with this literature. These are the 51.3% rare, 41.3% variable and 7.5% fixed split, the 99% accessory share in *K. pneumoniae* and *S. aureus*, and the match between conservation class and within-species prevalence. The corpus extends the literature by quantifying prevalence classes across 1,305 species and 180,025 genomes. The cited papers cover one species or a few at a time, and none gives fixed, variable and rare fractions. The corpus's weak negative correlation between AMR variability and pangenome openness (Spearman rho = -0.193) is not directly tested by these papers. The open-pangenome species above (*C. perfringens*, *E. anophelis*) are descriptive cases, not tests. The hub's rare-gene deflation explanation therefore remains a hypothesis. The candidates also do not address co-inherited resistance islands or ecotypes, so the hub's boundary on those topics stands.

The Salmonella and Morganella papers suggest that lineage or genospecies structure may shape resistance content. This supports the hub's caution that prevalence alone does not capture phylogeny or co-occurrence.

## Distribution of prevalence within species

Across 1,305 species and 180,025 genomes, 51.3% of AMR gene-species occurrences are rare (present in <=5% of strains), 41.3% are variable (5-95%), and only 7.5% are fixed (>=95%). [src: amr_strain_variation, discoveries] The analysis includes 37,444 AMR gene-species records. The report concludes that over 90% of occurrences are variable or rare. The median within-species variability index is 0.526, which the report reads as over half of a species' AMR genes falling in the variable zone. [src: amr_strain_variation] The median pairwise Jaccard distance between strains is 0.435, so strains in a species share less than 60% of their AMR repertoire. [src: amr_strain_variation, discoveries]

Median variability index by phylum (number of species):

| Phylum | Median index | Species |
|---|---|---|
| Bacillota | 0.487 | 248 [src: amr_strain_variation] |
| Bacillota_C | 0.500 | 21 [src: amr_strain_variation] |
| Bacteroidota | 0.509 | 100 [src: amr_strain_variation] |
| Pseudomonadota | 0.533 | 591 [src: amr_strain_variation] |
| Actinomycetota | 0.533 | 133 [src: amr_strain_variation] |
| Bacillota_A | 0.600 | 184 [src: amr_strain_variation] |

The report concludes that variable repertoires are general features of bacterial AMR biology, not limited to well-studied clinical species. It claims to be the first simultaneous quantification across more than 1,300 species. [src: amr_strain_variation]

## Relation to pangenome class

Atlas conservation class is associated with within-species prevalence. The report reads this as validating the atlas classification at strain resolution. Core AMR genes are 77.3% fixed, 22.7% variable and 0.0% rare. Auxiliary genes are 0.0% fixed, 57.3% variable and 42.7% rare. Singletons are 0.0% fixed, 21.3% variable and 78.7% rare. [src: amr_strain_variation] The discoveries digest restates the 77% fixed and 79% rare figures. [src: discoveries]

Per-species counts show the same skew toward accessory clusters. Of 1,115 AMR clusters in *Klebsiella pneumoniae*, only 7 are core. [src: amr_environmental_resistome] The other species counts, as core versus accessory clusters:

| Species | Core | Accessory |
|---|---|---|
| *S. aureus* | 9 | 633 (99%) [src: amr_environmental_resistome] |
| *S. enterica* | 11 | 825 (99%) [src: amr_environmental_resistome] |
| *S. pneumoniae* | 1 | 58 (98%) [src: amr_environmental_resistome] |
| *M. tuberculosis* | 4 | 40 (91%) [src: amr_environmental_resistome] |

The report interprets intrinsic genes (ampC, emhABC, rox) as vertically inherited core residents present in >95% of genomes. It describes acquired genes (blaTEM, tet cassettes, ant(2'')-Ia) as fully accessory, often 0% core, and appearing as singletons or in a minority of genomes. [src: amr_pangenome_atlas] See [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]].

The fitness-cost report suggests that conservation reflects how and when genes were acquired rather than cost, since core and accessory costs do not differ. It suggests retention forces differ from metabolic-cost forces. [src: amr_fitness_cost]

## Relation to pangenome openness

AMR variability weakly anti-correlates with pangenome openness (Spearman rho = -0.193, p = 2.2e-12). [src: amr_strain_variation, discoveries] The result was unexpected. [src: discoveries] The report proposes, as a hypothesis, that open-pangenome species accumulate rare or singleton AMR genes below the 5% threshold, which deflates the index. [src: amr_strain_variation, discoveries] A separate report finds a null result for openness and the ecological versus phylogenetic drivers of gene-content variability. It suggests openness describes variability but does not predict its drivers. [src: pangenome_openness] Another report treats between-species KO (KEGG ortholog) turnover and pangenome openness as independent phenomena. [src: gene_function_ecological_agora]

## Limits

- Some singleton AMR clusters may be annotation artifacts rather than true species-specific genes. [src: amr_pangenome_atlas] Sparsely annotated (1-source) clusters are enriched for singletons (55.4% vs 34.6%). [src: amr_pangenome_atlas]
- Identification relies on the AMRFinderPlus database, so novel mechanisms are missed. [src: amr_strain_variation]
- The report finds distinct AMR subtypes in 19.5% of species. [src: amr_strain_variation] Its claim that variation is structured by resistance islands, phylogeny and ecotypes is outside this page's scope. [src: amr_strain_variation]
- The report also states that 51% of AMR genes are rare within any given species. [src: amr_strain_variation]

## Open Directions

- Test the deflation hypothesis by recomputing the variability index with thresholds other than 5%, or on rarefied genome counts, to see whether the openness correlation survives.
- Re-run the prevalence classes after excluding singleton clusters supported by one annotation source, to measure how much annotation artifacts inflate the rare class.
- Compare variability indices within a phylum against genome sampling depth per species, to see whether Bacillota_A's higher median reflects biology or sampling.
- Check whether the 0.0% rare share of core genes holds in species with few genomes.
