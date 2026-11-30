---
type: "Summary"
description: "Summary of the project Harvard Forest Long-Term Warming — DNA vs RNA Functional Response."
doc_type: "short"
full_text: "sources/harvard_forest_warming__REPORT.md"
---
# Harvard Forest Long-Term Warming — DNA vs RNA Functional Response

This report examines the 25-year +5°C soil warming experiment at Harvard Forest Barre Woods (NMDC `nmdc:sty-11-8ws97026`, n=42 biosamples). It finds a real but modest community-level warming response that reproduces the published Actinobacteria-up, Acidobacteria-down result of DeAngelis et al. 2015. The originally proposed hypothesis H1, that RNA composition shifts more than DNA under warming, is not supported once a horizon × incubation confound is removed. The transcript pool is not more sensitive than the genome pool at this sample size and timepoint. The evidence comes from one site with small samples, and the report notes that all samples were collected on a single date. The report's author is Chris Mungall of Lawrence Berkeley National Laboratory (ORCID 0000-0002-6601-2165). [src: harvard_forest_warming]

## Key Findings

### Study design and data

The dataset has 42 biosamples in a factorial design: treatment (control vs heated) × horizon (organic vs mineral) × incubation (direct vs lab-incubated). The data source is NMDC study `nmdc:sty-11-8ws97026`, whose PI is Jeffrey Blanchard at U. Massachusetts Amherst. The DNA cohort has n=28 (mineral direct + organic incubated). The RNA cohort has n=39 (full mineral direct + organic direct + organic incubated). Coverage is unbalanced because the NMDC pipeline did not produce metagenomes from organic-direct or some mineral-direct samples, which drives the H1 sensitivity caveat. [src: harvard_forest_warming]

The report draws on study, biosample, workflow-linkage and metabolite-identification tables in `nmdc_metadata`. It also uses `nmdc_results` tables for kraken2 taxonomy, GTDB-Tk MAG (metagenome assembled genome) taxonomy, KEGG KO annotations, Pfam domains and assembly QC (quality control). [src: harvard_forest_warming]

The analysis notebooks cover these steps:
- `04_dna_vs_rna_divergence.ipynb` runs a paired n=25 PERMANOVA on DNA and RNA KO pools and a Procrustes alignment test. [src: harvard_forest_warming]
- `05_c_cycling_enrichment.ipynb` runs per-KO differential abundance by pool and horizon, Fisher's exact enrichment of a curated 62-KO list, and the H1 sensitivity analysis in direct samples. [src: harvard_forest_warming]
- `06_horizon_interaction.ipynb` compares per-KO log2 FC between organic and mineral horizons, classifies horizon-specific responders, and tests C-cycling enrichment in those classes. [src: harvard_forest_warming]
- `07_metabolite_view.ipynb` computes per-sample ChEBI counts and per-ChEBI Fisher's exact heated-versus-control tests. [src: harvard_forest_warming]
- `08_synthesis.ipynb` produces the multi-panel summary figure. [src: harvard_forest_warming]

### Community composition

Organic-horizon phyla change modestly, and the mineral horizon shows no phylum-level change after FDR (false discovery rate). Actinobacteria rise and Acidobacteria fall in organic soil. This signal is recoverable from kraken2 read-based taxonomy at q<0.05 in 14+14 samples. The report states that the q=0.049 organic-horizon signal directly reproduces the 16S-amplicon and metagenome-based warming signature of the same Harvard Forest research team. The test was a per-phylum Welch t-test on kraken2 read-based relative abundance, with n=14 control + 14 heated direct samples and BH-FDR (Benjamini-Hochberg false discovery rate) across phyla × horizon. All analyses use only the `nmdc_metadata` and `nmdc_results` tables. [src: harvard_forest_warming]

| Organic-horizon phylum | Control | Heated | log2 FC | q (BH) |
|---|---|---|---|---|
| Actinobacteria | 0.249 | 0.315 | +0.341 | 0.049 [src: harvard_forest_warming] |
| Acidobacteria | 0.035 | 0.024 | −0.549 | 0.049 [src: harvard_forest_warming] |
| Cyanobacteria | 0.0032 | 0.0026 | −0.305 | 0.072 [src: harvard_forest_warming] |
| Proteobacteria | 0.654 | 0.605 | −0.111 | 0.088 [src: harvard_forest_warming] |
| Verrucomicrobia | 0.0058 | 0.0041 | −0.513 | 0.088 [src: harvard_forest_warming] |

PERMANOVA (permutational multivariate analysis of variance) on Bray-Curtis genus distances gives treatment R²=7.6% (p=0.069). Horizon explains R²=30.6% (p=0.0002). The treatment × horizon 4-cell model gives R²=41% (p=0.0002). [src: harvard_forest_warming]

### DNA versus RNA (H1)

In the paired n=25 subset with both DNA and RNA, treatment pseudo-F was 3.12 in DNA (R²=11.9%, p=0.020). In RNA it was 0.76 (R²=3.2%, p=0.60), which seemed to contradict H1 in the opposite direction. That subset confounds horizon with incubation, because every organic sample is incubated and every mineral sample is direct. [src: harvard_forest_warming]

A sensitivity analysis on direct samples only has no incubation confound. In it, DNA × mineral has n=14, F=1.75, R²=12.7%, p=0.081. RNA × mineral has n=11, F=1.15, R²=11.4%, p=0.254. RNA × organic has n=14, F=1.33, R²=10.0%, p=0.190. The report concludes that DNA and RNA pools show comparable treatment R² (10-13%). It states that both pools show ~10-13% treatment R² once the confound is removed. The report says the sensitivity check shows the apparent DNA-vs-RNA imbalance is largely a horizon × incubation artifact. To its knowledge this is the first explicit paired-sample comparison of DNA-pool and RNA-pool warming-response variance at Harvard Forest. [src: harvard_forest_warming]

The report proposes several explanations:
- Compositional turnover may have caught up. The plots have been heated since ~1991, and 25 years is more than enough time, in the report's view, for genome content to reflect warming-selected lineages. [src: harvard_forest_warming]
- DeAngelis et al. (2015) and Pold et al. (2016) document strong genome-content shifts at this site over the same period. [src: harvard_forest_warming]
- Single-timepoint RNA carries diurnal and microspatial noise, since all samples were collected on 2017-05-24. [src: harvard_forest_warming]
- The DNA pool integrates over years, so the report argues it is a cleaner readout of the chronic +5°C signal. [src: harvard_forest_warming]
- The metatranscriptome assembly recovered 14,302 distinct KOs (KEGG orthologs) versus 12,863 in the metagenome. [src: harvard_forest_warming] The report proposes this richer rare-organism repertoire raises per-KO variance and lowers power to detect treatment shifts. [src: harvard_forest_warming]
- Chronic substrate depletion could globally down-regulate the transcriptome, leaving no preferred axis of treatment-driven RNA variance. [src: harvard_forest_warming]
- The comparable-R² verdict does not rule out an early transient where RNA leads DNA. The report argues that on multi-decadal timescales the two pools converge in magnitude. [src: harvard_forest_warming]

The report describes its comparable DNA and RNA response as in tension with Roy Chowdhury et al. (2021), who found a larger transcript-level effect. It cautions that sampling timepoint, replication and analytical pipeline differ. Roy Chowdhury et al. is the closest published methodological precedent, using Harvard Forest organic and mineral metatranscriptomes under heated and control treatments. They report a larger treatment effect on KEGG transcripts than on CAZymes (carbohydrate-active enzymes), with ~68% of differentially expressed CAZyme transcripts upregulated in heated soils. The report notes that this upward CAZyme response is consistent with its own chitinase up-result. [src: harvard_forest_warming]

See [[concepts/dna-versus-rna-pool-sensitivity-to-environmental-perturbation]].

## Carbon-cycling genes

The report says its strongest mechanistic RNA signals are methanotrophy genes (pmoA/pmoB) and glyoxylate-cycle genes (icl + ms), not the canonical CAZymes that the published 5°C-respiration narrative would predict. Methanotrophy signals are directional and consistent across horizons, and both glyoxylate signals have p=0.037 in heated mineral soil. [src: harvard_forest_warming]

A curated 62-KO C-cycling list was tested for enrichment in heated-up KOs (q<0.10, log2 FC > 0). The list covers CAZymes, peptidases, TCA (tricarboxylic acid) cycle, β-oxidation, aromatic catabolism, methane and C1. DNA × organic showed significant enrichment, and the other three pool × horizon tests did not. [src: harvard_forest_warming]

| Pool × horizon | C-cycling hits | Other hits | Fisher OR | one-sided p |
|---|---|---|---|---|
| DNA × organic | 5 / 57 | 428 / 12,806 | 2.78 | 0.042 [src: harvard_forest_warming] |
| DNA × mineral | 0 / 57 | 2 / 12,806 | 0.0 | 1.0 [src: harvard_forest_warming] |
| RNA × organic | 0 / 57 | 0 / 14,245 | NaN | 1.0 [src: harvard_forest_warming] |
| RNA × mineral | 0 / 57 | 0 / 14,245 | NaN | 1.0 [src: harvard_forest_warming] |

No individual RNA-pool KO survives FDR (q<0.10) at n=11+11 across 14K KOs. The specific carbon-cycling RNA-pool signals below have nominal p-values only and do not survive FDR across 14K KOs. The report calls them biologically directional and consistent across horizons, with the multiple-testing burden precluding FDR significance. [src: harvard_forest_warming]

| KO | Gene | Horizon | log2 FC | nominal p |
|---|---|---|---|---|
| K10944 | pmoA | organic | +0.730 | 0.009 [src: harvard_forest_warming] |
| K10945 | pmoB | organic | +0.669 | 0.012 [src: harvard_forest_warming] |
| K10944 | pmoA | mineral | +0.743 | 0.029 [src: harvard_forest_warming] |
| K10945 | pmoB | mineral | +0.880 | 0.054 [src: harvard_forest_warming] |
| K01637 | aceA / icl | mineral | +0.460 | 0.037 [src: harvard_forest_warming] |
| K01638 | aceB / glcB | mineral | +0.268 | 0.037 [src: harvard_forest_warming] |
| K01183 | chiA | organic | +0.236 | 0.074 [src: harvard_forest_warming] |
| K00382 | lpdA | organic | −0.161 | 0.021 [src: harvard_forest_warming] |

### Published context for the gene signals

The report cites Zhang et al. (2024) as a precedent for methanotrophy. Its pmoA/pmoB upregulation in both horizons is unexpected for an aerated temperate forest. In subtropical forest +4°C warming experiments, net CH₄ uptake increased 12-61% across soil depths and high-affinity USCα methanotroph relative abundance rose at 0-10 cm. The report reads this as supporting the interpretation that warming-induced moisture decrease increases CH₄ availability to methanotrophs. [src: harvard_forest_warming]

It cites Aliyu et al. (2016) for coordinated icl/aceA + aceB/glcB upregulation as a published Actinobacteria signature of stress or C2-substrate utilization. The report calls the heated-mineral RNA glyoxylate signature, in soil where Actinobacteria are enriched, mechanistically self-consistent. It describes the methanotrophy-up plus glyoxylate-up RNA signature as previously unreported at this site, though both have published precedents elsewhere. [src: harvard_forest_warming]

Other cited literature frames the composition result. DeAngelis et al. (2015, Front. Microbiol.) report Actinobacteria, Alphaproteobacteria and Acidobacteria as the phyla with the strongest warming responses across 5/8/20-year warmed plots, most pronounced in the organic horizon. Pold et al. (2016, AEM) show warming increases the fraction of carbohydrate-degrading genes affiliated with Actinobacteria. Choudoir et al. (2025, mSphere) find heated-plot Harvard Forest isolate genomes enriched in central carbohydrate and N metabolism, with reduced codon usage bias. The report treats this as relevant to reading its DNA-level Actinobacteria enrichment as sub-clade selection, not only a compositional shift. [src: harvard_forest_warming]

## Horizon interaction (H3)

Most warming responses are horizon-specific, with ~39% of DNA KOs organic-only, mineral-only, or sign-flipping. Correlations of KO responses across horizons are weak. For DNA, Pearson r is 0.075 (p=1.78e-17) and Spearman ρ is 0.216 (p=2e-134). For RNA, Pearson r is 0.034 (p=6e-5) and Spearman ρ is 0.120 (p=4e-47). The curated C-cycling list is not differentially enriched in any horizon-specific class (OR<1, p>0.87 everywhere), consistent with pmoA/pmoB rising in both horizons. The report concludes that H3 holds genome-wide, but curated C-cycling categories are not the primary driver of the horizon × warming interaction. [src: harvard_forest_warming]

## Metabolites

Heated mineral samples have fewer detectable metabolites, 155 vs 167 ChEBI per sample (MW p=0.012). That is a ~7% drop. The report reads reduced richness as consistent with faster substrate turnover under warming. It calls the drop qualitatively consistent with published substrate-depletion models. In that literature, Melillo et al. (2017, Science) document a 4-phase oscillating soil-C loss trajectory under +5°C warming. Domeignoz-Horta et al. (2022, GCB), on 28-year warmed plots, argue that reduced substrate quantity and quality, not thermal acclimation, drives the apparent warming response. [src: harvard_forest_warming]

| Group | Mean ChEBI count | MW p vs control |
|---|---|---|
| Control mineral | 167 ± 9 [src: harvard_forest_warming] | — |
| Heated mineral | 155 ± 4 [src: harvard_forest_warming] | 0.012 |
| Control organic | 173 ± 6 [src: harvard_forest_warming] | — |
| Heated organic | 160 ± 13 [src: harvard_forest_warming] | 0.209, same direction [src: harvard_forest_warming] |

At the per-ChEBI level no individual metabolite passes BH-FDR at this sample size, though several have nominal Fisher p<0.10. [src: harvard_forest_warming] Three examples from the per-ChEBI Fisher tests:
- ChEBI:71028 is heated-only (11/11 vs 6/11), p=0.035. [src: harvard_forest_warming]
- ChEBI:30918 is control-only (0/11 vs 6/11), p=0.012. [src: harvard_forest_warming]
- ChEBI:27967 is heated-enriched, OR=12 (10/11 vs 5/11), p=0.063. [src: harvard_forest_warming]

ChEBI label resolution is left as follow-up because the project does not query external ontologies. [src: harvard_forest_warming]

## Caveats and Open Work

- The paired DNA/RNA result is confounded by horizon and incubation. [src: harvard_forest_warming]
- The study has a single timepoint (2017-05-24), so it cannot detect seasonal effects, which Shinfuku et al. 2024 show are substantial at this site. [src: harvard_forest_warming]
- The RNA results come from one sampling date and are limited by multiple testing across 14K KOs at n=11+11. [src: harvard_forest_warming]
- Omics sample sizes (n=28 metagenome, n=39 metatranscriptome) limit per-KO FDR power across 12-14K KOs. [src: harvard_forest_warming]
- The carbon-cycling RNA signals have nominal p-values only. [src: harvard_forest_warming]
- Metatranscriptome KO data from contig annotations measure transcript-pool composition, not TPM-quantified expression. Contig-level annotation count approximates relative transcript abundance but is biased by assembly quality. [src: harvard_forest_warming]
- All organic-horizon DNA samples are lab-incubated, because the NMDC pipeline did not produce direct organic DNA. Incubation cannot be cleanly factored out of the organic-horizon DNA analysis. [src: harvard_forest_warming]
- Quantitative metabolomics, NOM and proteomics are absent because the project excludes `nmdc_arkin` tables. Equivalent layers exist in `nmdc_arkin.{nom_gold, metabolomics_gold, proteomics_gold}` and could be added if scope expands. [src: harvard_forest_warming]
- `abiotic_features` is all zeros for these samples, an NMDC parsing artifact for this study. No soil temperature, pH or nitrogen measurements exist in the KBase Data Lakehouse, and the +5°C treatment label is the only environmental contrast. [src: harvard_forest_warming]
- The explanations for H1's failure are proposals from the report. [src: harvard_forest_warming]
- The organic heated metabolite drop is not significant. [src: harvard_forest_warming]
- ChEBI label resolution remains follow-up work. [src: harvard_forest_warming]

### Next analyses the report proposes

- Add `nmdc_arkin` quantitative NOM, metabolomics and proteomics layers to strengthen H2. The report calls quantitative SOM chemistry the most direct complement to its gene-level findings. [src: harvard_forest_warming]
- Resolve ChEBI labels for top differential metabolite hits with an ontology resolver, and run pathway enrichment against KEGG modules. [src: harvard_forest_warming]
- Run a cross-study meta-analysis with NMDC SPRUCE peatland `nmdc:sty-11-33fbta56` and Alaskan permafrost thaw `nmdc:sty-11-db67n062` to test whether the methanotrophy-up signature reproduces across sites. [src: harvard_forest_warming]
- Identify which MAGs in the 298-MAG cohort carry the upregulated pmoA/pmoB, and test whether they are USCα methanotrophs or distributed across phyla. [src: harvard_forest_warming]
- Test the hypothesis that warming activates a ruderal community subset characterized by Actinobacteria, glyoxylate-cycle-active organisms and methanotrophy, by cross-linking to Choudoir et al. 2025 pangenome data. [src: harvard_forest_warming]

## Slots Into

- [[concepts/warming-response-of-soil-microbial-community-composition]]: Actinobacteria rise and Acidobacteria fall in organic soil, with no mineral phylum change. [src: harvard_forest_warming]
- [[concepts/dna-versus-rna-pool-sensitivity-to-environmental-perturbation]]: DNA and RNA treatment R² are comparable once the confound is removed. [src: harvard_forest_warming]
- [[concepts/functional-gene-responses-to-soil-warming]]: C-cycling enrichment appears only in DNA × organic, and the RNA signals are nominal. [src: harvard_forest_warming]
- [[concepts/soil-metabolite-richness-under-warming-and-substrate-depletion]]: heated mineral samples have fewer detectable metabolites. [src: harvard_forest_warming]
