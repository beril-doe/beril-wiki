---
type: "Concept"
description: "Whether metagenome-assembled genomes carry accessory KEGG orthologs missing from the cultured-isolate pangenome of the same genus, including community-proxy versus per-MAG test designs and the interpretation of enriched modules."
sources: ["summaries/functional_dark_matter__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md"]
---
# Field-only accessory gene content absent from cultured pangenomes

This page asks whether metagenome-assembled genomes (MAGs) carry accessory KEGG orthologs (KOs) that are missing from the cultured-isolate pangenome of the same genus. One report, neon_mag_functional_discovery, tested this on NEON MAGs. A community-proxy design returned a null, and a per-MAG design supported the hypothesis. The per-MAG evidence comes from one project with a biased cohort, and the report states that bias openly. [src: neon_mag_functional_discovery] A separate report, oak_ridge_cultivation_gap, compared cultured isolates with subsurface MAGs at a different site. It found many KOs with different prevalence and reads a small MAG-only set as the extreme cultivation gap. [src: oak_ridge_cultivation_gap]

## Community proxy versus per-MAG design

The community-proxy test (H4) was uninformative, and the report calls it a methodological null. Pooled NEON-only KOs covered 9,547 / 9,584 (99.6%) of the entire KO universe. No KEGG modules were enriched at FDR (false discovery rate) < 0.05. The median Jaccard similarity between the NEON community and pangenome accessory content was 0.19. The report says the proxy is dominated by KOs from co-occurring taxa, not by the target genus. It adds that the plan's own caveat had warned of this. The original underpowered run is kept as a documented methodological dead-end. [src: neon_mag_functional_discovery]

The null prompted a per-MAG re-analysis (H4b) that used a previously overlooked database join. This contrast used 73 usable MAGs across 19 genera. It found a median of 343 field-only KOs per MAG. The median Jaccard similarity between MAG KOs and the genus accessory pangenome was 0.42. All of the MAGs had at least 10 field-only KOs. In pooled recurrent field-only KOs, 29 KEGG modules were enriched at FDR < 0.05. [src: neon_mag_functional_discovery]

Cyanobacterial (Planktothrix, Dolichospermum) and uncultured peat-soil (Palsa-465, Palsa-295, Sulfotelmatobacter) MAGs carry hundreds of accessory KOs absent from any cultured representative of their genus. [src: neon_mag_functional_discovery]

| Genus | Habitat | MAGs | Median MAG KOs | Median field-only KOs | Median Jaccard |
|---|---|---|---|---|---|
| Planktothrix | water | 8 | 1,073 | 689 | 0.28 [src: neon_mag_functional_discovery] |
| Dolichospermum | water | 7 | 1,025 | 532 | 0.29 [src: neon_mag_functional_discovery] |
| Palsa-465 | soil | 3 | 1,222 | 502 | 0.45 [src: neon_mag_functional_discovery] |
| Puia | soil | 2 | 1,082 | 467 | 0.47 [src: neon_mag_functional_discovery] |
| Sulfotelmatobacter | soil | 5 | 1,253 | 434 | 0.45 [src: neon_mag_functional_discovery] |
| Rubrivivax | benthic/water | 10 | 1,769 | 397 | 0.48 [src: neon_mag_functional_discovery] |
| Palsa-295 | soil | 3 | 1,046 | 384 | 0.51 [src: neon_mag_functional_discovery] |
| Mycobacterium | soil | 1 | 1,088 | 71 | 0.54 [src: neon_mag_functional_discovery] |

## Cultured isolates versus subsurface MAGs at Oak Ridge

A second report tested prevalence differences between two genome sets. Of 10,845 KOs tested, 8,482 (78.2%) differed significantly in prevalence between 3,102 cultured ENIGMA Genome Depot isolates and 2,279 subsurface/groundwater MAGs from the KBase Data Lakehouse pangenome (Fisher's exact, BH-FDR (Benjamini-Hochberg false discovery rate) < 0.05). The split was 7,669 KOs enriched in cultured genomes and 813 KOs depleted in cultured genomes and enriched in MAGs. [src: oak_ridge_cultivation_gap]

The report reads the two groups differently. The 7,669 cultured-enriched KOs largely reflect genome-size asymmetry. The 813 depleted KOs are a stronger signal of true functional divergence, because the subsurface MAGs carry them despite smaller genomes. It calls the 554 MAG-only KOs, which are completely absent from cultured genomes, the most extreme cultivation gap. These are functions that cultured-isolate genomics would not detect at this site. [src: oak_ridge_cultivation_gap]

## Enriched modules and their interpretation

Enriched modules include photosystems, the Calvin cycle and lycopene biosynthesis, plus niche-specific transporters. [src: neon_mag_functional_discovery] Selected pooled results are below, as k_in_field_only / k_total with FDR q.

| Module | Name | k | FDR q |
|---|---|---|---|
| M00178 | Ribosome, bacteria | 52 / 54 | 9.5 × 10⁻²⁶ [src: neon_mag_functional_discovery] |
| M00145 | NAD(P)H:quinone oxidoreductase, chloroplasts and cyanobacteria | 15 / 17 | 1.5 × 10⁻⁵ [src: neon_mag_functional_discovery] |
| M00163 | Photosystem I | 11 / 11 | 2.7 × 10⁻⁵ [src: neon_mag_functional_discovery] |
| M00016 | Lysine biosynthesis, succinyl-DAP pathway | 11 / 12 | 1.9 × 10⁻⁴ [src: neon_mag_functional_discovery] |
| M00157 | F-type ATPase, prokaryotes and chloroplasts | 8 / 8 | 6.4 × 10⁻⁴ [src: neon_mag_functional_discovery] |
| M00026 | Histidine biosynthesis, PRPP => histidine | 12 / 15 | 6.4 × 10⁻⁴ [src: neon_mag_functional_discovery] |
| M00161 | Photosystem II | 15 / 23 | 2.5 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00165 | Calvin cycle | 11 / 15 | 3.6 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00096 | C5 isoprenoid biosynthesis, non-mevalonate | 8 / 9 | 3.4 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00097 | Lycopene biosynthesis | 8 / 9 | 3.4 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00022 | Shikimate pathway | 10 / 13 | 3.6 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00119 | Pantothenate biosynthesis | 6 / 6 | 5.3 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00179 | Ribosome, archaea (legacy) | 30 / 65 | 6.9 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00323 | Urea cycle (legacy) | 5 / 5 | 1.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00004 | Pentose phosphate pathway | 7 / 10 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00017 | Methionine biosynthesis | 7 / 10 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00149 | Succinate dehydrogenase, prokaryotes | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00156 | Cytochrome c oxidase, cbb3-type | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00166 | Reductive pentose phosphate (legacy) | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00123 | Biotin biosynthesis | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00202 | Oligopeptide transport system (legacy) | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00220 | Rhamnose transport system (legacy) | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |

The report reads the top of this list with caution.

- Ribosomal KOs appear field-only in 52 of 54 cases. The report calls this an artifact of the pangenome's is_core = false definition, not real accessory novelty. [src: neon_mag_functional_discovery]
- Photosystem and Calvin cycle dominance reflects heavy weighting of Planktothrix and Dolichospermum. Cultured isolates of these are a thin slice of true diversity. [src: neon_mag_functional_discovery]
- The biologically meaningful signal lies in the niche-specific modules at the bottom of the table, not the housekeeping ones. [src: neon_mag_functional_discovery]
- Oligopeptide, rhamnose and nickel transport, limonene degradation and the urea cycle are the most directly supporting signals. The report says they plausibly are niche-specific functions under environmental selection that lab cultivation does not reproduce. [src: neon_mag_functional_discovery]

## Cohort bias and sensitivity

The H4b cohort is a non-random 30% subset: 73 of a 246-MAG target, with 173 MAGs missing. Coverage by per-gene table was 100% for water genera and 0–30% for soil. The cohort over-represents water habitats, and cyanobacteria have 100% per-gene KO coverage. Separately, one claim describes the per-MAG analysis as inheriting a "53% cohort-attrition" from a habitat-biased gap in the NMDC per-gene annotation tables. The report also treats the 15-MAG K14731 cohort as a lower bound, because annotation gaps likely hide further lactone-hydrolase carriers in peat soil. [src: neon_mag_functional_discovery]

The report computed four estimators to bound how much the conclusions depend on the missing MAGs. [src: neon_mag_functional_discovery] Three of them are shown here.

| Estimator | Median field-only KOs / MAG | Median Jaccard | Fraction ≥ 10 field-only |
|---|---|---|---|
| Naive (observed only, n=73) | 371 | 0.43 | 100% [src: neon_mag_functional_discovery] |
| Inverse-coverage-reweighted (effective n=218) | 319 | 0.43 | 100% [src: neon_mag_functional_discovery] |
| Best-case imputation (missing MAGs = same-genus median) | 371 | not reported | 100% [src: neon_mag_functional_discovery] |

The bootstrap 95% CI (confidence interval) on the reweighted median was 180–384, from 2,000 weighted resamples. It overlaps the naive 371. The report concludes the central claim survives reweighting and best-case imputation with essentially no change. It puts the realistic range for the missing cohort between the reweighted and best-case scenarios, and both fully support H4b. [src: neon_mag_functional_discovery]

The one failing scenario is the worst case. It assigns zero field-only KOs to all 173 missing MAGs, which drops the fraction with ≥10 to 29.7%. That is right at the pre-registered 30% falsification threshold. The report calls it biologically unrealistic. None of the 5 fully attrited soil genera (Acidocella, BOG-234, Pseudolabrys, Pseudonocardia, Reyranella) is a known monoterpene-naïve or aldehyde-dehydrogenase-only lineage. Published Acidobacteriota genome content suggests they carry substantial niche-specific accessory genes. [src: neon_mag_functional_discovery]

A related limit comes from another project. The functional_dark_matter NMDC validation works at genus level, mapping taxon columns to pangenome genera via ncbi_taxid. It may miss species-specific signals. [src: functional_dark_matter] See also [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]], [[summaries/neon_mag_functional_discovery__REPORT]] and [[summaries/oak_ridge_cultivation_gap__REPORT]].

## Open Directions

- Annotate the 173 missing MAGs, soil first, to replace imputed scenarios with measured field-only KO counts. This would close the habitat-biased annotation gap.
- Repeat the per-MAG contrast with ribosomal and other core-like KOs excluded or re-defined. This would test how far housekeeping modules inflate the enrichment list.
- Repeat the contrast at species level, where pangenome data allow. This would test whether genus-level mapping hides species-specific signal.
- Rerun the module enrichment per habitat, soil separately from water. This would separate niche-specific modules from the cyanobacterial weighting.
- Rerun the Oak Ridge cultured-versus-MAG KO test with genome size as a covariate. This would test whether the 813 MAG-enriched KOs and 554 MAG-only KOs hold up beyond the report's interpretation.
