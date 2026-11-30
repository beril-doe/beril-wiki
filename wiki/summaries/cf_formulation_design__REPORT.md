---
type: "Summary"
description: "Summary of the project Rational Design of Protective Microbiome Formulations for Competitive Exclusion of *Pseudomonas aeruginosa* in Cystic Fibrosis Airways."
doc_type: "short"
full_text: "sources/cf_formulation_design__REPORT.md"
---
# Rational Design of Protective Microbiome Formulations for Competitive Exclusion of *Pseudomonas aeruginosa* in Cystic Fibrosis Airways

This report asks whether rationally designed commensal communities can suppress *Pseudomonas aeruginosa* in cystic fibrosis (CF) airways by metabolic competitive exclusion. It combines planktonic inhibition assays on 220 isolates, carbon source profiling of 430 isolates across 22 substrates, growth kinetics on 32 isolates, patient metagenomics from 175 samples, pairwise interaction data, and a pangenome analysis of 499 genomes across 5 core species. Its main answer is that metabolic overlap predicts inhibition only partially, that PA14 outgrows the average commensal on every tested substrate, that no selective prebiotic exists among the 22 tested substrates, and that exclusion must work through community-level resource depletion. The conclusions rest on one reference strain, planktonic assays and inferred engraftability, and the report states these as limits. [src: cf_formulation_design]

## Key Findings

### Metabolic competition is real but incomplete
Metabolic overlap with PA14 significantly predicts inhibition (r = 0.384, p = 2.3×10⁻⁶). A multivariate model that combines metabolic overlap, total growth on PA-preferred substrates, metabolic breadth and maximum growth explains 27% of variance (R² = 0.274). The report concludes that the strongest inhibitors combine metabolic competition with direct antagonism. The effect size is probably smaller out of sample: five-fold cross-validation gave CV R² = 0.145 ± 0.142, against a training R² of 0.274, and the report reads this as overfitting to the 142-isolate cohort. The report puts out-of-sample power closer to 15% than 27%, so the qualitative result stands but the effect size needs conservative reading. [src: cf_formulation_design]

### No single organism or selective prebiotic suffices, so design is community-level
PA14 outgrows the average commensal on every tested substrate. Individual commensals exceed PA14's maximum growth rate in 13.8% of substrate comparisons. [src: cf_formulation_design] Among the 22 tested substrates, no selective prebiotic exists. The report concludes that exclusion must work through community-level resource depletion. Multi-criterion optimization then points to a five-organism FDA-safe formulation (*Neisseria mucosa*, *Streptococcus salivarius*, *Micrococcus luteus*, *Rothia dentocariosa*, *Gemella sanguinis*), with 100% coverage of PA14's amino acid niche and 78% mean inhibition. An exhaustive triple search confirmed *M. luteus* + *N. mucosa* + *S. salivarius* as the global optimum, with score 0.562. Formulation sizes k=2 to k=5 cannot be told apart on composite score. *N. mucosa* is the best single organism, but its low niche coverage limits monotherapy. Two assumptions limit the design. Engraftability is inferred from patient prevalence, not measured after administration. Scoring also assumes additive inhibition, and the complete 10-pair interaction matrix for the 5-species core is a critical gap. The pairwise data that exist (8 comparisons across 5 unique pairs) are underpowered. They suggest near-additive inhibition for *N. mucosa* combinations and modest antagonism in some pairs. [src: cf_formulation_design]

### Commensal traits generalize across the species, and sugar alcohols are a candidate prebiotic
Pangenome analysis supports the measured commensal capabilities as species-level traits, with >95% conservation across hundreds of genomes. *R. dentocariosa* and *N. mucosa* are described as naturally lung-adapted, with 33–38% of pangenome genomes from respiratory sources. Two limits apply: *G. sanguinis* has a small pangenome of 7 genomes and the most pathway variability, and only 21 lung genomes across 5 species limit the lung comparison. *M. luteus* has zero lung genomes in the pangenome. Because no selective prebiotic was found among the tested substrates, genomic pathway comparison instead points to xylitol, myoinositol, arabinose and xylose, which commensals can metabolize and PA14 cannot. Separately, patient metatranscriptomics showed 47 KEGG pathways with >2× commensal-to-PA expression ratio in vivo, dominated by commensal-only PTS sugar transport systems for maltose, trehalose and N-acetylmuramic acid. The report says the genomic prebiotic prediction must be validated experimentally. [src: cf_formulation_design]

### The targets look stable in lung *P. aeruginosa*, but PA14 is an unrepresentative assay strain
Lung *P. aeruginosa* genomes lose sugar utilization pathways while amino acid catabolism stays invariant. Amino acid catabolic pathways were 97.4% conserved across 1,796 lung genomes. They were also identical between ExoU+ and ExoS+ strains. From this the report predicts that strains will respond similarly to the formulation. That is a prediction, not a measurement. PA14 is ExoU+ and Pel-only, and the report estimates it represents <5% of CF *P. aeruginosa*. CF isolates are 94% ExoS+ and 92% Pel+Psl+, so the report concludes PA14 is a poor model for chronic CF infection. The inhibition measurements have not been validated against ExoS+/PAO1-type strains. [src: cf_formulation_design]

## Metabolic overlap, inhibition prediction and direct antagonism

Metabolic overlap with *Pseudomonas aeruginosa* PA14 significantly predicts commensal inhibition of PA14, but it explains only part of the variance. The report concludes that the strongest inhibitors combine metabolic competition with direct antagonism. The statistical evidence comes from one 142-isolate cohort, and five-fold cross-validation shows the multivariate model overfits that cohort. [src: cf_formulation_design] See [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]] for the wider question and [[entities/pseudomonas-aeruginosa-pa14]] for the strain.

### Metabolic overlap predicts inhibition only partially

In the 142-isolate cohort, metabolic overlap with PA14, weighted by PA14's substrate preferences, significantly predicts planktonic inhibition (r = 0.384, p = 2.3×10⁻⁶). A multivariate model of overlap, total growth on PA-preferred substrates, metabolic breadth and maximum growth reaches R² = 0.274, so metabolic features explain only about 27% of the variance. Adding genus-level taxonomy raises R² to 0.360, an additional 8.6% of variance. The report reads this as intrinsic species-level mechanisms, likely direct antagonism, acting independently of metabolism. [src: cf_formulation_design]

The report considers hypothesis H1 (metabolic competition) supported but incomplete, because about 73% of variance is unexplained by metabolism alone. [src: cf_formulation_design]

### Caveat: overfitting

Five-fold cross-validation (CV) gives CV R² = 0.145 ± 0.142, below the training R² of 0.274. The report takes this to mean the multivariate model overfits the 142-isolate cohort. It estimates out-of-sample predictive power at closer to 15% than 27%. It says this does not invalidate the qualitative conclusion that overlap is a significant predictor (p = 2.3×10⁻⁶), but the effect size should be read conservatively. The report expects the overlap–inhibition relationship to generalize, but absolute R² may differ for under-represented taxa. [src: cf_formulation_design]

### Candidate direct antagonists

The report treats isolates whose inhibition substantially exceeds metabolic predictions as candidate direct antagonists. [src: cf_formulation_design] The top positive residuals are:

| Isolate | Residual |
|---|---|
| *S. salivarius* ASMA-737 | +74.1% [src: cf_formulation_design] |
| *G. sanguinis* ASMA-3044 | +62.2% [src: cf_formulation_design] |
| *N. mucosa* ASMA-3643 | +57.2% [src: cf_formulation_design] |

These species also dominate the report's FDA-safe formulations. The report suggests they combine metabolic competition with direct antagonism. It describes the dual-mechanism species as showing 57–74% more inhibition than their metabolic overlap predicts. It presents the identification of such species as a formulation design principle not previously articulated for respiratory pathogens. [src: cf_formulation_design] See also [[entities/streptococcus-salivarius]] and [[entities/neisseria-mucosa]].

### Multi-mechanism model

The report's data support a model in which effective formulations suppress *P. aeruginosa* through at least three mechanisms at once. [src: cf_formulation_design] The model assigns the following shares of PA14 inhibition variance:

- Metabolic competition accounts for about 27%. This is depletion of PA14's preferred amino acid substrates, which the overlap–inhibition correlation validates quantitatively. [src: cf_formulation_design]
- Direct antagonism accounts for an additional 9%, taken from taxonomy. The report suggests it is likely bacteriocins, secreted enzymes or contact-dependent killing, acting independently of resource competition. [src: cf_formulation_design]
- The remaining 64% likely reflects unmeasured factors. The report lists biofilm dynamics, pH effects, iron competition, quorum sensing interference and stochastic variation in the planktonic assay. [src: cf_formulation_design]

The report claims this is the first quantification of metabolic competition's predictive power for PA14 inhibition (R² = 0.274), and that it shows resource competition is a real but partial mechanism. [src: cf_formulation_design]

### Literature context and proposed follow-up

The report cites Rigauts et al. (2022) as showing that *Rothia mucilaginosa* suppresses NF-κB inflammation in cystic fibrosis (CF) airways. It cites Stubbendieck et al. (2023) as identifying a *R. dentocariosa* peptidoglycan endopeptidase that inhibits *Moraxella catarrhalis*. The report proposes that its *R. dentocariosa* isolates likely use similar mechanisms, which would explain their high inhibition residuals. [src: cf_formulation_design] See [[entities/rothia-dentocariosa]].

To find the mechanisms, the report proposes comparative genomics of the top direct antagonists against low-inhibition isolates of the same species. The antagonists are ASMA-737 *S. salivarius*, ASMA-3044 *G. sanguinis* and ASMA-3643 *N. mucosa*. The search would cover bacteriocin gene clusters, T6SS loci and secreted enzymes. [src: cf_formulation_design]

## PA14 substrate use, growth kinetics and the absence of selective amino acid prebiotics

In this report, Pseudomonas aeruginosa PA14 grew well on a defined set of amino acids, and PA14 outgrew the average commensal on every tested substrate. Individual commensals did exceed PA14's maximum growth rate in 13.8% of substrate comparisons (see the growth kinetics subsection). The report therefore found no selective amino acid prebiotic and concluded that competitive exclusion needs community-level niche coverage. [src: cf_formulation_design] The evidence comes from endpoint optical density (OD) assays and fitted growth curves.

### PA14 substrate profile

The carbon source utilization assay tested PA14 and 430 commensal isolates on 20 amino acids plus glucose and lactate. PA14 showed an amino acid preference hierarchy in synthetic CF (cystic fibrosis) sputum conditions. Its endpoint OD was 0.60 on proline, 0.56 on histidine, 0.46 on ornithine, 0.40 on glutamate, 0.36 on aspartate, 0.36 on isoleucine and 0.35 on arginine. [src: cf_formulation_design]

Glucose supported only moderate growth, at OD 0.22. Threonine, methionine, cysteine, serine and glycine supported essentially no growth (<0.07). [src: cf_formulation_design]

The report reads this profile as consistent with the amino acid-rich composition of CF sputum described by Palmer et al. (2005, 2007). It also says the profile validates that the assay conditions capture the relevant competitive landscape. This is the report's interpretation. The other reporter pathogens, *A. baumannii* and *K. pneumoniae*, showed distinct profiles. PA14's amino acid specialization is therefore not universal among CF pathogens, and formulations may need to be pathogen-specific. [src: cf_formulation_design] See [[entities/pseudomonas-aeruginosa-pa14]] and [[entities/cystic-fibrosis-sputum]].

### Growth kinetics: PA14 is fast, commensals may start earlier

Endpoint OD shows whether an organism can grow on a substrate, not how fast. The report extracted maximum growth rate (μ_max), lag time, carrying capacity and area under the curve (AUC) from 676,000 fitted curve points across 32 isolates. [src: cf_formulation_design]

Commensals beat PA14's maximum growth rate in only 13.8% of substrate comparisons, so PA14 is generally the fastest grower. Commensals started growing before PA14 in 43.1% of comparisons, defined as lag advantage > 0. The report suggests that pre-establishing commensals before PA14 exposure could matter more than raw growth rate. Its example is prebiotic biomass pre-loading. [src: cf_formulation_design]

Kinetic parameters correlate moderately with endpoint OD (r ≈ 0.40) but are not redundant. For the 29 isolates with all three assay types, adding kinetic features to the metabolic overlap model improves prediction to R² = 0.311. [src: cf_formulation_design]

The report argues that community biomass matters more than individual growth rate. In its example, a 3-organism consortium with each member growing at half PA14's rate still depletes resources 1.5× faster collectively. It also argues that the k=3 formulation's 100% niche coverage neutralizes PA14's fast growth on any single substrate, because all substrates are contested at once. [src: cf_formulation_design] See [[concepts/community-level-niche-coverage-and-resource-depletion-for-competitive-exclusion]].

### No selective amino acid prebiotic

The report computed selectivity ratios (commensal mean OD / PA14 OD) for all 20 tested substrates. PA14 outgrew the average commensal on every tested substrate. The most selective substrates were cysteine, threonine and methionine, with ratios of only 0.77–0.96. No amino acid or simple sugar gave commensals a clear growth advantage. Among the 22 tested substrates, the report found no selective prebiotic. [src: cf_formulation_design]

The report called this absence a key surprise and attributed it to PA14 being too metabolically versatile on amino acids. It concluded that exclusion must work through community-level resource depletion rather than individual substrate advantage. The result motivated a genomic extension analysis to search for untested substrates. [src: cf_formulation_design] See [[concepts/selective-prebiotics-for-commensal-consortia]].

### Why PA14 grows fast: enzymes, not translation

The report describes the *P. aeruginosa* genome as 6.58 Mb with 6,177 CDS. That is 2.5–3× larger than the formulation commensal genomes, at 2.1–2.7 Mb and 2,200–3,000 CDS. Growth curves (NB02) showed PA14 outgrowing most commensals on its preferred amino acids despite this size disadvantage. The report reads this as showing that catabolic enzyme efficiency, not ribosomal translation rate, drives the advantage. [src: cf_formulation_design]

Codon usage bias (CUB) analysis of ribosomal proteins (NB12) showed variation across species. Cross-species comparisons were confounded by GC content, which ranged from 31% for *G. sanguinis* to 73% for *M. luteus*. Extreme GC composition inflates scores regardless of growth optimization. The report concluded that CUB cannot reliably distinguish growth rate differences between its species. It treats the laboratory growth data, which directly measure competitive dynamics on the relevant substrates, as the ground truth. [src: cf_formulation_design] See [[entities/codon-usage-bias]].

## Multi-criterion formulation optimization, patient engraftability and recommended consortia

Multi-criterion optimization over communities of 1–5 organisms points to a five-organism, FDA-safe formulation of Neisseria mucosa, Streptococcus salivarius, Micrococcus luteus, Rothia dentocariosa and Gemella sanguinis. It reaches 100% coverage of Pseudomonas aeruginosa PA14's amino acid niche with 78% mean inhibition. An exhaustive search of triples supports the three-member optimum, and bootstrap intervals show that sizes k=2 to k=5 cannot be told apart on composite score. Engraftability is inferred from patient prevalence and activity, not measured after administration. [src: cf_formulation_design]

### Patient engraftability

The report used paired metagenomic (DNA abundance) and metatranscriptomic (RNA activity) data from 175 patient samples to find species that are both prevalent and metabolically active. It detected 134 species across the patient metagenomes. Engraftability score is prevalence × log(activity ratio), where activity ratio is metaRS CPM / metaG CPM, the transcriptional engagement per unit DNA. [src: cf_formulation_design]

Among inhibition-tested species, Neisseria mucosa has the highest score (1.595), combining high prevalence with strong transcriptional activity. Rothia dentocariosa (0.422) and Streptococcus salivarius (0.172) are also above the median. The report names a limit on all of these scores: patient prevalence is a proxy, not a direct measure of colonization persistence after probiotic administration. [src: cf_formulation_design]

### Scoring and safety filters

The scoring function evaluates formulations of 1–5 organisms on five criteria:
- PA14 niche coverage. [src: cf_formulation_design]
- Internal metabolic complementarity. [src: cf_formulation_design]
- Mean inhibition. [src: cf_formulation_design]
- Engraftability. [src: cf_formulation_design]
- FDA safety. [src: cf_formulation_design]

The optimization ran in two stages. The permissive filter excludes only well-known pathogens. The strict filter also excludes all Pseudomonas, Enterobacteriaceae and Staphylococcus. [src: cf_formulation_design]

The permissive filter picks out the most inhibitory organisms: Leclercia adecarboxylata (102%), Pseudomonas_E juntendi (94%) and S. epidermidis (99%). All three are clinically problematic, being an Enterobacteriaceae member, a non-aeruginosa Pseudomonas and a nosocomial Staphylococcus. The report states that the strict filter costs roughly 15% inhibition ceiling but doubles engraftability. [src: cf_formulation_design]

**Robustness of the optimum.** To check that restricting the search to the top 30 candidates missed nothing, the report enumerated all C(97,3) = 147,440 triples from the strict-safe pool. Of 127,598 valid unique-species formulations scored, Micrococcus luteus + Neisseria mucosa + Streptococcus salivarius was again the global optimum, with score 0.562. The report also reads the recurrence of the five-species core across formulation sizes as a robust solution rather than an optimization artifact. [src: cf_formulation_design]

Bootstrap resampling of the raw inhibition measurements 1,000 times gave 95% confidence intervals (CIs) on composite score [src: cf_formulation_design]:
- k=1: [0.753, 0.753] [src: cf_formulation_design]
- k=2: [0.514, 0.588] [src: cf_formulation_design]
- k=3: [0.551, 0.562] [src: cf_formulation_design]
- k=4: [0.534, 0.578] [src: cf_formulation_design]
- k=5: [0.520, 0.587] [src: cf_formulation_design]

All k=2 through k=5 intervals overlap, so these sizes are not statistically distinguishable on composite score. The report uses this to support k=2 as the practical primary candidate. [src: cf_formulation_design]

### Recommended strict-safe formulations

Coverage of the PA14 niche jumps from 18% to 100% when M. luteus joins the community. The report calls the full coverage of a 3–5 organism consortium an emergent community property that individual organism profiles do not predict. It presents this as demonstrating community-level competitive exclusion, where no single organism dominates but combinations achieve complete niche coverage. [src: cf_formulation_design]

- **k=1:** N. mucosa ASMA-3643 has composite 0.753, 18% coverage, 88% inhibition and engraftability 1.595. [src: cf_formulation_design]
- **k=2:** R. dentocariosa ASMA-2935 + N. mucosa ASMA-3643 has composite 0.588, 18% coverage, 84% mean inhibition and engraftability 0.820. [src: cf_formulation_design]
- **k=3:** M. luteus ASMA-2965 + N. mucosa ASMA-3643 + S. salivarius ASMA-737 has composite 0.562, 100% PA niche coverage, 75% mean inhibition and engraftability 0.140. [src: cf_formulation_design] The report calls it the minimum viable formulation, the first size with full niche coverage. [src: cf_formulation_design]
- **k=4:** R. dentocariosa ASMA-2935 + M. luteus ASMA-2965 + N. mucosa ASMA-3643 + S. salivarius ASMA-737 has composite 0.578, 100% PA14 niche coverage, 76% inhibition and engraftability 0.185. [src: cf_formulation_design] The report adds R. dentocariosa for lung tropism and direct antagonism depth. [src: cf_formulation_design]
- **k=5:** adding G. sanguinis ASMA-3044 to the k=4 members gives composite 0.587, 100% PA14 niche coverage, 78% mean inhibition and engraftability 0.188. [src: cf_formulation_design] The report describes it as maximum redundancy and inhibition depth. [src: cf_formulation_design]

M. luteus grows on 9 of PA14's 11 preferred substrates, including proline, histidine, glutamate, aspartate, arginine and glucose. These cover the amino acid substrates that N. mucosa and S. salivarius do not reach individually. It has the widest carbon utilization profile among strict-safe candidates and closes every remaining PA substrate gap in one addition. [src: cf_formulation_design]

### Core species profiles

Each entry gives best inhibition, engraftability, pangenome size, amino acid (AA) pathway conservation and lung genomes.
- **N. mucosa:** 88%, 1.595, 15 genomes in the analyzed clade, 16/18, 5 (33%) lung genomes. The PROTECT-linked N. mucosa clade is a separate clade, with 8 genomes and 18/18 conserved AA pathways; its genomes are not a subset of the 15. [src: cf_formulation_design]
- **S. salivarius:** 98%, 0.172, 153 genomes, 18/18, 5 (4%) lung genomes. [src: cf_formulation_design]
- **R. dentocariosa:** 79%, 0.422, 29 genomes, 14/18, 10 (38%) lung genomes. [src: cf_formulation_design]
- **G. sanguinis:** 85%, 0.202, 7 genomes, 7/18, 1 lung genome. [src: cf_formulation_design]
- **M. luteus:** 38%, 0.000, 295 genomes, 18/18, 0 lung genomes. [src: cf_formulation_design]

**Design rationale by species.**
- **N. mucosa:** It is the anchor, with the highest engraftability, strong inhibition (88%), lung adaptation (33%) and near-additive pairwise interactions. The report calls it the indispensable member at every k. [src: cf_formulation_design]
- **S. salivarius:** It has the highest individual inhibition (98%) and a residual of +74% beyond metabolic prediction, and it provides the direct antagonism backbone. [src: cf_formulation_design] The report cites BLIS K12 as established probiotic precedent [src: cf_formulation_design] and as having established respiratory probiotic credentials. [src: cf_formulation_design]
- **R. dentocariosa:** The report cites Stubbendieck et al. 2023 as published evidence for colonization resistance via a secreted endopeptidase. [src: cf_formulation_design]
- **G. sanguinis:** Its dual-mechanism residual is +62%, and it adds depth at k=5. [src: cf_formulation_design] It has the smallest pangenome (7 genomes), so the report considers strain selection most critical for this species. [src: cf_formulation_design]

### Literature context

The report cites Widder et al. (2022) for eight pulmotypes driven by ecological competition, and says its community-level niche coverage model operationalizes this concept for therapeutic design. It cites Rogers et al. (2015) for competitive exclusion between PA and H. influenzae in bronchiectasis. Anderson et al. (2017) found cystic fibrosis (CF) probiotic trials suggestive but inconclusive, partly for lack of rational strain selection. The report states that its multi-criterion optimization directly addresses this gap. [src: cf_formulation_design]

Drost and Fuhrmann (2025) showed that Lactiplantibacillus plantarum, a commonly proposed probiotic, enhanced PA pathogenicity in a CF sputum–epithelial cell model. The report cites this to underscore strict FDA safety filtering and species-specific validation over generic "probiotic" organisms. It lists a multi-criterion framework that integrates inhibition, metabolism, kinetics, engraftability, safety and interaction data as a novel contribution. [src: cf_formulation_design]

## Micrococcus luteus engraftment, the k=2 versus k=3 choice and mouse model plans

### Micrococcus luteus: coverage versus engraftment

Adding *Micrococcus luteus* at k=3 is what achieves 100% *Pseudomonas aeruginosa* (PA) substrate coverage. The report nonetheless finds that *M. luteus* has zero engraftability, because it was not detected in any patient metagenome. It also has zero lung genomes in the report's pangenome. The report describes it as primarily skin/environmental. The report calls this a fundamental design tension: the species most important for metabolic coverage is the least likely to persist in the lung. It cautions that this suggests engraftment challenges despite *M. luteus*'s metabolic contribution. [src: cf_formulation_design] See [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals]] and [[concepts/community-level-niche-coverage-and-resource-depletion-for-competitive-exclusion]].

### The k=2 versus k=3 choice

The report lists three paths forward. [src: cf_formulation_design]

- Accept the risk and test k=3 in mice. *M. luteus*'s broad carbon utilization may compensate for low natural prevalence if the dose is sufficient. [src: cf_formulation_design]
- Prioritize the k=2 formulation (*Rothia dentocariosa* + *Neisseria mucosa*). It has combined 84% inhibition and 0.820 engraftability, and gives up niche coverage for colonization reliability. [src: cf_formulation_design]
- Search for an alternative broad-spectrum metabolizer among lung-adapted species to replace *M. luteus*'s niche coverage role. [src: cf_formulation_design]

The report recommends k=2 (*R. dentocariosa* + *N. mucosa*) as the primary clinical candidate. [src: cf_formulation_design] It gives these properties of the pair:

- Both species are naturally lung-adapted, with 33–38% respiratory genomes in the pangenome. [src: cf_formulation_design]
- Both are dual-mechanism inhibitors, combining metabolic inhibition and direct antagonism. [src: cf_formulation_design]
- Their combined engraftability of 0.820 is nearly 6× higher than the k=3 formulation's 0.140. [src: cf_formulation_design]

The cost is coverage: k=2 achieves only 18% PA niche coverage. The report suggests the hypothesis that the high per-organism inhibition (84% mean) means direct antagonism may matter more than niche coverage for clinical efficacy. It states that the mouse model can test this hypothesis (Proposed Experiment 4.5). [src: cf_formulation_design] See [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]].

The k=3 formulation (*M. luteus* + *N. mucosa* + *S. salivarius*) is kept as an aspirational second-line candidate. It is contingent on demonstrating *M. luteus* lung engraftment in vivo. In parallel, the report proposes screening oral/respiratory Actinobacteria with broad carbon utilization, such as *Kocuria*, *Dermacoccus* or other Micrococcaceae with respiratory isolation records. The screen would use the PA14 carbon utilization panel. [src: cf_formulation_design] See [[entities/neisseria-mucosa]] and [[entities/rothia-dentocariosa]].

### Limits on the *N. mucosa* anchor

*N. mucosa* is the report's best single organism, with high engraftability and strong inhibition. Its low coverage limits monotherapy. The report treats its engraftment as an assumption. Respiratory colonization literature supplies only ecological context. Weyand (2017) reviewed *Neisseria* colonization models in the upper respiratory tract and noted *N. mucosa*'s prevalence in oral tissue. Clark (2020) reviewed how upper respiratory commensals regulate infection susceptibility. [src: cf_formulation_design]

### Proposed mouse experiment

The report proposes a chronic PA14 lung infection mouse model. It would test k=2 (*R. dentocariosa* + *N. mucosa*), k=3 (*M. luteus* + *N. mucosa* + *S. salivarius*) and k=5 formulations. Each would be tested with and without xylitol + xylose prebiotic supplementation. The k=2 versus k=3 comparison is meant to resolve the *M. luteus* question. It asks whether 100% niche coverage (k=3) outperforms a lung-adapted pair (k=2) with only 18% coverage but high engraftability. The k=5 arm tests whether additional species provide in vivo benefit. The prebiotic arm tests the sugar alcohol strategy, with xylitol for *S. salivarius* and xylose for *N. mucosa*. [src: cf_formulation_design] See [[concepts/selective-prebiotics-for-commensal-consortia]] and [[entities/xylitol]].

## Pairwise commensal interactions and the missing interaction matrix

The report asked whether commensal pairs interact additively when they inhibit *Pseudomonas aeruginosa* PA14. Its pairwise tests suggest that *Neisseria mucosa* pairs are near-additive and that some other pairs are modestly antagonistic. The evidence is thin: it rests on 8 comparisons across 5 unique pairs, which the report calls underpowered. The complete interaction matrix is missing, and the report treats it as a critical gap. [src: cf_formulation_design] See also [[concepts/pairwise-interaction-among-commensals-in-competition-assays]].

### Why the assumption matters

Formulation scoring assumes additive inhibition, meaning a combination's effect equals the mean of its members. If members synergize, the scoring underestimates the effect. If they antagonize, it overestimates it. The analysis relies solely on the RFU-based competition assay. The report describes this assay as testing 3 commensal pairs against PA14 at multiple inoculation densities. [src: cf_formulation_design] See [[concepts/multi-criterion-design-of-protective-microbiome-formulations]] for the wider design.

### Measured pair results

The report gives these values for five pairs against PA14. The synergy column is given as reported. The assay description cites 3 commensal pairs, while the limits cite 5 unique pairs. [src: cf_formulation_design] Each figure is stated here with its own claim.

| Pair | Mean pair inhibition | Mean single best inhibition | Synergy |
|---|---|---|---|
| *N. mucosa* + ASMA-2260 | 47% | 42% | +5.3% [src: cf_formulation_design] |
| ASMA-3913 + ASMA-2260 | 52% | 51% | +1.4% [src: cf_formulation_design] |
| *N. mucosa* + ASMA-2464 | 40% | 42% | −2.2% [src: cf_formulation_design] |
| ASMA-3913 + ASMA-2464 | 37% | 51% | −14.2% [src: cf_formulation_design] |
| ASMA-1478 + ASMA-1197 | −3% | 17% | −19.8% [src: cf_formulation_design] |

Overall mean synergy was −5.8%, which the report reads as mildly antagonistic on average. The *N. mucosa* pairs were near-additive (+5.3% and −2.2%). The report takes this as support for using *N. mucosa* as a formulation anchor that does not interfere with partners. NB08 also found some strongly antagonistic pairs, with synergy as low as −19.8%. [src: cf_formulation_design] See [[entities/neisseria-mucosa]].

### Limits of the data

Only 3 A × 3 B isolate combinations were tested. This limits prediction of interactions for the full formulation. Current data cover only 5 of the 10 possible pairs in the 5-species formulation. [src: cf_formulation_design]

The `fact_pairwise_interaction` table proved identical to `fact_carbon_utilization`, with correlation = 1.0 and mean difference = 0.0. Endpoint OD (optical density) data therefore do not capture co-culture metabolic interactions. Per-substrate interaction analysis is not possible with current data. The RFU-based competition assay does capture pairwise effects. [src: cf_formulation_design]

### The missing matrix

The report warns that a single antagonistic interaction between untested core members could invalidate the whole formulation design. The additive scoring behind all NB05 and NB05b formulation rankings stays provisional until the complete matrix is measured. Its highest-priority proposed experiment measures all 10 pairwise combinations of the 5 core species in the PA14 competition assay at multiple inoculation densities. The report expects this matrix to do three things [src: cf_formulation_design]:
- validate or correct the additive formulation scores;
- identify combinations that must be avoided;
- inform which 3- and 4-member subsets advance to mouse models.

## Sugar alcohol and pentose prebiotics from genomic pathway comparison

Genomic pathway comparison in this report points to sugar alcohols and pentoses as candidate prebiotics: substrates that commensals can metabolize but *Pseudomonas aeruginosa* PA14 cannot. The evidence is genomic prediction, backed by patient metatranscriptomics that the report says corroborates it. The report itself says the prediction must be validated experimentally. [src: cf_formulation_design] See [[concepts/selective-prebiotics-for-commensal-consortia]] and [[entities/pseudomonas-aeruginosa-pa14]].

### Approach

GapMind predicts completeness for ~80 carbon and amino acid pathways, many not among the report's 22 tested substrates. The report compared pathway completeness between its 5 core commensals and *P. aeruginosa* across the pangenome. It found six GapMind pathways that are complete in at least one commensal species but absent in PA14. Each is carried by only 1–2 of the 5 core species, so these are species-specific capabilities and not consortium-wide ones. [src: cf_formulation_design]

### Pathway results

The table gives PA completeness, commensal carriage and selectivity for each pathway.

| Pathway | PA completeness | Commensal carriage | Selectivity |
|---|---|---|---|
| Myoinositol | 0% | *R. dentocariosa* (100%) | 1.00 [src: cf_formulation_design] |
| Xylitol | 0% | *S. salivarius* (98%), *G. sanguinis* (100%) | 1.00 [src: cf_formulation_design] |
| Xylose | 0% | *N. mucosa* (100%), *G. sanguinis* (100%) | 1.00 [src: cf_formulation_design] |
| Arabinose | 0% | *N. mucosa* (100%), *G. sanguinis* (100%) | 1.00 [src: cf_formulation_design] |
| Fucose | 1% | *N. mucosa* (100%), *G. sanguinis* (100%) | 0.99 [src: cf_formulation_design] |
| Rhamnose | 1% | *N. mucosa* (100%), *G. sanguinis* (100%) | 0.99 [src: cf_formulation_design] |

Patient metatranscriptomics corroborates the genomic predictions. In vivo, 47 KEGG pathways show a >2× commensal-to-PA expression ratio. They are dominated by PTS sugar transport systems for maltose, trehalose and N-acetylmuramic acid, which only commensals express. The report concludes that sugar alcohols (xylitol, myoinositol) and pentoses (xylose, arabinose, fucose, rhamnose) are strong prebiotic candidates. [src: cf_formulation_design]

### Formulation implications

Because the capabilities are species-specific, the report proposes pairings. Xylitol would benefit *S. salivarius* (the top inhibitor). Xylose, arabinose and fucose would benefit *N. mucosa* (the engraftment anchor) and *G. sanguinis*. It hypothesizes that a multi-prebiotic cocktail targeting different formulation members may work better than a single prebiotic. [src: cf_formulation_design] See [[entities/streptococcus-salivarius]] and [[entities/neisseria-mucosa]].

The report frames this as qualitatively different from amino acid supplementation. Amino acids compete on PA14's substrates, while sugar alcohols feed commensals on substrates PA14 cannot access. [src: cf_formulation_design]

### Practicality and clinical context

The report states that these substrates are genomically complete in formulation species, absent from PA14's metabolic repertoire, and actively transported by commensals in patient airways. It also describes them as commercially available and FDA-GRAS. [src: cf_formulation_design] These are the report's assertions.

For xylitol, the report says it is already used in CF (cystic fibrosis) airway products for other indications. It describes xylitol as FDA-approved for CF airway use with mucolytic/antimicrobial properties, which makes it a dual-purpose prebiotic opportunity. [src: cf_formulation_design] See [[entities/xylitol]].

The report supports xylitol with literature. It cites Durairaj et al. (2007) as demonstrating the safety of inhaled xylitol in CF patients. It cites Singh et al. (2020) as a randomized controlled trial of aerosolized hypertonic xylitol versus saline during CF exacerbations. The report says these studies establish the delivery route and safety profile its prebiotic strategy would use. [src: cf_formulation_design]

### Caveats and proposed validation

The prediction of 100% commensal pathway completeness versus 0% PA is strong but needs experimental validation. The report proposes testing the 5 core formulation species and PA14 on xylitol, myoinositol, xylose, arabinose, fucose and rhamnose as sole carbon sources. It would use endpoint OD (optical density) and growth curves. The expected outcome is that commensals grow and PA14 does not, with selectivity ratios >10, versus <1 for all tested amino acids. [src: cf_formulation_design]

## Species-level metabolic conservation and lung tropism of formulation species

The report asked whether the metabolic capabilities measured in its commensal isolates are species-level traits, and whether the two formulation anchor species are lung-adapted. Its pangenome analysis supports species-level traits, and it describes Rothia dentocariosa and Neisseria mucosa as naturally lung-adapted, with 33–38% of their pangenome genomes from respiratory sources. The main caveats are small genome counts for some species and sparse lung metadata. The conservation analysis covered five formulation species, and a separate sensitivity check examined a second Neisseria mucosa clade. [src: cf_formulation_design]

### Species-level conservation of metabolic pathways

The report calls its conservation hypothesis (H5) strongly supported. It concludes that the measured capabilities are species-level traits conserved across hundreds of genomes. To test whether PROTECT isolate carbon-utilization profiles generalize between strains, it examined GapMind pathway conservation across 499 pangenome genomes in its 5 core species. [src: cf_formulation_design] See [[entities/gapmind]] and [[concepts/species-level-conservation-of-metabolic-pathways-across-pangenomes]].

The table gives the pathways conserved at >95% for each species. The Neisseria mucosa row uses the values from the report's clade clarification (the 15-genome clade, 16/18 amino acid and 27/62 carbon pathways), not the earlier table's 16/16 and 27/27. [src: cf_formulation_design]

| Species | Genomes | Amino acid pathways | Carbon pathways |
|---|---|---|---|
| Micrococcus luteus | 295 | 18/18 (100%) | 39/39 (100%) [src: cf_formulation_design] |
| Streptococcus salivarius | 153 | 18/18 (100%) | 32/35 (91%) [src: cf_formulation_design] |
| Rothia dentocariosa | 29 | 14/18 (78%) | 39/41 (95%) [src: cf_formulation_design] |
| Neisseria mucosa | 15 | 16/18 | 27/62 [src: cf_formulation_design] |
| Gemella sanguinis | 7 | 7/18 (39%) | 37/39 (95%) [src: cf_formulation_design] |

Gemella sanguinis showed the most pathway variability. Its pangenome is small, at 7 genomes. The report suggests that strain selection matters most for this species. For the other four species, the report concludes that any well-characterized strain should provide equivalent metabolic competition. It presents this as translational assurance for species-level formulation design. [src: cf_formulation_design]

The report contrasts this result with Shao et al., who found strong strain-level functional divergence in pangenome-guided Bifidobacterium probiotic design. It calls its own >95% conservation "the opposite scenario". [src: cf_formulation_design]

### Neisseria mucosa clade sensitivity check

The pangenome holds two N. mucosa clades. The conservation analysis used s__Neisseria_mucosa_A (15 genomes). The PROTECT isolate reference genome GCA_003028315.1 maps to s__Neisseria_mucosa (8 genomes). A sensitivity check on the 8-genome clade showed stronger amino acid conservation: 18/18 pathways at >95%, against 16/18 for the 15-genome clade. Carbon conservation was also stronger, at 37/62 pathways against 27/62. The 8-genome clade contains 1 respiratory genome. The report concludes that the primary analysis, if anything, understates conservation for this anchor species. [src: cf_formulation_design]

### Lung tropism of the anchor species

The report queried NCBI environmental metadata for all pangenome genomes in its five species. It found 21 lung or respiratory genomes. Rothia dentocariosa contributed 10 (38% of its species) and Neisseria mucosa contributed 5 (33%). The report describes both as lung-adapted, with 33–38% of pangenome genomes from respiratory sources. It states that they are naturally respiratory organisms, not gut commensals being repurposed. [src: cf_formulation_design] See [[entities/rothia-dentocariosa]], [[entities/neisseria-mucosa]] and [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals]].

Lung-adapted Streptococcus salivarius genomes showed L-malate enrichment (+0.39 score). They also showed sorbitol depletion (−0.82). The report suggests this reflects metabolic adaptation to the airway carbon landscape. [src: cf_formulation_design]

The report calls these findings consistent with two published studies. Rigauts et al. (2022) showed Rothia mucilaginosa enrichment in healthy airways. Stubbendieck et al. (2023) demonstrated R. dentocariosa-mediated colonization resistance in the nasal tract. [src: cf_formulation_design]

### Limits

Only 21 lung genomes across 5 species limit the lung adaptation comparison. [src: cf_formulation_design]

## Pseudomonas aeruginosa lung adaptation and strain-invariant amino acid targets

In lung *Pseudomonas aeruginosa* (PA), the report finds that sugar pathways are lost while amino acid catabolism stays conserved. Amino acid pathways were 97.4% conserved across 1,796 lung PA genomes. The sources are a pangenome survey, patient metatranscriptomics during acute exacerbation, and a comparison of 15 PROTECT strain groups. The formulation-wide statements are predictions from the report. [src: cf_formulation_design] See [[concepts/pathogen-metabolic-adaptation-in-the-lung-and-stability-of-competition-targets]] and [[entities/gapmind]].

### Lung adaptation: sugar pathway loss

The pangenome analysis covered 6,760 PA genomes, 5,199 with metadata, of which 1,796 were from lung/respiratory or CF sources. Seven GapMind pathways differed significantly (FDR, false discovery rate, < 0.05) between lung and non-lung PA, and all were carbon source pathways lost in lung PA. The reported differences were sorbitol −0.165, mannitol −0.204 and gluconate −0.185. The report reads this as metabolic streamlining: sugar catabolism is dispensable and under relaxed selection in amino acid-rich sputum. It concludes that amino acid dependence is an evolutionary adaptation. That reading is an interpretation of the pathway differences. The loss of sorbitol, mannitol and gluconate pathways is also listed as a novel contribution. [src: cf_formulation_design]

Patient metatranscriptomics gave a related picture during acute exacerbation. PA downregulated 170 of 207 measured pathways. Cysteine and methionine biosynthesis expression was 10× lower. OprD, described as imipenem resistance, was 13× lower. Only phosphate transport was upregulated, by 64×. The report suggests that such metabolically quiescent PA, scavenging host amino acids, may be more vulnerable to competitive exclusion. [src: cf_formulation_design]

### Amino acid targets are invariant

Across the 1,796 lung PA genomes, amino acid catabolic pathways were 97.4% conserved (mean completeness). Proline, PA14's top substrate, was complete in 97% of lung isolates. The main variation among lung PA (PC1, principal component 1, = 79%) lay in the sorbitol, mannitol and gluconate pathways. The formulation does not target these. The report concludes that the competition targets are evolutionarily stable. [src: cf_formulation_design]

Two metabolic subpopulations were found. A major cluster of 1,743 genomes (97%) had full metabolic capacity. A minor cluster of 53 genomes (3%) lacked TCA (tricarboxylic acid) cycle intermediates. The minor cluster was CF-enriched (25% CF vs 16%). The report suggests it may be chronically adapted PA that depends more on external metabolites and is potentially more vulnerable to exclusion. [src: cf_formulation_design] This is a hypothesis.

CF-derived PA showed 6 FDR-significant differences from non-CF lung PA. All were in sugar-related pathways, with zero amino acid differences. On this basis the report predicts that formulations designed for general lung PA should work equivalently for CF PA. It also proposes that one formulation should work across PA variants. [src: cf_formulation_design]

### Strain variation within the PROTECT collection

Among 15 PROTECT PA strain groups, genome size ranged from 6.12 Mb (5,668 CDS) to 7.35 Mb (7,026 CDS), a 24% gene-content difference. The largest group (725, 98 isolates) carried 1,358 extra genes compared with the smallest. All 15 groups kept the same amino acid catabolic pathways at 97%+ conservation. The report hypothesizes that the extra genes are conditionally expressed accessory functions, such as prophages, mobile elements, resistance islands and niche-specific adaptations. It proposes that these affect virulence and persistence, not amino acid growth rate. It notes that within-species genome size variation is a much weaker growth-rate predictor than cross-species variation. [src: cf_formulation_design]

From this the report predicts that PA strains will respond similarly to the formulation, because the competitive targets are invariant. It expects strains to differ in virulence, antibiotic resistance and biofilm properties. These affect disease severity but are orthogonal to the metabolic competition mechanism. It also states that clinical outcomes will depend on virulence and biofilm properties that vary between strains. [src: cf_formulation_design] See [[concepts/pseudomonas-aeruginosa-strain-diversity-and-representativeness-of-reference-strains]].

### Virulence profiling done and phenotyping proposed

The report has already profiled virulence genomically. In its per-isolate virulence profiling section (2.15), it profiled all 643 annotated PROTECT PA genomes for 32 virulence genes spanning T3SS (type III secretion system) effectors, biofilm operons, alginate biosynthesis, quorum sensing, iron acquisition and T6SS. [src: cf_formulation_design] Of the 643 genomes, 304 (47%) are PAO1-like (ExoS+) and 48 (7%) are PA14-like (ExoU+). The other 291 (45%) are intermediate because they lack clear T3SS annotation in GenomeDepot. [src: cf_formulation_design] Strain group correlates strongly with virulence type: entire groups are uniformly PAO1-like or uniformly PA14-like. The report reads this as T3SS effector type being a clonal trait inherited within lineages, not a horizontally transferred variable. [src: cf_formulation_design]

The remaining work is proposed in the report's section 4.7. It would characterize the 15 PROTECT strain groups for virulence factors (T3SS effectors and exotoxins), biofilm formation capacity and antibiotic resistance profiles. It would correlate these with the 1,358-gene accessory genome that separates the largest from the smallest group. [src: cf_formulation_design] The results would inform three decisions:
- whether some patients need formulation plus antibiotics; [src: cf_formulation_design]
- whether biofilm-adapted strains resist exclusion through spatial refuge rather than metabolic advantage; [src: cf_formulation_design]
- which strain groups to prioritize for mouse testing. [src: cf_formulation_design]

The expected outcome is an annotation that links strain-group differences to virulence, biofilm and resistance rather than metabolic competition, which would confirm one formulation design for all variants. [src: cf_formulation_design]

## Pseudomonas aeruginosa virulence systems and the representativeness of PA14

PA14 is the strain used in the report's inhibition assays. The report's genomic survey finds that PA14 is ExoU+ and Pel-only, whereas most CF (cystic fibrosis) genomes are ExoS+ and carry both Pel and Psl. It concludes that PA14 is a poor model for chronic CF infection and that it represents <5% of CF *P. aeruginosa*. All inhibition assays used PA14, and the inhibition measurements have not been validated against ExoS+/PAO1-type strains. [src: cf_formulation_design] See also [[concepts/pseudomonas-aeruginosa-strain-diversity-and-representativeness-of-reference-strains]] and [[entities/pseudomonas-aeruginosa-pa14]].

### How PA14 and PAO1 differ

The report says PA14 and PAO1 differ in T3SS (type III secretion system) effectors (ExoU versus ExoS), in biofilm polysaccharides (Pel-only versus Pel+Psl), and in regulatory state (a ladS mutation). It cites Grace et al. (2022) as a review of these differences, including the psl deletion and the ladS frameshift. [src: cf_formulation_design]

### Distribution across 6,760 genomes

ExoS dominates in CF, and ExoU becomes more common in non-CF settings. The analysis covers 6,760 genomes, with environmental metadata for 4,769. [src: cf_formulation_design] The table gives the share of genomes carrying each effector, by source.

| Source | ExoS+ | ExoU+ | Both | Genomes |
|---|---|---|---|---|
| CF patient | 94% | 5% | 0% | 291 [src: cf_formulation_design] |
| Lung/respiratory | 82% | 16% | 1% | 1,505 [src: cf_formulation_design] |
| Other clinical | 63% | 33% | 3% | 1,731 [src: cf_formulation_design] |
| Environmental | 62% | 35% | 1% | 370 [src: cf_formulation_design] |

The report reads the higher ExoU share outside CF as consistent with ExoU being an acute cytotoxic effector, not a chronic colonization factor. This is an interpretation. The report also detects exoS+/exoU+ co-expressing strains in 1.5% of genomes, concentrated in non-CF clinical settings. It relates this to Song et al. (2023), who described emerging hypervirulent co-expressing strains. [src: cf_formulation_design]

The literature agrees with the CF figure. Hu et al. (2013) found a predominantly exoS+/exoU– genotype in longitudinal CF isolates from young children. Sarges et al. (2020) reported similar ExoS dominance, with exoS+/exoU+ as a rare variant. The report says its 94% ExoS+ result is consistent with these studies and extends them to 291 genomes. [src: cf_formulation_design]

### Biofilm and regulatory genes

PA14's biofilm architecture is rare in the species. Of the genomes analysed, 96.4% carry both Pel and Psl operons (PAO1-like). Only 3.5% are Pel-only (PA14-like), with slight enrichment in CF (8%) over environmental genomes (3%). The report calls PA14's psl deletion a rare variant that does not represent the species. For CF genomes it gives 94% ExoS+ and 92% Pel+Psl+. [src: cf_formulation_design]

Bakta annotation detects ladS in only 0.5% of genomes. The report calls PA14's ladS frameshift an extreme outlier that locks the strain into an acute-virulence regulatory state. [src: cf_formulation_design]

### Isolates in the PROTECT collection

In the PROTECT collection of 651 genomes, 47% carry exoS and 7% carry exoU. The other 45% are unannotated for T3SS effectors, because GenomeDepot gene names have a coverage gap. The report profiled 643 annotated genomes for 32 virulence genes. These cover T3SS effectors, biofilm operons, alginate biosynthesis, quorum sensing, iron acquisition and T6SS. It classified each isolate as PAO1-like, PA14-like or intermediate, using ExoU/ExoS status, biofilm architecture and ladS presence. [src: cf_formulation_design]

Of the 643 genomes, 304 (47%) are PAO1-like (ExoS+) and 48 (7%) are PA14-like (ExoU+). The other 291 (45%) are intermediate, because they lack clear T3SS annotation in GenomeDepot. Among classifiable isolates, 86% are PAO1-like. The report takes this as confirmation at the isolate level that PA14 is not representative of the PROTECT CF collection. Strain groups are uniformly PAO1-like or uniformly PA14-like. The report interprets this as T3SS effector type being a clonal trait inherited within lineages, not a horizontally transferred one. [src: cf_formulation_design] See [[entities/protect-genome-depot]].

### Pfam-based phylogenetic context

Gene names are unreliable for comparing across databases. PROTECT genomes (annotated by GenomeDepot) and pangenome genomes (annotated by bakta/eggNOG) use different annotation pipelines. The report therefore built a tree from Pfam protein domain profiles, used as a pipeline-independent vocabulary. The two databases share 2,850 standardized Pfam domains, with ~3,200 unique domains per genome. [src: cf_formulation_design]

The tree spans 165 genomes: 13 PROTECT strain group representatives, 150 sampled lung/airway pangenome genomes, and the PAO1 and PA14 reference strains. It uses Jaccard distances on 1,557 variable Pfam domains, present in 5–95% of genomes. PROTECT isolates are spread across lung *P. aeruginosa* diversity, not clustered in one lineage. The report reads this as the collection sampling the breadth of CF genomic variation. ExoU+ isolates cluster apart from the ExoS+ majority. The report calls this consistent with PAPI-1/PAPI-2 pathogenicity island acquisition as a deep phylogenetic event. The Newick file `data/pa_pfam_tree.nwk` allows re-visualization with other annotation schemes. [src: cf_formulation_design]

### Implications for the formulation

Amino acid catabolic pathways are identical between ExoU+ and ExoS+ *P. aeruginosa*. GapMind score differences are <0.03 on a 1–5 scale, with zero FDR-significant pathways. The report takes this to confirm that the formulation mechanism is independent of virulence genotype. It predicts that one formulation should work against all variants regardless of T3SS effector type. [src: cf_formulation_design]

The report also suggests that ExoS dominance may help. ExoS mediates slower apoptotic killing than ExoU's rapid cytotoxic lysis, which could give competitive exclusion a wider time window. [src: cf_formulation_design] This is a suggestion, not a measurement.

### Caveats

- All inhibition assays used PA14, which is ExoU+ and Pel-only and represents <5% of CF *P. aeruginosa* isolates. [src: cf_formulation_design] The PA14-based assays therefore tested a minority CF variant. [src: cf_formulation_design]
- The inhibition measurements have not been validated against ExoS+/PAO1-type strains. The pangenome result on amino acid catabolism does not replace that validation. [src: cf_formulation_design]
- Clinical CF isolates, especially mucoid variants adapted to chronic infection, may respond differently to competitive exclusion than PA14. [src: cf_formulation_design]
- In the PROTECT collection, 45% of genomes lack T3SS annotation, so the isolate-level percentages depend on the classifiable subset. [src: cf_formulation_design]
- The report elevates Proposed Experiment 4.6, which extends testing to PAO1 and clinical strains, because confirming inhibition against ExoS+ strains is essential. [src: cf_formulation_design] The proposal is to repeat the inhibition and carbon utilization assays against PAO1 and 3–5 mucoid clinical isolates from the PROTECT collection. [src: cf_formulation_design]

## Assay limits, biofilm gap and proposed extended profiling

The report's inhibition assays are limited to planktonic cultures and a 22-carbon-source panel, and it proposes a biofilm competition model and an extended metabolic profiling panel to close those gaps. [src: cf_formulation_design] These are stated limits and proposals, not results. See [[concepts/generalizability-limits-of-planktonic-single-strain-inhibition-assays]] for the wider context.

### Assay limits

The report's Pseudomonas aeruginosa PA14 inhibition assays measure only planktonic competition. PA14 in cystic fibrosis (CF) lungs grows mainly in biofilms, where metabolic dynamics, diffusion gradients and spatial structure differ substantially. The report adds that planktonic inhibition may not translate to biofilm disruption, because the CF lung holds structured biofilm communities and not well-mixed planktonic cultures. [src: cf_formulation_design]

The substrate panel is also limited. The report tested 22 carbon sources. These cover major amino acids and glucose/lactate. They omit mucins, lipids, iron, polyamines and the sugar alcohols that the report's genomic analysis predicts to be important. [src: cf_formulation_design]

### Proposed biofilm competition experiment

The report proposes establishing PA14 biofilms on CF bronchial epithelial cell cultures (CFBE) and then challenging them with formulation organisms. It would measure PA14 CFU and biofilm biomass over 48 hours. [src: cf_formulation_design]

### Proposed extended metabolic profiling

The report proposes testing the 5 core formulation species on an expanded substrate panel. [src: cf_formulation_design] The panel includes:
- N-acetylglucosamine, which the report identifies as a mucin component. [src: cf_formulation_design]
- Putrescine/spermidine, which the report identifies as polyamines. [src: cf_formulation_design]
- Iron-limited conditions. [src: cf_formulation_design]
- pH 6.5, which the report gives as CF sputum pH. [src: cf_formulation_design]

The report's rationale is that the CF lung contains nutrients beyond amino acids. Competition under CF-relevant stresses, such as iron limitation and acidic pH, may reveal additional competitive advantages or vulnerabilities. [src: cf_formulation_design]

## Clinical background, study design and PROTECT data sources

The report studies chronic *Pseudomonas aeruginosa* infection in cystic fibrosis (CF) airways and tests whether commensal communities can exclude it metabolically. [src: cf_formulation_design] This section covers the clinical problem, the design theory and the PROTECT data. It rests on the report's clinical statements, its design hypotheses, its data inventory and its own account of its cohort limits.

### Clinical problem and design theory

The report describes chronic *Pseudomonas aeruginosa* infection as the primary driver of lung function decline in CF. It states that the pathogen chronically colonizes the airways of most CF patients by early adulthood. Once established, it switches to amino acid catabolism as its primary carbon source, forms biofilms and becomes increasingly antibiotic-resistant. Current treatments rely on repeated antibiotic courses that select for resistance and disrupt the commensal microbiome. [src: cf_formulation_design]

The report investigates whether rationally designed commensal communities can suppress *P. aeruginosa* through metabolic competitive exclusion, which it calls "eating their lunch". Its working theory is that commensals can exclude the pathogen by consuming the carbon sources it depends on. These are primarily amino acids abundant in CF sputum: proline, histidine, ornithine, glutamate, aspartate and arginine. The report hypothesizes that if a consortium depletes these substrates faster than the pathogen can use them, the pathogen's growth is resource-limited. It also hypothesizes that prebiotics, which feed commensals but not the pathogen, could give the consortium a biomass advantage before competition begins. [src: cf_formulation_design]

The report sets out criteria for optimizing formulations. A formulation must:
- cover the pathogen's metabolic niche [src: cf_formulation_design];
- avoid internal metabolic competition among members [src: cf_formulation_design];
- persist in the patient airway, which the report calls engraftability [src: cf_formulation_design];
- be FDA-acceptable as a live biotherapeutic product. [src: cf_formulation_design]

Ideally it also combines metabolic competition with direct antagonism mechanisms. [src: cf_formulation_design]

### Study design and data sources

The report integrates the PROTECT CF Synbiotic Cocktail Study (4,949 isolates from 175 CF/NCFB patient samples) with the KBase Data Lakehouse pangenome of 293,000 genomes and GapMind metabolic pathway predictions. The integrated analysis combines planktonic inhibition assays (220 isolates), carbon source utilization profiling (430 isolates × 22 substrates, the count given in the report's limitations section), growth kinetics (32 isolates), patient metagenomics (175 samples), pairwise interaction data, and pangenome analysis (499 genomes across 5 core species, the count in the report's pangenome validation section). Species names follow GTDB taxonomy, which may differ from NCBI names. *Pseudomonas_E* denotes a non-aeruginosa *Pseudomonas* clade distinct from *P. aeruginosa*. [src: cf_formulation_design]

The report's sources include the following:
- PROTECT Gold (`~/protect/gold/`) has 23 tables (30.5M rows). They hold isolate catalogs, inhibition assays, carbon utilization, growth kinetics, patient metagenomics and pairwise interactions. [src: cf_formulation_design]
- `kbase_ke_pangenome` supplies the `genome`, `gapmind_pathways` and `ncbi_env` tables. These give GapMind metabolic predictions and environmental metadata for 499+ genomes in 6 species clades. [src: cf_formulation_design]
- `protect_genomedepot` supplies `browser_genome` and `browser_gene_sampled`. These give PROTECT isolate genome annotations and reference-genome linkage. [src: cf_formulation_design]

### The PROTECT isolate collection

The PROTECT study produced 23 structured data tables (30.5M total rows). They cover 4,949 isolates from 211 species across 175 patient samples (133 CF, 41 NCFB, 43 subjects, 4 clinical states). The collection is dominated by *P. aeruginosa* (655 isolates), *S. aureus* (379) and *Rothia dentocariosa* (318). The report says this reflects the typical CF airway microbiome plus deliberate oversampling of pathogens. Genome quality is high, with mean completeness 99.8% and median contamination 0.08%. [src: cf_formulation_design]

Three assays give complementary views of competitive potential:
- planktonic inhibition of PA14, tested with 220 isolates [src: cf_formulation_design];
- carbon source utilization profiling, with 430 isolates on 22 substrates [src: cf_formulation_design];
- growth kinetics, with 32 isolates and full time-series curves. [src: cf_formulation_design]

### The core cohort and its limits

The core analysis cohort has both inhibition and carbon utilization data. It comprises 142 isolates from 62 species. This overlap limits multivariate model power, and growth kinetics exist for only 32 isolates. The cohort is enriched for species with multiple assay types, so it may over-represent organisms prioritized for deeper characterization. It covers 62 of 211 species (29%). [src: cf_formulation_design]

The core cohort keeps the same top genera as the full collection, but their shares differ. The report attributes the enrichment to deliberate selection of inhibition-tested species. [src: cf_formulation_design]
- *Rothia*: 22% of the core cohort versus 6% of the full collection. [src: cf_formulation_design]
- *Streptococcus*: 15% versus 8%. [src: cf_formulation_design]
- *Neisseria*: 8% versus 3%. [src: cf_formulation_design]
- *Gemella*: 7% versus 3%. [src: cf_formulation_design]

## Data files, notebooks and scripts

The report provides analysis notebooks and tab-separated data tables. [src: cf_formulation_design]

### Notebooks tied to results

The results sections cite specific notebooks. 01_data_integration_eda.ipynb supports the data integration and carbon utilization results. 03_explaining_inhibition.ipynb supports the metabolic-overlap and inhibition analysis. 02_growth_kinetics.ipynb supports the growth-kinetics analysis. 04_patient_ecology.ipynb supports the patient ecology analysis. The formulation optimization is in 05_formulation_optimization.ipynb and 05b_formulation_strict_safety.ipynb. 06_prebiotic_pairing.ipynb supports the prebiotic pairing analysis. 10_pa_lung_adaptation.ipynb supports the *Pseudomonas aeruginosa* lung-adaptation analysis. 13_pa_virulence_systems.ipynb supports the virulence-system analysis. 14_pa_isolate_profiling_tree.ipynb supports the isolate profiling and phylogenetic analysis. [src: cf_formulation_design]

### Key data tables

- data/isolate_master.tsv (429 rows) is the master analysis table, combining taxonomy, carbon utilization, inhibition and metabolic overlap. [src: cf_formulation_design]
- data/formulations_ranked.tsv (22,389 rows) holds permissive-filter formulation scores for k=1–5. [src: cf_formulation_design]
- data/formulations_strict_safety.tsv (146,379 rows) holds strict-safety formulation scores, including an exhaustive k=3 enumeration. [src: cf_formulation_design]
- data/species_engraftability.tsv (134 rows) holds per-species prevalence, activity and engraftability. [src: cf_formulation_design]
- data/pa_virulence_systems.tsv (6,760 rows) holds *P. aeruginosa* virulence gene presence, T3SS (type III secretion system) type, biofilm type and environment. [src: cf_formulation_design]

## Caveats and Open Work

- The inhibition model overfits its 142-isolate cohort. [src: cf_formulation_design] The report expects the overlap–inhibition relationship to generalize but warns that absolute R² may differ for under-represented taxa. [src: cf_formulation_design]
- Engraftability is a prevalence proxy. [src: cf_formulation_design]
- Additive scoring is provisional until the full 10-pair matrix is measured. [src: cf_formulation_design]
- Endpoint OD (optical density) data do not capture co-culture metabolic interactions. [src: cf_formulation_design]
- Assays are planktonic, though PA14 in CF lungs grows mainly in biofilms. [src: cf_formulation_design] The report proposes a CFBE (CF bronchial epithelial cell) biofilm challenge, measuring PA14 CFU and biofilm biomass over 48 hours. [src: cf_formulation_design]
- The 22 carbon sources omit mucins, lipids, iron, polyamines and the predicted sugar alcohols. [src: cf_formulation_design] The proposed extended panel tests the 5 core species on N-acetylglucosamine, putrescine/spermidine, iron limitation and pH 6.5. [src: cf_formulation_design]
- In the PROTECT collection, 45% of 651 *P. aeruginosa* genomes are unannotated for T3SS (type III secretion system) effectors because of a gene-name annotation gap. [src: cf_formulation_design]
- Codon usage bias cannot reliably distinguish growth rates between the species, so laboratory growth data remain definitive. [src: cf_formulation_design]

## Slots Into

- [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]]: overlap predicts inhibition (r = 0.384) but explains 27% of variance, and the strongest inhibitors combine both mechanisms. [src: cf_formulation_design]
- [[concepts/community-level-niche-coverage-and-resource-depletion-for-competitive-exclusion]]: no commensal outgrows PA14 on any substrate, so exclusion needs community-level depletion. [src: cf_formulation_design]
- [[concepts/multi-criterion-design-of-protective-microbiome-formulations]]: the five-organism formulation and the exhaustive triple optimum. [src: cf_formulation_design]
- [[concepts/selective-prebiotics-for-commensal-consortia]]: no selective prebiotic among the 22 tested substrates, and sugar alcohols as genomic candidates. [src: cf_formulation_design]
- [[concepts/pairwise-interaction-among-commensals-in-competition-assays]]: near-additive *N. mucosa* pairs from underpowered data. [src: cf_formulation_design]
- [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals]]: lung adaptation of the anchor species, and engraftability inferred only from prevalence. [src: cf_formulation_design]
- [[concepts/species-level-conservation-of-metabolic-pathways-across-pangenomes]]: >95% conservation of commensal capabilities. [src: cf_formulation_design]
- [[concepts/pathogen-metabolic-adaptation-in-the-lung-and-stability-of-competition-targets]]: sugar pathway loss with invariant amino acid catabolism. [src: cf_formulation_design]
- [[concepts/pseudomonas-aeruginosa-strain-diversity-and-representativeness-of-reference-strains]]: PA14 represents <5% of CF *P. aeruginosa*. [src: cf_formulation_design]
- [[concepts/generalizability-limits-of-planktonic-single-strain-inhibition-assays]]: the assays are planktonic and use a single strain. [src: cf_formulation_design]
