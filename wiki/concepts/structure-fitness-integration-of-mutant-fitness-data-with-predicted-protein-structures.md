---
type: "Concept"
description: "Joining gene-level fitness measurements to AlphaFold models through SwissProt best hits to ask whether fitness-impact genes carry structural signatures; stops at the structural analyses themselves."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/berdl_data_atlas__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Structure–fitness integration of mutant fitness data with predicted protein structures

This page covers joining gene-level fitness measurements to AlphaFold models through SwissProt best hits, to ask whether genes with fitness impact carry structural signatures. The join itself is sample-validated on the live cluster in one report (berdl_data_atlas). [src: berdl_data_atlas] The structural analyses have not yet been run, so the evidence is about feasibility and cohort size, not about structural signatures.

## Literature Context

The candidate papers are only loosely related to the hub's question. The hub joins gene-level mutant fitness to AlphaFold models. None of the candidates performs that join for bacterial genes. They do show how fitness data and structure are combined in neighbouring settings.

The closest precedent is database integration. SubtiWiki, the Bacillus subtilis database, added a widget showing mutant fitness data for all non-essential genes. It also added a widget showing protein structures, structure predictions and complex structures [PMID 39441067](https://pubmed.ncbi.nlm.nih.gov/39441067/). The abstract describes these as display features. It reports no analysis of whether fitness-impact genes carry structural signatures. In fission yeast, deletion-mutant fitness was measured for 3509 non-essential genes in 131 conditions. It was combined with machine-learning GO prediction from protein-network and protein-homology data to characterise poorly studied proteins [PMID 37787768](https://pubmed.ncbi.nlm.nih.gov/37787768/). This parallels the hub's concern with dark genes that have strong phenotypes. The yeast work uses phenotype correlation and homology, not predicted structure, so it does not test the hub's structural route.

A second group of papers uses "fitness" in the protein-engineering sense: the functional effect of mutations measured by deep mutational scanning (DMS). SESNet combines sequence and structure information to predict mutant fitness, and it outperforms state-of-the-art models on 26 DMS datasets [PMID 36737798](https://pubmed.ncbi.nlm.nih.gov/36737798/). EvoIF fuses evolutionary profiles from homologs with inverse-folding profiles, and it reports competitive performance on ProteinGym (217 mutational assays) [PMID 42475522](https://pubmed.ncbi.nlm.nih.gov/42475522/). The EvoIF ablations report that the benefit holds across MSA depths, where MSA means multiple sequence alignment. This loosely supports the hub's proposal to stratify by AlphaFold MSA depth. Both papers concern single-protein mutational effects. They do not address organism-level gene fitness across conditions, so they are analogies and not tests of the hub's claims. A structure-guided study of tomato and Arabidopsis MIK2-clade receptors likewise pairs AI-assisted structural prediction with experimental data [PMID 42449542](https://pubmed.ncbi.nlm.nih.gov/42449542/). It shows predicted structures being used to interpret function. It is a single-system example.

The corpus's findings sit apart from this literature and extend it only in scale and setting. The berdl_data_atlas report validates a join of 55,454 genes across 48 organisms with an AlphaFold model, using SwissProt best hits. That is a larger bacterial cohort than the SubtiWiki display of one organism. The corpus has not yet run any structural analysis, so it neither agrees nor conflicts with the DMS prediction literature. Its structure-for-dark-genes argument is consistent with the broader use of predicted structure to interpret poorly characterised proteins, but that argument remains a hypothesis. The cohort of 131 no-defect genes also shows a control gap that these papers do not resolve. The candidates also say nothing about the per-residue pLDDT gap in the KBase Data Lakehouse table.

The remaining candidates are not relevant: silver-adapted E. coli, influenza hemagglutinin, ThermoLink, cyanovirin-N, gyōza and enterovirus B.

## The join and its validation

The use case (UC1, the structural fitness atlas) uses the kescience ↔ refdata bridge with 12 shared keys. It asks whether high-fitness-impact genes have structural signatures detectable in AlphaFold. The report calls this the biggest untapped opportunity: 99.5% join coverage, intra-DOE-BER, sample-validated. It calls UC1 the first sample-validated synergy use case, with a corrected executable join recipe and live-cluster coverage statistics. It presents the validated SwissProt-best-hit-to-AlphaFold path as the KBase Data Lakehouse realization of the structure-function loop opened by Jumper et al. (2021). [src: berdl_data_atlas] See [[concepts/untapped-cross-program-synergy-use-cases-for-environmental-and-clinical-microbiology]], [[entities/fitness-browser]] and [[entities/alphafold-protein-structure-database]].

Live-cluster counts:

| Quantity | Value |
|---|---|
| FitnessBrowser gene-fitness measurements | 27,410,721 [src: berdl_data_atlas] |
| Genes with SwissProt best-hit | 79,180 [src: berdl_data_atlas] |
| AlphaFold entries | 241,070,489 [src: berdl_data_atlas] |
| SwissProt-best-hit coverage in AlphaFold | 99.5% (78,753 / 79,180) [src: berdl_data_atlas] |
| Genes with both fitness data and an AlphaFold model | 55,454 (48 organisms, 22,303 distinct AF models) [src: berdl_data_atlas] |

E. coli sample rows confirm semantic validity: thrA → AF-P00561-F1, thrB → AF-P00547-F1, thrC → AF-P00934-F1 and talB → AF-Q3Z606-F1. The validation was probed interactively in an on-cluster Spark Connect session. [src: berdl_data_atlas] For related join pitfalls see [[concepts/join-key-validity-and-identifier-format-mismatches]].

## The joined cohort

The joined cohort splits by fitness class as follows: 6,635 essential (min_fit ≤ −4), 8,271 strong-defect, 10,950 moderate, 29,467 mild and 131 no-defect genes. Genes were tested at an average of 121–187 conditions per gene. The report describes the cohort as strongly enriched for essentiality signal and ready for downstream structure-function analysis. That is the report's own judgement, and no structural analysis backs it yet. The report proposes promoting UC1 into its own project, with this 55,454-gene cohort as the seed dataset. [src: berdl_data_atlas]

## Why structure matters for dark genes

Other reports point to structure as a route for genes that sequence methods cannot annotate. Of 57,011 dark genes across 48 bacteria, 17,344 have measurable phenotypes, meaning strong fitness defects (|fit| ≥ 2 in at least one condition) or essentiality. Confirming specific gene-to-pathway-step assignments requires AlphaFold structure prediction or experimental enzymology. The 4,273 T1 Void genes lack all evidence, and the report expects them to benefit most from structure-based prediction as the only remaining computational strategy. [src: functional_dark_matter] Another report calls structure prediction plus Foldseek search for remote structural homologs the most promising path for sequences with no detectable sequence homology. [src: truly_dark_genes] See [[concepts/census-and-evidence-depth-classification-of-functionally-dark-genes]].

## Limits of structural coverage

The AlphaFold-based annotation report (alphafold_msa_annotation) gives context on how far structure reaches. Domain annotation coverage is higher than the AlphaFold bridge coverage (29.3%). The report reads this as sequence-profile annotation reaching further into sequence space than structural homology. It also reads AlphaFold MSA (multiple sequence alignment) depth as a proxy for annotation richness. Mean domain hits span 18× from the lowest to the highest bacterial bin. It describes paradox proteins as structurally isolated from all characterised protein space. It states that prior work had not quantified the core–accessory coverage gradient at structural-novelty resolution with 241M AlphaFold entries. [src: alphafold_msa_annotation] See [[concepts/shallow-alphafold-msa-depth-and-annotation-of-conserved-core-genes]].

## Known gap

kescience_alphafold.alphafold_entries lacks per-residue pLDDT and structural-feature data. The report proposes ingesting them, or computing them from PDB files as a derived Data Lakehouse collection. [src: berdl_data_atlas] Until then, structural signatures beyond model identity cannot be tested from this table.

## Open Directions

- Promote UC1 to its own project seeded with the 55,454-gene cohort. Test whether the essential and strong-defect classes differ from mild genes in structural features.
- Build the per-residue pLDDT and structural-feature collection, so the fitness classes can be compared on model confidence and disorder.
- Stratify the cohort by AlphaFold MSA depth, to check whether fitness-impact genes with shallow MSAs are the poorly annotated ones.
- Run structure prediction and Foldseek on dark genes that have strong phenotypes but no annotation, such as the T1 Void set. Test whether remote structural homologs give testable function hypotheses.
- The cohort has only 131 no-defect genes. A structural comparison against a true null set will need another control, such as matched mild-defect genes.
