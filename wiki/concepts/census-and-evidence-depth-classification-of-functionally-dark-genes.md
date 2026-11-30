---
type: "Concept"
description: "How many bacterial genes lack functional annotation, how much residual evidence each carries (darkness tiers, partial clues), and how multi-evidence scoring ranks them for follow-up; stops short of the specific inference layers."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/alphafold_msa_annotation__REPORT.md", "summaries/berdl_data_atlas__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Census and evidence-depth classification of functionally dark genes

Roughly one quarter of genes across 48 Fitness Browser organisms lack functional annotation, but most of these dark genes carry some residual evidence. [src: functional_dark_matter, discoveries] The strongest evidence comes from the functional_dark_matter census, with supporting digests from truly_dark_genes. Most numbers come from one dataset, the [[entities/fitness-browser]], so they describe that collection and not bacteria in general. The census also finds that dark genes are not spread evenly across organisms, and that its high-confidence ranking reflects converging evidence, not experimental proof. [src: functional_dark_matter]

## How many genes are dark

The census found 57,011 of 228,709 genes (24.9%) across 48 Fitness Browser organisms lacking functional annotation ("hypothetical protein," DUF, or "uncharacterized"). The report says this fraction aligns with published estimates of 25–40% hypothetical genes in typical bacterial genomes, attributed to Makarova et al. (2019). Of these dark genes, 7,787 (13.7%) show strong fitness effects (|fit| ≥ 2 in at least one condition) and 9,557 (16.8%) are essential, with no viable transposon mutants. The report counts 17,344 dark genes with measurable fitness or essentiality phenotypes. It calls these the experimentally actionable "dark matter": genes of clear biological importance but unknown function. [src: functional_dark_matter]

Dark genes are not randomly distributed across organisms. Some species have >35% hypothetical genes and others <15%, which the report attributes to differences in annotation depth and not to true functional content. The census unifies the 57,011 dark genes across 48 bacteria by integrating fitness, conservation, module, ortholog and domain data from 4 prior observatory projects that were previously fragmented across separate analyses. [src: functional_dark_matter]

Two other results give context. Bacterial paradox proteins have a 68.9% hypothetical rate (286,439 proteins), against 3.8% for core genes overall. [src: alphafold_msa_annotation] The essential_genome report finds 7,084 orphan essentials, 58.7% of them hypothetical. It reads this as showing that unknown essential functions are universal across bacteria and not specific to *Mycoplasma*. [src: essential_genome] The ecotype_functional_differentiation report suggests that the large COG S effect (COG = clusters of orthologous groups) means ecotype differentiation involves many genes of unknown function. [src: ecotype_functional_differentiation] The ADP1 deletion analysis concludes that condition-specific phenotyping greatly increases annotation yield. [src: adp1_deletion_phenotypes] See [[concepts/condition-specific-gene-phenotypes-and-functional-annotation-yield]].

### Other estimates of the dark fraction

The paperblast_explorer report offers a literature-based view. Its "dark" PaperBLAST families are dominated by REBASE methyltransferases and biolip structural entries, which it describes as specialized proteins lacking published functional studies. It cites Perdigao et al. (2015), who estimated that approximately 40% of protein residues fall in "dark" regions with no structural or functional information. It also cautions that only 19% of SwissProt is in PaperBLAST, likely because many entries lack matching PMC full text, so curated knowledge exists for proteins PaperBLAST cannot connect to. [src: paperblast_explorer] See [[concepts/unstudied-protein-families-and-the-literature-defined-dark-proteome]].

The metal_fitness_atlas report identifies 149 novel metal-biology candidates. These are gene families with conserved metal fitness phenotypes across ≥2 organisms but lacking full functional annotation. [src: metal_fitness_atlas] See [[concepts/conserved-metal-phenotype-gene-families-and-novel-metal-tolerance-candidates]].

## Darkness tiers: how much evidence remains

Most dark genes are not truly blank. The census assigns each of the 57,011 dark genes to a tier using 6 binary evidence flags. The flags are domain annotation, ortholog group, function prediction, co-fitness partner, fitness/essentiality phenotype and pangenome context. [src: functional_dark_matter] The tiers run from T1 Void (4,273 genes, 7.5%, zero evidence) to T5 Dawn (1,853 genes, 3.3%, nearly characterized). [src: functional_dark_matter, discoveries] The report states that only 7.5% of dark genes (4,273 T1 Void) are truly unknown with zero evidence. The report presents this tiering as a structured framework, absent from prior metagenomic surveys that typically treat uncharacterized proteins as a single class. [src: functional_dark_matter]

| Tier | Genes | Meaning |
|---|---|---|
| T1 Void | 4,273 (7.5%) | zero evidence [src: functional_dark_matter] |
| T2 Twilight | 12,282 (21.5%) | one clue [src: functional_dark_matter] |
| T3 Dusk | 16,103 | two converging hints [src: functional_dark_matter] |
| T4 Penumbra | 22,500 (39.5%) | 3–4 evidence lines [src: functional_dark_matter] |
| T5 Dawn | 1,853 (3.3%) | nearly characterized [src: functional_dark_matter] |

T4 Penumbra is the largest tier. Its genes have 3–4 converging lines of evidence, drawn from fitness phenotype, domain annotation, ortholog group and module membership. [src: discoveries, functional_dark_matter] The report calls this 39.5% of dark genes ripe for targeted characterization. [src: functional_dark_matter] It concludes that the dark matter problem is not monolithic. It says the key bottleneck is targeted experimental validation, not computational inference. [src: discoveries] The report notes that no unified catalog existed before this census, because earlier projects answered different questions and stored results in different formats. [src: functional_dark_matter]

The tiers are meant to guide resource allocation: T4 Penumbra genes need targeted experiments, and T1 Void genes need broad screens. [src: functional_dark_matter]

The census has a bias to keep in mind. Not all 48 organisms were tested under the same conditions. Organisms with more conditions (for example MR-1 with 121) produce more specific phenotypes, which biases them toward higher prioritization scores. [src: functional_dark_matter]

### Truly dark genes: a finer clue-based tiering

The truly_dark_genes analysis, as digested, agrees on the main point. Only 246 of 6,427 truly dark genes (3.8%) have zero annotation clues. [src: discoveries] A 12-dimensional clue matrix gives this result, and the remaining 96.2% have combinations of sequence identifiers, eggNOG hits, orthologs, module membership or fitness phenotypes. [src: truly_dark_genes] In that set, 84.7% have database cross-references and 43.5% have eggNOG hits, though 55% of COG assignments are "S"/unknown. Also, 29.3% have cross-organism orthologs and 9.5% are in ICA fitness modules (ICA = independent component analysis). These figures use a different gene set from the 57,011-gene census, so the two void fractions (3.8% and 7.5%) are separate results. [src: discoveries] See [[entities/eggnog-orthologous-groups]] and [[entities/independent-component-analysis-fitness-modules]].

The truly_dark_genes report sorts its truly dark genes into four tiers by the clues they carry. [src: truly_dark_genes]

| Tier | Genes | Clues |
|---|---|---|
| Tier 1: No clues | 246 (3.8%) | no sequence IDs, no hits, no phenotype [src: truly_dark_genes] |
| Tier 2: Minimal | 3,867 (60.2%) | sequence identifiers only (UniRef50/RefSeq) [src: truly_dark_genes] |
| Tier 3: Partial function | 711 (11.1%) | Pfam, COG or eggNOG functional description [src: truly_dark_genes] |
| Tier 4: Phenotype only | 1,603 (24.9%) | fitness/essential/module signal, no functional annotation [src: truly_dark_genes] |

The report treats Tier 3 and Tier 4 genes (2,314 total) as the most promising for functional characterization, because their partial clues can narrow experimental hypotheses. It provides a 41-column annotation clue profile for each truly dark gene. This catalogs the available partial evidence and allows hypotheses even for genes with no product annotation. [src: truly_dark_genes]

#### What the clues look like

Despite their "hypothetical" annotation, 79.4% of truly dark genes have UniRef50 links and 84.7% have database cross-references including RefSeq and UniParc. Only 4.0% have Pfam domain hits and only 4.6% have KEGG KOs (KO = KEGG ortholog). The report reads this as showing that they resist standard functional annotation methods. The cluster-level counts are below. They cover 5,870 unique truly dark gene clusters. [src: truly_dark_genes]

- Pfam gives 362 hits for 235 clusters (4.0%), and TPR repeats dominate the non-DUF hits. [src: truly_dark_genes] 56 clusters have DUF-only domains. [src: truly_dark_genes]
- Cross-references give 26,917 entries for 4,971 clusters (84.7%). They are dominated by SO, UniRef and UniParc identifiers, with only 6 KEGG and 1 EC number. [src: truly_dark_genes]
- eggNOG gives 2,551 annotations for 2,551 clusters (43.5%). [src: truly_dark_genes] Only 17.0% have COG categories and 4.6% have KEGG KOs. [src: truly_dark_genes]
- eggNOG-mapper gives partial signal for 43.5% of truly dark clusters, but 55.4% of COG assignments are category S, function unknown. [src: truly_dark_genes] The remaining assignments span L, M, K, T, C and J, with no dominant functional theme. [src: truly_dark_genes]
- Ortholog data comprise 3,449 pairs for 1,885 genes (29.3% of truly dark genes) across 48 Fitness Browser organisms. [src: truly_dark_genes]
- Among truly dark genes in ICA organisms, 594 belong to ICA fitness modules. Guilt-by-association reveals functions including phage integrases, metal transporters, chemotaxis systems and iron regulation. [src: truly_dark_genes]

### Hypothesis status and action plans

A second classification asks how testable each gene's hypothesis is. Dark-gene ortholog groups fall into 3 hypothesis status tiers: strong testable hypothesis 6.0%, weak lead 52.5% and true knowledge gap 41.5%. Strong testable hypotheses rest on module predictions with EC numbers (EC = Enzyme Commission), high cross-organism concordance, high-confidence GapMind matches, or named domains with strong fitness. True knowledge gaps have zero functional evidence of any kind. Per-organism action plans mark 14,450 genes as hypothesis-bearing, with specific condition recommendations from fitness data, module prediction or neighbor context. They mark 2,038 as darkest, needing broad phenotypic screens. [src: functional_dark_matter]

The 41.5% true-gap share and the 7.5% T1 Void share come from different classification schemes in the same report, and I do not reconcile them. [src: functional_dark_matter]

## Multi-evidence scoring and ranking

Convergence of fitness phenotype, conservation, co-regulation, domain structure, gene neighborhood and cross-organism concordance picks out dark genes that are both important and interpretable. The top 100 candidates have scores of 0.624–0.715 and span 22 organisms. Shewanella MR-1 contributes 25 candidates, *P. putida* N2C3 contributes 18 and Marinobacter contributes 9. [src: functional_dark_matter] See [[entities/shewanella-oneidensis-mr-1]].

Among these 100, 82 have high-confidence functional hypotheses supported by 3+ evidence types. Also, 85 have module-based predictions and 97 have domain annotations. The report also says 82% have testable hypotheses with specific experimental protocols. The "high confidence" label reflects evidence convergence, not experimental proof. [src: functional_dark_matter]

Selected top-ranked genes, with |fit| and top condition, appear below.

| Rank | Organism | Gene | abs fit | Condition | Module prediction | Domains | Score |
|---|---|---|---|---|---|---|---|
| 1 | P. putida N2C3 | AO356_11255 | 3.4 | nitrogen | D-Ala-D-Ala carboxypeptidase | EamA | 0.715 [src: functional_dark_matter] |
| 2 | Shewanella MR-1 | 202463 | 6.4 | stress | PF01145 | YGGT | 0.698 [src: functional_dark_matter] |
| 4 | Shewanella MR-1 | 203545 | 4.0 | nitrogen | K03306 | DUF4124 | 0.694 [src: functional_dark_matter] |
| 5 | Shewanella MR-1 | 202450 | 3.9 | nitrogen | K03306 | Gly_transporter | 0.693 [src: functional_dark_matter] |
| 7 | P. fluorescens N1B4 | Pf1N1B4_3696 | 3.7 | pH | PF00361 | DUF3108 | 0.687 [src: functional_dark_matter] |
| 8 | Shewanella MR-1 | 201124 | 5.0 | nitrogen | PF01144 | HgmA_N, HgmA_C | 0.685 [src: functional_dark_matter] |
| 10 | Shewanella MR-1 | 203247 | 4.6 | stress | PF01145 | GBBH-like_N | 0.685 [src: functional_dark_matter] |
| 12 | Marinobacter | GFF2506 | 3.4 | stress | ArnT/PqaB | AsmA_2, DUF3971 | 0.678 [src: functional_dark_matter] |
| 13 | Shewanella MR-1 | 203026 | 3.5 | carbon | none | AFG1_ATPase | 0.677 [src: functional_dark_matter] |
| 15 | Shewanella MR-1 | 201809 | 4.4 | stress | none | PG_binding_3, Glyco_hydro_108 | 0.674 [src: functional_dark_matter] |
| 16 | Shewanella MR-1 | 201731 | 4.0 | motility | TIGR00254 | ZapC | 0.674 [src: functional_dark_matter] |
| 18 | Shewanella MR-1 | 202474 | 7.1 | carbon | PF00460 | YggL_50S_bp | 0.672 [src: functional_dark_matter] |
| 19 | P. putida N2C3 | AO356_17245 | 3.6 | stress | K00763 | Biotin_lipoyl, HlyD | 0.671 [src: functional_dark_matter] |

In a separate Route A listing, AO356_11255 is again first at 0.715. The hypothesis is D-alanyl-D-alanine carboxypeptidase (EC 3.4.16.4), with nitrogen as the top condition (fit=3.4). Support is a module prediction, the EamA domain, the strongest biogeographic signal (lab-field OR=44, where OR = odds ratio) and an NMDC nitrogen correlation. The same listing ranks Shewanella MR-1 gene 199738 third (0.698) as a K03306-family nitrogen-metabolism gene (fit=5.5). It forms a three-gene paralog family with 203545 and 202450, so comparing their mutants tests functional redundancy. Gene 203545 ranks fourth (0.694) and shares a module with 199738 but has a different domain, which suggests subfunctionalization. [src: functional_dark_matter]

The table and the Route A listing differ at rank 2 and rank 3. The table gives rank 2 and score 0.698 to gene 202463. The Route A listing gives rank 3 and score 0.698 to gene 199738. I have not resolved this. [src: functional_dark_matter]

### Sensitivity of the ranking

Rank correlations stay high (ρ > 0.93) across 6 alternative scoring-weight configurations. Specific top-50 lists are moderately sensitive, with 64% retention under conservation-dominant weighting. The sensitivity analysis (NB05/NB07) gives the same picture: overall rank correlations of ρ > 0.93 across alternative weights, but moderately weight-sensitive top-ranked lists. For fitness-active genes in NB05, the conservation-dominant and drop-tractability configurations each retain only 32/50 original top candidates (64%). NB10 gives more robust indicators: across all 6 fitness-active weight configurations, 35 genes remain in the top 100 regardless of weights. The report therefore advises treating rankings as approximate and focusing on genes that stay in the top tier across weight schemes. [src: functional_dark_matter]

### Ranking the truly dark genes

The truly_dark_genes report ranks all 6,427 truly dark genes with a multi-criteria system. The criteria are fitness importance, annotation clues, ortholog breadth, genomic context and tractability, with a maximum score of 12. This yields 100 top candidates (scores 8–10) across 19 organisms. The ranked list integrates these criteria for resource-efficient experimental campaigns. [src: truly_dark_genes] This is a separate list from the 100 candidates of the census above, which span 22 organisms. [src: truly_dark_genes, functional_dark_matter]

The report estimates ~2,841 additional truly dark genes among 17,479 unlinked dark genes, at the 16.3% truly-dark rate. This includes 2,208 with strong fitness phenotypes. Its ranked list covers ~69% of the estimated total truly dark gene population. [src: truly_dark_genes]

## Annotation density and structure

The gene_function_ecological_agora report notes that atlas-level annotation-density residualization (D2) is not yet implemented. Per-genome `annotated_fraction` is computed and stored, but not yet regressed out as a nuisance covariate per (rank × KO) score. The report assigns closure to P4-D5 (Phase 4). [src: gene_function_ecological_agora] This is a separate, atlas-level gap from the organism-level annotation-depth differences reported for the census. [src: functional_dark_matter, gene_function_ecological_agora] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

For truly dark candidates, the truly_dark_genes report proposes running AlphaFold2/ESMFold on the top-100 candidates and searching Foldseek for remote structural homologs. It describes this as the most promising path to functional annotation for sequences with no detectable sequence homology, and as the next frontier for these candidates. [src: truly_dark_genes] See [[entities/esmfold]].

## Data gaps

The berdl_data_atlas report notes that `kescience_alphafold.alphafold_entries` lacks per-residue pLDDT and structural-feature data. It proposes ingesting these data, or computing them from PDB files, as a derived KBase Data Lakehouse collection. [src: berdl_data_atlas]

## Open Directions

- Re-run the census flags on the truly_dark_genes set and the 57,011-gene set side by side. This would show why the void fraction is 3.8% in one and 7.5% in the other.
- Compare the 41.5% true-knowledge-gap share with the T1 Void count at the gene level. This would show how the two classification schemes overlap.
- Test T4 Penumbra genes experimentally in the conditions the action plans recommend. This would measure how often converging evidence yields a confirmed function.
- Check the rank discrepancy between the two top-candidate listings, for genes 202463 and 199738, against the scoring output.
- Add pLDDT and structural features to the flags once the derived collection exists. Then see whether structure moves genes between tiers.
- Compare the census top 100 with the truly dark top 100 at the gene level. This would show which candidates both scoring systems rank highly.
- Rescale the prioritization scores by the number of conditions tested per organism. This would test whether the extra conditions in organisms like MR-1 inflate their candidate share.
