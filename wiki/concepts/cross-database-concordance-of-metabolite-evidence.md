---
type: "Concept"
description: "How well exometabolomic, mutant-fitness, species-phenotype and pathway-prediction databases agree on the same metabolites, and how matching coverage, circularity and medium differences limit that comparison."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Cross-database concordance of metabolite evidence

Cross-database concordance asks whether exometabolomic, mutant-fitness, species-phenotype and pathway-prediction resources agree about the same metabolites. The main evidence is one organism, Pseudomonas FW300-N2E3, where tested metabolites agree well but only a minority could be tested at all. [src: fw300_metabolic_consistency] Matching coverage, structural overlap between databases and medium differences limit how far that agreement generalizes.

## Single-organism concordance in FW300-N2E3

Of 58 metabolites produced or increased by FW300-N2E3 in Web of Microbes (WoM), 21 could be cross-referenced against at least one other database. Of these, 17/21 (81%) were fully concordant and 4/21 (19%) were partially concordant. None were fully discordant. The mean concordance score was 0.94. Across all 41 individual metabolite-database comparisons, 37 were concordant (90.2%). The report claims this is the first systematic single-organism analysis spanning exometabolomics, mutant fitness, species phenotypes and pathway predictions. It also says no published study had systematically compared WoM profiles with Fitness Browser fitness data. It concludes that such integration is feasible and biologically meaningful. [src: fw300_metabolic_consistency]

Three metabolites were concordant across all four databases. The report treats them as the gold standard, because the organism produces and grows on them, the species uses them, and the pathway is computationally complete. [src: fw300_metabolic_consistency]
- Malate: Increased; Fitness Browser growth (92 genes); BacDive utilized (49/49, 100%); GapMind complete. [src: fw300_metabolic_consistency]
- Arginine: Increased; growth (270 genes); utilized (40/48, 83%); complete. [src: fw300_metabolic_consistency]
- Valine: Emerged; growth (160 genes); utilized (1/1); complete. [src: fw300_metabolic_consistency]

A separate curated matching reports 19 WoM metabolites tested as carbon or nitrogen sources in Fitness Browser for this strain. Of these, 5 are de novo products and 14 are amplified. [src: webofmicrobes_explorer]

## How much the 94% shows

The report calls the 94% concordance largely structural. Fitness Browser (21/21 = 100%) and GapMind (13/13 = 100%) are invariably concordant with WoM production. BacDive is the only variable component, with 3/7 = 43% of matched metabolites utilized. A binomial test found this was not significantly different from the *P. fluorescens* baseline of 22/80 = 27.5% (p = 0.40), so the metabolites FW300-N2E3 produces are used at a rate consistent with the species norm. The report also says results are robust where data exist, but the untested 64% may hold further discordances. [src: fw300_metabolic_consistency]

## Matching coverage

Overlap is low, and low coverage limits every concordance figure. Starting from 58 WoM metabolites (27 Emerged, 31 Increased) [src: fw300_metabolic_consistency], the matches were:
- Fitness Browser carbon/nitrogen conditions: 28/58 (48%). [src: fw300_metabolic_consistency]
- BacDive *P. fluorescens* utilization: 8/58 (14%). [src: fw300_metabolic_consistency]
- GapMind pathway predictions: 13/58 (22%). [src: fw300_metabolic_consistency]

Manual curation produced the 28 WoM–Fitness Browser and 8 WoM–BacDive matches. The report proposes using InChIKey and CHEBI identifiers instead of name matching to expand the WoM–BacDive overlap beyond 8 metabolites. The remaining 37 metabolites (64%) were seen only in WoM. Only 21/58 (36%) could be tested, and only 3 had four-way coverage. Many WoM metabolites, such as N-acetylated amino acids and nucleotide derivatives, were not tested in the other resources. The report also blames nomenclature differences. [src: fw300_metabolic_consistency]

Of 31 mapped Fitness Browser conditions, 7 had no FW300-N2E3 experiments. These were 4-aminobutanoate, 5-oxo-proline, Betaine, Guanine, Nicotinamide, Sarcosine and trans-Aconitate. The downstream analysis uses only the 24 conditions with fitness data. Two Fitness Browser matches are approximate base-to-nucleoside mappings, Cytosine→Cytidine and Uracil→Uridine. Excluding them reduced testable metabolites from 21 to 19 and moved the mean concordance from 0.937 to 0.930. The report calls this negligible because both were already fully concordant. [src: fw300_metabolic_consistency]

The WoM–GapMind link is harder. GapMind pathway names are internal IDs without simple metabolite names, so linkage is blocked. Simple name matching failed. A pathway-to-metabolite lookup table would enable the link. The WoM–ModelSEED link is rated moderate. Definitive name-based links cover 26.8% of identified metabolites. A further 41.6% match by formula only, with an ambiguous expansion of about 8:1. [src: webofmicrobes_explorer] See [[concepts/compound-identifier-ambiguity-in-linking-metabolites-to-metabolic-models]].

### Coverage elsewhere in the corpus

Other reports show coverage limits for other resources.
- In the audit of 18,989 species, BacDive phenotype tables covered 32% (6,066 species). Fitness Browser bidirectional-best-hit (BBH) links covered 0.18% (35 species). [src: gene_function_ecological_agora]
- Metabolite-breadth coverage was 29,784 BacDive strains, with 16,454 matched strains and 3,930 species with a metal score. [src: bacdive_phenotype_metal_tolerance]
- No lanthanide or methanol coverage was found in BacDive metabolite_utilization. [src: lanthanide_methylotrophy_atlas]
- ADP1 mutant growth fitness covers 8 carbon sources (39%). [src: acinetobacter_adp1_explorer] Flux balance analysis (FBA) data are sparsest, at 15% of genes, which limits concordance analysis to 866 genes. [src: acinetobacter_adp1_explorer]
- Fitness data for 48 organisms are a small fraction of the 293,000 genomes with pathway predictions, so results may not generalize across taxa. [src: metabolic_capability_dependency]
- In ENIGMA condition alignment, 5 compounds appear in all 4 datasets (cytidine, glycine, inosine, thymidine, uridine). [src: genotype_to_phenotype_enigma] 30 conditions are shared by 3 datasets [src: genotype_to_phenotype_enigma], and 107 by 2 datasets. [src: genotype_to_phenotype_enigma] The alignment is string-based, giving 42 molecular matches. The report suggests ChEBI-ID canonicalization would likely expand this to 60-80. [src: genotype_to_phenotype_enigma]
- PaperBLAST has 129,823 VIMSS cross-references to the Fitness Browser. [src: paperblast_explorer]

## Medium and annotation differences

WoM exometabolomics used R2A rich medium, whereas Fitness Browser used minimal medium with single carbon or nitrogen sources. Some WoM metabolites may therefore appear only on rich media. The report proposes comparing WoM profiles across media to separate constitutive from medium-dependent metabolites. [src: fw300_metabolic_consistency] Annotation pipelines differ too. PROTECT genomes (GenomeDepot) and pangenome genomes (bakta/eggNOG) make gene names unreliable for cross-database comparison. [src: cf_formulation_design] In a different setting, cross-cohort metabolite differential abundance was dominated by batch effects (primary bile acids 57% concordant, secondary 40%). The report prefers within-cohort paired sample-level correlations. [src: ibd_phage_targeting]

## Tensions

- The headline concordance of 0.94 and 81% fully concordant [src: fw300_metabolic_consistency] sits beside the report's qualifications that it is largely structural [src: fw300_metabolic_consistency] and rests on a testable fraction of 36%. [src: fw300_metabolic_consistency] These are qualifications of the same result, not conflicting results.

## Open Directions

- Replace name matching with InChIKey and CHEBI identifiers to extend WoM–BacDive overlap beyond 8 metabolites. The same step could extend ENIGMA alignment beyond 42 matches. This targets the nomenclature gap.
- Build the GapMind pathway-to-substrate/product lookup table and rerun WoM–GapMind concordance.
- Compare WoM profiles across growth media, to address the R2A versus minimal-medium confound.
- Repeat the analysis for further organisms with WoM data, to test whether the single-organism result generalizes.
- Test the 37 WoM-only metabolites experimentally, to look for the discordances the matching cannot see.
