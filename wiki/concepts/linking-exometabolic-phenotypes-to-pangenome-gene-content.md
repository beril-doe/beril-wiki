---
type: "Concept"
description: "Whether exometabolite-derived phenotypes such as de novo production fraction can be cross-referenced to pangenome size, openness and gene clusters; covers genus-level availability and the strain-to-genome mapping gap."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Linking exometabolic phenotypes to pangenome gene content

Exometabolite-derived phenotypes, such as the fraction of metabolites an organism produces de novo, could be cross-referenced to pangenome gene content. Pangenome context is available at genus level for every Web of Microbes (WoM) organism genus, and the WoM report frames this as enabling future analyses. The WoM project proposed the association test but did not report one. Species-level matching requires a strain-to-genome mapping that the WoM project did not attempt. [src: webofmicrobes_explorer]

## Literature Context

The candidate papers show that pairing gene content with metabolic phenotypes is an established approach, usually at strain or species level. None of them tests the hub's specific question, whether a de novo production fraction tracks pangenome openness or accessory gene content. In coastal Vibrio cholerae, 41 non-O1/O139 environmental isolates and four clinical strains were profiled. Comparative genome hybridization identified 2,787 core genes, and dispensable genes and metabolic capabilities were correlated with measured environmental parameters [PMID 17449702](https://pubmed.ncbi.nlm.nih.gov/17449702/). In mulberry-associated Pantoea ananatis, two strains shared approximately 98.9% average nucleotide identity but differed in accessory-gene content, plasmid composition and strain-specific clusters. Their host-contact extracellular metabolomes also differed, though the authors state that the contributions of individual loci and phylogenetic background remain unresolved [PMID 42998248](https://pubmed.ncbi.nlm.nih.gov/42998248/).

Other papers link genes to metabolic output more loosely. A Paracoccus niotae genome showed an open pan-genome of 19,613 gene clusters, including 1,288 strain-specific genes. It also carried carotenoid biosynthesis genes, and the strain produced carotenoids. The abstract reports these findings side by side and does not show that the genes caused the measured production [PMID 42801408](https://pubmed.ncbi.nlm.nih.gov/42801408/). A qPCR assay for the but gene found higher but gene copy number in lean vegans than in healthy obese omnivores, in line with higher fecal butyrate in the vegan group. The abstract reports this groupwise correspondence and no formal correlation [PMID 34572516](https://pubmed.ncbi.nlm.nih.gov/34572516/). In Sinorhizobium meliloti, moving the pSymA replicon, about 20% of the genome, between strains gave a cis-hybrid whose phenotypes, including intra- and extracellular metabolomes, agreed well with both parents. This is direct experimental evidence that accessory replicon content shapes phenotype within a species' pangenome [PMID 30223644](https://pubmed.ncbi.nlm.nih.gov/30223644/). Genome-scale reconstruction of Bacteroides thetaiotaomicron (iAH991, 991 genes) also predicted exchanged metabolites that were compared with published metabolomics data. This is a model-based route from gene content to exometabolite exchange, similar in spirit to the hub's proposed use of `gapmind_pathways` [PMID 23022739](https://pubmed.ncbi.nlm.nih.gov/23022739/).

The corpus's claims sit mostly as an extension of this literature and are consistent with it. Pangenome context exists for every Web of Microbes genus, and the page proposes that organisms with higher E/(E+I) ratios may have more open pangenomes or more accessory genes. The cited studies make that hypothesis plausible but do not confirm it. They support the premise that accessory content relates to metabolic phenotype, but they are single-species or few-strain studies, and none uses a production fraction across genera. The hub's genus-level design, with entries ranging from 2 to 2,557 genomes, and its strain-to-genome mapping gap are not addressed by any candidate. The hub reports no result, so the test remains novel and untested. The candidates also warn that apparent gene-phenotype links can be confounded by phylogenetic background [PMID 42998248](https://pubmed.ncbi.nlm.nih.gov/42998248/), which bears on the proposed comparison. The remaining candidates, on rice OsCSLD4, Paraburkholderia dioscoreae, Bacillus altitudinis and Bifidobacterium kimbladii, do not bear on this question.

## What is available now

Pangenome context (gene clusters, conservation, functional annotations) exists for all WoM organism genera. The WoM report says this enables future genome-content to metabolite-output analyses. The report draws on the KBase Data Lakehouse collection kbase_ke_pangenome, specifically the tables pangenome and gapmind_pathways, for species clade counts and pathway predictions. [src: webofmicrobes_explorer] See [[entities/kbase-ke-pangenome]].

The pangenome context table shows how uneven the depth is. Genus-level matches can hide very different genome counts.
- Bacillus: 5 pangenome species listed, 2,557 total genomes. [src: webofmicrobes_explorer]
- Rhizobium: 5 species, 449 genomes. [src: webofmicrobes_explorer]
- Pseudomonas fluorescens: 5 species, 139 genomes. [src: webofmicrobes_explorer]
- Synechococcus: 5 species, 88 genomes. [src: webofmicrobes_explorer]
- Phenylobacterium: 5 species, 80 genomes. [src: webofmicrobes_explorer]
- Acidovorax: 5 species, 79 genomes. [src: webofmicrobes_explorer]
- Zymomonas mobilis: 1 species, 26 genomes. [src: webofmicrobes_explorer]
- Escherichia coli: 1 species, 2 genomes. [src: webofmicrobes_explorer]

## The strain-to-genome gap

Species-level matching between WoM and the pangenome requires a strain-to-genome mapping. The WoM project did not attempt it. [src: webofmicrobes_explorer] Genus-level mapping has its own cost: the NMDC validation in a separate report maps taxon columns to pangenome genera via ncbi_taxid, and the report says this may miss species-specific signals. [src: functional_dark_matter] See [[concepts/linking-isolate-and-strain-records-to-reference-genome-databases]] and [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits]].

Mapping can be complete where identifiers are shared. In the ADP1 database, all 4,891 cluster IDs (identifiers) matched pangenomes via a mapping. That mapping goes through 3 tables, and the report cautions about edge cases for clusters that split or merge between the two pangenome analyses. [src: acinetobacter_adp1_explorer] Coverage can also be partial. Only 22 of 48 organisms in the metal fitness analysis have pangenome links, and 26 lack Fitness Browser (FB)–pangenome mappings. [src: metal_fitness_atlas] A genus-level OG (ortholog group) mapping for 25 non-FB organisms gave 24 genera and 53,970 genus-OG pairs. [src: functional_dark_matter]

## Candidate phenotypes and hypotheses

The WoM report proposes a "metabolic novelty rate" as a potential phenotype for cross-referencing with pangenome gene content. It proposes testing whether organisms with higher E/(E+I) ratios, meaning more de novo production, have more open pangenomes or more accessory genes. [src: webofmicrobes_explorer] This is a proposal only. The page has no result for it.

Several results bear on what to expect:
- In FW300-N2E3, Emerged metabolites (produced de novo) showed slightly more fitness-important genes than Increased metabolites (already present but amplified), with high variance. [src: fw300_metabolic_consistency]
- The genotype-to-phenotype report concludes that gene content explains both growth and metabolite production when the method suits the sample size and biological resolution. [src: genotype_to_phenotype_enigma]
- Its prediction across 727 genomes works for binary growth on amino acids and nucleosides from KEGG ortholog (KO) content (area under curve, AUC, 0.78). It does not work for growth rate. [src: genotype_to_phenotype_enigma]
- Amino acid biosynthesis completeness depends on accessory pangenome genes for a substantial fraction of bacteria. [src: pathway_capability_dependency]
- GapMind pathway completeness shows gene presence, not expression. Transcriptomics would be needed to test whether expressed biosynthesis tracks metabolite pools more closely. [src: nmdc_community_metabolic_ecology]

## Tensions

- Openness and drivers of gene content. The pangenome_openness report found a null result and suggests that the open/closed distinction describes gene content variability but does not predict its ecological versus phylogenetic drivers. [src: pangenome_openness] Another report cites that project as finding no correlation between openness and environment or phylogeny effect sizes. [src: pathway_capability_dependency] These are different questions from the proposed link between de novo production and openness [src: webofmicrobes_explorer], so the null does not rule it out.

## Open Directions

- Build a strain-to-genome mapping for the WoM organisms, starting with Bacillus and Rhizobium, which have many genomes. This would allow species-level matching.
- Compute E/(E+I) per organism and test it against pangenome openness and accessory gene counts at genus level. Compare genera with few genomes, such as Escherichia coli with 2, against deep genera.
- Test whether Emerged metabolites are tied to accessory-cluster genes, using GapMind pathway completeness as an intermediate. Add transcriptomics where available.
- Repeat the genus-level analysis at species level on a subset, to measure how much signal genus resolution loses.
