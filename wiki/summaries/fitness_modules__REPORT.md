---
type: "Summary"
description: "Summary of the project Pan-bacterial Fitness Modules via Independent Component Analysis."
doc_type: "short"
full_text: "sources/fitness_modules__REPORT.md"
---
# Pan-bacterial Fitness Modules via Independent Component Analysis

This page summarises the project Pan-bacterial Fitness Modules via Independent Component Analysis. The report asks whether independent component analysis (ICA) of fitness data can find co-regulated gene groups across many bacteria. Its answer is that ICA yielded 1,116 stable modules across 32 organisms. Module-ICA is complementary to sequence-based methods: it identifies co-regulated gene groups but should not predict specific molecular functions. [src: fitness_modules] See [[entities/independent-component-analysis-fitness-modules]] for the entity.

## Key Findings

### Module construction and validity

The ICA decomposition gave coherent modules once the membership rule was changed. It yielded 1,116 stable modules across 32 organisms, all with >=100 experiments. Median module size was 7-50 genes, which the report calls a biologically correct range. The strict membership threshold (|weight| >= 0.3, max 50 genes) was critical. The initial D'Agostino K-squared approach gave 100-280 genes per module with weak cofitness signal (59% enriched, 1-17x correlation). Absolute weight thresholds raised this to 94% enriched and 2.8x correlation enrichment. [src: fitness_modules]

Validation used cofitness (within-module correlation) as the primary metric. Of the modules, 94.2% showed significantly elevated within-module cofitness (Mann-Whitney U, p < 0.05). Within-module mean |r| was 0.34 versus background |r| of 0.12, a 2.8x enrichment. Module genes showed 22.7x genomic adjacency enrichment, which the report interprets as co-location in operons. [src: fitness_modules] See [[concepts/construction-and-validity-of-cofitness-gene-groups]].

### Annotation of modules

Adding PFam domains and lowering the enrichment overlap threshold from 3 to 2 raised module annotation from 8% to 80% (92 to 890 modules). This unlocked 7.6x more function predictions. PFam gave the broadest coverage, while KEGG KOs (KEGG orthologs) were too gene-specific for module-level enrichment. PFam annotations are domain-level and may overcount functional associations. [src: fitness_modules] See [[entities/pfam-domain-annotations]].

### Function prediction and benchmark

Module-ICA complements sequence-based methods. It identifies co-regulated gene groups that represent biological processes. It should not be used to predict specific molecular functions, where ortholog transfer is far superior. [src: fitness_modules]

The held-out benchmark withheld 20% of KEGG-annotated genes and tested 4 methods that predict KO groups. [src: fitness_modules]

| Method | Strict precision | Coverage | F1 |
|---|---|---|---|
| Ortholog transfer | 95.8% | 91.2% | 0.934 [src: fitness_modules] |
| Domain-based | 29.1% | 66.6% | 0.401 [src: fitness_modules] |
| Module-ICA | <1% | 23.3% | not reported [src: fitness_modules] |
| Cofitness voting | <1% | 73.0% | not reported [src: fitness_modules] |

The report attributes the near-zero strict precision of Module-ICA and cofitness to the KEGG KO groups being gene-level assignments (~1.2 genes per unique KO). A module with 20 annotated members typically has 20 different KOs. Predictions should therefore be read as biological process context, not exact KO assignments. [src: fitness_modules] See [[entities/ortholog-transfer-function-prediction]] and [[concepts/function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer]].

The analysis generated 6,691 function predictions for hypothetical proteins across all 32 organisms. Of these, 2,455 were family-backed (37%), supported by cross-organism conservation. There were also 4,236 module-only predictions. Predictions were backed by module enrichment using KEGG, SEED, TIGRFam and PFam. [src: fitness_modules]

### Cross-organism module families

Alignment used 1.15M bidirectional best hit (BBH) pairs across 32 organisms, giving 13,402 ortholog groups. It identified 156 module families spanning 2+ organisms: 28 spanning 5+, 7 spanning 10+, and 1 spanning 21. Of these, 145 (93%) had consensus functional labels. The largest family spans 21 organisms and is described as a pan-bacterial fitness module. The report reads this as showing conserved fitness regulons across diverse bacterial phyla. It also reads the largest family as evidence for deeply conserved co-regulation programs. [src: fitness_modules] See [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]].

### Context from earlier work

Sastry et al. (2019) showed that the Escherichia coli transcriptome consists largely of independently regulated modules recoverable by ICA. The report extends this framework from transcriptomic to fitness data across 32 organisms. It reports that ICA captures biologically coherent co-regulation structure in phenotypic compendia as well. Price et al. (2018) showed that mutant fitness data across thousands of conditions reveals gene function at scale. The cofitness metric builds on that work. [src: fitness_modules]

## Data and Methods

The report uses Fitness Browser tables (`genefitness`, `gene`, `exps`, `ortholog`) in `kescience_fitnessbrowser`. They supply random barcode transposon sequencing (RB-TnSeq) fitness scores, gene metadata, experiment conditions and ortholog mappings. It also uses the `gene_cluster` table in `kbase_ke_pangenome` for pangenome gene cluster assignments in cross-organism alignment. [src: fitness_modules] See [[entities/fitness-browser]] and [[entities/kbase-ke-pangenome]]. Notebooks cover these steps:

- Exploring the data landscape and picking pilot organisms. [src: fitness_modules]
- Extracting gene-fitness matrices from Spark. [src: fitness_modules]
- Robust ICA decomposition, principal component analysis (PCA) component selection, module extraction and cofitness validation. [src: fitness_modules]
- Functional enrichment. [src: fitness_modules]
- Ortholog fingerprinting and module family construction. [src: fitness_modules]
- Function prediction for hypothetical proteins. [src: fitness_modules]
- Held-out benchmarking. [src: fitness_modules]

## Caveats and Open Work

- Organisms with fewer than ~100 experiments produce weaker modules. Caulo, with 198 experiments, showed only 2.9x correlation enrichment. [src: fitness_modules]
- The component cap of 40% of experiments is necessary to avoid FastICA convergence failures. It may miss some modules in low-experiment organisms. [src: fitness_modules]
- The strict-precision limits of Module-ICA are described under the benchmark above. [src: fitness_modules]

The report proposes these next steps:

- Extend to additional organisms as new RB-TnSeq datasets become available. [src: fitness_modules]
- Integrate module predictions with core, auxiliary and singleton pangenome gene classifications. [src: fitness_modules]
- Test which modules are enriched in accessory genes. [src: fitness_modules]
- Develop a web interface for browsing module families and function predictions. [src: fitness_modules]

## Slots Into

- [[concepts/construction-and-validity-of-cofitness-gene-groups]]: absolute weight thresholds raised enrichment from 59% to 94%. [src: fitness_modules]
- [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]]: 156 module families span 2+ organisms, and the largest spans 21. [src: fitness_modules]
- [[concepts/function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer]]: ortholog transfer reached 95.8% strict precision, while Module-ICA gave under 1%. [src: fitness_modules]
- [[concepts/annotation-coverage-and-resolution-in-genome-wide-cofitness-analysis]]: PFam raised module annotation from 8% to 80%. [src: fitness_modules]
