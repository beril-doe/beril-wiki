---
type: "Concept"
description: "Whether genes essential for growth in transposon-mutant libraries are preferentially core versus accessory across a species' pangenome, including essential-core, essential-auxiliary, universal, variable and orphan essentials; stops at laboratory-condition fitness beyond essentiality."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/pitfalls.md"]
---
# Essential genes and core genome conservation

This page covers essential genes and core genome conservation. Putative essential genes, meaning those with no transposon insertions in RB-TnSeq (random barcode transposon sequencing), are more often core than non-essential genes, but the enrichment is modest. [src: conservation_vs_fitness, discoveries] The main evidence is a 33-organism analysis, with supporting results from the ADP1 report and from Fitness Browser analyses in which essential genes are 82% core. [src: conservation_vs_fitness, acinetobacter_adp1_explorer, fitness_effects_conservation]

## Literature Context

The wider literature treats essentiality as strain-dependent and, in several cases, as only weakly tied to conservation. In a Tn-seq study of 36 clinical *Streptococcus pneumoniae* strains representative of >68% of the species' pan-genome, the essential genes divided into universal, core strain-specific and accessory essential genes. Forced-evolution experiments showed that specific genetic changes can bypass essentiality [PMID 36097170](https://pubmed.ncbi.nlm.nih.gov/36097170/). A review of *Escherichia coli* raised non-orthologous gene displacement as a reason essential genes may vary among close relatives. Its own search of 63 *E. coli* genomes found no specific cases, and it concluded that genome-sequence quality is too poor to predict essential-gene conservation accurately [PMID 29910775](https://pubmed.ncbi.nlm.nih.gov/29910775/). Earlier comparative work reported that essential genes are more evolutionarily conserved than nonessential genes in *E. coli*. It also found that uncharacterized genes are over-represented among strain-specific genes [PMID 12167363](https://pubmed.ncbi.nlm.nih.gov/12167363/). A metabolic-modelling study across many species found an overall tendency toward differential conservation of essential genes, but it varied widely among species. For *E. coli* K12 it depended on the growth medium [PMID 25894004](https://pubmed.ncbi.nlm.nih.gov/25894004/).

Single-species essentiality surveys give a consistent picture of the essential fraction. *Streptococcus anginosus* had 348 of 1825 genes (19.1%) essential by TraDIS. Forty genes were uniquely essential relative to *S. pyogenes* and *S. agalactiae*, and the shared essentials were enriched in translation, transcription and cell wall functions [PMID 40998918](https://pubmed.ncbi.nlm.nih.gov/40998918/). In two *Haemophilus parainfluenzae* strains, 395 (20%) and 384 (19%) genes were essential, and 341 (17%) were shared [PMID 39166876](https://pubmed.ncbi.nlm.nih.gov/39166876/). In *Clostridioides difficile*, CRISPRi confirmed essentiality for >90% of the 181 targeted putative-essential genes. A new Tn-seq run called 346 essential genes, of which 283 overlapped the earlier report, and the authors offer that overlap as a provisional set that minimizes false positives [PMID 40919935](https://pubmed.ncbi.nlm.nih.gov/40919935/). In *Mycobacterium tuberculosis*, CRISPRi tuning showed that vulnerability is continuous, that some essential genes are invulnerable, and that vulnerability is incompletely conserved between a reference and a hypervirulent isolate [PMID 34297925](https://pubmed.ncbi.nlm.nih.gov/34297925/). Reviews also present conserved genes and essential-gene sets as antibiotic-target sources [PMID 27940263](https://pubmed.ncbi.nlm.nih.gov/27940263/).

The corpus's central result is that putative essential genes are 86.1% core versus 81.2% for non-essential genes, with a median odds ratio of 1.56 and significance in 18 of 33 organisms. This is consistent with the finding that essential genes are more conserved [PMID 12167363](https://pubmed.ncbi.nlm.nih.gov/12167363/). Its modest size and its variation among organisms fit the species-dependent tendency in [PMID 25894004](https://pubmed.ncbi.nlm.nih.gov/25894004/). The essential-core, essential-auxiliary and essential-unmapped split extends the universal, core strain-specific and accessory scheme from one species [PMID 36097170](https://pubmed.ncbi.nlm.nih.gov/36097170/) to 33 organisms. The corpus reports this extension itself, and the candidate papers do not test it. The corpus's 18.6% essential fraction, with a 12.9-28.9% range, is comparable to the roughly 19-20% in the single-species surveys above.

The corpus treats ADP1 essentiality as continuous across conditions. That agrees with the vulnerability framing in *M. tuberculosis* [PMID 34297925](https://pubmed.ncbi.nlm.nih.gov/34297925/), although the two use different methods. The orphan-essential result, 49.5% core, and the universal-essential result, 91.7% core, are novel quantitative results on Fitness Browser data. The candidate papers do not directly bear on them. The same applies to the denominator effect (82% versus 86%).

## Core enrichment: real but modest

Essential genes lean core in the reports that checked. The effect is small because most genes in well-characterized bacteria are core anyway. [src: acinetobacter_adp1_explorer, discoveries]

In conservation_vs_fitness, 27,693 putative essential genes were identified. That is 18.6% of 148,826 protein-coding genes across 33 organisms, with a per-organism range of 12.9-28.9%. [src: conservation_vs_fitness] Essential genes are 86.1% core versus 81.2% for non-essential genes. [src: conservation_vs_fitness, discoveries] The median odds ratio (OR) is 1.56, meaning essential genes are 1.56x more likely to be core. [src: conservation_vs_fitness] The enrichment is significant in 18 of 33 organisms by Fisher's exact test with Benjamini-Hochberg false discovery rate (BH-FDR) q < 0.05. The report attributes the modest size to most genes being core regardless of essentiality. [src: conservation_vs_fitness, discoveries]

The strongest signals were *Methanococcus maripaludis* S2 (OR=5.21), *Ralstonia syzygii* PSI07 (OR=3.41) and *Marinobacter adhaerens* (OR=3.08). The report says clade-size and lifestyle stratification show the enrichment is robust across genomic contexts. [src: conservation_vs_fitness] The digest adds that the signal is strongest in organisms with larger clades, which give more reliable core classification. [src: discoveries]

Other datasets point the same way. In the synthesis dataset, essential genes are 82% core. [src: conservation_fitness_synthesis] In the Fitness Browser (FB) fitness_effects_conservation analysis, essential genes with no viable mutants comprise 27,693 genes and are 82% core, and the breadth analysis also gives 82%. Binning by strongest fitness effect shows a gradient: 82.2% core for essential genes, 77.7% for min_fit < -3, and 66.4% for min_fit -1 to 0. [src: fitness_effects_conservation] The same report describes essential genes absent from genefitness as the most functionally important genes (82% core). [src: pitfalls] ADP1 essential genes are also more likely to be in the core pangenome. [src: acinetobacter_adp1_explorer]

### The denominator matters

The core percentage depends on its denominator. In conservation_fitness_synthesis, essential genes were 82% core using all genes including unmapped ones, versus 86% using mapped genes only. Mixing denominators caused a critical review issue there, because figures showed 86%/78% while the prose said 82%/66%. [src: pitfalls] The 82% and 86% figures therefore are not in conflict, but they cannot be compared across denominators.

## Categories of essential gene

conservation_vs_fitness splits essential genes into essential-core, essential-auxiliary and essential-unmapped categories, which differ sharply in function and annotation. [src: conservation_vs_fitness]

| Category | Genes | Enzymes | Hypothetical |
|---|---|---|---|
| Essential-core | 22,751 [src: conservation_vs_fitness] | 41.9% [src: conservation_vs_fitness] | 13.0% [src: conservation_vs_fitness] |
| Essential-auxiliary | 3,683 [src: conservation_vs_fitness] | 13.4% [src: conservation_vs_fitness] | 38.2% [src: conservation_vs_fitness] |
| Essential-unmapped | 1,259 [src: conservation_vs_fitness] | 18.2% [src: conservation_vs_fitness] | 44.7% [src: conservation_vs_fitness] |
| Non-essential | 124,744 [src: conservation_vs_fitness] | 21.5% [src: conservation_vs_fitness] | 24.5% [src: conservation_vs_fitness] |

Essential-core genes are the most enzyme-rich category and the best annotated, with 87% having known function. They are enriched in Protein Metabolism (+13.7 percentage points versus non-essential), Cofactors/Vitamins (+6.2%), Cell Wall (+3.9%) and Fatty Acid biosynthesis (+3.1%). They are depleted in Carbohydrates (-7.9%), Amino Acids (-5.6%) and Membrane Transport (-4.0%). The report describes these as functions that tend to be conditionally important rather than universally essential. [src: conservation_vs_fitness] The digest describes the essential-core set as a well-characterized backbone of ribosomes, DNA replication, cell wall and cofactor biosynthesis. [src: discoveries]

Essential-auxiliary genes are essential for viability but absent from some strains. [src: conservation_vs_fitness, discoveries] Their top subsystems are ribosomes, DNA replication, type 4 secretion and plasmid replication. The report suggests this means strain-specific variants of core machinery plus mobile genetic elements. [src: conservation_vs_fitness]

Essential-unmapped genes are strain-specific essentials with no pangenome cluster match, and they are the least characterized category. Known functions include divergent ribosomal proteins (L34, L36, S11, S12), translation factors, transposases and DNA-binding proteins. The report interprets these as likely recently acquired or highly divergent variants of core functions. [src: conservation_vs_fitness] The digest calls them prime targets for functional discovery. [src: discoveries]

The report ties these categories to Rosconi et al. (2022), who studied essentiality across 36 *S. pneumoniae* strains and found the pan-genome makes essentiality strain-dependent. It parallels their "universal essential", "core strain-specific essential" and "accessory essential" genes with its own three categories, and says it extends the concept across 33 species. [src: conservation_vs_fitness] core_gene_tradeoffs cites the same work in support of its view that conservation reflects selection across diverse environments rather than universal essentiality. [src: core_gene_tradeoffs]

## Universal, variable and orphan essentials

The essential_genome report ranks essential genes by how widely they are essential across organisms. Core fraction falls from universal to orphan essentials. [src: essential_genome]

| Class | % core | Genes |
|---|---|---|
| Universally essential | 91.7% [src: essential_genome] | 6,963 [src: essential_genome] |
| Variably essential | 88.9% [src: essential_genome] | 90,844 [src: essential_genome] |
| Never essential | 81.7% [src: essential_genome] | 47,140 [src: essential_genome] |
| Orphan essential | 49.5% [src: essential_genome] | 4,683 [src: essential_genome] |

Universally essential genes are 91.7% core versus 80.7% for non-essential genes. Also, 71% of universally essential families are 100% core across all genomes in their species. [src: discoveries, essential_genome]

Essentiality penetrance and core fraction correlate only weakly (rho=0.123, p=1.6e-17). Core fraction is 97.1% for families with >80% penetrance versus 92.8% for those with <20%. [src: essential_genome]

Orphan essentials are genes with no orthologs in any other FB organism, and there are 7,084 such genes. [src: discoveries, essential_genome] The table above lists 4,683 orphan essential genes, and the claims do not explain the difference in count. [src: essential_genome] Of the 7,084, 58.7% are annotated as hypothetical proteins. Universally essential genes are only 8.2% hypothetical. [src: discoveries] The report suggests orphans may include recently acquired genes, rapidly evolving proteins or lineage-specific innovations. It reads their 49.5% core rate as a sign that many are not conserved even within their own species. [src: essential_genome] It calls them prime candidates for novel biology. [src: discoveries]

The report proposes re-running its analysis as the Fitness Browser adds organisms, to test whether the 15 pan-essential families remain universal. [src: essential_genome]

## Caveats and context

The 33-organism essential set is putative: it consists of genes with no transposon insertions in the RB-TnSeq analysis. [src: discoveries] In *Desulfovibrio vulgaris* Hildenborough (DvH), 678 essential genes (80.1% core) were excluded from the fitness analysis because no transposon mutants were recovered. Among 2,725 non-essential DvH genes with fitness and pangenome links, 76.3% are core. Including the excluded essentials would slightly raise the overall baseline but would not change condition-class comparisons, which use only non-essential genes. [src: field_vs_lab_fitness] See [[concepts/limits-of-transposon-based-essentiality-calls]].

Essentiality can also hide genes from condition-specific screens. The functional_dark_matter report suggests that the most conserved knowledge-gap ortholog groups (OGs) are invisible to its fitness-based route because they may be essential under all conditions and so produce no differential fitness signal. [src: functional_dark_matter]

Gene essentiality within one strain and gene presence across genera are different questions. The bacterial growth model's SHAP (Shapley additive explanations) features are only weakly concordant with Fitness Browser (1.19× enrichment) for this reason. [src: genotype_to_phenotype_enigma]

The amr_fitness_cost report found only 4.6% of AMR (antimicrobial resistance) genes absent from fitness matrices and so putatively essential. It compared this with a ~14% background rate from fitness_effects_conservation, which used a different organism set. [src: amr_fitness_cost]

adp1_deletion_phenotypes interprets ADP1 essentiality as varying continuously across conditions rather than forming discrete functional categories. [src: adp1_deletion_phenotypes] See [[concepts/continuous-versus-discrete-structure-of-condition-dependent-gene-essentiality]].

## Open Directions

- Test whether the organisms without significant enrichment (15 of 33) have smaller clades, to check the larger-clade explanation directly.
- Reconcile the 7,084 orphan essential genes with the 4,683 in the hierarchy table by documenting the filtering step.
- Re-run the analysis as FB taxonomic coverage expands, to test whether the 15 pan-essential families remain universal.
- Check essential-unmapped genes with divergent ribosomal proteins against pangenome clustering thresholds, to test whether they are clustering artifacts or true divergence.
- Compare transposon-based essentials with deletion-collection essentials in the same species to see how the core-enrichment estimate changes.
- Recompute every essential-gene core percentage with both all-gene and mapped-gene denominators, to show how much of the 82% versus 86% gap is denominator alone.
