---
type: "Summary"
description: "Summary of the project Genotype x Condition to Phenotype Prediction from ENIGMA Growth Curves."
doc_type: "short"
full_text: "sources/genotype_to_phenotype_enigma__REPORT.md"
---
# Genotype x Condition to Phenotype Prediction from ENIGMA Growth Curves

This report asks whether bacterial growth phenotypes, from binary growth to continuous kinetics, can be predicted interpretably from genome content and growth condition, to support experimental design at the ENIGMA Oak Ridge contaminated subsurface site. The main answer is mixed. Binary growth is predictable for some condition classes and not others, and continuous kinetics are not predictable under cross-genus holdout. The evidence is direct modeling on one project's data (46,389 training pairs from two phenotype datasets), and several validations are stated as unfinished. [src: genotype_to_phenotype_enigma]

## Key Findings

### Binary growth is predictable only for some condition classes
Binary growth from KO (KEGG ortholog) presence/absence is predictable on amino acids (AUC 0.775, tryptophan 0.933) and nucleosides (0.780). It is moderately predictable on carbon sources (0.695) and not predictable on metals, antibiotics or nitrogen. The full-corpus model reaches AUC 0.620 overall under genus-blocked holdout across 106 genera. A genus-blocked audit of its per-pair predictions gives 65.1% overall accuracy, with 7,844 false positives and 7,101 false negatives. One class-level number needs care: metals show AUC 0.605 but are trivially predicted because of a 98% growth rate. [src: genotype_to_phenotype_enigma] See [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content]].

### Continuous kinetics are not predictable from gene content
Growth rate (µmax), lag and yield show negative R² under genus-blocked holdout. This holds for the full KO model and for a bulk-feature regression. An earlier model with 7 strains gave the same null result. Weak univariate correlations, such as n_tRNA vs µmax at r=+0.30, are attributed to phylogenetic confounding. The report calls this a biological limit, not a data problem, because gene presence encodes capability, not kinetic rate. This is an interpretation. The report notes that binary KO presence does not capture enzyme kinetics, expression or ribosome efficiency. [src: genotype_to_phenotype_enigma] See [[concepts/predictability-of-continuous-growth-kinetics-from-gene-content]].

### Model features are coherent but only partly validated
SHAP (Shapley additive explanations) features are mechanistically coherent. A ribose transporter predicts ribose growth, and protocatechuate cycloisomerase predicts aromatic catabolism. Concordance with Fitness Browser is weak (1.19× enrichment), and the report explains this by saying cross-genus gene presence and within-strain essentiality are different questions. SHAP credit spreading across correlated features may also dilute it. At the hypothesis-outcome stage the report said full Fitness Browser concordance validation with correlation-group expansion remained undone. Later in the report that condition-matched validation with correlation-group expansion is complete, and pathway-level (KEGG-module) expansion remains for future work. Training-set size matters. With 7 strains the model learned that big genomes grow on amino acids, and with 46K pairs it learned condition-specific catabolic genes. [src: genotype_to_phenotype_enigma] See [[concepts/training-set-size-and-the-shift-from-genome-scale-to-gene-specific-predictive-features]] and [[concepts/concordance-between-cross-genus-predictive-genes-and-within-strain-gene-fitness]].

### Small exometabolomic data needs a simpler method
For Web of Microbes (6 strains, 105 metabolites), multivariate GBDT (gradient boosted decision trees) fails (AUC=0.500 at n=6). Univariate per-metabolite correlation recovers 940 mechanistic gene-metabolite associations (454 production, 486 consumption) across all 62 variable metabolites. [src: genotype_to_phenotype_enigma] This is one small dataset, so its scope is limited, but the associations are mechanistic and the comparison favors the simpler method. See [[concepts/gene-metabolite-association-discovery-in-small-exometabolomic-datasets]].

### Ecology and experiment selection
The Oak Ridge co-occurrence pattern recurs across 464K global samples as a pH-driven niche partition. Cluster B environments average pH 5.4, 1.35 units more acidic than Cluster A's 6.8. This is correlational and genus-level. The report also hypothesizes that the clusters differ in pH-dependent growth. Confident prediction errors concentrate in particular genus × condition-class cells, such as Sphingomonas on other carbon sources. The report reads these errors as a possible missing feature, a regulatory mismatch or a genuine biological oddity, without settling on one cause. Separately, the report proposes 50 experiments for the next ENIGMA growth screens. It states that these experiments correspond to prediction failures in the current corpus. [src: genotype_to_phenotype_enigma] See [[concepts/active-learning-for-selecting-growth-experiments-from-model-errors]] and [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities]].

### Data foundation
Growth curves align with Fitness Browser through 486 anchor pairs (7 strains × 72 conditions). Of 27,632 wells, 15,227 (55.1%) show no detectable growth. Hierarchical clustering of gene content gives 8 metabolic guilds across 123 strains. Short strain names caused false matches in a single integration failure. Short-name collisions injected 1,751 spurious clinical genomes into environmental profiles, and MT20 is one example, matching an unrelated Streptococcus pneumoniae. These same short-name matches, made through ncbi_strain_identifiers, produced 12 genus-level mismatches among 32 linkages. A fix using CORAL brick 522 GTDB-Tk taxonomy cut verified linkages from 32 to 20 and removed all false matches. [src: genotype_to_phenotype_enigma]

## Predicting binary growth from KO content by condition class

Binary growth can be predicted from KEGG ortholog (KO) presence/absence on some condition classes and not on others. Amino acids and nucleosides are predictable, carbon sources moderately so, and metals, antibiotics and nitrogen are not. The evidence comes from a full-corpus model trained on 46,389 pairs and tested with genus-blocked holdout across 106 genera. The class-level numbers aggregate predictions across all genus holdouts. [src: genotype_to_phenotype_enigma] See [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content]] for the cross-project view.

### Question and validation design

The report asks whether growth phenotype, from binary growth to continuous kinetics, can be predicted interpretably from genome content and growth condition at the ENIGMA Oak Ridge contaminated subsurface site. Validation holds out each of 106 genera with at least 50 pairs and trains on all other genera. The report calls this the most stringent test of cross-genus generalization. It reports AUC (area under curve), accuracy and balanced F1 per held-out genus. Predictions are then aggregated across holdouts and stratified by condition class. A separate analysis reports AUC for 343 conditions that have at least 30 predictions and both growth classes. [src: genotype_to_phenotype_enigma]

### Preliminary models on matched conditions

The preliminary models give these values, each on its own terms.

| Model | AUC | Accuracy | Coverage | Note |
|---|---|---|---|---|
| ENIGMA-only GBDT (gradient boosted decision tree) | 0.633 | not reported | 100% | Generic KO features, n=7 [src: genotype_to_phenotype_enigma] |
| GapMind baseline | 0.646 | 78.8% | 24.3% | Pathway completeness for amino acids/carbon [src: genotype_to_phenotype_enigma] |
| CSP (carbon source phenotypes) transfer, matched | 0.800 | 76.8% | 23% | CSP-trained KOs on matched conditions [src: genotype_to_phenotype_enigma] |
| CSP internal 5-fold | 0.858 | not reported | not reported | Presented as an achievable ceiling with sufficient data [src: genotype_to_phenotype_enigma] |

On 118 testable pairs, GapMind reached 96.5% recall and 79% precision. It almost never misses a grower, but it sometimes predicts growth when the pathway is present and unused. About 76% of ENIGMA conditions have neither GapMind coverage nor CSP training data. These include metals, antibiotics, nitrogen and stress conditions. On them, prediction falls to AUC ~0.63, no better than generic KO features. [src: genotype_to_phenotype_enigma]

### Full-corpus model by condition class

The full model trained on 46,389 pairs (13,632 ENIGMA and 32,757 CSP) from 727 genomes and 4,293 shared KOs. With genus-blocked holdout across 106 genera, it reached an overall AUC of 0.620. [src: genotype_to_phenotype_enigma] The class results are below.

| Condition class | AUC | Pairs | Report's reading |
|---|---|---|---|
| Amino acids | 0.775 | 7,765 | Genuinely predictable from KO content [src: genotype_to_phenotype_enigma] |
| Nucleosides | 0.780 | 829 | Well-predicted [src: genotype_to_phenotype_enigma] |
| Carbon sources | 0.695 | 8,965 | Moderately predictable [src: genotype_to_phenotype_enigma] |
| Other | 0.654 | 24,590 | Mixed [src: genotype_to_phenotype_enigma] |
| Antibiotics | 0.619 | 238 | Marginal [src: genotype_to_phenotype_enigma] |
| Metals | 0.605 | 232 | Trivially "predicted" because of a 98% growth rate [src: genotype_to_phenotype_enigma] |
| Nitrogen | 0.435 | 152 | Worse than random [src: genotype_to_phenotype_enigma] |

The report states the verdict the same way in several places. Amino acids and nucleosides are predictable (AUC ~0.78), carbon sources moderately (0.70), and metals, antibiotics and nitrogen are not. The metal AUC is not real skill, because nearly all metal pairs show growth. The antibiotic, metal and nitrogen classes each have only a few hundred pairs. [src: genotype_to_phenotype_enigma]

### Interaction features and individual conditions

Adding KEGG-pathway-based KO-by-condition interaction features raised mean AUC from 0.620 to 0.653 (+0.032). It improved prediction for 80 of 106 held-out genera. The gain was strongest for Microbacterium (+0.088) and Sphingomonas (+0.074). [src: genotype_to_phenotype_enigma]

Of 343 testable conditions, 95 have AUC > 0.75 and are described as genuinely predictable from KO content. The best-predicted substrates are tryptophan (AUC 0.933), phenylalanine (0.932), valine (0.927), mannose (0.904) and galactose (0.895). The worst are turanose (0.059) and adonitol (0.010), described as complex sugars with rare catabolic pathways. [src: genotype_to_phenotype_enigma]

### Hypothesis outcomes

The report judges H2 (paradigm complementarity) supported. GapMind is mechanistic with 78.8% accuracy and 24% coverage. GBDT is data-driven with AUC 0.78 on amino acids and broader coverage but lower confidence. It judges H4 (CSP transfer) supported for matched conditions: AUC 0.800 versus 0.633 for ENIGMA-only on matched conditions, and full-corpus AUC 0.78 for amino acids. The report summarizes the result as binary amino-acid and nucleoside growth being predictable from KO content (AUC 0.78) across 727 genomes, while growth rate is not. [src: genotype_to_phenotype_enigma]

## Why continuous growth parameters are not predictable

The report finds that continuous growth parameters (µmax, lag, yield) cannot be predicted from KO (KEGG ortholog) content or bulk genomic features when whole genera are held out. The evidence is a negative result in an early n=7 analysis and in later genus-blocked models on the ENIGMA data. The report reads it as a biological limit, not a data shortage. [src: genotype_to_phenotype_enigma] Compare [[concepts/predictability-of-continuous-growth-kinetics-from-gene-content]] and [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content]].

### Negative R² in two models
In an early variance-partitioning analysis with n=7, the continuous targets mumax, lag and max_A had negative R² and were not predictable cross-strain. Growth rate (mumax), lag time and yield (max_A) also had negative R² under genus-blocked holdout. This held in the full KO model (NB07, 46K pairs). The report also states it held in a dedicated bulk-feature regression, and lists its features as genome size, rRNA/tRNA copies, GC%, coding density, KO count and operons. That list conflicts with another statement in the report, which says GC% was planned but not computed for the growth model because it was available for only 32/727 genomes. [src: genotype_to_phenotype_enigma] The report does not make clear which statement describes the regression, so the exact feature set is uncertain.

### Weak correlations that do not predict
Weak univariate correlations exist: n_unique_KOs vs mumax gave r=+0.42, and n_tRNA vs mumax gave r=+0.30. The report attributes them to phylogenetic confounding. Large-genome genera such as Pseudomonas grow fast, and small-genome genera such as Pedobacter grow slowly. Under cross-genus holdout, these correlations provide zero predictive power. [src: genotype_to_phenotype_enigma]

### Why the report thinks it fails
The report calls this a fundamental biological limitation, not a data problem. KO presence/absence says whether an organism can use a substrate, not how fast it uses it. It supports the "not a data problem" argument by pointing to 46K training pairs and 123 ENIGMA strains with continuous targets. [src: genotype_to_phenotype_enigma] This is the report's interpretation, not a separate measurement.

The report says growth rate depends on enzyme kinetics (Kcat, Km), expression levels and ribosome efficiency. Binary KO presence/absence captures none of these. It links ribosome efficiency to codon usage bias (CUB). [src: genotype_to_phenotype_enigma]

### Features that were not available
Several planned features were not computed for the growth model [src: genotype_to_phenotype_enigma]:

- GC% was available for only 32/727 genomes. [src: genotype_to_phenotype_enigma]
- CUB needs nucleotide sequences that JupyterHub cannot access. [src: genotype_to_phenotype_enigma]
- Morgan molecular fingerprints need RDKit. [src: genotype_to_phenotype_enigma]

The report says these features would be needed for continuous growth-rate prediction. The report itself states the conclusion as a limit of KO presence. [src: genotype_to_phenotype_enigma]

### Proposed next step
The report names CUB as the natural next feature. It correlates with maximum growth rate through ribosomal protein optimization, but it needs nucleotide sequences that are not currently accessible. It cites Xu et al. (2025, Phydon) as showing this. [src: genotype_to_phenotype_enigma] See [[entities/codon-usage-bias]].

The proposed analysis computes CUB as a gRodon S-value or ENC from CDS nucleotide sequences. It would test whether ribosomal efficiency explains the µmax variation that KO presence cannot. It needs GenBank files on the CGCMS server, which JupyterHub cannot currently reach. Continuous prediction would otherwise need expression data. [src: genotype_to_phenotype_enigma]

The report counts this as support for its hypothesis H1 (feature resolution × phenotype resolution), which it rates strongly supported. Condition-specific KOs best predict binary amino-acid growth, while growth rate needs bulk features such as CUB that are not yet available. [src: genotype_to_phenotype_enigma]

## Mechanistic SHAP features, Fitness Browser concordance and the n=7 to 46K transition

The report found that SHAP (Shapley additive explanations) features in its growth model are mechanistically coherent, for example a ribose transporter predicting ribose growth. They agree only weakly with [[entities/fitness-browser]] (FB) fitness data. With 7 strains the model learned genome scale and condition class. With 46K pairs it learned condition-specific catabolic genes. The evidence comes from one modeling project. The report's FB validation with correlation-group expansion is complete. Its proposed KEGG-module expansion of the top SHAP KOs remains undone. [src: genotype_to_phenotype_enigma]

### Small-corpus model (n=7 strains)

The small model learned genome scale and condition class, not condition-specific genes. Nested LightGBM GBDT (gradient boosted decision tree) models, run with leave-one-strain-out cross-validation on 486 pairs, reached AUC (area under curve) 0.633 for binary growth with the full feature set. SHAP with correlation grouping (|r| > 0.8 connected components) found a 63-feature genome-scale axis holding 25.3% of total SHAP. That axis covers genome size, gene count, operons, rRNA/tRNA, and co-inherited KOs (KEGG orthologs) and COGs (clusters of orthologous groups). Condition class held 45.9%. Specific KO blocks for membrane adaptation, tRNA modification, aromatic catabolism and flagellar motility contributed about 2% each and were biologically coherent. [src: genotype_to_phenotype_enigma]

The report states several limits on this analysis:
- The 7 strains were 4 Pseudomonas_E and 1 each of Cupriavidus, Acidovorax and Pedobacter. [src: genotype_to_phenotype_enigma]
- It did not test cross-genus generalization, per-condition prediction quality, or condition-specific features. [src: genotype_to_phenotype_enigma]
- The report says the model effectively learned "big genomes grow on amino acids", which is biologically real but not the condition-specific prediction needed for practical use. [src: genotype_to_phenotype_enigma]

### Full-corpus model (n=46K pairs)

With 46K pairs, condition-specific catabolic genes emerged in the SHAP analysis. This contrasts with the n=7 model, which found genome-scale features. [src: genotype_to_phenotype_enigma] The genes named were:
- K03762 (proP, proline/betaine transporter) [src: genotype_to_phenotype_enigma]
- K10440 (rbsC, ribose transporter) [src: genotype_to_phenotype_enigma]
- K01857 (pcaB, protocatechuate cycloisomerase for aromatic catabolism) [src: genotype_to_phenotype_enigma]
- K13633 (ftrA, AraC-family carbon catabolism regulator) [src: genotype_to_phenotype_enigma]
- K01214 (treX, isoamylase for complex carbohydrates) [src: genotype_to_phenotype_enigma]

The report calls these mechanistically the right genes for predicting substrate utilization. It reads the shift as quantifying the corpus size needed to move from genome-scale to gene-specific prediction. It also concludes that this takes hundreds of genomes per condition, not a handful. [src: genotype_to_phenotype_enigma] This is the report's interpretation of a comparison between two models. See [[concepts/training-set-size-and-the-shift-from-genome-scale-to-gene-specific-predictive-features]].

### Fitness Browser concordance

Concordance with FB fitness data is only weakly above random. The 7 FB anchor strains served as a biological validation set, not as training data. The method took top SHAP features and expanded them to correlation-grouped blocks at |r|>0.8. It mapped the blocks to FB loci through fb_pangenome_link.tsv. It then tested for significant fitness effects (|t|>4) in matched experiments, against a genome-wide random baseline. The expansion gave 57 KOs mapping to 335 FB loci. Concordance was 18.7% against a 16.3% random baseline, reported as 1.19x enrichment. The report calls this a weak positive: the features are barely more fitness-significant than random genes under matched conditions. Per-strain enrichment ranged from 1.72x in Cup4G11 to 0.83x in pseudo1_N1B4, which showed no enrichment. [src: genotype_to_phenotype_enigma]

The report offers these readings of the weak concordance:
- Growth prediction (AUC 0.78 for amino acids) works through combinations of prevalence-variable KOs that act as genus-level proxies, not through individually causal genes. [src: genotype_to_phenotype_enigma]
- It still argues that K10440 predicting ribose growth is a genuine gene-function relationship. [src: genotype_to_phenotype_enigma]
- Weak concordance does not make the features non-mechanistic. Gene presence across genera and gene essentiality within one strain are different biological questions. [src: genotype_to_phenotype_enigma]
- A gene can matter across genera but show no fitness defect in one strain, because of redundant pathways or because the lab condition differs from the growth assay. [src: genotype_to_phenotype_enigma]
- SHAP spreads credit over correlated features, so the causal gene may be a correlated neighbor of the highlighted one. This would dilute concordance. [src: genotype_to_phenotype_enigma]

See [[concepts/concordance-between-cross-genus-predictive-genes-and-within-strain-gene-fitness]].

### Interpretation method and status

SHAP TreeExplainer decomposes each prediction into contributions from individual KOs and condition features. Global importance is mean |SHAP| across predictions. Features correlated at |r|>0.8 are grouped into connected-component blocks. The report sums SHAP within groups to avoid credit-splitting. It reads individual values inside a group as "this group matters", not "this specific KO matters". Naive SHAP on 4,305 KOs splits credit across correlated blocks. Grouping reveals the 63-feature axis that dominates with small training sets. [src: genotype_to_phenotype_enigma]

The report rates H3 (biological meaningfulness) as only partially addressable. The features are coherent. The correlation-group-expanded FB concordance validation is complete, and the 1.19x figure uses correlation-expanded blocks. An earlier statement in the report's hypothesis outcomes, that this validation remained undone, is stale. The report proposes expanding top-SHAP KOs to all KOs in their KEGG module. That could separate "wrong feature, right pathway" from "wrong pathway". [src: genotype_to_phenotype_enigma]

## Web of Microbes exometabolomics and per-metabolite KO associations

In Web of Microbes (WoM) exometabolomics, the report finds that the method must match the sample size. Multivariate gradient boosted decision tree (GBDT) prediction fails with 6 strains. Univariate per-metabolite correlation between gene presence and metabolite change recovers 940 gene-metabolite associations. The evidence comes from one small dataset of 6 strains, so it supports the method comparison, not general claims about WoM. [src: genotype_to_phenotype_enigma]

### GBDT fails at n=6; per-metabolite correlation succeeds

The WoM analysis covers 6 strains and 105 metabolites. Multivariate GBDT fails on it, with AUC (area under curve) = 0.500 at n=6. Point-biserial correlation between KO (KEGG ortholog) presence and metabolite production works under the same conditions. It identifies 940 strong associations (|r| > 0.7) across all 62 variable metabolites. [src: genotype_to_phenotype_enigma]

The feature set is small. It uses 156 KOs that have significant rich-media fitness effects in Pseudomonas Fitness Browser (FB) anchor organisms and also vary across the 6 WoM strains. The report's notebook NB08 records this analysis. [src: genotype_to_phenotype_enigma]

### Production and consumption associations

The 940 associations split into 454 production associations and 486 consumption associations. In a production association, KO presence accompanies metabolite production. In a consumption association, KO presence accompanies metabolite consumption or degradation. [src: genotype_to_phenotype_enigma]

The report gives these examples:
- K01048 (PAPS synthase) with taurine production. [src: genotype_to_phenotype_enigma]
- K05710 (thymidine phosphorylase) with thymine production. [src: genotype_to_phenotype_enigma]
- K02613 (lactate permease) with lactate consumption. [src: genotype_to_phenotype_enigma]
- K07334 (xanthine oxidase) with hypoxanthine consumption. [src: genotype_to_phenotype_enigma]

### What the result means for method and for hypothesis H5

The report concludes that the method must match sample size and biological resolution. For cross-genus growth prediction (n=46K pairs), multivariate GBDT identifies condition-specific features. For within-genus metabolite prediction (n=6 strains), univariate correlation recovers signal that multivariate models miss. [src: genotype_to_phenotype_enigma]

The report revised hypothesis H5, which concerned exometabolomic prediction. Growth-predictive cross-genus KOs and metabolite-production-associated within-genus KOs are different feature sets (Spearman rho=0.043). The report says they answer different questions: "can it grow?" versus "what does it produce?". It concludes that gene content explains both growth and metabolite production when the analysis method suits the sample size and biological resolution. [src: genotype_to_phenotype_enigma]

See also [[concepts/gene-metabolite-association-discovery-in-small-exometabolomic-datasets]] and [[entities/web-of-microbes]].

## Global pH-driven niche partition and biogeography of ENIGMA genera

The report finds that a co-occurrence pattern seen in Oak Ridge groundwater communities recurs worldwide as a pH-driven niche partition across 464K samples. The evidence is correlational and genus-level, and the report states this limit itself. [src: genotype_to_phenotype_enigma] For related ideas, see [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities]].

### Two anti-correlated genus clusters at Oak Ridge

Spearman correlation across 587 Oak Ridge 100-Well-Survey communities identifies two anti-correlated genus clusters with 47 significant pairs (|rho| > 0.2, p < 0.01). Cluster A holds Brevundimonas, Caulobacter, Sphingomonas, Variovorax and Sphingobium, and its strongest pair has rho = +0.56. Cluster B holds Rhodanobacter, Ralstonia, Dyella, Serratia and Comamonas, with rho = +0.40. The clusters correlate negatively with each other, for example Brevundimonas–Rhodanobacter at rho = -0.34. [src: genotype_to_phenotype_enigma]

### Global environmental profile of the clusters

Worldwide, the Rhodanobacter-Ralstonia-Dyella cluster occupies environments 1.35 pH units more acidic and 6.9°C warmer than the Brevundimonas-Caulobacter-Sphingomonas cluster. Across 464K global 16S samples, Cluster B environments average pH 5.4, which is 1.35 units more acidic than Cluster A's 6.8. They are also 6.9 degrees C warmer. [src: genotype_to_phenotype_enigma] The detailed comparison is below.

| Measure | Cluster A | Cluster B |
|---|---|---|
| Mean pH | 6.78 [src: genotype_to_phenotype_enigma] | 5.43 [src: genotype_to_phenotype_enigma] |
| Mean temperature | 15.7 C [src: genotype_to_phenotype_enigma] | 22.6 C [src: genotype_to_phenotype_enigma] |
| Exclusive samples (global) | 179,023 [src: genotype_to_phenotype_enigma] | 3,720 (48x rarer) [src: genotype_to_phenotype_enigma] |
| Dominant environments | aquatic 33%, plant 23%, soil 22% [src: genotype_to_phenotype_enigma] | aquatic 39%, soil 23%, plant 18% [src: genotype_to_phenotype_enigma] |

The report reads this as a pattern that mirrors the Oak Ridge gradient, where nitric acid leachate lowers pH in plume wells. It calls the pattern global rather than site-specific. It describes Cluster B organisms as acid-tolerant generalists enriched in contamination sites, peatlands and acidic soils. It says Cluster A organisms prefer neutral, cooler conditions typical of uncontaminated groundwater. It frames this as a fundamental microbial niche axis, not site-specific adaptation. It also frames it as global environmental validation of the local pattern. [src: genotype_to_phenotype_enigma]

Earlier work showed that Rhodanobacter dominates acidic Oak Ridge wells and that community composition predicts geochemistry. According to the report, neither study connected this to a global pattern across 464K samples. [src: genotype_to_phenotype_enigma] See also [[entities/rhodanobacter]].

### Biogeography of the ENIGMA genera

All 14 ENIGMA genera are globally ubiquitous. They were detected in 4,086-288,686 of 464,000 samples in the Microbial Atlas 16S database. Caulobacter is the most widespread (289K samples), followed by Rhodanobacter (228K) and Pseudomonas (206K). The report calls these ecologically significant genera, not rare specialists. [src: genotype_to_phenotype_enigma]

### ENIGMA isolates against genus-wide profiles

Across all GTDB genomes, Pseudomonas is 37.8% clinical (driven by P. aeruginosa), 12.9% soil/plant and 9.4% aquatic. All ENIGMA Pseudomonas belong to Pseudomonas_E, the fluorescens/protegens clade, which is environmental and not clinical. Rhodanobacter is described as purely aquatic/contaminated, with 55% aquatic, 10% contaminated and 0% clinical. The report concludes that ENIGMA subsurface field isolates occupy niches underrepresented in the NCBI genome collection. It cautions that transfer learning from clinical phenotype databases may be biased. [src: genotype_to_phenotype_enigma] See [[concepts/representativeness-of-reference-genome-collections-for-environmental-field-isolates]] and [[entities/pseudomonas]].

### Implications for growth prediction

The report hypothesizes that Cluster B strains should show different pH-dependent growth profiles than Cluster A strains. It also hypothesizes that the genomic features distinguishing the clusters should predict pH tolerance. It argues that pH tolerance is a first-order phenotype that any genotype-to-phenotype model must capture. This niche partition is one of the foundations the report lists for its first phase. [src: genotype_to_phenotype_enigma]

### Limits and proposed next steps

- The Microbial Atlas analysis is at genus level (16S resolution). [src: genotype_to_phenotype_enigma]
- Species-level biogeography is available for only 20 pangenome-linked strains with verified GTDB matches. [src: genotype_to_phenotype_enigma]
- Spearman co-occurrence suggests shared or exclusive niches but does not prove direct interaction. [src: genotype_to_phenotype_enigma]
- The report proposes compositionally aware SparCC analysis on the full 100WS ASV matrix to strengthen the findings. [src: genotype_to_phenotype_enigma]
- There is no geochemistry linkage yet. Uranium, nitrate and metal concentrations per well are in CORAL bricks 10/80, but sample-to-location name resolution is incomplete. [src: genotype_to_phenotype_enigma]
- The report proposes linking strain-isolation-well coordinates in coral_strain_locations.tsv to per-well geochemistry. This would test whether acid-tolerant Cluster B strains come from higher-contamination wells locally, not just globally. [src: genotype_to_phenotype_enigma]

## Prediction failures and active-learning proposal for Oak Ridge experiments

The report audited its full-corpus genus-blocked growth predictions, found confident errors clustered in particular genus × condition-class cells, and used them to rank 50 candidate experiments for Oak Ridge. The audit is a direct comparison with ground truth. The experiment proposal is a ranking framework, not a validated gain: the report says the formal test against random selection is still to be done. [src: genotype_to_phenotype_enigma] See also [[concepts/active-learning-for-selecting-growth-experiments-from-model-errors]].

### Where the model fails

The audit of 42,771 per-pair predictions from the full-corpus genus-blocked holdout gave an overall accuracy of 65.1%. It found 7,844 false positives (model predicts growth, actual is no-growth) and 7,101 false negatives (model predicts no-growth, actual is growth). Notebook NB09 produced this audit. [src: genotype_to_phenotype_enigma]

Filtering to predictions with |p − 0.5| > 0.25 isolates 1,276 high-confidence errors. These are cases where the model commits to a wrong answer, not borderline calls. They concentrate in specific cells: Methylobacterium on amino acids, Sphingomonas on other carbon sources and Microbacterium on nucleosides. The report's summary words the Sphingomonas cell as "complex carbons". [src: genotype_to_phenotype_enigma]

The report reads these errors as possible missing features (a gene family absent from the KO ontology or not shared across the genus holdout), regulatory mismatches (gene present but not expressed), or genuine biological oddities. It does not establish a single cause. KO means KEGG ortholog. [src: genotype_to_phenotype_enigma]

### Ranking conditions and genera

The active-learning ranking pairs high-confidence errors with uncertainty-rich regions. It scores the 343 testable conditions by error rate × model uncertainty × field relevance weight. Field relevance doubles the weight for conditions that match Oak Ridge geochemistry. These are nitrogen sources including nitrate, organic acids associated with necromass decomposition, low-pH-compatible substrates and aromatic compounds. [src: genotype_to_phenotype_enigma]

The top 10 conditions are fumaric acid, melibionic acid, fumarate, itaconic acid, 2-hydroxypropanoic acid (lactic acid), hydroxy-glutaric acid γ-lactone, difumarate, L-glutamic acid, nitrate and pyruvic acid. In all, the ranking prioritizes organic acids (fumaric, melibionic, itaconic), nitrate and low-pH-relevant substrates, where the model is least confident and field relevance is highest. [src: genotype_to_phenotype_enigma]

The report links this focus to the full-corpus model's weak performance on organic-acid-related and nitrogen-cycle classes. AUC is 0.654 for "other" carbon metabolism and 0.435 for nitrogen. These values come from the full-corpus modeling results (Finding 10 section of the report), where other classes, such as metals and antibiotics, also score low. The report ties the classes to Oak Ridge contamination chemistry, namely nitric-acid-driven pH drop and organic acid accumulation in plume sediments. The weighting turns generic model uncertainty into priorities for bioremediation. [src: genotype_to_phenotype_enigma]

For genera, Prescottella (16% growth rate across tested conditions) and Microbacterium (23%) are the most informative test subjects. Their predictions are among the least reliable, so new data on them should improve cross-genus generalization most. Combining the genus and condition rankings gives a 50-experiment proposal for ENIGMA's next growth screens. The deliverable pairs conditions such as fumaric acid, melibionic acid and nitrate with Prescottella and Microbacterium. [src: genotype_to_phenotype_enigma]

### Hypothesis H6 and what is still untested

The report rates H6 (active learning) as partially supported. The NB10 set targets high-error, high-uncertainty, field-relevant conditions and the two genera with the least reliable predictions. As retrospective validation, it states that the proposed experiments correspond to 7,844 prediction failures in the current corpus. It proposes that resolving some of them might improve overall accuracy from the current 65.1%. [src: genotype_to_phenotype_enigma] The size of any gain is untested; this is a projection, not a measured gain.

The formal test is still to be done. It would add experiments in active-learning-ranked versus random order, using held-out current data, and measure accuracy gain per labeled pair. The report calls the ranking framework in place and actionable. Wet-lab execution is an ENIGMA experimental decision, not an analytical one. [src: genotype_to_phenotype_enigma]

## ENIGMA growth curves, anchor set and training corpus

The report builds a calibrated genotype-to-phenotype model across 11 notebooks, 50 figures and 46,389 (genome × condition) training pairs from five datasets. [src: genotype_to_phenotype_enigma] This section covers the ENIGMA growth curves, the 486-pair anchor set that links them to Fitness Browser (FB) data, and the training corpus.

### Scale of the datasets

The five datasets are ENIGMA growth curves, ENIGMA Genome Depot, Fitness Browser, Web of Microbes and Carbon Source Phenotypes. [src: genotype_to_phenotype_enigma] The data scale summary lists each source:

- ENIGMA growth curves: 303 plates, 27,632 curves, 7.57M timepoints; 123 strains x 195 molecules. [src: genotype_to_phenotype_enigma]
- ENIGMA Genome Depot: 3,110 genomes, 6.8M proteins; 3.7M KO and 6.4M COG annotations. [src: genotype_to_phenotype_enigma]
- Fitness Browser: 7 anchor strains, 27M fitness scores; 486 anchor (strain x condition) pairs. [src: genotype_to_phenotype_enigma]
- Web of Microbes: 6 strains, 630 metabolite observations; 105 compounds per strain. [src: genotype_to_phenotype_enigma]
- Carbon Source Phenotypes: 795 genomes x 379 conditions; ~53K binary growth labels. [src: genotype_to_phenotype_enigma]
- Microbial Atlas (16S): 464K samples, 260M OTU counts; 14 ENIGMA genera in 4K-289K samples each. [src: genotype_to_phenotype_enigma]
- CORAL (local): 596 locations, 587 ASV communities; 123 strains mapped to 24 wells. [src: genotype_to_phenotype_enigma]

### The anchor set

The ENIGMA corpus (27,632 curves, 123 strains, 195 molecules) aligns with FB RB-TnSeq data through 486 (strain x condition) anchor pairs. These cover 7 strains x 72 conditions. The report claims this is the first integration of ENIGMA growth curves with FB gene fitness at condition-matched scale, and says earlier work used the datasets separately. It states that it established these 486 anchor pairs, where growth curves, gene fitness and genome annotations coexist. [src: genotype_to_phenotype_enigma]

Media names (RCH2_defined_noCarbon, LB, R2A, M9) match exactly between ENIGMA and FB. 42 molecules align by normalized compound name. Of the 486 anchor pairs, 275 (56.6%) show measurable growth. The report says this gives balanced positive and negative labels for binary prediction. The full ENIGMA coverage matrix spans 13,632 (strain x condition) pairs across 123 strains x 194 conditions. [src: genotype_to_phenotype_enigma]

Five conditions (cytidine, glycine, inosine, thymidine, uridine) occur in all four datasets: ENIGMA, FB, the carbon source phenotype corpus and Web of Microbes. Thirty conditions occur in three datasets, including acetate, citrate, ethanol, glycerol, pyruvate and succinate. 107 conditions occur in two datasets, spanning carbon sources, amino acids, metals and antibiotics. [src: genotype_to_phenotype_enigma]

### Growth-curve behaviour

Of 27,632 wells across 303 plates, 15,227 (55.1%) show no detectable growth. The report reads this as a biological signal of substrate incompatibility or stress lethality, not a measurement failure. It also treats the no-growth fraction as a prediction target, namely conditions where the genome predicts that growth should not occur. [src: genotype_to_phenotype_enigma]

The fit-ok subset has 9,861 curves (35.7%). Modified Gompertz fitting on these gives median R^2 = 0.98. [src: genotype_to_phenotype_enigma] The parameter distributions (median, IQR, range) are:

- mumax (h^-1): 0.028, 0.017-0.048, 0.001-0.50. [src: genotype_to_phenotype_enigma]
- Lag (h): 11.4, 5.2-18.5, 0-48. [src: genotype_to_phenotype_enigma]
- Asymptotic A (OD): 0.315, 0.14-0.66, 0.05-2.77. [src: genotype_to_phenotype_enigma]
- R^2: 0.980, 0.96-0.99, 0.80-1.00. [src: genotype_to_phenotype_enigma]
- AUC (OD*h): 15.8, 5.5-31.5, 0.3-98. [src: genotype_to_phenotype_enigma]

The median mumax of 0.028 h^-1 corresponds to a doubling time of ~24.5 h. The median lag is 11.4 h and the median A is 0.315. [src: genotype_to_phenotype_enigma]

Diauxy is common. 40% of fit-ok curves show >=2 growth phases in their smoothed derivative. The report suggests that sequential substrate utilization is widespread among Oak Ridge isolates. [src: genotype_to_phenotype_enigma]

Strains differ in how often they grow. The Pseudomonas anchor strains show 43-61% growth across conditions and are described as metabolic generalists. Pedobacter (23.5%) and Acidovorax (22.4%) grow much less often, which the report calls consistent with more specialized metabolic repertoires. [src: genotype_to_phenotype_enigma]

### Training corpus

The ENIGMA training source is 123 strains x 194 conditions = 13,632 pairs from `enigma_coral` growth bricks. Growth phenotypes come from modified Gompertz fits. Binary growth is any OD increase above 0.05. Fit-ok curves also keep mumax, lag and max_A. [src: genotype_to_phenotype_enigma]

Carbon Source Phenotypes adds 795 genomes x 379 conditions = 53,301 pairs with literature-curated binary growth labels. They come from `globalusers_carbon_source_phenotypes` (Dileep et al., preprint). That corpus also has pre-computed KofamScan KO and BacFormer embeddings. It is available for pretraining. The preprint is in preparation. The combined corpus has 46,389 pairs across 727 genomes and 363 conditions, with 4,293 shared KEGG orthologs (KOs) as features. [src: genotype_to_phenotype_enigma]

### Limits

- Condition alignment is string-based and yields 42 molecular matches. The report suggests ChEBI-ID-based canonicalization would likely expand this to 60-80. [src: genotype_to_phenotype_enigma] It proposes that this would enlarge the anchor frame for FB concordance checks. [src: genotype_to_phenotype_enigma]
- Only 35.7% of curves pass Gompertz fitting. [src: genotype_to_phenotype_enigma]
- The report holds the 55% no-growth fraction to be biological. About 9% of curves fail fitting for technical reasons: monotone violations, short duration and edge-well effects. [src: genotype_to_phenotype_enigma]
- The report states that the Act I–III backbone is complete. It says the remaining work is extensions that need outside data, or formal validations of frameworks already delivered. [src: genotype_to_phenotype_enigma]

## Metabolic guilds, feature engineering and model design

Hierarchical clustering of gene content splits the ENIGMA strain collection into eight metabolic guilds across 123 strains. [src: genotype_to_phenotype_enigma] The guild results are direct clustering results. The feature and model sections below describe design choices that the report justifies in its own words.

### Metabolic guilds

Clustering KO (KEGG ortholog) presence/absence with Jaccard distance on 7,167 unique KOs across 123 strains gives 8 metabolic guilds that span 20 taxonomic orders. Guilds align with taxonomy but are not identical to it, because functional gene content defines them, not phylogeny. Genome sizes range from 2.6 to 11.4 Mb and correlate strongly with KO diversity, which runs from 1,256 to 3,014 unique KOs per strain (median 2,121). COG class profiles differ by guild. The largest differences are in category L (replication/repair/recombination) and category M (cell wall/membrane biogenesis). [src: genotype_to_phenotype_enigma]

Two guilds matter for modeling. The Pseudomonas_E guild has 27 strains and averages 2,658 KOs. It holds 5 of the 7 Fitness Browser anchor strains, so it is the best-sampled guild for modeling. The Flavobacteriales guild has 6 strains and averages 1,372 KOs. It has the fewest functional genes and is the hardest out-of-distribution prediction target. [src: genotype_to_phenotype_enigma]

### Feature engineering

The initial modeling table has 486 anchor pairs (7 strains x 72 conditions). Its features sit in four levels: L0 Phylogeny (28), L1 Bulk scalars (8), L2 Specific features (4,305 prevalence-filtered KOs plus 23 COG classes), and L3 Condition class plus concentration (7). A prevalence filter selects the KOs. It removes 456 core KOs (p > 0.95), which have no discriminative power. It also removes 2,406 rare KOs (p < 0.05), which are too sparse. The 4,305 KOs that remain are named KEGG orthologs, kept for SHAP (Shapley additive explanations) interpretability. There is no PCA, so every retained KO feature remains a named KO. [src: genotype_to_phenotype_enigma]

Separately, the growth model draws genomic features per genome from ENIGMA Genome Depot (`enigma_genome_depot_enigma`). It has 4,293 KO presence/absence features, derived from genome depot protein-to-KO annotations. In that description, prevalence is computed across the combined 727-genome growth corpus. The filter removes 456 core KOs present in more than 95% of genomes and 2,406 rare KOs present in fewer than 5%. Each retained feature is a named KO. For example, K10440 is the ribose transporter rbsC. [src: genotype_to_phenotype_enigma]

Two further feature groups describe the condition:
- Condition class is a one-hot encoding of condition type (amino acid, carbon source, metal, antibiotic, nitrogen, nucleoside, other) plus log10(concentration in mM). This gives 7 features. [src: genotype_to_phenotype_enigma]
- KEGG pathway interaction features count the genome's KOs that belong to the KEGG pathway relevant to the tested condition. Keyword matching to KEGG pathway descriptions maps conditions to pathways. [src: genotype_to_phenotype_enigma] There are 3 such features: n_relevant_KOs, frac_relevant and has_any_relevant. [src: genotype_to_phenotype_enigma]

The report gives its reasons for choosing KOs. Each KO ID (identifier) represents a specific enzymatic reaction or transport function with a defined metabolic role. The report argues that KOs carry condition-specific mechanistic information that genome-scale scalars (genome size, GC%) lack. It also argues that, unlike PCA or embeddings, each KO is a named function that can be interpreted through KEGG maps and checked against independent fitness data. [src: genotype_to_phenotype_enigma]

### Model design

All models use LightGBM (v4.6) gradient-boosted decision trees. Regularization is tuned for the 46K-pair corpus. [src: genotype_to_phenotype_enigma] The settings are:
- num_leaves=31 and min_data_in_leaf=20, to prevent overfitting to small genera. [src: genotype_to_phenotype_enigma]
- feature_fraction=0.3, which subsamples 30% of 4,300 features per tree as built-in feature selection. [src: genotype_to_phenotype_enigma]
- bagging_fraction=0.8 and bagging_freq=5, for row subsampling and variance reduction. [src: genotype_to_phenotype_enigma]
- reg_alpha=0.5 and reg_lambda=2.0, for L1 and L2 regularization on leaf weights. [src: genotype_to_phenotype_enigma]
- n_estimators=300 and learning_rate=0.05, a moderate ensemble with slow learning. [src: genotype_to_phenotype_enigma]

The report prefers trees to linear models for two reasons. Growth phenotype depends on nonlinear gene interactions (epistasis, threshold effects, condition-dependent gene importance). Linear models also cannot capture interactions between gene presence and condition type, so they underestimate the contribution of specific KOs. GBDT (gradient boosted decision trees) handle the 4,293-dimensional binary feature space through tree splits, with no dimensionality reduction. [src: genotype_to_phenotype_enigma] See [[entities/lightgbm-gradient-boosted-decision-trees]] for the method.

## Strain-name collision pitfall in pangenome linkage

Matching ENIGMA strains to the KBase Data Lakehouse pangenome by short strain names produced many false links. The report documented the problem and a fix that removed all false matches at the cost of fewer linkages. [src: genotype_to_phenotype_enigma]

### The collision problem

Matching ENIGMA strains to the pangenome through `ncbi_strain_identifiers` caused 12 of 32 genus-level mismatches. Short names collided with unrelated organisms. For example, MT20 (ENIGMA: *Rhodanobacter glycinis*) matched the unrelated *Streptococcus pneumoniae*. Such collisions injected 1,751 spurious clinical genomes into environmental profiles. [src: genotype_to_phenotype_enigma]

### The fix and its cost

The fix used CORAL brick 522 (GTDB-Tk assignments) for authoritative taxonomy and cross-checked genus consistency. It reduced verified linkages from 32 to 20 and eliminated all false matches. [src: genotype_to_phenotype_enigma] The reduction is the price of removing false links.

### Scope

The report documents the pitfall in `docs/pitfalls.md`. It says the pitfall affects any project that links ENIGMA strains to the pangenome by name. The report presents it as a pitfall found and documented for the KBase Data Lakehouse community. It describes strain-name collisions as a systematic integration hazard for projects that link field isolates to reference databases by short strain identifiers. [src: genotype_to_phenotype_enigma] For related cross-project treatment, see [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]].

## Data files, notebooks and scripts

The report provides source collections, generated data tables and analysis notebooks.

Inputs come from the enigma_coral collection, which holds growth curves, strain metadata, isolation locations, ASV (amplicon sequence variant) community data and GTDB-Tk taxonomy. The enigma_genome_depot_enigma collection holds genome annotations for all 123 ENIGMA strains. Further collections supply RB-TnSeq fitness data for 7 anchor strains, exometabolomics for 6 strains, and the binary growth phenotype pretraining corpus. [src: genotype_to_phenotype_enigma]

Key generated tables:
- data/growth_parameters_all.parquet (27,632 rows) holds Gompertz-fitted growth parameters per well. [src: genotype_to_phenotype_enigma]
- data/anchor_set.tsv (486 rows) holds the dense anchor strain x condition pairs. [src: genotype_to_phenotype_enigma]
- data/modeling/anchor_modeling_table.parquet (486 x 173) holds features and targets. [src: genotype_to_phenotype_enigma]
- data/modeling/cv_folds.tsv (7 rows) holds the leave-one-strain-out cross-validation fold assignments. [src: genotype_to_phenotype_enigma]
- data/full_corpus_binary_results.tsv (106 rows) holds per-genus AUC and accuracy from the genus-blocked holdout. [src: genotype_to_phenotype_enigma]
- data/per_condition_accuracy.tsv (343 rows) holds per-condition results for 343 testable conditions. [src: genotype_to_phenotype_enigma]

Notebook roles: NB01 fits the Gompertz curves. NB05 covers the 4-level feature hierarchy, modeling table assembly and CV fold structure. NB06 runs the nested GBDT (gradient boosted decision tree) variance partition. NB07_full_corpus_prediction covers full-corpus GBDT on 46K pairs. [src: genotype_to_phenotype_enigma]

## Caveats and Open Work

- Only 35.7% of growth curves pass Gompertz fitting QC, which limits the kinetic data. [src: genotype_to_phenotype_enigma]
- GC%, codon usage bias and Morgan fingerprints were planned but not computed. [src: genotype_to_phenotype_enigma]
- Transfer learning from clinical phenotype databases may be biased for subsurface field isolates. [src: genotype_to_phenotype_enigma]
- Biogeography is genus-level at 16S resolution, and co-occurrence does not prove interaction. [src: genotype_to_phenotype_enigma]
- Geochemistry linkage is not done, because sample-to-location name resolution is incomplete. [src: genotype_to_phenotype_enigma]
- The active-learning benefit is not shown. The report says that resolving even a fraction of the failures targeted by the proposed experiments would move accuracy from 65.1% toward a per-class ceiling of ~78%. [src: genotype_to_phenotype_enigma] Formal retrospective subsampling against random selection is still the next validation step. [src: genotype_to_phenotype_enigma]
- Fitness Browser concordance with correlation-group expansion is already done; the current 1.19× enrichment uses correlation-expanded blocks. [src: genotype_to_phenotype_enigma] The report leaves pathway-level expansion open: adding all KOs in the same KEGG module as a top-SHAP KO may recover more mechanistic signal. [src: genotype_to_phenotype_enigma]

## Slots Into

- [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content]]: class-level AUCs, with predictable amino acids and nucleosides and unpredictable metals, antibiotics and nitrogen. [src: genotype_to_phenotype_enigma]
- [[concepts/predictability-of-continuous-growth-kinetics-from-gene-content]]: negative R² for µmax, lag and yield under genus-blocked holdout. [src: genotype_to_phenotype_enigma]
- [[concepts/training-set-size-and-the-shift-from-genome-scale-to-gene-specific-predictive-features]]: the shift from n=7 to 46K pairs. [src: genotype_to_phenotype_enigma]
- [[concepts/concordance-between-cross-genus-predictive-genes-and-within-strain-gene-fitness]]: 1.19× enrichment concordance. [src: genotype_to_phenotype_enigma]
- [[concepts/gene-metabolite-association-discovery-in-small-exometabolomic-datasets]]: 940 associations from univariate correlation. [src: genotype_to_phenotype_enigma]
- [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities]]: the global pH 5.4 vs 6.8 partition. [src: genotype_to_phenotype_enigma]
- [[concepts/active-learning-for-selecting-growth-experiments-from-model-errors]]: confident-error cells and the 50-experiment proposal, whose formal test is pending. [src: genotype_to_phenotype_enigma]
- [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching]]: short-name collisions such as MT20. [src: genotype_to_phenotype_enigma]
