---
type: "Summary"
description: "Summary of the project Aromatic Catabolism Support Network in ADP1."
doc_type: "short"
full_text: "sources/aromatic_catabolism_network__REPORT.md"
---
# Aromatic Catabolism Support Network in ADP1

This page summarises a project that asked what genes support aromatic (quinate) catabolism in [[entities/acinetobacter-baylyi-adp1|Acinetobacter baylyi ADP1]]. The main answer is that the 51 quinate-specific genes form a metabolic dependency network around the β-ketoadipate pathway. Complex I is the largest part of that network. The evidence comes from co-fitness analysis, which assigns 44/51 genes to subsystems. It also comes from a flux balance analysis (FBA) model, which predicts 1.76× higher Complex I flux on aromatic substrates. The third source is ortholog-transferred Fitness Browser (FB) data with 12,241 entries, 2,005 genes and 13 conditions. The cross-species part is weaker because it mixes organisms. Several limits apply: the Complex I co-fitness assignments are correlational, and PQQ dependency is not exclusively aromatic. [src: aromatic_catabolism_network]

## Key Findings

### Four support subsystems around the pathway

Co-fitness analysis assigns 44/51 genes (86%) to four functional subsystems plus transcriptional regulators. Quinate catabolism runs through protocatechuate and β-ketoadipate to succinyl-CoA and acetyl-CoA, which enter the tricarboxylic acid (TCA) cycle. [src: aromatic_catabolism_network]

| Subsystem | Genes | Role |
|---|---|---|
| Aromatic pathway | 8 | quinate → protocatechuate → β-ketoadipate → TCA cycle [src: aromatic_catabolism_network] |
| Complex I | 21 | reoxidation of excess reduced nicotinamide adenine dinucleotide (NADH) from the TCA cycle [src: aromatic_catabolism_network] |
| Iron acquisition | 7 | Fe²⁺ for protocatechuate 3,4-dioxygenase ring cleavage [src: aromatic_catabolism_network] |
| PQQ (pyrroloquinoline quinone) biosynthesis | 2 | cofactor for quinoprotein quinate dehydrogenase [src: aromatic_catabolism_network] |
| Regulation | 6 | transcriptional control of aromatic degradation operons [src: aromatic_catabolism_network] |
| Unassigned | 7 | low co-fitness with all subsystems [src: aromatic_catabolism_network] |

The report links each subsystem to biochemistry. Quinate dehydrogenase quiA is PQQ-dependent, which explains pqqC and pqqD. Protocatechuate 3,4-dioxygenase pcaGH needs non-heme Fe²⁺, which explains seven iron genes covering siderophore biosynthesis, ExbD/TolR transport, a ferrichrome receptor and a TonB-dependent receptor. Full TCA oxidation of the β-ketoadipate products makes NADH at several steps, so Complex I is needed under high flux. The report calls the PQQ and iron dependencies well-established biochemistry. It claims the first whole-genome quantification of them. [src: aromatic_catabolism_network]

Limit: PQQ biosynthesis genes also appear glucose-specific in the adp1_deletion_phenotypes project, through PQQ-dependent glucose dehydrogenase. So the PQQ dependency is not exclusively aromatic and is shared with glucose catabolism. [src: aromatic_catabolism_network]

The report says aromatic catabolism needs 51 genes, over 8× the core pathway. It gives the support requirement as exceeding the pathway by 7:1. Complex I accounts for 21 of 51 genes (41%), the dominant support requirement. [src: aromatic_catabolism_network]

### Co-fitness validation and new gene assignments

Within-category co-fitness is far higher than between-category co-fitness. Complex I has mean r = 0.992 and the aromatic pathway r = 0.961. The report reads the Complex I value as essentially identical phenotypic profiles, consistent with single-operon co-regulation. Of 23 genes first categorized as Other or Unknown, 16 went to support subsystems with medium or high confidence. Co-fitness also recovered pcaC, which keyword matching had miscategorized. The DUF proteins ACIAD3137 (UPF0234) and ACIAD2176 (DUF2280) correlate with Complex I genes at r > 0.98, so they are candidate Complex I accessory factors. [src: aromatic_catabolism_network]

Limit: the 11 Complex I co-fitness assignments beyond the core nuo operon rest on phenotypic correlation only. Some may be indirect connections rather than physical association with Complex I. The report proposes protein-protein interaction studies or Complex I co-purification to tell physical accessory factors from indirect regulatory connections. [src: aromatic_catabolism_network]

The report notes that Stuani et al. (2014) found 4/5 PQQ genes upregulated on quinate versus succinate in ADP1. It says its own quinate-specific PQQ growth phenotypes extend that result to function. [src: aromatic_catabolism_network]

Limit: the analysis uses only 8 conditions, so the growth vectors are 8-dimensional and gene-gene correlations have limited resolution. The 8-condition growth matrix provides ~5 independent dimensions. The report says more conditions would sharpen subsystem boundaries. It proposes adding benzoate, catechol and vanillate, plus iron limitation and respiratory inhibitors, to refine the boundaries and test the NADH-flux hypothesis directly. [src: aromatic_catabolism_network]

### Genomic organization does not explain the coupling

The four subsystems sit at distinct chromosomal locations. Complex I is at 714–729 kb, pca/qui at 1,709–1,724 kb and PQQ biosynthesis at 2,461 kb. Iron genes are scattered across 4 loci. The report states that no cross-category operons exist except one within the aromatic pathway. It concludes that the coupling comes from aromatic ring-cleavage biochemistry, not from co-localization. [src: aromatic_catabolism_network]

Within operons, genes are tightly co-regulated. The Complex I operon has 13 genes and the pca/qui operon has 12. The Complex I operon holds subunits nuoA–N on one strand with <100 bp intergenic distances. There are 9 genomic clusters of ≥2 quinate-specific genes, with mild overall clustering (observed/expected nearest-neighbour distance ratio = 0.89). The operon predictions match the experimental map of Dal et al. (2005), including the 12-gene pcaIJFBDCHG-quiABC plus transport operon. [src: aromatic_catabolism_network]

### What the FBA model misses

The FBA model did not predict the Complex I requirement. It predicts 1.76× higher Complex I flux on aromatic substrates (0.55 vs 0.31). It also predicts 0% Complex I essentiality, so it sees the demand but not the bottleneck. The report gives two reasons. FBA optimizes growth rate and can reroute flux. Loss of any subunit removes the whole complex, a threshold effect that linear programming does not capture. The report says this explains why 10/13 subunits independently give quinate-specific defects. [src: aromatic_catabolism_network]

Also, 30/51 quinate-specific genes have no FBA reaction mappings. PQQ biosynthesis, iron acquisition, regulation and the new Complex I accessory factors fall outside the model's scope. The report calls this a specific class of model incompleteness: cofactor supply chains, iron homeostasis and respiratory-chain capacity constraints. It proposes adding PQQ biosynthesis, iron homeostasis and respiratory-chain capacity constraints to the ADP1 FBA model as a possible way to improve condition-dependent essentiality prediction. [src: aromatic_catabolism_network]

### Cross-species: Complex I tracks high-NADH substrates, not aromatics

The report concludes that Complex I dependency is on high-NADH substrates, not aromatics specifically. Ortholog-transferred FB data (12,241 entries, 2,005 genes, 13 conditions) show Complex I orthologs with worse fitness on aromatic conditions (mean = -1.35 vs -0.77, Mann-Whitney p < 0.0001). Per-condition analysis qualifies this. The largest Complex I defects relative to background are on acetate (-1.55) and succinate (-1.39). [src: aromatic_catabolism_network] Both are non-aromatic substrates with high TCA NADH flux.

The report proposes that ADP1's quinate-specificity reflects its respiratory-chain architecture, with the alternative NADH dehydrogenase NDH-2 compensating on simpler substrates. Bacteria typically have branched chains with proton-pumping Complex I (NDH-1) and non-pumping NDH-2. NDH-2 can substitute at low NADH flux but cannot match Complex I capacity at high flux. The report says the cross-species data support this. Complex I is dispensable on glucose and lactate but essential on aromatics, acetate and succinate. The NDH-2 explanation is a proposal. To test it, the report proposes searching the ADP1 genome for NDH-2 (type 2 NADH dehydrogenase) genes and comparing their deletion phenotypes on quinate versus glucose. [src: aromatic_catabolism_network]

Limit: ortholog-transferred fitness mixes organisms with different respiratory-chain architectures. Direct Complex I measurements on aromatics in a single organism would be more definitive. [src: aromatic_catabolism_network]

### Further proposed work

The report proposes using eggnog_mapper_annotations in the KBase Data Lakehouse to test whether Acinetobacter species carrying the pca pathway retain Complex I (KOs K00330–K00343, KO = KEGG ortholog) more often than species lacking aromatic degradation. [src: aromatic_catabolism_network]

## Data and Methods

The report uses three data sources. The first is the user-provided berdl_tables.db, with tables genome_features, gene_phenotypes and gene_reaction_data for growth ratios, FBA predictions across 230 conditions and gene-reaction mappings. The second is kescience_fitnessbrowser, used for ortholog-transferred fitness via gene_phenotypes for cross-species fitness on aromatic substrates. The third is kbase_ke_pangenome, used for core/accessory annotations via genome_features as conservation context. [src: aromatic_catabolism_network]

Outputs include tables of 51 rows for quinate-specific genes, support-network categories, operon assignments and the final network model. The co-fitness network has 1,275 rows of pairwise Pearson correlations among 51 genes. Co-fitness-based assignments for Other/Unknown genes have 23 rows, and the cross-species Complex I versus background comparison has 13 rows. Four notebooks cover the analysis: FBA flux comparison and cofactor mapping, genomic organization and operon prediction, co-fitness correlations and unknown-gene assignment, and the ortholog-transferred Complex I specificity test. [src: aromatic_catabolism_network]
