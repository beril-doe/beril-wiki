---
type: "Concept"
description: "How incomplete name-based matching, uneven phenotype coverage and small validation sets limit phenotype–genome inference."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pitfalls.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Coverage and bias in linking strain phenotype databases to pangenomes

Incomplete name-based matching, uneven phenotype coverage and small validation sets limit inference from strain phenotype databases to pangenomes. Across the cited reports, name matching links well under half of BacDive strains, coverage differs widely between phenotypes, and direct validation sets are too small for firm conclusions. [src: bacdive_metal_validation, bacdive_phenotype_metal_tolerance] Most evidence comes from two BacDive projects and the pitfalls digest, so the pattern is consistent but not independently replicated. Related background is in [[entities/bacdive]] and [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]].

## Incomplete name-based matching

Species-name matching links well under half of BacDive strains to pangenome species. One report links 42,227 of 97,334 BacDive strains (43.4%) to metal tolerance scores across 6,426 unique GTDB species. [src: bacdive_metal_validation] The pitfalls digest of that project says direct species-name matching captures 34.5% of strains and that stripping GTDB suffixes adds 8.9% for 43.4% total. The same digest says the remaining 56.6% are different species concepts or genera absent from GTDB r214. [src: pitfalls]

The cause is taxonomic mismatch. GTDB adds suffixes such as `_A` and `_B` and genus splits, and it defines species differently from the LPSN/DSMZ taxonomy that BacDive uses. [src: pitfalls]

A second project reports a lower figure on a different basis. Its bridge holds 97,334 strains, of which 37,368 (38.4%) match a pangenome and a metal score, covering 5,647 unique GTDB species. It states that this is 5,647/27,702 GTDB species and that matching by GCA accession could recover more links but was not implemented. The report suggests such matching could recover 10–30% more species. [src: bacdive_phenotype_metal_tolerance] The two projects give 43.4% and 38.4%, and each report states its own figure. [src: bacdive_metal_validation, bacdive_phenotype_metal_tolerance]

> **Erratum.** The report gives 38.4% for two different denominators. 37,368 of 97,334 matched strains is 38.4%; 5,647 of 27,702 GTDB species, the figure this sentence uses, is about one fifth, roughly half what the percentage suggests. [src: bacdive_phenotype_metal_tolerance]

By contrast, a connection scan in the ADP1 explorer matched all 13 ADP1 database genome IDs (identifiers) to pangenomes, a 100% match. [src: acinetobacter_adp1_explorer] That is a small set of genome identifiers, not name matching across a large database.

Name collisions add a further hazard. One report calls strain-name collisions a systematic integration hazard for projects that link field isolates to reference databases by short strain identifiers. It says the pitfall affects any project linking ENIGMA strains to the pangenome by name. [src: genotype_to_phenotype_enigma] Species-level matching of Web of Microbes (WoM) organisms to the pangenome would need strain-to-genome mapping, which that project did not attempt. [src: webofmicrobes_explorer]

Other coverage losses come from the pangenome itself. In one analysis, *Escherichia coli* was excluded because its main clade was absent from the pangenome (too many genomes). Keio (E. coli BW25113) mapped to the small `s__Escherichia_coli_E` clade at only 26.1% coverage. [src: conservation_vs_fitness]

## Uneven phenotype coverage

Coverage differs widely between phenotypes, and matching removes roughly half of the strains or more for each one. [src: bacdive_phenotype_metal_tolerance] The counts do not fall in a steady sequence. For example, nitrate reduction and urease have more strains than motility or Gram stain. The table gives BacDive strains, matched strains, and species with a metal score.

| Phenotype | BacDive strains | Matched strains | Species with metal score | Claim |
|---|---|---|---|---|
| Isolation source | 43,378 | 22,581 | 4,531 | [src: bacdive_phenotype_metal_tolerance] |
| Metabolite breadth | 29,784 | 16,454 | 3,930 | [src: bacdive_phenotype_metal_tolerance] |
| Enzyme breadth | 28,836 | 16,005 | 3,746 | [src: bacdive_phenotype_metal_tolerance] |
| Oxygen tolerance | 23,252 | 11,708 | 3,751 | [src: bacdive_phenotype_metal_tolerance] |
| Gram stain | 15,194 | 7,411 | 3,272 | [src: bacdive_phenotype_metal_tolerance] |
| Motility | 13,759 | 6,474 | 3,138 | [src: bacdive_phenotype_metal_tolerance] |
| Nitrate reduction | 20,726 | 11,357 | 3,088 | [src: bacdive_phenotype_metal_tolerance] |
| Urease | 24,438 | 14,343 | 3,035 | [src: bacdive_phenotype_metal_tolerance] |
| Catalase | 15,295 | 7,876 | 2,930 | [src: bacdive_phenotype_metal_tolerance] |
| Oxidase | 7,813 | 5,014 | 1,799 | [src: bacdive_phenotype_metal_tolerance] |
| H₂S production | 5,254 | 2,611 | 880 | [src: bacdive_phenotype_metal_tolerance] |
| Acetate utilization | 1,980 | 475 | 422 | [src: bacdive_phenotype_metal_tolerance] |

Per-feature coverage is also saved as a 13-row file running from strains through matched strains to species. [src: bacdive_phenotype_metal_tolerance]

Testing is biased. Well-studied organisms such as Pseudomonas and E. coli have many phenotype tests, and poorly studied species have sparse data. [src: bacdive_phenotype_metal_tolerance] Compound coverage is similarly thin: it varies from 1 to 51 strains under per-strain consensus, and raw records can be higher because of duplicate entries per strain. [src: fw300_metabolic_consistency] BacDive has no lanthanide/methanol coverage in `metabolite_utilization`. [src: lanthanide_methylotrophy_atlas]

Coverage is uneven in fitness data too. In the Pan-Bacterial Metal Fitness Atlas, cobalt and nickel were tested in 27 organisms, but uranium, chromium, mercury, cadmium, selenium and manganese in only 1–2 organisms. Cross-species patterns for rare metals therefore reflect DvH and psRCH2 biology. [src: metal_fitness_atlas]

The metal-tolerance analysis uses only measured phenotype values. The report suggests that adding BacDive's ML-predicted Gram stain, motility and oxygen tolerance could increase coverage substantially. It adds that this would introduce model-dependent bias. A proposed per-metal phenotype analysis would need per-metal scores for the 27K species. [src: bacdive_phenotype_metal_tolerance]

## Small validation sets

Validation sets shrink to a handful of records after matching, so the tests lack power. [src: bacdive_metal_validation, bacdive_phenotype_metal_tolerance, pitfalls]

- Only 24 BacDive metal utilization records (iron, manganese, arsenate, chromate, cobalt, zinc) matched strains with metal tolerance scores. [src: bacdive_metal_validation]
- With 8 positive and 16 negative results, the comparison is underpowered (Mann-Whitney p=0.14, d=-0.57). [src: bacdive_metal_validation] The [[entities/mann-whitney-u-test]] is the test used.
- Positive utilizers had lower metal scores. The report calls this surprising and not significant, and says it should not be over-interpreted. [src: bacdive_metal_validation]
- The report calls the validation inconclusive, because 24 records are too few for reliable statistics. [src: bacdive_metal_validation]
- BacDive has 31 strains tagged cat3=#Heavy metal contamination, but only 10 match pangenome species with metal tolerance scores. [src: pitfalls]
- Twelve Fitness Browser organisms match BacDive by taxonomy ID, representing 6 unique species: Cupriavidus basilensis, Methanococcus maripaludis, Ralstonia solanacearum, Pseudomonas simiae, Azospirillum brasilense and Pseudomonas fluorescens. [src: bacdive_phenotype_metal_tolerance]
- The report calls this 12-organism direct validation underpowered. [src: bacdive_phenotype_metal_tolerance] All Gram-typed organisms are Gram-negative, which precludes within-set testing of H1a. [src: bacdive_phenotype_metal_tolerance]

The pitfalls digest draws the lesson that research plans should not assume the full BacDive category size survives matching. It recommends computing post-matching sample sizes and power before interpreting results. [src: pitfalls]

## Open Directions

- Implement GCA accession matching between BacDive and the pangenome and measure how many species it adds beyond the 38.4% name-based bridge. This would test the suggested 10–30% gain.
- Recompute power for each phenotype using the post-matching counts in the coverage table. This would show which hypotheses are testable before any analysis is run.
- Compare analyses with and without BacDive's ML-predicted phenotypes. This would size the coverage gain against the model-dependent bias.
- Build strain-to-genome mappings for Web of Microbes organisms so species-level matching becomes possible.
- Find validation organisms that include Gram-positive strains, so the Gram-stain association can be tested within the matched set.
