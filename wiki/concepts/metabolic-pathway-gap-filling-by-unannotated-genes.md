---
type: "Concept"
description: "Whether dark genes co-occurring with nearly complete pathways could encode missing enzymatic steps, using GapMind pathway calls and curated domain matching; limited to organism-level co-occurrence."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Metabolic pathway gap-filling by unannotated genes

This page asks whether dark genes that co-occur with nearly complete metabolic pathways could encode the missing enzymatic steps. The evidence is organism-level co-occurrence from [[entities/gapmind]] pathway calls, plus curated domain matching. It is suggestive only: no direct gene-to-step assignment was made. [src: functional_dark_matter]

## Literature Context

The one candidate paper addresses a closely related problem: missing reactions, or gaps, in genome-scale metabolic networks. It reports that draft networks are incomplete even for well studied organisms such as Escherichia coli, and that the gap-filling choices made to complete them influence model predictions [PMID 26041773](https://pubmed.ncbi.nlm.nih.gov/26041773/). The authors supplemented four draft networks with all Model SEED reactions for which minimal sequence similarity was found in the genomes. They found that the number of reactions that could take part in a gap-filling solution was vast: 3,270 in the case of E. coli, where 72% of the metabolites in the draft network could connect a gap-filling solution [PMID 26041773](https://pubmed.ncbi.nlm.nih.gov/26041773/).

Two further results bear on this page. First, none of the four networks could be completed without including orphaned enzymes. The authors take this to suggest that some biochemistry integral to biomass precursor formation is uncharacterized. This result comes from the four tested draft networks only [PMID 26041773](https://pubmed.ncbi.nlm.nih.gov/26041773/). Second, many gap-filling reactions were well determined, and the resulting networks predicted gene essentiality better than networks from canonical gap filling. Essentiality predictions that were sensitive to poorly determined gap-filling reactions were of poor quality [PMID 26041773](https://pubmed.ncbi.nlm.nih.gov/26041773/).

The corpus finding is consistent with this literature in its general premise. The functional_dark_matter report found 1,256 organism-pathway pairs with nearly complete GapMind pathways where dark genes with strong fitness effects co-occur, and it suggests that some dark genes could encode the missing steps. The cited paper likewise treats gaps as places where uncharacterized biochemistry may be hiding. The two approaches differ, though. The paper tests sequence-supported gap filling in four draft metabolic models and evaluates it through gene essentiality predictions. The corpus works at the level of organism-pathway co-occurrence and annotation compatibility.

The corpus extends this literature by using dark genes with fitness phenotypes, together with EC, PFam and keyword matching, to narrow candidates to 3,186 unique dark genes. Most of these are low-confidence keyword matches. The paper's caution about poorly determined gap-filling reactions applies here. The candidate sets are large, and the corpus has not assigned any gene to a specific missing step. The paper's work therefore does not confirm the hub's hypothesis. It supports treating the hypothesis as suggestive until EC matching, structure prediction or experimental validation is done. The paper's essentiality-based evaluation is also a possible model for testing the corpus candidates. That use is a suggestion, not something either source has done.

## Co-occurrence of dark genes with pathway gaps

GapMind pathway gap-filling asks whether dark genes encode missing enzymatic steps in nearly-complete pathways. Across 44 Fitness Browser-linked species, 1,256 organism-pathway pairs had nearly-complete pathways (score steps_missing_low) where dark genes with strong fitness effects co-occur. The query covered 305M GapMind pathway rows. Each pair is a species with a nearly-complete pathway and dark genes. No direct gene-to-gap enzymatic matching was performed. [src: functional_dark_matter]

Carbon source utilization pathways are the most frequently gapped. [src: functional_dark_matter] Counts of organisms with gaps:

| Pathway | Type | Organisms | Examples |
|---|---|---|---|
| Fucose utilization | carbon | 32 | Marinobacter, P. stutzeri RCH2, D. vulgaris [src: functional_dark_matter] |
| Rhamnose utilization | carbon | 31 | Marinobacter, P. putida, Phaeo [src: functional_dark_matter] |
| Sorbitol utilization | carbon | 30 | D. desulfuricans, D. vulgaris, Miyama [src: functional_dark_matter] |
| Myoinositol utilization | carbon | 28 | P. putida, P. syringae, WCS417 [src: functional_dark_matter] |
| Gluconate utilization | carbon | 26 | Marinobacter, D. desulfuricans [src: functional_dark_matter] |
| Asparagine biosynthesis | amino acid | 24 | across diverse phyla [src: functional_dark_matter] |

The organisms with the most gapped pathways were Marinobacter (49), D. desulfuricans ME-23 (45) and P. stutzeri (45). They also have the largest dark gene complements and most specific fitness phenotypes. The report suggests their missing steps may be encoded by dark genes. [src: functional_dark_matter]

In a separate report, Desulfovibrio vulgaris was the only one of 7 analyzed organisms lacking a complete serine biosynthesis pathway by GapMind (complete or likely_complete). That report proposes checking lower-confidence predictions for a "steps_missing" serine pathway. [src: essential_metabolome] See [[entities/desulfovibrio-vulgaris-hildenborough]].

## Domain matching narrows candidates

To go beyond co-occurrence, curated pathway-enzyme mappings (EC, Enzyme Commission, prefixes, PFam families, functional keywords) were used to find dark genes with annotations compatible with gapped pathways. Of the 1,256 pairs, matching found 42,239 gene-pathway candidates across 3,186 unique dark genes. Of 57,011 dark genes, 3,186 were compatible with at least one gapped pathway. [src: functional_dark_matter] Hits by confidence:

- 5,398 high-confidence EC prefix matches [src: functional_dark_matter]
- 4,687 medium-confidence PFam family matches [src: functional_dark_matter]
- 32,154 low-confidence keyword matches [src: functional_dark_matter]

These candidates narrow the search from all dark genes in a gapped organism to enzymatically plausible ones. The report considers this hypothesis (H1e, pathway integration) suggestive with partial domain-level support. The results are in data/gapmind_gap_candidates.tsv (1,256 rows) and data/gapmind_domain_matched.tsv (42,239 rows). [src: functional_dark_matter]

The annotation_gap_discovery report proposes that applying ICA-based approaches to fitness data could identify functional gene modules that resolve gaps missed by per-gene analysis. [src: annotation_gap_discovery] See [[entities/independent-component-analysis-fitness-modules]].

## Limits

- Co-occurrence suggests dark genes could encode missing steps. Confirming it needs EC matching, structure prediction or experimental validation. [src: functional_dark_matter]
- Full gene-to-step validation needs AlphaFold structure prediction or experimental enzymology. [src: functional_dark_matter]
- GapMind covers amino acid biosynthesis and carbon utilization, not all metabolism. [src: functional_dark_matter] One report gives ~80 carbon and amino acid pathways, so many gapfilled reactions fall outside it. [src: annotation_gap_discovery]
- Dark genes with signaling, regulatory or structural roles are not captured. [src: functional_dark_matter]
- GapMind may miss organisms with divergent metabolic genes. [src: essential_metabolome]
- In Pseudomonas work, 62 carbon pathways miss aromatic degradation (toluene, naphthalene, benzoate) central to P. putida ecology. [src: pseudomonas_carbon_ecology]
- Another report proposes that marine oligotroph differences may reflect gene-content differences GapMind does not capture at the relevant resolution. [src: metabolic_capability_dependency]
- Pathway completeness shows gene presence, not expression. [src: nmdc_community_metabolic_ecology]

For broader reliability issues see [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

## Open Directions

- Run direct EC and domain matching of the 5,398 high-confidence candidates against the specific missing step in each gapped pathway. This would close the gap between organism-level co-occurrence and gene-to-step assignment.
- Predict structures with AlphaFold for the top candidates in Marinobacter, D. desulfuricans ME-23 and P. stutzeri, then test the best ones enzymatically.
- Check lower-confidence GapMind calls (steps_missing) for serine biosynthesis in D. vulgaris.
- Apply ICA-based methods to fitness data of gapped organisms to find gene modules that per-gene analysis misses.
- Extend beyond GapMind's carbon and amino acid scope with pathway sources covering other metabolism.
