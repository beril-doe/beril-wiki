---
type: "Gene_Or_Pathway"
description: "Ribosomal protein gene families (rpsC, rplW, rplK, rplB, rplA, rplF, rps11, rpsJ, rpsI, rpsM) found in the absolute essential core."
sources: ["summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md"]
aliases: ["ribosomal proteins"]
---
# ribosomal protein families

Ribosomal protein families (also called ribosomal proteins) are gene families for the protein parts of the ribosome. Ten of them (rpsC, rplW, rplK, rplB, rplA, rplF, rps11, rpsJ, rpsI, rpsM) sit in the absolute essential core found across 48 bacteria. [src: discoveries, essential_genome] A separate analysis of ribosomal KEGG orthologs (KOs) shows that the wider ribosomal class is not uniformly universal. [src: gene_function_ecological_agora]

## Key facts

- Cross-organism analysis of 48 bacteria (221,005 genes, 17,222 ortholog families) found 15 families essential in every organism. [src: discoveries]
- Ten of those 15 are the ribosomal protein families rpsC, rplW, rplK, rplB, rplA, rplF, rps11, rpsJ, rpsI and rpsM. [src: discoveries, essential_genome]
- The other five are chaperonin groEL, CTP synthase pyrG, elongation factor G fusA, valyl-tRNA synthetase valS and geranyltranstransferase SelGGPS. [src: discoveries]
- The report calls the 15 families consistent with Koonin (2003)'s estimate of ~60 universally conserved proteins across all life, which are primarily translation-related. [src: essential_genome] See [[concepts/universal-versus-variable-gene-essentiality-across-bacteria]] and [[summaries/essential_genome__REPORT]].

## Ribosomal KOs in the control panel

The gene_function_ecological_agora report's KO control panel contained 249 ribosomal KOs. The report documents this class as contaminated. Its strict range, K02860-K02899 plus K02950-K02998, is bimodal on Sankoff/n_present, with q25=0.11 and median=18.83. The range mixes universal r-proteins with clade-restricted accessory variants. [src: gene_function_ecological_agora]

The NB09b set neg_ribosomal had 249 KOs, a median Sankoff/n_present of 11.35 and a median n_present_leaves of ~29. The NB09c set neg_ribosomal_strict had 83 KOs, a median of 18.83 (q25=0.11, q75=23.13, bimodal) and a median n_present_leaves of 13. [src: gene_function_ecological_agora]

About half of the 83 strict ribosomal KOs are universal and half are clade-restricted. The report contrasts this with tRNA synthetase and RNAP (RNA polymerase) core, which it calls clean universal housekeeping. [src: gene_function_ecological_agora]

## Gain timing in the GTDB KO atlas

neg_ribosomal_strict has 79,168 gains. Their distribution is 38.9% recent (genus-level), 33.3% older_recent, 12.4% mid, 9.1% older and 6.3% ancient (phylum-or-above). The recent-to-ancient ratio is 38.9 / 6.3 = 6.2. The report calls this mixed, as expected for the contaminated strict range. The atlas lists the ribosomal ratio as 6.2-6.3×. [src: gene_function_ecological_agora]

## Paralogy

The report cites Phillips et al. 2012 for low paralogy in bacterial ribosomal proteins, attributed to dosage balance. The geometric mean is 1.02 paralogs, against 1.63 for other universal genes. [src: gene_function_ecological_agora] See [[concepts/paralog-expansion-and-gene-copy-number-constraint]] and [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].

For the control-panel analysis see [[summaries/gene_function_ecological_agora__REPORT]]. The essential-family finding also appears in the [[summaries/discoveries]] digest. [src: discoveries]
