---
type: "Concept"
description: "Choice of metric for rare multi-copy events in pangenome data, comparing binary any-multi-copy flags to cluster-carrier-weighted rates and their effect on detected effect sizes."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md"]
---
# Carrier-weighted versus binary metrics for sparse pangenome events

For rare multi-copy events in pangenome data, a carrier-weighted rate detected a much larger effect than a binary any-multi-copy flag on the same data (1.4× versus 3.3×). [src: gene_copy_number_variation] The main evidence is one report, gene_copy_number_variation, so the result rests on one project. Other reports offer related lessons about binary versus continuous or alternative metrics, but they do not test carrier weighting itself.

## Binary flag versus carrier-weighted rate

In the bacterial copy-number pilot, the binary flag showed the expected direction in 5/5 species but only a weak 1.4× effect, and that triggered a plan revision. The report defines the carrier-weighted multi-copy rate as SUM(multicopy) / SUM(carriers). On the same data it gave 3.3× (NB01b, cell 9), and at scale it gave 8.1× (NB03, cell 6). The report says binary flags underestimate the class effect by ~6× at pilot scale. [src: gene_copy_number_variation]

The refined pilot (NB01b) switched to the weighted rate. It also refined the functional split: F and H housekeeping, L, V, M and K adaptive, and C and J as "mixed" categories tracked separately. Two changes therefore came together in NB01b, the metric and the category split. The pilot gave a pooled ratio of 3.3× and a Mann-Whitney test on cluster CVs (cross-validation, as the report expands it) of p = 1.6 × 10⁻⁷. It passed all 4 pre-registered gates. [src: gene_copy_number_variation] See [[entities/mann-whitney-u-test]] and [[concepts/paralog-expansion-and-gene-copy-number-constraint]].

## Why the binary flag fails

The report says the binary flag is dominated by rare clusters with a single accidental multi-copy occurrence. It describes the weighted metric as robust to the sparse, rare-event nature of paralog expansion in bacterial pangenomes. [src: gene_copy_number_variation] This is the report's explanation. The quoted claims do not test it directly.

## Generalisation

The report proposes extending the principle beyond copy number. It would apply to any binary presence/absence flag whose biological signal lies in the degree, not just the presence. It would replace those flags with carrier-weighted rates whenever the target event is sparse. [src: gene_copy_number_variation] This is a proposal from one project.

## Related lessons on metric choice

Other reports show that metric choice can change conclusions. [src: adp1_triple_essentiality, gene_function_ecological_agora, ibd_phage_targeting] These are different problems, so none of them is a replication of the carrier-weighting result.

- The ADP1 (Acinetobacter baylyi) studies conclude that continuous growth and fitness metrics capture biology that binary classifications miss. [src: adp1_triple_essentiality] See [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]].
- The ENIGMA genotype-to-phenotype report cautions that binary KO (KEGG ortholog) presence/absence does not capture enzyme kinetics, expression levels or ribosome efficiency. It says these determine growth rate. [src: genotype_to_phenotype_enigma]
- The gene_function_ecological_agora report reformulated its substrate-hierarchy claim. The problem was "we used the wrong metric on the right substrate", not that UniRef50 is too narrow. [src: gene_function_ecological_agora]
- The IBD phage report found that the H3a (b) verdict reverses on the same data because of ontology choice. [src: ibd_phage_targeting] See [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]].
- In Bacillota_B, multi-heme cytochrome PFAMs are sparse, with only ~6 clusters across all four PFAMs. CXXCH motif counting on gene_cluster.faa_sequence carried most of the IR (iron reduction) signal. This is why the corrected IR rates (40–56%) are far higher than PFAM-only detection would yield. [src: bacillota_b_subsurface_accessory] This is a sparse-signal detection issue, not a weighting issue.

## Open Directions

- Recompute the Bacillota_B iron-reduction rates and other sparse accessory-gene events with carrier-weighted rates, and compare them with binary flags. This would show whether the 1.4× versus 3.3× gap recurs outside copy number.
- Separate the metric change from the category refinement in NB01b. Run the binary flag with the refined F/H/L/V/M/K/C/J split and the weighted rate with the old split. This would show how much of the gain comes from weighting.
- Test how the binary-versus-weighted gap changes with the share of rare, single-occurrence clusters. This would test the report's explanation that those clusters dominate the binary flag.
- Rerun the ontology-sensitive IBD phage comparison with a carrier-weighted summary. This would show whether the verdict reversal is a sparsity effect or only an ontology effect.
