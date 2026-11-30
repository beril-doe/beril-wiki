---
type: "Concept"
description: "Candidate analyses that use idle bridges between collections (subsurface prophages and metal resistance, pathogen environmental ecology, GTDB versus pangenome taxonomy, ontology coverage of biosamples) and the validation they need; stops at executed results."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/alphafold_msa_annotation__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/berdl_data_atlas__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Untapped cross-program synergy use cases for environmental and clinical microbiology

This page collects candidate analyses that would use bridges between data collections that nobody has used yet. They cover subsurface prophages and metal resistance, pathogen ecology in the environment, GTDB versus pangenome taxonomy, and ontology coverage of biosamples. The evidence is a single audit, the berdl_data_atlas report. UC1 (use case 1) has been completed, but UC2–UC5 each still need their own first sample execution. [src: berdl_data_atlas] See also [[concepts/realized-versus-theoretical-cross-collection-data-reuse]].

## Literature Context

The candidate papers bear mainly on UC3, the proposed comparison of GTDB clades with KBase species pangenomes, and on the taxonomy that the other use cases rely on. They do not address subsurface prophages, pathogen ecology, ENVO coverage or AlphaFold-based structure and fitness work. The Genome Taxonomy Database (GTDB) gives a phylogenetically consistent, rank-normalized genome-based taxonomy for prokaryotic genomes taken from NCBI Assembly. It uses average nucleotide identity (ANI) as a pragmatic way to delineate species [PMID 34520557](https://pubmed.ncbi.nlm.nih.gov/34520557/). Release 10 (R10-RS226) spans 715 230 bacterial and 17 245 archaeal genomes, grouped into 136 646 bacterial and 6968 archaeal species clusters. Its authors project that more than 95% of bacterial and archaeal species remain to be genomically elucidated [PMID 41123020](https://pubmed.ncbi.nlm.nih.gov/41123020/). GTDB has also been described as lumping and splitting pre-existing phyla. Whether phyla still reflect significant evolutionary and ecological partitions remains debated [PMID 39250184](https://pubmed.ncbi.nlm.nih.gov/39250184/).

Several papers support using GTDB as a harmonizing layer. GTDB-Tk assigns taxonomy to bacterial and archaeal genomes. It was evaluated on a phylogenetically diverse set of 10,156 metagenome-assembled genomes [PMID 31730192](https://pubmed.ncbi.nlm.nih.gov/31730192/). Version 2 cut the memory requirement, which had been about 320 GB, with minimal impact on classification [PMID 36218463](https://pubmed.ncbi.nlm.nih.gov/36218463/). A GUNC screen of release 07-RS207 flagged 35,723 genomes as putatively contaminated, 11.25% of 317,542. The authors then made clean versions of 34,846 flagged bacterial genomes by removing the most contaminated half of each genome. Only 77 (0.22%) of the genomes were inconsistent with their original classification, so taxon delineation was robust to this contamination [PMID 38809778](https://pubmed.ncbi.nlm.nih.gov/38809778/). This matters for UC3. Disagreements between GTDB clades and pangenome species are less likely to come from contamination of the genomes. Other tools already anchor to GTDB, including iTOL v6, which supports GTDB-based taxonomy assignment [PMID 38613393](https://pubmed.ncbi.nlm.nih.gov/38613393/). GARNET links RNA sequences to optimal growth temperatures of GTDB reference organisms [PMID 39638800](https://pubmed.ncbi.nlm.nih.gov/39638800/). General reviews place GTDB among the core bacterial metagenomics databases [PMID 37258857](https://pubmed.ncbi.nlm.nih.gov/37258857/). The AlphaFold Protein Structure Database, the resource behind UC1's AlphaFold IDs, is noted as a stand-out new arrival in the 2022 NAR database issue [PMID 34986604](https://pubmed.ncbi.nlm.nih.gov/34986604/).

The BERDL Data Atlas findings are consistent with this literature on one point. GTDB is a widely adopted, stable reference, so the kbase ↔ refdata bridge, which includes gtdb_taxonomy, is a sensible place for a harmonization project. The report's claim that this bridge had zero realized use at audit time is about the KBase Data Lakehouse. The literature neither supports nor contradicts it. The papers do not test whether GTDB clades and KBase species pangenomes disagree, or what any disagreement implies for gene flow. UC3 therefore extends the literature and remains a proposal. The same applies to UC2, UC4 and UC5, which have no support among these candidates. The report validated only UC1, in a sample, and found no tension with the cited work.

## Why these bridges

The audit found five high-leverage bridges with zero realized use: kescience ↔ refdata (12 keys, including AlphaFold IDs), enigma ↔ phagefoundry (11), kbase ↔ refdata (11, including gtdb_taxonomy), nmdc ↔ protect (10) and nmdc ↔ refdata (9). The report lists 20 top unrealized bridges in data/untapped_bridges.csv. It presents five use cases (UC1–UC5) as the next class of analyses. [src: berdl_data_atlas]

| Use case | Bridge | Shared keys | Question |
|---|---|---|---|
| UC1 | kescience ↔ refdata | 12 | Do high-fitness-impact genes have structural signatures detectable in AlphaFold? [src: berdl_data_atlas] |
| UC2 | enigma ↔ phagefoundry | 11 | Do subsurface prophages mobilize metal resistance along the Oak Ridge contamination gradient? [src: berdl_data_atlas] |
| UC3 | kbase ↔ refdata | 11 | Where do GTDB clades and KBase species pangenomes disagree, and what does that imply for gene flow? [src: berdl_data_atlas] |
| UC4 | nmdc ↔ protect | 10 | Where do clinically relevant pathogens live in the environment, and what biogeochemistry tracks them? [src: berdl_data_atlas] |
| UC5 | nmdc ↔ refdata | 9 | What fraction of NMDC biosamples carry well-formed ENVO (Environment Ontology) terms, and where does coverage break? [src: berdl_data_atlas] |

UC1 is the biggest untapped opportunity in the report. It has 99.5% join coverage, is intra-DOE-BER and is sample-validated. The report proposes promoting it to its own project, seeded by the validated 55,454-gene cohort. [src: berdl_data_atlas] The report states that prior analyses have not quantified the core–accessory coverage gradient at structural-novelty resolution with 241M AlphaFold entries. [src: alphafold_msa_annotation] See [[concepts/structure-fitness-integration-of-mutant-fitness-data-with-predicted-protein-structures]].

The report ranks UC3 as the next lowest-friction case, because it is intra-DOE-BER and both tenants are well documented. It calls shared sample and ENVO ontology investment (UC5) the highest-leverage scoping bet. UC4 and UC5 both rely on the NMDC multi-omics layer. The report says, from agent memory, that NMDC metabolomics (3.1M), proteomics (346K) and lipidomics (1.4M) are largely untapped. [src: berdl_data_atlas]

## Supporting evidence from other reports

- **UC2.** An independent groundwater analysis is consistent with diverse metal resistance being associated with greater ecological range in chemically challenging subsurface environments. [src: microbeatlas_metal_ecology] Subsurface MAGs (metagenome assembled genomes) are about 40% Patescibacteria against near zero in cultured collections. The report calls this the largest taxonomic bias in cultivation-based subsurface genomics. [src: oak_ridge_cultivation_gap]
- **UC3.** NMDC taxonomy bridging to GTDB pangenome species worked well in one cohort. Mean coverage was 94.6%, all 220 samples passed the 30% QC (quality control) threshold, and 92% of samples mapped at least 85% of abundance. [src: nmdc_community_metabolic_ecology] A separate project mapped 3,014/3,492 (86.3%) NMDC taxon columns to GTDB genera. [src: phb_granule_ecology] One indirect ADP1 cluster mapping is 100% complete but may have edge cases where clusters split or merge between pangenome analyses. [src: acinetobacter_adp1_explorer] See [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits]].
- **UC4.** Clinical species show 2.7x higher AMR (antimicrobial resistance) density than environmental species, and a lower AMR core fraction (30.8% vs 58.1%). [src: amr_pangenome_atlas] Public genome databases are skewed toward pathogens and clinical isolates. [src: env_embedding_explorer] NMDC cross-validation of prophage modules B, C and G agreed with pangenome results. [src: prophage_ecology]
- **UC5.** A biosample_set environment-label join gave 99% coverage across two ontologies, against about 13% for study_table GOLD alone. [src: enigma_carbon_census_1]

## Validation needed

- Each of UC2–UC5 needs its own first sample execution before publication. [src: berdl_data_atlas] The report asks for about 15–30 minutes of SQL (structured query language) probing each on the live cluster, to confirm value-space overlap and find join-recipe corrections. [src: berdl_data_atlas]
- The AMR result is correlation, not causation. Antibiotic exposure and virulence–resistance co-selection are both possible explanations. [src: amr_environmental_resistome]
- Fitness Browser organisms are mostly environmental isolates, so fitness costs of acquired resistance in clinical pathogens may differ substantially. [src: amr_pangenome_atlas]
- The taxonomy-based inference approach was validated for the PHB (polyhydroxybutyrate) granule ecology project but not independently for prophage genes. [src: prophage_ecology]

## Open Directions

- **Run UC1 as a standalone project.** Start from the 55,454-gene cohort and test structural signatures of high-fitness-impact genes in AlphaFold. This closes the gap of zero realized use of the kescience ↔ refdata bridge.
- **Probe UC2–UC5 on the live cluster.** Confirm value-space overlap and correct the join recipes before any execution.
- **Do UC3 first among the four.** Compare GTDB clades with KBase species pangenomes, and check clusters that split or merge.
- **Run UC2 with a cultivation-bias control.** Compare cultured and MAG-derived taxa along the Oak Ridge gradient, and test the prophage–metal link against the groundwater range result.
- **Run UC4 and UC5 on the NMDC multi-omics layer.** Both rely on that layer, so one probe of its metabolomics, proteomics and lipidomics tables could serve both. Validate taxonomy-based inference for prophage genes before relying on it. Treat clinical–environment contrasts as correlation only.
- **Add a fitness-cost check for clinical pathogens.** This addresses the environmental-isolate skew in the Fitness Browser.
