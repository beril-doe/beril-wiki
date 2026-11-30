---
type: "Summary"
description: "Summary of the project What Metabolic Functions Does the Cultured Collection Miss?."
doc_type: "short"
full_text: "sources/oak_ridge_cultivation_gap__REPORT.md"
---
# What Metabolic Functions Does the Cultured Collection Miss?

This report asks what metabolic functions a cultured genome collection misses. It compares 3,110 ENIGMA Genome Depot cultured isolates, mostly from the Oak Ridge Field Research Center (ORFRC) and cultivated over 20+ years, with 2,279 QC-passing subsurface metagenome-assembled genomes (MAGs) from kbase_ke_pangenome. Most KEGG orthologs (KOs) differ between the cohorts, but much of that gap tracks genome size and MAG taxonomic composition. Marker-gene tests partly support the predicted depletions and strongly support the predicted enrichments. Evidence comes from one comparison of two cohorts, and the MAG cohort is global rather than from Oak Ridge wells. [src: oak_ridge_cultivation_gap] See [[concepts/genome-size-and-taxonomic-composition-confounding-of-cultured-versus-mag-functional-comparisons]] and [[entities/enigma]].

## Key Findings

### Overall KO differences

Most KOs differ in prevalence between cohorts, and cultured genomes carry far more of them. Of 10,845 KOs tested (the union of both cohorts), 8,482 (78.2%) differed significantly (Fisher's exact, Benjamini-Hochberg false discovery rate (BH-FDR) < 0.05) between 3,102 cultured isolates and 2,279 MAGs. Of these, 7,669 were enriched in cultured genomes and 813 were depleted, meaning enriched in MAGs. In addition, 6,387 KOs appeared only in the cultured collection and 554 only in MAGs. The median log2 ratio for shared KOs was +2.22. [src: oak_ridge_cultivation_gap]

| Property | Cultured | MAGs |
|---|---|---|
| Genomes | 3,110 (3,102 with KO annotations) [src: oak_ridge_cultivation_gap] | 2,279 [src: oak_ridge_cultivation_gap] |
| Unique KOs | 10,291 [src: oak_ridge_cultivation_gap] | 4,458 [src: oak_ridge_cultivation_gap] |
| Genome-KO pairs | 6,347,317 [src: oak_ridge_cultivation_gap] | 727,204 [src: oak_ridge_cultivation_gap] |
| Mean KOs per genome | 2,046 [src: oak_ridge_cultivation_gap] | 319 [src: oak_ridge_cultivation_gap] |
| Genome size | 5.8 Mbp mean [src: oak_ridge_cultivation_gap] | ~1.5 Mbp median [src: oak_ridge_cultivation_gap] |

### Genome size and taxonomy confound the gap

The report cautions that the headline 78% of KOs with significant bias conflates genome-size asymmetry with true functional divergence. It names the 4-fold genome size difference (5.8 vs 1.5 Mbp) as the dominant driver of the bias distribution. It attributes much of the asymmetry to genome-size disparity rather than specific functional selection, and says the disparity is driven substantially by MAG taxonomic composition. Cultured isolates are predominantly Proteobacteria with large genomes (5-7 Mbp), while the MAG cohort includes 40% Patescibacteria with streamlined genomes (0.5-1.5 Mbp). Patescibacteria (Candidate Phyla Radiation, CPR) make up about 40% of the 2,279 MAGs. Other major MAG phyla are Pseudomonadota (17%), Bacteroidota (8%) and Desulfobacterota. The cultured collection is dominated by Pseudomonadaceae (180 genomes), Variovorax (123), Cupriavidus (111) and other Burkholderiales. [src: oak_ridge_cultivation_gap] See [[entities/patescibacteria]].

The report describes Patescibacteria as having ultra-small genomes (typically 0.5-1.5 Mbp), reduced metabolism and probable obligate symbiosis. It expects their near absence from cultures, because they depend on hosts and metabolic complementation. It attributes the 1.5 Mbp median MAG genome size to CPR dominance. It calls ~40% Patescibacteria in subsurface MAGs versus near zero in cultured collections the single largest taxonomic bias in cultivation-based subsurface genomics. It predicts that excluding Patescibacteria would give MAGs substantially more KOs per genome and narrow the gap; this is a prediction, not a result reported here. [src: oak_ridge_cultivation_gap]

The report therefore reads the 7,669 cultured-enriched KOs as largely genome-size asymmetry. Larger genomes carry more genes, so most of these KOs are not specifically selected for by cultivation. The cultured collection genuinely does not sample CPR organisms. It reads the 813 MAG-enriched KOs as a stronger signal of true divergence, and as the biologically informative cultivation gaps, because MAGs carry them despite smaller genomes. Wood-Ljungdahl components are hallmarks of autotrophic lifestyles under energy limitation. It calls the 554 MAG-only KOs the most extreme cultivation gap, saying cultured-isolate genomics at this site would not detect them. The report hypothesizes that these 554 MAG-only KOs likely include Patescibacteria-specific functions worth investigating for novel metabolisms. That comparison uses pan-subsurface MAGs from many sites, so it does not show these are functions missed at Oak Ridge specifically. MAG-enriched KOs include these [src: oak_ridge_cultivation_gap]:
- Wood-Ljungdahl CO dehydrogenase components, which support autotrophic carbon fixation under anaerobic, energy-limited conditions.
- Dissimilatory sulfite reductase subunits, which serve terminal electron acceptor metabolism.
- A long tail of KOs of unknown or poorly characterized function, which may represent novel subsurface metabolisms.

The report concludes that researchers relying on ENIGMA's cultured collection for subsurface metabolic characterization should know that Wood-Ljungdahl carbon fixation and dissimilatory sulfite reduction are systematically underrepresented. It presents the work as the first quantitative per-function cultivation-coverage analysis comparing matched cultured and MAG cohorts for a well-characterized subsurface system. [src: oak_ridge_cultivation_gap]

### Hypothesis tests on marker categories

Across 10 marker categories (36 KOs), the predicted depletion of deep-subsurface functions in cultures (H1) was partially supported. The predicted enrichment of cultivation-favorable functions (H2) was strongly supported. [src: oak_ridge_cultivation_gap]

| Category | KOs | Mean log2 ratio | Direction | Significant | Versus prediction |
|---|---|---|---|---|---|
| Wood-Ljungdahl | 5 | -1.58 | MAG-enriched | 4/5 | Yes (depleted) [src: oak_ridge_cultivation_gap] |
| NiFe-hydrogenase | 2 | +6.26 | Cultured-enriched | 2/2 | No (predicted depleted) [src: oak_ridge_cultivation_gap] |
| Sulfate reduction | 5 | +0.79 | Mixed | 4/5 | Partial, heterogeneous [src: oak_ridge_cultivation_gap] |
| Denitrification | 6 | +2.05 | Cultured-enriched | 6/6 | Variable as predicted [src: oak_ridge_cultivation_gap] |
| Methanogenesis | 3 | +0.98 | Neither (too rare) | 0/3 | N/A [src: oak_ridge_cultivation_gap] |
| N-fixation | 3 | +1.56 | Mixed | 2/3 | Variable as predicted [src: oak_ridge_cultivation_gap] |
| Metal resistance | 4 | +3.33 | Cultured-enriched | 4/4 | Partial (genomic enriched) [src: oak_ridge_cultivation_gap] |
| Motility/chemotaxis | 3 | +7.23 | Cultured-enriched | 3/3 | Yes (enriched) [src: oak_ridge_cultivation_gap] |
| Aerobic respiration | 3 | +7.29 | Cultured-enriched | 3/3 | Yes (enriched) [src: oak_ridge_cultivation_gap] |
| Conjugation/MGE | 2 | +3.08 | Cultured-enriched | 2/2 | No (predicted depleted) [src: oak_ridge_cultivation_gap] |

### Depleted functions and other marker results

- Wood-Ljungdahl: 4 of 5 marker KOs were significantly depleted in cultures (mean log2 ratio = -1.58). [src: oak_ridge_cultivation_gap] The CO dehydrogenase/acetyl-CoA synthase complex (K00194, K00197, K00198) was 3.5-3.8 log2 depleted. The report calls this consistent with a hallmark of uncultivated deep-subsurface lineages. [src: oak_ridge_cultivation_gap] See [[entities/wood-ljungdahl-pathway]].
- Sulfate reduction was heterogeneous. The dsrAB genes (K11180, K11181) were 3.0-3.1 log2 depleted in cultures. [src: oak_ridge_cultivation_gap] aprAB (K00394) showed no significant difference. [src: oak_ridge_cultivation_gap] sat/PAPSS (K00395, K00958) were cultured-enriched. [src: oak_ridge_cultivation_gap] The report suggests the two subsystems have different taxonomic distributions. [src: oak_ridge_cultivation_gap]
- K15023 methyltransferase ran the other way: it was in 0.6% of cultured genomes and no MAGs. The report suggests a mis-annotated or divergent variant. [src: oak_ridge_cultivation_gap]
- Methanogenesis mcrABG (K00399-K00402) occurred in only 3 cultured genomes (0.1%) and no MAGs. This was too rare in both cohorts for a meaningful signal, and 0/3 KOs were significant. [src: oak_ridge_cultivation_gap]

### Enriched functions (supporting H2) and contradicted predictions

- Aerobic respiration (coxABC) had mean log2 = +7.29 and 91% prevalence in cultures. [src: oak_ridge_cultivation_gap] coxA and coxC were absent from MAGs. [src: oak_ridge_cultivation_gap]
- Motility/chemotaxis (fliC, cheA, cheW) had mean log2 = +7.23 and 80% cultured prevalence. [src: oak_ridge_cultivation_gap] cheA and cheW were absent from all MAGs. [src: oak_ridge_cultivation_gap]
- All 6 denitrification KOs were enriched (log2 +1.5 to +3.0), with narGH strongest. [src: oak_ridge_cultivation_gap]
- All 4 metal-resistance KOs were enriched in cultures (log2 +1.5 to +5.9). [src: oak_ridge_cultivation_gap] arsC was in 89% of cultured genomes versus 14% of MAGs. [src: oak_ridge_cultivation_gap] See [[entities/arsenic-resistance-ars-genes]].
- NiFe-hydrogenase (K06281, K06282) was predicted depleted. It occurred instead in ~7.5% of cultured genomes and 0% of MAGs (log2 = +6.2). [src: oak_ridge_cultivation_gap] The report says this contradicts Beaver & Neufeld (2024). It offers two explanations: cultures capture hydrogenotrophs better than expected, or the KO assignment conflates hydrogenase groups. [src: oak_ridge_cultivation_gap] See [[entities/group-1-nife-hydrogenase]].
- Conjugation markers virB4 and virD4 were predicted depleted through plasmid loss. They were enriched in cultures (log2 +2.8 to +3.3). [src: oak_ridge_cultivation_gap] The report reads the genomically encoded conjugation apparatus as well retained. It suggests the Goff et al. (2024) prediction of MGE depletion may apply specifically to episomal elements, which whole-genome sequencing of either cohort does not capture. [src: oak_ridge_cultivation_gap] The report says the enrichment contradicts the Goff et al. (2024) prediction, based on MGEs from contaminated Oak Ridge subsurface enriched in heavy metal resistance gene clusters. [src: oak_ridge_cultivation_gap] It hypothesizes the result reflects genomically integrated conjugation machinery retained by isolates versus episomal MGEs lost during cultivation, consistent with Kothari et al. (2019), who observed large circular plasmids in ORFRC plasmidomes. [src: oak_ridge_cultivation_gap] See [[concepts/mobile-genetic-element-retention-in-cultured-isolates-versus-episomal-loss]].

### Porewater bias across lithologies

The strong cultured enrichment of aerobic respiration (log2 = +7.3), motility/chemotaxis (log2 = +7.2) and denitrification (log2 = +2.1) recapitulates the porewater-bias signature first documented in the clay_confined_subsurface project. The report reads this as systematic selection of organisms from the mobile, oxygenated porewater fraction, adapted to flow, oxygen gradients and high-energy electron acceptors. The enrichment is consistent across clay (the prior project) and mixed groundwater/aquifer (here) lithologies. The report suggests porewater bias appears to be a general property of cultivation-based genome collections, not specific to one lithology. [src: oak_ridge_cultivation_gap] See [[concepts/porewater-bias-as-a-general-signature-of-cultivation-based-subsurface-collections]].

## Annotation Cross-Validation

For 147 ENIGMA cultured genomes matched by GCF/GCA accession to kbase_ke_pangenome (153 ENIGMA records to 147 unique pangenome genomes), the report compared KO calls from the Genome Depot pipeline with pangenome eggNOG-mapper annotations. Pooled across the genomes, the pipelines agree on 5,751 KOs, with 1,505 Depot-only and 148 eggNOG-only assignments, a pooled-set Jaccard similarity of 0.777. Per-genome Jaccard is much lower (median 0.140, IQR 0.057-0.400). The report attributes this to eggNOG calling a narrower KO set per genome (typically ~1,000-1,800 KOs versus ~1,500-2,200 for the Depot), which inflates the per-genome union denominator. It concludes the pooled agreement supports Genome Depot KOs as a reliable reference for cultivation-coverage analysis. It reads the per-genome gap as pipeline sensitivity differences, not systematic disagreement on which functions are present. [src: oak_ridge_cultivation_gap] See [[concepts/annotation-pipeline-concordance-for-kegg-ortholog-calls]].

## Data and Methods

The cultured cohort is the ENIGMA Genome Depot isolates. The MAG cohort is the QC-passing subsurface MAGs from kbase_ke_pangenome. Cultured KOs came from the ENIGMA Genome Depot pipeline (unknown annotation tool version), and MAG KOs came from bakta via kbase_ke_pangenome.bakta_db_xrefs. KO prevalence was compared with Fisher's exact test and BH-FDR. Marker KOs were grouped into 10 categories with predicted directions. [src: oak_ridge_cultivation_gap]

Cultured genome inventory and KO annotations came from enigma_genome_depot_enigma tables browser_genome, browser_gene, browser_protein, browser_protein_kegg_orthologs, browser_kegg_ortholog and browser_taxon. MAG functional annotations came from kbase_ke_pangenome tables genome, gene, gene_genecluster_junction, bakta_db_xrefs, gtdb_metadata and ncbi_env. The original scope used enigma_coral tables sdt_bin and sdt_assembly, but assembly FASTAs were inaccessible. [src: oak_ridge_cultivation_gap]

Key output tables:

| Table | Rows | Content |
|---|---|---|
| cultured_genome_metadata.tsv | 3,110 | Cultured genome inventory with taxonomy, size, gene counts [src: oak_ridge_cultivation_gap] |
| cultured_ko_profiles.tsv | 6,347,317 | Per-genome KO presence with copy numbers [src: oak_ridge_cultivation_gap] |
| cultured_marker_coverage.tsv | 36 | Marker KO prevalence in cultured collection [src: oak_ridge_cultivation_gap] |
| pangenome_subsurface_mag_metadata.tsv | 2,425 | MAG inventory with GTDB taxonomy and QC statistics [src: oak_ridge_cultivation_gap] |
| mag_ko_profiles.tsv | 727,204 | Per-MAG KO presence with copy numbers [src: oak_ridge_cultivation_gap] |
| ko_cultivation_coverage_full.tsv | 10,845 | Full per-KO cultivation coverage [src: oak_ridge_cultivation_gap] |
| marker_cultivation_coverage.tsv | 36 | Marker-specific cultivation coverage [src: oak_ridge_cultivation_gap] |

The report offers a cultivation_bias_diagnostic() function that can be applied to any two genome-KO matrices, so other KBase Data Lakehouse projects can assess cultivation bias in their cohorts. [src: oak_ridge_cultivation_gap] See [[entities/cultivation-bias-diagnostic]].

## Caveats and Open Work

- The MAG side was first scoped to 623 ORFRC-specific MAGs in enigma_coral. Their assembly FASTAs were inaccessible from JupyterHub. The report therefore pivoted to pan-subsurface MAGs, so its findings concern subsurface systems generally, not Oak Ridge specifically. [src: oak_ridge_cultivation_gap] The report says this is arguably more generalizable but means results do not directly measure the cultivation gap at Oak Ridge. [src: oak_ridge_cultivation_gap]
- Much of the cultured-versus-MAG asymmetry reflects genome-size disparity, and the 7,669 cultured-enriched KOs largely reflect it. [src: oak_ridge_cultivation_gap]
- A genome-size-normalized analysis, for example comparing only KOs within size-matched phyla, would isolate cultivation selection from genome streamlining. It was not performed. [src: oak_ridge_cultivation_gap]
- The effect of excluding Patescibacteria is a prediction, not a measured result. [src: oak_ridge_cultivation_gap]
- MAGs are less complete than isolates (mean completeness 78.7% in the QC-filtered cohort), so some KOs scored absent may lie in the missing 20% of the genome. [src: oak_ridge_cultivation_gap] This makes the 813 MAG-enriched KOs a conservative estimate whose true count is likely higher, while some cultured-enriched KOs may be false positives. [src: oak_ridge_cultivation_gap]
- Systematic annotation-pipeline sensitivity differences could bias the comparison, though KO-level comparison is more robust than pathway-level. [src: oak_ridge_cultivation_gap]
- The cultured collection spans 20+ years of isolation primarily at ORFRC, while MAGs span global subsurface sites, so composition differences may reflect geography as much as cultivation bias. [src: oak_ridge_cultivation_gap]
- The NiFe-hydrogenase result may reflect KO assignment conflating hydrogenase groups. [src: oak_ridge_cultivation_gap]
- Methanogenesis markers were too rare in both cohorts to give a meaningful signal. [src: oak_ridge_cultivation_gap]

### Next analyses the report proposes

- Genome-size-normalized analysis: repeat the comparison in phyla represented in both cohorts, with size-matched genomes, to separate cultivation selection from genome streamlining. [src: oak_ridge_cultivation_gap]
- ORFRC-specific MAG comparison: when CORAL assembly FASTAs become accessible from JupyterHub (or via MinIO/CTS), annotate the 623 ORFRC-specific MAGs to produce a site-matched cultivation-coverage table. [src: oak_ridge_cultivation_gap]
- Horizontal acquisition: cross-referencing the MAG-only functions with the horizontal gene transfer (HGT) analysis of Gios et al. (2025) could reveal which of them were horizontally acquired. [src: oak_ridge_cultivation_gap]
- Accessory genome analysis: compare plasmid-borne and prophage-borne content between cohorts using the pangenome's bakta annotations, to test the Goff et al. (2024) prediction that MGE-borne metal resistance is specifically depleted in cultured isolates. [src: oak_ridge_cultivation_gap]
- Cross-site generalization: apply cultivation_bias_diagnostic() to other KBase Data Lakehouse sites with both cultured and MAG collections, to test whether the porewater-bias signature is universal across subsurface environments. [src: oak_ridge_cultivation_gap]

## Slots Into

- [[concepts/genome-size-and-taxonomic-composition-confounding-of-cultured-versus-mag-functional-comparisons]]: much of the asymmetry reflects genome size and CPR-dominated MAG composition. [src: oak_ridge_cultivation_gap] The proposed size-matched, shared-phyla repeat would test this. [src: oak_ridge_cultivation_gap]
- [[concepts/mobile-genetic-element-retention-in-cultured-isolates-versus-episomal-loss]]: virB4 and virD4 were enriched in cultures, contrary to the plasmid-loss prediction. [src: oak_ridge_cultivation_gap] A plasmid- and prophage-borne accessory comparison is proposed to test it further. [src: oak_ridge_cultivation_gap]
- [[concepts/cultivation-bias-in-genome-collections-versus-uncultivated-lineages]]: Wood-Ljungdahl and dsrAB depletion, and 554 MAG-only KOs, mark the cultivation gap. [src: oak_ridge_cultivation_gap]
- [[concepts/porewater-bias-as-a-general-signature-of-cultivation-based-subsurface-collections]]: enrichment of aerobic respiration, motility and denitrification recurs across clay and groundwater/aquifer lithologies. [src: oak_ridge_cultivation_gap] Other sites are proposed for testing universality. [src: oak_ridge_cultivation_gap]
- [[concepts/annotation-pipeline-concordance-for-kegg-ortholog-calls]]: pooled Jaccard 0.777 versus per-genome median 0.140 between Genome Depot and eggNOG-mapper. [src: oak_ridge_cultivation_gap]
