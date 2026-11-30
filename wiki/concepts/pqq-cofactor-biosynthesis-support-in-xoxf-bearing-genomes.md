---
type: "Concept"
description: "Whether xoxF-carrying genomes carry PQQ biosynthesis genes, annotation gaps versus true absence; stops at marker calibration."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# PQQ cofactor biosynthesis support in xoxF-bearing genomes

Many genomes that carry xoxF seem to lack pyrroloquinoline quinone (PQQ) biosynthesis genes. Most of that apparent absence comes from annotation gaps in one source, not from true absence. The main evidence is one report, lanthanide_methylotrophy_atlas, which compared two annotation sources. Other reports give only general parallels about annotation false negatives. The page stops at marker calibration. [src: lanthanide_methylotrophy_atlas]

## Literature Context

The candidate papers establish why PQQ matters for xoxF-bearing genomes, but none of them measures PQQ biosynthesis gene content across genomes. XoxF-type methanol dehydrogenases form a lanthanide–PQQ cofactor complex. The first demonstration came from the methanotroph Methylacidiphilum fumariolicum SolV, whose growth strictly depended on lanthanides and whose xoxF-ortholog MDH carried the metal in its active site [PMID 24034209](https://pubmed.ncbi.nlm.nih.gov/24034209/). Reviews describe the same cofactor logic in other PQQ-containing alcohol dehydrogenases [PMID 30308436](https://pubmed.ncbi.nlm.nih.gov/30308436/) [PMID 36167440](https://pubmed.ncbi.nlm.nih.gov/36167440/). Structural and computational work supports PQQ as a core part of the active site. A 1.85 Å structure of XoxF from Methylomicrobium buryatense 5GB1C shows La(III) in the active site [PMID 30132076](https://pubmed.ncbi.nlm.nih.gov/30132076/). A Nd-XoxF1 structure from Methylacidimicrobium thermophilum AP8 reports 94.5% ± 2.0% neodymium occupancy [PMID 34544276](https://pubmed.ncbi.nlm.nih.gov/34544276/). A DFT study (a computational model, not a measurement in cells) finds a stable Ce(III)–PQQ semiquinone configuration [PMID 25421364](https://pubmed.ncbi.nlm.nih.gov/25421364/).

The literature also supports using sequence markers to infer lanthanide metabolism. An essential lanthanide-coordinating aspartate (Asp320 in M. extorquens AM1 XoxF1) is needed for activity, and the authors conclude that the sequences of these enzymes, and the genes that encode them, are markers for Ln3+ metabolism [PMID 32366463](https://pubmed.ncbi.nlm.nih.gov/32366463/). The PQQ ethanol dehydrogenase ExaF extends lanthanide use beyond XoxF [PMID 27573017](https://pubmed.ncbi.nlm.nih.gov/27573017/). M. extorquens AM1 also has at least one further lanthanide-dependent methanol oxidation system beyond MxaFI and XoxF [PMID 26833413](https://pubmed.ncbi.nlm.nih.gov/26833413/). A methods chapter lists a PQQ-binding solute protein, PqqT, among the proteins of the lanthanome [PMID 33867019](https://pubmed.ncbi.nlm.nih.gov/33867019/). These papers suggest PQQ is supplied or handled by dedicated machinery, but they say nothing about annotation completeness.

The corpus's central finding is therefore a new, genomics-scale addition rather than a test of these papers. Its claim that PQQ is an obligate XoxF cofactor is consistent with the biochemical literature above. Its finding is that 1,288 of 2,185 genomes with no eggNOG pqq (59 %) have a bakta PQQ product, so most of the apparent gap is annotation. This has no counterpart in the candidate papers. The 897 genomes (24.3 %) with no PQQ evidence from either source stay unexplained. Assembly incompleteness, pseudogenization and community-acquired PQQ are only hypotheses. The PqqT work gives some biochemical plausibility to PQQ uptake, but it is not evidence that these genomes import PQQ. The ADP1 results, in which PQQ biosynthesis genes are condition-specific for quinate and glucose, fit the general picture of PQQ-dependent dehydrogenases [PMID 27573017](https://pubmed.ncbi.nlm.nih.gov/27573017/). The candidates do not address ADP1 directly, and the pangenome calibration remains untested against them.

## The PQQ paradox

PQQ is described as an obligate XoxF cofactor. A pilot exploration found 2,320 xoxF-bearing genomes with no eggNOG PQQ-biosynthesis annotation. The report cross-checked these genomes against PQQ matches in the bakta product field. [src: lanthanide_methylotrophy_atlas] See [[summaries/lanthanide_methylotrophy_atlas__REPORT]] and [[entities/pyrroloquinoline-quinone-biosynthesis]].

## What the two sources show

Of 2,185 genomes with no eggNOG pqq, 1,288 (59 %) have at least one bakta PQQ product. The report calls these pure annotation gaps. [src: lanthanide_methylotrophy_atlas] The classes below are given as genomes and share of the xoxF set.

- Complete eggNOG pqqA-E: 33 genomes, 0.9 %. [src: lanthanide_methylotrophy_atlas]
- Partial eggNOG pqq (1–4 of A-E): 1,472 genomes, 39.9 %. [src: lanthanide_methylotrophy_atlas]
- Bakta-only strong (≥3 PQQ products): 899 genomes, 24.4 %. [src: lanthanide_methylotrophy_atlas]
- Bakta-only partial (1–2 PQQ products): 389 genomes, 10.5 %. [src: lanthanide_methylotrophy_atlas]
- No PQQ detected by either source: 897 genomes, 24.3 %. [src: lanthanide_methylotrophy_atlas]

Bakta is not simply better. In the hit-bearing genome matrix for pqqA-E, bakta-only calls number 50–90K, and the report says bakta over-calls and uses eggNOG as primary. It still recommends the union of eggNOG and bakta sources for future PQQ work in the KBase Data Lakehouse pangenome. [src: lanthanide_methylotrophy_atlas]

## The residual 24 %

The 897 genomes (24 % of xoxF carriers) with no evidence from either source are candidates for assembly incompleteness, pseudogenization or reliance on community-acquired PQQ. None of these is established. Telling them apart needs sequence-level inspection, which was out of scope. Presence and absence were assessed at the gene-call level, with no screen for pseudogenes, truncated ORFs or assembly fragmentation. The report proposes sequence-level genome-quality filtering for this group. Its concrete plan is to score the ~897 genomes for per-genome ORF integrity and CheckM2 completeness. [src: lanthanide_methylotrophy_atlas]

## Related annotation-gap parallels

Other reports describe the same kind of false negative. Caulobacter MsbA and LptA absences are attributed to naming-convention false negatives, because the genome is annotated mainly with CCNA_* locus tags. [src: caulobacter_fur_lipida_loss] Missing Pfam clan evidence for the metal importers ZnuA and MntH is treated as an annotation gap, not a gene-list problem. [src: comprehensive_metal_ecology] Missing or incorrect KEGG annotations can underestimate the number of genes per pathway. [src: pathway_capability_dependency] The prophage report proposes running geNomad or VIBRANT on representative genomes to estimate false-positive and false-negative rates of annotation-based detection. [src: prophage_ecology] See [[concepts/annotation-source-disagreement-and-coverage]] and [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]].

## PQQ dependence in ADP1

In ADP1, PQQ biosynthesis genes are condition-specific for both quinate and glucose. This fits PQQ-dependent dehydrogenases catalyzing the first step of both pathways. [src: adp1_deletion_phenotypes] The quinate-specific network includes 2 PQQ biosynthesis genes that supply the cofactor for quinoprotein quinate dehydrogenase. PQQ dependency there is not exclusively aromatic, because the genes also appear glucose-specific through PQQ-dependent glucose dehydrogenase. [src: aromatic_catabolism_network] See [[entities/acinetobacter-baylyi-adp1]].

## Open Directions

- Run the sequence-level analysis of the ~897 no-PQQ-detected xoxF genomes described above, to separate fragmentation, pseudogenization and community-PQQ acquisition.
- Use an independent detection tool, as the prophage report proposes for its own case, to estimate bakta's over-calling rate for PQQ.
- Test whether the partial eggNOG pqq class (1–4 of A-E) is mostly annotation gaps, by checking it against bakta products gene by gene.
