---
type: "Concept"
description: "Covers how many candidate carbon compounds lack a linkable utilization determinant in queried resources, why they are dark, and how to prioritize them; it stops at the claim that dark means unlinked, not unknown to science."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Resource-darkness of compound catabolism

In the ENIGMA Carbon Census, most candidate carbon compounds lack a linkable utilization determinant in the queried resources. The census calls 74 of 83 compounds (89%) organism-dark, and its dark list is stratified by reason and chemical class to guide enrichment. Dark means not linkable in these resources. It does not mean unknown to science. [src: enigma_carbon_census_1] The evidence comes from one census, and the report itself flags method limits.

## Literature Context

The candidate papers show that bacterial catabolism of unusual organic compounds is often class-specific and is usually resolved compound by compound. Reviews describe dedicated pathways for halogenated organics [PMID 9891928](https://pubmed.ncbi.nlm.nih.gov/9891928/), for dimethylsulfoniopropionate [PMID 28683918](https://pubmed.ncbi.nlm.nih.gov/28683918/), and for s-triazine herbicides [PMID 32408946](https://pubmed.ncbi.nlm.nih.gov/32408946/). Rhodococcus is described as catabolically diverse, with catabolic genes believed to spread through recombination on large plasmids [PMID 29913546](https://pubmed.ncbi.nlm.nih.gov/29913546/). A review of phosphonate and ribonucleotide metabolism reports that pathways for ribosyl 1,5-bisphosphate were found experimentally or by bioinformatic analysis [PMID 30567937](https://pubmed.ncbi.nlm.nih.gov/30567937/).

Phenylpropanoid and lignin-derived aromatics are the closest match to the corpus's dark shikimate/phenylpropanoid class. Several studies resolved previously unknown pathways in single, already isolated organisms. Genome-wide screens identified genes for the β-5 linked dimer dehydrodiconiferyl alcohol in Novosphingobium aromaticivorans, and a comparative genomic analysis predicted the pathway to be common within the order Sphingomonadales [PMID 39012147](https://pubmed.ncbi.nlm.nih.gov/39012147/). A barcoded transposon library identified genes for pinoresinol catabolism in Novosphingobium rhizosphaerae LY [PMID 40990490](https://pubmed.ncbi.nlm.nih.gov/40990490/). Rhodococcus jostii RHA1 catabolism of p-methoxylated aromatics revealed previously unknown roles for known enzymes, including vanillin dehydrogenase and vanillate O-demethylase [PMID 38380926](https://pubmed.ncbi.nlm.nih.gov/38380926/). Sphingobium sp. SYK-6 handles all four β-1-type stereoisomers through multiple dehydrogenases [PMID 37184397](https://pubmed.ncbi.nlm.nih.gov/37184397/). Halomonas isolates carry β-ketoadipate pathway ring-cleaving genes, detected by PCR with degenerate primers [PMID 16329976](https://pubmed.ncbi.nlm.nih.gov/16329976/). These studies report pathway discovery in known strains by genetic screens, not anonymous community enrichment or metagenomics.

The corpus's central claim is that 74 of 83 compounds (89%) are organism-dark, meaning unlinked in the queried resources. This is consistent with the literature above. Catabolic routes for plant-derived phenylpropanoids were still being worked out recently, and the pinoresinol paper itself notes that relatively little is known about β-β-linked compounds [PMID 40990490](https://pubmed.ncbi.nlm.nih.gov/40990490/). The hub's position that dark means unlinked rather than unknown fits reviews showing class-level knowledge for other compound families. It also fits the finding that some enzymes act on several substrates and some steps have several enzymes [PMID 39012147](https://pubmed.ncbi.nlm.nih.gov/39012147/). Such redundancy and promiscuity could hide determinants from annotation-based linking.

The lignin papers support one part of the hub's prioritization: dark compounds in the shikimate/phenylpropanoid class can be resolved by genome-wide genetic screens in organisms known to grow on them. They do not test the hub's proposal to start the 29 fully orphan compounds with anonymous enrichment and metagenomics, so that proposal remains untested here. The candidates do not address the hub's necromass skew (13/24 orphan against 16/59 groundwater), the six biosynthesis-known compounds, or the zero-rescue PubMed-title screen. The hub's alkaloid and terpenoid claims also lack direct support in this set. The remaining candidates (exercise and the gut microbiome, molecular docking, lipid droplets, anaerobes in general) are not relevant.

## How dark the census is

The census reports about 89% organism-dark coverage, with 74 of 83 compounds lacking an isolate utilizer call. It builds a tier-stratified linkage from 83 named compounds through structures, pathways, ENIGMA isolate strains, GTDB phylogeny, field occurrence and global biome abundance, and it treats the Tier 0 gap as a result. A separate file holds 75 pre-I1 dark compounds. Lauric acid was later reclassified as callable, which leaves 74 dark in the master table. The report treats the dark compounds as a deliverable, not a failure of method. [src: enigma_carbon_census_1] [[entities/enigma]] is the programme behind the census.

## Why compounds are dark

The report sorts the 74 post-I1 dark compounds into four buckets by reason [src: enigma_carbon_census_1]:

| Bucket | Compounds |
|---|---|
| KEGG-linked, no reaction in any queried genome | 33 [src: enigma_carbon_census_1] |
| Fully orphan (no KEGG link) | 29 [src: enigma_carbon_census_1] |
| Biosynthesis-known, catabolism-unknown | 6 [src: enigma_carbon_census_1] |
| Only generic reactions | 6 [src: enigma_carbon_census_1] |

The six biosynthesis-known compounds are tyramine, guanidineacetic acid, cinnamic acid, caffeic acid, palmitic acid and farnesol. They have biosynthetic-direction signatures but no catabolic call. [src: enigma_carbon_census_1]

Darkness follows chemical class. Alkaloids, shikimates/phenylpropanoids, terpenoids and fatty acids dominate the dark set, as the report predicted. The report reads catabolic knowledge in the queried resources as deep for aromatics and phthalates but absent for most alkaloids and terpenoids. Darkness is nearly the same across sources: 53/59 (90%) for groundwater and 21/24 (88%) for necromass. The report concludes that it is a chemical-class property, not a sampling-source artifact. The fully orphan compounds do skew toward necromass, at 13/24 necromass versus 16/59 groundwater. [src: enigma_carbon_census_1] See [[concepts/confounding-of-compound-source-with-chemical-class]] and [[concepts/annotation-coverage-bias-in-chemical-class-callability]].

## Dark means unlinked, not unknown

Class-level catabolic literature exists for monoterpenes and for alkaloids such as nicotine. The census's literature-rescue step (NB02b) found zero rescues. It used only a PubMed-title screen, which the report calls a method floor and not evidence of absence. The report expects a PaperBLAST or abstract-level pass to reclassify part of the dark set. [src: enigma_carbon_census_1] Other reports show similar coverage limits. Only 19% of SwissProt is in PaperBLAST, so curated knowledge exists that PaperBLAST cannot connect. [src: paperblast_explorer] GapMind's 62 carbon pathways miss genus-specific aromatic degradation in *P. putida*. [src: pseudomonas_carbon_ecology] Elsewhere, GapMind covers about 80 carbon and amino acid pathways, which leaves many gapfilled reactions outside its scope. [src: annotation_gap_discovery] See [[concepts/literature-coverage-bias-and-text-mining-limits]] and [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

## Linking depends on identifiers and scope

Linking itself can fail for reasons other than biology. In Web of Microbes, 69 of 257 identified compounds (26.8%) have definitive ModelSEED links by exact name match. [src: webofmicrobes_explorer] In the FW300-N2E3 comparison, low matching rates reflect nomenclature and scope differences. Many metabolites, such as N-acetylated amino acids and nucleotide derivatives, were not tested in the Fitness Browser (FB), BacDive or GapMind. [src: fw300_metabolic_consistency] The ADP1 database, by contrast, matched all 230 compounds to biochemistry (100%). [src: acinetobacter_adp1_explorer] In another report, manual mapping of 109 FB carbon sources to compound IDs could produce spurious false negatives if it contained errors. [src: annotation_gap_discovery] See [[concepts/compound-identifier-ambiguity-in-linking-metabolites-to-metabolic-models]].

## Prioritizing dark compounds

The report ranks the 74 dark compounds as discovery-mode enrichment targets by why they are dark. For the hardest 29 fully orphan compounds, especially the necromass-heavy alkaloids and terpenoids, it recommends anonymous community enrichment plus metagenomics. For the six biosynthesis-known compounds, it recommends a MIBiG/biosynthetic-literature consult before wet-lab work. MIBiG was not queried in the KBase Data Lakehouse. It also proposes targeted PaperBLAST/PubMed mining for alkaloid and terpenoid catabolic enzymes, searched back into the genomes. This could make some dark compounds callable without new experiments. For the remaining 75 compounds, the report's H4 hypothesis is null, because they are Tier 0 with no isolate-level placement. [src: enigma_carbon_census_1]

## Open Directions

- Run a PaperBLAST and abstract-level literature pass on the alkaloid and terpenoid dark compounds. This would test how many of the 74 move from dark to callable, and it closes the title-only screen gap.
- Query MIBiG for the six biosynthesis-known compounds. This would show whether catabolic routes are documented before any enrichment is committed.
- Re-run the dark call with audited compound mappings and added pathway coverage. This would separate identifier and scope failures from real absence of determinants.
- Start anonymous enrichment and metagenomics on a few necromass-heavy fully orphan compounds. This would test whether the hardest bucket yields determinants at all.
