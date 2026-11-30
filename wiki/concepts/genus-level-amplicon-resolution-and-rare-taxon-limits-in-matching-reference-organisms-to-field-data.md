---
type: "Concept"
description: "How taxonomic resolution, prevalence thresholds and rarity limit linking reference-collection organisms to environmental survey data; stops at this matching problem."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/ecotype_analysis__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Genus-level amplicon resolution and rare-taxon limits in matching reference organisms to field data

This page covers how taxonomic resolution, prevalence thresholds and rarity limit the linking of reference-collection organisms to environmental survey data. In the Oak Ridge groundwater data, the 16S amplicon data resolve only to genus, so species- or strain-level matching to Fitness Browser (FB) organisms is not possible. The Oak Ridge report also finds that rarity of a target genus, *Desulfovibrio*, makes its correlation analysis unreliable. [src: lab_field_ecology] The evidence comes from a few separate reports, and each states its limit for its own dataset. See [[summaries/lab_field_ecology__REPORT]] and [[summaries/genotype_to_phenotype_enigma__REPORT]].

## Genus-level resolution

The Oak Ridge amplicon data resolve only to genus, so species- or strain-level matching to FB organisms is not possible. The report adds that FB organisms are specific strains, while a genus such as *Pseudomonas* contains thousands of species with vastly different ecologies. The report proposes using metagenomic data instead of 16S amplicons, if available in ENIGMA CORAL genome/assembly tables, to match FB organisms at species or strain level. [src: lab_field_ecology] See [[entities/pseudomonas]].

The ENIGMA genotype-to-phenotype report states a genus-level limit for its own analysis: its Microbial Atlas biogeography is genus-level at 16S resolution. Species-level biogeography exists for only 20 pangenome-linked ENIGMA strains with verified GTDB matches. [src: genotype_to_phenotype_enigma] The Web of Microbes (WoM) report says WoM–pangenome matching is available at genus level for all WoM organisms, and that species-level matching needs strain-to-genome mapping, which it did not attempt. [src: webofmicrobes_explorer]

The class-rank caveat in the gene-function report is a different case. It limits the photosystem II (PSII) Innovator-Exchange finding to class rank, not a Cyanobacteria-wide horizontal gene transfer (HGT) signature at every taxonomic resolution. [src: gene_function_ecological_agora]

## How much of the reference set is detected

In Oak Ridge groundwater, 14 of the 26 unique genera represented in the Fitness Browser were detected by 16S amplicon sequencing. Of those 14, 11 had sufficient prevalence (at least 10 sites) for correlation analysis. Only 12 FB genera had enough data for the metal tolerance correlation, which limits statistical power. [src: lab_field_ecology]

Some genera are common. *Sphingomonas* was detected at 93% of 108 sites, *Pseudomonas* at 91% and *Caulobacter* at 82%. *Shewanella*, *Dechlorosoma* and *Marinobacter* were excluded because they occurred at fewer than 10 sites. [src: lab_field_ecology]

In the ENIGMA genotype-to-phenotype report, all 14 ENIGMA genera were globally ubiquitous, detected in 4,086-288,686 of 464,000 samples in the Microbial Atlas 16S database. That report calls them ecologically significant genera, not rare specialists. [src: genotype_to_phenotype_enigma] These counts come from a different dataset than the Oak Ridge counts.

## Rare model organisms

A model organism can be rare in the field data. *Desulfovibrio*, the primary ENIGMA model organism, was detected at only 34% of Oak Ridge sites, with maximum relative abundance 0.09%. The report calls its correlation analysis unreliable for that reason. *Desulfovibrio* showed no correlation with uranium (rho=0.022, p=0.82). *Pseudomonas* also showed none (rho=-0.059, p=0.55). Because of the rarity caveat, the *Desulfovibrio* null result should not be read as evidence of no association. [src: lab_field_ecology]

The MicrobeAtlas operational taxonomic unit (OTU) detection limit is at least 0.1% relative abundance, corresponding to at least 10 reads at 10,000 reads/sample. [src: microbeatlas_metal_ecology] See [[entities/microbeatlas]].

Absence from the reference set is a related problem. *Rhodanobacter* is not in the Fitness Browser, and the report names adding it as a high-impact target. [src: lab_field_ecology] See [[entities/rhodanobacter]].

## Other coverage limits reported

These limits come from separate reports and are listed without a claim that they combine. The ENIGMA FRC site-level Spearman replication had limited data coverage. [src: comprehensive_metal_ecology] AlphaEarth embeddings covered only 28.4% of genomes in the ecotype report. [src: ecotype_analysis] The 48 Fitness Browser organisms are biased toward culturable Proteobacteria and underrepresent uncultured lineages, Actinobacteria and Firmicutes. [src: essential_genome] Archaeal B_std λ is lower than the bacterial value (0.787), consistent with phylogenetically sparse and ecologically distinct archaeal genera captured by 16S amplicon surveys. [src: microbeatlas_metal_ecology]

## Open Directions

- Use metagenomic data, if present in the ENIGMA CORAL genome/assembly tables, to match FB organisms at species or strain level. This would close the genus-resolution gap.
- Add *Rhodanobacter* to the Fitness Browser and test its link to uranium and contamination at Oak Ridge. This would fill a reference gap for a dominant genus.
- Re-test *Desulfovibrio* with more sites or a method suited to low abundance, to separate true absence of association from low power.
- Build strain-to-genome mapping for the WoM organisms to test species-level matching.
