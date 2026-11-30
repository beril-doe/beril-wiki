---
type: "Summary"
description: "Summary of the project AMR Co-Fitness Support Networks."
doc_type: "short"
full_text: "sources/amr_cofitness_networks__REPORT.md"
---
# AMR Co-Fitness Support Networks

This report asks what supports antimicrobial resistance (AMR) genes in cofitness networks and ICA (independent component analysis) fitness modules from the Fitness Browser (FB). It finds that support networks are enriched for flagellar motility and amino acid biosynthesis, and that organism, not resistance mechanism, shapes them. The enrichment may reflect shared dispensability in laboratory conditions rather than co-regulation, and the report says a fitness-matched permutation is needed to distinguish the two. That test is still unresolved. The analysis uses the full intersection of 28 organisms with AMR genes, fitness matrices and ICA modules; some results cover smaller organism subsets. The report calls this the first pan-bacterial mapping of AMR co-fitness neighborhoods across 28 organisms. [src: amr_cofitness_networks]

## Key Findings

### Module membership

AMR genes sit in large modules, though few are assigned to modules. Only 24% of AMR genes (192/801) are in ICA modules, and those modules have a median of 46 genes versus 27 for non-AMR modules (MWU, Mann-Whitney U, p = 1.7×10⁻⁸). The report reads this as AMR genes sitting in large, multi-function cellular programs. It regards the module-size result as robust to the dispensability confound, because ICA captures condition-specific co-regulation rather than shared mean fitness. AMR genes that land in modules are in larger, cross-organism conserved modules, which the report interprets as broad programs with genuine co-regulatory structure. Of the AMR gene-module assignments, 99% (208/209) fall in cross-organism conserved module families, which the report reads as ancient regulatory relationships. AMR genes occur in 136 unique module families. Module size does not differ between efflux and enzymatic mechanisms (both 48, p = 0.91). The output files hold 818 AMR gene-to-module assignments and 209 AMR-containing modules. The second notebook covers AMR genes in ICA modules, module size comparison and family membership. [src: amr_cofitness_networks]

### Support network scale

Of 801 AMR genes with fitness data, 769 (96%) have at least one extra-operon cofitness partner at |r| > 0.3. There are 180,370 cofitness partners in total and 179,375 extra-operon partners, so only 0.6% are excluded as near-operon. Mean support-network size is 233 genes at |r|>0.3, 110 at |r|>0.4 and 71 at |r|>0.5. The report notes that the 233-gene networks include many weak associations and need confirmation at |r| > 0.4. [src: amr_cofitness_networks]

Network size does not track fitness cost. Spearman rho is −0.006 (p = 0.87, N = 769). The same holds within mechanisms: efflux rho = −0.049, enzymatic +0.038, metal −0.031, all p > 0.4. So neighborhood size does not explain the uniform cost of resistance (+0.086 from amr_fitness_cost). The report suggests this null may reflect insufficient variance in fitness cost across genes. [src: amr_cofitness_networks]

### Functional enrichment

With InterProScan GO annotations (68% gene coverage, 3.6× better than old SEED), the report detects significant enrichment in AMR cofitness neighborhoods. Six GO terms are enriched in at least 3 organisms (FDR, false discovery rate, <0.05): [src: amr_cofitness_networks]

| GO term | Description | Organisms | Mean OR (odds ratio) |
|---|---|---|---|
| GO:0071973 | Flagellum-dependent cell motility | 5 | 4.7 [src: amr_cofitness_networks] |
| GO:0044780 | Flagellum assembly | 5 | 5.3 [src: amr_cofitness_networks] |
| GO:0009288 | Bacterial-type flagellum | 4 | 4.9 [src: amr_cofitness_networks] |
| GO:0071978 | Flagellum-dependent swarming | 4 | 5.0 [src: amr_cofitness_networks] |
| GO:0000105 | Histidine biosynthesis | 3 | 5.3 [src: amr_cofitness_networks] |
| GO:0000162 | Tryptophan biosynthesis | 3 | 5.3 [src: amr_cofitness_networks] |

The notebook testing this (H1 with InterProScan GO) reports flagellar and biosynthesis enrichment. An earlier notebook testing H1 and H3 with old SEED annotations gave a null result. [src: amr_cofitness_networks]

By mechanism, efflux AMR genes show the strongest amino acid biosynthesis enrichment (histidine in 6 organisms, tryptophan in 5). Metal resistance genes show stronger chemotaxis enrichment (4 organisms). No GO term is significantly mechanism-specific after FDR correction. Histidine biosynthesis is the only hint (efflux 68% vs metal 30%, p = 0.013 uncorrected, q = 0.18 after FDR). [src: amr_cofitness_networks]

The conserved core across mechanisms includes transmembrane transport (87–100% of organisms), signal transduction (87–100%), transcription regulation (96–100%) and phosphorelay signaling (91–100%). Flagellar motility (53–61%) and amino acid biosynthesis (30–73%) form a second tier. Broad GO terms such as transmembrane transport and membrane appear in nearly all support networks and genomes, which may mask more specific signals. [src: amr_cofitness_networks]

Pfam coverage is 88%, versus 68% for GO. The report proposes that Pfam domain-level enrichment may reveal more specific support-network functions than broad GO terms. [src: amr_cofitness_networks]

Energy metabolism is not enriched (0/25 organisms, fold 0.91 in the permutation test). The report attributes this to energy metabolism being useful in laboratory conditions. [src: amr_cofitness_networks]

### Organism versus mechanism

Different AMR mechanisms within one organism share more GO terms than the same mechanism across organisms. Mean GO Jaccard is 0.375 across mechanisms in the same organism, read as 38% shared. It is 0.207 for the same mechanism across organisms, read as 21% shared. The difference is highly significant (MWU p = 4.3×10⁻¹³). The report concludes that the organism's regulatory wiring shapes AMR support networks far more than mechanism does. Its example is that a *Pseudomonas* efflux pump shares more cofitness partners with a *Pseudomonas* beta-lactamase than with a *Shewanella* efflux pump. [src: amr_cofitness_networks]

The report regards this organism-specificity as robust to the dispensability confound. Whatever makes AMR genes correlate with their partners, each organism has its own characteristic set of dispensable or co-varying genes. It calls this a genuine structural property of genome organization, not an artifact of the enrichment categories. It sees this as consistent with compensation integrating AMR genes into whatever programs the organism already has. [src: amr_cofitness_networks]

The cross-organism conservation notebooks tested H4 with old KEGG annotations and then with InterProScan GO, where organism-specificity was confirmed. [src: amr_cofitness_networks]

The report ties this to amr_fitness_cost. There, resistance mechanism predicts conservation (metal 44% accessory vs efflux 13%) but not cost. The report's reading is that cost follows the organism's gene content and growth context, while conservation follows the mechanism's acquisition history. [src: amr_cofitness_networks]

### Annotation quality

The report concludes that annotation quality decided whether the signal was detectable. InterProScan GO turned a null result into a significant one, which the report takes to show that legacy annotations are insufficient for functional genomics. [src: amr_cofitness_networks] The columns below are old annotations (SEED/KEGG, as each claim labels them) versus InterProScan GO.

| Measure | Old annotation | InterProScan GO |
|---|---|---|
| Coverage (old SEED/KEGG) | 40–80% per organism, variable | 60% uniform across all genes [src: amr_cofitness_networks] |
| Significant tests (FDR<0.05) | 0 / 280 | 35 / 3,193 [src: amr_cofitness_networks] |
| GO terms in ≥3 organisms | 0 | 6 [src: amr_cofitness_networks] |
| Within-mechanism Jaccard | 0.069 | 0.207 (3× higher) [src: amr_cofitness_networks] |
| Cross-mechanism Jaccard | 0.249 | 0.375 (1.5× higher) [src: amr_cofitness_networks] |
| Cross > within p-value (old KEGG) | 1.0 | 4.3×10⁻¹³ [src: amr_cofitness_networks] |
| Mechanism-specific terms, FDR<0.05 (old KEGG) | 2 (lipoprotein, toluene tolerance) | 0 [src: amr_cofitness_networks] |

Two other analyses are on record. Old-SEED permutation enrichment gave 23 significant tests of 250, with membrane/cell wall on top (24%, fold 1.12). The mechanism-specific GO analysis gave 212 significant tests of 9,244, led by efflux histidine biosynthesis in 6 organisms. The report concludes that genome-wide cofitness analyses need high-coverage, uniformly computed annotations, and that InterProScan on pangenome cluster representatives provides them. [src: amr_cofitness_networks]

### Literature context

The report places its results beside prior work. Sagawa et al. (2017) validated that cofitness recovers transcriptional regulatory relationships in 24 bacteria. Martinez & Rojo (2011) reviewed the link between metabolism and intrinsic resistance, noting that global metabolic regulators modulate antibiotic susceptibility. The report says this framework supports its findings only if the co-regulation interpretation is correct. Olivares Pacheco et al. (2017) showed that efflux pump costs in *P. aeruginosa* are metabolic (PMF drain) and compensated by metabolic rewiring. The report proposes PMF competition as an explanation for efflux–flagellar cofitness, since both use PMF, but shared dispensability could produce the same signal. Eckartt et al. (2024, Nature) identified compensatory mutations targeting the same functional pathway as the resistance mutation. Nichols et al. (2011, Cell) showed that condition-dependent fitness profiles reveal gene function in *E. coli*. The report's caveat to that principle is that functional enrichment in cofitness neighborhoods can reflect shared laboratory context rather than co-regulation. [src: amr_cofitness_networks]

## Data and Methods

The report draws GO terms, Pfam domains and KEGG orthology for FB gene clusters from the kbase_ke_pangenome tables interproscan_go, interproscan_domains and bakta_annotations. Fitness profiles come from cached kescience_fitnessbrowser matrices. Other projects supply the AMR gene catalog, per-gene fitness costs, ICA modules, module families, cached matrices and the FB-to-pangenome mapping. [src: amr_cofitness_networks]

Generated tables include InterProScan GO (438,000 rows), Pfam (228,672) and Bakta KEGG (41,611) annotations for FB gene clusters. Enrichment outputs hold 3,193 per-organism GO results and 9,244 per-mechanism GO results. Further tables hold 1,078 mechanism × organism GO presence rows and 47,327 hub genes that partner with multiple AMR genes. The Jaccard comparisons hold 956 within-mechanism cross-organism rows and 71 cross-mechanism within-organism rows. The first notebook covers organism intersection, cofitness computation, operon exclusion and annotation. [src: amr_cofitness_networks]

## Caveats and Open Work

The enrichment may reflect shared dispensability under laboratory conditions rather than genuine co-regulation. The report says its cofitness analysis identifies functional categories, but leaves open whether the AMR–motility signal is regulation or shared dispensability. It makes this a general caveat: genes dispensable under experimental conditions may show artifactual co-regulation in any cofitness study of lab-grown organisms. The report offers two readings of the flagellar, chemotaxis and biosynthesis enrichment. [src: amr_cofitness_networks]

- Co-regulation: shared transcription factors or signaling cascades co-control resistance, motility and biosynthesis, giving condition-specific cofitness. [src: amr_cofitness_networks]
- Shared dispensability: FB experiments use shaken liquid culture, where flagella are useless, and often supplemented media, where biosynthesis is redundant. [src: amr_cofitness_networks] Nearly all FB experiments use shaken liquid culture, where flagella are useless. [src: amr_cofitness_networks] Most use rich or defined media with amino acid supplements, where biosynthesis is redundant. [src: amr_cofitness_networks] AMR genes (no antibiotics present), flagellar genes and amino acid biosynthesis genes are then all metabolic burdens, with modestly positive knockout fitness across most experiments. [src: amr_cofitness_networks] The cofitness signal would reflect membership in a laboratory-dispensable class, not a mechanistic link. [src: amr_cofitness_networks]

The report argues the enriched categories favor shared dispensability, because motility, chemotaxis and biosynthesis would be dispensable in shaken flask culture. [src: amr_cofitness_networks]

The permutation test matched random genes by conservation class but not by mean fitness level. The report suggests flagellar enrichment might disappear entirely if random genes were drawn with the slightly positive fitness distribution of AMR genes. Pearson r subtracts each gene's mean fitness, so uniformly slightly positive genes alone would show zero correlation. Cofitness therefore needs condition-specific covariation, but dispensable genes could share responses to nutrient richness or starvation without being co-regulated. [src: amr_cofitness_networks]

The key unresolved test is a fitness-matched permutation. It would draw random non-AMR genes with the same mean fitness distribution (−0.05 to +0.05) and match on fitness level, not just conservation. If random slightly-positive genes also show flagellar enrichment, shared dispensability is correct. If AMR genes uniquely enrich for flagella even among fitness-matched genes, co-regulation is supported. The report calls this its most important follow-up: random non-AMR genes matched on mean fitness level, with flagellar/biosynthesis enrichment among genes with fitness between −0.05 and +0.05 read as a shared-dispensability artifact. Enrichment unique to AMR genes among fitness-matched genes would support the co-regulation interpretation. [src: amr_cofitness_networks]

Other proposed analyses:
- Compute cofitness separately for antibiotic conditions and standard growth; AMR–flagella cofitness elevated specifically under antibiotic stress would support a regulatory connection. [src: amr_cofitness_networks]
- Check flagellar knockout mean fitness across FB experiments; positive fitness would make shared dispensability plausible, while near-zero or negative fitness would strengthen co-regulation. [src: amr_cofitness_networks]
- Test phage defense, secondary metabolite and other condition-specific gene classes for AMR-like cofitness patterns; if they match, the signal is a general feature of lab-dispensable genes, not AMR-specific. [src: amr_cofitness_networks]

Other limits:
- Even without the dispensability confound, high cofitness implies shared fitness phenotypes, not direct transcriptional co-regulation. [src: amr_cofitness_networks]
- The cofitness computation treats missing values as zero in z-score space (np.nan_to_num), which approximates but does not equal pairwise-complete Pearson correlation. [src: amr_cofitness_networks] The report considers this unlikely to affect conclusions for the relatively dense FB matrices. [src: amr_cofitness_networks]
- The 5-ORF operon exclusion zone uses matrix row index as a proxy for genomic proximity, which may not reflect chromosomal gene order. [src: amr_cofitness_networks] The annotation data include begin, end and strand columns that could support coordinate-based exclusion in future work. [src: amr_cofitness_networks]
- The 28 organisms are lab-adapted, phylogenetically biased (many Pseudomonas) and limited in ecological diversity. [src: amr_cofitness_networks]

## Slots Into

- [[concepts/shared-dispensability-as-a-confound-in-cofitness-enrichment]]: the dispensability caveat and the proposed fitness-matched permutation. [src: amr_cofitness_networks]
- [[concepts/annotation-coverage-and-resolution-in-genome-wide-cofitness-analysis]]: the old annotations versus InterProScan GO comparison. [src: amr_cofitness_networks]
- [[concepts/organism-specific-versus-mechanism-specific-wiring-of-amr-support-networks]]: the Jaccard comparison favoring organism. [src: amr_cofitness_networks]
- [[concepts/amr-genes-in-ica-fitness-modules]]: module membership and size. [src: amr_cofitness_networks]
- [[concepts/functional-composition-of-antimicrobial-resistance-cofitness-support-networks]]: the conserved core and second-tier categories. [src: amr_cofitness_networks]
