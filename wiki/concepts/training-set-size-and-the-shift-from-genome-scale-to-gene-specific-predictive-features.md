---
type: "Concept"
description: "How the number of genomes and genome-condition pairs determines whether interpretable models learn genome-size proxies or condition-specific genes, including correlated-feature grouping in SHAP attribution; it stops at external validation of the features."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Training-set size and the shift from genome-scale to gene-specific predictive features

Training-set size decides what an interpretable growth model learns. In the ENIGMA growth analysis, a model trained on 7 strains learned genome-scale proxies, and a model trained on the full 46K-pair corpus learned condition-specific catabolic genes. The evidence comes from the ENIGMA report's comparison of two models, n=7 and n=46K. [src: genotype_to_phenotype_enigma]

## Literature Context

The two candidate papers address genome-based phenotype prediction in bacteria, and neither tests how training-set size changes which features a model uses. One study compared growth dynamics of clinical and environmental bacterial isolates with their phylogenetic relationships. It found little correlation between genetic distance and phenotypic distance, which it describes as underscoring the challenge of inferring phenotypes from genomics [PMID 32747578](https://pubmed.ncbi.nlm.nih.gov/32747578/). The abstract reports that growth dynamics alone could predict antibiotic responses. That finding concerns identity and traits, not interpretable gene-level attribution.

The second study curated optimal growth temperature (OGT) and genomic data for 2,869 bacterial species. It found that models built on genome composition were less accurate for species whose OGT shifted rapidly from their ancestors, including psychrophiles. Adding gene presence/absence information tied to those rapid shifts improved psychrophile prediction [PMID 41930963](https://pubmed.ncbi.nlm.nih.gov/41930963/). The authors frame this as integrating long-term adaptation, seen in genome composition, with short-term adaptation, seen in specific genes. They suggest the framework may apply to other microbial physiological phenotypes [PMID 41930963](https://pubmed.ncbi.nlm.nih.gov/41930963/).

The genotype_to_phenotype_enigma report is consistent with this picture in a loose, qualitative way. Its small model, trained on 7 strains and 486 genome-condition pairs and reaching AUC 0.633, was dominated by condition class (45.9%) and a 63-feature genome-scale axis (25.3%). Its larger model, trained on 46K pairs, shifted toward condition-specific catabolic genes such as rbsC and pcaB. This parallels the finding that genome-wide properties carry broad signal while specific gene presence adds trait-specific signal [PMID 41930963](https://pubmed.ncbi.nlm.nih.gov/41930963/). The report's weak concordance with Fitness Browser (1.19× enrichment) also fits the caution that genetic relatedness maps imperfectly onto phenotype [PMID 32747578](https://pubmed.ncbi.nlm.nih.gov/32747578/).

The candidates do not cover the report's central claims. These are the dependence of attribution on training-set size, the estimate that the shift needs hundreds of genomes per condition, and the grouping of correlated KOs at |r|>0.8 for SHAP. They are novel relative to these candidates. The two models also differ in more than size: the small one is counted in strains (7) and pairs (486), and the large one is counted only in pairs (46K). The comparison therefore does not isolate the number of genomes from the number of genome-condition pairs. It rests on one report with two models, so the size-dependence claim remains an unreplicated hypothesis. The OGT study is a different task, species-level regression on 2,869 species, so it cannot confirm or contradict the report's thresholds.

## The n=7 model: genome size and condition class

The initial ENIGMA analysis used leave-one-strain-out cross-validation on 7 strains: 4 Pseudomonas_E and 1 each of Cupriavidus, Acidovorax and Pedobacter. Nested LightGBM GBDT (gradient boosted decision tree) models on 486 pairs reached AUC (area under curve) 0.633 for binary growth with the full feature set. SHAP (Shapley additive explanations) importance was dominated by condition class (45.9%) and a 63-feature genome-scale axis (25.3%). The report summarises this as the model learning "big genomes grow on amino acids". It calls this biologically real but not the condition-specific prediction needed for practical use. [src: genotype_to_phenotype_enigma]

The report notes what this analysis did not do. It did not test cross-genus generalization, analyze per-condition prediction quality, or use condition-specific features. Specific KO (KEGG ortholog) blocks for membrane adaptation, tRNA modification, aromatic catabolism and flagellar motility contributed about 2% each. [src: genotype_to_phenotype_enigma]

## The n=46K model: condition-specific genes

With the full corpus of 46K pairs, SHAP importance shifted to condition-specific catabolic genes. The report calls them the key predictors of substrate utilization. [src: genotype_to_phenotype_enigma] The top features included:

- K03762 (proP), a proline/betaine transporter.
- K10440 (rbsC), a ribose transporter.
- K01857 (pcaB), protocatechuate cycloisomerase for aromatic catabolism.
- K13633 (ftrA), an AraC-family carbon catabolism regulator.
- K01214 (treX), an isoamylase for complex carbohydrates. [src: genotype_to_phenotype_enigma]

The report describes these features as mechanistically coherent. For example, the ribose transporter predicts ribose growth, not just "carbon source growth". It also reports only weak concordance with the Fitness Browser (1.19× enrichment). It explains this by saying that gene presence across genera and gene essentiality within one strain are different questions. [src: genotype_to_phenotype_enigma]

The report reads the n=7 to n=46K comparison as quantifying the corpus size needed for the shift. It states that the transition requires 46K training pairs. It also states that it requires hundreds of genomes per condition, not a handful. [src: genotype_to_phenotype_enigma]

## Correlated-feature grouping in SHAP

Naive SHAP on 4,305 KOs splits credit across correlated gene blocks. The report groups features correlated at |r|>0.8 into connected-component blocks. The largest block has 63 features: genome size, gene count, operons, rRNA/tRNA and co-inherited KOs. The report calls it the "genome scale axis". This axis dominates when training sets are small. [src: genotype_to_phenotype_enigma]

SHAP summed within groups gives group-level importance that avoids credit-splitting. Individual SHAP values inside a group should be read as "this group matters", not "this specific KO matters". [src: genotype_to_phenotype_enigma]

## Genome size as a confounder elsewhere

- BacDive host-associated bacteria had unexpectedly higher metal scores. The report attributes this likely to large-genome Pseudomonadota pathogens such as Pseudomonas, Klebsiella and Acinetobacter, which have more KEGG-annotated gene clusters. [src: bacdive_metal_validation]
- Explicit genome-size correction attenuates the prokaryotic metal-gene association by 46.7% but does not eliminate it. [src: comprehensive_metal_ecology]
- In MicrobeAtlas, the metal-type effect on niche breadth stayed significant (p = 3.6×10⁻⁴) after controlling for genome size. The report concludes it is not a genome-size artefact. [src: microbeatlas_metal_ecology]
- In plant microbiomes, about 33% of dual-nature species shift to neutral under genome-size normalization, so the headline 78.7% dual-nature rate masks a genome-size gradient. [src: plant_microbiome_ecotypes] After phylum and log₁₀(genome_size) control, 48/50 enriched OGs (ortholog groups) kept a positive plant coefficient at BH-FDR (Benjamini-Hochberg false discovery rate) q<0.05. [src: plant_microbiome_ecotypes]

A phage-host model trained on 1,582 gene cluster presence/absence features reached AUC = 0.883 and accuracy 84.3%, with SHAP importance scores. [src: snipe_defense_system]

See also [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]] and [[summaries/genotype_to_phenotype_enigma__REPORT]].

## Open Directions

- Subsample the 46K-pair corpus to several sizes, such as 7 strains, hundreds of pairs and thousands of pairs. Track the share of SHAP carried by the 63-feature genome-scale axis at each size. This would locate the shift between the two points the report compared.
- Test cross-genus generalization by training on one genus (such as Pseudomonas) and predicting another (such as Pedobacter). This closes a gap the initial analysis states it did not address.
- Report per-condition prediction quality at n=46K. This would show whether condition-specific genes improve the conditions where the n=7 model failed.
- Rerun the n=46K analysis with group-summed SHAP. This would show which condition-specific KOs remain important once credit-splitting is removed.
