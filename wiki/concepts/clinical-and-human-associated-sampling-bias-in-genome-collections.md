---
type: "Concept"
description: "How the dominance of human clinical and gut genomes in public genome sets skews environment-genome analyses; stops at specific downstream models."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Clinical and human-associated sampling bias in genome collections

Human clinical and gut genomes make up a large share of some genome sets, and several reports flag clinical skew as a limit on environment-genome analyses. [src: env_embedding_explorer, gc_ecotype_ecology, pgp_pangenome_ecology] The AlphaEarth subset has 38% human-associated genomes [src: env_embedding_explorer], and Pseudomonas genomes have a large clinical share. [src: pseudomonas_carbon_ecology] Reports including [src: amr_environmental_resistome, amr_pangenome_atlas, pgp_pangenome_ecology] state the bias as a caveat. See also [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]] and [[entities/alphaearth-environmental-embeddings]].

## How large the skew is

In the 83,287 genomes with AlphaEarth embeddings, 38% are human-associated: Human clinical (16,390; 20%), Human gut (13,466; 16%) and Human other (1,669; 2%). Environmental categories are much smaller: Soil (6,073; 7%), Marine (5,850; 7%) and Freshwater (5,840; 7%). A further 13,944 genomes (17%) are "Other", including site-specific labels, generic terms and clinical sites the keywords missed. [src: env_embedding_explorer]

The ecotype reanalysis found the same pattern at species level. Of 224 species selected for ecotype analysis, 106 (47%) were majority human-associated, 47 (21%) majority environmental and 71 (32%) mixed/other. [src: ecotype_env_reanalysis]

Other datasets show it too:
- In a bacterial genome dataset, 57K clinical genomes contrast with 384 plant_microbiome genomes. [src: gc_ecotype_ecology]
- In [[entities/pseudomonas]], the clinical category held 4,197 genomes (33.0%) and human (other) held 1,659 (13.0%). [src: pseudomonas_carbon_ecology] Genus-wide across GTDB, Pseudomonas is 37.8% clinical, 12.9% soil/plant and 9.4% aquatic. [src: genotype_to_phenotype_enigma]
- [[entities/pseudomonas-aeruginosa]] makes up 53% of all genomes (6,760/12,732), while many environmental species have fewer than 10 sequenced genomes. [src: pseudomonas_carbon_ecology]
- Soil (34%) and marine (23%) dominate the CAZyme (carbohydrate-active enzyme) dataset, a different skew from the clinical one. [src: cazyme_pangenome_ecology]
- In PaperBLAST, bacteria dominate by organism count (6,000) but Eukarya dominate by gene count (291K), owing to over-representation of human and model-organism genes. [src: paperblast_explorer]

## Why it arises

The env_embedding_explorer report attributes the skew to NCBI's bias toward pathogen sequencing. It adds that clinical isolates have good geographic metadata from epidemiological tracking, which is why they gain AlphaEarth embeddings. It cites Saha et al., 2023 for public databases being heavily skewed toward pathogens and clinical isolates. It states the bias is known but had not been quantified for satellite-derived embeddings. [src: env_embedding_explorer] The PGP (plant growth promoting) analysis notes that NCBI is heavily biased toward clinical and host-associated isolates. [src: pgp_pangenome_ecology]

## Effects on downstream results

- **AMR (antimicrobial resistance).** The finding that clinical species carry more AMR is partly confounded. Clinical species get sequenced in part because they have AMR, and soil and aquatic species are undersampled. [src: amr_environmental_resistome] The pangenome atlas likewise warns that over-representation of clinical pathogens inflates AMR counts for human-associated species. [src: amr_pangenome_atlas]
- **Embedding distance.** Hospitals and clinics worldwide share similar satellite imagery, so human-associated genomes have more homogeneous embeddings regardless of geography. [src: env_embedding_explorer] The pooled geographic-distance curve (2.0x ratio) blends two signals and is dominated by the 38% human-associated fraction. [src: env_embedding_explorer]
- **Weak environment signal.** The env_embedding_explorer report hypothesizes that clinical bias may partly explain the weak environment–gene content signal. If 38% of compared genomes come from interchangeable hospital environments, the relationship would be diluted. [src: env_embedding_explorer] The ecotype reanalysis **limits** this. It confirms the clinical bias but finds that it does not account for the weak environment signal. [src: ecotype_env_reanalysis]
- **Enrichment tests.** The failed soil enrichment in Mycobacteriaceae is attributed to clinical-isolate skew among species representatives, while the 7.88× host-pathogen fold-enrichment is the clean anchor. [src: gene_function_ecological_agora] This is the report's attribution.
- **Species-level comparisons.** The Pseudomonas imbalance affects the power of species-level comparisons. [src: pseudomonas_carbon_ecology] The copy-number study's 24 species, chosen for 50–300-genome coverage, oversample clinically important and well-studied taxa. [src: gene_copy_number_variation]
- **Field isolates.** ENIGMA subsurface field isolates occupy niches underrepresented in the NCBI genome collection. [src: genotype_to_phenotype_enigma] Separately, the report cautions that transfer learning from clinical phenotype databases may be biased. [src: genotype_to_phenotype_enigma]

## Tensions

- Coverage composition: env_embedding_explorer reports the AlphaEarth subset as 38% human-associated. [src: env_embedding_explorer] The SNIPE defense-system report describes AlphaEarth coverage (28.4% of genomes) as skewed toward environmental isolates. [src: snipe_defense_system] env_embedding_explorer says the same 28.4% coverage is biased toward genomes with valid lat/lon metadata. [src: env_embedding_explorer] The claims give these as separate statements and do not compare them.
- Representativeness: the 38% figure may not represent the overall NCBI or pangenome population. [src: env_embedding_explorer]

## Open Directions

- Recompute the environment–gene content and distance-decay analyses with human-associated genomes removed or downweighted, to measure how much of the weak signal the bias explains.
- Reclassify the 13,944 "Other" genomes with expanded clinical and site keywords to see how much the 38% figure changes.
- Compare isolation-source composition of AlphaEarth-covered genomes against all NCBI genomes to clarify the direction of skew in coverage.
- Rerun enrichment tests, such as the Mycobacteriaceae soil test, with clinical-balanced species representatives.
