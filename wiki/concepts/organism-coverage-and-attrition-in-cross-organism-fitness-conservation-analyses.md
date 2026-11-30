---
type: "Concept"
description: "How duplicate strains, uneven organism and metal coverage, missing pangenome links, lack of dose normalization, identifier mismatches and absent essential genes limit which organisms and genes enter cross-organism fitness conservation estimates."
sources: ["summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/pitfalls.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Organism coverage and attrition in cross-organism fitness conservation analyses

Cross-organism fitness conservation estimates rest on a reduced set of organisms and genes. The metal atlas, for example, covers 22 of 31 metal-tested organisms (71%). [src: metal_fitness_atlas] Reports in this corpus show attrition from duplicate strains, missing pangenome links, identifier mismatches, uneven metal coverage and absent essential genes. The evidence is a set of caveats and counts from separate reports, not one pipeline. Two reports judge their specific exclusions unlikely to bias results because the excluded organisms are taxonomically diverse. [src: metal_fitness_atlas, metal_specificity] See [[entities/fitness-browser]] for the data source.

## Literature Context

The only candidate paper is a cross-species Tn-seq (transposon sequencing) study of cold shock adaptation in two mesophilic bacteria, Escherichia coli and Bacillus subtilis [PMID 41040150](https://pubmed.ncbi.nlm.nih.gov/41040150/). The authors monitored mutant fitness across the full course of the cold shock response and during sustained low-temperature growth. In B. subtilis they report a temporally structured program. Membrane fluidity and cell wall remodeling mattered most early, and post-transcriptional regulation mattered during late-stage recovery [PMID 41040150](https://pubmed.ncbi.nlm.nih.gov/41040150/). The cross-species comparison found both conserved and species-specific mechanisms. RNA metabolism and ribosome/translation regulators played broad roles, and RsmA and RsmH showed a conserved synergy in cold adaptation [PMID 41040150](https://pubmed.ncbi.nlm.nih.gov/41040150/). The evidence is an abstract only, covers two organisms, and concerns temperature rather than metals.

This paper is related to the corpus only in a general way. It also uses transposon-mutant fitness in more than one species to ask which determinants are conserved and which are lineage-specific. The corpus asks the same kind of question, but across 22 of 31 metal-tested organisms, with core-genome enrichment as the conservation measure. The abstract does not say how many organisms or genes were lost to filtering. It does not mention duplicate strains, missing pangenome links, identifier mismatches, dose normalization or essential genes. It therefore neither supports nor contradicts the corpus's attrition figures. These include the drop from 22 to 18 organisms after duplicate removal, the 7 of 31 organisms lost to locusId format mismatches, and the 40.7% gene attrition in the specificity analysis. They also include the single-organism coverage of several metals and the conservative bias from absent essential genes. The candidate paper does not address these findings.

The one point of contact is scale. The cold shock study compares only two species, so its conserved-versus-specific conclusions rest on a small organism set [PMID 41040150](https://pubmed.ncbi.nlm.nih.gov/41040150/). The corpus's own cautions about thin coverage are consistent with that limitation. Examples are cadmium (1 organism) and uranium (2 organisms), which show no significant core enrichment, a result the corpus attributes to limited coverage. The cold shock paper gives no evidence on whether broader sampling would change its conclusions. The corpus's open directions, which are fixing identifiers, controlling for phylogeny, normalizing dose and adding organisms, are not tested by this literature. A broader literature search would be needed to place them.

## Organism attrition by report

Several reports state that the analysis is limited to the 48 Fitness Browser organisms. [src: functional_dark_matter, metabolic_capability_dependency] The counts below come from separate analyses, not from successive filters in one pipeline.

- Metal atlas: 31 organisms had metal tests, and conservation analysis covers 22 of them (71%). [src: metal_fitness_atlas] Only 22 of 48 organisms have pangenome links, and 26 lack Fitness Browser–pangenome mappings. [src: metal_fitness_atlas] The 9 excluded organisms were Putida, Keio, SynE, Miya, Kang, BFirm, Cola, Ponti and Dino. [src: metal_fitness_atlas] The report considers systematic bias unlikely because they are taxonomically diverse. [src: metal_fitness_atlas] See [[concepts/linking-fitness-assay-genes-to-pangenome-clusters]].
- Duplicate strains: multiple *Pseudomonas fluorescens* strains inflate apparent cross-species conservation through phylogenetic non-independence. [src: metal_fitness_atlas] Removing 4 duplicate FW300 strains, and keeping pseudo3_N2E3, reduces the analysis from 22 to 18 organisms. [src: metal_fitness_atlas] Core enrichment stayed robust (OR=2.065, p=5.9e-141, versus OR=2.083, p=4.3e-162 with all organisms). The report concludes Pseudomonas overrepresentation does not drive it. [src: metal_fitness_atlas] See [[entities/pseudomonas-fluorescens-fw300-n2e3]].
- Conservation versus fitness: 34 organisms have ≥90% coverage, and 33 were used. Dyella79 was excluded for a locus tag mismatch. [src: conservation_vs_fitness]
- Antimicrobial resistance (AMR): 28 organisms have both AMR genes and fitness matrices, and 25 qualify for per-organism tests needing ≥5 AMR genes. [src: amr_fitness_cost] The 100% DIAMOND identity threshold for linking is conservative and may miss closely related alleles, which could undercount AMR fitness effects. [src: amr_pangenome_atlas]
- Cofitness: phylogenetic distance stratification was computed for 7 of 9 organisms, and most species lack genomes in the far stratum (>0.05 branch distance). [src: cofitness_coinheritance]
- Metal cross-resistance: metal fitness data were extracted for 28 organisms with ≥3 metals (119,561 genes). 30 were extracted and 2 were excluded for having <3 metals. [src: metal_cross_resistance]
- Counter-ion analysis: the overlap analysis included 19 of 25 organisms with NaCl (sodium chloride) data. [src: counter_ion_effects]
- GapMind pathway coverage limits one report to a pilot of 7 organisms, rather than the intended 45 with essential gene data. [src: essential_metabolome] See [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

## Taxonomic limits

The 48 Fitness Browser organisms are biased toward culturable Proteobacteria. Essentiality patterns in uncultured lineages, Actinobacteria and Firmicutes are underrepresented. [src: essential_genome] Untested organisms in the same species clade may also inflate apparent pathway conservation. [src: metabolic_capability_dependency] See [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]].

## Identifier mismatches

A silent join failure removed organisms from the metal specificity analysis. 7 of 31 metal-tested organisms (ANA3, Dino, Keio, MR1, Miya, PV4, SB2B) could not be processed, because their metal-important gene locusIds did not match the fitness matrix index format. Excluded organisms include the model organisms Keio (*E. coli*), MR1 (*Shewanella*) and ANA3. [src: metal_specificity]

The 24 organisms analyzed hold 7,609 of 12,838 metal-important gene records (59.3%). The report calls this 40.7% gene attrition and notes that excluded genes may differ in specificity. It also considers the excluded organisms taxonomically diverse and does not expect systematic bias. It proposes fixing the integer-versus-string mismatch to recover the remaining 40% of gene records. [src: metal_specificity]

The pitfalls digest describes a related failure. The type mismatch completely dropped DvH (495 metal-important genes) and Btheta (276 genes) without warning. The loop reported "SKIPPED (no fitness matrix or no non-metal experiments)" although the matrix existed. [src: pitfalls] In the essential-metal analysis, the same kind of mismatch silently excluded DvH. That showed 0% specificity for Mo, W, Se and Mn, misleadingly, against DvH's 608 non-metal experiments. [src: discoveries] The recommended fix is to convert both sides to strings and to check output organism counts against expected input. [src: pitfalls] See [[concepts/join-key-validity-and-identifier-format-mismatches]].

## Uneven metal coverage and dose

Metal coverage is uneven. Cobalt and nickel were tested in 27 organisms. Uranium, chromium, mercury, cadmium, selenium and manganese were tested in only 1–2, so rare-metal cross-species patterns reflect DvH and psRCH2 biology. Six USGS (United States Geological Survey) critical-mineral metals are tested in only 1–2 organisms. [src: metal_fitness_atlas] See [[concepts/metal-coverage-gaps-and-proposed-validation-experiments]].

- Manganese, cadmium, selenium, mercury, iron, molybdenum and tungsten were tested in only 1 organism (DvH) in the counter-ion report, so their overlap statistics have no cross-organism replication. [src: counter_ion_effects]
- Manganese: 1 organism (DvH), with 100% core enrichment (delta=+0.198). [src: metal_fitness_atlas]
- Tungsten: 1 organism (DvH), with delta=+0.145. [src: metal_fitness_atlas]
- Chromium: 2 organisms (DvH, psRCH2). [src: metal_fitness_atlas]
- Uranium: 2 organisms (DvH, psRCH2). [src: metal_fitness_atlas]
- Null results: cadmium (1 organism, delta=-0.010, p=0.92) and uranium (2 organisms, delta=+0.035, p=0.34) show no significant core enrichment, likely due to limited organism coverage. [src: metal_fitness_atlas] See [[entities/uranium]].

Dose is not normalized. Concentrations vary across organisms (nickel 0.01–2.0 mM), and fitness effects depend on concentration relative to each organism's tolerance threshold. [src: metal_fitness_atlas] Metal cross-resistance estimates may also be affected by differing concentrations. Organisms have 3 to 112 metal experiments, which affects the reliability of per-organism matrices. [src: metal_cross_resistance] The atlas report proposes normalizing fitness effects by metal concentration relative to MIC for fair cross-species comparison. It also proposes phylogenetic independent contrasts to control non-independence when comparing conservation across organisms. [src: metal_fitness_atlas]

Experiment number also distorts shared-stress results. *Synechococcus elongatus* (SynE) is an outlier at 88.6% shared stress (565/638 genes). It had 12 NaCl dose-response experiments spanning 0.5–250 mM, against 1–6 for other organisms. The n_sick >= 1 threshold is much easier to satisfy with 12 experiments. [src: counter_ion_effects] See [[entities/synechococcus-elongatus]].

## Genes that never enter: essentials and unlinked genes

Putatively essential genes lack transposon insertions and are absent from fitness data. The reports give ~14.3% of protein-coding genes, ~82% of them core. [src: counter_ion_effects, metal_fitness_atlas] This biases estimates toward core enrichment. The metal atlas therefore calls its observed core enrichment conservative. [src: metal_fitness_atlas] The metal specificity report says the true baseline core fraction is likely lower than 81%, so its deltas are conservative. [src: metal_specificity] The counter-ion report says exclusion affects the original and corrected conservation analyses equally. [src: counter_ion_effects]

Across 33 organisms, one report identified 27,693 putative essential genes, 18.6% of 148,826 protein-coding genes, ranging from 12.9% to 28.9% per organism. [src: conservation_vs_fitness] The AMR report found only 4.6% of AMR genes absent from fitness matrices, against a ~14% background rate from a different organism set. [src: amr_fitness_cost] See [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

Missing pangenome links also remove genes. 17,479 dark genes (31%) lack pangenome links and could not be assessed. An estimated ~2,841 of them may be truly dark, a 31% coverage gap in the prioritized list. [src: truly_dark_genes]

## Open Directions

- Re-run the metal specificity analysis after fixing the locusId type mismatch for the 7 excluded organisms. Compare specificity profiles of recovered and retained genes, to test whether attrition biased the results.
- Repeat core-enrichment tests with metal concentration normalized to MIC (minimum inhibitory concentration). This would show whether dose differences drive the cross-species differences.
- Apply phylogenetic independent contrasts alongside strain deduplication. This extends the 22-to-18 organism check.
- Test the rare metals (manganese, chromium, uranium, tungsten) in at least 5 organisms each. This would settle whether the DvH and psRCH2 patterns hold more widely.
- Link the 26 unlinked organisms to pangenomes, perhaps with a looser identity threshold than 100%. Then test whether the conservative threshold undercounts effects.
- Cap or standardize experiment numbers per organism, as the SynE outlier suggests. Then recompute shared-stress fractions.
