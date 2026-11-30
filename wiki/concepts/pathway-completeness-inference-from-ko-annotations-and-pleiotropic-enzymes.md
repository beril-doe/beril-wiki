---
type: "Concept"
description: "How reliably a biosynthetic pathway can be called from eggNOG/KEGG KO annotations, including pleiotropic precursor enzymes, missing regulators and failed domain-class assignment."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Pathway completeness inference from KO annotations and pleiotropic enzymes

This page covers how reliably a biosynthetic pathway can be called from eggNOG/KEGG KO (KEGG ortholog) annotations, including pleiotropic precursor enzymes, missing regulators and failed domain-class assignment. In the PHB (polyhydroxybutyrate) survey, pleiotropic precursor enzymes, a regulator with no detections and a failed domain-class step each limit the call. [src: phb_granule_ecology] Other reports add independent single-project cautions, so the evidence is a set of caveats, not one controlled test. [src: clay_confined_subsurface, neon_mag_functional_discovery]

## Literature Context

The candidate evidence for this page is thin: a single genomics paper, and only its abstract was available. That paper sequenced-genome study of 11 type strains in the family Planctomycetaceae. It annotated the genomes against the Clusters of Orthologous Groups database. It then predicted and reconstructed core and pan metabolic pathways using the KEGG (Kyoto Encyclopedia of Genes and Genomes) orthology system [PMID 24489782](https://pubmed.ncbi.nlm.nih.gov/24489782/). The study also built a phylogeny from 832 common protein families and examined genomic islands, structural variations and plasmid integration [PMID 24489782](https://pubmed.ncbi.nlm.nih.gov/24489782/). The abstract shows that calling metabolic pathways from KO assignments is an established way to describe the capabilities of a group of genomes. It gives no figures on how accurate those calls are, and it does not mention pleiotropic enzymes, missing regulators or failed domain-class assignment.

The corpus's polyhydroxybutyrate (PHB) case study uses the same general approach. It assigns KOs to pangenome gene clusters and infers pathway presence from them. This is consistent with the practice in [PMID 24489782](https://pubmed.ncbi.nlm.nih.gov/24489782/). The study there covered only 11 genomes, whereas the corpus's query covered 19,496 species. The corpus's central findings are not addressed by the candidate paper, so they are novel relative to this evidence base rather than confirmed or contradicted by it. These findings are:

- The regulator phaR (K18080) had 0 detected clusters.
- The precursors-only class (phaA/phaB without phaC) probably overestimates partial PHB capability, because those enzymes act in general metabolism.
- All 11,792 phaC clusters were assigned to "other_pfam" because eggNOG reports domain names rather than Pfam accession IDs.

These are reported by one project, and the candidate paper neither supports nor weakens them.

The literature retrieved here therefore gives only background support for the method. The hub's caution about pathway inference rests on the corpus's own observations. Testing it against other work would need papers that benchmark KO-based pathway completeness, or that examine annotation of shared enzymes such as beta-ketothiolases. See also [[concepts/annotation-based-gene-detection-limits-in-pangenome-trait-surveys]] and [[concepts/domain-based-marker-detection-and-annotation-method-bias]].

## The PHB case: what annotation detected

Querying the KBase Data Lakehouse pangenome eggNOG annotations for six PHB pathway KOs found 118,513 gene clusters across 19,496 species. Detection varied widely by gene. The synthase phaC (11,792 clusters) was far less often detected than phaA (86,318 clusters) but more often than phaB (9,617 clusters). [src: phb_granule_ecology]

| Gene | KO | Clusters | Species | Role |
|---|---|---|---|---|
| phaA | K00626 | 86,318 | 17,969 | pleiotropic beta-ketothiolase [src: phb_granule_ecology] |
| phaB | K00023 | 9,617 | 6,977 | pleiotropic acetoacetyl-CoA reductase [src: phb_granule_ecology] |
| phaC | K03821 | 11,792 | 6,067 | PHA synthase, committed step [src: phb_granule_ecology] |
| phaP | K14205 | 6,130 | 4,571 | phasin granule protein [src: phb_granule_ecology] |
| phaZ | K05973 | 4,656 | 3,151 | PHB depolymerase [src: phb_granule_ecology] |
| phaR | K18080 | 0 | 0 | transcriptional regulator [src: phb_granule_ecology] |

## Pleiotropic precursors inflate partial calls

The report classified species by pathway completeness. Counts were 6,005 complete (phaC plus phaA/phaB), 62 synthase-only, 12,869 precursors-only, 555 accessory-only and 8,199 absent. The large precursors-only class (46.5%) reflects phaA and phaB, which also act in general fatty acid and thiolase metabolism. The report therefore says this class likely overestimates partial PHB capability. phaA and phaB participate in general metabolism beyond PHB. [src: phb_granule_ecology]

A related lesson comes from the NEON MAG (metagenome assembled genomes) report. Module-level enrichment should be cross-checked with per-KO step assignment, because one broad-substrate housekeeping enzyme shared by dozens of pathways can drive spurious module enrichment alone. [src: neon_mag_functional_discovery] In the pathway capability and dependency report, missing or incorrect KEGG annotations cause genes to be missed and may underestimate genes per pathway. [src: pathway_capability_dependency]

## Missing regulators and failed class assignment

phaR was absent from all 27K species in the eggNOG annotations. The report suggests poor annotation coverage or misassignment. The 5/6 detection rate for PHB KOs suggests K18080 may be underrepresented in eggNOG. [src: phb_granule_ecology]

PHA (polyhydroxyalkanoate) synthase class analysis also failed. All 11,792 phaC clusters fell into "other_pfam", because eggNOG gives domain names (Abhydrolase_1, PhaC_N) and the code expected Pfam accession IDs (PF00561, PF07167). The report proposes mapping PF00561 to Abhydrolase_1 for Class I/II and PF07167 to PhaC_N for Class III/IV. The report calls this a remaining limitation. [src: phb_granule_ecology]

## Wider limits on KO-based calls

- In Acinetobacter ADP1, 92% of essential genes have KEGG KO assignments versus 53% of dispensable genes, so KO coverage differs by gene class. [src: acinetobacter_adp1_explorer]
- A sister project flagged KEGG KO assignment as unreliable for niche genes without canonical KOs, such as omcS, mtrCAB and MGE-borne resistance cassettes. [src: clay_confined_subsurface]
- eggNOG annotations propagate within ≥90% AAI clusters, so a single non-functional dsrA in an otherwise complete operon may be missed. [src: clay_confined_subsurface]
- The lanthanide atlas is bounded by eggNOG and bakta annotations, so it would not detect genuinely novel rare-earth-element-handling enzymes that lack KEGG/RefSeq homologs. [src: lanthanide_methylotrophy_atlas] In the SNIPE defense report, eggNOG Pfam annotations may also miss divergent SNIPE homologues. [src: snipe_defense_system]
- In the lanthanide atlas, 13/62 genomes had lanmodulin without xoxF. The report suggests annotation incompleteness or genuine alternative lanthanide handling. [src: lanthanide_methylotrophy_atlas]
- In MAGs, mean completeness was 78.7% in one QC-filtered cohort, so some KOs scored absent may lie in the missing 20% of the genome. [src: oak_ridge_cultivation_gap]
- The serine pathway in Desulfovibrio vulgaris may use divergent enzymes below GapMind's homology threshold. [src: essential_metabolome] That analysis used only complete and likely_complete categories and may miss partial pathways. [src: essential_metabolome]

## Where triangulation helps

In the annotation-gap report, sequential branched-chain amino acid biosynthesis enzymes consistently co-resolved. The report reads this as validating triangulation, since one found pathway gene typically leads to the adjacent step's gene. [src: annotation_gap_discovery] See [[concepts/multi-evidence-triangulation-of-metabolic-annotation-gaps]] and [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

## Open Directions

- Re-run the phaC class analysis after mapping Pfam accessions to eggNOG domain names, to assign Class I-IV across all 11,792 clusters.
- Test phaR with an independent search, such as profile HMMs, to separate annotation failure from true absence.
- Check whether precursors-only species carry phaC-adjacent genes or genomic context, to split true partial PHB capability from housekeeping thiolase and reductase hits.
- Repeat module enrichment with per-KO step assignment, to measure how often one shared enzyme drives a call.
- Compare KO-based pathway calls with GapMind calls for the same genomes, to quantify missed divergent enzymes.
