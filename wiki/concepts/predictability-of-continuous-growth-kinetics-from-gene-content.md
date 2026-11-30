---
type: "Concept"
description: "Whether growth rate, lag time and yield can be predicted from KO presence/absence or bulk genome features under cross-genus holdout, and what features might be needed instead; it stops at binary growth."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pitfalls.md"]
---
# Predictability of continuous growth kinetics from gene content

Growth rate, lag time and yield could not be predicted from gene content under cross-genus holdout in the one study that tested it directly, the ENIGMA genotype-to-phenotype project. Its authors read this as a biological limit rather than a data shortage. Other reports give indirect support: gene presence misses quantitative fitness effects in metals and in Acinetobacter baylyi ADP1. The direct test comes from a single dataset, with n=7 for the cross-strain target test. [src: genotype_to_phenotype_enigma]

## Literature Context

The two candidate papers address the genomic feature the hub proposes as its next test, codon usage bias (CUB). Phydon is a framework for genome-based maximum growth rate prediction that combines codon statistics with phylogenetic information [PMID 40335538](https://pubmed.ncbi.nlm.nih.gov/40335538/). Its abstract says codon usage statistics provide useful signals for predicting growth rates of as-yet uncultivated organisms. It also says that adding phylogenetic information improves precision, especially when a close relative with a known growth rate is available. The authors apply it to a database of temperature-corrected growth rate estimates for 111,349 microbial species. They describe their work as giving insight into the predictive power of taxonomic information versus mechanistic, gene-based inference [PMID 40335538](https://pubmed.ncbi.nlm.nih.gov/40335538/).

The second paper qualifies the link between growth rate and CUB. Across bacteria, faster growth is associated with stronger selection for translational speed, more tRNA genes and higher CUB. Within γ-proteobacteria, however, CUB saturates with increasing growth rate even as tRNA gene number keeps rising [PMID 29385509](https://pubmed.ncbi.nlm.nih.gov/29385509/). Cysteine and the NNA/G codon family show weak CUB that does not increase with growth rate. The authors conclude that selection on translational speed alone cannot fully explain variation in CUB, which suggests a role for other functional constraints [PMID 29385509](https://pubmed.ncbi.nlm.nih.gov/29385509/).

The hub's finding is a null. Under genus-blocked holdout, KO presence/absence and bulk genome features gave negative R^2 for mumax, lag and max_A. That null is not contradicted by these papers, because neither tests KO presence/absence under cross-genus holdout. The papers do support the hub's proposed direction. Phydon's abstract reports codon statistics as a useful genomic signal for maximum growth rate, which is consistent with the report's proposal that CUB, through ribosomal efficiency, might explain µmax variation that KO presence cannot. The hub's reading that growth rate depends on factors beyond binary gene content is also compatible with the Phydon framing of mechanistic, gene-based inference as one route alongside taxonomic information. Phydon's abstract does not itself conclude that gene content alone is weak.

The abstracts leave several points untested, and the corpus does not settle them. Phydon's phylogenetic gain is described for cases with a close relative of known growth rate. Whether codon statistics alone would hold up when whole genera are held out, as in the ENIGMA test, is not addressed in the abstract. The saturation of CUB in γ-proteobacteria suggests the hypothesis that CUB may be a weaker predictor among fast growers, and may be less informative for ENIGMA taxa such as Pseudomonas. This is an extrapolation from a different clade and has not been tested. The proposed gRodon or ENC test on the ENIGMA strains therefore extends this literature to a cross-genus, strain-level setting. It is not a replication of either paper.

The hub's GC% inconsistency and the GC confounding of CUB reported in cf_formulation_design are not addressed by these abstracts, so they remain open.

## Direct test: ENIGMA growth parameters

Growth rate (mumax), lag time and yield (max_A) all show negative R^2 under genus-blocked holdout. The report states this for both the full KO (KEGG ortholog) model (NB07, 46K pairs) and a dedicated bulk-feature regression, whose listed features are genome size, rRNA/tRNA copies, GC%, coding density, KO count and operons. The same report says GC% was available for only 32/727 genomes and was planned but not computed for the growth model. The report therefore lists GC% among the bulk features while also saying it was not used, and the page does not resolve that. The report states that continuous targets are not predictable cross-strain with n=7. It concludes that µmax, lag and yield are not predictable from KO content or bulk genomic features under cross-genus holdout. [src: genotype_to_phenotype_enigma] For how to read negative R², see [[concepts/interpreting-negative-out-of-sample-r-in-environmental-predictive-models]].

### Weak correlations are confounded

Weak univariate correlations exist: n_unique_KOs vs mumax r=+0.42, and n_tRNA vs mumax r=+0.30. The report attributes them to phylogenetic confounding. Large-genome Pseudomonas grow fast and small-genome Pedobacter grow slowly. Under cross-genus holdout these correlations provide zero predictive power. [src: genotype_to_phenotype_enigma] See also [[concepts/small-cohort-and-phylogenetic-confounding-in-lineage-level-comparisons]].

## Why gene content may fail

The report calls this a fundamental biological limitation, not a data problem. KO presence/absence says whether an organism can use a substrate, not how fast. It argues the data are sufficient, with 46K training pairs and 123 ENIGMA strains providing continuous targets. It names the determinants of growth rate as enzyme kinetics (Kcat, Km), expression levels and ribosome efficiency. Binary KO presence/absence captures none of them. [src: genotype_to_phenotype_enigma] This is the report's interpretation of the prediction failures. See [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content]] for the binary case.

## Related evidence from other projects

- In Acinetobacter baylyi ADP1, FBA (flux balance analysis) cannot predict growth-rate variation within dispensable genes. [src: adp1_triple_essentiality] The report describes FBA as a threshold classifier. It predicts whether a knockout reduces growth to zero, not the size of the reduction. [src: adp1_triple_essentiality]
- The same ADP1 report finds that continuous fitness values (AUC=0.70-0.73) outperform binary essentiality_fraction (AUC=0.34-0.40) for essentiality prediction. AUC is the area under the curve. [src: adp1_triple_essentiality] It concludes that continuous metrics capture biology that binary classifications miss. [src: adp1_triple_essentiality] See [[concepts/continuous-versus-binary-predictors-of-gene-essentiality]] and [[concepts/metabolic-model-prediction-of-growth-defects-among-dispensable-genes]].
- For metals, the fitness report says its data add a quantitative-magnitude dimension: genes can be partially important, not just present or absent. [src: metal_cross_resistance] The metal fitness atlas found that repertoire prediction failed validation, so gene presence/absence does not predict metal tolerance. It says a regulatory or expression-based model is needed. [src: metal_fitness_atlas] It notes this echoes Rosconi et al. (2022), who found that gene essentiality is context-dependent. [src: metal_fitness_atlas] See [[concepts/pangenome-scale-prediction-of-metal-tolerance-from-gene-content]].
- In the PA14 competition study, adding kinetic features to the metabolic overlap model raised prediction to R² = 0.311 for the 29 isolates with all three assay types. [src: cf_formulation_design] This is a different outcome and population from the ENIGMA test, so the two are not directly comparable.

## Features not yet tried

GC%, codon usage bias (CUB) and Morgan molecular fingerprints were planned but not computed. GC% was available for only 32/727 genomes. CUB needs nucleotide sequences not accessible from JupyterHub. Morgan fingerprints need RDKit. The report says these would be needed for continuous growth-rate prediction. [src: genotype_to_phenotype_enigma] Without them the null result covers only KO content and the bulk features actually computed.

CUB is the proposed next feature because it correlates with maximum growth rate through ribosomal protein optimization. Xu et al. (2025, Phydon) are cited as showing this. The report proposes measuring it as gRodon S-value or ENC from CDS nucleotide sequences, to test whether ribosomal efficiency explains the µmax variation that KO presence cannot. See [[entities/codon-usage-bias]]. Prediction would need CUB computed from GenBank files, or expression data. The GenBank files sit on the CGCMS server, not on JupyterHub. [src: genotype_to_phenotype_enigma] Cross-species CUB comparisons (e.g., PA vs commensals) are confounded by GC content variation (31–73%). CUB is meaningful only within species or across species with similar GC content. [src: pitfalls]

## Open Directions

- Compute gRodon S-value or ENC from the CGCMS GenBank files and test whether it explains µmax variation under the same genus-blocked holdout. This closes the gap on whether ribosomal efficiency adds signal.
- Control for GC content, or restrict comparisons to similar-GC genera, when testing CUB. This addresses the GC confound.
- Add expression data or enzyme-kinetic proxies to the KO model. This tests whether the biological-limit explanation holds.
- Repeat the holdout with more than 7 strains in the cross-strain test, and compare within-genus with cross-genus splits. This separates phylogenetic confounding from a true absence of signal.
