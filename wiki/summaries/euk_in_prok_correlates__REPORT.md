---
type: "Summary"
description: "Summary of the project Metadata Correlates of Eukaryotic Contamination in NMDC Prokaryote-Targeted Metagenomes."
doc_type: "short"
full_text: "sources/euk_in_prok_correlates__REPORT.md"
---
# Metadata Correlates of Eukaryotic Contamination in NMDC Prokaryote-Targeted Metagenomes

This report asks which metadata correlate with eukaryotic reads in NMDC prokaryote-targeted metagenomes. It uses GOTTCHA2 classifications from 2,759 ReadbasedAnalysis runs across 9 studies. Eukaryotic DNA is common and mostly photosynthetic in origin. The strong environment signal across studies is largely study/batch confounding, and it holds up only within a single study. The evidence comes from one standardized public collection, NMDC, and one usable classifier. The report's headline is a cautionary methodological result: eukaryotic fraction is so strongly structured by study/batch that cross-study metadata-correlate analysis over-claims. [src: euk_in_prok_correlates]

## Key Findings

### Prevalence and source of eukaryotic reads

Eukaryotic reads are common, zero-inflated and skewed. 77% of runs carry detectable eukaryotic reads, and 23% have none. The median fraction is 2.7% and the mean is 13.3%. 20% of runs exceed 20% eukaryotic, or one run in five. The response is GOTTCHA2 relative eukaryotic abundance, summing Eukaryota and plastid at superkingdom rank per run. [src: euk_in_prok_correlates]

Among runs with detectable eukaryotic reads, plastid DNA (deoxyribonucleic acid) is a median 100% of the eukaryotic signal. The report concludes that photosynthetic DNA, not animal-host DNA, dominates. [src: euk_in_prok_correlates] Sources differ by matrix:

| Matrix | Eukaryotic detection | Plastid share of eukaryotes | Main source |
|---|---|---|---|
| Aquatic (freshwater) | 99.5% | 1.00 | algal plastid [src: euk_in_prok_correlates] |
| Terrestrial (soil) | 55.7% | 0.43 | mixed plant plastid and soil fungi/protists [src: euk_in_prok_correlates] |
| Plants (roots) | 100% | 0.03 | root-associated non-plastid fungi/protists [src: euk_in_prok_correlates] |

The report reads this as co-sampled photosynthetic environmental DNA, not laboratory or animal-host contamination. It proposes that magnitude is set at collection by what is physically in the sample and how much microbial biomass dilutes it. It cites the near-absence of any platform or depth effect once environment is considered. [src: euk_in_prok_correlates]

### Cross-study association is confounded by study

Eukaryotic fraction differs strongly across matrices (Kruskal–Wallis H=77.8, p=1.3×10⁻¹⁷), and all pairwise matrix contrasts pass BH-FDR (Benjamini-Hochberg false discovery rate). The report labels this strong but confounded. The reason is that each biome is ~80–100% nested within a single study, so environment cannot be separated from study/batch. [src: euk_in_prok_correlates]

Two caveats limit this test. Once Unknown/missing metadata is excluded, ecosystem_type reduces to Soil, Freshwater and Roots. Its test is then identical to the matrix test and is not independent confirmation. An earlier version kept the Unknown bucket, which has the highest median eukaryotic fraction. It reported an inflated p≈10⁻⁵⁰, which the report removed as a missingness artifact. [src: euk_in_prok_correlates]

Gradient-boosted models make the confounding concrete [src: euk_in_prok_correlates]:

| Model (euk_logit) | R² |
|---|---|
| study_id only, random CV (cross-validation; batch ceiling) | 0.24 [src: euk_in_prok_correlates] |
| environment, random CV | 0.35 [src: euk_in_prok_correlates] |
| environment, GroupKFold out-of-study | −0.30 [src: euk_in_prok_correlates] |
| environment + sequencing, GroupKFold | −0.39 [src: euk_in_prok_correlates] |

Environment explains no more variance than study_id alone. With whole studies held out, it does worse than predicting the mean. The report says the model does not generalize across studies. Out-of-study detection AUC (area under curve) is 0.56, about chance. Adding platform and depth metadata does not help. The report warns that a naive cross-collection regression would find a strong but largely spurious, batch-driven association. It concludes that metadata-field-resolved correlate analysis of eukaryotic fraction is feasible only under batch control. [src: euk_in_prok_correlates]

Depth shows the same limit. Across studies, measured depth correlates negatively with eukaryotic fraction (Spearman ρ = −0.29, p=5.2×10⁻⁷, n=292 runs with measured depth). Shallower samples carry more eukaryotic DNA. This is not batch-controlled. The measured-depth runs come from a handful of non-soil studies, and the dominant NEON soil study records no depth, so it is suggestive only. The NEON soil study has zero non-null depth values, so depth is not part of the batch-controlled result. [src: euk_in_prok_correlates]

### Within-study signal in NEON soil

Restricting to one NEON soil metagenome study (1,186 runs, one sampling program, constant protocol/batch) holds protocol and batch constant. The control is the best available, not randomized, because env_local_scale and geography may track sampling-campaign sub-batches. The environment signal then appears real. Aboveground vegetation and geography clearly drive soil eukaryotic content, with Arctic tundra and herbaceous/wetland soils exceeding temperate forest/cropland. [src: euk_in_prok_correlates] See [[concepts/within-study-environmental-drivers-of-eukaryotic-dna-in-soil-metagenomes]].

- **Vegetation:** across 11 env_local_scale levels, Kruskal H=119.1, p=7.6×10⁻²¹. [src: euk_in_prok_correlates]
- **Vegetation medians:** sedge/forb herbaceous soil 23% [src: euk_in_prok_correlates], emergent wetland 14% [src: euk_in_prok_correlates], dwarf scrub 13% [src: euk_in_prok_correlates], evergreen forest 2%. [src: euk_in_prok_correlates] The fraction is ≈0 in deciduous forest, cropland and pasture. [src: euk_in_prok_correlates]
- **Geography:** across 47 sites, Kruskal H=310.4, p=2.4×10⁻⁴⁶. [src: euk_in_prok_correlates]
- **Arctic tundra:** the highest sites are Utqiaġvik 30% [src: euk_in_prok_correlates], Caribou-Poker Creeks 22% [src: euk_in_prok_correlates] and Toolik 17%. [src: euk_in_prok_correlates] Temperate forests are 2–8%. [src: euk_in_prok_correlates]

Local environment plus geography predict eukaryotic fraction with within-study 5-fold R² = +0.17 ± 0.06. This contrasts with the cross-study out-of-study R² = −0.30. The report calls it a genuine fine-scale environment effect. It interprets the result as aboveground photosynthetic input largely setting soil metagenome eukaryotic content. [src: euk_in_prok_correlates]

### Relation to the literature

The report places its findings against published work. Its matrix/biome and photosynthetic-dominance findings align with Eisenhofer, Alberdi & Woodcroft (2026, mSystems, PMID 41854267, PubMed identifier), who report biome-specific prokaryotic fraction across 136,284 metagenomes. They also align with Sobolev et al. (2025, IJMS, PMID 41373768), who show sample matrix with extraction kit drives eukaryotic admixture. The plastid/chloroplast dominance matches Chevokina et al. (2025, Front Plant Sci, PMID 41560914) and plant-host-depletion literature including Wang et al. (2026, Plant Biotechnol J, PMID 41078118). Anthony et al. (2024, Environ Microbiome, PMID 39095861) likewise attribute poor soil metagenome resolution to plant/eukaryotic DNA. [src: euk_in_prok_correlates]

The batch-confounding result qualifies Eisenhofer et al.'s cross-collection biome correlate, because within NMDC a biome correlate is inseparable from study/batch. It connects to Salter et al. (2014, BMC Biology, PMID 25387460), who treat biomass/batch as the master variable. It also connects to Ortiz-Chura et al. (2024, Anim Microbiome, PMID 39456104), who quantify metadata and structure limitations of public collections (>40% missing basic fields). The within-study vegetation/geography effect aligns with Holm et al. (2025, Environ Microbiome, PMID 40708004), which links vegetation, land use and geography to soil microbial variation. [src: euk_in_prok_correlates]

To the authors' knowledge, this is the first attempt to regress a measured eukaryotic read fraction against collection, processing and sequencing metadata within a standardized public multi-omics collection (NMDC). The report contributes a reusable run-level eukaryotic-fraction pipeline over NMDC nmdc.results, direct evidence that cross-study environment correlates are batch-confounded, and a batch-controlled within-study estimate. [src: euk_in_prok_correlates]

### Method notes

Zero inflation and batch structure led the report to use non-parametric tests (Kruskal–Wallis, Mann–Whitney with BH-FDR) or cross-validated gradient boosting with GroupKFold by study. It recommends GOTTCHA2, which is plastid- and eukaryote-aware, to measure eukaryotic fraction. Kraken2 and Centrifuge Eukaryota signals are ≈0 because their NMDC reference databases are prokaryote-restricted, which leaves GOTTCHA2 as the only usable estimator. Kraken's only eukaryotic kingdom is Metazoa/human. [src: euk_in_prok_correlates] See [[concepts/classifier-and-database-limits-for-estimating-eukaryotic-read-fraction]].

Data sources: nmdc_results supplies the gottcha2, kraken2 and centrifuge report files for per-run read-based taxonomy and eukaryotic fraction. nmdc_metadata supplies biosample_set, biosample_to_workflow_run, biosample_set_associated_studies, data_generation_set* and instrument_set for predictors and study linkage. kbase_nmdc_arkin supplies gottcha_gold, kraken_gold, centrifuge_gold and omics_files_table for the initial classifier snapshot and feasibility scan. [src: euk_in_prok_correlates]

Practical advice on handling the data:
- Native nmdc.results tables are keyed by data_object_id/workflow_run_id. They link to biosamples and studies through biosample_to_workflow_run and biosample_set_associated_studies, and this links 99%+ of classified runs. [src: euk_in_prok_correlates]
- The taxonomy tables are large (kraken2_classification_report ~29M rows). Aggregate each classifier to one row per workflow_run_id before joining metadata. [src: euk_in_prok_correlates]
- NMDC pools biosamples in 1,067/2,759 runs, so biosample-level joins inflate n through pseudoreplication. Analyse at the workflow_run_id level. [src: euk_in_prok_correlates]

## Caveats and Open Work

- The cross-study environment and depth associations are confounded by study/batch. [src: euk_in_prok_correlates]
- The report recommends that any cross-collection metadata-correlate analysis control for study/batch, for example with GroupKFold by study or within-study contrasts. Otherwise it will over-claim. [src: euk_in_prok_correlates]
- NMDC read-based taxonomy spans only ~9 studies, with one soil study ≈43% of runs, so the cross-study generalization test is under-powered. [src: euk_in_prok_correlates] The data-landscape scan found no on-system source with per-sample eukaryotic read fraction across many studies: MGnify here is a MAG (metagenome assembled genomes) catalog, SPIRE/GEM/Tara are MAG collections, and EMP (Earth Microbiome Project) is 16S. [src: euk_in_prok_correlates]
- The within-study result is demonstrated for one soil study only and may not extend to aquatic or host-associated collections. [src: euk_in_prok_correlates] Even within that study, env_local_scale and geography may track sampling-campaign sub-batches, so the control is the best available, not randomized. [src: euk_in_prok_correlates]
- NMDC does not populate DNA-extraction kit, size fractionation/filtration, host-depletion method or library-prep fields, so wet-lab factors cannot be tested. [src: euk_in_prok_correlates] Processing booleans in biosample_to_workflow_run are near-constant, with has_filtration all false. [src: euk_in_prok_correlates] Host depletion and extraction kit, the strongest literature levers, remain in the unmeasured residual. [src: euk_in_prok_correlates]
- Only GOTTCHA2 yields a usable eukaryotic fraction. [src: euk_in_prok_correlates] Its values are database-dependent and should be read as relative/ordinal, not calibrated absolute contamination. [src: euk_in_prok_correlates]
- 1,067 of 2,759 runs pool multiple biosamples and inherit metadata from a single representative biosample (MIN(biosample_id)). [src: euk_in_prok_correlates] Differing local metadata among pooled biosamples adds label noise, a conservative bias that can only weaken associations, not manufacture them. [src: euk_in_prok_correlates]

Next analyses the report proposes:
- Break the batch confound with a many-study raw-read resource such as the SPF corpus (136K metagenomes / thousands of studies), or compute eukaryotic fraction across a broader collection, to allow a properly powered cross-study analysis. [src: euk_in_prok_correlates]
- Extend the within-study design to aquatic and plant-associated NMDC studies, testing whether the vegetation/geography effect generalizes beyond soil [src: euk_in_prok_correlates] and whether the algal-plastid versus root-fungal source split holds within batch-controlled cohorts. [src: euk_in_prok_correlates]
- Acquire wet-lab metadata (extraction kit, host-depletion method, size fraction) to test the literature levers NMDC omits. [src: euk_in_prok_correlates]
- Calibrate GOTTCHA2 eukaryotic fraction absolutely against a spike-in or SPF estimate, moving from ordinal to calibrated estimates. [src: euk_in_prok_correlates]

## Slots Into

- [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]]: environment R² falls from 0.35 under random CV to −0.30 out-of-study, and the nesting of biomes within studies explains why. [src: euk_in_prok_correlates]
- [[concepts/within-study-environmental-drivers-of-eukaryotic-dna-in-soil-metagenomes]]: vegetation and geography effects within the NEON soil study, with within-study R² = +0.17 ± 0.06. [src: euk_in_prok_correlates]
- [[concepts/sources-and-prevalence-of-eukaryotic-contamination-in-prokaryote-targeted-metagenomes]]: 77% of runs have detectable eukaryotic reads, and the signal is mostly plastid. [src: euk_in_prok_correlates]
- [[concepts/classifier-and-database-limits-for-estimating-eukaryotic-read-fraction]]: the Kraken2 and Centrifuge reference databases are prokaryote-restricted, so GOTTCHA2 is the usable estimator. [src: euk_in_prok_correlates]
- [[concepts/unmeasured-wet-lab-metadata-as-a-limit-on-contamination-correlates]]: NMDC leaves extraction kit, host depletion, size fraction and library prep unpopulated. [src: euk_in_prok_correlates]
