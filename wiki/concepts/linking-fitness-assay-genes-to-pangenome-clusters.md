---
type: "Concept"
description: "Coverage, mapping quality and exclusions when linking genes from a fitness library collection to pangenome species clusters by protein search, and how clade size limits core/auxiliary discrimination."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/cofitness_coinheritance__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/pitfalls.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Linking fitness-assay genes to pangenome clusters

This page is about linking genes from a fitness library collection to pangenome species clusters by protein search. The main link table maps 177,863 gene-to-cluster links across 44 of 48 FB (Fitness Browser) organisms. [src: conservation_vs_fitness] Later projects reuse it, and the caveats come from direct counts in the building project and from the downstream reports.

## The link table and its coverage

The main link table maps FB genes to pangenome clusters. The project that built it mapped 44 of 48 FB organisms to pangenome species clades. It produced 177,863 gene-to-cluster links at 100.0% median protein identity and 94.2% median gene coverage. Of the linked genes, 145,821 are core (82.0%) and 32,042 are auxiliary (18.0%), including 7,574 singletons, which are a subset of auxiliary genes. [src: conservation_vs_fitness] Later reports use a link table named fb_pangenome_link.tsv, listed under conservation_vs_fitness. [src: amr_fitness_cost, cofitness_coinheritance, core_gene_tradeoffs, essential_genome, fitness_effects_conservation] For example, the cofitness work maps cofit pairs to cluster pairs through it and computes phi from binary genome-by-cluster presence vectors. [src: cofitness_coinheritance] The dark-gene analysis finds that 39,532 of 57,011 dark genes (69.3%) have pangenome links through the conservation_vs_fitness project. [src: functional_dark_matter]

## Exclusions and attrition

Organism loss happens at several steps. Four FB organisms (Cola, Kang, Magneto, SB2B) did not match because their species had too few genomes in GTDB for pangenome construction. Of the mapped organisms, 34 have at least 90% coverage, and 33 were used downstream. Dyella79 was dropped because of a locus-tag mismatch. Phase 2 excluded 10 organisms with under 90% DIAMOND coverage, which reduces taxonomic breadth. [src: conservation_vs_fitness] See [[concepts/organism-coverage-and-attrition-in-cross-organism-fitness-conservation-analyses]] for the wider pattern.

Escherichia coli is a special case. Its main clade was absent from the pangenome because it has too many genomes, and Keio (E. coli BW25113) mapped to the small s__Escherichia_coli_E clade at only 26.1% coverage. [src: conservation_vs_fitness]

Downstream reports inherit these gaps:
- The metal atlas can run conservation analysis on only 22 of 48 organisms, because 26 lack FB-pangenome mappings. [src: metal_fitness_atlas] That is 22 of 31 metal-tested organisms (71%). [src: metal_fitness_atlas]
- The 9 excluded metal-tested organisms are Putida, Keio, SynE, Miya, Kang, BFirm, Cola, Ponti and Dino. [src: metal_fitness_atlas] The report judges systematic bias unlikely because they are taxonomically diverse. [src: metal_fitness_atlas]
- In the dark-gene work, 17,479 dark genes (31%) lack pangenome links and could not be assessed with bakta, which leaves a 31% coverage gap in the prioritized list. About 2,841 of them may be truly dark. [src: truly_dark_genes]
- The prophage and AMR (antimicrobial resistance) report says the FB covers only 48 model organisms with RB-TnSeq (random barcode transposon sequencing) data, which overlap poorly with the GTDB pangenome species it analyzed. It could not test its fitness-cost hypothesis H3 for that reason. [src: prophage_amr_comobilization]

## Identifier mismatch: Dyella79

The Dyella79 failure came from locus tags. The FB aaseqs download uses RefSeq-style tags such as ABZR86_RS* for some organisms, whereas the FB gene table uses original annotation tags such as N515DRAFT_*. [src: discoveries, pitfalls] Joining DIAMOND hits from aaseqs to the gene table can then silently give zero matches. Dyella79 had 0% overlap, while other organisms had over 94%. [src: pitfalls] The result was a 0% join rate and exclusion from Phase 2. [src: conservation_vs_fitness] Only 1 of 34 organisms was affected, but any pipeline joining aaseqs-derived data to gene-table data should check locus-tag consistency. [src: discoveries] See [[concepts/join-key-validity-and-identifier-format-mismatches]].

A related name-based pitfall is documented for ENIGMA strains: it affects any project linking ENIGMA strains to the pangenome by name. [src: genotype_to_phenotype_enigma]

## Identity thresholds

Thresholds trade missed links against paralog confusion. The 100% identity threshold avoids paralog confusion but may undercount fitness effects of closely related variants, such as alleles differing by a single synonymous substitution. The AMR atlas used this threshold. It found 178 AMR genes across 37 FB organisms, with 29,386 fitness measurements. That report calls the threshold conservative and notes that closely related allelic variants may be missed. [src: amr_pangenome_atlas] Other reports used a 90% identity DIAMOND threshold. They caution that it may miss rapidly evolving genes [src: core_gene_tradeoffs] or recently acquired genes with low sequence similarity. [src: costly_dispensable_genes] The reports state these as caveats and do not measure how many genes are missed. See [[entities/diamond]].

## Clade size and core/auxiliary calls

Few genomes make core calls imprecise. Clades with only 2 genomes have trivially high core fractions, because a gene in both genomes counts as 100% core. [src: conservation_vs_fitness] Most FB species have few genomes in GTDB (median 9, range 2–399), so the ≥95% prevalence threshold for core is imprecise. With 2–9 genomes, a gene present in all 9 is labeled core but could be accessory at larger sampling depth. The AMR fitness-cost report therefore warns that its core-versus-accessory null result should be read cautiously for species with fewer than 20 genomes. [src: amr_fitness_cost] A similar resolution caveat applies to the species-level Acinetobacter baylyi pangenome used in the ADP1 deletion analysis, which may resolve less than a population-level analysis would. [src: adp1_deletion_phenotypes] For baseline genes in organisms with links, the pooled core fraction is 79.8% (73,957/92,650) and the organism-mean core fraction is 81.1%. [src: metal_specificity]

One report supplies per-family conservation metrics for 16,758 families with links. [src: essential_genome]

## Open Directions

- Rerun the AMR and conservation links at a looser identity threshold (for example 90%), with a paralog filter. Compare the number of linked genes and AMR fitness measurements, to size the undercounting from the 100% threshold.
- Repeat the core versus accessory tests with FB species stratified by genome count (under 20 versus 20 or more). This would show whether the null result holds where core calls are more reliable.
- Fix the Dyella79 locus-tag mapping, for example through a tag crosswalk, and add it back to Phase 2. This would test whether one organism changes the downstream results.
- Check whether the 4 unmatched organisms and the 10 low-coverage organisms differ taxonomically from the retained set. That would test the claim that exclusion causes no systematic bias.
- Add a link route for the 17,479 unlinked dark genes, such as relaxed-identity search. This would shrink the 31% coverage gap.
