---
type: "Concept"
description: "How genome-size asymmetry, Patescibacteria dominance of MAGs, MAG incompleteness and geography confound apparent functional differences between cultured and metagenomic genomes; stops at proposed corrections."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Genome-size and taxonomic composition confounding of cultured-versus-MAG functional comparisons

In the Oak Ridge subsurface comparison, the report names a 4-fold genome-size gap as the dominant driver of the bias distribution and says MAG taxonomic composition substantially drives the functional asymmetry. [src: oak_ridge_cultivation_gap] Other reports add genome-size controls that sometimes shrink an association to a weak, sign-reversed one and sometimes only attenuate it. [src: phb_granule_ecology, comprehensive_metal_ecology]

## Genome-size asymmetry in the subsurface comparison

In the Oak Ridge cultivation-gap report, the cultured collection and the MAG cohort differ greatly in size and gene content. The report names the 4-fold genome-size difference (5.8 vs 1.5 Mbp) as the dominant driver of the bias distribution. [src: oak_ridge_cultivation_gap] The cohort table gives these values:

| Measure | Cultured | MAGs |
|---|---|---|
| Genomes | 3,110 (3,102 with KO annotations) [src: oak_ridge_cultivation_gap] | 2,279 [src: oak_ridge_cultivation_gap] |
| Unique KOs (KEGG orthologs) | 10,291 [src: oak_ridge_cultivation_gap] | 4,458 [src: oak_ridge_cultivation_gap] |
| Genome-KO pairs | 6,347,317 [src: oak_ridge_cultivation_gap] | 727,204 [src: oak_ridge_cultivation_gap] |
| Mean KOs per genome | 2,046 [src: oak_ridge_cultivation_gap] | 319 [src: oak_ridge_cultivation_gap] |
| Genome size | mean 5.8 Mbp [src: oak_ridge_cultivation_gap] | ~1.5 Mbp (median) [src: oak_ridge_cultivation_gap] |

The report warns that the headline figure of 78% of KOs with significant bias conflates genome-size asymmetry with true functional divergence. It reads most of the 7,669 cultured-enriched KOs as genes carried in larger cultivable genomes, not functions that cultivation selected for. It also says the cultured collection genuinely does not sample CPR (candidate phyla radiation) organisms. By contrast, it treats the 813 KOs depleted in cultured genomes as a stronger signal. Subsurface MAGs carry these KOs despite their smaller genomes. [src: oak_ridge_cultivation_gap]

## Taxonomic composition

Patescibacteria (CPR) make up approximately 40% of the 2,279 MAGs and dominate the cohort. The other major phyla are Pseudomonadota (17%), Bacteroidota (8%) and Desulfobacterota. The report attributes the median MAG genome size of 1.5 Mbp to this CPR dominance. It describes the cultured isolates as predominantly Proteobacteria with genomes of 5-7 Mbp, against streamlined Patescibacteria genomes of 0.5-1.5 Mbp. The cultured collection is dominated by Pseudomonadaceae (180 genomes), Variovorax (123), Cupriavidus (111) and other Burkholderiales. The report therefore says the functional asymmetry is substantially driven by MAG taxonomic composition. It predicts that excluding Patescibacteria would leave MAGs with substantially more KOs per genome and narrow the gap. This is a prediction, not a tested result. [src: oak_ridge_cultivation_gap] See also [[entities/patescibacteria]] and [[concepts/cultivation-bias-in-genome-collections-versus-uncultivated-lineages]].

## MAG incompleteness

Incompleteness is a second confounder, and its effects run in different directions. [src: oak_ridge_cultivation_gap]

- The Oak Ridge MAG cohort has mean completeness of 78.7%. Some KOs scored as absent may lie in the missing 20% of the genome. [src: oak_ridge_cultivation_gap]
- This makes the 813 MAG-enriched KOs a conservative estimate, so the true count is likely higher. Some cultured-enriched KOs may be false positives. [src: oak_ridge_cultivation_gap]
- In the CAZyme (carbohydrate-active enzyme) report, within-biome Mann-Whitney tests found no significant difference in total CAZyme counts between isolates and MAGs (all Cohen's d < 0.21). The report treats this as showing that MAG incompleteness does not drive its biome patterns. [src: cazyme_pangenome_ecology]
- That report still allows that incomplete MAGs may undercount CAZymes in absolute terms. [src: cazyme_pangenome_ecology]
- The comprehensive metal ecology report cautions that per-Mb metal-gene density may be affected by MAG incompleteness that is not randomly distributed across taxa. [src: comprehensive_metal_ecology]

## Geography and scope

The cultured collection spans 20+ years of ENIGMA isolation, primarily at the Oak Ridge Field Research Center (ORFRC). The MAGs come from subsurface sites worldwide. Composition differences may therefore reflect geography as much as cultivation bias. The ORFRC-specific MAGs (623 in `enigma_coral`) could not be used because their assembly FASTAs were inaccessible from JupyterHub. The MAG cohort was drawn globally from `kbase_ke_pangenome`, so the results do not directly measure the Oak Ridge cultivation gap. [src: oak_ridge_cultivation_gap] See [[entities/enigma]] and [[entities/kbase-ke-pangenome]].

## Proposed corrections

A genome-size-normalized analysis would isolate cultivation selection from genome streamlining, but the report did not perform it. The report proposes repeating the comparison in phyla present in both cohorts with size-matched genomes. It also proposes annotating the 623 ORFRC-specific MAGs once their FASTAs are accessible through JupyterHub or MinIO/CTS, to give a site-matched cultivation-coverage table. [src: oak_ridge_cultivation_gap]

## Genome-size controls in other reports

Other reports show that genome size can explain most of an association or only weaken it. [src: phb_granule_ecology, comprehensive_metal_ecology, phage_defense_arsenal, microbeatlas_metal_ecology]

- **Attenuated.** In the comprehensive metal ecology report, explicit genome-size correction attenuates the prokaryotic metal-gene association by 46.7% but does not eliminate it. [src: comprehensive_metal_ecology]
- **Survived.** In the phage defense report, defense-system count and prophage burden still had partial ρ of 0.301 (p = 1.6 × 10⁻¹⁵³) after residualizing on log₁₀(median genome size) and phylum. [src: phage_defense_arsenal]
- **Survived.** In the MicrobeAtlas report, R5 PGLS (phylogenetic generalized least squares) showed metal type diversity remaining significant after genome-size adjustment (β = +0.022, p = 3.6×10⁻⁴). The report takes this to rule out genome size as the primary confounder. [src: microbeatlas_metal_ecology]
- **Cited in support.** The comprehensive metal ecology report cites Gios et al. (2025). That work found per-Mb horizontal gene transfer in Patescibacteria independent of genome size (1.1 HT genes/Mb regardless of genome scale). [src: comprehensive_metal_ecology]
- **Reverse direction.** In BacDive, host-associated bacteria scored unexpectedly higher on metal. The report likely attributes this to large-genome [[entities/pseudomonadota]] pathogens (Pseudomonas, Klebsiella, Acinetobacter) with more KEGG-annotated gene clusters, inflating the normalized score. [src: bacdive_metal_validation]
- **Taxonomic form.** In the plant microbiome report, near-saturation of ortholog-group (OG) associations reflects taxonomic divergence between plant-associated and non-plant bacteria. The report identifies the phylum-controlled subset as the meaningful signal. [src: plant_microbiome_ecotypes]

## Open Directions

- Repeat the cultured–MAG KO comparison within phyla present in both cohorts, with size-matched genomes. This separates cultivation selection from genome streamlining.
- Rerun the comparison with Patescibacteria excluded, and test the prediction that the gap narrows.
- Annotate the 623 ORFRC-specific MAGs once their assembly FASTAs are accessible, to build a site-matched cultivation-coverage table.
- Test whether per-Mb metal-gene density is robust to completeness thresholds, stratified by taxon.
