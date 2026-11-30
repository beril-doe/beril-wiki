---
type: "Summary"
description: "Summary of the project Fitness Effects vs Conservation -- Quantitative Analysis."
doc_type: "short"
full_text: "sources/fitness_effects_conservation__REPORT.md"
---
# Fitness Effects vs Conservation -- Quantitative Analysis

This report asks whether genes that matter more for bacterial fitness are more likely to be conserved in the pangenome. It combines [[entities/fitness-browser]] RB-TnSeq (random barcode transposon sequencing) mutant fitness data for ~194K genes with pangenome conservation. The answer is a positive but modest correlation: essential genes are 82% core and always-neutral genes are 66% core, a 16-percentage-point gradient across ~194,000 genes from 43 diverse bacteria. The report calls the gradient statistically robust but says fitness importance only weakly predicts conservation. [src: fitness_effects_conservation]

## Key Findings

### Fitness class and conservation

Genes with stronger fitness effects are more often core, from 82% for essential genes to 66% for always-neutral genes. [src: fitness_effects_conservation] Each item below gives the gene count and percent core for one fitness class.

- Essential (no viable mutants): 27,693 genes, 82% core. [src: fitness_effects_conservation]
- Often sick (>10% experiments): 15,989 genes, 78% core. [src: fitness_effects_conservation]
- Mixed (sick + beneficial): 20,739 genes, 70% core. [src: fitness_effects_conservation]
- Sometimes sick: 25,201 genes, 72% core. [src: fitness_effects_conservation]
- Always neutral: 94,889 genes, 66% core. [src: fitness_effects_conservation]
- Sometimes beneficial: 9,705 genes, 70% core. [src: fitness_effects_conservation]

Binning by strongest fitness effect gives the same gradient: essential genes are 82.2% core, genes with min_fit < -3 are 77.7%, and genes with min_fit -1 to 0 are 66.4%. The report reads this as empirical support for selection as a major driver of core gene maintenance. It cites Luo et al. (2015), who showed stronger purifying selection on core than accessory genes, as consistent with this result. [src: fitness_effects_conservation]

### Breadth of importance

Genes important in more conditions are more likely to be core (Spearman rho=0.086, p=8.1e-230). Percent core by breadth: essential 82%, 20+ experiments 79%, 6-20 experiments 73%, 1-5 experiments 71%, and 0 experiments 66%. [src: fitness_effects_conservation]

### Positive effects and condition-specific effects

Core genes are more likely than auxiliary genes to show positive fitness effects when deleted. This runs against the expectation that accessory genes are costly to carry. The figures are 24.4% ever beneficial for core against 19.9% for auxiliary (OR=0.77 for auxiliary vs core). The report suggests this may reflect core genes taking part in trade-offs, helping in some conditions and costing in others. Core genes have heavier tails than auxiliary genes in both the negative (important) and positive (burdensome) directions. [src: fitness_effects_conservation]

Genes with strong condition-specific effects (tagged in `specificphenotype`) are 77.3% core, against 70.3% for genes without specific phenotypes (OR=1.78, p=1.8e-97). The report suggests core genes have more measurable condition-specific effects, perhaps because they sit in well-characterized pathways. [src: fitness_effects_conservation]

Of the genes, 4,450 (2.7%) fit the "ephemeral niche gene" pattern: neutral overall but critical in one condition. The pattern is more common in core genes (3.0%) than in auxiliary (1.7%) or singleton (1.6%) genes. The report proposes that core genes may simply have more detectable conditional effects because they participate in more pathways. [src: fitness_effects_conservation]

### Novel singleton genes

Novel singleton genes have near-zero mean fitness. This suggests they are largely invisible to lab-based fitness assays, neither beneficial nor detrimental under the tested conditions. They are not systematically detrimental, and their mean fitness is similar to that of auxiliary genes. [src: fitness_effects_conservation]

### Interpretation

The report proposes that core genes are the most functionally active genes, with the largest fitness effects in both directions because they are embedded in critical pathways. It proposes that accessory genes are functionally quieter under lab conditions. [src: fitness_effects_conservation] These are interpretations, not direct measurements.

## Data and Methods

The analysis uses RB-TnSeq mutant fitness data for ~194K genes from Price et al. (2018). Price et al. generated the Fitness Browser data, the largest resource of genome-wide mutant fitness data for bacteria. This report adds a pangenome conservation dimension to those measurements. Conservation comes from the KBase pangenome link table, which maps genes to clusters. Essentiality classifications come from a separate essential-genes table. Condition-specific annotations come from the Fitness Browser `specificphenotype` table. McInerney et al. (2017) is cited for the view that gene frequencies reflect a balance of selection, drift, and HGT (horizontal gene transfer). [src: fitness_effects_conservation]

## Caveats and Open Work

- The 16pp gradient is statistically robust, but conservation is only weakly predicted by fitness importance. [src: fitness_effects_conservation]
- Lab conditions are biased toward rich media and standard stresses, and many ecological niches are unrepresented. [src: fitness_effects_conservation]
- Fitness measurements come from single-gene knockouts and do not capture epistatic interactions. [src: fitness_effects_conservation]
- The Fitness Browser covers 43 bacteria, primarily Proteobacteria, which limits generalizability. [src: fitness_effects_conservation]
- Singleton or novel genes may lack fitness data because of poor transposon coverage rather than true neutrality. [src: fitness_effects_conservation]

## Slots Into

- [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation]]: the 16-percentage-point gradient from essential (82% core) to always-neutral (66% core) genes. [src: fitness_effects_conservation]
- [[concepts/condition-dependent-fitness-trade-offs-of-core-versus-accessory-genes]]: core genes are more often ever beneficial when deleted (24.4% vs 19.9%), which the report links to trade-offs. [src: fitness_effects_conservation]
- [[concepts/fitness-measurement-of-novel-singleton-genes-and-assay-limits]]: singleton genes have near-zero mean fitness, and poor transposon coverage may explain missing data. [src: fitness_effects_conservation]
- [[concepts/essential-genes-and-core-genome-conservation]]: essential genes are 82% core. [src: fitness_effects_conservation]
