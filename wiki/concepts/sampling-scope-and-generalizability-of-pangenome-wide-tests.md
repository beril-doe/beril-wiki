---
type: "Concept"
description: "How species selection, phylum coverage and functional-class coverage limit extrapolation of pangenome-wide copy-number results."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/cog_analysis__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Sampling scope and generalizability of pangenome-wide tests

This page collects the sampling caveats that individual reports attach to their pangenome-wide and organism-level results. Each report states its own limit on species, phylum or functional-class coverage, so the evidence here is a set of report-specific caveats. The most detailed account comes from the gene copy-number report. [src: gene_copy_number_variation] See also [[concepts/mechanisms-and-confounders-of-copy-number-variation-in-pangenomes]] and [[concepts/paralog-expansion-and-gene-copy-number-constraint]].

## Species selection

Several reports note that their organism sets lean toward Proteobacteria or well-studied taxa.

- The annotation-gap report has 12 of 14 organisms from Proteobacteria. [src: annotation_gap_discovery]
- The essential-metabolome sample is mostly Proteobacteria plus 1 Deltaproteobacterium. [src: essential_metabolome]
- The Fitness Browser covers 43 bacteria, primarily Proteobacteria. [src: fitness_effects_conservation] See [[entities/fitness-browser]].
- The copy-number report chose 24 species for 50–300-genome coverage, which oversamples clinically important and well-studied taxa. [src: gene_copy_number_variation]
- The DvH study uses a single organism, so its results may differ in organisms with larger accessory genomes. [src: field_vs_lab_fitness]
- The COG analysis uses 32 species, and a larger sample might reveal phylum-specific patterns. [src: cog_analysis]
- The pangenome openness analysis is limited to species with both pangenome statistics and ecotype results. [src: pangenome_openness]
- BacDive has few Bacillota and Bacteroidota contamination isolates because of a culture-collection bias toward Pseudomonadota. This limits power and is an alternative explanation for the phylum-specific results. [src: bacdive_metal_validation]
- Multi-genome coverage limited the targeted tests to 289 species across 10 Mycobacteriaceae genera and 185 species across 83 Cyanobacteriia genera. [src: gene_function_ecological_agora]

## Phylum coverage

Breadth across phyla is partial even where it was a design goal.

- The report did retain one Spirochaetota pilot species, Borreliella burgdorferi, but flagged it as a multi-partite-genome outlier. Plasmid-borne duplication raises housekeeping and adaptive rates together, which breaks the direction test. [src: gene_copy_number_variation]
- The prophage-ecology NB03 tested 15 species, one per phylum. That gives broad coverage but limited replication within each phylum. [src: prophage_ecology]
- The phage-defense arms-race pattern holds within the filtered analysis set. Extrapolating to the full 293K-genome tree, which includes many environmental MAGs (metagenome assembled genomes), is plausible but untested. [src: phage_defense_arsenal]

## Functional-class coverage

In the copy-number report, the housekeeping set {F, H} covers about 5% of species-level rows, and the adaptive set {L, V, M, K} covers about 15%. Separately, roughly 80% of clusters fall into "other" and are excluded from the primary test. The class effect is real for the tested rows, but extrapolating it to all bacterial genes is not automatic. [src: gene_copy_number_variation]

Cluster definition and genome quality add limits. Clusters come from motupan at 90% AAI. This merges recent paralogs diverged <10% and separates ancient paralogs diverged >10%, so the analysis captures operationally recognized paralogs. The report does not condition on checkm_completeness or contig N50. It says a robustness pass on the tightest-quality genomes would strengthen the claim. [src: gene_copy_number_variation]

## Open Directions

- Repeat the copy-number class test with CPR, Patescibacteria, additional Spirochaetota and archaeal species added. This would show whether the result holds beyond the five covered phyla.
- Rerun the copy-number test on the tightest-quality genome subset, conditioning on completeness and N50. This would address the quality caveat.
- Run the test on species outside the 50–300-genome range. This would check the oversampling of well-studied taxa.
- Test finer functional partitions for the clusters currently labelled "other". This would show whether the class effect extends beyond the housekeeping and adaptive classes tested.
- Add several species per phylum to the prophage and defense tests. This would give within-phylum replication.
