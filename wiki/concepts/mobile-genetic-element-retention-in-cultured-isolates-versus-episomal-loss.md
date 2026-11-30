---
type: "Concept"
description: "Whether cultivation depletes mobile genetic elements and conjugation machinery, and whether genomic sequencing of isolates captures episomal elements; stops at conjugation and metal-resistance markers."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Mobile genetic element retention in cultured isolates versus episomal loss

This page covers whether cultivation depletes mobile genetic elements and conjugation machinery, and whether genomic sequencing of isolates captures episomal elements. It stops at conjugation and metal-resistance markers.

The direct evidence is one report, oak_ridge_cultivation_gap. It contradicts the simple depletion prediction for genomically encoded markers. Its episomal-loss explanation is a hypothesis that it has not tested. [src: oak_ridge_cultivation_gap] See also [[concepts/cultivation-bias-in-genome-collections-versus-uncultivated-lineages]].

## Conjugation and metal-resistance markers in cultured isolates

In the Oak Ridge comparison of cultured isolates with subsurface metagenome assembled genomes (MAGs), the conjugation markers virB4 and virD4 were predicted to be depleted through plasmid loss during cultivation. They were instead enriched in cultured genomes (log2 +2.8 to +3.3). The summary table gives conjugation/MGE as 2 KOs (KEGG orthologs), with mean log2 ratio +3.08, cultured enrichment and 2/2 significant KOs. It marks this "No (predicted depleted)". [src: oak_ridge_cultivation_gap]

Metal-resistance markers behaved the same way. All 4 KOs were enriched in cultured genomes (log2 +1.5 to +5.9). The arsC marker was present in 89% of cultured genomes versus 14% of MAGs. The table gives a mean log2 ratio of +3.33 and 4/4 significant KOs, and calls the match to predictions only partial, because the enrichment is genomic. [src: oak_ridge_cultivation_gap] For the gene family, see [[entities/arsenic-resistance-ars-genes]].

The report states that this contradicts the prediction drawn from Goff et al. (2024). That study found mobile genetic elements (MGE) from the contaminated Oak Ridge subsurface enriched in heavy-metal-resistance gene clusters, which suggests MGE-borne adaptation. [src: oak_ridge_cultivation_gap]

## Episomal loss as an explanation

The report hypothesizes that its result reflects genomically integrated conjugation machinery retained by isolates, set against episomal MGEs lost during cultivation. It cites Kothari et al. (2019), who observed large circular plasmids in Oak Ridge Field Research Center (ORFRC) plasmidomes, as consistent with this. It also suggests that the Goff et al. depletion prediction may apply only to episomal elements that whole-genome sequencing misses in either cohort. The report proposes comparing plasmid-borne and prophage-borne accessory content between cohorts, using the pangenome's bakta annotations. [src: oak_ridge_cultivation_gap] See also [[entities/type-iv-secretion-system]].

## Related evidence from other reports

These reports address mobility more generally and do not test cultivation loss.

- In the antimicrobial resistance (AMR) pangenome atlas, known mobile AMR elements blaTEM, tet(C) and ant(2'')-Ia were 0% core, being fully accessory or singleton. [src: amr_pangenome_atlas]
- In the Fitness Browser (FB), AMR genes in predominantly environmental organisms look like well-integrated intrinsic resistance genes rather than recently acquired mobile elements. [src: amr_pangenome_atlas] The report cautions that the fitness cost of recently acquired mobile resistance in clinical pathogens may differ substantially. [src: amr_pangenome_atlas] See [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]].
- In the metal ecology report, NCBI mobile-element co-annotation was directionally consistent but non-significant between double-signal and control KOs (DS n = 13 vs ctrl n = 10; Mann-Whitney U (MWU) p = 0.062). [src: comprehensive_metal_ecology]
- In the plant microbiome report, Levy et al. (2018) is cited as finding plant-associated bacteria depleted in mobile elements. [src: plant_microbiome_ecotypes] The report's own genus-level mobilome enrichment appears to contradict Levy et al. and Bograd et al. [src: plant_microbiome_ecotypes] It hypothesizes a scale-dependent resolution. At genome level, plant-adapted strains may shed mobile elements. At genus level, accessory-element diversity across strains inflates the counts. [src: plant_microbiome_ecotypes]

## Tensions

- Cultivation-depletion prediction versus observation: Goff et al. (2024) motivates the prediction of MGE depletion in isolates, but virB4 and virD4 were enriched in cultured genomes. [src: oak_ridge_cultivation_gap]
- Genome scale versus genus scale: reports of fewer mobile elements in plant-associated genomes conflict with genus-level mobilome enrichment. [src: plant_microbiome_ecotypes] The report hypothesizes that scale explains the difference. [src: plant_microbiome_ecotypes]

## Limits of the evidence

The plant microbiome horizontal gene transfer (HGT) analysis uses transposase/integrase singletons and MGnify mobilome aggregates as proxies, not direct mobile-element annotations. [src: plant_microbiome_ecotypes] Catalog verification found that genomad_mobile_elements is not ingested in the KBase Data Lakehouse, so direct predictions are unavailable there. [src: gene_function_ecological_agora]

## Open Directions

- Run the bakta-based accessory comparison of plasmid- and prophage-borne content between cultured isolates and subsurface MAGs. It would test whether episomal MGE-borne metal resistance is specifically depleted.
- Add direct mobile-element predictions, such as geNomad, once they are ingested. They would replace the transposase/integrase proxies and show whether the genus-versus-genome mobilome signal is real.
- Compare plasmidome sequencing from ORFRC with isolate genomes from the same site. This would show which episomal elements cultivation or genome sequencing misses.
- Test whether virB4/virD4 enrichment in cultured genomes is chromosomal or plasmid-linked by checking contig context. That would check the integrated-machinery explanation.
