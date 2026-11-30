---
type: "Concept"
description: "Which metabolic functions isolate genome collections over- or under-represent versus metagenome-assembled genomes, including absent Patescibacteria; stops at genome-size and taxonomy confounds."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/phb_granule_ecology__REPORT.md"]
---
# Cultivation bias in genome collections versus uncultivated lineages

Isolate genome collections and metagenome-assembled genomes (MAGs) sample different parts of microbial diversity. One site-specific comparison, in [[summaries/oak_ridge_cultivation_gap__REPORT]], finds that cultured genomes carry more of most functions. The report says much of this gap reflects genome size and taxonomy, not selection by cultivation. The same report flags Wood-Ljungdahl carbon fixation and dissimilatory sulfite reduction as systematically underrepresented in the cultured collection. [src: oak_ridge_cultivation_gap] Other reports add caveats about missing lineages, but these are single-report statements and not independent tests of the same question.

## What cultured collections over-represent

The Oak Ridge comparison tested 10,845 KEGG orthologs (KOs) between 3,102 cultured ENIGMA Genome Depot isolates and 2,279 subsurface/groundwater MAGs. It found 8,482 (78.2%) with significant prevalence differences (Fisher's exact, Benjamini-Hochberg false discovery rate < 0.05). Of these, 7,669 KOs were enriched in cultured genomes and 813 were depleted. A further 6,387 KOs occurred only in the cultured collection and 554 only in MAGs. The median log2 ratio for shared KOs was +2.22. [src: oak_ridge_cultivation_gap]

Cultivation-favorable functions were strongly supported as enriched (H2). The report's hypothesis of depleted deep-subsurface functions (H1) was only partly supported. [src: oak_ridge_cultivation_gap]

- Aerobic respiration (coxABC): 3 KOs, mean log2 +7.29, all 3 significant, 91% prevalence in cultured genomes. coxA and coxC were completely absent from MAGs. [src: oak_ridge_cultivation_gap]
- Motility/chemotaxis (fliC, cheA, cheW): 3 KOs, mean log2 +7.23, all 3 significant, 80% cultured prevalence. cheA and cheW were absent from all MAGs. [src: oak_ridge_cultivation_gap]
- Denitrification: 6 KOs, mean log2 +2.05, 6/6 significant, all enriched (log2 +1.5 to +3.0), narGH strongest. [src: oak_ridge_cultivation_gap]
- Metal resistance: 4 KOs, mean log2 +3.33, 4/4 significant, all enriched (log2 +1.5 to +5.9). arsC occurred in 89% of cultured genomes versus 14% of MAGs. [src: oak_ridge_cultivation_gap] See also [[entities/arsenic-resistance-ars-genes]].
- N-fixation: 3 KOs, mean log2 +1.56, mixed enrichment, 2/3 significant. [src: oak_ridge_cultivation_gap]

## What cultured collections under-represent

The depleted functions are the informative gaps. The report says the 813 MAG-enriched KOs are functions that subsurface organisms carry despite smaller genomes. It names the Wood-Ljungdahl pathway components as the main example. See [[entities/wood-ljungdahl-pathway]]. Its practical advice is that researchers using ENIGMA's cultured collection for subsurface metabolic characterization should expect Wood-Ljungdahl carbon fixation and dissimilatory sulfite reduction to be systematically underrepresented. [src: oak_ridge_cultivation_gap]

- Wood-Ljungdahl: 4 of 5 marker KOs were significantly depleted in cultured genomes (mean log2 ratio -1.58). [src: oak_ridge_cultivation_gap] The CO dehydrogenase/acetyl-CoA synthase KOs (K00194, K00197, K00198) were 3.5-3.8 log2 depleted. The report calls this consistent with a hallmark of uncultivated deep-subsurface lineages. [src: oak_ridge_cultivation_gap]
- Sulfate reduction is mixed (mean log2 +0.79). dsrAB (K11180, K11181) were 3.0-3.1 log2 depleted in cultured genomes. aprAB (K00394) showed no significant difference. sat/PAPSS (K00395, K00958) were cultured-enriched. [src: oak_ridge_cultivation_gap] The report suggests the two subsystems have different taxonomic distributions. [src: oak_ridge_cultivation_gap] See [[entities/dissimilatory-sulfate-reduction-pathway]].
- Methanogenesis (mcrABG) was too rare to give a signal. It occurred in only 3 cultured genomes (0.1%) and zero MAGs; the category had mean log2 +0.98 and 0/3 significant KOs. [src: oak_ridge_cultivation_gap]
- The 554 MAG-only KOs are described as the most extreme cultivation gap, undetectable by cultured-isolate genomics at this site. [src: oak_ridge_cultivation_gap] A long tail of poorly characterized MAG-enriched KOs may represent novel subsurface metabolisms. [src: oak_ridge_cultivation_gap] The report hypothesizes that these KOs likely include Patescibacteria-specific functions worth investigating for novel metabolisms. [src: oak_ridge_cultivation_gap] It proposes cross-referencing them with the horizontal-transfer analysis of Gios et al. (2025) to see which were horizontally acquired. [src: oak_ridge_cultivation_gap]

## Absent Patescibacteria

Patescibacteria (Candidate Phyla Radiation, CPR) made up about 40% of the 2,279 MAGs. The report identifies this ~40% in subsurface MAGs versus near-zero in cultured collections as the single largest taxonomic bias in cultivation-based subsurface genomics. It describes them as having ultra-small genomes (typically 0.5-1.5 Mbp), reduced metabolic capacity and probable obligate symbiotic lifestyles. It regards their near-complete absence from the cultured collection as expected, because host dependence and metabolic complementation resist standard cultivation. [src: oak_ridge_cultivation_gap] See [[entities/patescibacteria]].

A separate report on polyhydroxybutyrate (PHB) finds the same lineage at the low end of a different trait. Patescibacteria has near-zero PHB prevalence at 0.4% (4/981), which that report describes as consistent with reduced genomes and limited metabolic capacity. [src: phb_granule_ecology]

A second report finds a similar gap in a different cohort. The cultured clay cohort essentially lacks CPR/DPANN episymbionts and rock-attached Geobacter/Geothrix lineages. That report says MAG-augmented work is necessary to test whether the genuine clay-confined community matches literature predictions. It proposes ingesting deep-subsurface MAGs from Mont Terri, Olkiluoto, MX-80 bentonite and Oak Ridge to test whether self-sufficiency emerges with rock-attached and uncultivated lineages. [src: clay_confined_subsurface] The Alm-signal report attributes part of its dilution to moving from 207 mostly cultivated genomes to 18,989 species representatives that include DPANN, CPR and weakly annotated lineages. In a pilot, antimicrobial resistance (AMR) alone failed the 80% coverage threshold, at 68.8%. The report calls this biologically expected for environmental and uncultivated lineages. [src: gene_function_ecological_agora]

Other reports raise related but distinct caveats. BacDive covers culturable, described strains, and metal-tolerant extremophiles may be under-represented. [src: bacdive_metal_validation] The ENIGMA subsurface field isolates occupy niches underrepresented in the NCBI genome collection. [src: genotype_to_phenotype_enigma] Literature cited in the Oak Ridge report supports the picture: cell-size fractionation of deep groundwater enriches Patescibacteria, Nanobdellota and Omnitrophota. Patescibacteria assemblages along a subterranean estuary show high taxonomic novelty. [src: oak_ridge_cultivation_gap]

## Genome-size and taxonomy confounds

This is where the page stops. The report says the cultured collection genuinely does not sample CPR. It also says most of the 7,669 "enriched" KOs are not selected for by cultivation, but are present in larger genomes that happen to be cultivable. It attributes the median MAG genome size of 1.5 Mbp to CPR dominance. It predicts that excluding Patescibacteria would leave MAGs with substantially more KOs per genome and narrow the apparent gap. [src: oak_ridge_cultivation_gap] Genome size is a confound in the PHB report too: PHB+ species have 1.9 Mbp larger genomes on average, and genome size largely explains the PHB–niche breadth association (H1b). [src: phb_granule_ecology] Details are in [[concepts/genome-size-and-taxonomic-composition-confounding-of-cultured-versus-mag-functional-comparisons]].

Gios et al. (2025), as cited, found that horizontal gene transfer shapes Patescibacteria metabolism, with up to 13% of genome content attributed to it. [src: oak_ridge_cultivation_gap] The comprehensive_metal_ecology report cites the same work as showing per-Mb transfer rates independent of genome size (1.1 HT genes/Mb). [src: comprehensive_metal_ecology] Chaudhari et al. (2024), as cited, showed smaller genomes and more pseudogenes in groundwater Parcubacteria than in their soil relatives. [src: oak_ridge_cultivation_gap]

The report presents its comparison as the first quantitative per-function cultivation-coverage analysis for a well-characterized subsurface system. [src: oak_ridge_cultivation_gap]

## Open Directions

- Re-run the cultured-versus-MAG KO comparison with Patescibacteria excluded, or stratified by genome size. This would test the prediction that the gap narrows and show which depletions, such as Wood-Ljungdahl, persist.
- Cross-reference the 554 MAG-only KOs with the horizontal-transfer analysis of Gios et al. (2025). This would show which of them were acquired horizontally.
- Ingest deep-subsurface MAGs from Mont Terri, Olkiluoto, MX-80 bentonite and Oak Ridge into the pangenome and re-run the clay cohort's H1/H2/H3 framework. This would test whether self-sufficiency appears once rock-attached and uncultivated lineages are present.
- Split the sulfate-reduction result by taxonomy. This would test the suggestion that dsrAB and sat/PAPSS sit in different lineages.
