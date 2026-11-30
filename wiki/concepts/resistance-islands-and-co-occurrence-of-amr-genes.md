---
type: "Concept"
description: "Detection of tightly co-occurring AMR gene modules within species, their mechanism composition and mobile-element interpretation; stops short of proof of co-selection."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/discoveries.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Resistance islands and co-occurrence of AMR genes

This page covers tightly co-occurring antimicrobial resistance (AMR) gene modules within species, called resistance islands, and what they are made of. It also covers how a mobile-element reading fits them. One report (amr_strain_variation) detects 1,517 islands across 705 species. Other reports give context. The evidence shows co-occurrence, not co-selection. [src: amr_strain_variation] See also [[entities/resistance-island]].

## Literature Context

The candidate literature establishes that mobile genetic elements (MGEs) are central to how resistance genes are acquired and spread. A review of the major MGE classes names insertion sequences, transposons, gene cassettes/integrons, plasmids and integrative conjugative elements, and says they promote the acquisition and spread of resistance genes in both Gram-negative and Gram-positive bacteria [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/). A second review lists self-replicating plasmids, prophages, transposons, integrons and resistance islands as DNA elements that frequently carry resistance genes into sensitive organisms [PMID 12190884](https://pubmed.ncbi.nlm.nih.gov/12190884/). These reviews support the general idea that MGEs mobilize resistance determinants. Their abstracts do not themselves show that genes co-occur as tight modules across a species.

Several papers describe resistance islands or comparable structures in particular taxa. In Pseudomonas aeruginosa, the modular mobile elements that carry a carbapenemase gene are called resistance islands, and a review examines their structures [PMID 33679638](https://pubmed.ncbi.nlm.nih.gov/33679638/). A review of P. aeruginosa also places many horizontally acquired genes within integrons and MGEs [PMID 31492517](https://pubmed.ncbi.nlm.nih.gov/31492517/). A review of Acinetobacter baumannii covers integrons, transposons, resistance islands and insertion sequences linked to carbapenem resistance [PMID 27522927](https://pubmed.ncbi.nlm.nih.gov/27522927/). A single Spanish P. aeruginosa isolate carried blaDIM-1 in the class 1 integron In1592 together with aminoglycoside resistance genes. The element is a fragment of the PAGI-18 genomic island, and the authors suggest independent acquisition events [PMID 41251366](https://pubmed.ncbi.nlm.nih.gov/41251366/). In eight nontyphoidal Salmonella strains, three resistance islands, six composite transposons and two integrons were found on chromosomes, and plasmids carried further AMR genes. This is a very small sample [PMID 39158311](https://pubmed.ncbi.nlm.nih.gov/39158311/). Reviews of Salmonella and Enterobacteriaceae likewise cover integrons, resistance islands and the wider mobilome [PMID 35432284](https://pubmed.ncbi.nlm.nih.gov/35432284/), [PMID 29038087](https://pubmed.ncbi.nlm.nih.gov/29038087/). Integrons can also carry phage-defense cassettes that mix with resistance cassettes [PMID 40338999](https://pubmed.ncbi.nlm.nih.gov/40338999/).

A genome-scale analysis offers the closest parallel to the corpus. It examined 3303 dairy-isolate genomes from 52 countries and tested 29,299 gene pairs. It found 523 significant associations (FDR < 0.05), including linkage between arsenic resistance and tetracycline or multidrug efflux genes (Jaccard ≥ 0.98), and it concluded that metal exposure maintains whole resistance modules through genetic linkage [PMID 41923404](https://pubmed.ncbi.nlm.nih.gov/41923404/). That study is limited to dairy-isolated pathogens and to AMR–metal associations.

The corpus's claim that mobile elements co-mobilize resistance determinants is **consistent** with these reviews. The reviews show that integrons, transposons and resistance islands carry resistance genes. The corpus's finding of 1,517 islands across 705 species (54% of those analyzed) tests this at a different scale. It is a statistical detection of co-occurring modules, whereas the clinical and taxon-specific papers mostly describe individual elements. The dairy study is a partial precedent for genome-wide co-occurrence testing. It does not cover the corpus's 88% multi-mechanism composition, so that finding is **novel** within this candidate set. The corpus's mobile-element reading rests on phi values (mean 0.827) and has not been mapped to plasmid, integron or IS context. The literature here therefore **motivates** that reading but does not confirm it. The caution that co-occurrence does not prove co-selection stands unresolved, because the dairy study's "genetic linkage" is also an inference from co-occurrence statistics.

## Detection and size

Resistance islands are widespread and tightly co-occurring. The report detected 1,517 resistance islands across 705 species (54% of those analyzed). [src: amr_strain_variation] The central digest gives the denominator as 705 of 1,305 species. [src: discoveries] Mean island size was 6.2 genes (median 4, max 43), and the mean phi coefficient was 0.827. [src: amr_strain_variation, discoveries] The report concludes that AMR genes are frequently co-inherited as multi-gene modules. [src: amr_strain_variation]

## Mechanism composition

Most islands combine several resistance mechanisms. Of the islands, 88% (1,343/1,517) contain genes from multiple resistance mechanisms. [src: amr_strain_variation, discoveries] Efflux pumps (954 islands) and enzymatic inactivation (698) are the most common components. [src: amr_strain_variation] The report counts these islands by mechanism:

| Mechanism | Islands |
|---|---|
| Other/Unclassified | 1,026 [src: amr_strain_variation] |
| Efflux | 954 [src: amr_strain_variation] |
| Enzymatic inactivation | 698 [src: amr_strain_variation] |
| Oxidoreductase | 694 [src: amr_strain_variation] |
| Regulatory | 502 [src: amr_strain_variation] |
| Beta-lactamase | 341 [src: amr_strain_variation] |
| Target modification | 293 [src: amr_strain_variation] |
| Cell wall modification | 137 [src: amr_strain_variation] |

The report suggests that this composition gives coordinated defense against several drug classes at once. [src: amr_strain_variation, discoveries] It also reads the 88% figure as a sign that selection favors co-maintaining complementary strategies. Its example is efflux combined with enzymatic inactivation. [src: amr_strain_variation]

## Mobile-element interpretation

The report reads the high phi values as a sign that islands are inherited as intact units rather than randomly assembled. It calls the structure consistent with the known role of transposons, integrons and genomic islands in co-mobilizing resistance determinants (Partridge et al. 2018). [src: amr_strain_variation] Related reports support the mobile reading in part:
- Klebsiella pneumoniae has 1,115 AMR gene clusters, of which only 7 are core. The report attributes this accessory resistome to horizontal gene transfer (HGT) in clinical settings. [src: amr_environmental_resistome]
- Prophage work proposes that prophages may mobilize resistance genes directly by transduction. It also proposes that species with high recombination potential acquire genes better. [src: prophage_amr_comobilization]
- The report links the enrichment of the COG P category (clusters of orthologous groups) to heavy-metal and antibiotic resistance co-located on mobile elements. [src: amr_pangenome_atlas]

Not every AMR gene is mobile. The report treats intrinsic genes such as ampC, emhABC and rox as vertically inherited core residents, present in >95% of genomes within a species. In Fitness Browser (FB) organisms, which are mostly environmental, it suggests the AMR genes are well-integrated intrinsic genes rather than recently acquired mobile elements. [src: amr_pangenome_atlas] Core modules can also be stable. The pqqC–acdS module is interpreted as vertically inherited niche adaptation rather than a recently acquired package. [src: pgp_pangenome_ecology] Prophage modules A, D and F co-occur and share contigs, which the report reads as physically linked units. [src: prophage_ecology]

## Larger co-regulated programs

A different data type points the same way. The cofitness report finds that AMR genes tightly co-regulated with other genes sit in large, multi-function cellular programs, not small isolated modules. Different AMR mechanisms within one organism share more support-network partners (J = 0.375) than the same mechanism across organisms (J = 0.207, p = 4.3×10⁻¹³). The report regards this as robust to the dispensability confound. [src: amr_cofitness_networks]

## Tensions and limits

- Co-occurrence does not prove co-selection. It may reflect linkage on the same mobile element without functional synergy. [src: amr_strain_variation] The report's selection argument [src: amr_strain_variation] is therefore an interpretation, not a test.
- Environment–AMR patterns are correlational. Antibiotic exposure or virulence-resistance co-selection could each explain them. [src: amr_environmental_resistome]
- A similar question arises for pqqC and acdS. Whether they sit in one locus or at separate loci would separate operon linkage from independent co-selection. [src: pgp_pangenome_ecology]
- The report itself proposes two next steps. One maps islands to plasmid versus chromosome location, integron boundaries and IS elements. [src: amr_strain_variation] The other uses island co-occurrence in a PanKA-style approach to predict which AMR genes will be co-acquired. [src: amr_strain_variation]

## Open Directions

- Map islands to plasmid versus chromosome location, integron boundaries and IS elements. This would test the mobile-element reading.
- Build a PanKA-style model on island co-occurrence to predict which AMR genes will be co-acquired. Hold out species to check predictive power.
- Compare island co-occurrence with physical gene distance, as proposed for pqqC and acdS. This would separate linkage from co-selection.
- Test whether islands of intrinsic core genes differ from accessory islands in phi and size.
