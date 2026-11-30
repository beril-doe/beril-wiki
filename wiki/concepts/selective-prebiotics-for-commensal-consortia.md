---
type: "Concept"
description: "Whether any substrate favours commensals over a pathogen, from assay selectivity and genomic pathway comparison; stops at validation experiments yet to be run."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md"]
---
# Selective prebiotics for commensal consortia

Whether any substrate favours commensals over a pathogen has two answers in the cf_formulation_design report. Growth assays on tested substrates found no selective prebiotic. A genomic pathway comparison then proposed sugar alcohols and pentoses as candidates, but these predictions are not yet validated by growth experiments. [src: cf_formulation_design]

## Assay selectivity: no selective substrate among those tested

The report computed selectivity as commensal mean optical density (OD) divided by [[entities/pseudomonas-aeruginosa-pa14|Pseudomonas aeruginosa PA14]] OD for all 20 tested substrates. PA14 outgrew the average commensal on every tested substrate. The most selective substrates (cysteine, threonine, methionine) had ratios of only 0.77–0.96. The report found no amino acid or simple sugar where commensals had a clear growth advantage. It concluded that, among the 22 tested substrates, no selective prebiotic exists. It called the complete absence of selective amino acid prebiotics a key surprise, because PA14 is too metabolically versatile on amino acids. This null result motivated a genomic search for untested substrates. [src: cf_formulation_design]

## Genomic pathway comparison

[[entities/gapmind|GapMind]] predicts pathway completeness for ~80 carbon and amino acid pathways, many not among the 22 tested substrates. The report compared completeness between its 5 core commensals and *P. aeruginosa* across the pangenome. It identified xylitol, myoinositol, arabinose and xylose as candidate prebiotics that commensals can metabolize but PA14 cannot. More broadly, it found six pathways complete in at least one commensal but absent in PA14. Each is carried by only 1–2 of the 5 core species, so these are species-specific capabilities, not consortium-wide ones. [src: cf_formulation_design] The discoveries digest restates the six-carbon-source result. [src: discoveries]

| Substrate | PA completeness | Commensal carriage | Selectivity |
|---|---|---|---|
| Myoinositol | 0% | R. dentocariosa (100%) | 1.00 [src: cf_formulation_design] |
| Xylitol | 0% | S. salivarius (98%), G. sanguinis (100%) | 1.00 [src: cf_formulation_design] |
| Xylose | 0% | N. mucosa (100%), G. sanguinis (100%) | 1.00 [src: cf_formulation_design] |
| Arabinose | 0% | N. mucosa (100%), G. sanguinis (100%) | 1.00 [src: cf_formulation_design] |
| Fucose | 1% | N. mucosa (100%), G. sanguinis (100%) | 0.99 [src: cf_formulation_design] |
| Rhamnose | 1% | N. mucosa (100%), G. sanguinis (100%) | 0.99 [src: cf_formulation_design] |

Patient metatranscriptomics gave related evidence. 47 KEGG pathways had a >2× commensal-to-PA expression ratio in vivo. They were dominated by PTS sugar transport systems (maltose, trehalose, N-acetylmuramic acid) expressed exclusively by commensals. [src: cf_formulation_design, discoveries] These pathways are not the six candidate substrates. The report states the candidates as strong. It frames sugar alcohols as feeding commensals on substrates PA14 cannot access, unlike amino acid supplementation, which competes on PA14's substrates. [src: cf_formulation_design]

The report also lists practical points. The substrates are described as commercially available and FDA-GRAS. Xylitol is already used in CF airway products. [src: cf_formulation_design, discoveries] The report describes xylitol as already FDA-approved for CF airway use, with mucolytic/antimicrobial properties, which makes it a dual-purpose prebiotic opportunity. It identifies xylitol as a selective prebiotic and supports that with clinical evidence. It cites Durairaj et al. (2007) for the safety of inhaled xylitol in CF patients. It cites Singh et al. (2020) for a randomized controlled trial of aerosolized hypertonic xylitol versus saline during CF exacerbations. It says these studies establish the delivery route and safety profile its strategy would use. [src: cf_formulation_design] See [[entities/xylitol]].

## Pairing and cocktails

Because carriage is species-specific, the report proposes pairing xylitol with *S. salivarius* (the top inhibitor). It proposes pairing xylose, arabinose and fucose with *N. mucosa* (the engraftment anchor) and *G. sanguinis*. It hypothesizes that a multi-prebiotic cocktail targeting different formulation members may work better than a single prebiotic. It further hypothesizes that such prebiotics could give the consortium a biomass advantage before competition begins. [src: cf_formulation_design] See [[entities/streptococcus-salivarius]] and [[entities/rothia-dentocariosa]].

## Proposed validation

The report proposes testing the 5 core formulation species plus PA14 on xylitol, myoinositol, xylose, arabinose, fucose and rhamnose as sole carbon sources. It expects commensals to grow and PA14 not to, with selectivity ratios >10 versus <1 for all tested amino acids. It also proposes chronic PA14 lung infection mouse tests of k=2 (*R. dentocariosa* + *N. mucosa*), k=3 (*M. luteus* + *N. mucosa* + *S. salivarius*) and k=5 formulations, with and without xylitol + xylose. The prebiotic arm pairs xylitol with *S. salivarius* and xylose with *N. mucosa*. [src: cf_formulation_design]

## Caveats

The 100%-versus-0% genomic prediction is described as strong but needing experimental validation. The report asserts that the candidates are genomically complete in formulation species, absent from PA14's metabolic repertoire, and actively transported by commensals in patient airways. The cited metatranscriptomic result concerns PTS transport of maltose, trehalose and N-acetylmuramic acid, not the candidate substrates. The growth assays that found no selective substrate covered tested substrates, and the genomic extension was run to search for untested ones. The report proposes growth tests of these sugar alcohols and pentoses as a future experiment. [src: cf_formulation_design] A related caution from a separate report on IBD phage targeting: depleting pathobionts may incidentally remove anti-inflammatory commensals through loss of substrate, and the report proposed a per-target ecological-cost annotation. That report also offers a cross-feeding interpretation, in which pathobiont-produced substrates support butyrate-producing commensals. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

## Open Directions

- Run the proposed sole-carbon-source growth test of the five core species and PA14 on the six candidate substrates. This tests the genomic prediction directly.
- Compare measured selectivity ratios with the expectation of >10 for sugar alcohols, against <1 for tested amino acids.
- Run the k=2, k=3 and k=5 mouse arms with and without xylitol plus xylose, pairing xylitol with *S. salivarius* and xylose with *N. mucosa*.
- Test single prebiotics against a multi-prebiotic cocktail to check the species-specificity hypothesis.
- Check in mixed culture whether commensal use of these substrates also feeds PA14. This would address the cross-feeding concern.
