---
type: "Concept"
description: "Whether plant-growth-promoting (PGP) genes such as pqqC, acdS, hcnC, ipdC and nifH co-occur across species, forming modules or separate ecological guilds; stops at gene-level presence/absence, not physical linkage."
sources: ["summaries/discoveries.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Co-occurrence of plant-growth-promoting genes and trait guilds

Across GTDB species and in a dedicated pangenome survey, plant-growth-promoting (PGP) genes do not co-occur at random. pqqC and acdS form a tight module, and nifH sits in a separate guild. The evidence is presence/absence at the gene level, so it says nothing about physical linkage. The pqqC–acdS result is reported in both a digest and the project report, and the digest restates the project's result, so I count them as one account. [src: discoveries, pgp_pangenome_ecology]

## Literature Context

The candidate papers are mostly culture-based screens of rhizobacteria, and they give the field context for the hub's gene-level question. A review describes PGPR as using many mechanisms, including phosphate solubilization, siderophore production, biological nitrogen fixation, ACC deaminase production and phytohormone production [PMID 22805914](https://pubmed.ncbi.nlm.nih.gov/22805914/). Several isolate studies report these traits together in single strains. In one study, 13 nitrogen-fixing strains from 11 genera were all positive for ACC deaminase and IAA (indole-3-acetic acid) production. Each strain had at least four PGP properties besides nitrogen fixation [PMID 23553337](https://pubmed.ncbi.nlm.nih.gov/23553337/). Isolates from wheat, coffee, quinoa, durum wheat and barley rhizospheres likewise combined ACC deaminase with phosphate solubilization, IAA, siderophore production or nitrogen fixation [PMID 42924626](https://pubmed.ncbi.nlm.nih.gov/42924626/), [PMID 40219151](https://pubmed.ncbi.nlm.nih.gov/40219151/), [PMID 40197892](https://pubmed.ncbi.nlm.nih.gov/40197892/), [PMID 32574514](https://pubmed.ncbi.nlm.nih.gov/32574514/), [PMID 31396175](https://pubmed.ncbi.nlm.nih.gov/31396175/), [PMID 32849698](https://pubmed.ncbi.nlm.nih.gov/32849698/). Azospirillum brasilense EMCC1454 showed nitrogen fixation, phosphate solubilization, siderophore, ACC deaminase and IAA activities together [PMID 37299089](https://pubmed.ncbi.nlm.nih.gov/37299089/). A phytase screen of 73 isolates found that Pseudomonas had the most isolates (36) and the highest average phytase activity. It also showed multiple PGP traits [PMID 36687657](https://pubmed.ncbi.nlm.nih.gov/36687657/).

These studies are phenotypic. Most select isolates for ACC deaminase or for several PGP traits, and they test few strains. One quinoa screen is a partial exception: only three of 51 strains (6%) showed PGP activities including IAA production, phosphate solubilization, growth in nitrogen-free medium and ACC deaminase production at 6 and 15 °C [PMID 32574514](https://pubmed.ncbi.nlm.nih.gov/32574514/). None of these papers tests co-occurrence statistically across species, and none measures gene presence or absence.

The corpus's pqqC–acdS module (OR = 7.24, n = 286 species, q = 1.2e-83) is consistent with the repeated finding that phosphate solubilization and ACC deaminase appear together in effective isolates. The candidate papers do not quantify that pairing, so the pangenome-scale estimate extends the literature rather than replicating it. The hcnC and ipdC links to pqqC are also not addressed by the candidates. One study found hydrocyanic acid production negative in all 13 nitrogen-fixing strains [PMID 23553337](https://pubmed.ncbi.nlm.nih.gov/23553337/). That fits the corpus's negative nifH–hcnC association (OR = 0.23), but it is a small phenotypic observation and does not confirm it.

The corpus's nifH guild is in some tension with the isolate literature. Several studies report nitrogen fixation alongside ACC deaminase and phosphate solubilization in the same strains [PMID 23553337](https://pubmed.ncbi.nlm.nih.gov/23553337/), [PMID 37299089](https://pubmed.ncbi.nlm.nih.gov/37299089/). The corpus reports nifH as negatively associated with pqqC (OR = 0.57), though nifH + pqqC is still the second most common multi-trait genotype (n = 225). These views can coexist if multi-trait diazotrophs are a minority of lineages. The candidate papers do not test that explanation. The physical linkage of pqqC and acdS remains untested in both the corpus and the literature.

## The pqqC–acdS module

The strongest positive focal association was pqqC × acdS (OR = 7.24, n = 286 co-occurring species, q = 1.2e-83). OR is an odds ratio. [src: pgp_pangenome_ecology] The digest states the same OR across 27K GTDB species and calls it far stronger than any other PGP gene pair. [src: discoveries] The report calls this module tightly co-selected and the basis of the "canonical" PGPB phenotype in agricultural inoculants. It says the result matches curated inoculant collections (Glick 2014; Vejan et al. 2016) and is shown at pangenome scale for the first time. pqqC + acdS is the most common multi-trait genotype (n = 153). Only 157 species (1.4%) carry ≥3 focal traits. [src: pgp_pangenome_ecology]

Overall, 8 of 10 focal-gene pairs were significant after Benjamini-Hochberg false discovery rate (BH-FDR) correction, among 11,272 species with at least one PGP gene. Five pairs were positive and three negative. [src: pgp_pangenome_ecology]

## A wider rhizosphere module

pqqC also co-occurred with hcnC (OR = 1.91) and ipdC (OR = 1.55). The report calls this a coherent "rhizosphere effectiveness" module. It suggests the hcnA–hcnC operon belongs to the rhizosphere niche toolkit. [src: pgp_pangenome_ecology] These ORs are far smaller than the pqqC–acdS value. See [[concepts/environmental-enrichment-of-plant-growth-promoting-genes-in-soil-and-rhizosphere]] for the environmental side. The digest also reports that the trp→ipdC coupling (OR = 2.81) holds in non-soil species but reverses in soil species. It suggests soil PGPB acquire tryptophan from root exudates. [src: discoveries]

## nifH as a separate guild

nifH was negatively associated with hcnC (OR = 0.23, q = 5.8e-29) and with pqqC (OR = 0.57, q = 2.9e-19). It showed no significant association with ipdC (OR = 1.13, q = 0.54). [src: pgp_pangenome_ecology] The digest says nifH is depleted in soil relative to aquatic environments. [src: discoveries] The report interprets diazotrophs as an ecologically separate guild, with the classical PGPB suite mainly non-diazotrophic. The separation is not absolute: nifH + pqqC (n = 225) occurs in some generalist lineages despite the negative overall association. [src: pgp_pangenome_ecology] See [[entities/bacterial-nitrogen-fixation-nif-genes]].

## Caveats

- Presence/absence is called at gene level. In a related atlas, xoxF and PQQ calls were not screened for pseudogenes, truncated ORFs or assembly fragmentation. [src: lanthanide_methylotrophy_atlas]
- Species commonly carry both PGP and pathogenic markers (65–85% per compartment). Presence does not confirm expression, and validation is needed to separate lifestyle flexibility from annotation artifacts such as type VI secretion system (T6SS) competition. [src: plant_microbiome_ecotypes]
- In a refined-cohort re-test of 69 NMDC co-occurring genera, 0 were PGP-dominant, 3 pathogen-dominant and 66 dual-or-mixed. [src: plant_microbiome_ecotypes] Another report lists PGP plus secretion-system co-occurrence as a dual-nature item with medium confidence. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

## Proposed follow-up in the source report

The pgp_pangenome_ecology report proposes four follow-ups. It would test whether pqqC and acdS share a chromosomal locus or occupy separate loci. It would compare marine and aquatic diazotrophs (cyanobacteria, Azotobacter) with legume-symbiotic rhizobia and free-living soil diazotrophs. It calls for a study of hcnA–C phylogeny and biocontrol phenotypes. It would cross-reference pqqC + acdS + hcnC species with commercial inoculant strains. [src: pgp_pangenome_ecology]

## Open Directions

- Test whether pqqC and acdS sit in the same genomic island or operon, or at separate loci. This would separate operon linkage from independent co-selection.
- Compare marine and aquatic diazotrophs with legume-symbiotic rhizobia and free-living soil diazotrophs in genome structure and PGP trait co-occurrence, to probe the nifH guild.
- Study hcnA–C phylogeny and its co-occurrence with biocontrol phenotypes.
- Cross-reference species with pqqC + acdS + hcnC against commercial inoculant strains to see whether the signature predicts efficacy.
