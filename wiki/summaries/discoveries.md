---
type: "Summary"
description: "Summary of the project Discoveries Log."
doc_type: "short"
full_text: "sources/discoveries.md"
---
# Discoveries Log

The Discoveries Log is a cross-project digest of results from BERIL projects, and this page summarises it. It asks which results generalize into rules for analysis and review. Its main answer is that analysis choices can change a verdict: in the cases it records, a category schema, a confound control or a phylogenetic control changed what the data appeared to show. [src: discoveries]

## Key Findings

### Analysis choices can change a verdict
In ibd_phage_targeting, one test gave opposite verdicts under two category schemas with identical differential-abundance outputs, statistical test and nulls. The regex schema matched 44 of 409 pathways and put only 3 of 52 CD-up pathways in its categories. The MetaCyc class hierarchy then found iron/heme acquisition as the dominant CD-up theme (OR = 8.1, FDR 7e-6). The log's rule is that a "structurally degenerate" verdict invites a schema fix and does not settle the science. A related case from another project is a locusId type mismatch that silently excluded DvH and made essential-metal specificity look like 0%. [src: discoveries]

Pathway-level and metabolite-level differential abundance for polyamines pointed in opposite directions (OR=0.42 versus OR=14.6). The log reads this as production capacity versus pool size, not as a contradiction. [src: discoveries] See [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]].

### Confounds and unconditioned phylogeny inflate positive calls
The 33 within-ecotype Tier-A candidates fell to 3 E3-only candidates under independent-evidence gating. Only one evidence stream was independent of the ecotype definition. A confound-free analysis contradicted the claimed resolution of the C. scindens paradox. The invalidation applied to within-ecotype differential abundance for target-selection use. The ecotype framework remains usable for patient stratification. [src: discoveries]

A related warning is that a classifier with macro OvR AUC 0.80 agreed with the metagenomic projection for only 41% of UC Davis patients. Within Bacillota_B, only sulfate reduction survived the phylum control (p_BH=0.04), and Wood-Ljungdahl did not (p=0.54). [src: discoveries] See [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

### Portability, batch and review practice
Taxonomic ecotypes were cross-cohort-portable. Pooled metabolomic clusters separated by cohort, and the metabolomic LOSO ARI was 0.000 against 0.113 for the taxonomic baseline. Bootstrap stability within pooled data measures batch reproducibility when batch dominates. The log recommends pairing standard review with an adversarial reviewer for load-bearing claims. It also holds that claims backed by several lines are robust to single-test failure. [src: discoveries] See [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]] and [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

### Null and modest results across biology sections
Primary ENIGMA contamination-function tests were null with 108 overlap samples. The strongest surviving signal was exploratory: a relaxed coverage-adjusted defense model retained q=0.046 after global correction. Pangenome openness had no relation to the phylogeny effect (rho=0.03, p=0.73). Clinical sampling bias did not explain the weak environment signal. The AMR fitness cost did not differ between core and accessory genes (p=0.33). Essential-gene core enrichment is real but modest. [src: discoveries] The sections below give detail.

## Gene-function gain patterns and clade-level innovation in the bacterial tree

The gene_function_ecological_agora project attributed gain events on the bacterial tree to acquisition-depth bins, and the recent-to-ancient ratio separated function classes. Leaf_consistency exposed sub-clade structure hidden by family-rank averages. The report also argues that three independent evidence substrates make a clade-level verdict robust. It argues that multiple-testing correction belongs on real hypothesis families, not on methodology revisions. [src: discoveries] The evidence comes from one project's atlas on the GTDB-r214 tree, so these are single-project results.

### Acquisition-depth signatures by function class

M22 Sankoff parsimony attributed 17M gain events on the GTDB-r214 species tree to five acquisition-depth bins: recent, older_recent, mid, older and ancient. The recent-to-ancient ratio gave clean signatures by control class. CRISPR-Cas had a ratio of 24.5×, read as an HGT-active signature. Strict housekeeping functions (RNAP core, tRNA-synth and ribosomal) had a ratio of ~1×, read as vertical inheritance. Mixed regulatory-plus-metabolic pathway KOs had 2× the Innovator-Exchange rate of pure regulatory or pure metabolic KOs. [src: discoveries]

A separate leaf_consistency analysis (NB28e–f) supports the depth ordering. The per-(rank × clade × KO) fraction of species with the KO fell monotonically across depth bins, from 0.34 for recent to 0.20 for ancient. The report proposes a general rule. With a tree-aware acquisition-depth signal at full bacterial-tree scale, the per-class ratio is a substantive measure of vertical versus horizontal inheritance dominance. It holds apart from any pre-registered hypothesis test. [src: discoveries]

### Within-clade heterogeneity in Mycobacteriaceae mycolic acid

Family-rank averaging can hide structure. The family-rank producer-side Cohen's d for Mycobacteriaceae × mycolic acid (NB12) was d=0.31, which supported H2 Innovator-Isolated. The leaf_consistency layer (NB28e) then showed a median LC of 0.15 for mycolic-acid KOs in Mycobacteriaceae. That is lower than the atlas reference of 0.20. The report reads this as mycolic gain events landing in clades where only ~15% of family members carry the KO panel. [src: discoveries]

Restricting to the mycolic-positive sub-clade sharpened the result. That sub-clade has 10 of 13 genera with mean LC ≥ 0.5. Its producer d was +0.394, against +0.309 at family rank (NB29). The report warns that a supported clade-level finding with surprisingly low leaf_consistency may be a population mixture of positive sub-clades and negative members. Sub-clade-restricted recomputation then sharpens the claim. [src: discoveries]

### Three-substrate convergence

Each pre-registered atlas finding (NB12 mycolic, NB16 PSII, Phase 1B Bacteroidota PUL) had convergent evidence from three independent substrates. The first was atlas Cohen's d on Sankoff-derived scores. The second was per-clade × biome Fisher's enrichment (P4-D1 NB23, p<10⁻¹¹). The third was a BacDive metabolic-phenotype anchor (P4-D1 NB24), used where coverage exists. The report argues that when all three point to the same biology, the verdict is robust against single-substrate failure. [src: discoveries]

The [[entities/kbase-data-lakehouse]] supplied these substrates, with the coverage limits below:
- `kbase_ke_pangenome.ncbi_env` has 88.8% biosample geographic coverage. [src: discoveries]
- `kescience_mgnify` has 28.4% categorical biome coverage. [src: discoveries]
- `kescience_bacdive` has 32% phenotype coverage via GCF→GCA fallback. [src: discoveries]
- `kescience_fitnessbrowser` has BBH coverage for ~30 organisms. [src: discoveries]

### Multiple testing and methodology revisions

The NB30 multiple-testing pass found that the real hypothesis-test family is 4 pre-registered hypotheses. All 4 survive Bonferroni at α=0.0125. The report describes the M1–M26 revisions as mostly pre-registration corrections. Examples are M2 dosage biology added after first review, M12 making the absolute-zero criterion explicit, M14 Sankoff parsimony replacing dispersion after the NB08c diagnostic, M21 strict housekeeping, M22 acquisition-depth attribution, M25 composition-donor deferral and M26 tree-based donor as exploratory. Three are genuine post-hoc metric corrections: M14, M21 and M23. [src: discoveries]

The report calls applying family-wise error correction across methodology revisions a category mistake, because it penalizes transparency as if it were multiple testing. Its recommended response is to enumerate the actual test families (4 pre-registered plus supporting families), apply Bonferroni within each, and show survival explicitly. [src: discoveries] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]] for the wider discussion.

## IBD pathway and metabolite differential abundance, category schemas and intervention costs

Pathway-level and metabolite-level differential abundance can diverge in direction for the same theme (polyamines). Ecological-cost annotation is proposed as an addition to Tier-A target scoring. A change of category schema reversed the H3a (b) verdict. [src: discoveries] All of this comes from one project, ibd_phage_targeting, as digested in the Discoveries Log.

### Pathway versus metabolite differential abundance

Pathway-level and metabolite-level results for the same theme pointed in opposite directions. The 06_polyamine_urea pathway theme was CD-DOWN at pathway level (OR = 0.42). The polyamine metabolite class was CD-UP at OR=14.6, the largest theme-level metabolite effect in the project. The report describes the metabolite pool as production minus consumption rates, plus dietary and host inputs. It cautions that biosynthesis-pathway differential abundance measures production capacity, while untargeted-metabolomics differential abundance measures steady-state pool size. Opposite directions are therefore informative, not necessarily contradictory. [src: discoveries]

### Ecological-cost annotation for interventions

The report proposes three per-target annotation axes alongside the headline Tier-A score for pathobiont-targeting interventions. [src: discoveries] See also [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

- **Iron/AIEC axis.** This axis separates iron/AIEC-mediated CD specialization from other mechanisms. It informs whether to target a species broadly or only its AIEC subset. [src: discoveries]
- **Bile-acid coupling cost.** F. plautii, E. lenta and E. bolteae are active bile-acid 7α-dehydroxylators. [src: discoveries] M. gnavus and E. coli are not. [src: discoveries] Depleting active 7α-dehydroxylators shifts the bile-acid pool toward inflammatory primary tauro-conjugated forms. [src: discoveries]
- **Species-abundance versus strain-content mediation.** Kumbhari showed zero strain-adaptation gene signal. [src: discoveries] The report reads this as species-abundance mediation. It predicts that phage targeting will deplete activity predictably, with no within-species strain-content escape route. [src: discoveries]

The report's general rule is that "depletes target species" should not be the sole optimization criterion. Ecological-cost annotation prevents incidental loss of beneficial activity, such as 7α-dehydroxylation or butyrogenesis, and bears on net inflammatory balance. [src: discoveries]

### Category schema reversed a verdict

The NB07a H3a (b) test asked whether CD-up pathways concentrate in IBD-mechanism themes. It gave opposite verdicts under different category schemas, with the same differential-abundance outputs, statistical test and nulls. [src: discoveries]

**v1.7 (regex on pathway names).** Seven a-priori IBD categories matched 44 of 409 prevalence-filtered pathways. Only 3 of 52 CD-up pathways fell in the 7-category set. The "≤ 3 of 7 categories" test was structurally degenerate, with the null also at 100 % top-3, so the verdict was FAIL. The report replaced this verdict with the v1.8 result below. [src: discoveries]

**v1.8 (MetaCyc class hierarchy).** This schema used the MetaCyc class hierarchy from ModelSEEDDatabase MetaCyc_Pathways.tbl plus a 12-theme IBD overlay. Of the 409 pathways, 357 (87 %) had MetaCyc class data, and 262 (64 %) were assigned to at least one IBD theme. The test used per-theme Fisher's exact tests (CD-up × in-theme) with BH-FDR across 12 themes. The verdict was SUPPORTED. Iron/heme acquisition was the dominant CD-up theme (OR = 8.1, FDR 7e-6; 15 of 52 CD-up pathways). [src: discoveries]

This result converged four ways. The other three lines were NB05 E. coli Yersiniabactin/Enterobactin MIBiG matches, NB07a attribution of heme biosynthesis to E. coli, and AIEC iron-acquisition literature. [src: discoveries]

**Why v1.7 missed iron.** Regex on "PWY-5920: superpathway of heme biosynthesis from glycine" does not match "iron". MetaCyc places PWY-5920 under HEME-SYN, Heme-b-Biosynthesis, Cofactor-Biosynthesis and Tetrapyrrole-Biosynthesis. The v1.7 "0_other" bucket hid 15+ heme/iron pathways. [src: discoveries]

**Lessons the report draws.** Plan norm N17 prefers curator-validated ontologies or class hierarchies over name-pattern regex for category enrichment. Regex stays as a sensitivity check. ModelSEEDDatabase supplies a usable MetaCyc hierarchy at /global_share/KBaseUtilities/ModelSEEDDatabase/Biochemistry/Aliases/Provenance/MetaCyc_Pathways.tbl, with 90 %+ coverage of HUMAnN3 outputs. KEGG BRITE and the GO biological-process subontology cover analogous needs for KEGG / EC-level data. The v1.7 degenerate FAIL was technically correct for its schema but was not a scientific refutation. A structurally degenerate verdict should prompt schema revision, not a conclusion about the science. [src: discoveries] See also [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]].

## Within-ecotype Tier-A phage-target candidates and the C. scindens call

The ibd_phage_targeting project first reported 33 within-ecotype Tier-A species candidates (18 in ecotype E1, 15 in E3). It also marked the *Clostridium scindens* paradox (H2c) "RESOLVED by stratification." Independent-evidence gating in two repair notebooks cut the list to 3 E3 candidates, and a confound-free analysis contradicted the H2c resolution. Only one of the three filters was independent of the ecotype definition. [src: discoveries]

### The repair filters

NB04b and NB04c applied three evidence filters to every NB04 candidate. [src: discoveries]
- A bootstrap CI (confidence interval) lower bound above 0.3 on within-ecotype CLR-Δ. This repaired the "n.s. → RESOLVED" decision-logic bug. [src: discoveries]
- LinDA (Zhou et al. 2022, pure-Python) CD↑ (Crohn's disease-enriched) with FDR (false discovery rate) < 0.10 in the same ecotype. This repaired reliance on a single differential-abundance method. [src: discoveries]
- A within-substudy CD-vs-nonIBD meta-analysis across 4 IBD (inflammatory bowel disease) sub-studies. It required CD↑ and at least 66 % sign concordance, as a confound-free independent check. [src: discoveries]

Only the third stream was independent of the ecotype definition that generated NB04. [src: discoveries]

### Results by ecotype

None of the 18 E1 candidates passed all three filters. All 14 E1 candidates that passed filters 1 and 2 had negative effects under the confound-free contrast. The report calls them ecotype markers, not CD drivers. It attributes their apparent CD↑ status to feature leakage and compositional bias compounding within the within-ecotype analysis. [src: discoveries]

In E3, 3 of 15 candidates passed all three filters and were designated the trustworthy Tier-A candidates. [src: discoveries]
- *Mediterraneibacter gnavus*: within-substudy CD↑ +5.13, LinDA E3 +1.64. [src: discoveries]
- *Flavonifractor plautii*: within-substudy +1.89, LinDA +2.91. [src: discoveries]
- *Blautia wexlerae*: within-substudy +0.91, LinDA +2.00. [src: discoveries]

Per-ecotype Tier-A therefore shrinks from "33 candidates across both E1 and E3" to "3 candidates, E3 only." [src: discoveries]

### The C. scindens call

The report replaced the earlier "resolved" call. Under within-substudy confound-free analysis, *C. scindens* is genuinely CD↑ (pooled CLR-Δ +1.18, FDR 1e-8, 4/4 sign concordance), so H2c was directly contradicted. In NB04b, a leave-one-out refit excluded the test species from the ecotype definition. *C. scindens* then appeared CD↑ in both E1 and E3. The report identifies the NB04 nonsignificant call as a leakage self-selection artifact. [src: discoveries]

H2b (ecotype divergence) survived strongly, with permutation-null p = 0.000 (observed Jaccard 0.104 vs null mean 0.785 ± 0.054). The report concludes that the stratification divergence is real, but NB04's effect-size framing used the wrong statistic. [src: discoveries]

### Earlier preliminary call on C. scindens

The v2 preliminary IBD report (2026-03-28) called *C. scindens* CD-enriched at log₂FC = +2.67 from pooled Mann-Whitney differential abundance. The preliminary interpretation treated that enrichment as a false call. Subsequent repair established genuine CD enrichment, as the previous section shows, so the false-call reading is superseded. The same interpretation described *C. scindens* as a well-documented protective species. It produces secondary bile acids via 7α-dehydroxylation, activates TGR5, has ~79 % prevalence in healthy individuals and inhibits *C. difficile*. [src: discoveries] It proposed three mechanisms for the supposed false call. These are historical hypotheses, not the report's final explanation:
- Compositional artifact: Ruminococcaceae loss in severe patients inflates the relative abundance of surviving *C. scindens* strains. [src: discoveries]
- Strain heterogeneity: not all strains carry the `bai` operon, so species-level presence does not establish functional presence. [src: discoveries]
- Ecotype mixing: pooled analysis averages across patient subgroups with different microbiomes. [src: discoveries]

The earlier proposed fix was compositional-aware differential abundance (ANCOM-BC, MaAsLin2 or LinDA) run within patient ecotypes. Subsequent repair found this insufficient: within-ecotype differential abundance is invalidated for target selection, and only the within-substudy stream was independent of the ecotype definition. [src: discoveries] The report calls the episode the canonical example of why the project treats pre-computed `ref_*` tables as starting points requiring verification, not ground truth. [src: discoveries]

### Scope and next steps

The ecotype framework remains usable for patient stratification, and NB02 H1b stands. Only the within-ecotype differential abundance is invalidated for target selection. At the NB04b/NB04c stage, the repair affected the downstream Pillar 2 deliverables, including Tier-A scoring and cocktail draft preparation for UC Davis patients. At that stage E1 required a reformulated approach before NB05, because the within-ecotype differential abundance was not a usable target list. [src: discoveries] The report proposed three candidate approaches:
- Rebuild ecotypes on a functional (pathway or KEGG) feature matrix to break the taxonomic-feature leakage. [src: discoveries]
- Run within-substudy CD-vs-nonIBD stratified by ecotype as the primary analysis. This needs substudy × ecotype × diagnosis cells with at least 10 samples each, and their availability needs checking. [src: discoveries]
- Combine UC-vs-HC and CD-vs-HC as IBD-vs-control for power. [src: discoveries]

The full failure-repair arc and methodology lessons are in `projects/ibd_phage_targeting/FAILURE_ANALYSIS.md`. [src: discoveries] For the target-ranking context, see [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

## IBD gut ecotype modelling, cross-cohort portability and patient projection

In the ibd_phage_targeting project, taxonomic ecotypes were naturally cross-cohort-portable, while pooled metabolomic clusters separated completely by cohort rather than diagnosis. Cross-cohort metabolomic LOSO ARI (adjusted Rand index) was 0.000, against 0.113 for the taxonomic-ecotype baseline. The log also records two ways that projection and AUC can mislead: a classifier with AUC 0.80 agreed with the metagenomic projection for only 41 % of UC Davis patients, and a CLR+GMM projection put all 26 Kuehl samples in E3. [src: discoveries] The results come from this one project. See also [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]].

### Taxonomic ecotypes on curatedMetagenomicData

K=4 LDA-GMM consensus on 8,489 curatedMetagenomicData MetaPhlAn3 samples (5,333 HC + 3,156 IBD/other) gave four ecotypes. They align with published enterotype literature and separate disease from healthy samples. The selected ecotypes are described as E0 healthy, E1 Bacteroides2 disease, E2 Prevotella and E3 severe Bacteroides. [src: discoveries]

- E0, diverse commensal: 3,604 samples, with F. prausnitzii, R. bromii, B. uniformis and Bifidobacterium balanced. It holds 66.8 % of HC. [src: discoveries]
- E1, Bacteroides2 transitional: 2,601 samples, defined by P. vulgatus, B. uniformis and B. dorei. It holds 48 % CD, 58 % UC, 100 % T1D, 97 % T2D and 67 % nonIBD. [src: discoveries]
- E2, Prevotella copri enterotype: 920 samples, with P. copri at 28 %. It holds 16.9 % of HC and ~0 % disease, and is characterized as non-Western healthy. [src: discoveries]
- E3, severe Bacteroides-expanded: 1,364 samples, with P. vulgatus 14 % + B. fragilis 3.6 %. It holds 50 % CD, 40 % UC, 67 % IBD acute flare and 38 % CDI. [src: discoveries]

Healthy samples concentrate in E0 + E2 (84 % combined). CD and UC patients spread across E1 and E3 instead of sitting in one ecotype. The report calls this the patient-stratification signal for downstream within-ecotype analyses. The report reads the Bacteroides2 ecotype's link to both metabolic disease (T1D, T2D) and IBD as echoing the "low-diversity disease state" hypothesis. The file data/ecotype_assignments.tsv is described as the artifact downstream notebooks consume. [src: discoveries]

### Choosing K by cross-method agreement

LDA training perplexity and GMM BIC (on CLR + PCA-20) were both monotone with K and always preferred the largest K available. Five-fold held-out perplexity gave the same monotone signal at about 8.5K samples, so it could not separate overfitting from genuine structure. The discriminating signal was cross-method ARI between LDA and GMM at each K. It has peaks and valleys because the two methods agree only on K values that reflect real partitions. ARI peaked at K=7 (0.140) and K=4 (0.131). A parsimony rule, the smallest K within 0.02 of the peak, selected K=4. The report generalizes this to microbiome ecotype discovery with two different model families: prefer the K where they agree most, not the K each prefers individually. [src: discoveries]

### Metabolomic clusters fail across cohorts

Pooling HMP2 and Franzosa metabolomics on a 122 m/z-bridge metabolite panel and clustering with PCA + K-means K=4 gave clusters that separated completely by cohort, not by diagnosis. PC1 explained 79 % of total variance and was essentially the cohort batch effect. The LOSO ARI of 0.000 compares with the taxonomic-ecotype LOSO baseline of 0.113. [src: discoveries]

The report attributes the taxonomic portability to MetaPhlAn3 relative abundances being unitless and sum-to-1 per sample, a natural normalization across cohorts. Metabolite clustering instead inherits absolute-intensity scale differences between LC-MS runs. It needs explicit batch correction before PCA and K-means. The candidates listed are ComBat, SVA, RUV and within-method quantile normalization. [src: discoveries]

The report draws general rules from this:
- Compositional feature spaces (taxonomy, pathway fraction, MAG fraction) are usually portable as-is. [src: discoveries]
- Absolute-intensity spaces (mass spectrometry, RNA-seq counts, protein abundance) are not portable without batch correction. In pooled data the dominant axis of variation will be batch, not biology. [src: discoveries]
- Within-pooled bootstrap stability metrics are misleading when batch dominates, because they measure batch reproducibility, not biological reproducibility. [src: discoveries]

The failure is specific to cross-cohort portability. Within-cohort metabolite ecotypes may still be useful inside a single laboratory's pipeline. [src: discoveries]

### Classifier AUC overstated patient-level usefulness

A classifier trained on pooled HC and IBD samples to predict the K=4 ecotype from is_ibd, sex and age reached macro OvR AUC 0.80 in 5-fold CV. That exceeds the 0.70 passing threshold. Applied to UC Davis patients, who were 100 % IBD with is_ibd = 1 constant, it agreed with the NB02 metagenomic projection for only 41 %. It predicted E1 for 19/22 patients, because its dominant learned rule was "IBD → E1 most of the time", the marginal mode among IBD training samples. The AUC counted HC-versus-IBD separability. The UC Davis test needs the harder separation within IBD, E1 transitional versus E3 severe. Training-cohort OvR-AUC is therefore a weak proxy for patient-level usefulness when a strong cohort-axis variable is constant, or nearly so, in held-out patients. The recommended fix is to apply the classifier to an independent cohort with that variable held fixed and to treat agreement there as the translation-honest metric. [src: discoveries]

### Projecting across taxonomic classifiers

The held-out cohort used Kaiju NCBI-NR read classification, while the reference embedding used MetaPhlAn3 marker-gene relative abundance. [src: discoveries] The two methods behaved very differently.

- LDA on pseudo-counts was robust. Absence means not detected, so no abundance-scale or feature-completeness mismatch forces a projection coordinate. [src: discoveries] UC Davis Kuehl samples projected to E0, E1 and E3 in biologically plausible proportions (27 / 42 / 31 %). [src: discoveries]
- GMM on CLR + PCA was fragile. Kuehl detects only 54 % of training species, and 70 % of training species have no Kuehl detection. [src: discoveries] CLR imputes those zeros with a small pseudocount. PCA then places the sparse vectors in the region of one dominant Gaussian cluster, regardless of biology. [src: discoveries] All 26 Kuehl samples projected to E3 at GMM confidence > 0.97, which the report calls an artifact. [src: discoveries]

For cross-classifier projection, the report recommends pseudo-count or sparse-robust methods (LDA, MMvec) as primary. It would treat CLR-based methods (ANCOM-BC projection, GMM on CLR) as advisory at best. [src: discoveries]

### Slots Into

- [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]]: metabolomic clusters split by cohort (LOSO ARI 0.000 vs 0.113 for taxonomic ecotypes). Cross-method ARI picked K=4, and LDA projection survived a classifier mismatch that broke CLR+GMM. [src: discoveries]
- [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]]: the four ecotypes and their disease distributions give the stratification frame for downstream IBD analyses. [src: discoveries]

## Adversarial and standard review practice and multi-line corroboration

Standard review missed structural flaws that an independently spawned adversarial reviewer found, and a claim backed by several analytical lines is sturdier than one backed by a single test. The evidence comes mostly from the ibd_phage_targeting project, with a separate citation-checking lesson from gene_function_ecological_agora. [src: discoveries] These are digest entries, so each restates one project's result. They are single-project observations, not independent replications. See also [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]] and [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

### Standard review was over-optimistic where adversarial review found flaws

On ibd_phage_targeting, standard `/berdl-review` and adversarial review reached opposite verdicts on the same files. The standard reviewer (claude-sonnet-4) concluded "exceptional methodological sophistication" and "no critical issues." It recommended proceeding to Pillars 3–5 with the existing Tier-A candidate list. The adversarial reviewer was a general-purpose agent told to find flaws. It identified 5 critical issues and 6 important issues. [src: discoveries]

- Within-cluster DA leaked features. Samples were clustered on taxon abundances, and the same taxa were then tested within clusters. [src: discoveries]
- The hard-coded "RESOLVED" verdict logic treated nonsignificant results as positive evidence. [src: discoveries]
- The project made no confounder adjustment, although it cited Vujkovic-Cvijin 2020, which calls for one. [src: discoveries]
- A Jaccard of 0.14 was reported as supporting H2b without any null distribution. [src: discoveries]
- The ecotype framework had 48.9 % cross-method agreement and no external replication. [src: discoveries]

The report says `tools/review.sh` is the reviewer behind `/berdl-review` and `/submit`. It works with a "find-strengths-and-suggestions" framing inherited from `.claude/reviewer/SYSTEM_PROMPT.md`. The report describes the standard reviewer as excellent at surface flaws and suitable for routine submissions. Those flaws include missing sections, undocumented dependencies, broken figures and simple statistical errors. It describes the same reviewer as systematically weak at structural and inferential issues. These include selection-on-outcome confounding, missing null distributions, post-hoc choice of decision rules and narrative-versus-evidence mismatch. [src: discoveries]

The report recommends pairing `/berdl-review` with a separately spawned adversarial reviewer for any project whose conclusions inform downstream decisions. The two outputs should be reconciled before final synthesis. It proposes an optional `--adversarial` flag for `/submit` that would run both reviewers and produce a combined report. It keeps standard review as the right default for in-progress or iteration-mode work. [src: discoveries]

### The same pattern held at plan-revision scope

The report presents the NB04 → NB04b-h rigor-repair arc as establishing paired standard and adversarial review for notebook commits. It presents the v1.6 → v1.7 plan revision as extending that pairing to plans. The v1.6 plan was a Pillar 3 refresh after Pillar 2 closure, written by an experienced agent. Adversarial review read the plan, REPORT, FAILURE_ANALYSIS and the actual mart parquet. It found 4 critical and 10 important issues, which the report calls structurally analogous to NB04's failure pattern. [src: discoveries] Examples include:

- Feature leakage in the N14 dual-basis analysis, because the same-axis ecotype basis was leakage-poisoned. [src: discoveries]
- A "4-substudy meta-viable" claim inherited from NB04e without re-verification. For pathway data the count was actually 3+1. [src: discoveries]
- H3a thresholds without null distributions. [src: discoveries]
- An H3a-new label of "butyrate-producer ↔ pathobiont", although 4 of 6 named anchors were not actually butyrate producers. [src: discoveries]
- H3b strain-adaptation, which collapses to species level on cMD by construction. [src: discoveries]
- H3e, which has n=67 across 3 sites, not the 130-subject HMP2. [src: discoveries]

Some features recurred in both NB04 and v1.6, and adversarial review caught them while standard review did not:

- Effect-size thresholds lacked null distributions (NB04: Jaccard 0.14; v1.6: |ρ| > 0.4). [src: discoveries]
- Substudy or cohort sample-size claims did not match the data on inspection. [src: discoveries]
- Hypothesis labels did not match the operationalized test. In NB04, "H2c RESOLVED" treated a nonsignificant result as positive. [src: discoveries]
- Same-axis feature leakage occurred in stratified analyses. NB04 clustered on taxa and tested taxa. v1.6 stratified pathway DA by pathway-feature ecotype. [src: discoveries]
- The falsifiability rule "≤ 5 categories of 7" is loose enough to pass on random allocation. [src: discoveries]

The report reads these as mostly failures of pre-registration discipline. The questions are the actual sample size given the data, the null distribution behind any positive claim, and what each threshold means under that null. [src: discoveries]

The report argues that catching these at plan scope is cheaper. NB04 → NB04b-h took 7 notebooks, and v1.6 → v1.7 took a single plan-edit pass. Its rule is that a plan whose downstream notebooks will support clinical, experimental or external claims should get both reviews. Standard review mostly catches surface flaws. Adversarial review catches structural and inferential ones: feature leakage, missing nulls, hard-coded verdict logic, sample-size overclaims and label-versus-data mismatches. The operational pattern is `bash tools/review.sh <project> --type plan` for the standard review. A general-purpose agent with a find-flaws brief does the adversarial review. Both are reconciled before notebook execution. [src: discoveries]

### Multi-line corroboration protects against single-test failure

ibd_phage_targeting produced two independent six-line cross-corroboration narratives from one dataset. Each showed the same biological claim at several analytical granularities. [src: discoveries]

- **Iron acquisition:** a per-actionable MIBiG lookup, sample-level pathway × species attribution, cohort-level pathway-class enrichment, sample-level species × pathway co-variation, genomic BGC content, and AIEC literature. [src: discoveries]
- **Bile-acid 7α-dehydroxylation:** within-carrier pathway DA, subject-level metabolite DA, a paired sample-level substrate–product signature, an informative strain-level null, and mechanism literature. [src: discoveries]

The report's rule is that a claim with multi-line convergence across granularities is robust against single-test failures. It says this applies to any "is this signal real?" question in microbiome research where several modalities exist: taxonomy, pathway, metabolomics, BGC and strain. [src: discoveries] This is the report's own assertion, drawn from one project.

### Reviewer-cited papers need full verification

Across 9 adversarial review rounds in gene_function_ecological_agora, the report found two distinct citation-quality failure modes: PMID-hijacking and author-list hallucination. [src: discoveries]

- **PMID-hijack.** In REVIEW_5, a Mendoza 2020 citation used PMID 32160912, which actually points to a Persian quality-of-life paper. [src: discoveries] In REVIEW_7, a Burch 2023 citation used PMID 37279472, which actually points to a COVID sense-of-coherence paper. [src: discoveries]
- **Author-list hallucination.** In REVIEW_8/9, Burch 2023 was listed with "Dykhuizen DE" as an author. PubMed verification of DOI 10.1093/gbe/evad089 gives the actual authors as Burch CL, Romanchuk A, Kelly M, Wu Y and Jones CD. [src: discoveries]

Automatic DOI verifiers catch the PMID-hijack mode, but author-list hallucination needs manual PubMed article-metadata verification. The generalizable rule covers any reviewer-cited paper with a load-bearing claim, meaning one that, if true, would substantially undermine a project finding. Its author, title, journal and PMID/DOI should all be verified through PubMed, not merely checked for a DOI that resolves. The project-level memory for this practice is `feedback_adversarial_verify_before_acting.md`. [src: discoveries]

## KBase Data Lakehouse database coverage and data-mart documentation

The report found that historical static inventory files understated the [[entities/kbase-data-lakehouse|KBase Data Lakehouse]] catalog. They omitted several databases that matter for gut-microbiome and phage work. [src: discoveries] It also records a documentation convention from the CrohnsPhage data mart. The evidence is a project-level digest of catalog observations and a recommended convention.

### Catalog discovery and omitted databases

For current discovery, the report recommends the access-aware helpers get_databases, get_tables and get_table_schema from berdl_notebook_utils. It also notes that PhageFoundry has 7 databases in the tenant, not the 5 documented. [src: discoveries]

The databases the report lists as omitted from the static inventories are:

| Database | What it holds, per the report |
|---|---|
| kescience_mgnify | EBI MGnify, a metagenomics service relevant to IBD-cohort cross-validation. The name is `mgnify`, not `magnify`, so `ke_science_magnify` is a mis-recalled name [src: discoveries] |
| phagefoundry_ecoliphages_genomedepot | An E. coli phage genome collection, directly relevant for AIEC targeting. A duplicate `_genomedepot` variant also exists [src: discoveries] |
| kescience_interpro | InterPro domain annotations, a primary source for virulence-factor classification [src: discoveries] |
| kescience_pubmed | Literature text mining, a sibling of kescience_paperblast [src: discoveries] |
| pangenome_bakta | A separate Bakta-pangenome slice, distinct from kbase_ke_pangenome [src: discoveries] |
| arkinlab_microbeatlas | 464K global 16S samples, a useful prevalence and biogeography baseline [src: discoveries] |
| protect_integration | A second Protect-tenant database beyond protect_genomedepot [src: discoveries] |
| u_kazakov__klebsiella_genomedepot and u_kazakov__strain_modelling | User-owned Klebsiella phage-host work, worth checking with the owner [src: discoveries] |

### Data-mart documentation convention

The report presents the UC Davis / Arkin CrohnsPhage data mart as a model for documenting large local data marts. It ships three kinds of YAML file:

- `lineage.yaml` holds ETL provenance, a changelog and known gaps.
- `schema_overview.yaml` holds the table inventory by category.
- Per-table YAML dictionaries list columns, dtypes, null counts, unique counts and sample values. [src: discoveries]

The mart also has a `ref_missing_data_codes` table. Its sentinel codes, such as `PENDING_DAVE_LAB`, `PENDING_KUEHL` and `PENDING_HMP2_RAW`, distinguish real NULLs from known-pending data. The report states that this pattern makes large local marts agent-readable without any live queries. [src: discoveries]

## ENIGMA subsurface sites: plume mapping and contamination-function tests

In the Subsurface Observatory (SSO) well grid, 16S community similarity tracks a contamination plume at meter scale; this is a single-grid result. In the contamination-functional project, primary tests were null, and the one positive defense signal is exploratory and depends on mapping coverage. [src: discoveries] See also [[entities/subsurface-observatory-well-grid]] and [[entities/enigma]].

### SSO plume mapping with 16S communities

The 3×3 SSO well grid shows community structure that follows the plume at meter scale. The report concludes that 16S community data can delineate subsurface contamination flow paths at sub-decameter resolution. [src: discoveries]

- The grid spans about 6 m and shows significant distance-decay (Mantel ρ=0.323, p=0.029). The east-west axis drives it, not the hillslope gradient. [src: discoveries]
- Wells U3-M6-L7 form a diagonal corridor that shares community composition along the NE→SW plume flow path. [src: discoveries]
- Genus-level functional inference maps the thermodynamic redox ladder (denitrification → iron reduction → fermentation) onto the physical grid. [src: discoveries]
- Well M5 hosts a *Rhodanobacter* denitrification hotspot (7.7%) at the plume mixing zone. [src: discoveries]
- Groundwater communities were temporally stable over 9 days (well R²=49.9%, date R²=0.8%). [src: discoveries]

*Candidatus* Nitrosotalea (an archaeal ammonia oxidizer) and *Sideroxydans* (an iron oxidizer) co-occur almost perfectly across the 9 wells (ρ=+0.95), concentrated at U3. The report calls both chemolithotrophs that exploit reduced compounds arriving in the plume. It suggests the tight coupling reflects a shared niche at the oxic plume fringe. That niche explanation is a suggestion, not a tested result. [src: discoveries]

For the SSO campaign, 221 METALS/ICTOC/ISOTOPES/NH3NO2 sample tubes are registered in ENIGMA CORAL (`sdt_sample`). Zero `Assay Geochemistry` processes are linked, and the measurement values were never ingested into the KBase Data Lakehouse. The report calls these missing measurements the key validation dataset for the plume model. [src: discoveries]

### Contamination and functional potential: null primary tests

The primary tests were null. A defense signal appeared only in coverage-aware sensitivity models, and it did not survive as a confirmatory result. [src: discoveries] This fits the framing in [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

**Primary and sensitivity tests.** With 108 overlap samples, primary univariate associations were non-significant for defense, stress, metabolism and mobilome outcomes in both mapping modes. Adding mapped-coverage-aware sensitivity models made the contamination-defense association significant. Coverage-adjusted OLS (ordinary least squares) gave contamination p = 3.98e-4 relaxed and 3.54e-3 strict. In the high-coverage subset, Spearman p was 0.0207 relaxed and 0.0098 strict. The report says this strongest signal depends on mapping coverage and model specification and is not broad across outcomes. [src: discoveries]

**Global correction.** After explicit confirmatory versus exploratory labels and global BH-FDR (Benjamini-Hochberg false discovery rate) across all reported p-values, the confirmatory genus-level defense Spearman tests stayed null (p=0.546/0.483; q=0.862/0.849). The strongest surviving signal was exploratory: the relaxed coverage-adjusted defense model kept q=0.046. The strict model and other sensitivity signals attenuated above q<0.1. The report therefore says to prioritize null confirmatory evidence and frame positive results as exploratory. [src: discoveries]

**Contamination-index robustness.** The confirmatory defense endpoint was re-tested under four index constructions: all-metals composite, uranium-only, top-3 variance metals, and PCA-PC1. None gave a significant association after FDR (false discovery rate) correction (all q=0.546 across 8 confirmatory-variant tests). The report concludes the null is not an artifact of one contamination-index formulation. [src: discoveries]

### Mapping-mode and taxonomy limits

**Strict versus relaxed mapping.** When strict and relaxed modes were computed independently in NB02, 1,140 of 1,590 genus-feature pairs differed between modes (~71.7%). Site stress scores differed for all 108 samples. The report says the sensitivity is analytically meaningful and should not be approximated by copied feature tables. [src: discoveries]

**Species-proxy mode.** `enigma_coral.ddt_brick0000454` currently provides taxonomy through Genus, with no species or strain rows. A species-proxy mode (`species_proxy_unique_genus`) keeps only unique genus-to-single-GTDB-clade mappings. It retained 150 genera, but mean mapped abundance fell to 0.031, against 0.343 in the strict and relaxed genus modes. In this low-coverage regime the defense trend was positive but non-significant (rho=0.169, p=0.081). The report concludes that true species-level gains likely require higher-resolution ENIGMA taxonomy or metagenomic mapping. [src: discoveries]

## Plant-associated bacteria: dual-nature, compartment effects and PGP gene ecology

The discoveries log reports that most plant-associated bacteria carry both plant growth-promoting (PGP) and pathogenic markers, that plant compartment is the dominant axis of functional differentiation, and that PGP genes are mostly core and vertically inherited. The results come from two projects, plant_microbiome_ecotypes and pgp_pangenome_ecology. They are summarized here as the log states them, without further tests. [src: discoveries]

### Dual-nature bacteria

The log classified 25,660 species into beneficial, pathogenic, dual-nature and neutral cohorts. It found that most plant-associated species carry both PGP and pathogenic marker genes, and it gives the dual-nature share as 60-85%. The log reads this as a challenge to the binary beneficial/pathogenic framework. It suggests that most plant-microbe interactions are context-dependent rather than fixed. [src: discoveries]

### Compartment effects

PERMANOVA shows that plant compartment explains 53% of the variance in microbial functional profiles (R²=0.53, pseudo-F=235, p=0.001). Root is the most functionally specialized compartment. The log concludes that compartment is the dominant driver of functional differentiation. [src: discoveries]

ACC deaminase (acdS) is the strongest single compartment-specific marker. Its odds ratio (OR) is 69.3 in root-associated species. The log describes it as consistent with a role in modulating plant ethylene signaling at the root interface. [src: discoveries]

Co-occurring plant-associated genera show functional redundancy rather than complementarity (permutation p=1.0, Cohen's d=-7.54). The log concludes that environmental filtering dominates niche partitioning in community assembly. On this reading, compartments select a common functional toolkit rather than complementary specialists. [src: discoveries]

### Core genome status and mobile elements

In plant_microbiome_ecotypes, PGP genes are 64.6% core genome versus 45.2% for pathogenic genes (Mann-Whitney p=3.4e-125). The log suggests that beneficial functions are under stronger purifying selection. It also suggests they are more deeply embedded in bacterial evolutionary history than pathogenic capabilities. [src: discoveries]

Species with singleton marker gene clusters are 16x more likely to carry transposase/integrase singletons (OR=15.95, p=8.8e-20). The log suggests that recently acquired plant-interaction genes arrive by horizontal gene transfer (HGT) on mobile genetic elements. [src: discoveries]

After phylogenetic control, 50 novel eggNOG ortholog groups distinguish plant-associated from non-plant species. The top hit is COG3569 (OR=6.01, phylogenetically controlled). The log treats these as candidate plant–microbe interaction gene families not confounded by shared evolutionary history. [src: discoveries]

### PGP gene ecology across GTDB species

Across 27K GTDB species, pqqC (phosphate solubilization) and acdS co-occur at OR = 7.24, far stronger than any other PGP gene pair. Both are enriched in soil/rhizosphere environments: acdS has OR = 7.0 and pqqC has OR = 2.9. [src: discoveries]

All 13 PGP genes tested are predominantly core, with 29.7% mean accessory versus 53.2% genome-wide. The log reads this as rejecting the HGT hypothesis and indicating vertical inheritance. This sits alongside the singleton–mobile-element link above. That link concerns recently acquired singleton genes, not the PGP genes as a whole. [src: discoveries]

Nitrogen fixation (nifH) forms a separate ecological guild. It is negatively associated with pqqC and hcnC and depleted in soil relative to aquatic environments. The trp→ipdC coupling (OR = 2.81) holds in non-soil species but reverses in soil species. The log attributes this to soil PGPB acquiring tryptophan exogenously from root exudates, which is its explanation rather than a measurement. [src: discoveries]

### Practical pitfall

Running `jupyter nbconvert --execute` on notebooks that call `spark.sql(...).toPandas()` on large result sets kills the kernel (DeadKernelError). The log's workaround is cache-check logic in Spark cells, so nbconvert can run locally from cached CSVs after the initial JupyterHub run. Live Spark outputs should be captured interactively on JupyterHub. [src: discoveries]

## Antimicrobial resistance genes across environments, strains and fitness costs

This section covers five AMR results from the Discoveries Log: how resistance mechanisms vary by environment, which cellular processes sit near AMR genes in fitness data, a uniform fitness cost of AMR genes, how AMR genes vary between strains, and how resistance islands cluster. [src: discoveries] Each result is stated by the log for a single named analysis.

### Environmental distribution of resistance

Resistance mechanism composition depends strongly on environment across 14,723 species in amr_environmental_resistome. Efflux pumps make up 21% of AMR in human gut species but 1% in aquatic species (η²=0.127). Metal resistance makes up 45% of AMR in soil/aquatic species but 6% in human gut species (η²=0.107). [src: discoveries]

Clinical species carry 68% accessory (acquired) AMR, against 43% in soil species. Within 823 multi-environment species, clinical strain fraction predicts total AMR (rho=0.465, p=2.2e-45). Klebsiella pneumoniae has 1,115 AMR clusters across 13,637 genomes, and only 7 are core. All findings survive family-level phylogenetic control, with 20/141 families significant. The report calls this the largest genomic AMR-environment analysis to date, extending Gibson et al. (2015, 6K genomes) by 50×. [src: discoveries]

### Cofitness networks around AMR genes

In amr_cofitness_networks, cofitness analysis of 801 AMR genes across 28 organisms finds neighborhoods enriched for flagellar motility (GO:0071973, 5 organisms, FDR<0.05). The neighborhoods are also enriched for flagellum assembly (GO:0044780, 5 orgs), histidine biosynthesis (GO:0000105, 3 orgs), and tryptophan biosynthesis (GO:0000162, 3 orgs). [src: discoveries]

Annotation source decides whether this signal is visible. Old Fitness Browser SEED annotations show no enrichment (0/280 significant). Only InterProScan GO annotations, with 68% coverage, reveal it. [src: discoveries] See [[concepts/annotation-coverage-and-resolution-in-genome-wide-cofitness-analysis]] for the wider issue.

Support networks are organism-specific: cross-mechanism Jaccard is 0.375, against 0.207 within mechanism (MWU p=4.3e-13). AMR genes sit in larger-than-average ICA modules, with median 46 versus 27 (p=1.7e-8). The report suggests that co-regulation with motility and biosynthesis means AMR costs reflect competition for the proton motive force. This is an interpretation, not a measured result. [src: discoveries]

### Fitness cost of AMR genes

In amr_fitness_cost, a random-effects meta-analysis of 801 AMR genes across 25 organisms gives a pooled fitness shift of +0.086 [+0.074, +0.098] when the genes are knocked out. All 25/25 organisms are positive. [src: discoveries] This cost shows no dependence on three factors:

- Mechanism: KW p=0.89. [src: discoveries]
- Conservation: core and accessory genes do not differ (p=0.33). [src: discoveries]
- Annotation tier: bakta_amr and keyword assignments do not differ (p=0.26). [src: discoveries]

The report suggests that compensatory evolution has equalized costs to an irreducible floor. This is a hypothesis. [src: discoveries]

Mechanism does predict conservation status. Metal resistance genes are 44% accessory versus 13% for efflux genes (χ²=69.3, p=1.4e-13). The report concludes that acquisition history, not cost, determines whether AMR genes are core or accessory. [src: discoveries]

Cost does depend on antibiotic and mechanism in one respect. Broad-spectrum efflux genes show a stronger antibiotic-dependent fitness flip than narrow-spectrum enzymatic inactivation genes (+0.094 vs −0.001, MWU p=0.007). [src: discoveries]

### Strain-level variation

Mantel tests across 1,261 species in amr_strain_variation show stronger phylogenetic signal for non-core (acquired) AMR genes (median r=0.222) than for core (intrinsic) genes (median r=0.117), with paired t-test p=7.0e-16. The report reads this as contradicting the standard model of phylogenetically random acquisition by HGT (horizontal gene transfer). In its reading, lineages stably maintain and vertically inherit acquired resistance, which creates clonal AMR lineages. This comparison has a caveat. Core genes have near-zero Jaccard variance by definition (≥95% prevalence), which partly suppresses their distance-based signal. [src: discoveries]

Across 1,305 species and 180,025 genomes, AMR gene-species occurrences are 51.3% rare (≤5% prevalence), 41.3% variable (5-95%), and only 7.5% fixed (≥95%). Median pairwise Jaccard distance between strains is 0.435, so strains of a species share less than 60% of their AMR repertoire. Atlas Core genes are 77% fixed within species. Singletons are 79% rare. The report takes both figures as validating the cross-species conservation classification at strain resolution. [src: discoveries]

### Resistance islands

The report describes resistance islands as widespread, in 54% of species with a mean of 6.2 genes. It detects 1,517 islands across 705/1,305 species, with mean phi coefficient 0.827, which indicates tight co-occurrence. Of these islands, 88% contain multiple resistance mechanisms, most commonly efflux plus enzymatic inactivation. The largest island has 43 genes. The report states that these multi-mechanism islands provide coordinated defense against multiple drug classes. [src: discoveries]

### Pangenome openness

AMR variability weakly anti-correlates with pangenome openness (Spearman rho = -0.193, p = 2.2e-12). This was unexpected, because open-pangenome species show slightly lower AMR variability. The report proposes an explanation: open-pangenome species may accumulate more rare or singleton AMR genes below the 5% threshold. That would deflate the variability index, which measures the 5-95% zone. [src: discoveries] See [[concepts/pangenome-openness-and-its-correlates]].

## Dark genes: annotation resistance, fitness evidence and prioritization

In truly_dark_genes, modern annotation reclassifies most Fitness Browser (FB) dark genes, and a smaller group stays classed as hypothetical proteins. In functional_dark_matter, most dark genes carry converging evidence, so the report names experimental validation as the bottleneck. [src: discoveries] See [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]] for the wider question.

### Annotation resistance

#### How much dark matter resists reannotation
Only 16.3% of dark matter resists modern annotation. Of 39,532 FB dark genes with pangenome links, bakta v1.12.0 reclassifies 33,105 (83.7%). Just 6,427 remain truly dark, because both FB and bakta call them hypothetical protein. [src: discoveries] See [[entities/bakta]].

#### Properties of truly dark genes
Truly dark genes differ structurally from the comparison genes:
- They are shorter (121 vs 194 aa). [src: discoveries]
- They are less conserved (43% vs 73% core). [src: discoveries]
- They have fewer orthologs (29% vs 64%). [src: discoveries]
- They show higher GC deviation (d=0.247). [src: discoveries]

The report calls these properties consistent with recent horizontal gene transfer (HGT) outpacing annotation databases. This is an interpretation, not a direct test. [src: discoveries]

In the report, 41% of neighbors of truly dark genes are also hypothetical. It also gives 12% as within 2 genes of mobile elements (transposases, integrases, phage proteins). The report suggests that dark genes concentrate in recently acquired genomic islands rather than being randomly distributed. [src: discoveries]

#### Partial clues
Only 246/6,427 (3.8%) truly dark genes have zero annotation clues. 84.7% have database cross-references. 43.5% have eggNOG hits, though 55% of COG assignments are "S"/unknown. 29.3% have cross-organism orthologs. 9.5% are in ICA fitness modules. [src: discoveries] See [[entities/independent-component-analysis-fitness-modules]].

### Fitness evidence

#### Conditions
The stress hypothesis was rejected. Truly dark genes with strong fitness phenotypes are depleted in stress conditions (OR=0.53, p<0.001), contrary to expectation. Here OR is the odds ratio. These genes are enriched in nutrient, mixed community and iron conditions. The report suggests novel metabolic or inter-species interaction functions rather than stress responses. [src: discoveries]

#### Conservation across taxa
In functional_dark_matter, 55.9% of dark gene ortholog groups (OGs) are kingdom-level, present across multiple phyla. Full pangenome analysis of 27,690 species (NB11b) found species counts from 1 to 27,482 (median 135). The top-ranked unknowns (COG0468, COG0443, COG0491) are present in virtually all sequenced bacterial genomes yet have zero functional evidence. [src: discoveries]

Only 4,273 of 57,011 dark genes (7.5%) fall in T1 Void, with zero evidence. The largest class is T4 Penumbra, with 22,500 genes (39.5%). These have 3-4 converging lines of evidence: fitness phenotype, domain annotation, ortholog group and module membership. The report concludes that the key bottleneck is targeted experimental validation, not computational inference. [src: discoveries]

#### Ecological validation
Across 47 testable dark gene clusters, 29 (61.7%) show directional concordance between lab fitness condition and carrier genome environment (Fisher's combined p=0.031). Independent validation with NMDC data confirmed all 4 pre-registered abiotic predictions (nitrogen, pH, and anaerobic versus dissolved oxygen). It also confirmed all 7 pre-registered trait predictions. The report calls this the first systematic evidence that FB lab phenotypes reflect real ecological function. It presents the result as validating fitness data as a proxy for in situ importance. [src: discoveries]

#### Cross-organism concordance
65 dark gene OGs show conserved fitness effects across 3+ organisms. Their concordance is statistically indistinguishable from that of annotated genes (Mann-Whitney p=0.17). Motility-related dark genes show the strongest concordance. The report suggests this reflects conserved but incompletely annotated chemotaxis machinery. [src: discoveries]

### Prioritization of organisms

#### Shewanella MR-1 and the two routes
Shewanella MR-1 contributes 25/100 top fitness-active candidates. It has 587 scored dark genes. It covers 20.8% of the top-500 in just 3 experiments (stress, nitrogen, carbon). The report attributes this to deep condition coverage (121 conditions), a large dark gene complement, and 142 genes with |fit| >= 4. [src: discoveries]

For conservation-weighted prioritization (Route B), S. meliloti ranks first, with 1,630 OGs and 195 kingdom-level gaps. The report credits its broader coverage of conserved unknowns. The evidence-weighted Route A (NB09) and Route B (NB11) covering sets each select 42 organisms covering ~95% of priority. They share 39 organisms. Route A puts MR-1 first for deep condition evidence, and Route B puts S. meliloti first for the most kingdom-level gaps. The report says this complementarity enables targeted hypothesis testing (Route A) and novel function discovery (Route B) from largely the same organism set. [src: discoveries] See [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]].

#### Extended covering set
Adding 25 non-FB organisms (Bacillota, Actinomycetota, Campylobacterota) selects 50 organisms spanning 6 phyla, versus 4 for FB-only selection. P. aeruginosa PAO1 ranks #1 with 3,713 OGs. M. tuberculosis reaches #6, the first Actinomycetota. B. subtilis and S. aureus are not selected, because their kingdom-level OGs are already covered by selected Pseudomonadota. The report says they remain valuable for studying genes in native Gram-positive context but add no unique OG coverage. [src: discoveries]

## Annotation source comparison: Bakta, eggNOG and lanthanide markers

The discoveries log compares Bakta and eggNOG annotations across 132.5M gene clusters, and it compares them on lanthanide marker genes in pangenomes. Bakta and eggNOG complement each other, and neither replaces the other. The lanthanide marker results come from NB01 calibrations. [src: discoveries] See [[concepts/annotation-source-disagreement-and-coverage]] and [[entities/bakta]] for the wider context.

### Coverage: complementary sources

The bakta_reannotation project compared bakta v1.12.0 with eggNOG-mapper across 132.5M gene clusters. EggNOG has higher coverage for enrichment-style annotations: COG 51% vs 8.2%, KEGG 38.5% vs 17.3%, and Pfam 63% vs 7.7%. Bakta has higher coverage for GO terms (15% vs 7.4%) and product descriptions (71.2% vs 70.4%). Bakta also provides UniRef50 links, at 79.2% coverage, which eggNOG does not. The union raises "any functional annotation" coverage from ~70% to 77.3%. Bakta rescues 11.2M clusters (of 39.2M) that eggNOG misses entirely. For now, the report considers eggNOG the better source for COG/KEGG/Pfam enrichment analysis. [src: discoveries]

### Why Bakta's COG/KEGG/Pfam coverage is low

The report treats the low coverage as a design consequence, not a bug. It attributes confirmation to Bakta developer Oliver Schwengers across GitHub issues #350, #385, #391 and #393. [src: discoveries] The stated reasons are:
- Bakta's PSC database is optimized for product descriptions, not functional categories. Only ~14% of PSC entries have COG and ~19% have KEGG. [src: discoveries]
- COG 2024 no longer provides representative sequences. This forces Bakta to use a lossy indirect WP accession→IPS→PSC mapping. [src: discoveries]
- Bakta runs HMMER only on hypotheticals (~7.7%), so the 92% with PSC matches never get Pfam searched. [src: discoveries]
- Bakta's PSC uses DIAMOND fast mode, while eggNOG uses HMM-based ortholog assignment, which the report describes as more sensitive. [src: discoveries]

The developer planned to integrate eggNOG into PSC representatives (issue #325). This may have partly happened in DB v6.0, but with limited impact. The report also states that the Arche benchmark paper (Alonso-Reyes & Albarracin 2025, PMID 40811208) independently confirmed Bakta's conservative annotation transfer relative to other tools. [src: discoveries]

### UniRef50 bridge and Spark caveat

The Bakta UniRef50 bridge has limited value with the current UniProt content of the KBase Data Lakehouse. Only 33.3% of Bakta's 17.6M distinct UniRef50 IDs exist in `kbase_uniprot.uniprot_identifier`. For matched IDs, the bridge reaches RefSeq (71%), OrthoDB (46%), STRING (40%) and KEGG (36%). GO, EC, InterPro and Pfam are missing from the bridge, and importing full UniProt would unlock them. [src: discoveries]

`kbase_uniprot.uniprot_identifier` has 2.5B rows. Any join that touches it can exceed `spark.driver.maxResultSize` (1GB) via broadcast exchange. The report's fix is `SET spark.sql.autoBroadcastJoinThreshold = -1`, which forces sort-merge joins. [src: discoveries]

### Lanthanide markers: annotation source changes the answer

#### Lanmodulin

NB01 calibration on 134K pangenome genomes found that the two lanmodulin annotation sources disagree completely. Bakta product='Lanmodulin' flags 62 genomes, all in α-Proteobacterial methylotroph clades: Beijerinckiaceae *Methylobacterium*, Acetobacteraceae BOG-930 and Hyphomicrobiaceae. eggNOG Preferred_name='lanM' flags 505 additional genomes, none of them also bakta-validated. These are concentrated in unrelated gut Bacillota. The examples are *Streptococcus pneumoniae* 10, *Blautia_A wexlerae* 9, *Enterococcus faecalis* 8 and *Ruminococcus_B gnavus* 8. [src: discoveries]

The report suggests the eggNOG Preferred_name is a stale or seed-ortholog mislabeling, not a true homology call. It recommends using bakta product='Lanmodulin' exclusively for Lakehouse pangenome lanmodulin analyses and treating eggNOG Preferred_name='lanM' as zero-information. [src: discoveries]

#### xoxJ

K02030 is the KEGG ortholog (KO) for "amino acid ABC transporter substrate-binding protein", a generic family. Filtering eggNOG by `KEGG_ko LIKE '%K02030%'` returns 46,369 hits across nearly every phylum, almost none of them xoxJ. The specific bakta product call ("rare earth element methanol dehydrogenase accessory protein XoxJ") matches just 61 genomes. The report recommends the bakta product or eggNOG Preferred_name='xoxJ' for xoxJ analyses. It says K02030 should never be used as a xoxJ proxy. [src: discoveries]

#### xoxF

KEGG K00114 is broader than the bakta product, and the two capture different subsets. Of 5,092 genomes carrying any xoxF marker, only 418 (8%) hit both eggNOG K00114 and bakta Lanthanide-dependent methanol dehydrogenase-family products. The eggNOG-only set (3,272 genomes) appears to include bakta entries labeled `Putative dehydrogenase XoxF`, which the report's regex did not match. It also appears to include other generic dehydrogenases that hit K00114. The bakta-only set (1,402) includes lanthanide-dependent *ethanol* dehydrogenase variants that the KEGG KO filter excludes. The report recommends reporting xoxF results both ways, with the eggNOG-K00114 set as primary and either-source as inclusive. It also recommends disclosing the gap and never giving a single xoxF count without naming the source. [src: discoveries]

## Environment versus phylogeny in gene content, and AlphaEarth embedding biases

Phylogeny usually outweighs environment in explaining gene content, and clinical sampling bias shapes what AlphaEarth embeddings can show. The reanalysis that tested clinical bias as an explanation for the weak environment signal did not support it. [src: discoveries] See [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]] and [[entities/alphaearth-environmental-embeddings]] for the wider context.

### Phylogeny versus environment in gene content

Across 172 species with sufficient data in the ecotype_analysis project, phylogeny usually dominated. The median partial correlation was 0.0143 for phylogeny and 0.0025 for environment. Phylogeny dominated in 60.5% of species and environment in 39.5%. The report found no significant difference between environmental bacteria, where latitude/longitude is meaningful, and host-associated bacteria (p=0.66). [src: discoveries]

Pangenome openness did not explain these effects. Open pangenomes, defined by low core fraction, showed no significant relationship with the environment effect (rho=-0.05, p=0.54) or the phylogeny effect (rho=0.03, p=0.73). The pangenome table already holds no_core, no_aux_genome, no_singleton_gene_clusters and no_gene_clusters, so they need no recomputation from gene_cluster. ANI queries for all 13K+ genomes in one IN clause fail or time out, so ANI must be queried species by species. [src: discoveries] See also [[concepts/pangenome-openness-and-its-correlates]].

### Clinical bias does not explain the weak environment signal

An earlier entry proposed that clinical bias may partly explain the weak environment signal (median partial correlation 0.0025). The ecotype_env_reanalysis replaced that proposal. It had hypothesized that bias explained the weak effect (median partial correlation 0.003). Stratifying 213 species by dominant environment type (47% human-associated, 21% environmental) showed the opposite. Human-associated species had higher median partial correlations (0.084) than environmental species (0.051), with Mann-Whitney p=0.83. The report concludes that phylogeny dominates regardless of sample environment. It also concludes that the geographic signal in embeddings and the environment-gene content relationship are distinct phenomena. [src: discoveries]

A genome-level classification supports this. It harmonized isolation_source from 5,774 values into 12 categories. By that classification, 106/224 ecotype species are majority human-associated (gut + clinical). Only 47/224 (21%) are majority environmental (Soil, Marine, Freshwater, Extreme, Plant). The report calls this more systematic than the original manual species-level categorization. It says the classification confirms the clinical bias but shows the bias does not confound the ecotype results. [src: discoveries] See [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].

### AlphaEarth embeddings: geographic signal depends on sample type

Environmental genome pairs (Soil, Marine, Freshwater, Extreme, Plant) show a 3.4x ratio in embedding cosine distance between nearby (<100 km, mean=0.27) and far (>10K km, mean=0.90) pairs. Human-associated samples (gut, clinical) show only a 2.0x ratio (0.37 vs 0.75). The report attributes this to hospitals worldwide having similar satellite imagery of the urban built environment; that is its explanation. The pooled all-samples curve (2.0x ratio) is dominated by the 38% human-associated fraction. The report says it substantially underestimates the true geographic signal. It recommends stratifying any analysis that uses AlphaEarth embeddings as environment proxies by sample type, or at minimum excluding human-associated samples. [src: discoveries]

### Sampling bias and data quality in the AlphaEarth genomes

Of 83,287 genomes with AlphaEarth embeddings, 38% are human-associated (clinical 20%, gut 16%, other 2%). Environmental categories are much smaller: soil 7%, marine 7%, freshwater 7%. The report attributes this to NCBI's bias toward pathogen sequencing. It says clinical isolates have good geographic metadata from epidemiological tracking. [src: discoveries]

Some coordinates may be institutional addresses. 30,469 genomes (36.6%) cluster at coordinates with >50 genomes of >10 species. [src: discoveries] Several flagged locations are legitimate field sites:
- Rifle, CO, with 1,883 genomes, is a DOE IFRC site. [src: discoveries]
- Saanich Inlet, with 1,529 genomes, is an oceanographic time series. [src: discoveries]
- Siberian soda lakes, with 812 genomes, are extremophile campaigns. [src: discoveries]

The report says the heuristic needs refinement. It proposes checking isolation_source homogeneity at each location to separate field sites from institutional addresses. [src: discoveries]

In the same dataset, 3,838 of 83,287 genomes have NaN in at least one of the 64 embedding dimensions. The cause is unclear. It may be missing satellite imagery or coordinates outside satellite coverage, such as polar regions or ocean. These genomes must be filtered before any embedding-based analysis. [src: discoveries]

## Pangenome composition: COG partitioning and orphan pangenomes

The 12 pangenomes without matching species clades are mostly obligate symbionts. A COG analysis of 32 species across 9 phyla finds a consistent "two-speed genome". The report also gives mechanistic readings of the pattern: it asserts that horizontal gene transfer (HGT) is the primary innovation mechanism, and it takes the phylum-wide consistency to suggest deep evolutionary constraint. [src: discoveries]

### Orphan pangenomes

The 12 pangenomes without matching species clades are mostly obligate symbionts. The set includes Portiera aleyrodidarum, a whitefly symbiont. It also includes Profftella armatura, a psyllid symbiont. Other members are uncultivated lineages with UBA, TMED and SCGC prefixes. The report calls these valid pangenomes that were filtered from species metadata because of single-genome status. [src: discoveries]

### Two-speed genome across species

The COG analysis covers 32 species across 9 phyla and 357,623 genes. The report states that all 8 predictions from the initial N. gonorrhoeae analysis were confirmed across 32 species. It also states that the patterns hold universally across bacterial phyla, which it takes to suggest deep evolutionary constraint. [src: discoveries]

**Novel/singleton genes** are enriched in these categories (enrichment, consistency across species):

- L (mobile elements): +10.88%, 100%. The report calls this the strongest signal. [src: discoveries]
- V (defense mechanisms): +2.83%, 100%. [src: discoveries]
- S (unknown function): +1.64%, 69%. [src: discoveries]

**Core genes** are enriched in these categories, which show as negative values in the novel-gene comparison:

- J (translation): -4.65%, 97%. This is the strongest depletion. [src: discoveries]
- F (nucleotide metabolism): -2.09%, 100%. [src: discoveries]
- H (coenzyme metabolism): -2.06%, 97%. [src: discoveries]
- E (amino acid metabolism): -1.81%, 81%. [src: discoveries]
- C (energy production): -1.75%, 88%. [src: discoveries]

### Interpretation

The report reads core genes as an ancient, conserved "metabolic engine" covering translation, energy and biosynthesis. It reads novel genes as recent acquisitions for ecological adaptation, including mobile elements, defense and niche-specific functions. It asserts that horizontal gene transfer (HGT) is the primary innovation mechanism, not vertical inheritance. It also suggests that the +10.88% L enrichment means most genomic novelty comes from mobile elements. [src: discoveries] For related work, see [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]].

### Composite COG categories

The report says composite assignments are genuine multifunctional genes, not annotation artifacts. Its examples are LV (mobile plus defense) and EGP (amino acid, carbohydrate and inorganic ion). LV shows +0.34% enrichment with 76% consistency. The report suggests this enrichment reflects functional modules such as "mobile defense islands". [src: discoveries]

## Acinetobacter ADP1 respiratory wiring, aromatic catabolism and deletion phenotypes

The discoveries log reports that, in ADP1, each carbon source needs a different set of respiratory-chain components, and that this wiring follows NADH flux rather than regulation of dehydrogenase expression. It also reports that aromatic catabolism needs many support genes, and that deletion phenotypes map onto expected pathways. Most of these are single-organism results on ADP1 (see [[entities/acinetobacter-baylyi-adp1]]). The NDH-2 compensation idea failed a corrected cross-species test. [src: discoveries]

### Respiratory wiring differs by carbon source

The report describes qualitatively different respiratory wiring for each of ADP1's 8 carbon sources, not a quantitative gradient. Quinate requires only Complex I, and all other components are dispensable. Acetate is the most demanding source and requires Complex I, cytochrome bo3, ACIAD3522 and more. Glucose requires no specific component, because of full redundancy. [src: discoveries]

The three NADH dehydrogenases divide the work [src: discoveries]:
- Complex I has 13 subunits, pumps protons, and is quinate-essential but glucose-dispensable. [src: discoveries]
- NDH-2 has 1 subunit and does not pump protons. It is predicted to back up glucose, but the report has no growth data for it. [src: discoveries]
- ACIAD3522 is an NADH-FMN oxidoreductase. Its growth ratio is 0.013 on acetate (lethal) and 1.39 on quinate. [src: discoveries]

### NADH flux rate, not yield, explains Complex I need

Quinate yields fewer NADH per carbon (0.57) than glucose (1.50), yet Complex I is more essential on quinate. The report explains this as follows. The β-ketoadipate pathway products succinyl-CoA and acetyl-CoA enter the TCA cycle at the same time. That creates an NADH burst that exceeds NDH-2's reoxidation capacity. Glucose spreads NADH across Entner-Doudoroff and TCA steps, where NDH-2 suffices. [src: discoveries] This is the report's proposed explanation, not a direct measurement.

Proteomics under standard conditions supports a metabolic rather than transcriptional wiring. Mean expression was 27.6 for Complex I (66th percentile), 27.0 for NDH-2 (59th) and 26.2 for ACIAD3522 (48th). All three lie within 1.4 units of each other around the genome median of 26.4. The report concludes that ADP1 does not switch configurations by regulating expression. All three dehydrogenases run together, and the one that limits growth depends on the carbon source's NADH flux. It calls this a passive, flux-based system rather than an active regulatory switch. [src: discoveries]

### ACIAD3522 and the failed NDH-2 compensation test

ACIAD3522 has a growth ratio of 0.013 on acetate, with no defect on quinate (1.39) or glucose (1.39). This is the largest condition-specific effect of any single gene in the 2,034-gene growth matrix. FBA predicts zero flux through it in all conditions. Its biological role is unknown. The report suggests it catalyzes an NADH-linked reaction uniquely required for acetate catabolism. [src: discoveries]

The report also tested whether NDH-2 compensates for Complex I loss across species. An earlier analysis apparently supported compensation, with 10/14 organisms identified as having NDH-2. That result was driven by misannotated Complex I subunits passing the text filter in 5 organisms. The report replaced it with a corrected analysis, which stands. After filtering text-matched candidates to organisms with ≤2 hits per genome, organisms with validated NDH-2 showed larger Complex I aromatic deficits (mean -0.297) than those without (-0.156, p=0.52). The test therefore did not support cross-species compensation. [src: discoveries]

The aromatic-network report hypothesizes that ADP1's quinate specificity reflects NDH-2 compensating on lower-NADH-flux substrates. The corrected cross-species test above did not support compensation across species. [src: discoveries]

### Aromatic catabolism needs many support genes

The β-ketoadipate pathway in ADP1 has 8 core genes, but 51 genes show quinate-specific growth defects. The report gives this as a 7:1 support-to-pathway ratio. [src: discoveries] The support genes fall into three subsystems:
- Complex I, with 21 genes for NADH reoxidation. [src: discoveries]
- Iron acquisition, with 7 genes supplying Fe²⁺ for the ring-cleavage dioxygenase. [src: discoveries]
- PQQ biosynthesis, with 2 genes supplying the cofactor for quinate dehydrogenase. [src: discoveries]

Cross-species ortholog-transferred fitness data show the largest Complex I defects on acetate (-1.55 vs background) and succinate (-1.39), not on aromatics. The report therefore reads the "aromatic support network" as a high-NADH-flux bottleneck network. [src: discoveries]

FBA misses much of this biology. Of the 51 quinate-specific genes, 30 (59%) have no FBA reaction mappings. They include PQQ biosynthesis, iron acquisition, transcriptional regulators and respiratory-chain components. For Complex I, FBA predicts 1.76× higher flux on aromatics but 0% essentiality. The report attributes this to FBA's linear programming being unable to represent the threshold effect of losing one subunit of a multi-subunit complex. [src: discoveries]

Two proteins of unknown function, ACIAD3137 (UPF0234/YitK) and ACIAD2176 (DUF2280), correlate at r > 0.98 with Complex I genes across 8 growth conditions. Both lack FBA reaction mappings and assigned metabolic function. The report suggests a physical or regulatory association with Complex I. [src: discoveries]

### Deletion phenotypes match expected pathways

The deletion-phenotype report identifies 625 condition-specific genes that map to expected metabolic pathways. Of the dispensable genes, 31% have condition-specificity scores ≥ 1.0. [src: discoveries] For each condition the top condition-specific genes are the biochemically predicted enzymes:
- urease subunits for urea [src: discoveries];
- protocatechuate 3,4-dioxygenase for quinate [src: discoveries];
- Entner-Doudoroff enzymes for glucose [src: discoveries];
- the glyoxylate shunt for acetate [src: discoveries];
- a lactate-responsive regulator for lactate. [src: discoveries]

Hierarchical clustering of the 2,034 genes by 8-condition growth profiles gives an optimal K=3 with silhouette=0.24, so there are no discrete functional modules. The one exception is a tight quinate-specific module of 24 genes, the aromatic degradation pathway. Essentiality varies continuously across conditions, which the report says supports the Guzman et al. (2018) adaptive-flexibility framework. [src: discoveries] See also [[concepts/fitness-modules-essential-genes-and-condition-specific-gene-function]].

### Coverage limits on the deletion collection

Of 2,593 TnSeq-dispensable genes, 272 (10.5%) lack deletion-collection growth data. [src: discoveries] These genes differ systematically from the represented ones:
- They are shorter (813 vs 981 bp). [src: discoveries]
- They are less annotated (91% vs 100% RAST). [src: discoveries]
- They are less conserved in the pangenome (76.5% core vs 93.3%, p=1.4e-20). [src: discoveries]
- Hypothetical proteins are enriched among them (q=2.4e-25). [src: discoveries]

The report concludes that the deletion collection is biased toward well-characterized, conserved genes. [src: discoveries]

## Fitness modules from ICA: construction, cross-organism families and conservation

Robust ICA of fitness data gave stable modules in 32 organisms. Those modules show elevated within-module cofitness and genomic adjacency, and the report links modules across organisms into families. The cross-organism and annotation results depend strongly on analysis choices (membership threshold, ortholog scope, annotation database), and the report documents each. [src: discoveries] See also [[entities/independent-component-analysis-fitness-modules]] and [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]].

### Construction and validation

Robust ICA (30-50 FastICA runs plus DBSCAN clustering) finds 17-52 stable modules per organism across 32 organisms. In the final version, 94.2% of modules show significantly elevated within-module cofitness (Mann-Whitney U, p < 0.05; mean |r| = 0.34 vs background 0.12). Genomic adjacency enrichment averages 22.7× across organisms, which the report reads as modules capturing operon-like co-regulated gene groups. [src: discoveries]

Membership thresholding, not ICA, was the critical parameter. An earlier D'Agostino K² normality-based threshold gave modules of 100-280 genes, which were biologically meaningless. The report replaced this with an absolute threshold (|Pearson r| ≥ 0.3 with the module profile, max 50 genes), giving modules of 5-50 genes. It attributes the earlier problem to membership selection and says the ICA components themselves were fine. The change raised cofitness enrichment from 59% to 94.2%. It raised mean within-module |r| from 0.047 to 0.34 across 32 organisms. [src: discoveries]

Small experiment counts still worked. Caulo (198 experiments) had the weakest pilot signal, with 2.9x correlation enrichment vs 31x for DvH. Ponti, with 104 experiments, still produced stable modules. The report recommends capping components at 40% of experiments, because higher ratios cause FastICA convergence failures and extreme slowness. [src: discoveries]

### Cross-organism module families

BBH ortholog fingerprints revealed 156 module families spanning 2+ organisms. Twenty-eight families span 5+ organisms. The largest spans 21 of 32 organisms across Proteobacteria, Bacteroidetes, Firmicutes, and Archaea, which the report interprets as deeply conserved fitness regulons. [src: discoveries]

Ortholog scope drove these numbers. The comparison used BBH pairs from 5 organisms (10K pairs, 1,861 OGs, ortholog groups) vs all 32 organisms (1.15M pairs, 13,402 OGs). The 5-organism run found only 27 families, none spanning more than 4 organisms. [src: discoveries] Using all organisms changed the results as follows:

- Module families: 27 → 156 (6x). [src: discoveries]
- Families spanning 5+ organisms: 0 → 28. [src: discoveries]
- Family-backed predictions: 31 (4%) → 493 (56%). [src: discoveries]

The report advises extracting orthologs for all organisms in the analysis. The ortholog graph is not additive, because adding organisms creates new transitive connections. [src: discoveries]

### Enrichment annotation

The initial enrichment pipeline (KEGG + SEED + TIGRFam, min_annotated=3) annotated only 8.2% of modules (92/1,116). The report replaced this with the PFam-based pipeline below. It attributes the low rate to KEGG KO (KEGG ortholog) groups averaging ~1.2 genes per term. Modules of 5-50 members therefore almost never have 3+ genes sharing a KO. Adding PFam domains (814 terms with 2+ genes vs TIGRFam's 88) and lowering the overlap threshold to 2 raised annotation to 79.7% (890/1,116). PFam became the dominant annotation source, because its domain-level labels match module granularity. [src: discoveries]

Downstream effects:

- Predictions rose from 878 to 6,691 (7.6×), now covering all 32 organisms. [src: discoveries]
- Annotated families rose from 32 to 145 out of 156 (93%). [src: discoveries]
- Caulo, Methanococcus_S2 and Korea went from 0 enrichments to 24-29 enriched modules. [src: discoveries]

The min_annotated parameter (minimum overlapping genes to test) must match annotation granularity. For gene-specific KEGG KOs (~1 gene/term), min_annotated=3 eliminates nearly all tests. For domain-level PFam annotations, min_annotated=2 works well with FDR correction. The report states that Fisher's exact test handles small counts correctly, and that validity comes from FDR correction across all tests rather than large overlaps. [src: discoveries]

### Modules versus sequence-based prediction

A held-out KO prediction benchmark across 32 organisms showed that ortholog transfer dominates gene-level function prediction (95.8% precision, 91.2% coverage). Module-ICA had <1% precision at the KO level. The report calls this expected: modules capture process-level co-regulation, validated by 94.2% cofitness enrichment and 22.7× adjacency enrichment, not specific molecular function. An ABC transporter module groups binding, permease and ATPase subunits that each have a different KO. The report therefore frames module predictions as "involved in [biological process]", not "has function [specific KO]". [src: discoveries]

### Conservation of modules

Across 29 organisms, ICA fitness modules are 86.0% core vs 81.5% baseline (Fisher OR=1.46, p=1.6e-87; per-organism paired Wilcoxon p=1.0e-03, 22/29 organisms show enrichment). 59% of modules are >90% core genes. The report concludes that co-regulated response units are preferentially embedded in the conserved genome. [src: discoveries]

This has a null result. Module families spanning more organisms do not have higher core fractions (Spearman rho=-0.01, p=0.914). The report interprets this as a ceiling effect from the ~82% baseline core rate, not evidence against the conservation-function relationship. [src: discoveries]

Essential genes are absent: 0 essential genes appear in any of the 1,116 fitness modules across 32 organisms. Essential genes have no transposon insertions and so no fitness data. Fitness modules therefore capture only the non-essential part of functional architecture. [src: discoveries] See [[concepts/fitness-modules-essential-genes-and-condition-specific-gene-function]].

### Platform notes

Fitness Browser schema documentation had inaccuracies:

- keggmember uses keggOrg/keggId, not orgId/locusId, and must be joined through besthitkegg. [src: discoveries]
- kgroupec uses ecnum, not ec. [src: discoveries]
- seedclass has orgId, locusId, type, num, not a subsystem/category hierarchy. [src: discoveries]
- fitbyexp_* tables are long format, not pre-pivoted as documented. [src: discoveries]

The get_spark_session import from berdl_notebook_utils.setup_spark_session works from regular Python scripts on JupyterHub, so full pipelines can run from the command line without jupyter nbconvert. The auto-import in /configs/ipython_startup/00-notebookutils.py only affects notebook kernels. [src: discoveries]

## Essentiality, fitness trade-offs and pangenome conservation

Essentiality, fitness importance and pangenome conservation are linked, but the link is modest and graded rather than binary. [src: discoveries] The evidence comes from several projects summarized in the discoveries log. See [[concepts/essential-genes-and-core-genome-conservation]] and [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation]] for the wider argument.

### Essential genes and the core genome

Essential genes are modestly enriched in core pangenome clusters. Across 33 diverse bacteria in conservation_vs_fitness, putative essential genes (no RB-TnSeq insertions) are 86.1% core versus 81.2% for non-essential genes (median OR=1.56, 18/33 significant after BH-FDR). The report calls the enrichment real but modest, because most genes in well-characterized bacteria are core regardless of essentiality. The signal is strongest in organisms with larger clades, which give more reliable core classification. [src: discoveries]

Essential genes split into functionally distinct groups [src: discoveries]:
- Essential-core genes are 41.9% enzymes and 13.0% hypothetical. They form a well-characterized backbone of ribosomes, DNA replication, cell wall and cofactor biosynthesis. [src: discoveries]
- Essential-auxiliary genes (essential but absent from some strains) are 13.4% enzymes and 38.2% hypothetical. [src: discoveries]
- Essential-unmapped genes (strain-specific, no pangenome match) are 44.7% hypothetical. The report names them targets for functional discovery. [src: discoveries]

SEED functional categories separate essential-core from non-essential genes. [src: discoveries]

| SEED category | Essential-core vs non-essential |
|---|---|
| Protein Metabolism | +13.7 pp [src: discoveries] |
| Cofactors/Vitamins | +6.2 pp [src: discoveries] |
| Cell Wall | +3.9 pp [src: discoveries] |
| Carbohydrates | -7.9 pp [src: discoveries] |
| Amino Acids | -5.6 pp [src: discoveries] |
| Membrane Transport | -4.0 pp [src: discoveries] |

The report reads the depleted categories as conditionally important rather than universally essential functions. It cites Rosconi et al. (2022), who found that pan-genome composition influences essentiality in S. pneumoniae, as consistent with these results. [src: discoveries]

A data caveat applies to this project. The Fitness Browser (FB) aaseqs download uses RefSeq-style locus tags (for example ABZR86_RS*) for some organisms, while the FB gene table uses original tags (for example N515DRAFT_*). This caused complete join failure for Dyella79 (0% merge rate). Only 1 of 34 organisms was affected, but the report advises checking locus-tag consistency in any pipeline that joins the two sources. [src: discoveries]

### A continuous gradient, and the core-burden paradox

In fitness_effects_conservation, across 194,216 protein-coding genes in 43 bacteria, core conservation falls by 16 percentage points from essential genes (82% core) to always-neutral genes (66% core). Binning by the strongest negative fitness effect gives the same pattern: genes with min_fit < -3 are 78% core versus 66% near 0. Binning by breadth also agrees: genes important in 20+ conditions are 79% core versus 66% for 0 conditions. The report concludes that the essentiality–conservation link is quantitative rather than binary. [src: discoveries]

Core genes are also more likely than auxiliary genes to be beneficial when deleted. 24.4% of core genes are ever beneficial versus 19.9% of auxiliary genes (OR=0.77 for auxiliary vs core, p=5.5e-48). The report explains this by core genes' participation in more pathways and trade-offs, and says this challenges the streamlining model of accessory genes as burdens. [src: discoveries] That explanation is the report's interpretation, not a measured result.

Genes with strong condition-specific phenotypes (FB specificphenotype table) are 77.3% core versus 70.3% for genes without them (OR=1.78, p=1.8e-97). The report says this contradicts the intuition that condition-specific fitness means accessory genome. It attributes the result to core genes being embedded in well-characterized, essential pathways. [src: discoveries]

### Trade-off genes

In core_gene_tradeoffs, 25,271 genes (17.8%) are true trade-offs: important (fit < -1) in some conditions and burdensome (fit > 1) in others. They are 1.29x more likely to be core (OR=1.29, p=1.2e-44). The report attributes this to core genes participating in more pathways with condition-dependent costs and benefits. It says this explains why core genes are both more burdensome and more essential. [src: discoveries]

The paradox is function-specific. Core genes are more burdensome in RNA Metabolism (+12.9pp), Motility/Chemotaxis (+7.8pp) and Protein Metabolism (+6.2pp). Cell Wall reverses the pattern: non-core cell wall genes are more burdensome (-14.1pp). The report concludes the paradox is not a uniform core-genome property but reflects the trade-off architecture of specific functional systems. [src: discoveries]

The report identifies 28,017 costly and conserved genes as a natural-selection signature. It reads genes that are lab-burdensome yet core as the strongest evidence for purifying selection in natural conditions absent from the lab. By contrast, 5,526 costly and dispensable genes are candidates for ongoing gene loss, and 21,886 neutral and dispensable genes are described as niche-specific. [src: discoveries]

### Universal essentials across 48 bacteria

The essential_genome analysis covers 48 diverse bacteria, 221,005 genes and 17,222 ortholog families. Fifteen families are essential in every organism [src: discoveries]:
- ribosomal proteins rpsC, rplW, rplK, rplB, rplA, rplF, rps11, rpsJ, rpsI and rpsM [src: discoveries]
- chaperonin groEL [src: discoveries]
- CTP synthase pyrG [src: discoveries]
- translation elongation factor G fusA [src: discoveries]
- valyl-tRNA synthetase valS [src: discoveries]
- geranyltranstransferase SelGGPS [src: discoveries]

The report calls these the irreducible essential core of bacterial life. [src: discoveries]

Strict universality is rare. Only 859 families (5.0%) are essential in every organism where the family has members. Another 4,799 (27.9%) are variably essential, and 11,564 (67.1%) are never essential. The report reads variable essentiality as showing that genomic context shapes viability requirements. [src: discoveries]

Orphan essential genes are a discovery target. 7,084 essential genes have no orthologs in any other FB organism. Of these, 58.7% are annotated as hypothetical, versus only 8.2% of universally essential genes. The report calls them prime candidates for novel biology. [src: discoveries]

Conservation tracks this split. Universally essential genes are 91.7% core versus 80.7% for non-essential genes. 71% of universally essential families are 100% core across all genomes in their species. Orphan essentials are only 49.5% core, which the report describes as strain-specific essential functions not conserved across species. [src: discoveries]

Module transfer offers one route to function. Non-essential orthologs in ICA fitness modules gave 1,382 function predictions for hypothetical essential genes across 48 organisms. All are backed by cross-organism module family conservation. The report says this shows that module context can illuminate essential genes invisible to fitness-based methods. [src: discoveries] See [[entities/independent-component-analysis-fitness-modules]].

## Metabolite pools, pathway completeness and cross-feeding evidence

Community-scale soil metabolomics gives modest but FDR-significant support for the Black Queen Hypothesis (BQH) in two amino acids, and a single-strain case points to tryptophan overflow. Most strain-level database agreement is structural, so only BacDive is informative. [src: discoveries]

### Black Queen Hypothesis in NMDC soil metabolomics

The analysis correlates community-weighted [[entities/gapmind]] amino acid biosynthesis completeness with ambient amino acid metabolomics across 131 NMDC soil samples, using Spearman correlation. Eleven of 13 tested amino acid pathways trend in the BQH-predicted negative direction (lower community completeness with higher ambient metabolite concentration). The binomial sign test gives p = 0.011. [src: discoveries]

Two pathways reach FDR significance at a BH-corrected q < 0.05:
- Leucine: r = −0.390, q = 0.022, n = 62. [src: discoveries]
- Arginine: r = −0.297, q = 0.049, n = 80. [src: discoveries]

The report notes that both are among the most energetically expensive pathways to synthesize (leucine 37 ATP equivalents, arginine 26 ATP equivalents). It reads this as consistent with BQH. The leucine signal is robust to soil-only stratification (q = 0.022 unchanged) and to study-level blocking, in a dataset that is 95% single-study. The report calls this the first demonstration that community-weighted pangenome completeness correlates with measured metabolite pools at landscape scale using public multi-omics data. [src: discoveries]

Two results limit these findings. Methionine has the largest effect (r = −0.496) but is underpowered and not significant (n = 18, q = 0.117). Tyrosine is a non-significant outlier in the opposite direction (r = +0.42). The report suggests phenylalanine hydroxylation as the likely explanation, since it would give an alternative tyrosine source. [src: discoveries]

### Carbon substrate range as a confounder

In NMDC, carbon utilization pathways, not amino acid pathways, dominate PC1 of the GapMind completeness matrix. In a PCA of the 220-sample × 80-pathway matrix, PC1 explains 49.4% of variance and nearly separates Soil from Freshwater. The Mann-Whitney p is < 0.0001, with median PC1 of +3.86 for Soil and −6.28 for Freshwater. PC1 loadings are dominated by glucuronate, fumarate, succinate, cellobiose and galactose pathways. Amino acid pathways load more on PC2 (16.6%), which separates sub-clusters within Soil. [src: discoveries]

Seventeen of 18 amino acid pathways differ significantly across ecosystem types (q < 0.05 KW). The report attributes this mainly to carbon substrate availability, not biosynthesis capacity. It therefore warns that carbon substrate range will confound amino acid pathway analyses unless controlled. It recommends PC1-residualized or ecosystem-stratified BQH tests. [src: discoveries]

### Study dominance and annotation limits

The 131-sample dataset is dominated by one study: 125 of 131 samples (95%) come from nmdc:sty-11-r2h77870, and the other 6 come from a second study. The report concludes that cross-study LC-MS protocol heterogeneity is effectively absent as a confounder. It also says the leucine signal is internally consistent within one analytical protocol. The report recommends counting study-level representation before treating aggregate NMDC metabolomics as cross-study. [src: discoveries] See also [[entities/nmdc-integrated-collections]].

Metabolite annotation limits the analysis further:
- Only ~2% of compounds in nmdc_arkin.metabolomics_gold have KEGG compound IDs. [src: discoveries] Pathway matching therefore relies on compound-name substring patterns. [src: discoveries]
- Substring matching risks collisions such as leucine inside isoleucine. The report recommends first-match-wins ordering with longer patterns first. [src: discoveries]
- Chorismate is rarely detected. Shikimic acid and 3-dehydroshikimic acid stand in as proxies, but they reflect precursor availability, not chorismate pool size. [src: discoveries]
- Three pathways (cys, his, lys) are untestable in the 175-sample overlap cohort because their compounds were not detected. [src: discoveries]

### Tryptophan overflow in FW300-N2E3

Four databases converge on the idea that FW300-N2E3 makes tryptophan without using it as a carbon source. This is single-strain evidence. [[entities/pseudomonas-fluorescens-fw300-n2e3|FW300-N2E3]] produced tryptophan in Web of Microbes (recorded as Increased). Fitness Browser (FB) showed 231 genes with significant fitness on tryptophan. GapMind predicted a complete tryptophan biosynthesis pathway. In BacDive, 0/52 P. fluorescens strains could use tryptophan as a carbon source. [src: discoveries]

The report argues that these four lines make a compelling case for overflow serving cross-feeding or signaling, not catabolism. It says this is consistent with Fritts et al. (2021) and Ramoneda et al. (2023), who showed widespread soil amino acid cross-feeding and common tryptophan auxotrophy. [src: discoveries]

### How much of the concordance is informative

The headline concordance is largely structural, which limits the tryptophan and GapMind validation claims. All 13 WoM-produced metabolites that mapped to GapMind pathways had complete predictions and showed growth in FB experiments. The report reads this as validating GapMind for this strain, consistent with Price et al. (2022, 2024). The matched metabolites, however, were common amino acids and organic acids with well-characterized pathways. [src: discoveries]

The report decomposes the 94% mean concordance across four databases as FB 21/21 = 100% (structural), GapMind 13/13 = 100% (structural) and BacDive 3/7 = 43% (informative). Overall, 37/41 comparisons were concordant (90.2%). A binomial test found no significant difference between BacDive utilization of WoM-produced metabolites (43%) and the species baseline (27.5%), p=0.40. The report calls the high concordance largely inevitable. FB always shows growth for metabolites used as sole C/N sources, and GapMind predicts complete pathways for common amino acids. [src: discoveries]

The pleiotropic fitness genes follow the same pattern. The top 18 genes significant across all 21 FB metabolite conditions are amino acid biosynthesis enzymes. Six examples are homoserine O-acetyltransferase, ATP phosphoribosyltransferase, dihydroxy-acid dehydratase, isopropylmalate dehydrogenase, shikimate dehydrogenase and imidazoleglycerol-phosphate dehydratase. The report says these are essential on any minimal medium. The ~370 genes significant in only 1-2 conditions are the truly substrate-specific ones. [src: discoveries]

### Reading Web of Microbes records

WoM has a 4-action encoding. For organisms, E (Emerged) means a metabolite absent from the control medium is now detected, read as de novo biosynthesis. I (Increased) means a metabolite present in the control rose in level. E and I never overlap across 10,744 observations. For the control ("The Environment"), D means Detected in medium and N means Not detected. The 2018 snapshot has no organism Decreased action, and all 742 D observations belong to the control. The database therefore records production, not consumption. [src: discoveries] See also [[entities/web-of-microbes]].

### Linking WoM to Fitness Browser and ModelSEED

Two WoM organisms are exact strain matches to FB organisms:
- Pseudomonas sp. FW300-N2E3 = pseudo3_N2E3, with 5,854 genes and 211 experiments. [src: discoveries]
- Pseudomonas sp. GW456-L13 = pseudo13_GW456_L13, with 5,243 genes and 106 experiments. [src: discoveries]

E. coli BW25113 is the same strain as Keio. These matches enable direct metabolite-to-gene-fitness linking. FB carbon-source experiments test the same metabolites WoM detects as produced, with 109 metabolite-condition name overlaps. [src: discoveries]

Of 257 identified non-unknown WoM compounds, 69 match ModelSEED molecules by exact name and 107 by formula. The total is 176 (68.5%), which enables reaction-level annotation for most WoM metabolites. [src: discoveries]

## Pathway variation, niche breadth, Pseudomonas carbon ecology and CF formulation

This section covers digest results on pathway variation, niche breadth, Pseudomonas carbon ecology and cystic fibrosis (CF) formulation. The niche-breadth and Pseudomonas results are correlations and group comparisons built on GapMind pathway predictions across many species. The completeness-versus-dependency result adds a classification of 7 Fitness Browser organisms × 23 GapMind pathways. The CF formulation results come from a separate set of claims on PA14 inhibition and commensal carbon use. Several mechanistic readings are the report's own interpretation, for example that accessory genes enable metabolic heterogeneity within species. [src: discoveries]

### Niche breadth and pathway diversity

Across 1,872 bacterial species with pangenome, GapMind pathway and [[entities/alphaearth-environmental-embeddings|AlphaEarth]] embedding data, niche-breadth measures tracked pathway completeness more strongly than pangenome openness did. [src: discoveries]

- Pangenome openness correlates weakly with pathway completeness (r=0.107, p=3.6e-6). [src: discoveries]
- Openness correlates with pathway variability, measured as standard deviation (r=0.066, p=0.004). [src: discoveries]
- Niche breadth from AlphaEarth embedding diversity correlates with completeness (r=0.392, p=7.1e-70), which the report calls the strongest hypothesis signal. [src: discoveries]
- Embedding variance gives a still higher correlation with completeness (r=0.412, p=1.8e-77). [src: discoveries]
- Geographic distance alone gives r=0.360, p=1.8e-58, which is weaker than the embedding-based metrics. [src: discoveries]
- Openness correlates with niche breadth (r=0.324, p=5.6e-47). [src: discoveries]
- Core fraction correlates negatively with niche breadth (r=-0.445, p=1.4e-91). [src: discoveries]

The report suggests that accessory genes enable metabolic heterogeneity within species. It also asserts that broader niches require more complete metabolic toolkits and that pangenome flexibility enables adaptation. It attributes the embeddings' advantage over geography to capture of ecological context (soil, marine, clinical). Only 6.8% of species (1,872/27,690) have enough AlphaEarth coverage (≥5 genomes with embeddings), because most NCBI genomes, especially clinical isolates, lack latitude/longitude metadata. [src: discoveries] See [[concepts/pangenome-openness-and-its-correlates]] for related findings.

### Completeness versus dependency

Pathway completeness does not imply dependency. In a classification of 7 Fitness Browser organisms × 23 GapMind pathways, 35.4% were Active Dependencies (complete and fitness-important) and 41.0% were Latent Capabilities (complete but fitness-neutral in rich media). A further 14.9% were Incomplete but Important and 8.7% were Missing. All Latent Capabilities became fitness-important under condition-specific analysis (nitrogen limitation, stress, carbon source shifts). The report interprets this as validating the core_gene_tradeoffs finding that laboratory fitness underestimates natural selection on metabolic genes. [src: discoveries]

The Fitness Browser's own KEGG tables (besthitkegg, keggmember, kgroupec) map genes to KEGG KO, EC and pathway for all 48 Fitness Browser organisms. The chain is besthitkegg → keggmember → kgroupec → keggconf → GapMind pathway. The report calls this simpler than the DIAMOND blastp link-table pipeline of conservation_vs_fitness, and says it covers more organisms. [src: discoveries]

#### Variable pathways and openness

In 2,810 species with ≥10 genomes each, variable pathways correlated with openness (Spearman rho=0.327, p=7.2e-71). Controlling for genome count, the partial Spearman rho was 0.530 (p=2.83e-203). The signal held across 18/21 phylogenetic groups tested. Amino acid biosynthesis pathways (leu, val, arg, lys, thr) showed the largest accessory dependence gap (~0.14). The report calls this much stronger than the null result for environmental and phylogenetic predictors in the pangenome_openness project, and concludes that pathway variability is a genuine predictor. [src: discoveries] See also [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]].

Hierarchical clustering of 225 species (≥50 genomes, ≥3 variable pathways) by GapMind profiles gave a median of 4 metabolic ecotypes per species and a maximum of 8. More ecotypes correlated with openness (partial rho=0.322, p=8.0e-07). Alistipes onderdonkii and Barnesiella intestinihominis each had 8 ecotypes. [src: discoveries]

### Pseudomonas carbon ecology

GapMind carbon pathway predictions for 433 Pseudomonas species (12,732 genomes) show near-complete loss of plant-derived sugar catabolism in the P. aeruginosa group relative to the P. fluorescens/putida group. Of 62 carbon pathways, 43 differ significantly (false discovery rate, FDR < 0.05). [src: discoveries] The largest effects are:

| Pathway | Effect |
|---|---|
| xylose | +74 pp [src: discoveries] |
| ribose | +64 pp [src: discoveries] |
| arabinose | +63 pp [src: discoveries] |
| galacturonate | +60 pp [src: discoveries] |
| myo-inositol | +59 pp [src: discoveries] |

Amino acid catabolism stays near-universal (>99.5%) in both groups. The report calls this consistent with Palmer et al. (2007), who describe CF sputum as amino acid-dominated. [src: discoveries]

Among free-living species, carbon profiles are significantly associated with isolation environment (PERMANOVA, permutational multivariate analysis of variance, p = 0.006). Predictive accuracy is modest (RF balanced accuracy 0.41 vs 0.25 chance). D-serine, arabinose, rhamnose and fucose discriminate most. [src: discoveries]

### CF formulation design

Across 142 CF airway isolates, metabolic overlap with PA14's amino acid preferences predicts planktonic inhibition (r=0.384, p=2.3e-6, R²=27.4%). The strongest FDA-safe inhibitors (S. salivarius, N. mucosa, G. sanguinis) show 57-74% more inhibition than overlap predicts. The report concludes that organisms combining metabolic competition with direct antagonism are the best candidates. [src: discoveries]

PA14 outgrows the average commensal on all 20 tested amino acids plus glucose and lactate (selectivity ratio <1.0 for all). The report asserts that competitive exclusion needs community-level niche coverage by 3+ organisms. [src: discoveries]

GapMind identifies 6 carbon sources with 100% pathway completeness in formulation commensals but 0% in PA14: xylitol, myoinositol, xylose, arabinose, fucose and rhamnose. The report describes these as FDA-GRAS and notes xylitol is already used in CF airway products. Patient metatranscriptomics confirms commensal-specific PTS sugar transport expression in vivo. [src: discoveries]

In the KBase Data Lakehouse pangenome, 38% of Rothia dentocariosa genomes and 33% of Neisseria mucosa genomes are from respiratory sources. This makes both disproportionately lung-associated compared with other formulation species. The report says these two anchor the FDA-safe formulation, given their highest inhibition, highest engraftability and lung tropism. [src: discoveries]

### Caveats

- The niche-breadth results cover only the 6.8% of species with enough AlphaEarth coverage. [src: discoveries]
- Carbon profiles predict isolation environment only modestly. [src: discoveries]
- Latent capability was defined in rich media. [src: discoveries]
- The report's mechanistic readings are interpretation. [src: discoveries]

## Metal fitness atlas: counter-ion robustness, specificity and BacDive validation

This section covers three checks on the [[entities/metal-fitness-atlas|Metal Fitness Atlas]]. They ask whether counter ions or shared stress explain its metal-important genes, how many of those genes are metal-specific, and whether BacDive isolation data support its predictions. Metal-important genes overlap strongly with sodium chloride (NaCl) stress, but the core-genome enrichment survives correction, and most genes are metal-specific. BacDive isolation ecology supports the genome-based predictions. [src: discoveries] These are digest-level statements from the discoveries log. See also [[concepts/metal-tolerance-determinants-and-shared-stress-confounding]].

### Counter-ion robustness

Counter ions are not the main confound. Across 19 organisms and 14 metals, 39.8% of metal-important genes were also NaCl-important. The report attributes this to shared cell-envelope, ion-homeostasis and DNA-repair stress biology, not chloride contamination. Zinc sulfate, which delivers 0 mM Cl⁻, showed 44.6% NaCl overlap and the highest DvH profile correlation (r=0.715). That correlation exceeded most chloride-delivered metals. [src: discoveries]

After removing the roughly 40% of metal-important genes that overlap NaCl stress, core-genome enrichment persisted for 12 of 14 metals. The metals the report calls essential (Mo, W, Se, Hg) showed stronger enrichment after correction, for example Mo delta +0.132 → +0.145. The report concludes that the original atlas result (odds ratio, OR, = 2.08) is not an artifact. [src: discoveries]

In DvH, whole-genome fitness correlation with NaCl ran from Zn (r=0.72) > Mn (0.55) > Cu (0.53) > Co (0.50) > Hg (0.48) > Ni (0.45) > Al (0.42) > Mo (0.40) > U (0.35) > Se (0.34) > Cr (0.32) > W (0.30) > Fe (0.09). The report interprets this as follows. Metals that broadly displace cofactors share more genes with ionic stress. Metals aimed at specific pathways are distinct from general stress. Its examples are Mo/W for molybdopterin and Fe for iron-sulfur clusters. [src: discoveries]

*Synechococcus elongatus* is an outlier. It had 12 NaCl dose-response experiments spanning 0.5–250 mM, against 1–6 in other organisms. This made the n_sick >= 1 threshold easier to meet and produced an 88.6% shared-stress rate. Excluding it lowered the overall overlap from 39.8% to 36.7%. The report recommends that NaCl analyses account for experiment count when setting importance thresholds. [src: discoveries]

### Metal specificity

Most metal-important genes are metal-specific. Across 24 organisms, 4,177 (55%) of 7,609 metal-important gene records were sick under metal stress but had a <5% sick rate across 5,945 non-metal experiments. Another 38% were "general sick", important across many conditions. The last 7% were "metal+stress", shared with other stresses. The report concludes that the gene set is not dominated by general stress response and that most genes are genuine metal tolerance determinants. [src: discoveries]

Metal-specific genes were 84.8% core (pooled), against 90.2% for general sick genes (Cochran-Mantel-Haenszel p=0.011). Both categories sat above the 79.8% core baseline. The report says this partially supports the Atlas two-tier model. General stress response (Tier 1) is more core than specialized metal resistance (Tier 2), but both are predominantly core. It concludes that the accessory genome contributes only modestly to metal resistance machinery. [src: discoveries]

Three novel candidates stand out as metal-specific rather than pleiotropic [src: discoveries]:

| Candidate | Metal-specificity | Notes |
|---|---|---|
| UCP030820/OG01015 | 67% | oxidoreductase, 7 metals [src: discoveries] |
| YebC/OG01383 | 58% | transcriptional regulator/translation factor, 6 metals, 11 organisms [src: discoveries] |
| DUF1043-YhcB/OG03264 | 50% | cell division protein, 5 metals [src: discoveries] |

In contrast, YfdZ (15%) and the Mla/Yrb system (0-25%) are pleiotropic. DUF39 spans 8 metals but has 0% metal-specificity and a sick rate of 0.64, so it is a general fitness factor. [src: discoveries]

For YebC, the report cites Ignatov et al. 2025 as showing it is a translation factor for proline-rich proteins. Many metal homeostasis proteins, including the P-type ATPases CopA/ZntA and CDF transporters, have proline-rich cytoplasmic loops. The report hypothesizes that metal stress upregulates these transporters, creating a translation bottleneck that YebC resolves. Under non-metal conditions the transporters are not highly expressed, so YebC would be dispensable. [src: discoveries]

An earlier analysis showed 0% specificity for Mo, W, Se and Mn. A locusId type mismatch had silently excluded DvH, and DvH's 608 non-metal experiments made specificity look impossible. After the fix, specificity was Mn 61%, Mo 61%, W 57% and Se 46%. The report says the experiment-count bias is real but less severe than initially thought. [src: discoveries]

### BacDive validation

BacDive isolation data support the genome-based predictions. Bacteria isolated from heavy metal contamination sites scored a full standard deviation above the environmental baseline (Cohen's d = +1.00, Mann-Whitney p=0.006, n=10). The effect was dose-dependent: heavy metal (+1.00) > waste/sludge (+0.57) > all contamination (+0.43) > industrial (+0.20). The report reads this as validating the genome-based prediction method against isolation ecology. The signal held within Pseudomonadota and Actinomycetota after phylogenetic stratification. The heavy-metal result rests on only 10 isolates. [src: discoveries]

Exact species-name matching plus GTDB suffix removal linked 42,227 BacDive strains (43.4% of 97K) to 6,426 GTDB pangenome species. This lets phenotypic data and pangenome-derived predictions be cross-referenced without Spark queries. The report attributes the 56.6% of strains left unmatched to GTDB species boundaries that differ from LPSN/DSMZ taxonomy. [src: discoveries]

Host-associated bacteria (n=12,086) scored slightly higher than environmental bacteria (d=+0.14, p<0.0001). This contradicts the expectation that host niches have lower metal exposure. The report proposes, as the likely explanation, genome size confounding: it says large-genome Pseudomonadota pathogens dominate these strains and carry more KEGG-annotated gene clusters, which would inflate the normalized score. [src: discoveries]

Classical BacDive phenotypes (Gram stain, oxygen tolerance, enzyme activities) captured metal-tolerance signal, with R²=0.16 alone and 7/10 significant after false discovery rate (FDR) correction. They were entirely phylogenetically confounded. Adding them to a taxonomy-based model gave zero improvement (delta R²=-0.009). Genome metal-resistance gene count was the true predictor, with full model R²=0.63. Urease-positive bacteria had lower metal tolerance (d=-0.18), driven by Actinomycetes lineage composition. The report states that this validates genome-based prediction over phenotype-based screening. [src: discoveries]

## SNIPE antiphage defense distribution and ManYZ receptor biology

A survey in the KBase Data Lakehouse pangenome found SNIPE antiphage defense across 1,696 species and 33 phyla. Fitness data show that ManXYZ, the receptor complex linked to SNIPE, is a mannose/glucosamine transporter and not a fructose transporter. [src: discoveries] Most results are single-analysis observations from database surveys and one Fitness Browser dataset. The text marks the report's interpretations as such. See [[entities/snipe]].

### Distribution of SNIPE

A survey of DUF4041 (PF13250) in the 293K-genome pangenome found 4,572 gene clusters across 1,696 species and 33 phyla. The report says this far exceeds the >500 homologues reported in Saxton et al. 2026. Of the surveyed SNIPE-associated genes, 86.7% are accessory or singleton genes, which the report calls consistent with mobile defense island carriage. The report interprets the patchy distribution across many phyla and families as support for horizontal gene transfer. [src: discoveries]

### Nuclease domain identity

The SNIPE nuclease domain belongs to Pfam PF13455 (Mug113), not PF01541, the family of canonical GIY-YIG restriction enzymes and DNA repair proteins. Both families sit in the GIY-YIG clan CL0418 but are distinct. InterPro/UniProt analysis of the *E. coli* SNIPE protein A0A0A1A5Z2 placed PF13250 at positions 232–333 and PF13455 at positions 443–520. The SNIPE paper calls the nuclease "GIY-YIG" at the superfamily level and does not cite Pfam accessions. This null result fits that picture: zero gene clusters show DUF4041 + PF01541 co-occurrence. The report attributes it to distinct nuclease family identity, not to an annotation artifact. [src: discoveries]

### ManXYZ specificity

Fitness Browser data from 168 experiments in the *E. coli* K-12 Keio collection show severe ManXYZ knockout defects on D-mannose (fit = -3.93) and on D-glucosamine (fit = -2.75). ManXYZ is dispensable for D-fructose (fit = +0.18 to +0.66). The report says this contradicts the UniProt annotation of ManX as "fructose import across plasma membrane" (GO:0005354). The report adds that this specificity matters for understanding why SNIPE targets the ManYZ pore. It describes the pore as the mannose transporter phage lambda uses for DNA injection, not a general sugar transporter. [src: discoveries]

### Phage–host data

The phagefoundry_strain_modelling database is separate from the GenomeDepot annotation browsers. It holds Gaborieau et al. 2024 experimental data: 188 *E. coli* strains × 96 phages = 17,672 binary infection outcomes. It also holds an ML model (AUC=0.883) with SHAP importances for 1,582 gene cluster features. In these data, Lambdavirus 411_P1 infects only 1/188 strains (0.5%), against 43.4% for Myoviridae. The report calls this consistent with widespread ManYZ receptor loss making lambda infection rare. [src: discoveries]

### Archaeal and Klebsiella homologues

The Fitness Browser holds one archaeal SNIPE protein, in *Methanococcus maripaludis* JJ (locus MMJJ_RS01635). It is annotated with PF13250 (DUF4041), PF13455 (Mug113/GIY-YIG nuclease) and PF10544 (DUF2525). This full two-domain protein has 129 fitness experiments. The report describes it as the first SNIPE homologue with genome-wide knockout phenotypes available for analysis. [src: discoveries]

The PhageFoundry *Klebsiella* genome browser contains 1 DUF4041 annotation, representing 3 proteins at 558 aa, the same length as *E. coli* SNIPE. It also contains 4,619 PTS_EIIC (PF02378/ManY family) annotations. *Klebsiella* is the only PhageFoundry species with both SNIPE and the ManX-family PTS domain PF00358. The report proposes that SNIPE could affect phage therapy efficacy in this pathogen. [src: discoveries]

## Subsurface Bacillota_B gene content and cultivation bias in clay

The discoveries log reports that deep-clay Bacillota_B genomes carry larger, not smaller, gene repertoires than soil relatives. It also reports that, within Bacillota_B, a cohort-level anaerobic-toolkit signal is mostly explained by phylum background, and that the cultured clay cohort represents the porewater fraction. One sulfate-reduction signal survives the phylum control, and an iron-reduction marker bug in an earlier clay analysis was corrected. These are single-report results from a small anchor cohort (n=10 in the genome-size comparison). [src: discoveries]

### Gene-content expansion, not streamlining

The report states that the subsurface streamlining pattern documented by Tian et al. 2020 for Patescibacteria/CPR (candidate phyla radiation) does not generalize to cultivable subsurface Firmicutes. The comparison used n=10 deep-clay anchor organisms, including Mont Terri Opalinus and Ca. Desulforudis audaxviator, against n=62 phylum-matched soil baseline organisms. [src: discoveries]

CheckM-rescaled genome size is 4.3 Mbp in the anchor and 3.2 Mbp in the baseline (Cohen's d = +1.37, Mann–Whitney p=0.013), so the anchor is 35% larger. The eggNOG ortholog group (OG) count is 2,771 versus 2,233 (d=+1.32, p=0.009). CheckM completeness is identical (94.7 vs 94.3, p=0.93), so the report states the expansion is not a MAG-quality artefact. [src: discoveries]

The report's interpretation is that streamlining is a Patescibacteria/CPR-specific adaptation to episymbiotic life on a host. Cultivable subsurface Firmicutes show the opposite pattern, which it calls consistent with Beaver & Neufeld 2024's self-sufficiency thesis and Becraft 2021's characterization of Ca. Desulforudis audaxviator. [src: discoveries]

### Cultivation bias in clay genomes

At Mont Terri Opalinus clay, the Bagnoud (2016) porewater paradigm describes sulfate-reducer dominance. The Mitzscherling (2023) rock-attached paradigm describes Geobacter/Geothrix iron-reducer dominance. The report turned this into a diagnostic: it computes sulfate-reduction (SR) markers (dsrAB-aprAB-sat) and iron-reduction (IR) markers (omcS / mtrC / mtrA) in cultured clay genomes. It compares them with Mitzscherling rock-attached frequencies (SRB ~0.2%, IRB ~7%) by binomial test. [src: discoveries]

The KBase Data Lakehouse's 9 anchor_deep clay genomes are 5/9 SR-positive, with binomial p=4×10⁻¹² against the rock-attached null. The report reads this as direct, quantitative evidence that the cohort represents the porewater fraction rather than the rock-attached fraction. [src: discoveries]

### Phylum control

Cohort-level toolkit-score enrichment looked like a strong deep-clay versus soil signal (deep 1.89 vs baseline 0.39). Bacillota_B contains Desulfosporosinus, BRH-c4a and BRH-c8a, the lineages that dominate cultured clay isolates. It carries Wood-Ljungdahl and group 1 [NiFe]-hydrogenase at high background rates even in soil, with a baseline mean toolkit of 1.65. [src: discoveries]

Within Bacillota_B, the phylum-level control removes most of the signal:

- Wood-Ljungdahl is not enriched in deep-clay isolates beyond phylum congeners (5/5 vs 15/19, p=0.54). [src: discoveries]
- NiFe-hydrogenase is not enriched either (5/5 vs 14/19, p=0.54). [src: discoveries]
- Only sulfate reduction survives the control (5/5 vs 4/19, p_BH=0.04). [src: discoveries]

The report warns that an apparent habitat signal at cohort level may be a phylum-level signature picked up by biased habitat sampling. [src: discoveries]

### Correction of the clay iron-reduction markers

The merged clay_confined_subsurface project (PR #231) used K07811, K17324 and K17323 as iron-reduction markers in its H3 test of a porewater versus rock-attached signature. This was a real bug, and the corrected analysis replaces it. K07811 is TMAO reductase (KOfam threshold 1336). The other two are glycerol ABC (ATP-binding cassette) transport ATP-binding (363) and permease (318) components. None is an iron-reduction marker. KEGG has no canonical KO (KEGG ortholog) for the Geobacter omcS or Shewanella mtr multi-heme outer-surface cytochromes. [src: discoveries]

The corrected detector combines PFAM PF02085 Cytochrom_CIII, PFAM PF22678 Cytochrom_c_NrfB-like, and ≥4 CXXCH heme-binding motifs on gene_cluster.faa_sequence. [src: discoveries] It gives very different per-cohort rates from the earlier misidentified-KO values:

- anchor_deep is 56% (was 11%). [src: discoveries]
- anchor_shallow is 40% (was 50%). [src: discoveries]
- soil_baseline is 41% (was 20%). [src: discoveries]

With corrected markers, none of the cohort comparisons is significant (all Fisher p ≥ 0.46). The clay project's interpretation of a Mitzscherling rock-attached IR-rich pattern in shallow clay was therefore an artefact. The SR-side H3 finding, with the correct markers K11180/K11181/K00394/K00395/K00958 and p=4×10⁻¹² against the rock-attached null, remains intact. [src: discoveries]

## Caveats and Open Work

- N17 comes from ibd_phage_targeting, and the adversarial-review recommendations appear in the log's meta entries. [src: discoveries]
- Some explanations are the report's own proposals. One example is that Ruminococcaceae loss inflates C. scindens abundance. [src: discoveries]
- Module-based predictions mean involvement in a process and do not assign a specific KO. [src: discoveries] ICA modules cover only non-essential genes. [src: discoveries]
- The log's falsifiability rule of "≤ 5 categories of 7" would pass under random allocation. [src: discoveries] A plan inherited "4-substudy meta-viable" without re-verification. [src: discoveries]
- Family-wise correction belongs on real hypothesis families, not on methodology revisions. [src: discoveries]

## Slots Into

- [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]]: the schema reversal of the H3a (b) verdict. [src: discoveries]
- [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]]: the collapse from 33 candidates to 3. [src: discoveries]
- [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]]: metabolomic LOSO ARI of 0.000. [src: discoveries]
- [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]]: paired adversarial review. [src: discoveries]
- [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content]]: the clinical-bias null. [src: discoveries]
