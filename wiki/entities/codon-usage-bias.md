---
type: "Method"
description: "Sequence-derived indicator of translational efficiency correlated with maximum growth rate, proposed as a feature for continuous growth prediction; does not cover specific predictor tools."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/pitfalls.md"]
aliases: ["CUB", "gRodon"]
---
# Codon usage bias

Codon usage bias (CUB; also called gRodon in the source reports) is a sequence-derived indicator of translational efficiency. It correlates with maximum growth rate through ribosomal protein optimization, and one report proposes it as the next feature for continuous growth prediction. [src: genotype_to_phenotype_enigma] In the reports so far, one could not compute it, and another found cross-species comparisons confounded by GC content. [src: genotype_to_phenotype_enigma, cf_formulation_design]

## Key facts

- Growth rate depends on enzyme kinetics (Kcat, Km), expression levels and ribosome efficiency, and the report says CUB captures the ribosome efficiency part. [src: genotype_to_phenotype_enigma]
- CUB is proposed as the natural next feature for ENIGMA growth-rate prediction. It requires nucleotide sequences that are not currently accessible. [src: genotype_to_phenotype_enigma]
- The report cites Xu et al. (2025, Phydon) as showing that this is the natural next feature. [src: genotype_to_phenotype_enigma]

## Use in growth prediction (genotype_to_phenotype_enigma)

The report planned GC%, CUB and molecular fingerprints (Morgan FP) but did not compute them. CUB needs nucleotide sequences that JupyterHub cannot access. The report states these features would be needed for continuous growth-rate prediction. Predicting continuous growth parameters would need CUB computed from GenBank files, which sit on the CGCMS server and are not reachable from JupyterHub, or else expression data. [src: genotype_to_phenotype_enigma]

The proposed analysis computes CUB as a gRodon S-value or ENC from CDS nucleotide sequences. It would test whether ribosomal efficiency explains the µmax variation that KO (KEGG ortholog) presence cannot. It requires GenBank files on the CGCMS server, which JupyterHub cannot currently reach. [src: genotype_to_phenotype_enigma] See [[concepts/predictability-of-continuous-growth-kinetics-from-gene-content]] and [[summaries/genotype_to_phenotype_enigma__REPORT]].

## GC confounding (cf_formulation_design)

The ribosomal-protein CUB analysis (NB12) showed variation across species. Cross-species comparisons were confounded by GC content, which ranged from 31% for *G. sanguinis* to 73% for *M. luteus*. Organisms with extreme GC composition have inflated scores regardless of growth optimization. The report concluded that CUB cannot reliably distinguish growth rates among its species. It treats laboratory growth data as the definitive measure of competitive dynamics on amino acid substrates. [src: cf_formulation_design] The pitfalls digest repeats the 31–73% GC confound, including for PA versus commensals. It also repeats that extreme GC inflates scores. It treats CUB as meaningful only within species or across species with similar GC content. For cross-species growth comparisons it recommends lab growth data as ground truth. [src: pitfalls] See [[summaries/cf_formulation_design__REPORT]], [[summaries/pitfalls]] and [[concepts/mechanisms-of-ecology-linked-gc-shifts]].

## Open Directions

- Compute gRodon S-value or ENC for ENIGMA genomes once GenBank files are accessible, then test whether it explains µmax variation beyond KO presence.
- Repeat the formulation-species CUB comparison with a GC-corrected score, or only within groups of similar GC, to see whether any growth signal remains.
