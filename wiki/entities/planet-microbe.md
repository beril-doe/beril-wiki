---
type: "Dataset"
description: "NSF open-ocean sample collection held as planetmicrobe_planetmicrobe."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/pitfalls.md"]
aliases: ["planetmicrobe", "planetmicrobe_planetmicrobe"]
---
# Planet Microbe

Planet Microbe (also planetmicrobe, planetmicrobe_planetmicrobe) is the NSF open-ocean sample collection held in the KBase Data Lakehouse. It is small in table count but unique in sample provenance. [src: berdl_data_atlas] Evidence comes from the data atlas report, the ENIGMA carbon census and the pitfalls digest.

## Key facts

- The Planet Microbe collection contributes 3.5% of the KBase Data Lakehouse tables. [src: berdl_data_atlas]
- The inventory lists 2,371 Planet Microbe samples. [src: berdl_data_atlas]
- The `sample` table of `planetmicrobe_planetmicrobe` supplies the samples. [src: berdl_data_atlas]
- The data atlas report calls Planet Microbe, NETL and USGS narrow in topic but unique in sample types. [src: berdl_data_atlas]
- The same report proposes them as external validation sets for DOE-BER-anchored analyses. It gives their open-ocean and produced-water sample provenance as the reason. [src: berdl_data_atlas]
- See [[summaries/berdl_data_atlas__REPORT]] and [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform]].

## Use in the ENIGMA carbon census

The census placed implicated utilizer genera across global environments. It used NMDC (`kbase.nmdc_arkin`) for terrestrial and freshwater sites and Planet Microbe as the marine contrast. See [[entities/nmdc-integrated-collections]]. It drew on the `run_to_taxonomy`, `taxonomy`, and `run`/`experiment`/`sample`/`project`/`campaign` tables. [src: enigma_carbon_census_1]

The headline table reports 302 Planet Microbe runs and 68 of 68 genera positive. All 68 listed genera show positive abundance, but the marine atlas is mostly a negative biome contrast. Terrestrial and freshwater genera sit at ~1e-3 to 1e-4 in open ocean. [src: enigma_carbon_census_1]

Genuine marine members are the exception. [src: enigma_carbon_census_1]

- Alteromonas: abundance 0.048 in 240/302 runs, prevalence 0.79. [src: enigma_carbon_census_1]
- Pseudomonas (cosmopolitan): abundance 0.011. [src: enigma_carbon_census_1] See [[entities/pseudomonas]].
- Sphingomonas: abundance 0.0063. [src: enigma_carbon_census_1] See [[entities/sphingomonas]].

The report limits this arm. It has 302 runs, presence and abundance only, and no gene information. It is suitable only as a negative biome contrast. [src: enigma_carbon_census_1] See [[concepts/biome-abundance-atlases-as-a-proxy-for-catabolic-potential]] and [[summaries/enigma_carbon_census_1__REPORT]].

## Pitfalls

### Species-level taxonomy

Planet Microbe `taxonomy.name` is species-level, as is NMDC covstats. Genus-level abundance claims need species-to-genus aggregation first. [src: enigma_carbon_census_1, pitfalls] Any project doing genus-level abundance over `covstats_taxonomy_rollup` or Planet Microbe `run_to_taxonomy` needs this rollup. [src: enigma_carbon_census_1]

Filtering on a bare genus name matches only near-zero rows that carry the genus rank as a literal name. It does not sum the species in the genus. This bug first showed 0/68 marine genera in `enigma_carbon_census_1`. The genera were not absent. The filter matched genus-rank reference rows instead of aggregating species. [src: enigma_carbon_census_1, pitfalls] See [[summaries/pitfalls]].

### Empty tables and the raw mirror

In `planetmicrobe_planetmicrobe` and `planetmicrobe_planetmicrobe_raw`, the `project` and `library` tables are empty (count=0). Joins through them return nothing. The `_raw` database mirrors the curated one structurally, so each query should pick one explicitly. [src: pitfalls]
