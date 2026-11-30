---
type: "Concept"
description: "How text-matching (PaperBLAST) and curated-annotation (NCBI) searches differ in false-negative rates for presence/absence claims, and how naming conventions and unannotated paralogs limit them; stops at screening-method validity."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Annotation-based false negatives in comparative presence/absence searches

This page covers false negatives in comparative presence/absence searches that use PaperBLAST text matching or NCBI curated annotation. The best evidence is one project, the Caulobacter crescentus Fur and lipid A loss report. In it, PaperBLAST badly under-counted the organism's own lipid A genes, yet the cross-species claims held up under NCBI annotation. NCBI annotation also misses genes annotated under non-canonical names and unannotated paralogs. [src: caulobacter_fur_lipida_loss] See [[entities/paperblast]] and [[summaries/caulobacter_fur_lipida_loss__REPORT]].

## PaperBLAST text matching as a screen

The original comparative analysis (NB06) used PaperBLAST description-text matching. The adversarial review flagged a ~50% false-negative rate for known Caulobacter essential genes. The NB06b rerun then queried NCBI's protein database through Biopython Entrez, which uses curated genome annotation rather than text matching. [src: caulobacter_fur_lipida_loss]

NB06b measured the gap directly in Caulobacter crescentus (hits from PaperBLAST versus NCBI):
- LpxA: 0 versus 11. [src: caulobacter_fur_lipida_loss]
- LpxC, the deleted gene: 0 versus 15. [src: caulobacter_fur_lipida_loss]
- LpxD: 0 versus 15. [src: caulobacter_fur_lipida_loss]
- LpxB: 1 versus 18, an under-count. [src: caulobacter_fur_lipida_loss]
- LpxK: 0 versus 18. [src: caulobacter_fur_lipida_loss]

The report summarises this as a PaperBLAST false-negative rate of about 80% for Caulobacter lipid A genes. It also notes that Moraxella catarrhalis is under-annotated in PaperBLAST, with 162 genes total, so its presence/absence rows are advisory only. The report therefore reads NB06 as a screen and NB06b as the authoritative comparative measurement for the headline claim. [src: caulobacter_fur_lipida_loss]

## Why the biological claims survived

The report argues the false negatives do not threaten its cross-species claims. Those claims concern absence in comparator species, and NCBI confirms those absences. NB06b re-confirmed sphingolipid-pathway absence in A. baumannii, N. meningitidis and M. catarrhalis. It also re-confirmed that ChvG-ChvI is restricted to alphaproteobacteria. [src: caulobacter_fur_lipida_loss]

The positive controls in Caulobacter also hold. The report lists spt as PaperBLAST (7,0,0,0) and NCBI (7,0,0,0), and cerR as PaperBLAST (1,1,0,0) and NCBI (6,0,0,0). For ChvG and ChvI, NCBI gives (5,0,0,0) and (6,0,0,0). One marker, the NB06b bcerS query, failed in Caulobacter, but the other markers confirm the finding. [src: caulobacter_fur_lipida_loss]

## Limits of annotation-based searches

NCBI annotation has false negatives of its own in C. crescentus, for genes annotated under non-canonical names. MsbA has NCBI Cc=0 but is present as CCNA_00307, annotated as a phospholipid/LPS ABC transporter. LptA also has NCBI Cc=0 but is present without the lptA symbol in Caulobacter NA1000. The report calls these naming-convention false negatives, not true absences. Caulobacter is annotated mainly with CCNA_* locus tags rather than canonical Gram-negative gene symbols. [src: caulobacter_fur_lipida_loss]

The sphingolipid and ChvI findings are unaffected, because the corresponding genes carry canonical symbols: NCBI Cc=7 for spt, 5 for ChvG, and 6 for cerR/ChvI. [src: caulobacter_fur_lipida_loss]

Annotation-based search also misses unannotated paralogs. The report keeps a residual concern that an unannotated spt paralog was missed in a comparator. [src: caulobacter_fur_lipida_loss]

## Related annotation-method problems in other projects

- The annotation_gap_discovery report relied on manual mapping of 109 carbon sources to compound identifiers (IDs). It warns that mapping errors would create spurious false negatives. [src: annotation_gap_discovery]
- The ENIGMA Carbon Census literature-rescue channel (NB02b) returned zero because it used a shallow PubMed-title screen. The report calls this a method floor, not evidence of absence. [src: enigma_carbon_census_1]
- eggNOG Preferred_name='lanM' also gives false positives: S. pneumoniae (10), E. faecalis (8) and S. pyogenes (7) genomes, among others, none of them lanthanide users. [src: lanthanide_methylotrophy_atlas]
- Annotation-based prophage identification likely inflates prevalence by including domesticated remnants and bacterial homologs of phage genes. Its false positive rate is uncharacterized. [src: prophage_ecology]

## Proposed validation in the reports

For full rigor, the Caulobacter report proposes Pfam HMM searches (PF00155, PF03331, PF01475) with hmmsearch or pyhmmer. The targets are RefSeq proteomes GCF_000196795.1 for A. baumannii ATCC 17978, GCF_000008805.1 for N. meningitidis MC58 and GCF_000092265.1 for M. catarrhalis BBH18. It estimates 2-4 hours via CTS. [src: caulobacter_fur_lipida_loss] The prophage report proposes running geNomad or VIBRANT on representative genomes to estimate false positive and negative rates of annotation-based detection. [src: prophage_ecology]

## Open Directions

- Run the proposed Pfam HMM searches on the three comparator proteomes. This would close the unannotated-spt-paralog gap.
- Run geNomad or VIBRANT on representative genomes to calibrate annotation-based prophage prevalence.
- Check the carbon-source mapping against an independent mapping to quantify spurious false negatives.
