---
type: "Concept"
description: "Whether combining gapfilling, fitness, pangenome conservation, GapMind and sequence homology can assign genes to gapfilled reactions, including dark reactions lacking EC numbers and how confidence tiers are set; stops at experimental validation."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pitfalls.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Multi-evidence triangulation of metabolic annotation gaps

Combining gapfilling, fitness, pangenome conservation, GapMind and BLAST homology assigned candidate genes to nearly half of gapfilled reactions in one multi-organism study. The evidence is a single analysis in 14 Fitness Browser organisms and 18 carbon sources, with no experimental validation yet. Reactions that lacked a ModelSEED EC (Enzyme Commission) number, called dark reactions, resolved far less often. [src: annotation_gap_discovery]

## Literature Context

The candidate papers frame gap filling as a central and uncertain step in building genome-scale metabolic models (GEMs). A review of ESKAPE pathogen models describes the reconstruction workflow as running from an automated draft network through manual curation, gap filling and experimental validation. It notes that high-quality GEMs exist for only a fraction of ESKAPE species, and that many are constrained by incomplete annotation or limited experimental validation [PMID 42841777](https://pubmed.ncbi.nlm.nih.gov/42841777/). The same review points to machine learning as a way to expand functional annotation. That bears on the hub's proposal to use enzyme prediction tools for reactions without EC numbers.

Work on sequence-based network completion shows why gapfilled reactions need independent evidence. Four draft networks were supplemented with every Model SEED reaction that had minimal sequence similarity in the genome. The number of reactions that could take part in a gap-filling solution was vast: 3,270 in the case of E. coli. No network could be completed without orphaned enzymes, which suggests that part of the biochemistry behind biomass precursor formation is uncharacterized. Many gap-filling reactions were nonetheless well determined. Networks built this way predicted gene essentiality better than canonically gapfilled ones. Gene essentiality predictions that depended on poorly determined gap-filling reactions were of poor quality [PMID 26041773](https://pubmed.ncbi.nlm.nih.gov/26041773/). A reconciliation of the Zymomonas mobilis ZM4 model (iHN446: 446 genes, 859 reactions, 894 metabolites) is a single-organism example. Its gap-filling combined computational tools with manual refinement, and it was evaluated against experimental data and literature [PMID 32385302](https://pubmed.ncbi.nlm.nih.gov/32385302/).

The corpus is consistent with this literature. The annotation gap discovery report assigned candidate genes to 96 (47.8%) of 201 gapfilled reaction-organism pairs. Homology was the strongest single stream: BLAST alone resolved 70 pairs, and the full pipeline added 13 percentage points. That fits the sequence-similarity-supported completion described in [PMID 26041773](https://pubmed.ncbi.nlm.nih.gov/26041773/). The low resolution of the 50 dark reactions (8 resolved, 16%) is also consistent with that paper's finding that orphaned, uncharacterized enzymes remain after homology-based completion. The corpus does not test the finding that poorly determined gap-filling reactions degrade essentiality predictions. Its confidence tiers, with 44 high-confidence pairs (21.9%) and 105 unresolved (52.2%), could serve as a way to flag such reactions, but this is a hypothesis.

The corpus extends the literature by adding fitness, pangenome conservation and GapMind evidence to homology across 14 organisms. The candidate papers do not describe a comparable multi-evidence scheme, so the report's claim of a first systematic five-evidence integration is neither supported nor contradicted here. These are the report's own claims. As the hub notes, the assignments are proposals and have not been validated experimentally. The ESKAPE review's emphasis on limited experimental validation applies equally to them [PMID 42841777](https://pubmed.ncbi.nlm.nih.gov/42841777/).

## What triangulation resolved

Candidate genes with confidence scoring were assigned to 96 (47.8%) of 201 gapfilled enzymatic reaction-organism pairs. The report states that this exceeds its pre-specified H1 threshold of 30%, which supports its hypothesis that integrating several evidence types resolves a significant fraction of annotation gaps. No convincing gene candidate was found for 105 pairs (52.2%). The report claims this is the first systematic integration of five evidence types: gapfilling, fitness, pangenome, GapMind and BLAST. Its pangenome framework transfers evidence across the 14 focal species instead of resolving gaps organism by organism. It extends earlier fitness-guided work by Price et al. (2022), which annotated 716 proteins from mutant fitness data. It also adds fitness and pangenome evidence that the likelihood-based gap-filling of Benedict et al. (2014) did not use. [src: annotation_gap_discovery]

## Confidence tiers

Confidence depends on how many evidence streams agree.

- High confidence: 44 pairs (21.9%), combining BLAST homology, fitness evidence and pangenome conservation. [src: annotation_gap_discovery]
- Medium confidence: 19 pairs (9.5%), using BLAST homology with partial supporting evidence. [src: annotation_gap_discovery]
- Low confidence: 33 pairs (16.4%), using a single evidence stream. [src: annotation_gap_discovery]

The high-confidence share closely matches the 15-25% range expected in the research plan. The report says the tiers give actionable prioritization for experimental follow-up. [src: annotation_gap_discovery]

## Contribution of each evidence stream

The leave-one-out analysis shows that no single stream is sufficient. [src: annotation_gap_discovery] Resolved pairs per configuration:

- Full pipeline: 96 pairs (47.8%). [src: annotation_gap_discovery]
- Without NB03 (EC match): 86 pairs (42.8%). [src: annotation_gap_discovery]
- Without NB04 (Bakta): 80 pairs (39.8%). [src: annotation_gap_discovery]
- Without NB06 (BLAST): 73 pairs (36.3%). [src: annotation_gap_discovery]
- BLAST alone: 70 pairs (34.8%). [src: annotation_gap_discovery]
- NB03 alone: 51 pairs (25.4%). [src: annotation_gap_discovery]
- NB04 alone: 22 pairs (10.9%). [src: annotation_gap_discovery]

BLAST homology was the most impactful single stream, and the full pipeline adds 13 percentage points over BLAST alone. Removing any single stream kept resolution above 36%, which the report reads as robustness. [src: annotation_gap_discovery]

The EC-based matching step (NB03) matched gapfilled reaction EC numbers to Fitness Browser gene annotations via pangenome gene clusters. It resolved 51/201 pairs with 107 gene candidates. The Bakta step (NB04) queried alternative EC numbers and product-name matches for dark reactions. It added 22 newly resolved pairs and 1,459 Bakta EC candidate entries. Pangenome fitness profiling built a 57 EC by 14 organism presence/absence matrix and identified 11 strong co-occurrence cases. It also found four carbon-source-specific fitness defects. [src: annotation_gap_discovery]

High-confidence BLAST hits (>=30% identity, >=70% coverage, e-value <=1e-10) were concentrated in branched-chain amino acid biosynthesis and polyamine metabolism. The top reactions by hit count (rxn02185, rxn03436, rxn15947) encode well-characterized enzymes with broad phylogenetic distribution. Reactions rxn02185 and rxn03436 were each resolved with high confidence in 9 of 14 organisms. The report interprets this consistent co-resolution of sequential pathway steps as validation of triangulation. The report names these two reactions across 9 organisms as priority targets for experimental validation. [src: annotation_gap_discovery]

GapMind pathway predictions partially corroborated the gapfilling across 104 GapMind-gapfill pathway pairings. GapMind called pathways incomplete for many of the same carbon sources where ModelSEED needed gapfilling. [src: annotation_gap_discovery] See [[entities/gapmind]] and [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

## Dark reactions

Of 201 gapfilled reactions, 50 (24.9%) lacked a ModelSEED EC number and were designated dark reactions. Only 8 of these 50 (16%) were resolved, against 88 of 151 (58.3%) for reactions with known EC numbers. Dark reactions are known only by stoichiometry, so both sequence homology searches and annotation cross-referencing are harder. The report names the 50 EC-less reactions as high-priority targets for enzyme prediction tools such as DeepEC and CLEAN and for experimental biochemistry. It also names the 50 EC-less reactions and 105 unresolved pairs as high-value targets for enzyme characterization. [src: annotation_gap_discovery] A separate report notes that the reaction table in the KBase Data Lakehouse has no EC-to-reaction mapping. It suggests bridging through eggNOG KEGG_ko or KEGG_Reaction, or using GapMind pathways. [src: pitfalls]

## Related context from other reports

A separate dark-gene census assigns all 57,011 dark genes to darkness tiers using 6 binary evidence flags. Strong testable hypotheses cover 6.0% of dark genes. The same report finds 1,256 organism-pathway pairs where dark genes co-occur with GapMind pathway gaps. Its curated domain matching finds 3,186 of 57,011 dark genes with annotations compatible with a gapped pathway, giving 42,239 gene-pathway candidates, 5,398 of them high-confidence EC prefix matches. That report cautions that co-occurrence only suggests dark genes could encode missing steps. Confirming it requires EC number matching, structure prediction or experimental validation. [src: functional_dark_matter] See [[concepts/metabolic-pathway-gap-filling-by-unannotated-genes]].

## Caveats and proposed validation

Bidirectional best BLAST hit orthology can miss paralogs, gene fusions and distant homologs, so some orphan essentials may have undetected diverged orthologs. [src: essential_genome] Pathways that GapMind scores incomplete but whose mapped genes are fitness-important (24/161, 14.9%) may reflect annotation gaps or salvage routes. [src: pathway_capability_dependency] In the ADP1 database, 243 missing functions are cataloged. The ADP1 report says they are genuine gaps in genomic evidence that affect prediction reliability. That report notes that 87% of growth predictions depend on gapfilling, and proposes assessing gapfill confidence with pangenome conservation. [src: acinetobacter_adp1_explorer]

The annotation-gap report says its 44 high-confidence assignments are directly testable by targeted gene knockouts such as CRISPRi (CRISPR interference) on specific carbon sources. [src: annotation_gap_discovery] For sequences with no detectable sequence homology, another report calls structure prediction and Foldseek remote-homolog search the most promising path to annotation. [src: truly_dark_genes] A third report proposes mapping fitness-important genes to GapMind pathway steps to tell biosynthetic, catabolic and regulatory roles apart. [src: fw300_metabolic_consistency]

## Open Directions

- Test the 44 high-confidence gene-reaction assignments by CRISPRi knockout on the specific carbon sources. Start with rxn02185 and rxn03436 across 9 organisms. This would supply the validation the tiers lack.
- Run enzyme prediction tools (DeepEC, CLEAN) on the 50 EC-less reactions, and follow with biochemistry. This targets the weakest-resolved class.
- Check which of the 105 unresolved pairs have candidate genes with no detectable sequence homology, and apply structure prediction and Foldseek remote-homolog search to those. This would test whether structure-based search reaches gaps that BLAST cannot.
- Assess ADP1 gapfill confidence using pangenome conservation. This would show whether the tiering approach transfers to a model that depends heavily on gapfilling.
- Map fitness-important genes to specific GapMind pathway steps. This would show whether they are biosynthetic, catabolic or regulatory.
