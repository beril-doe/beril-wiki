---
type: "Concept"
description: "How set-cover optimization chooses organisms for experiments, how the Proteobacteria-heavy Fitness Browser limits conclusions, and how adding tractable non-Fitness-Browser organisms changes coverage."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md"]
---
# Organism selection and taxonomic coverage bias for experimental characterization of dark genes

Greedy weighted set-cover picks organisms that together cover most dark-gene priority, and the Proteobacteria-heavy Fitness Browser (FB) limits what that choice can show. [src: functional_dark_matter] Adding tractable non-FB organisms widens phylum coverage from 4 to 6 phyla. [src: discoveries, functional_dark_matter] The evidence comes mostly from one project, functional_dark_matter, with the discoveries digest restating its results and several other reports adding caveats about FB bias. See [[entities/greedy-weighted-set-cover-organism-selection]] and [[entities/fitness-browser]].

## Literature Context

Only a few candidate papers bear on this page, and none addresses set-cover organism selection directly. They matter because they show what experimental resources exist for the non-Fitness-Browser organisms the hub proposes to add.

The most relevant papers are recent functional-genomics studies in organisms from phyla that the Fitness Browser under-represents. A pooled random barcode transposon-site sequencing (RB-TnSeq) library was built in Mycobacterium tuberculosis. It was screened in 95 conditions covering carbon sources, nitrogen sources, stressors and antibiotics, and it uncovered 187 novel phenotypes across 37 pe and ppe genes [PMID 41984924](https://pubmed.ncbi.nlm.nih.gov/41984924/). Separately, transposon sequencing (TnSeq) of 21 clinical isolates of Mycobacterium abscessus identified 259 core essential genes and 425 differentially required genes, about 10% of the core genome. It also found that requirements differ by subspecies, lineage and isolate [PMID 39745363](https://pubmed.ncbi.nlm.nih.gov/39745363/). In Campylobacter jejuni, a TnSeq screen in a 3D intestinal infection model found three previously uncharacterized genes (pflC, pflD, pflE) required for motility [PMID 40236077](https://pubmed.ncbi.nlm.nih.gov/40236077/). In Acinetobacter baumannii, a targeted Tn-seq approach using CRISPR-associated transposons showed that sigAb, aabA and aabB matter for fitness even in optimal growth [PMID 40387328](https://pubmed.ncbi.nlm.nih.gov/40387328/). The other candidates are about genome mining, pangenomes, resistance genes and Cas4 evolution. They do not inform organism selection, so I do not use them.

These papers are consistent with the hub's claim that tractable non-Fitness-Browser organisms in Actinomycetota and Campylobacterota can be characterized. The hub's extended set ranks Mycobacterium tuberculosis #6 and Campylobacter jejuni #48, and those are the organisms that now have genome-wide mutant resources. The M. tuberculosis RB-TnSeq library also bears on a caveat in the hub. The hub says non-Fitness-Browser organisms lack condition profiling and so can be assigned only broad phenotypic screens. The 95-screen M. tuberculosis dataset suggests that condition-rich profiling is feasible for at least one such organism [PMID 41984924](https://pubmed.ncbi.nlm.nih.gov/41984924/). That would **extend** the hub's proposal and soften its caveat. It does not show that the same holds for other added organisms. The hub's proposed Mycobacterium smegmatis and Streptomyces libraries remain untested by these papers.

The M. abscessus result adds a caution that the hub does not discuss. If gene requirements differ among isolates of one species [PMID 39745363](https://pubmed.ncbi.nlm.nih.gov/39745363/), a single reference strain per organism may not represent its dark genes. This is a new consideration for the covering-set approach, which treats each organism as one unit. It is not a contradiction of the hub. The candidates do not test the hub's central quantitative claims. These include the 42-organism covering sets, the 4 versus 6 phyla comparison, and the 78% versus 417 discrepancy for Gammaproteobacteria. Those claims remain supported only by the corpus itself.

## How set-cover chooses organisms

Greedy weighted set-cover over 16,488 scored dark genes identifies 42 organisms from 28 genera that cover 95% of total priority value. Of these, 32 organisms suffice for 80% coverage. [src: functional_dark_matter] The report builds two covering sets (Route A and Route B), and the discoveries digest restates them. [src: discoveries] Route A (evidence-weighted, NB09) selects 42 organisms optimized for genes with testable hypotheses. Route B (conservation-weighted, NB11) selects 42 organisms optimized for discovering functions of broadly conserved true knowledge gaps. [src: functional_dark_matter]

Route A is evidence-weighted. It selects 42 organisms from 28 genera covering 95% of composite priority. It puts [[entities/shewanella-oneidensis-mr-1]] first, with 587 genes, tractability 0.8 and 121 historical conditions. [src: functional_dark_matter] MR-1 has 587 scored dark genes and contributes 25/100 top fitness-active candidates. [src: discoveries, functional_dark_matter] The digest credits this to deep condition coverage, a large dark-gene complement and 142 genes with |fit| >= 4. [src: discoveries] Route A ranks Sinorhizobium meliloti third and Klebsiella oxytoca fifth. [src: functional_dark_matter]

Route B is conservation-weighted and covers 95.6% of importance-weighted priority with 42 organisms. [src: functional_dark_matter] [[entities/sinorhizobium-meliloti]] ranks first, with 1,630 OGs (ortholog groups), 195 kingdom-level gaps and tractability 0.6, because of its broader coverage of conserved unknowns. [src: functional_dark_matter, discoveries] [[entities/pseudomonas-putida]] is second, with 1,043 OGs and 172 kingdom gaps. MR-1 follows with 805 OGs and 105 kingdom gaps. [[entities/bacteroides-thetaiotaomicron]] has the highest raw count, 267 kingdom gaps, but tractability of 0.3 deprioritizes it. The first 10 Route B organisms cover 31% of importance-weighted priority. [src: functional_dark_matter] In short, Route A puts MR-1 first for deep condition evidence, and Route B puts S. meliloti first for the most kingdom-level gaps. [src: discoveries]

The two routes overlap heavily. They share 39 organisms. Route A alone selects Dda3937, Ddia6719 and Miya. Route B alone selects Kang, Methanococcus_JJ and Methanococcus_S2. [src: functional_dark_matter] The digest says the routes complement each other and support both targeted testing and discovery from largely the same organisms. [src: discoveries] The report recommends Route A for targeted experiments with a testable hypothesis and predicted conditions, starting with MR-1 stress/nitrogen screens and E. coli CRISPRi (CRISPR interference). It recommends Route B for discovery experiments on broadly conserved genes we know least about, starting with S. meliloti, P. putida and MR-1 broad phenotypic screens. [src: functional_dark_matter]

A separate evidence-weighted roadmap again ranks MR-1 first, with 61 candidates, followed by P. putida N2C3 (35) and P. putida (24). The report states that 10 RB-TnSeq (random barcode transposon sequencing) experiments cover 45% of the top 500 dark genes. Its priority-1 experiment is MR-1 under stress, addressing 57 dark genes (10.7% of the top 500). [src: functional_dark_matter] The digest notes that MR-1 covers 20.8% of the top-500 in just 3 experiments. [src: discoveries]

## Taxonomic bias of the Fitness Browser

The FB is heavily skewed toward Gammaproteobacteria, with 21 of 48 organisms and, as the report states, 78% of top-500 dark genes. The report also states that the current covering sets draw only from 48 FB organisms, which are 77% Pseudomonadota. The report grades coverage gaps by clade. [src: functional_dark_matter]

| Clade | FB organisms | Top-500 genes | Gap severity |
|---|---|---|---|
| Gammaproteobacteria | 21 | 417 | Saturated |
| Betaproteobacteria | 8 | 10 | Moderate |
| Alphaproteobacteria | 5 | 71 | Low |
| Deltaproteobacteria | 5 | 17 | Low |
| Bacteroidetes | 5 | 12 | Low |
| Firmicutes | 1 | 5 | Critical |
| Cyanobacteria | 1 | 2 | Moderate |
| Archaea | 2 | 0 | Severe |
| Actinobacteria | 0 | none given | Critical |
| Epsilonproteobacteria | 0 | none given | High |

[src: functional_dark_matter]

The report's own figures do not agree here. The text gives 78% of top-500 dark genes for Gammaproteobacteria, but the table gives 417 genes, and 417 of 500 is not 78%. The cited quotes state no different denominator and do not reconcile the two. The page records both values as stated and does not choose between them. [src: functional_dark_matter]

Bacillota, Actinomycetota and Campylobacterota have zero FB representation. [src: functional_dark_matter]

Other reports flag the same bias as a limit on their own conclusions:
- Twelve of 14 organisms in the annotation-gap selection are Proteobacteria. [src: annotation_gap_discovery]
- The essentiality report's 48 organisms underrepresent uncultured lineages, Actinobacteria and Firmicutes. [src: essential_genome]
- The fitness-conservation report says FB coverage of 43 bacteria, mainly Proteobacteria, limits generalizability. [src: fitness_effects_conservation]
- Phase 2 of the conservation-versus-fitness report excluded 10 organisms with <90% DIAMOND coverage, which reduced taxonomic breadth. [src: conservation_vs_fitness]
- The metabolic capability report notes that fitness coverage of 48 organisms is a small fraction of the 293,000 genomes with pathway predictions, so results may not generalize to all taxonomic groups. [src: metabolic_capability_dependency]

## Adding tractable non-FB organisms

The report provides an extended tractable organism list of 73 organisms (48 FB and 25 literature-curated from 3 additional phyla) to expand coverage beyond the Proteobacteria-dominated FB. The 25 added organisms have published TnSeq (transposon sequencing) or CRISPRi resources and come from Bacillota (6), Actinomycetota (2), Campylobacterota (2) and additional Pseudomonadota (15). [src: functional_dark_matter]

Adding 25 non-FB organisms gives 50 selected organisms spanning 6 phyla, versus 4 for FB-only selection. [src: discoveries, functional_dark_matter] The report built this extended set (NB11c) with a Spark query. The query mapped genus-level OG membership for the 25 organisms, giving 24 genera and 53,970 genus-OG pairs in 2.9 min. The approach extends the NB11b pipeline and needs such a query to map each genome to dark-gene root_ogs. The report proposes that this would allow characterizing kingdom-level OGs in native Gram-positive, Actinobacterial and Campylobacterial contexts. [src: functional_dark_matter]

The extended set selects 16 non-FB organisms. [src: functional_dark_matter] Pseudomonas aeruginosa PAO1 leads with 3,713 OGs. [src: discoveries, functional_dark_matter] Vibrio cholerae N16961 (1,049 OGs) and Burkholderia cenocepacia K56-2 (956 OGs) are also selected. [src: functional_dark_matter] Mycobacterium tuberculosis ranks #6 as the first Actinomycetota, adding 131 new OGs. [src: discoveries, functional_dark_matter] Campylobacter jejuni ranks #48 and represents Campylobacterota. [src: functional_dark_matter]

Bacillus subtilis and Staphylococcus aureus are not selected, because their OGs are subsets of coverage already provided by Pseudomonadota. This is a null result for set-cover coverage, not for biological value. The report says these Bacillota remain valuable for studying dark genes in native Gram-positive context. [src: discoveries, functional_dark_matter]

A caveat limits the extension. Non-FB organisms lack FB condition profiling, so their dark genes can be assigned only broad phenotypic screens, not condition-specific experiments. The report describes the extended set as only partly addressing the FB bias. [src: functional_dark_matter]

A related report projects that its suggested metal experiments would expand atlas coverage from 24 to 27+ organisms with fitness data. [src: metal_fitness_atlas]

### Proposed new FB-style libraries

Separately, the report proposes new libraries to fill the gaps. It suggests that adding organisms from missing phyla would enable cross-phylum concordance testing of widespread dark domain families. [src: functional_dark_matter] The proposals are:
- *Streptomyces coelicolor* A3(2), priority 2, would add the missing Actinobacteria phylum. [src: functional_dark_matter]
- *Mycobacterium smegmatis* mc²155, priority 4, is a fast-growing non-pathogenic model for M. tuberculosis. [src: functional_dark_matter]
- *Lactobacillus plantarum* WCFS1, priority 6, would test carbon-source dark genes in a fermentative Firmicute. [src: functional_dark_matter]
- The existing FB strain BFirm gave only 5 top-500 genes. The report suggests a purpose-built library with broader condition screening could greatly expand this. [src: functional_dark_matter]

The report proposes that B. subtilis and S. coelicolor would fill the two largest gaps, Firmicutes depth and Actinobacteria absence. Together they would enable cross-phylum testing of ~100 "universal" dark-gene families that can currently be studied only in Proteobacteria. [src: functional_dark_matter]

## Tensions

- The report states that Gammaproteobacteria hold 78% of top-500 dark genes, while its coverage table lists 417 top-500 genes for that clade. [src: functional_dark_matter] These do not match if both refer to the same 500 genes, and the quotes give no reconciling denominator.

## Open Directions

- Rerun the covering sets with tractability weights varied, to see whether Bacteroides thetaiotaomicron (tractability 0.3) enters the selected set. This would test how much the Route B ranking depends on the tractability assumption.
- Recount top-500 dark genes by clade from the underlying tables, to settle the 78% versus 417 discrepancy.
- Extend the NB11c genus-level mapping beyond the 25 organisms to archaeal and Epsilonproteobacteria candidates, since those clades have severe or high FB gaps.
- Test whether the ~100 universal dark-gene families show concordant phenotypes in one added Firmicute and one added Actinobacterium, to check the cross-phylum testing proposal.
- Compare the 10 Phase 2 organisms excluded for low DIAMOND coverage against the extended set, to see whether better coverage would restore taxonomic breadth.

See also [[concepts/reference-database-coverage-and-phylogenetic-bias-in-annotation-gap-estimates]] and [[concepts/organism-coverage-and-attrition-in-cross-organism-fitness-conservation-analyses]].
