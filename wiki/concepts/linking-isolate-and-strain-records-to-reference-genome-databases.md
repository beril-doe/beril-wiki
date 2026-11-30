---
type: "Concept"
description: "How strain and species names are matched to GTDB pangenome genomes, including coverage, losses, false matches from short or ambiguous names, and repairs; stops at downstream biological interpretation."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Linking isolate and strain records to reference genome databases

Name-based matching of BacDive strains to GTDB pangenome species is lossy, and short strain names can produce false matches. [src: bacdive_metal_validation, genotype_to_phenotype_enigma] For the ADP1 database, all 13 genome IDs matched pangenomes, and all 4,891 cluster IDs matched via a mapping. [src: acinetobacter_adp1_explorer] Each repair named below is a report recommendation or a single-project fix.

## Coverage when keys are clean

The Acinetobacter ADP1 database linked completely to the pangenomes. All 13 genome IDs (identifiers) matched, a 100% match. All 4,891 cluster IDs matched via a mapping, also 100%. [src: acinetobacter_adp1_explorer] After a prefix correction, 1306/1306 genomes matched in the plant microbiome project (previously 0), which recovered 599 plant-associated genomes across 5 tested species. [src: plant_microbiome_ecotypes] See [[concepts/join-key-validity-and-identifier-format-mismatches]] for the wider pattern.

## BacDive species-name matching

Species-name bridges link fewer than half of BacDive strains, and the reports give somewhat different figures. The bacdive_metal_validation bridge linked 42,227 of 97,334 strains (43.4%) to metal tolerance scores across 6,426 unique GTDB species. [src: bacdive_metal_validation, discoveries] Of these, 25,089 have isolation source metadata. Exact species-name agreement gave 33,535 strains (34.5%). Stripping the GTDB suffix added 8,692 strains (8.9%), for example BacDive "Pseudomonas fluorescens" matched to GTDB "Pseudomonas fluorescens A". [src: bacdive_metal_validation] The bacdive_phenotype_metal_tolerance report separately gives 37,368 strains (38.4%) matched to pangenome and metal score. It also states that species-name matching reaches only 38.4% (5,647/27,702 GTDB species). [src: bacdive_phenotype_metal_tolerance] The reports give these figures separately, so they are not reconciled here.

> **Erratum.** The report gives 38.4% for two different denominators. 37,368 of 97,334 matched strains is 38.4%; 5,647 of 27,702 GTDB species, the figure this sentence uses, is about one fifth, roughly half what the percentage suggests. [src: bacdive_phenotype_metal_tolerance]

In the P4-D1 audit of 18,989 species, BacDive phenotype tables with a GCF→GCA fallback covered 32% (6,066 species). All matched species had metabolite, physiology and enzyme rows. [src: gene_function_ecological_agora] See [[concepts/coverage-and-bias-in-linking-strain-phenotype-databases-to-pangenomes]].

### Losses and why

The bridge left 55,107 strains (56.6%) unmatched because no GTDB species was available. [src: bacdive_metal_validation] The report attributes this mainly to GTDB using different species boundaries than LPSN/DSMZ. [src: bacdive_metal_validation, discoveries] GTDB adds suffixes such as `_A` and `_B` and genus splits such as `Pantoea A`. [src: pitfalls] The loss reduces the usable sample: RESEARCH_PLAN.md referenced n=31 BacDive heavy metal isolates, but only 10 matched pangenome species with metal scores. [src: bacdive_metal_validation]

### Repairs

- Use two-pass matching: exact species name, then the base name with the GTDB suffix stripped. [src: pitfalls]
- For higher coverage, match the GCA genome accession to pangenome `genome_id`. [src: bacdive_metal_validation, pitfalls] This needs `GB_` prefix and version-suffix handling. [src: pitfalls] BacDive `sequence_info.accession` is `GCA_*`, but pangenome `genome_id` uses `GB_GCA_*` or `RS_GCF_*`, so prefixes must be matched or stripped before joining. [src: pitfalls]
- The report proposes querying `kbase_ke_pangenome.genome` for this, which could recover some of the 56.6% unmatched. [src: bacdive_metal_validation] The phenotype report did not implement accession matching. [src: bacdive_phenotype_metal_tolerance]

The bridge supports cross-referencing BacDive phenotypes with pangenome-derived predictions without Spark queries. [src: discoveries] The report's outputs are a 97,334-row full bridge file and a 42,227-row matched-strains file. [src: bacdive_metal_validation]

## False matches from short strain names

Short ENIGMA strain names are not globally unique. Names such as MT20, MT42, GW460-LB6 and FW507-14TSA can match unrelated organisms in NCBI through `ncbi_strain_identifiers`. [src: pitfalls] The report documents this as a systematic hazard for projects linking field isolates to reference databases by short identifiers. [src: genotype_to_phenotype_enigma]

The main example is MT20. ENIGMA MT20 is *Rhodanobacter glycinis* from groundwater (Xanthomonadales). GTDB's MT20 is clinical *Streptococcus pneumoniae* (Lactobacillales). [src: pitfalls] It matched unrelated *Streptococcus pneumoniae* and injected 1,751 spurious clinical genomes into environmental profiles. [src: genotype_to_phenotype_enigma] The pitfalls report describes the GTDB match as 8,434 genomes, 1,751 clinical. This contaminated genus-environment profiles. [src: pitfalls] Name matching caused 12 of 32 genus-level mismatches. [src: genotype_to_phenotype_enigma]

The fix used CORAL brick 522 (GTDB-Tk assignments) for authoritative taxonomy and cross-checked genus consistency. It reduced verified linkages from 32 to 20 and eliminated all false matches. Species-level biogeography is available for only 20 pangenome-linked ENIGMA strains with verified GTDB matches. [src: genotype_to_phenotype_enigma] The pitfalls report recommends rejecting linkages where the source genus and GTDB genus disagree. It also recommends assembly accession (GCF_*) matching where possible, because it is unambiguous. [src: pitfalls] The pitfall is documented in `docs/pitfalls.md` and affects any project linking ENIGMA strains to the pangenome by name. [src: genotype_to_phenotype_enigma] See [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]].

## Other linkage limits

- Joining Fitness Browser organism records to `gtdb_metadata` through NCBI taxonomy IDs returned zero matches in metabolic_capability_dependency. [src: pitfalls] The report says the taxid-like column holds the strings "t" and "f" instead of numeric IDs. [src: pitfalls]
- BacDive NCBI taxid linking to the Fitness Browser is at species level, not strain level, so the match is many-to-one. [src: pitfalls]
- Oak Ridge 16S amplicon data resolve only to genus, which blocks species or strain matching to Fitness Browser organisms. [src: lab_field_ecology] The lab_field_ecology report proposes metagenomic data, if available in ENIGMA CORAL genome/assembly tables, to match at species or strain level. [src: lab_field_ecology]
- WoM (Web of Microbes) matches the pangenome at genus level for all WoM organisms, and all genera have pangenome representation. [src: webofmicrobes_explorer] Species-level matching would need strain-to-genome mapping, which the project did not attempt. [src: webofmicrobes_explorer]
- Only 80.7% of NMDC genera matched. The sensitivity analysis of this loss was deferred. [src: plant_microbiome_ecotypes]

## Open Directions

- Run the GCA→`genome_id` join for BacDive, with prefix and version handling. Measure how much of the 55,107 unmatched strains it recovers and compare with the 38.4% and 43.4% species-name figures.
- Compare the 10 versus 31 heavy-metal isolates after accession matching, to see whether the validation sample grows.
- Apply the genus-consistency check to all ENIGMA linkages and to other short-identifier projects. Count false matches avoided.
- Test whether metagenomic data in the ENIGMA CORAL genome/assembly tables allow species-level matching to Fitness Browser organisms.
- Run the deferred NMDC genus-loss sensitivity analysis.
