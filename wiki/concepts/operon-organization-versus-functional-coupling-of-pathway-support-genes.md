---
type: "Concept"
description: "Whether genes that jointly support a pathway are co-located or co-regulated in operons, or coupled only by biochemistry; stops at ADP1 aromatic catabolism."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/amr_cofitness_networks__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Operon organization versus functional coupling of pathway support genes

This page asks whether genes that jointly support a pathway sit together in operons, or are linked only by biochemistry. The clearest case is [[entities/acinetobacter-baylyi-adp1]] aromatic catabolism, where the evidence points to biochemical coupling rather than shared operons. The evidence comes from single-organism analyses, with other reports giving partial context. [src: aromatic_catabolism_network]

## Literature Context

The candidate papers show that operon organization of aromatic catabolic genes is well documented, but that it varies between species and mostly concerns the pathway's own genes. In *Acinetobacter* sp. ADP1, the adjacent pca and qui clusters share a direction of transcription and are both induced by protocatechuate. Data suggest a large 14-kb primary transcript covering the pca and qui genes, and Northern blots identified a 12-kb transcript spanning pcaI to quiX. The authors conclude that the genes form a pca-qui operon governed by PcaU [PMID 15691962](https://pubmed.ncbi.nlm.nih.gov/15691962/). ADP1 catabolic genes also form a larger supraoperonic cluster of 30 kbp, which includes the are-ben-cat genes and the sal genes. The sal genes are organized into two convergent transcription units, salAR and salDE, according to reverse transcription-PCR [PMID 10715011](https://pubmed.ncbi.nlm.nih.gov/10715011/). That work also showed that salicylate and ethyl salicylate are channeled into the beta-ketoadipate pathway at the level of catechol.

Other taxa show different layouts. In *Sinorhizobium meliloti*, protocatechuate genes sit on the pSymB megaplasmid in two transcriptional units, pcaDCHGB and pcaIJF. These are regulated by different proteins, the LysR-type PcaQ and the IclR-type PcaR [PMID 16885292](https://pubmed.ncbi.nlm.nih.gov/16885292/). In *Pseudomonas putida*, six pca genes fall into at least three separate transcriptional units, and pcaIJ is an operon induced via pcaR [PMID 8376330](https://pubmed.ncbi.nlm.nih.gov/8376330/). In *Pseudomonas stutzeri* A1501, pathway expression is modulated by both pathway-specific and catabolite repression controls [PMID 20137101](https://pubmed.ncbi.nlm.nih.gov/20137101/). In *Acinetobacter radioresistens* S13, benzoate induces both the benzoate and the phenol catabolic operons [PMID 17483933](https://pubmed.ncbi.nlm.nih.gov/17483933/). These papers describe regulation and organization within the aromatic pathway and its peripheral branches. None of them tests whether support subsystems such as Complex I, pyrroloquinoline quinone (PQQ) biosynthesis or iron acquisition are co-located with the pathway.

The hub's within-pathway claim is consistent with this literature. The report's 12-gene pca/qui operon, pcaIJFBDCHG-quiABC plus transport genes, matches the experimentally mapped transcriptional organization in ADP1 [PMID 15691962](https://pubmed.ncbi.nlm.nih.gov/15691962/). Its finding that the only cross-category operon lies within the aromatic pathway fits the picture of catabolic genes clustering by pathway. The hub's statement that no cross-category operons link the support subsystems is not tested by these papers. It extends the literature, and it comes from one organism and one report. The Complex I operon (13 subunits, nuoA–N), the PQQ locus and the four iron loci have no counterpart in the candidate papers. The same holds for the attribution of coupling to ring-cleavage biochemistry rather than genomic co-localization, so that attribution remains an untested hypothesis here. The species differences above, such as the split pca units in *S. meliloti* and *P. putida*, also caution against generalizing from ADP1 to other aromatic degraders.

## Within-operon organization in ADP1

Within the ADP1 Complex I and pca/qui operons, genes behave as tight units. The ADP1 Complex I operon has 13 subunits (nuoA–N), all on the same strand with <100 bp intergenic distances. The report describes tight co-regulation inside this operon and inside the 12-gene pca/qui operon. Complex I genes correlate in cofitness at r = 0.992, which the report reads as essentially identical phenotypic profiles consistent with single-operon co-regulation. Disrupting any single subunit eliminates the whole complex, which explains why 10/13 subunits independently produce quinate-specific growth defects. [src: aromatic_catabolism_network] See [[entities/respiratory-complex-i-nadh-ubiquinone-oxidoreductase]].

The operon predictions match the experimental transcriptional map of Dal et al. (2005), including a 12-gene pca/qui operon spanning pcaIJFBDCHG-quiABC plus transport genes. [src: aromatic_catabolism_network] The condition-specific quinate/protocatechuate genes also align with Fischer et al. (2008), who showed coordinated, carbon-source-dependent regulation of ADP1 aromatic degradation operons. [src: adp1_deletion_phenotypes] See [[entities/ketoadipate-pathway]].

## Between subsystems: biochemistry, not co-location

The support subsystems do not share operons. Complex I lies at 714–729 kb, the pca/qui pathway at 1,709–1,724 kb, and PQQ (pyrroloquinoline quinone) biosynthesis at 2,461 kb. Iron acquisition genes are scattered across 4 loci. No cross-category operons exist, except one within the aromatic pathway itself. The report concludes that the metabolic dependency is not encoded by genomic co-localization and emerges from the biochemistry of aromatic ring cleavage. [src: aromatic_catabolism_network]

Clustering is weak overall. The network has 9 genomic clusters of ≥2 quinate-specific genes, and the observed/expected nearest-neighbour distance ratio is 0.89. [src: aromatic_catabolism_network] See [[concepts/support-gene-networks-around-catabolic-pathways]].

## Context from other reports

Cofitness beyond operons is common in the AMR data. Of 801 antimicrobial resistance (AMR) genes with fitness data, 769 (96%) have at least one extra-operon cofitness partner at |r| > 0.3. The analysis has 180,370 total cofitness partners, of which 179,375 are extra-operon, and only 0.6% were excluded as near-operon. [src: amr_cofitness_networks] These figures show that, in this AMR dataset, most cofitness partners lie outside operons. They come from a different organism set and system than ADP1, so they do not by themselves settle the ADP1 question. See [[concepts/functional-composition-of-antimicrobial-resistance-cofitness-support-networks]].

In E. coli, Nichols et al. (2011) found chemical-genetic "phenotypic modules" extending beyond operon boundaries. The ADP1 report finds no discrete modules, only a continuous gradient with one exception, the 24-gene quinate module. [src: adp1_deletion_phenotypes] See [[concepts/continuous-versus-discrete-structure-of-condition-dependent-gene-essentiality]].

Among truly dark genes in independent component analysis (ICA) organisms, 25.9% show operon-like cofitness (|r| ≥ 0.3) with adjacent genes. [src: truly_dark_genes] For dark genes, conserved neighborhoods across organisms plus correlated fitness among operon partners give the strongest guilt-by-association evidence. [src: functional_dark_matter] See [[concepts/function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer]].

The pqq operon shows a related point from pangenomes. The functional pqq operon (pqqB–pqqC as a unit) is predominantly core. Whether pqqC and acdS are physically co-located or occupy separate loci is untested. The report proposes testing it to separate operon linkage from independent co-selection. [src: pgp_pangenome_ecology] See [[entities/pyrroloquinoline-quinone-biosynthesis]].

## Open Directions

- Map the position of pqqC and acdS in genomes where both occur, to tell operon or island linkage from independent co-selection. This closes the gap left by the pgp_pangenome_ecology proposal.
- Compute the distance and cofitness of cross-subsystem gene pairs (Complex I, PQQ, iron acquisition) in ADP1. This tests whether the coupling is purely biochemical.
- Repeat the extra-operon versus near-operon partner split for the ADP1 support network. This would let it be compared directly with the AMR figures.
- Check whether the single cross-category operon within the aromatic pathway is conserved in other aromatic degraders.
