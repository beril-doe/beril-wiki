---
type: "Summary"
description: "Summary of the project NEON Metagenome Lineage Novelty and Functional Ecology."
doc_type: "short"
full_text: "sources/neon_mag_functional_discovery__REPORT.md"
---
# NEON Metagenome Lineage Novelty and Functional Ecology

This report asked whether MAGs from NEON show lineage novelty, habitat-structured function, soil-chemistry effects and accessory gene content that cultured pangenomes lack. It tested four hypotheses. Three are supported, one in the opposite direction from the prior, and a community-level proxy for the fourth returned a methodological null. The evidence is direct for the statistical patterns. It is weaker for their biological interpretation, because the per-MAG cohort is small and biased by annotation coverage. [src: neon_mag_functional_discovery]

The data are three NMDC-rehosted NEON metagenome studies: soil, surface water and benthic sediment. Together they hold 7,298 MAGs, and 1,609 pass MQ+HQ quality. [src: neon_mag_functional_discovery]

## Key Findings

### Lineage novelty rises with soil pH, probably through database bias
Novelty rose with pH, the reverse of the literature prior that acidic and peat soils hold the most novel lineages. Among soil MQ+HQ MAG records, the novel fraction (no GTDB genus call) was 7.6% at pH < 4.5 (396 records) and 25.0% at pH 5.5–6.5 (980 records). The spread is 29.4 percentage points across the observed pH range. The raw-record regression is highly significant, with a slope of +0.079 per pH unit and p = 9.1 × 10⁻⁴⁷. The Kendall test on four bin midpoints gives p = 0.083, which is a small-N power floor. The pattern is consistent with either true novelty or a reference-database coverage gap in alkaline soils. The report judges the coverage gap more likely and proposes that alkaline and neutral soils are under-cultured. It has no independent ground truth to separate the two. [src: neon_mag_functional_discovery]

### Function is structured by habitat and pH, but much of the signal is housekeeping
Habitat strongly partitions functional gene content (PERMANOVA pseudo-F = 137, p = 0.001). Soil pH passes the pre-registered 5% effect-size threshold (R² = 5.4%). Soil horizon is significant but fails it (R² = 2.2%). The hypothesis on soil chemistry is therefore only partly supported. The habitat-enriched modules are dominated by housekeeping machinery, which the report reads as a shift in taxon abundance rather than new capability. The interpretable signal sits in niche-specific modules. [src: neon_mag_functional_discovery]

### Field-only accessory genes: supported, but on a biased cohort
The community-level proxy found no enriched modules (0 at FDR < 0.05). It was dominated by co-occurring taxa rather than the target genus. The per-MAG re-analysis used 73 usable MAGs across 19 genera. It found hundreds of field-only KOs (KEGG orthologs) in cyanobacterial and uncultured peat-soil genera. The top enrichment, ribosome, is an artifact of how the pangenome defines accessory genes. The report places the meaningful signal in niche-specific modules. Photosystem dominance reflects the heavy weight of cyanobacteria in the usable cohort. [src: neon_mag_functional_discovery]

### Annotation coverage limits how far the result generalizes
The per-gene KO table covers only 57% of NEON annotation workflows (1,799 / 3,137). Coverage is 100% for surface-water cyanobacteria and 0% for five soil genera. The usable cohort therefore skews toward water, and the report says the result generalizes within that water-skewed sub-cohort. A sensitivity analysis shows the central claim survives reweighting and best-case imputation with essentially no change. Only the unrealistic worst case, with zero field-only KOs in all 173 missing MAGs, reaches the 30% falsification threshold (29.7%). [src: neon_mag_functional_discovery]

### The limonene enrichment was largely a false positive
The pooled module enrichment flagged limonene degradation (M00322). Per-step dissection shows this is largely an artifact. The 14 cyanobacterial MAGs at one site were driven entirely by K00128. The palsa-peat Acidobacteriota cannot initiate limonene catabolism, and none of the novel-genus MAGs carry the entry enzyme K14733. The report treats the pathway-class counts as a lower bound. The actionable signal is K14731, ε-lactone hydrolase, in 15 LATE_ONLY MAGs (carrying K14731 ± K00128, unable to initiate limonene oxidation) that are concentrated in soil Acidobacteriota. The 15 also include one Rhizomicrobium and one Rubrivivax. [src: neon_mag_functional_discovery] The biotech case rests on a post-hoc literature review and on the report's own proposals. [src: neon_mag_functional_discovery] See [[concepts/biocatalyst-potential-of-uncultured-soil-bacterial-enzymes]].

## Lineage novelty across soil pH

In NEON soil metagenome assembled genomes (MAGs), lineage novelty rises with soil pH. This is the reverse of the report's literature-based prior. The regression slope is positive and highly significant across 3,161 MAG–biosample pairs. The report favors a reference-database explanation over true biological novelty. It states that independent ground truth, such as full-length 16S phylogeny against an unbiased reference, is missing. [src: neon_mag_functional_discovery]

### Novelty by pH bin

The analysis covers 3,161 soil MQ+HQ MAG–biosample pairs that have a pH value. Novelty is the share of records with no GTDB genus call. The share rises at every step from acid to alkaline soil. [src: neon_mag_functional_discovery]

| Soil pH bin | n MAG records | Novel fraction (no GTDB genus call) |
|---|---|---|
| < 4.5 (acid) | 396 | 7.6% [src: neon_mag_functional_discovery] |
| 4.5–5.5 | 678 | 16.2% [src: neon_mag_functional_discovery] |
| 5.5–6.5 | 980 | 25.0% [src: neon_mag_functional_discovery] |
| > 6.5 (neutral / alkaline) | 1,107 | 37.0% [src: neon_mag_functional_discovery] |

Novelty spans 29.4 percentage points across the observed range, 3.23 ≤ pH ≤ 9.13. [src: neon_mag_functional_discovery]

### Statistics

OLS (ordinary least squares) on the raw per-record data gives a slope of +0.079 per pH unit, with p = 9.1 × 10⁻⁴⁷. Kendall τ on the four bin midpoints is τ = 1.0, but its p is 0.083. The report attributes this to a small-N power floor of 2/4! ≈ 0.083. [src: neon_mag_functional_discovery]

### Direction against the literature prior

The report notes that soil microbial ecology has long pointed to acidic and peat-bog soils as holding the most novel and uncultured lineages. The NEON trend runs the other way. [src: neon_mag_functional_discovery]

### Proposed explanation and its limit

The report proposes culture-mining bias in GTDB as the most parsimonious explanation. Groups such as Acidobacteriota and Verrucomicrobia have had decades of cultivation effort because of interest in acid tolerance and peat soils. Their species-level GTDB representation is therefore mature. It also proposes that alkaline and neutral soils are comparatively under-cultured. These soils include Pseudomonadota lineages of arid systems, so novel lineages there are less likely to find a GTDB species match. [src: neon_mag_functional_discovery]

This is an explanation, not a measured result. Without independent ground truth, the result is consistent with two readings. One is that true biological novelty concentrates in alkaline soils. The other is that a GTDB coverage gap concentrates there. The report judges the second more likely. [src: neon_mag_functional_discovery] See [[concepts/lineage-novelty-and-reference-database-culture-bias-across-environmental-gradients]] for the wider discussion.

The analysis is in notebook `02_lineage_novelty_map.ipynb`. [src: neon_mag_functional_discovery]

## Habitat and soil-chemistry structure of functional gene content

NEON functional gene content separates strongly by habitat, and soil pH explains a modest but threshold-passing share of soil KEGG ortholog (KO) composition. Soil horizon is significant but does not pass the pre-registered effect-size threshold. Many habitat-enriched modules are housekeeping modules, so the report reads them cautiously. [src: neon_mag_functional_discovery] See also [[concepts/habitat-and-soil-chemistry-structuring-of-metagenomic-functional-gene-content]].

### Habitat partitions function

The analysis ran Aitchison-distance PCoA (principal coordinates analysis) on 2,506 MetagenomeAnnotation workflows and 9,584 prevalence-filtered KOs. Habitat was significant in PERMANOVA (permutational multivariate analysis of variance), with pseudo-F = 137 and p = 0.001 across soil (n=1,800), benthic (n=618) and water (n=88) workflows. PC1 (principal component 1) captured 43.8% of variance and cleanly separated cyanobacterial/water samples from soil. [src: neon_mag_functional_discovery]

### Enriched modules are partly housekeeping

At BH-FDR (Benjamini-Hochberg false discovery rate) < 0.05, soil had 3 enriched KEGG modules, benthic 23 and water 16. The enrichment list was dominated by central or housekeeping modules: M00178 ribosome, M00184 RNA polymerase, M00155 cytochrome c oxidase and M00159 ATPase. The report cautions that enrichment of such universal machinery usually reflects a taxonomic-abundance shift, for example Cyanobacteria over-represented in water. It does not usually reflect a novel functional capability. [src: neon_mag_functional_discovery]

The report sees its interpretable signal in niche-specific modules. These are photosystems M00161 and M00163 in water and benthic samples, anaerobic-respiration markers and transport systems in benthic samples, and substrate-degradation modules in soil. [src: neon_mag_functional_discovery]

Limit: the Lakehouse table nmdc_arkin.kegg_module_terms has 370 rows with only module_id filled. Its name and category fields are empty. The description column is also empty for all 370 modules. The report therefore assigned module labels from an external KEGG reference. This limited how far it could deepen the interpretation. [src: neon_mag_functional_discovery]

### Soil pH versus horizon

Within soil, only pH cleared the pre-registered 5% R² threshold. The pH bin factor (4 levels) had n = 1,700, pseudo-F = 32.5, p = 0.001 and R² = 5.4%. Soil horizon (O / M) had n = 1,800, pseudo-F = 40.5, p = 0.001 and R² = 2.2%, which fails the threshold. [src: neon_mag_functional_discovery]

Both factors are highly significant. However, p = 0.001 is the smallest permutation p-value attainable with 999 permutations. The report reads horizon's weak per-factor R² as consistent with pH absorbing much of the horizon signal. Organic-horizon samples tend toward lower pH and mineral samples toward neutral pH. The report expects a nested model to show a pH × horizon interaction that adds variance. That test was not pre-registered and is left for follow-up. [src: neon_mag_functional_discovery]

The analyses are in notebook 03_sample_functional_profiles.ipynb. [src: neon_mag_functional_discovery]

## Field-only KOs in environmental MAGs versus cultured pangenomes

The report tested whether environmental MAGs (metagenome assembled genomes) from NEON carry accessory gene content that cultured pangenomes lack. A community-level proxy found no module enrichment and was dominated by co-occurring taxa. A per-MAG re-analysis (H4b) then supported the hypothesis on the available cohort. That cohort is reduced by attrition, and the top-ranked enriched module is an artifact. [src: neon_mag_functional_discovery] See [[concepts/field-only-accessory-gene-content-absent-from-cultured-pangenomes]] for the cross-project view.

### The community proxy gave no module enrichment

The originally pre-registered H4 test (NB04) used a community-level KO (KEGG ortholog) union as a proxy for per-MAG accessory content. For each shared genus, it took the KOs present in ≥ 50% of NEON workflows where that genus has a MAG. It contrasted this set with the cultured KE-pangenome accessory content of the genus. The test analyzed 24 shared genera. [src: neon_mag_functional_discovery]

The proxy showed no useful signal:
- Pooled NEON-only KOs covered 9,547 / 9,584 (99.6%) of the entire universe. [src: neon_mag_functional_discovery]
- 0 KEGG modules were enriched at FDR (false discovery rate) < 0.05. [src: neon_mag_functional_discovery]
- The median Jaccard similarity between the NEON community and pangenome accessory content was 0.19. [src: neon_mag_functional_discovery]

The report states that the proxy is dominated by KOs from co-occurring taxa, not the target genus. The plan's own caveat had warned of this, and the data confirmed it. [src: neon_mag_functional_discovery]

### A per-MAG path was found

Re-inspection of the data platform revealed a route to per-MAG KO content. `workflow_execution_set_mags_list.members_id` is an array<string> of contig IDs per MAG. `nmdc_results.annotation_kegg_orthology.gene_id` has the structure `<contig_id>_<start>_<end>`. Equi-joining on the extracted contig portion links per-gene KO calls to specific MAGs. NB04b is this per-MAG re-analysis. [src: neon_mag_functional_discovery]

### Per-MAG result: hundreds of field-only KOs

The per-MAG contrast used 73 usable MAGs across 19 genera. The report states that the analysis inherits a 53% cohort attrition from a habitat-biased gap in NMDC per-gene annotation tables, so it supports the hypothesis on the available cohort only. [src: neon_mag_functional_discovery] See [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]].

| Cohort measure | Value |
|---|---|
| Median MAG KO set size | 1,113 [src: neon_mag_functional_discovery] |
| Median field-only KO count per MAG | 343 [src: neon_mag_functional_discovery] |
| Median Jaccard (MAG KOs, genus accessory pangenome) | 0.42 [src: neon_mag_functional_discovery] |
| Fraction of MAGs with ≥ 10 field-only KOs | 100% [src: neon_mag_functional_discovery] |
| KEGG modules enriched in pooled recurrent field-only KOs (FDR < 0.05) | 29 [src: neon_mag_functional_discovery] |

The report summarizes that cyanobacterial (Planktothrix, Dolichospermum) and uncultured peat-soil (Palsa-465, Palsa-295, Sulfotelmatobacter) MAGs carry hundreds of accessory KOs absent from any cultured representative of their genus. Their enriched modules include Photosystem I and II (M00161, M00163), the Calvin cycle (M00165) and lycopene biosynthesis (M00097). They also include the transport modules M00202 (oligopeptide), M00220 (rhamnose) and M00246 (nickel). [src: neon_mag_functional_discovery]

#### Per-genus values

Medians per genus are:

| Genus | Habitat | MAGs | MAG KOs | Field-only KOs | Jaccard |
|---|---|---|---|---|---|
| Planktothrix | water | 8 | 1,073 | 689 | 0.28 [src: neon_mag_functional_discovery] |
| Dolichospermum | water | 7 | 1,025 | 532 | 0.29 [src: neon_mag_functional_discovery] |
| Palsa-465 | soil | 3 | 1,222 | 502 | 0.45 [src: neon_mag_functional_discovery] |
| Puia | soil | 2 | 1,082 | 467 | 0.47 [src: neon_mag_functional_discovery] |
| Sulfotelmatobacter | soil | 5 | 1,253 | 434 | 0.45 [src: neon_mag_functional_discovery] |
| Rubrivivax | benthic/water | 10 | 1,769 | 397 | 0.48 [src: neon_mag_functional_discovery] |
| Palsa-295 | soil | 3 | 1,046 | 384 | 0.51 [src: neon_mag_functional_discovery] |
| Mycobacterium | soil | 1 | 1,088 | 71 | 0.54 [src: neon_mag_functional_discovery] |

### Enriched KEGG modules

The report counts 29 enriched modules. The table below is partial: it lists only the modules given in the claims available here. Module names were resolved from the KEGG REST (representational state transfer) API and legacy KEGG snapshots. [src: neon_mag_functional_discovery] Each entry gives field-only KOs / total KOs in the module, then the FDR q-value.

| Module | Name | k / total | FDR q |
|---|---|---|---|
| M00178 | Ribosome, bacteria | 52 / 54 | 9.5 × 10⁻²⁶ [src: neon_mag_functional_discovery] |
| M00145 | NAD(P)H:quinone oxidoreductase, chloroplasts and cyanobacteria | 15 / 17 | 1.5 × 10⁻⁵ [src: neon_mag_functional_discovery] |
| M00163 | Photosystem I | 11 / 11 | 2.7 × 10⁻⁵ [src: neon_mag_functional_discovery] |
| M00016 | Lysine biosynthesis, succinyl-DAP pathway | 11 / 12 | 1.9 × 10⁻⁴ [src: neon_mag_functional_discovery] |
| M00157 | F-type ATPase, prokaryotes and chloroplasts | 8 / 8 | 6.4 × 10⁻⁴ [src: neon_mag_functional_discovery] |
| M00164 | ATP synthase (legacy) | 8 / 8 | 6.4 × 10⁻⁴ [src: neon_mag_functional_discovery] |
| M00026 | Histidine biosynthesis, PRPP => histidine | 12 / 15 | 6.4 × 10⁻⁴ [src: neon_mag_functional_discovery] |
| M00161 | Photosystem II | 15 / 23 | 2.5 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00165 | Reductive pentose phosphate cycle (Calvin cycle) | 11 / 15 | 3.6 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00096 | C5 isoprenoid biosynthesis, non-mevalonate pathway | 8 / 9 | 3.4 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00097 | Lycopene biosynthesis (geranylgeranyl-PP → lycopene) | 8 / 9 | 3.4 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00022 | Shikimate pathway | 10 / 13 | 3.6 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00119 | Pantothenate biosynthesis | 6 / 6 | 5.3 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00179 | Ribosome, archaea (legacy) | 30 / 65 | 6.9 × 10⁻³ [src: neon_mag_functional_discovery] |
| M00322 | Limonene degradation, limonene → β-ketoadipate (legacy) | 5 / 5 | 1.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00323 | Urea cycle (legacy) | 5 / 5 | 1.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00004 | Pentose phosphate pathway (cycle) | 7 / 10 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00017 | Methionine biosynthesis | 7 / 10 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00149 | Succinate dehydrogenase, prokaryotes | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00156 | Cytochrome c oxidase, cbb3-type | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00166 | Reductive pentose phosphate, ribulose-5P → GAP (legacy) | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00123 | Biotin biosynthesis | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00202 | Oligopeptide transport system (legacy) | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00220 | Rhamnose transport system (legacy) | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |
| M00246 | Nickel transport system (legacy) | 4 / 4 | 3.6 × 10⁻² [src: neon_mag_functional_discovery] |

#### Interpretation and caveats

These readings are the report's explanations, not separate measurements.
- **Photosynthesis modules.** The report attributes photosystem and Calvin cycle dominance to the heavy weighting of Planktothrix and Dolichospermum in the usable cohort. It argues that cultured cyanobacterial isolates are a thin slice of true diversity. [src: neon_mag_functional_discovery]
- **Ribosome artifact.** Ribosomal protein KOs appear field-only in 52 of 54 cases. The report calls this an artifact of the KE pangenome `is_core = false` definition. Ribosomal genes can be classed as accessory when they vary across species within a genus. [src: neon_mag_functional_discovery]
- **Niche-specific modules.** The report places the biologically meaningful signal in the niche-specific modules, not the housekeeping ones. [src: neon_mag_functional_discovery] It calls oligopeptide, rhamnose and nickel transport, limonene degradation and the urea cycle the most directly H4-supporting signals. It describes them as niche-specific accessory functions plausibly under environmental selection that lab cultivation does not reproduce. [src: neon_mag_functional_discovery]

The community-proxy analysis is in notebook `04_pangenome_accessory_contrast.ipynb`. The per-MAG analysis is in `04b_per_mag_accessory_contrast.ipynb`. [src: neon_mag_functional_discovery]

## Cohort, data sources, annotation-coverage bias and sensitivity limits

The NEON cohort is a metagenome-only set of 7,298 MAGs, 1,609 of which pass MQ+HQ quality. Its per-gene annotation coverage is partial and biased toward water habitats. A sensitivity analysis shows the field-only accessory KO result holds under realistic assumptions about the missing MAGs and fails only in an extreme worst case. The evidence is a coverage audit plus a four-estimator sensitivity bound. [src: neon_mag_functional_discovery] See also [[entities/nmdc-neon-metagenome-studies]] and [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]].

### Cohort and data sources

The analysis uses three NMDC-rehosted NEON studies: soil nmdc:sty-11-34xj1150 (n=6,489), surface water nmdc:sty-11-hht5sb92 (n=234) and benthic sediment nmdc:sty-11-pzmd0x14 (n=736). Together they contain 7,298 MAGs, of which 1,609 pass MQ+HQ quality. [src: neon_mag_functional_discovery]

The report drew on these tables:
- nmdc_metadata tables for study, biosample, MAG, workflow and per-workflow KO/COG/Pfam data. [src: neon_mag_functional_discovery]
- nmdc_results.annotation_kegg_orthology, whose per-gene KO calls built per-MAG KO sets through the members_id join. [src: neon_mag_functional_discovery]
- nmdc_arkin.kegg_ko_module and kegg_module_terms, which map KOs to modules for Fisher enrichment. [src: neon_mag_functional_discovery]
- kbase_ke_pangenome tables (gtdb_species_clade, gene_cluster, eggnog_mapper_annotations), covering a 27,690-species pangenome, accessory gene clusters and KO assignments. [src: neon_mag_functional_discovery]

The report excluded the nmdc_arkin _gold tables by design because they have zero NEON coverage. It also excluded external NEON portal data: climate stations, vegetation and eddy-covariance. The _gold tables return zero NEON rows. [src: neon_mag_functional_discovery]

The NMDC NEON re-host holds bacterial and archaeal metagenomes only. No metatranscriptomic, metaproteomic, metabolomic, lipidomic or NOM data are associated with the three studies, so a multi-omics framing is not feasible. [src: neon_mag_functional_discovery]

Archaeal and eukaryotic signal is thin. Of the 1,609 MQ+HQ MAGs, only 40 are archaeal, all from soil, including 4 HQ MAGs. Fourteen are credibly eukaryotic, using eukaryotic_evaluation_completeness ≥ 50%. A clean cross-domain functional comparison was not feasible at this sample size, so archaea remain a soil-only side panel for future work. The report judges 40 soil archaeal MAGs too few for the main analysis but enough for a focused per-MAG functional contrast. Methanobacterium, Methanosarcina and Nitrososphaera are present. [src: neon_mag_functional_discovery]

### Annotation-coverage bias

The per-MAG re-analysis was limited by the discovery that nmdc_results.annotation_kegg_orthology covers only 57% of NEON MetagenomeAnnotation workflows (1,799 / 3,137). The H4b cohort, which tests field-versus-cultured accessory gene content, is a non-random 30% subset: 73 MAGs of a 246-MAG target, with 173 missing. Coverage is biased, with water genera at 100% and soil at 0–30%. [src: neon_mag_functional_discovery]

Coverage and cohort survival track habitat and lineage type:

- Surface-water cyanobacteria (Planktothrix, Dolichospermum, Rubrivivax): per-gene KO coverage 100%; NB04b cohort outcome, all 27 MAGs survived. [src: neon_mag_functional_discovery]
- Benthic generalists (Ferruginibacter, Flavobacterium, UBA953): coverage ~85%; 16 / 19 survived. [src: neon_mag_functional_discovery]
- Soil acidobacteria (Sulfotelmatobacter, Palsa-465, Palsa-1447): coverage ~30%; 12 / 40 survived. [src: neon_mag_functional_discovery]
- Soil cultured genera (Mycobacterium, Bradyrhizobium, Acidoferrum): coverage ~10%; 5 / 65 survived. [src: neon_mag_functional_discovery]
- Soil unculturable / novel (Acidocella, BOG-234, Pseudolabrys, Pseudonocardia, Reyranella): coverage 0%; 0 / 28 survived. [src: neon_mag_functional_discovery]

Those five soil genera have strong a-priori monoterpene-/lactone-catabolism relevance, yet they returned 0 MAGs with per-gene KO data, which is complete attrition. The report says they are the kind of MAG that NB02 flagged as novel-lineage candidates, and are most likely in workflows NMDC has not yet fully processed into per-gene tables. [src: neon_mag_functional_discovery]

The cohort therefore over-represents water habitats. The report states that the H4b result generalizes within a water-skewed sub-cohort. It attributes the photosystem-heavy enrichment list to that bias, not to a unique feature of the field-only KO set across all NEON MAGs. The report records this as a generalizable pitfall in docs/pitfalls.md. [src: neon_mag_functional_discovery]

### Sensitivity of H4b to the missing 173 MAGs

The report computed four estimators to bound the dependence of H4b on the missing MAGs. [src: neon_mag_functional_discovery]

- Naive (observed only, n=73): median field-only KOs per MAG 371, median Jaccard 0.43, 100% of MAGs with ≥ 10 field-only KOs. [src: neon_mag_functional_discovery]
- Inverse-coverage-reweighted (effective n=218): median 319, median Jaccard 0.43, 100% with ≥ 10. [src: neon_mag_functional_discovery]
- Best-case imputation (missing MAGs = same-genus median): median 371, no Jaccard reported, 100% with ≥ 10. [src: neon_mag_functional_discovery]
- Worst-case (missing MAGs = 0 field-only): median 0, no Jaccard reported, 29.7% with ≥ 10. [src: neon_mag_functional_discovery]

A bootstrap 95% CI on the reweighted median field-only KO count, from 2,000 weighted resamples, was 180–384. It overlaps the naive 371 estimate. The report concludes that the central claim survives both reweighting and best-case imputation with essentially no change. The claim is that environmental MAGs carry hundreds of accessory KOs absent from the cultured pangenome. It places the realistic range for the missing cohort between the reweighted and best-case scenarios, and both fully support H4b. [src: neon_mag_functional_discovery]

The worst case is the only scenario where H4b fails. It assumes all 173 missing MAGs have zero field-only KOs, and the fraction with ≥10 falls to 29.7%, right at the pre-registered 30% falsification threshold. The report calls it biologically unrealistic. Of the five fully attrited soil genera, none is a known monoterpene-naïve or aldehyde-dehydrogenase-only lineage. Published Acidobacteriota genome content suggests they would carry substantial niche-specific accessory genes. [src: neon_mag_functional_discovery] See [[concepts/field-only-accessory-gene-content-absent-from-cultured-pangenomes]].

### Open work tied to these limits

The report could not tell whether pfam_annotation_gff and annotation_enzyme_commission fill the soil-genera gap left by annotation_kegg_orthology. Bounded SQL could not query their per-workflow coverage. It proposes a PySpark scan on JupyterHub, estimated at ~30 minutes. The scan would unlock the H4 re-analysis for the soil genera that currently drop out. [src: neon_mag_functional_discovery]

Other proposed follow-ups:
- data/05_top_field_only_candidates.tsv lists 15 MAGs whose accessory content most exceeds the cultured pangenome. These are testable hypotheses for cultivation or synthetic-construct work. [src: neon_mag_functional_discovery]
- A within-genus Mantel-like test of MAG-pair functional distance against GTDB-Tk ANI distance. It would distinguish uniformly diverged accessory content from habitat-stratified gene gain or loss. [src: neon_mag_functional_discovery]
- A curated full-length 16S phylogeny against SILVA NR99. It would test whether alkaline-soil NEON OTUs are genuinely more divergent or just less GTDB-represented. [src: neon_mag_functional_discovery]

## Limonene-pathway dissection and the false-positive enrichment

The report's first reading of a KEGG-module enrichment, limonene degradation in field-only MAGs, does not hold up once each step of the pathway is checked. The report calls the limonene framing largely an artifact. Its per-KO dissection of a 73-MAG cohort shows that the 14 cyanobacterial MAGs at one site were driven entirely by a housekeeping enzyme, and that the palsa-peat Acidobacteriota cannot initiate limonene catabolism. The report treats its pathway-class distribution as a lower bound. [src: neon_mag_functional_discovery]

### Initial signal and the dissection

The KEGG-module enrichment in NB04b first flagged M00322 (limonene degradation, limonene → β-ketoadipate) as field-only-enriched. The per-step dissection shows that the limonene framing is largely an artifact. The report instead points to K14731, an ε-lactone hydrolase (EC 3.1.1.83), carried by 15 LATE_ONLY MAGs, concentrated in soil Acidobacteriota, whose cultured pangenome accessory lacks the gene. The module enrichment also hides large differences in which pathway step each MAG encodes. KEGG ko00903 carries five informative KOs. [src: neon_mag_functional_discovery]

| KO | Role | Enzyme |
|---|---|---|
| K14733 | Entry (step 1) | (S)-limonene 1,2-monooxygenase, EC 1.14.13.107; oxidizes limonene to epoxide [src: neon_mag_functional_discovery] |
| K14732 | Step 1 alternative | limonene hydroxylase (carveol/perillyl branch), an alternative entry route [src: neon_mag_functional_discovery] |
| K10533 | Step 2 | limonene-1,2-epoxide hydrolase, EC 3.3.2.8; epoxide to diol [src: neon_mag_functional_discovery] |
| K14731 | Late | ε-lactone hydrolase, EC 3.1.1.83; opens lactone intermediates; broad-substrate, not limonene-exclusive [src: neon_mag_functional_discovery] |
| K00128 | Final / generic | NAD-dependent aldehyde dehydrogenase, EC 1.2.1.3; housekeeping, present in essentially every aerobic organism [src: neon_mag_functional_discovery] |

### Pathway classes in the cohort

| Class | MAGs | Content |
|---|---|---|
| GENERIC_ONLY | 43 | K00128 only. The limonene-degrader signal is a false positive. This class includes all 14 Planktothrix and Dolichospermum MAGs. [src: neon_mag_functional_discovery] |
| LATE_ONLY | 15 | K14731 ± K00128. These MAGs can process lactone intermediates but cannot initiate limonene oxidation. [src: neon_mag_functional_discovery] |
| PARTIAL_NO_HYDROLASE | 2 | Both are Bradyrhizobium. They carry the entry monooxygenase and the lactone hydrolase but lack the diol-forming step. They could initiate processing but need a partner. [src: neon_mag_functional_discovery] |
| OTHER (K10533 only) | 1 | A 13-2-20CM-66-19 MAG with the step 2 hydrolase only. [src: neon_mag_functional_discovery] |
| ENTRY_ONLY (K14733 only) | 1 | A Rubrivivax MAG with the entry point and nothing downstream. [src: neon_mag_functional_discovery] |
| FULL | 1 | One Mycobacterium MAG with entry, step 2 and late steps (5 KOs). [src: neon_mag_functional_discovery] |

The report lists the LATE_ONLY MAGs as concentrated in soil Acidobacteriota: Sulfotelmatobacter (4), Palsa-465 (3), Palsa-1447 (3), Acidoferrum (1), 13-2-20CM-66-19 (1), Terracidiphilus (1), Rhizomicrobium (1), Palsa-295 (0, generic-only) and Rubrivivax (1). The Bradyrhizobium KOs are also present in the cultured Bradyrhizobium pangenome, so they are not field-only. [src: neon_mag_functional_discovery] See [[concepts/field-only-accessory-gene-content-absent-from-cultured-pangenomes]].

### What this means for the biotech claim (H4)

None of the novel-genus MAGs carry the entry-point monooxygenase K14733. The palsa-peat Acidobacteriota's "field-only" KO is K14731, a broad-substrate enzyme that also acts on caprolactam, various Baeyer-Villiger products and other ε-lactones. The report therefore downgrades the novel limonene-degradation claim. The report states that these organisms cannot initiate limonene catabolism. They can only process downstream ring-opened intermediates supplied by other community members or by natural plant-litter lactones. [src: neon_mag_functional_discovery]

The only MAG with the full canonical limonene → β-ketoadipate pathway is a Mycobacterium MAG. Mycobacterium has been the workhorse for cultivated limonene biocatalysis for about 20 years, so the report finds no lineage novelty there. The report cites van Beilen 2005 (PMID 15811996) for Mycobacterium as the cultured reference limonene degrader. [src: neon_mag_functional_discovery] See [[entities/mycobacterium]].

Bradyrhizobium NEON MAGs carry K14733 at field abundance comparable to cultured representatives. The report flags them as additional candidate soil biocatalyst sources, but they are not novel relative to the cultured accessory. [src: neon_mag_functional_discovery] See [[entities/bradyrhizobium]] and [[concepts/biocatalyst-potential-of-uncultured-soil-bacterial-enzymes]].

### The cyanobacterial false positive

At NEON PRLA (Prairie Lake, ND), the M00322 enrichment contribution from 14 Planktothrix and Dolichospermum MAGs was driven entirely by K00128. None of these MAGs carries K14733, K07381, K07382 or even K14731. The report says this fits the cyanobacterial literature's framing of these organisms exclusively as terpene producers, not degraders. [src: neon_mag_functional_discovery]

The report draws a methodological lesson. Module-level enrichment should be cross-checked with per-KO step assignment before biological conclusions are drawn. A broad-substrate housekeeping enzyme, here an aldehyde dehydrogenase shared by dozens of pathways, can drive spurious module enrichment by itself. [src: neon_mag_functional_discovery] See [[concepts/module-level-enrichment-artifacts-from-broad-substrate-enzymes]].

### Caveat

The report treats the dissected pathway-class distribution as a lower bound. The full sub-Arctic peat soil cohort likely contains more novel limonene-pathway carriers that the annotation-coverage gap hides. [src: neon_mag_functional_discovery]

## Cold-active ε-lactone hydrolase biotech opportunity from palsa-peat MAGs

The report's per-step pathway dissection concluded that its limonene-degradation framing is largely an artifact. It found the commercially actionable signal in a different enzyme: K14731, ε-lactone hydrolase (EC 3.1.1.83, Enzyme Commission number), carried by 15 sub-Arctic palsa-peat soil Acidobacteriota MAGs (metagenome assembled genomes) whose cultured pangenome accessory lacks the gene. The biotech case rests on a targeted post-hoc literature review and on proposals the report makes. [src: neon_mag_functional_discovery] Related context: [[concepts/biocatalyst-potential-of-uncultured-soil-bacterial-enzymes]] and [[concepts/field-only-accessory-gene-content-absent-from-cultured-pangenomes]].

### The genomic signal

The K14731 enzymes from NEON Sulfotelmatobacter, Palsa-465, Palsa-1447 and Acidoferrum are real enzymes that the cultured pangenome accessory of those genera does not encode. The report calls them cold-active by virtue of their source habitat, Toolik palsa, with ~−10 °C mean annual temperature and pH ≈ 5.2. It proposes them as candidates for broad lactone biocatalysis, such as Baeyer-Villiger product processing, caprolactone chemistry and polyhydroxyalkanoate intermediate hydrolysis, and not only limonene-derived substrates. [src: neon_mag_functional_discovery] See [[entities/toolik-palsa-peat-site]].

The report treats the 15-MAG cohort as a lower bound. It says the full sub-Arctic peat soil cohort likely contains more novel lactone-hydrolase carriers hidden by annotation-coverage gaps. It also hypothesizes that many environmental Acidobacteriota carry uncharacterized LEH-family folds without KO (KEGG ortholog) annotations. [src: neon_mag_functional_discovery]

### Prior art and market

The report describes the lactone-hydrolase market as well established. It lists commercial-scale vitamin B5 manufacturing, Baeyer-Villiger product workup in monoterpene/flavor chemistry, zearalenone detoxification and emerging chiral-heterocycle synthesis. [src: neon_mag_functional_discovery]

- Vitamin B5: kinetic resolution of D/L-pantolactone is the canonical commercial use. [src: neon_mag_functional_discovery] The original Fuji Pharmaceutical process uses Fusarium oxysporum lactonase (Shimizu et al. 2001, PMID 11640988). [src: neon_mag_functional_discovery] A recent benchmark deracemized 1.25 M dl-pantolactone to D-pantolactone at 98.6% ee with 107 g/L/d productivity in a 3-enzyme Escherichia coli whole-cell cascade (Jin et al. 2023, PMID 37513182). [src: neon_mag_functional_discovery]
- Baeyer-Villiger workup: BVMOs produce lactones, and downstream hydrolases open them to ω-hydroxy acids. The report calls the BVMO plus lactone-hydrolase tandem established. [src: neon_mag_functional_discovery]
- Zearalenone: ZHD-class lactone hydrolases enable food/feed-safe detoxification (Yu et al. 2020, PMID 31760747). [src: neon_mag_functional_discovery]
- Chiral heterocycles: engineered Re-LEH performs Baldwin cyclizations with >99% conversion and 99:1 e.r. (Li et al. 2022, PMID 36535947). [src: neon_mag_functional_discovery]

Other literature the report cites:
- The canonical limonene → β-ketoadipate pathway is defined in Rhodococcus erythropolis DCL14 (van der Werf et al. 1999, PMID 10224006). [src: neon_mag_functional_discovery] Marmulla & Harder 2014 (PMID 25076942) review the four-enzyme route. [src: neon_mag_functional_discovery]
- Bioconversion precedents use oil/alkane-contaminated soil and hot-spring isolates. [src: neon_mag_functional_discovery] They include Mycobacterium HXN-1500 CYP153A6 (van Beilen et al. 2005) [src: neon_mag_functional_discovery], Pseudomonas putida (Cornelissen et al. 2013) [src: neon_mag_functional_discovery], a hot-spring metagenomic LEH (Ferrandi et al. 2015) [src: neon_mag_functional_discovery] and engineered yeast at 15.2 g/L (Ma et al. 2026). [src: neon_mag_functional_discovery] Ayoub et al. 2025 (PMID 41441891) is a recent comprehensive review. [src: neon_mag_functional_discovery]
- Free-living forest-soil Bradyrhizobium are known oligotrophic aromatic-carbon degraders (VanInsberghe et al. 2015). The report calls this supportive context, not direct evidence of limonene catabolism. [src: neon_mag_functional_discovery]

### The unfilled cold-active niche

The report's targeted post-hoc literature review concludes that cold-active or psychrophilic ε-lactone hydrolases are a published gap. Every characterized MlhB-class enzyme is mesophilic, every metagenomic LEH/MlhB discovery has targeted hot environments, and every engineering effort has pushed temperature upward. A focused PubMed, Google Scholar and bioRxiv search on 2026-05-22 returned zero hits coupling "cold-active" or "psychrophilic" with "lactone hydrolase" or EC 3.1.1.83. [src: neon_mag_functional_discovery]

- The prototype MlhB from R. erythropolis DCL14 is mesophilic, with T_opt ≈ 30 °C and pH optimum 9.5 (van der Vlugt-Bergmans & van der Werf 2001, PMID 11157238). [src: neon_mag_functional_discovery]
- Ferrandi et al. 2015 found two thermophilic LEHs with divergent stereoselectivity in hot-spring metagenomic libraries. [src: neon_mag_functional_discovery]
- Stojanovski et al. 2020 genome-mined 8 active enzymes, including 2 LEHs from mesophilic soil bacteria. The report treats this as a methodological precedent for sequence mining that is still mesophilic. [src: neon_mag_functional_discovery]
- Wijma et al. 2014 (PMID 24402331) raised Re-LEH apparent T_m from 50 to 85 °C with FRESCO design. [src: neon_mag_functional_discovery] The report states that no reciprocal cold-adaptation effort has been published. [src: neon_mag_functional_discovery]
- Yu et al. 2020 note that all published variants of closely related zearalenone lactone hydrolases lose activity rapidly above 55 °C. The report reads this as showing that no psychrophilic counterpart exists. [src: neon_mag_functional_discovery]

The report proposes that a cold-active variant would fill a genuine, currently unfilled niche. [src: neon_mag_functional_discovery]

### Proposed industrial uses

These are the report's proposals.

- Low-temperature pharmaceutical kinetic resolutions at 5–15 °C, because many lactone substrates racemize or volatilize at room temperature. [src: neon_mag_functional_discovery]
- Zearalenone-class detoxification in refrigerated food and feed supply chains, where mesophilic ZHD enzymes are inactive. [src: neon_mag_functional_discovery]
- PCL ring-opening or depolymerization at sub-ambient temperatures. The literature search returned no EC 3.1.1.83 hydrolases applied to PCL, which the report calls a white-space sub-niche. [src: neon_mag_functional_discovery]
- Cold-tolerant hosts. Limonene/lactone substrates are membrane-toxic to mesophilic Pseudomonas hosts above mid-30s °C, so the report proposes pairing cold-adapted enzymes with cold-tolerant Pseudomonas, Rhodococcus or Psychrobacter hosts. [src: neon_mag_functional_discovery]

### Concrete biotech-spin proposal

The proposal is anchored on the 15 LATE_ONLY K14731-carrying MAGs from the NEON Toolik palsa-peat site. [src: neon_mag_functional_discovery] It has these steps:

1. Sequence-first mining: extract K14731 and homologous LEH/MlhB Pfam-domain protein sequences from the 15 Toolik MAGs. [src: neon_mag_functional_discovery] The cohort is Sulfotelmatobacter ×4 [src: neon_mag_functional_discovery], Palsa-465 ×3 [src: neon_mag_functional_discovery], Palsa-1447 ×3 [src: neon_mag_functional_discovery], Acidoferrum ×1 [src: neon_mag_functional_discovery], 13-2-20CM-66-19 ×1 [src: neon_mag_functional_discovery], Terracidiphilus ×1 [src: neon_mag_functional_discovery], Rhizomicrobium ×1 [src: neon_mag_functional_discovery] and Rubrivivax ×1. [src: neon_mag_functional_discovery]
2. Heterologous expression in E. coli at 15 °C. Screen on (R)/(S) limonene-1,2-epoxide, pantolactone, ε-caprolactone and zearalenone. [src: neon_mag_functional_discovery]
3. Enrichment cultivation of archived samples at 5–10 °C on lactone substrates as sole carbon source, to isolate the source organisms. [src: neon_mag_functional_discovery] Toolik biosample nmdc:bsm-11-cypgnq21 (68.62°N, -149.63°W, pH 5.24, O horizon) is physically archived at the NEON Biorepository at Arizona State University. [src: neon_mag_functional_discovery]
4. Check the genome of Acidobacteriota strain JP12, a candidate cultured peat reference (Huber/Pester et al. 2026, PMID 41739071), for a K14731 homolog. [src: neon_mag_functional_discovery]
5. Extend integron-cassette mining to sub-Arctic peat or permafrost metagenomic libraries. Robinson et al. 2004 (PMID 15713477) demonstrated this approach in soil for LEH-superfamily folds (Bal32a structure). [src: neon_mag_functional_discovery] The report calls the extension methodologically established and aimed at an open niche. [src: neon_mag_functional_discovery]
6. Verify soil-cohort pfam_annotation_gff coverage on JupyterHub. Then re-run the dissection with Pfam PF03157 (LEH fold) and PF12697 (α/β-hydrolase fold-3) to broaden detection beyond KO assignments. [src: neon_mag_functional_discovery] See [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]].

## Data files, notebooks and scripts

The report provides generated data files and analysis notebooks. It generated a sample inventory, a workflow inventory, a MAG (metagenome assembled genome) inventory and a count matrix. [src: neon_mag_functional_discovery]

The sample inventory has 7,459 rows of per-biosample metadata, including coordinates, depth, pH, chemistry, environmental-scale terms and habitat. The workflow inventory has 14,255 per-workflow records. The MAG inventory has 7,298 rows with GTDB taxonomy, completeness, contamination, bin quality, habitat and lowest rank. The count matrix is 2,506 × 9,584, with workflows by prevalence-filtered KO (KEGG ortholog) counts. [src: neon_mag_functional_discovery]

Notebook 01 emits these inventories. Notebook 02 tests H1 on lineage novelty, habitat and soil pH. Notebook 03 tests H2 and H3 with PCoA (principal coordinates analysis), PERMANOVA (permutational multivariate analysis of variance), per-KO Welch tests and module enrichment. Notebook 04 holds the original H4 run, which was underpowered and is documented as a methodological dead-end. Notebook 04b is the proper per-MAG H4 test, which uses the members_id-to-gene_id join. Notebook 05 produces the 6-panel synthesis figure and findings summary. [src: neon_mag_functional_discovery]

The `data/*.tsv*` and `data/*.parquet` files are gitignored and can be regenerated. Notebooks, figures, the discovery JSON, the discovery summary and the markdown documents are committed. [src: neon_mag_functional_discovery]

## Caveats and Open Work

- The novelty–pH result cannot separate biological novelty from database coverage without full-length 16S phylogeny against an unbiased reference. [src: neon_mag_functional_discovery]
- The unregistered nested soil model, which would test the pH × horizon interaction, is left for follow-up. [src: neon_mag_functional_discovery]
- The H4b per-MAG analysis rests on a habitat-biased gap in the per-gene annotation tables, which excluded 173 of 246 target MAGs. [src: neon_mag_functional_discovery] The cohort is a non-random 30% subset: 73 of a 246-MAG target. [src: neon_mag_functional_discovery]
- Five soil genera with strong prior relevance to monoterpene or lactone catabolism returned no MAGs with per-gene KO data. [src: neon_mag_functional_discovery]
- The report treats the dissected pathway-class distribution as a lower bound, because the full sub-Arctic peat soil cohort likely contains additional novel limonene-pathway carriers hidden by the annotation-coverage gap. [src: neon_mag_functional_discovery]

## Slots Into

- [[concepts/lineage-novelty-and-reference-database-culture-bias-across-environmental-gradients]]: novelty rises with soil pH, and the report favors a reference-database explanation. [src: neon_mag_functional_discovery]
- [[concepts/habitat-and-soil-chemistry-structuring-of-metagenomic-functional-gene-content]]: habitat explains strongly, pH passes the 5% threshold and horizon does not. [src: neon_mag_functional_discovery]
- [[concepts/field-only-accessory-gene-content-absent-from-cultured-pangenomes]]: the community proxy gave a null and the per-MAG re-analysis supported the hypothesis. [src: neon_mag_functional_discovery]
- [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]]: per-gene KO coverage of 57% biases the cohort toward water. [src: neon_mag_functional_discovery]
- [[concepts/module-level-enrichment-artifacts-from-broad-substrate-enzymes]]: the M00322 limonene enrichment was driven by K00128 in the cyanobacterial MAGs. [src: neon_mag_functional_discovery]
- [[concepts/biocatalyst-potential-of-uncultured-soil-bacterial-enzymes]]: K14731 ε-lactone hydrolase in palsa-peat MAGs. [src: neon_mag_functional_discovery]
