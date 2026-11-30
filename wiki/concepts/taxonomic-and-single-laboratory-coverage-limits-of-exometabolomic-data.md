---
type: "Concept"
description: "How the small organism count, single-laboratory origin, uneven medium coverage and frozen snapshot limit statistical inference from exometabolomics databases."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pitfalls.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Taxonomic and single-laboratory coverage limits of exometabolomic data

The Web of Microbes (WoM) exometabolomics data are small, from one laboratory and frozen at 2018. [src: pitfalls, webofmicrobes_explorer] These features limit what statistics can show. The evidence comes mainly from the webofmicrobes_explorer report, with support from digests and other reports. See [[entities/web-of-microbes]] for the dataset itself.

## Small organism count

The WoM snapshot holds 37 organisms across 5 ENIGMA-funded projects. The report calls the data small and from a single laboratory. It judges that 37 organisms (20 experimental) is too few for statistical analyses across organism groups. [src: webofmicrobes_explorer]

The snapshot is also lopsided. The largest block is 6 biocrust isolates with 5,604 observations in BG11 media. There are 10 ENIGMA groundwater isolates with 1,050 observations in R2A medium. Four other isolates are E. coli, Zymomonas, Synechococcus and Microcoleus. The rest are 10 triculture time-series entries and 2 native microbiome entries, plus 4 theoretical auxotroph predictions and 1 control. [src: webofmicrobes_explorer]

The ENIGMA-linked genotype-to-phenotype analysis used only 6 strains, with 630 metabolite observations and 105 compounds per strain. At that size multivariate gradient boosted decision trees (GBDT) failed, with AUC (area under curve) of 0.500 at n=6. Univariate per-metabolite correlation recovered 940 associations covering all 62 variable metabolites. This is a method change forced by small n, not a larger sample. [src: genotype_to_phenotype_enigma] See [[concepts/gene-metabolite-association-discovery-in-small-exometabolomic-datasets]].

## Strain and compound coverage

The E. coli BW25113 data are 12 observations in ZMMG medium, focused on sulfur metabolism. The report notes this is minimal even though Keio is among the richest Fitness Browser (FB) organisms. [src: webofmicrobes_explorer] The report proposes comparing WoM profiles across growth media to separate constitutively produced metabolites from medium-dependent ones. [src: fw300_metabolic_consistency]

Of the 589 tracked metabolites, 332 (56.4%) are unidentified and carry the Unk_ prefix. [src: webofmicrobes_explorer] The pitfalls digest gives ~56% and advises filtering them out for named-metabolite analyses. [src: pitfalls] The report states that 408 metabolites (69.3% of all 589) show at least one change, in a sentence that refers to 257 identified metabolites. [src: webofmicrobes_explorer]

Other datasets show uneven coverage. In the Pan-Bacterial Metal Fitness Atlas, cobalt and nickel were tested in 27 organisms. Uranium, chromium, mercury, cadmium, selenium and manganese were tested in only 1-2, so rare-metal patterns reflect DvH and psRCH2 biology. [src: metal_fitness_atlas] The Fitness Browser sets used elsewhere are taxonomically narrow. One report's 48 organisms are biased toward culturable Proteobacteria and underrepresent uncultured lineages, Actinobacteria and Firmicutes. [src: essential_genome] Another report's 43 bacteria are primarily Proteobacteria, which limits generalizability. [src: fitness_effects_conservation]

## Frozen snapshot and missing consumption

The kescience_webofmicrobes dataset is a 2018 frozen snapshot, and newer data are in GNPS2. [src: pitfalls] The report cautions that the Wayback Machine archive may not reflect current WoM. It expects the GNPS2 version or Northen lab internal datasets, including the NLDM 110-organism panel, to be substantially richer. [src: webofmicrobes_explorer] The snapshot has no organism Decreased (consumption) action, and all 742 D observations belong to the control. The database therefore records production but not consumption. [src: discoveries] See [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]].

Static snapshots are a general issue. The AlphaFold database in the KBase Data Lakehouse is a single version-6 snapshot, and new UniProt entries may change MSA (multiple sequence alignment) depths. [src: alphafold_msa_annotation]

## Open Directions

- Re-run the WoM analyses on the GNPS2-hosted version or the NLDM 110-organism panel. This would test whether the 6-strain failure of multivariate GBDT is a sample-size effect.
- Compare WoM profiles across media, as the report proposes, using the organisms present in more than one medium. This would separate constitutive production from medium-dependent production.
- Repeat the 940-association analysis with the unidentified Unk_ metabolites excluded. This would show how much of the signal depends on named compounds.
- Add E. coli BW25113 exometabolomics beyond ZMMG. This would let the Keio fitness data be matched to metabolite profiles.
