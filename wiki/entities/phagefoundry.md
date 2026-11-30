---
type: "Dataset"
description: "DOE BRaVE PhageFoundry host-specific genome browsers and strain models for phage–host work, including the Acinetobacter genome browser."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/berdl_data_atlas__REPORT.md", "summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pitfalls.md", "summaries/snipe_defense_system__REPORT.md"]
aliases: ["Phage Foundry", "PhageFoundry Acinetobacter genome browser", "phagefoundry", "phagefoundry_acinetobacter_genome_browser", "phagefoundry_strain_modelling"]
---
# PhageFoundry

PhageFoundry (DOE BRaVE Phage Foundry) supplies host-specific genome browsers and strain models for phage–host work in the KBase Data Lakehouse. [src: berdl_data_atlas] In one analysis project, its E. coli strain-modelling database was the definitive dataset for designing an adherent-invasive Escherichia coli (AIEC) phage cocktail. [src: ibd_phage_targeting] The tenant splits into GenomeDepot annotation browsers and a separate strain-modelling database. Exploring only the GenomeDepot databases is a documented pitfall, because it can wrongly suggest PhageFoundry has no experimental data. [src: pitfalls]

## Key facts

- The collections are the Acinetobacter, Klebsiella, Pseudomonas aeruginosa and Pseudomonas viridiflava browsers, ecoliphagesgenomedepot, and strain_modelling. [src: berdl_data_atlas]
- Funding: user-confirmed corrections assign phagefoundry to DOE BRaVE, replacing an initial "likely" Defense/HHS inference. [src: berdl_data_atlas] An earlier topic-map statement still describes Defense / HHS as mono-topic, represented by PhageFoundry in mobile_phage. [src: berdl_data_atlas]
- PhageFoundry holds 14% of Lakehouse tables and appears in 5 audited BERIL projects. [src: berdl_data_atlas] It owns 96 % of the mobile_phage topic. [src: berdl_data_atlas] The phagefoundry tenant is mono-topic. [src: berdl_data_atlas]
- It contains 933,103 strain-modelling gene records. [src: berdl_data_atlas] The inventory lists ~1,950 host genomes across 5 host species. [src: berdl_data_atlas]
- The discoveries digest says the tenant has 7 databases, not the 5 documented. [src: discoveries] It also notes the omitted phagefoundry_ecoliphages_genomedepot, with a duplicate _genomedepot variant, holds E. coli phage genomes relevant to targeting AIEC. [src: discoveries]
- The pitfalls digest lists five databases: phagefoundry_acinetobacter_genome_browser, phagefoundry_klebsiella_genome_browser_genomedepot, phagefoundry_paeruginosa_genome_browser, phagefoundry_pviridiflava_genome_browser and phagefoundry_strain_modelling. The four browsers share the GenomeDepot schema, and strain_modelling is separate with an unknown schema. [src: pitfalls]
- For phage and mobile genetic element (MGE) questions, the atlas recommends the per-host catalogs, joined to host genomes on ncbi_taxon_id. [src: berdl_data_atlas]
- The Acinetobacter genome browser has 37 tables. The ADP1 exploration identified it but did not query it deeply. [src: acinetobacter_adp1_explorer] That report proposes cross-referencing it with phage susceptibility data. [src: acinetobacter_adp1_explorer]

## Database types and access pitfalls

GenomeDepot browser databases follow the pattern phagefoundry_{species}_genome_browser_genomedepot. They hold genome annotations only (eggNOG, COG, Pfam) in browser_* tables, with 10+ tables each. [src: pitfalls] The snipe_defense_system report describes the four species-specific browsers as Acinetobacter, Klebsiella, P. aeruginosa and P. viridiflava. That report also says PhageFoundry is GenomeDepot format with no fitness/TnSeq tables, so it had no Klebsiella-specific SNIPE or ManYZ fitness data. The same report found ManYZ annotations in Klebsiella: 28 ManZ proteins and 4,619 PTS_EIIC Pfam hits. [src: snipe_defense_system]

The strain-modelling database holds experimental phage-host interaction data and an ML model across 18 tables, including organism, interaction and feature. [src: pitfalls] The snipe_defense_system report notes the database had been overlooked as "timed out during discovery". [src: snipe_defense_system] The pitfalls report recommends checking all databases sharing a project prefix. [src: pitfalls]

- The strainmodelling_gene table has 933K genes but only locus_tag and protein_seq columns, so genes cannot be searched by name. [src: pitfalls]
- The strainmodelling_feature and strainmodelling_protein_family tables link gene clusters to ML features with SHAP importance scores, and serve as a workaround. [src: pitfalls]
- Cross-species browser queries need the same SQL (structured query language) run once per database, because no unified table exists. [src: pitfalls]
- Rarely accessed databases, including phagefoundry_strain_modelling, need Spark warm-up time. The /count endpoint often returns correct results, while /query and /sample return 0 rows or empty results. [src: pitfalls]

## Defense-term search in the genome browsers

The snipe_defense_system report searched defense-related terms in browser_eggnog_description tables across the four species. It also queried browser_eggnog_description and browser_annotation for ManYZ-related terms and Pfam domains. Hit counts per species are below, and the hits are written to phagefoundry_defense_hits.csv. [src: snipe_defense_system]

| Species | DUF4041 | GIY-YIG | Nuclease | Restriction | Abortive infection |
|---|---|---|---|---|---|
| Klebsiella | 1 | 1 | 98 | 42 | 2 [src: snipe_defense_system] |
| Acinetobacter | 0 | 3 | 91 | 33 | 2 [src: snipe_defense_system] |
| P. aeruginosa | 0 | 2 | 125 | 54 | 2 [src: snipe_defense_system] |
| P. viridiflava | 0 | 0 | 90 | 41 | 1 [src: snipe_defense_system] |

## Strain-modelling data

phagefoundry_strain_modelling is separate from the GenomeDepot annotation browsers. It holds experimental data from Gaborieau et al. 2024: 188 Escherichia coli strains × 96 phages = 17,672 binary infection outcomes. It also holds an ML model (AUC=0.883, area under curve) with SHAP (Shapley additive explanations) importances for 1,582 gene cluster features. [src: discoveries] The snipe_defense_system report gives the same dataset as 188 strains from the ECOR, NILS and clinical/environmental collections and 96 phages (41 Podoviridae, 32 Myoviridae, 23 Siphoviridae). It reports model accuracy of 84.3% on 1,582 gene cluster presence/absence features. It reports an overall infection rate of 22%, with 3,929 positive and 13,743 negative outcomes. That report used the strainmodelling_interaction, strainmodelling_organism, strainmodelling_organism_metadata and strainmodelling_experiment_metric tables. [src: snipe_defense_system]

The ibd_phage_targeting report describes the same matrix as 3,929 susceptible and 13,743 resistant pairs, a 22 % susceptibility rate. It calls this the definitive E. coli AIEC phage-cocktail design dataset for that project. Its NB13 notebook used the data for strain-level cocktail design. [src: ibd_phage_targeting]

## Cocktail design results (NB13)

Greedy minimum-set-cover looked for the smallest cocktail covering a given share of the 188 strains. Coverage rose quickly with the first few phages: [src: ibd_phage_targeting]

| Target | Phages | Coverage | Added phages |
|---|---|---|---|
| ≥50 % | 1 | 63.8 % | DIJ07_P2 (Phapecoctavirus) [src: ibd_phage_targeting] |
| ≥75 % | 2 | 81.4 % | + LF73_P1 (Tequatrovirus) [src: ibd_phage_targeting] |
| ≥90 % | 4 | 92.6 % | + AL505_Ev3 + 55989_P2 [src: ibd_phage_targeting] |
| ≥95 % | 5 | 94.7 % | + LF110_P2 [src: ibd_phage_targeting] |
| ≥99 % | 8 | 98.4 % | + NIC06_P2 + LF73_P4 + BCH953_P4 [src: ibd_phage_targeting] |

DIJ07_P2 alone lyses 63.8 % of strains. The report recommends the 5-phage set as a Tier-1 cocktail. It recommends the 8-phage set as an extended cocktail, comparable in size to EcoActive. The report also calls the 5-phage set comparable to the EcoActive 7-phage clinical-trial cocktail. It concludes the matrix is sufficient for a 5-phage AIEC cocktail at 95 % strain coverage. [src: ibd_phage_targeting]

### Host phylogroups

Phage host range by isolation-host phylogroup (median and maximum share of strains lysed):

| Phylogroup | Phages | Median | Max | Label |
|---|---|---|---|---|
| B2 | 50 | 21.3 % | 63.3 % | primary AIEC [src: ibd_phage_targeting] |
| D | 15 | 13.8 % | 63.8 % | secondary AIEC [src: ibd_phage_targeting] |
| A | 10 | 16.5 % | 39.4 % | predominantly commensal [src: ibd_phage_targeting] |
| B1 | 9 | 20.2 % | 50.5 % | predominantly commensal [src: ibd_phage_targeting] |
| Other (C/0/G) | 10 | varied | varied | rare [src: ibd_phage_targeting] |

The report states that 65 of 94 phages (69 %) were isolated against B2/D hosts, predominantly AIEC per Dogan 2014/Dubinsky 2022. Top phages include those isolated against the canonical AIEC reference strains LF82, LF73 and 536. Broad phages include LF82_P8 (60.1 %, Mosigvirus), isolated against the AIEC reference LF82. LF73_P1 has 62.8 % host range, and its host LF73 is a CD-associated AIEC strain. E. coli 536, host of phages 536_P7 / 536_P9, is a UPEC/B2 archetype. [src: ibd_phage_targeting]

PhageFoundry holds research and clinical isolates with experimental susceptibility. HMP2 viromics holds natural phages from patient stool. The report calls them complementary and uses PhageFoundry as the primary cocktail-design source. Together with curated literature, they form the report's three phage-evidence layers. [src: ibd_phage_targeting]

## Coverage of other gut species

Three other gut species fall outside the PhageFoundry collection in the ibd_phage_targeting report:

- Mediterraneibacter gnavus has 6 temperate siphoviruses, is absent from the collection, has weak in-vivo signal, and is classed as limited, so alternatives are needed. [src: ibd_phage_targeting]
- Hungatella hathewayi has no known phages, is absent from the collection and shows no detectable in-vivo phage correlation. It is an external-database query priority. [src: ibd_phage_targeting]
- Flavonifractor plautii is absent from literature curation and the collection, and shows no detectable in-vivo phage correlation. The report prefers alternatives because it also has the highest bile-acid-coupling cost. [src: ibd_phage_targeting]

## Limits

- PhageFoundry has no explicit AIEC-versus-commensal annotation. The 188 strains include LF82, LF73, 536, NIC06 and BCH953 as named isolation hosts, but accurate AIEC coverage needs a literature cross-reference. [src: ibd_phage_targeting]
- The susceptibility matrix is binary, with no titer or burst size. Dosing also depends on burst size, receptor binding kinetics and gastric survival, which the project left out of scope. [src: ibd_phage_targeting]
- 26 strains (14 %) are resistant at ≤5 % susceptibility and are escape candidates. [src: ibd_phage_targeting] Their clinical significance needs an AIEC pks-island cross-reference. [src: ibd_phage_targeting]
- The other 5 actionable Tier-A species are absent from phagefoundry_strain_modelling. Their phage availability rests on literature curation alone. [src: ibd_phage_targeting]
- The report queued phagefoundry_strain_modelling, phagefoundry_ecoliphages_genomedepot and phagefoundry_klebsiella_* for further phage-host matrices. [src: ibd_phage_targeting] It also proposes matching targets to PhageFoundry and external phage databases. It cites Galtier 2017 as phage-therapy precedent for AIEC E. coli. [src: ibd_phage_targeting]

## Use across projects

DOE BRaVE (PhageFoundry) and ARPA-H (PROTECT) each appear in fewer than 8 projects despite spanning relevant topics. The enigma ↔ phagefoundry bridge, with 11 keys, had zero realized use at audit time. [src: berdl_data_atlas] See [[concepts/realized-versus-theoretical-cross-collection-data-reuse]] and [[entities/escherichia-coli]].

## Outputs of NB13

- nb13_phage_host_range.tsv lists 96 phages with host-range percentage, Family, Genus and Phage_host_phylo. [src: ibd_phage_targeting]
- nb13_strain_phage_susceptibility.tsv lists 188 strains with phage_susceptibility_pct. [src: ibd_phage_targeting]
- nb13_phagefoundry_cocktail_verdict.json holds a formal verdict and cocktails at 50/75/90/95/99 % coverage. [src: ibd_phage_targeting]
- nb13_ecoli_strain_modelling.tsv has 17,672 rows of susceptibility pairs (Gaborieau 2025). [src: ibd_phage_targeting]
- The NB13 layer is 96 phages × 188 strains × 17,672 pairs. [src: ibd_phage_targeting]
