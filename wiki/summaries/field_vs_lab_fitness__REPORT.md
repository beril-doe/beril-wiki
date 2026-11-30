---
type: "Summary"
description: "Summary of the project Field vs Lab Gene Importance in *Desulfovibrio vulgaris* Hildenborough."
doc_type: "short"
full_text: "sources/field_vs_lab_fitness__REPORT.md"
---
# Field vs Lab Gene Importance in *Desulfovibrio vulgaris* Hildenborough

This page summarises the project on field versus lab gene importance in *Desulfovibrio vulgaris* Hildenborough (DvH). Field-stress-important genes are more conserved than baseline (83.6% core, OR=1.58, FDR q=0.026). Genes important under field-stress and field-core conditions are significantly enriched in the core genome, and lab-nutrient genes are also enriched, so conservation does not cleanly separate field from lab conditions. Field and lab fitness barely predict core status on their own, so the evidence is modest and comes from one organism, DvH. The report concludes that the magnitude of a fitness effect predicts conservation better than the condition that produces it. [src: field_vs_lab_fitness] See [[entities/desulfovibrio-vulgaris-hildenborough]] and [[concepts/field-relevant-versus-laboratory-fitness-as-a-predictor-of-gene-conservation]].

## Key Findings

### Experiment classification
The report classified 757 DvH experiments into 6 condition categories. The broad split is 337 field experiments (44.5%) and 420 lab experiments (55.5%). The report classed cobalt, nickel, zinc, copper, manganese, selenium, molybdate, tungstate and aluminum as field heavy metals, because DvH encounters them at Oak Ridge FRC sites. [src: field_vs_lab_fitness]

| Class | Experiments | Share | Content |
|---|---|---|---|
| Lab-nutrient | 237 | 31.3% | Amino acids, organic acids, carbon sources [src: field_vs_lab_fitness] |
| Field-core | 204 | 26.9% | DvH primary metabolism (sulfate, lactate, formate, pyruvate, H2) [src: field_vs_lab_fitness] |
| Lab-other | 140 | 18.5% | Lab reagents (DMSO, PEG, osmotic stress, iron chelators) [src: field_vs_lab_fitness] |
| Field-stress | 78 | 10.3% | FRC contaminants (uranium, mercury, nitrate, nitrite, oxygen, NO) [src: field_vs_lab_fitness] |
| Heavy-metals | 55 | 7.3% | Metal stress (cobalt, nickel, zinc, copper, manganese, selenium) [src: field_vs_lab_fitness] |
| Lab-antibiotic | 43 | 5.7% | Antibiotics and respiratory inhibitors [src: field_vs_lab_fitness] |

### Conservation of important genes
Genes important under field-stress and field-core conditions are more often core than baseline. Among 2,725 non-essential genes with both fitness data and pangenome links, 76.3% are core overall. Important genes are those with fitness < -2. The analysis excludes 678 essential genes (80.1% core) because no transposon mutants were recovered, so they lack fitness data. [src: field_vs_lab_fitness] See [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

Field-stress (q=0.026), field-core (q=0.026, 82.4%, OR=1.46) and lab-nutrient (q=0.037, 81.4%) genes are significantly enriched in the core genome after Benjamini-Hochberg false discovery rate (BH-FDR) correction. Heavy-metals and lab-antibiotic genes trend below baseline but are not significant. [src: field_vs_lab_fitness]

| Class | Genes | % core | OR vs baseline | FDR q |
|---|---|---|---|---|
| Field-stress | 298 | 83.6% | 1.58 | 0.026 [src: field_vs_lab_fitness] |
| Field-core | 376 | 82.4% | 1.46 | 0.026 [src: field_vs_lab_fitness] |
| Lab-other | 292 | 81.5% | 1.37 | 0.073 [src: field_vs_lab_fitness] |
| Lab-nutrient | 452 | 81.4% | 1.36 | 0.037 [src: field_vs_lab_fitness] |
| Lab-antibiotic | 109 | 73.4% | 0.86 | 0.49 [src: field_vs_lab_fitness] |
| Heavy-metals | 198 | 71.2% | 0.77 | 0.14 [src: field_vs_lab_fitness] |

### Field-specific versus lab-specific genes
Both specialised groups are highly core (96.0% and 88.5%), but they do not differ significantly from each other. [src: field_vs_lab_fitness] The specificity analysis found these groups:

- Lab-specific (sick in lab only): 50 genes, 96.0% core. [src: field_vs_lab_fitness]
- Field-specific (sick in field only): 52 genes, 88.5% core. [src: field_vs_lab_fitness]
- Field-biased: 89 genes, 83.1% core. [src: field_vs_lab_fitness]
- Universal (sick in both): 352 genes, 79.8% core. [src: field_vs_lab_fitness]
- Neutral (no strong effects): 2,083 genes, 74.5% core. [src: field_vs_lab_fitness]

The report reads this as suggesting that any fitness importance, regardless of ecological context, predicts conservation. The field-specific versus lab-specific comparison is not significant (Fisher exact OR=0.32, p=0.27, n=50-52 per group). The universal versus neutral comparison is significant (OR=1.35, p=0.033), which the report calls the strongest signal. The report did not anticipate that condition type matters less than fitness magnitude. It suggests the core genome reflects general functional importance rather than niche-specific selection. [src: field_vs_lab_fitness]

### Prediction of core status
Fitness alone predicts core status poorly: field-only and lab-only models have CV-AUC of 0.517 and 0.531, and neither dimension alone is informative. The report used logistic regression with 10-fold cross-validated area under curve (AUC). [src: field_vs_lab_fitness]

| Model | CV-AUC | Std |
|---|---|---|
| Field fitness only | 0.517 | 0.052 [src: field_vs_lab_fitness] |
| Lab fitness only | 0.531 | 0.052 [src: field_vs_lab_fitness] |
| Field + Lab | 0.548 | 0.053 [src: field_vs_lab_fitness] |
| Full (+ gene length) | 0.645 | 0.068 [src: field_vs_lab_fitness] |

Gene length is a much stronger predictor than fitness from either field or lab conditions. Neither fitness dimension alone is informative (CV-AUC near 0.5). Cross-validation confirms the in-sample estimates are not inflated. Field and lab fitness effects are correlated (r ~ 0.7 from the scatter plot), so most genes impaired in one context are impaired in the other. [src: field_vs_lab_fitness]

### Robustness to the fitness threshold
The report describes the pattern as robust across fitness thresholds of -1 to -3. Field-stress genes are consistently the most conserved across those thresholds. [src: field_vs_lab_fitness] Percent core at thresholds -3.0, -2.0, -1.5 and -1.0, respectively:

- Field-stress: 89.4%, 83.6%, 84.0%, 82.1%. [src: field_vs_lab_fitness]
- Field-core: 84.4%, 82.4%, 81.9%, 79.0%. [src: field_vs_lab_fitness]
- Lab-nutrient: 83.5%, 81.4%, 81.0%, 79.5%. [src: field_vs_lab_fitness]
- Lab-other: 85.2%, 81.5%, 80.1%, 77.5%. [src: field_vs_lab_fitness]
- Lab-antibiotic: 82.2%, 73.4%, 77.3%, 76.2%. [src: field_vs_lab_fitness]
- Heavy-metals: 70.6%, 71.2%, 76.7%, 76.7%. [src: field_vs_lab_fitness]

Field-stress genes have the highest conservation at every threshold, and heavy-metals genes the lowest. The report attributes the lab-antibiotic dip at -2 to a small sample (n=109 at -2 vs n=45 at -3). [src: field_vs_lab_fitness]

### Resistance genes
Lab-antibiotic and heavy-metal-resistance genes are the least conserved classes (73.4% and 71.2%), below the 76.3% baseline. These trends are not significant after correction. The report suggests resistance functions are disproportionately accessory, consistent with recently acquired adaptive traits on mobile genetic elements. It hypothesises that specific metal resistance mechanisms (efflux pumps, metal-binding proteins) are accessory traits. Uranium and mercury responses would instead use core pathways such as DNA repair and sulfate reduction. The report describes sulfate reduction, lactate/formate/pyruvate utilization and uranium, mercury and nitrate stress responses as deeply conserved. [src: field_vs_lab_fitness] See [[concepts/accessory-conservation-of-metal-and-antibiotic-resistance-genes]].

### Fitness modules
Across 52 independent component analysis (ICA) fitness modules, the mean core fraction is 0.886 and the median is 1.000. Module conservation shows no significant correlation with field condition activity (Spearman rho=0.071, p=0.62), so hypothesis H2 is not supported. See [[entities/independent-component-analysis-fitness-modules]]. Using the mean core fraction (0.886) as the threshold, modules partition as follows: [src: field_vs_lab_fitness]

- Ecological (field-active + conserved): 21 modules, mean core fraction 0.980. [src: field_vs_lab_fitness]
- Conserved-quiet (low field activity + conserved): 17 modules, 0.983. [src: field_vs_lab_fitness]
- Field-variable (field-active + less conserved): 5 modules, 0.829. [src: field_vs_lab_fitness]
- Lab (low field + less conserved): 9 modules, 0.516. [src: field_vs_lab_fitness]

The lab modules are notably less conserved and contain accessory-genome genes. The report suggests accessory-genome modules exist and tend to respond to lab-type conditions. The 21 ecological modules contain 239 member genes. Of these, 52 are unannotated and are proposed as candidates for novel environmental adaptation functions. The report treats the ecological modules as distinct from the lab modules and as supporting a functional core relevant to environmental survival. [src: field_vs_lab_fitness]

### ENIGMA CORAL survey
The report surveyed the ENIGMA CORAL database (47 tables, `enigma_coral`) on the KBase Data Lakehouse for complementary data. DvH is completely absent from it. Its single TnSeq (transposon sequencing) library is for FW300-N2E2 (*Pseudomonas*). Its DubSeq libraries cover *E. coli*, *P. putida* and *B. thetaiotaomicron*. All 6,705 genomes and 15,015 genes are Oak Ridge environmental isolates, not DvH. The database does hold 4,346 field samples with uranium and metals geochemistry across 596 Oak Ridge locations, plus 213,044 amplicon sequence variants (ASVs) for community composition. The report considers these potentially useful for future analyses but not for gene-level fitness analysis. [src: field_vs_lab_fitness] See [[entities/enigma]].

## Context in the literature
The report places its result beside earlier work. Its authors state that it is the first analysis to stratify RB-TnSeq (random barcode transposon sequencing) fitness effects by ecological relevance and test whether field-relevant conditions predict conservation differently from lab conditions. [src: field_vs_lab_fitness]

- Trotter et al. (2023) generated the DvH barcoded transposon library used here. The report adds a pangenome conservation dimension to their fitness measurements. [src: field_vs_lab_fitness]
- Price et al. (2018) generated the Fitness Browser data underpinning the analysis. [src: field_vs_lab_fitness]
- Rosconi et al. (2022) showed strain-dependent gene essentiality influenced by accessory genome composition in *S. pneumoniae*. The report links this to its finding that fitness magnitude matters more than condition. [src: field_vs_lab_fitness]
- Lee et al. (2015) identified 352 general and 199 condition-specific essential genes in *P. aeruginosa* across six growth media. [src: field_vs_lab_fitness]
- Akusobi et al. (2025) found 259 core essential genes and 425 differentially required genes across 21 *M. abscessus* clinical isolates. [src: field_vs_lab_fitness]
- The report says this supports its finding that fitness effects vary by condition class, though conservation does not cleanly separate field from lab conditions. [src: field_vs_lab_fitness]
- Shi et al. (2021) showed that pre-existing genetic variation in DvH influences chromate tolerance, with chromate transporter DVU0426 crucial for Cr(VI) resistance. [src: field_vs_lab_fitness]
- Huang et al. (2022) found genomic islands and prophages to be major drivers of evolution and adaptation in *S. algae*. The report calls this consistent with metal and antibiotic resistance genes being enriched in the accessory genome. [src: field_vs_lab_fitness]

## Data and Methods
The analysis used two collections. `kescience_fitnessbrowser` supplied DvH RB-TnSeq fitness data for 757 experiments and 2,741 genes. `kbase_ke_pangenome` supplied pangenome gene clusters classed as core, auxiliary or singleton. The primary fitness cutoff is fitness < -2, with sensitivity analysis across -1 to -3. [src: field_vs_lab_fitness] See [[entities/fitness-browser]] and [[entities/kbase-ke-pangenome]].

## Caveats and Open Work

- Essential genes are excluded because they lack fitness data. [src: field_vs_lab_fitness] Including them would raise the overall baseline slightly but would not change condition-class comparisons, which use only non-essential genes. [src: field_vs_lab_fitness]
- The heavy-metals and lab-antibiotic trends are not significant. [src: field_vs_lab_fitness]
- The lab-antibiotic dip at -2 reflects a small sample. [src: field_vs_lab_fitness]
- The field-specific versus lab-specific difference is not significant, and the small gene sets (n=50-52) limit statistical power for this key comparison. [src: field_vs_lab_fitness]
- Module conservation does not track field activity. [src: field_vs_lab_fitness]
- Only one organism (DvH) was studied, which limits generalizability, particularly to organisms with larger accessory genomes. [src: field_vs_lab_fitness]
- The *Nitratidesulfovibrio vulgaris* pangenome has relatively few genomes. This gives a coarse core/auxiliary classification and a high baseline core fraction (76.3%) that compresses effect sizes. [src: field_vs_lab_fitness]
- Condition classification relies on manual mapping of `condition_1` labels, and edge cases such as zinc sulfate as metal versus sulfate source needed subjective judgment. [src: field_vs_lab_fitness]
- Gene length is confounded with fitness measurement quality (short genes get fewer insertions) and with core status (core genes tend to be longer). [src: field_vs_lab_fitness]
- Field and lab fitness effects are correlated (r ~ 0.7), so most genes impaired in one context are impaired in the other. [src: field_vs_lab_fitness]
- ENIGMA CORAL cannot supply DvH gene-level fitness data. Its field geochemistry and community data are flagged only for future analyses. [src: field_vs_lab_fitness]

The report proposes these next analyses:

- Apply the field versus lab classification to other ENIGMA organisms with Fitness Browser data, such as *Pseudomonas* FW300 strains, to test whether the pattern generalizes. [src: field_vs_lab_fitness]
- Replace binary core/auxiliary status with the fraction of genomes carrying a gene cluster, to increase statistical power. [src: field_vs_lab_fitness]
- Use the 213K ASVs and 4,346 field samples in ENIGMA CORAL to test whether *Desulfovibrio* abundance at Oak Ridge sites correlates with geochemistry conditions tested in the Fitness Browser. [src: field_vs_lab_fitness]
- Examine whether accessory antibiotic and heavy-metal resistance genes are on mobile elements, recently acquired, or shared with co-occurring Oak Ridge species. [src: field_vs_lab_fitness]
- Use continuous fitness scores, such as mean or minimum fitness per condition class, instead of binary important/not-important status in logistic regression. [src: field_vs_lab_fitness]

## Slots Into

- [[concepts/field-relevant-versus-laboratory-fitness-as-a-predictor-of-gene-conservation]]: field-stress and field-core genes are significantly enriched in the core genome, and lab-nutrient genes are also enriched. [src: field_vs_lab_fitness]
- [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation]]: fitness alone gives CV-AUC near 0.5, while gene length adds predictive power. [src: field_vs_lab_fitness]
- [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms]]: ecological and conserved-quiet modules have mean core fractions of 0.980 and 0.983, and lab modules 0.516. [src: field_vs_lab_fitness]
- [[concepts/accessory-conservation-of-metal-and-antibiotic-resistance-genes]]: lab-antibiotic and heavy-metal-resistance genes are the least conserved classes (73.4% and 71.2%), against a 76.3% baseline. [src: field_vs_lab_fitness]
