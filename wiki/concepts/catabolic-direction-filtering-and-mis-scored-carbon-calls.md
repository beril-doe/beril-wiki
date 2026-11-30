---
type: "Concept"
description: "Covers how reaction-direction and carbon-versus-nitrogen filters, signature completeness and certainty scoring decide which compounds count as callable, and the errors they introduce."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md"]
---
# Catabolic-direction filtering and mis-scored carbon calls

Reaction-direction filters decide which compounds count as callable in the ENIGMA carbon census, and they can mis-score a call. The census report documents a nitrogen-pathway reaction scored as carbon catabolism and a certainty metric that cannot be compared across compounds. [src: enigma_carbon_census_1] Other reports add related caveats about mapping and scoring errors. Most evidence is single-project.

## The catabolic-direction filter defines what is callable

All callable evidence in the census is catabolic-direction by construction of the NB03 filter. It yields 846 Tier-2 pathway genome-compound calls and 102 Tier-3 signature genome-compound calls. Biosynthetic-only signatures are excluded and land in the dark set. The callable/dark boundary and the dark fraction therefore depend on this choice, and a different filter would move them. [src: enigma_carbon_census_1] See [[concepts/resource-darkness-of-compound-catabolism]].

The 8 `enigma_isolate_call` callables rest on a genome-prevalence-<10% signature-reaction filter. It keeps a reaction only if it is catabolic for the compound, by KEGG degradation map membership or a 3-reaction curated allowlist. The 9th callable, lauric acid, rests on an independent measured-fitness basis and is not subject to this filter. [src: enigma_carbon_census_1] See [[concepts/measured-fitness-as-independent-evidence-of-carbon-utilization]].

## Xanthine: a carbon-versus-nitrogen mis-score

Xanthine was mis-scored as carbon-callable. Its allowlisted reaction R02107 (xanthine to urate, xanthine oxidase) belongs to the purine pathway, which is nitrogen acquisition and not carbon catabolism. The report therefore treats the carbon-callable set as effectively 8 of the 9 callable compounds. [src: enigma_carbon_census_1]

The report notes that a bacterial carbon route for purines exists. It is a distinct anaerobic gene cluster that the project does not score. The NB03 carbon allowlist has since been corrected to exclude R02107. The committed tables still list xanthine because they predate the fix and were not regenerated. Rerunning NB03→NB04→NB08 would drop it. [src: enigma_carbon_census_1]

## Signature completeness and certainty are not comparable across compounds

`sig_completeness` is the fraction of each compound's own signature reactions that a genome carries. A single-reaction signature scores 1.0 ("high") for any carrier. Terephthalic acid has 1 required reaction, so any carrier scores 1.0. Phthalic acid has a 3-reaction signature and cannot score this way. The "34 all high-certainty" result for terephthalic acid is therefore a single-reaction-signature artifact and not a strength. The report calls the "terephthalic 34/34 high" headline the weakest completeness call. It recommends reading certainty as the raw `n_sig_carried / n_required` in `phylo_utilizer_map.tsv`. [src: enigma_carbon_census_1]

## Related mis-scoring risks in other reports

These results are from separate projects and bear on the same theme.

- Mapping errors: the annotation-gap report mapped 109 Fitness Browser carbon source condition names to ModelSEED compound IDs by hand. Errors in that mapping would produce spurious false negatives. [src: annotation_gap_discovery] See [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches]].
- Incomplete genomes: the QC-filtered MAG cohort has mean completeness 78.7%. Some KOs scored as absent may lie in the missing 20% of the genome. [src: oak_ridge_cultivation_gap] See [[concepts/genome-type-and-sampling-bias-in-metagenome-assembled-genome-surveys]].
- Proxy scores: GapMind trp and tyr completeness scores both proxy overall metabolic pathway completeness. Isolating specific biochemical coupling would need control for genome size or total pathway count. [src: pgp_pangenome_ecology] See [[entities/gapmind]].
- Confident model errors: filtering full-corpus growth predictions to |p − 0.5| > 0.25 isolates 1,276 high-confidence errors. These are cases where the model commits to a wrong answer, not borderline calls. [src: genotype_to_phenotype_enigma] They concentrate in genus × condition-class cells. Methylobacterium on amino acids [src: genotype_to_phenotype_enigma], Sphingomonas on other carbon sources [src: genotype_to_phenotype_enigma] and Microbacterium on nucleosides [src: genotype_to_phenotype_enigma] all show elevated confident-error rates. See [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data]].

## Open Directions

- Regenerate the ENIGMA census tables by rerunning NB03→NB04→NB08 with R02107 removed. This would confirm the carbon-callable set of 8 and show how the dark fraction shifts.
- Recompute certainty as raw `n_sig_carried / n_required` for every compound. This would show how many "high" calls rest on one-reaction signatures.
- Rerun the census under alternative direction filters, for example one that admits biosynthetic-direction signatures. This would measure how far the callable/dark boundary depends on the filter.
- Audit the 109 hand-mapped carbon-source-to-compound ID pairs against an independent mapping. This would bound the false negatives that mapping errors cause.
- Check whether the Methylobacterium, Sphingomonas and Microbacterium confident-error cells reflect mis-scored or missing reaction directions. See [[entities/microbacterium]].
