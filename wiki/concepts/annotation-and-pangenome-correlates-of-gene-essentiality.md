---
type: "Concept"
description: "How TnSeq essentiality relates to functional annotation (COG, KO), core-pangenome membership and growth medium; stops at causal explanations of conservation."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Annotation and pangenome correlates of gene essentiality

This page sets out how transposon sequencing (TnSeq) essentiality calls relate to functional annotation, core-pangenome membership and growth medium. Essential genes tend to be better annotated and somewhat more often core, though the core effect is modest. [src: acinetobacter_adp1_explorer, conservation_vs_fitness] TnSeq calls are also not the same as deletion lethality. [src: adp1_triple_essentiality] See also [[concepts/essential-genes-and-core-genome-conservation]] and [[concepts/limits-of-transposon-based-essentiality-calls]].

## Literature Context

The candidate papers show that essentiality is usually studied together with conservation and annotation. A comparison of 17 essential gene sets from genome-wide in vitro screens, plus three gene collections required in vivo, covering 15 Bacteria and one Archaea, found that essential genes are typically more conserved than nonessential genes. Genes required in vivo were less conserved than those essential in vitro [PMID 26084810](https://pubmed.ncbi.nlm.nih.gov/26084810/). In 432 Pseudomonas strains, a large fraction of essential genes were highly persistent. Even so, non-essential genes made up a considerable fraction of the core genome [PMID 27922098](https://pubmed.ncbi.nlm.nih.gov/27922098/). In Mycobacterium abscessus, 326 of 4,920 annotated genes were essential. Of these, 269 (83%) have mutual homologs among essential M. tuberculosis genes, and 7 (2.1%) have no homologs in M. tuberculosis or M. avium [PMID 34126767](https://pubmed.ncbi.nlm.nih.gov/34126767/). Essential genes in respiratory pathogens were likewise treated as conserved, with 128 essential and conserved genes reported [PMID 25373505](https://pubmed.ncbi.nlm.nih.gov/25373505/).

On annotation, the papers describe a persistent pool of essential genes of unknown function. The JCVI-syn3A minimal cell model found 30 essential genes with unclear function. It also found 92% in vivo essentiality or quasi-essentiality (68% essential) among genes in the reconstruction [PMID 30657448](https://pubmed.ncbi.nlm.nih.gov/30657448/). Predicting function for such genes from TnSeq profiles across conditions is the aim of the MtbTnDB, which holds about 150 standardized screens. That work reports that genes with similar profiles are enriched in similar functional categories [PMID 40527579](https://pubmed.ncbi.nlm.nih.gov/40527579/). A caution for any essentiality-versus-annotation analysis is that overlapping open reading frames can inherit a neighbour's essentiality signal. The Rv2438A audit examined one such case in M. tuberculosis [PMID 42754103](https://pubmed.ncbi.nlm.nih.gov/42754103/). Medium and condition also matter, and databases such as DEG 10 record essential elements under diverse conditions [PMID 24243843](https://pubmed.ncbi.nlm.nih.gov/24243843/).

The hub's claim that essential genes are somewhat more often core is consistent with this literature. The Fitness Browser figures are 86.1% core for essential genes versus 81.2% for non-essential genes. Its modest enrichment, and the weak penetrance-versus-core correlation (rho=0.123), fit the Pseudomonas observation that many non-essential genes are also core [PMID 27922098](https://pubmed.ncbi.nlm.nih.gov/27922098/). The finding that universally essential genes are only 8.2% hypothetical, while orphan essential genes are 58.7% hypothetical, matches the picture of a well-characterized conserved backbone. It also matches the unexplained strain-specific remainder, such as the few M. abscessus essentials lacking homologs [PMID 34126767](https://pubmed.ncbi.nlm.nih.gov/34126767/). The ADP1 contrast of 499 genes essential on minimal medium versus 346 on LB extends the in vitro versus in vivo condition dependence described in [PMID 26084810](https://pubmed.ncbi.nlm.nih.gov/26084810/). That paper compared in vitro with in vivo requirements, not two media. The COG and KO annotation percentages, and the SEED category enrichments, have no direct counterpart in these candidates and so are novel here. The papers also give no causal explanation of why conserved genes are essential, so the hub's decision to stop at correlates is appropriate.

## Annotation correlates

In Acinetobacter baylyi ADP1, essential genes are much richer in annotation than dispensable genes. The ADP1 database has TnSeq essentiality coverage of 58%. Of essential genes, 33% have COG (clusters of orthologous groups) assignments versus 5% of dispensable genes. Also, 92% of essential genes have KEGG ortholog (KO) assignments versus 53% of dispensable genes. The report calls this pattern expected, because essential genes tend to encode well-characterized housekeeping functions. It treats the ~8% of essential genes without KO as potential novel essential functions. [src: acinetobacter_adp1_explorer]

A related ADP1 result gives KO coverage of 59% for present dispensable genes versus 49% for missing dispensable genes. The 313 uncertain-class genes have 361 bp mean length, 42% annotation coverage and 31% core membership. The report reads this as gene fragments or pseudogenes rather than true essential genes. [src: adp1_deletion_phenotypes]

The Fitness Browser conservation analysis splits genes into categories that differ in enzyme and hypothetical content. [src: conservation_vs_fitness]

| Category | Genes | Enzymes | Hypothetical |
|---|---|---|---|
| Essential-core [src: conservation_vs_fitness] | 22,751 | 41.9% | 13.0% |
| Essential-auxiliary [src: conservation_vs_fitness] | 3,683 | 13.4% | 38.2% |
| Essential-unmapped [src: conservation_vs_fitness] | 1,259 | 18.2% | 44.7% |
| Non-essential [src: conservation_vs_fitness] | 124,744 | 21.5% | 24.5% |

Essential-core genes are the most enzyme-rich category and the best annotated, with 87% having known function. [src: conservation_vs_fitness] The discoveries digest restates the same figures for essential-core, essential-auxiliary and essential-unmapped genes. [src: discoveries] In a separate analysis, universally essential genes are only 8.2% hypothetical. Orphan essential genes are 58.7% hypothetical, the highest uncharacterized fraction of any category. [src: essential_genome]

### Functional categories

Essential-core genes are enriched in Protein Metabolism (+13.7 percentage points versus non-essential), Cofactors/Vitamins (+6.2%), Cell Wall (+3.9%) and Fatty Acid biosynthesis (+3.1%). They are depleted in Carbohydrates (-7.9%), Amino Acids (-5.6%) and Membrane Transport (-4.0%). The report describes these as functions that tend to be conditionally important rather than universally essential. [src: conservation_vs_fitness] The discoveries digest gives the same SEED values. The digest cites Rosconi et al. (2022), who found pan-genome composition influences essentiality in S. pneumoniae. [src: discoveries] See [[entities/seed-subsystems]].

## Core-pangenome membership

Essential genes are more often core, but the gap is modest. In ADP1, essential genes are more likely to be in the core pangenome. [src: acinetobacter_adp1_explorer] In the Fitness Browser analysis, essential genes are 86.1% core versus 81.2% for non-essential genes. The median odds ratio for essential genes being core is 1.56. [src: conservation_vs_fitness] A separate analysis reports 91.7% core for universally essential genes versus 80.7% for non-essential. It also finds that 71% of universally essential families are 100% core across all genomes in their species. [src: essential_genome]

The conservation hierarchy shows a gradient, and orphan essentials stand apart. [src: essential_genome]

| Class | % core | Genes |
|---|---|---|
| Universally essential [src: essential_genome] | 91.7% | 6,963 |
| Variably essential [src: essential_genome] | 88.9% | 90,844 |
| Never essential [src: essential_genome] | 81.7% | 47,140 |
| Orphan essential [src: essential_genome] | 49.5% | 4,683 |

Essentiality penetrance and core fraction have a weak positive correlation (rho=0.123, p=1.6e-17): families essential in more organisms tend to be slightly more core. Core fraction is 97.1% for families with >80% penetrance versus 92.8% for those with <20%. [src: essential_genome]

Essential-auxiliary genes are not simply noise. Their top subsystems are ribosomes, DNA replication, type 4 secretion and plasmid replication. The report suggests strain-specific variants of core machinery plus mobile genetic elements. Essential-unmapped genes are strain-specific essentials with no pangenome cluster match, and are the least characterized category. [src: conservation_vs_fitness] The digest identifies them as targets for functional discovery. [src: discoveries]

## Growth medium

Essentiality depends on the medium. In ADP1, 499 genes are essential on minimal media versus 346 on LB. The report attributes this to the additional biosynthetic burden of minimal media. The ADP1 database supplies TnSeq-based essentiality calls on both media, a data type unavailable elsewhere in the KBase Data Lakehouse. [src: acinetobacter_adp1_explorer] In FW300-N2E3, the report interprets pleiotropic amino acid biosynthesis genes as essential on any minimal medium, which it calls housekeeping fitness rather than substrate-specific metabolism. [src: fw300_metabolic_consistency]

## Tensions and caveats

- TnSeq essentiality is not deletion lethality. In ADP1, TnSeq at the optimal threshold catches only 7.9% (18/229) of knockout-essential genes. [src: adp1_triple_essentiality] The report argues that RB-TnSeq (random barcode transposon sequencing) captures different biology, because transposon insertion is not gene deletion. [src: adp1_triple_essentiality] It calls the original study's restriction to TnSeq-dispensable genes (n=478) limiting, because TnSeq misses most truly essential genes. [src: adp1_triple_essentiality] See [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality]].
- Dark essential genes can still be prioritized. Candidates score highest where detectable domains, widely conserved ortholog groups, conserved neighborhoods with annotated partners and CRISPRi (CRISPR interference) amenability converge. [src: functional_dark_matter] A separate notebook ranks 50 essential candidates amenable to CRISPRi knockdown. [src: functional_dark_matter] A broader tier of 1,603 truly dark genes (24.9%) has fitness, essentiality or module signal but no functional annotation. [src: truly_dark_genes]

## Open Directions

- Repeat the annotation-richness comparison (COG, KO) on the Fitness Browser organisms. This would test whether the ADP1 contrast of 33% versus 5% holds across species.
- Recompute the core-fraction gaps after excluding likely fragments and pseudogenes, as in the ADP1 uncertain class. This would show how much they dilute the essential-versus-dispensable contrast.
- Compare ADP1 essential genes on minimal and LB media for core membership and annotation. This would separate medium-dependent from universal essentials.
- Test whether the unannotated ADP1 essentials (~8% without KO) overlap the orphan and essential-unmapped classes. This would link the two novel-function candidate lists.
- Use knockout-essential calls rather than TnSeq calls to repeat the core-membership comparison. This would show whether TnSeq's low recall biases the odds ratio of 1.56.
