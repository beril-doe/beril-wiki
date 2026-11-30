---
type: "Gene_Or_Pathway"
description: "Defense systems used as a positive HGT control, with a recent-to-ancient gain ratio of 24.5×."
sources: ["summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md"]
aliases: ["CRISPR", "class-I CRISPR-Cas"]
---
# CRISPR-Cas

CRISPR-Cas (also CRISPR, class-I CRISPR-Cas) is a set of defense systems. The gene_function_ecological_agora atlas uses it as a positive control for horizontal gene transfer (HGT), with a recent-to-ancient gain ratio of 24.5×. [src: discoveries, gene_function_ecological_agora] A second report, phage_defense_arsenal, warns that CRISPR prevalence depends heavily on the detection method. [src: phage_defense_arsenal] See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]] for the calibration context.

## Key facts

- The atlas reports a recent-to-ancient acquisition ratio (recent% / ancient%) of 24.5× for CRISPR-Cas, and describes it as an HGT-active signature. [src: discoveries, gene_function_ecological_agora]
- Housekeeping classes sit near 1× in the atlas, which the report reads as vertical inheritance dominating. [src: gene_function_ecological_agora]
- The ratio is computed as 58.7 / 2.4 = 24.5. [src: gene_function_ecological_agora]
- Other class ratios from the same atlas: TCS HK (two-component system histidine kinase) 10.3×, β-lactamase 9.0×, ribosomal 6.2-6.3×, RNAP core (RNA polymerase) 6.4×, tRNA-synth 2.3×. [src: gene_function_ecological_agora]

## Gain-depth profile

In the KEGG ortholog (KO) atlas built on GTDB, the pos_crispr_cas class has 20,898 gains. Their distribution is: recent (genus-level) 58.7%, older_recent 27.6%, mid 7.0%, older 4.3%, and ancient (phylum-or-above) 2.4%. The report calls this highly recent-skewed and consistent with documented HGT activity. It reads the skew as recent dispersal mainly through mobile-element-borne transfers. It says this aligns with Metcalf et al. 2014's documentation of cross-tree-of-life HGT of class-I CRISPR-Cas systems. [src: gene_function_ecological_agora] That mobile-element reading is the report's interpretation. See also [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families]].

In the family-rank heatmap, Cyanobacteriota and Actinomycetota show elevated Innovator-* fractions for AMR (antimicrobial resistance) and CRISPR-Cas. CRISPR-Cas (leaf consistency, LC, 0.29), AMR (0.11) and TCS HK (0.13) fall in the high-recent-gain, low-leaf-consistency quadrant. The report calls this the patchy HGT-active quadrant. [src: gene_function_ecological_agora]

## Use as a positive control

The report plans to add class-I CRISPR-Cas Pfam systems, together with cross-phylum β-lactamase families from the CARD bla group, as known-HGT positive controls. The KO control panel holds 6 CRISPR-Cas KOs. In the Phase 1A pilot, the AMR and CRISPR-Cas positive controls showed modest paralog inflation. [src: gene_function_ecological_agora] See [[concepts/paralog-expansion-and-gene-copy-number-constraint]].

Other control measurements:

- At family rank, pos_crispr_cas has median consumer z −5.81, Δ vs neg_ribosomal +1.18, and one-sided MW p 1×10⁻⁸⁰. [src: gene_function_ecological_agora]
- The class has median Sankoff/n_present of 17.0 in one table. [src: gene_function_ecological_agora] NB09b gives 2.04, with median n_present_leaves 1499, for the 6 KOs. [src: gene_function_ecological_agora] The report states both values. See [[entities/sankoff-parsimony]].

### Effect-size test against negative controls (M18)

CRISPR-Cas passes M18 against the tRNA-synthetase and RNA polymerase negative controls, but fails against the ribosomal negative control. Each comparison uses 6 CRISPR-Cas KOs. [src: gene_function_ecological_agora]

- NB09c vs neg_trna_synth_strict: n_pos 6, n_neg 20, Cohen's d +3.558, 95% CI [+2.93, +21.53], one-sided MW p 4×10⁻⁶; passes. [src: gene_function_ecological_agora]
- NB09c vs neg_rnap_core_strict: n_pos 6, n_neg 3, Cohen's d +1.905, 95% CI [+1.47, +11.88], one-sided MW p 0.012; passes. [src: gene_function_ecological_agora]
- NB09c vs neg_ribosomal_strict: n_pos 6, n_neg 83, Cohen's d −0.919, 95% CI [−1.15, −0.66], one-sided MW p 0.71; fails. [src: gene_function_ecological_agora]

In the full GTDB KO atlas M21 sanity rail, CRISPR-Cas passes again. Against neg_trna_synth_strict, n_pos is 6, n_neg is 21, d is 2.504 and the CI is [1.31, 16.16]. Against neg_rnap_core_strict, n_pos is 6, n_neg is 3, d is 1.905 and the CI is [1.55, 11.58]. [src: gene_function_ecological_agora]

## Prevalence and detection method

In the phage_defense_arsenal report, CRISPR-Cas prevalence was 96.1 % across all 27,626 pangenome species with at least one defense hit. The report puts the over-count at about 40 percentage points. Any comparison of CRISPR prevalence must therefore state its detection method. [src: phage_defense_arsenal] See [[concepts/domain-based-marker-detection-and-annotation-method-bias]].

CRISPR-Cas is very rare in Mycobacterium and Streptomyces gene-content data. Among bacterial CRISPR-Cas gene clusters, the core percentage is 27.4 and the singleton percentage is 47.2, which the report classifies as mild accessory. [src: phage_defense_arsenal] See [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]] and [[concepts/pan-bacterial-prevalence-phylum-distribution-and-mobility-of-anti-phage-defense-systems]].
