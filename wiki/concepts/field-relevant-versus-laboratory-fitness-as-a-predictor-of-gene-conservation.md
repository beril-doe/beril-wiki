---
type: "Concept"
description: "Whether genes important under ecologically relevant (field-like) conditions are more conserved in the pangenome than genes important under laboratory conditions; stops at single-organism evidence from DvH."
sources: ["summaries/conservation_fitness_synthesis__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Field-relevant versus laboratory fitness as a predictor of gene conservation

Genes important under field-like conditions are somewhat more conserved in the pangenome than the baseline, but the evidence does not show that field relevance predicts conservation better than laboratory importance does. The only direct test is in one organism, Desulfovibrio vulgaris Hildenborough (DvH), and it found that fitness magnitude mattered more than the ecological context of the condition. [src: field_vs_lab_fitness] Other reports supply context from many bacteria. See also [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation]] and [[entities/desulfovibrio-vulgaris-hildenborough]].

## Literature Context

The candidate papers do not test whether field-relevant fitness predicts pangenome conservation better than laboratory fitness. They do bear on how gene importance, condition and conservation relate, and they come mostly from single organisms or small strain sets, usually under laboratory growth.

Several studies link essentiality to conservation. In Synechococcus elongatus PCC 7942, 718 of 2,723 genes were essential under laboratory conditions. That essential set overlapped tightly with well-conserved genes [PMID 26508635](https://pubmed.ncbi.nlm.nih.gov/26508635/). In six Pectobacteriaceae strains grown in rich medium, Tn-seq (transposon sequencing) found a core essentialome of 225 genes conserved across all six strains. It also found 181 strain-specific essential genes. Differences from the Escherichia coli essentialome were often attributed to growth conditions, such as temperature, and to genetic redundancy [PMID 42726091](https://pubmed.ncbi.nlm.nih.gov/42726091/). In Salmonella Typhimurium D23580, 68 genes were required for intra-macrophage replication but had no in vitro fitness effect. None of them was unique to this strain, which the authors read as high conservation of gene function between ST313 and ST19 [PMID 31560731](https://pubmed.ncbi.nlm.nih.gov/31560731/). This is a host-relevant condition, and the genes were conserved, but the paper did not compare them with laboratory-important genes.

Other papers show that importance depends on context and is graded. In Mycobacterium tuberculosis, CRISPR interference showed that vulnerability is a continuous trait. Some essential genes are invulnerable, and vulnerability is incompletely conserved between a reference strain and a hypervirulent isolate [PMID 34297925](https://pubmed.ncbi.nlm.nih.gov/34297925/). In Streptococcus sanguinis SK36, 23 of 32 deletion mutants of previously essential genes survived with extremely slow growth. These genes are widely conserved, and suppressor mutations restored fitness, so even conserved essential functions can be bypassed [PMID 41170999](https://pubmed.ncbi.nlm.nih.gov/41170999/). In Corynebacterium glutamicum, an essentiality classification used expression, phylogenetic conservation and knockout data. Deleting 26 clusters of genes judged irrelevant for growth on defined medium did not impair growth [PMID 25139579](https://pubmed.ncbi.nlm.nih.gov/25139579/). In Piscirickettsia salmonis, conserved natural-transformation genes contributed to fitness in a gene- and genogroup-specific manner, and dprA showed no detectable phenotype [PMID 41636501](https://pubmed.ncbi.nlm.nih.gov/41636501/).

The corpus's Desulfovibrio vulgaris Hildenborough result is consistent with this literature in one respect. Genes important under field-stress and field-core conditions were enriched in the core genome, as were lab-nutrient genes, and the field-specific versus lab-specific comparison was not significant (n=50-52 per group). Together with the hub's conclusion that fitness magnitude predicts conservation better than condition, this fits the general link between essentiality and conservation [PMID 26508635](https://pubmed.ncbi.nlm.nih.gov/26508635/). It also fits the observation that condition and redundancy shape which genes appear important [PMID 42726091](https://pubmed.ncbi.nlm.nih.gov/42726091/). The graded-importance papers [PMID 34297925](https://pubmed.ncbi.nlm.nih.gov/34297925/) are compatible with the magnitude interpretation. They did not test it. The corpus appears to extend this work by stratifying RB-TnSeq (random barcode transposon sequencing) effects by ecological relevance. None of the candidates does this, so that framing is novel here, and it rests on one organism. None of the candidates contradicts the DvH findings, and none supports a general field-versus-lab claim. The hub's cross-organism replication directions remain untested by this evidence.

## Single-organism test in DvH

The report classified 757 DvH experiments into 6 condition categories. The broad split was 337 field experiments (44.5%) and 420 lab experiments (55.5%). Of 2,725 non-essential genes with both fitness data and pangenome links, 76.3% are core overall. [src: field_vs_lab_fitness]

Field-stress and field-core genes were significantly more conserved than baseline. Lab-nutrient genes were also significantly enriched. After Benjamini-Hochberg false discovery rate (BH-FDR) correction, field-stress (q=0.026), field-core (q=0.026) and lab-nutrient (q=0.037) genes were enriched in the core genome. Heavy-metals and lab-antibiotic genes trended below baseline but were not significant. [src: field_vs_lab_fitness]

In the table, OR is the odds ratio versus baseline. [src: field_vs_lab_fitness]

| Condition class | Genes | % core | OR | FDR q |
|---|---|---|---|---|
| Field-stress | 298 | 83.6% | 1.58 | 0.026 [src: field_vs_lab_fitness] |
| Field-core | 376 | 82.4% | 1.46 | 0.026 [src: field_vs_lab_fitness] |
| Lab-other | 292 | 81.5% | 1.37 | 0.073 [src: field_vs_lab_fitness] |
| Lab-nutrient | 452 | 81.4% | 1.36 | 0.037 [src: field_vs_lab_fitness] |
| Lab-antibiotic | 109 | 73.4% | 0.86 | 0.49 [src: field_vs_lab_fitness] |
| Heavy-metals | 198 | 71.2% | 0.77 | 0.14 [src: field_vs_lab_fitness] |

## Specificity analysis

The groups were Lab-specific (50 genes, 96.0% core) and Field-specific (52 genes, 88.5% core). The report states that both are well above the 74.5% baseline. Field-biased genes (89) were 83.1% core, Universal genes (352, sick in both) were 79.8% core, and Neutral genes (2,083) were 74.5% core. [src: field_vs_lab_fitness]

The field-specific versus lab-specific comparison was not significant (Fisher exact OR=0.32, p=0.27). The report read the high core fractions of both groups as suggesting that any fitness importance predicts conservation, whatever the ecological context. Universal genes were significantly more core than neutral genes (OR=1.35, p=0.033). [src: field_vs_lab_fitness]

The report concluded that the magnitude of the fitness effect matters more than which condition produces it. It also said conservation patterns do not cleanly separate field from lab conditions. It suggested that the core genome reflects general functional importance rather than niche-specific selection. The report claims this is the first analysis to stratify RB-TnSeq (random barcode transposon sequencing) fitness effects by ecological relevance. [src: field_vs_lab_fitness]

## Related evidence from other reports

Across about 194,000 genes from 43 diverse bacteria, fitness importance and conservation are positively correlated, with a 16-percentage-point gradient between essential and always-neutral genes. Genes important in more conditions are more likely core (Spearman rho=0.086, p=8.1e-230). [src: fitness_effects_conservation] The report calls this relationship modest. [src: conservation_fitness_synthesis] It also interprets accessory genes as functionally quieter under laboratory conditions. [src: fitness_effects_conservation] Another report found the same ordering in metals: general-stress genes were the most conserved tier, metal-shared genes intermediate, and metal-specific genes least conserved. [src: metal_cross_resistance]

A later atlas explains the low heavy-metal conservation in DvH. The DvH analysis isolated genes important only for metals, whereas the atlas captures every gene with any metal fitness defect, and those are dominated by core stress-response functions. This qualifies the 71.2% figure as a property of that gene selection. [src: metal_fitness_atlas] A pathway report adopted the DvH condition-type stratification. It argued that laboratory fitness is an incomplete proxy for natural selection, because every latent pathway matters under some conditions. [src: pathway_capability_dependency]

Reports also interpret conserved but costly genes as evidence of selection in nature. They count 28,017 genes that are costly in the lab and conserved. [src: conservation_fitness_synthesis] They read motility genes as an example, because flagellar machinery is costly in the lab but essential for chemotaxis in nature. [src: core_gene_tradeoffs] A dark-gene result showed that condition specificity and conservation are more complex than a simple stress=accessory, metabolism=core model. [src: functional_dark_matter]

## Caveats

- The DvH specific gene sets are small (n=50-52), which limits power for the key comparison. [src: field_vs_lab_fitness]
- Field and lab fitness effects are correlated (r ~ 0.7), so most genes sick in one context are sick in the other. [src: field_vs_lab_fitness]
- Condition classification used manual mapping of condition_1 labels, with subjective calls for edge cases such as zinc sulfate. [src: field_vs_lab_fitness]
- Fitness Browser condition types are biased toward experimental convenience, not ecological relevance. [src: core_gene_tradeoffs]
- Laboratory-biased experiments may inflate the latent pathway fraction. [src: metabolic_capability_dependency]
- Whether organisms from more variable environments have more core trade-off genes remains open. The report proposes connecting laboratory fitness with AlphaEarth environmental data. [src: conservation_fitness_synthesis]
- The direct field-versus-lab test comes from one organism. [src: field_vs_lab_fitness]

## Open Directions

- Repeat the field/lab stratification in several other Fitness Browser organisms with the same condition classes. This would test whether the DvH pattern generalizes beyond one organism.
- Enlarge the condition-specific gene sets, or use a permutation or effect-size analysis. This would close the power gap behind the non-significant field-specific versus lab-specific test (p=0.27).
- Connect laboratory fitness to AlphaEarth environmental data. This would test whether organisms from more variable environments have more core trade-off genes.
- Redo the classification with an independent second annotator. This would measure how much the subjective edge-case mapping affects the odds ratios.
