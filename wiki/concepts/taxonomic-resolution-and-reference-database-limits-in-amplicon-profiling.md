---
type: "Concept"
description: "How OTU versus exact-variant clustering and choice of 16S/ITS reference databases limit taxonomic assignment in amplicon studies."
sources: ["summaries/enigma_contamination_functional_potential__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
---
# Taxonomic resolution and reference database limits in amplicon profiling

This page covers how OTU versus exact-variant clustering and the choice of 16S/ITS reference databases limit taxonomic assignment in amplicon studies. The evidence comes from five single-project reports: lignin_community_enrichment, enigma_sso_asv_ecology, enigma_contamination_functional_potential, lab_field_ecology and microbeatlas_metal_ecology. Most of the limits appear as stated caveats. [src: lignin_community_enrichment, enigma_sso_asv_ecology, enigma_contamination_functional_potential] The lab_field_ecology and microbeatlas_metal_ecology reports each give a measured result. [src: lab_field_ecology, microbeatlas_metal_ecology]

## Literature Context

The candidate papers show that taxonomic resolution in amplicon profiling depends heavily on the reference database, the marker region and the clustering or denoising method. A bladder-microbiota study evaluated combinations of reference database, 16S variable region and classification algorithm. It found that species-level identification is possible, and that the reference database was the most important component, followed by the variable region sequenced [PMID 34519534](https://pubmed.ncbi.nlm.nih.gov/34519534/). Ecosystem-specific databases give similar gains. A custom soil database built from 987,353 full-length 16S rRNA genes increased genus- and species-level classification compared with commonly used universal databases [PMID 36406450](https://pubmed.ncbi.nlm.nih.gov/36406450/). TaxAss paired SILVA with a curated freshwater database. It increased the share of reads classified by as much as 11 to 40% of total reads across the freshwater datasets, most at family to species level. A control mouse gut dataset showed no similar increase [PMID 30185512](https://pubmed.ncbi.nlm.nih.gov/30185512/). A targeted seafloor-sediment database (AQUAeD-DB, 14,545 16S sequences clustered at 95% identity) likewise gave more consistent Illumina and Nanopore assignments than a standard database. The median correlation was only 0.50 [PMID 40852940](https://pubmed.ncbi.nlm.nih.gov/40852940/).

The papers also show that exact-variant methods and longer or more variable markers improve resolution. Combining the 16-23S intergenic spacer with DADA2 denoising gave a 5.2-fold increase in community resolution over reference-based 16S analysis. This was shown in longitudinal subgingival plaque samples from an oral microbiome study [PMID 30185233](https://pubmed.ncbi.nlm.nih.gov/30185233/). Full-length 16S sequencing with Emu was proposed to reach species-level resolution while compensating for incomplete reference databases [PMID 38511467](https://pubmed.ncbi.nlm.nih.gov/38511467/). Serovar prediction from full-length 16S reached over 89% accuracy for Salmonella on in silico data, but it is less accurate than whole-genome sequencing of isolates [PMID 38319092](https://pubmed.ncbi.nlm.nih.gov/38319092/). Shotgun metagenomics also relies on incomplete reference databases and has high cost [PMID 40666886](https://pubmed.ncbi.nlm.nih.gov/40666886/).

The corpus's findings are consistent with this literature. The SSO sediment study reports near-zero species-level classification and genus-level classification for only 44% of reads. This matches the point that general-purpose databases classify poorly in under-characterised environments. The seafloor and soil database studies suggest the hypothesis that an environment-specific database could raise that fraction. The corpus did not test this, and the hub's open direction of comparing a second database is the right test. The lignin-enrichment report's caveat that 97% OTU clustering may merge closely related species is consistent with the gains from DADA2 exact variants. It is also consistent with the finer resolution of the intergenic-spacer approach. Its 86.5% (16S) and 81.2% (ITS) genus-level assignment is higher than the SSO figure. Because the two studies differ in environment, database and method, the gap cannot be assigned to one cause. The lignin report's recommendation to obtain UNITE for environmental fungi parallels the literature's case for targeted databases. The cited papers address bacterial 16S, so they give no direct evidence on ITS fungal databases. The corpus's observations come from its own stated caveats, not from direct tests of alternatives. They add no new method, and they extend the literature only by documenting these limits in two environmental datasets.

## Clustering resolution

The lignin-enrichment study clustered reads with vsearch at 97% OTU (operational taxonomic unit) identity, with de novo chimera removal. It used OTUs instead of ASV-level DADA2 because of environment constraints, and the report notes this may merge closely related species. The report recommends installing DADA2 (R) for exact sequence variant analysis, which would give finer resolution than 97% OTUs. [src: lignin_community_enrichment] See [[entities/vsearch-otu-clustering-pipeline]] for the pipeline.

A separate report gives an OTU detection limit of ≥ 0.1% relative abundance, which is ≥ 10 reads at 10,000 reads/sample. [src: microbeatlas_metal_ecology]

## Reference databases and assignment depth

The lignin study assigned 16S taxonomy with SILVA 138.2 (vsearch sintax at 80% confidence). SILVA 138.2 NR99 supplies 510,495 SSU rRNA reference sequences. It assigned ITS (internal transcribed spacer) taxonomy by BLASTn against NCBI ITS_RefSeq_Fungi. That database holds 19,375 curated fungal ITS sequences. [src: lignin_community_enrichment]

Genus-level assignment reached 86.5% for 16S and 81.2% for ITS. The report warns that some ITS assignments may be imprecise, with genus level more reliable. It also says the database may underrepresent environmental taxa. [src: lignin_community_enrichment]

The standard ITS database, UNITE, could not be downloaded. The NCBI RefSeq substitute gives reliable genus-level classification but may miss rare or novel taxa. The report recommends obtaining UNITE, particularly for environmental taxa the RefSeq approach misses. It also proposes building a 16S phylogenetic tree for Faith's PD and for weighted and unweighted UniFrac distances. [src: lignin_community_enrichment]

## Resolution in ENIGMA field data

Resolution limits are sharper in the ENIGMA sediment data. In the SSO (sediment) data, species-level classification is about 0%, and genus-level classification covers only 44% of sediment reads. That leaves 56% of reads without genus-level classification. [src: enigma_sso_asv_ecology]

In Oak Ridge groundwater, 16S amplicon sequencing detected 14 of the 26 unique genera represented in the Fitness Browser. The report proposes using metagenomic data, if available in ENIGMA CORAL genome/assembly tables, instead of 16S amplicons to match Fitness Browser organisms at species or strain level. [src: lab_field_ecology] See [[concepts/genus-level-amplicon-resolution-and-rare-taxon-limits-in-matching-reference-organisms-to-field-data]] and [[entities/fitness-browser]].

In the ENIGMA contamination-gradient analysis, the report suggests that at current taxonomy granularity, stricter taxonomic resolution sharply reduces analyzable signal and does not yet strengthen inference. The result is compatible with taxonomic turnover that is functionally redundant, or that acts at species, strain or pathway scales too fine for the present mapping. This is a suggestion, not a tested explanation. The report proposes a species/strain-level bridge from metagenomic or higher-resolution ENIGMA taxonomy, with gains quantified over genus and species-proxy modes. [src: enigma_contamination_functional_potential] See [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential]].

## Open Directions

- Re-run the lignin 16S and ITS data with DADA2 exact variants and compare genus assignment and diversity against the 97% OTUs. This would show how much closely related species were merged.
- Obtain UNITE and reassign the ITS OTUs. Compare the result with the NCBI RefSeq assignments, especially for environmental taxa.
- Use metagenomic data, if available in ENIGMA CORAL genome/assembly tables, to match Fitness Browser organisms at species or strain level. This addresses the 14 of 26 genera detected by 16S.
- Build a species/strain-level bridge for the contamination-gradient analysis and quantify the gain over genus and species-proxy modes.
- Run shotgun metagenomics at the same spatial resolution to capture the 56% of SSO reads without genus-level classification.
