---
type: "Summary"
description: "Summary of the project Pan-Bacterial Metal Fitness Atlas."
doc_type: "short"
full_text: "sources/metal_fitness_atlas__REPORT.md"
---
# Pan-Bacterial Metal Fitness Atlas

This page summarizes the Pan-Bacterial Metal Fitness Atlas. The report asked whether genes needed to survive metal stress are mostly core or accessory. Its answer is that they are enriched in the core genome, which contradicts the starting hypothesis. The evidence is direct statistics across 22 organisms and 14 metals, with a robustness check. Several metals have little organism coverage. The report proposes experiments to fill these gaps, for manganese, chromium, uranium, tungsten and rare earth elements, and for under-tested organisms. It also states a two-tier interpretation that it calls only partially supported. [src: metal_fitness_atlas] See also [[entities/metal-fitness-atlas]].

## Key Findings

### Core enrichment of metal-fitness genes

Metal-fitness genes are more core than baseline, and the result is robust to the checks the report ran. Across 22 organisms and 14 metals, genes with significant metal-stress fitness defects are 87.4% core versus 76.9% baseline (OR=2.08, p=4.3e-162). The report summarizes this as reversing the common assumption of accessory enrichment. This is the opposite of the initial hypothesis H1a, which predicted accessory enrichment for toxic-metal genes based on a prior DvH finding of 71.2% core for condition-specific heavy-metal genes. The report attributes the discrepancy to core cellular processes that metals disrupt (cell envelope, DNA repair, central metabolism), not specialized metal resistance mechanisms. It explains the prior 71.2% figure by that analysis isolating genes important only for metals, whereas the atlas captures all genes with any metal fitness defect. [src: metal_fitness_atlas] See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].

Metal-important genes are more core than baseline in 21 of 22 organisms, and 14 are significant at p<0.05. *P. fluorescens* FW300-N2E3 is the only organism with a negligible negative delta (-0.003, p=0.70). Core enrichment is individually significant for 12 of 14 metals. Cadmium (1 organism, delta=-0.010, p=0.92) is not significant, likely because of limited organism coverage. Uranium (2 organisms, delta=+0.035, p=0.34) is not significant, likely for the same reason. [src: metal_fitness_atlas]

Removing 4 duplicate *P. fluorescens* FW300 strains (keeping pseudo3_N2E3) reduces the analysis from 22 to 18 organisms. Enrichment stays at OR=2.065, p=5.9e-141, against OR=2.083, p=4.3e-162 with all organisms. The report concludes it is not driven by Pseudomonas overrepresentation. The report nonetheless lists multiple *Pseudomonas fluorescens* strains as a caveat, because they inflate apparent cross-species conservation. [src: metal_fitness_atlas]

### Essential versus toxic metals

Essential-metal tolerance genes (Fe, Mo, W, Se, Mn) show a mean core-fraction delta of +0.148, nearly double the toxic-metal delta of +0.081 (Mann-Whitney U=39, p=0.015, one-sided). [src: metal_fitness_atlas]

The per-metal conservation table gives these values (important genes, core fraction, delta, OR, p-value):

| Metal | Class | Important genes | Core fraction | Delta | OR | p |
|---|---|---|---|---|---|---|
| Manganese | essential | 30 | 1.000 | +0.198 | inf | 2.0e-03 [src: metal_fitness_atlas] |
| Zinc | toxic | 1,517 | 0.890 | +0.151 | 2.94 | 2.0e-49 [src: metal_fitness_atlas] |
| Molybdenum | essential | 302 | 0.950 | +0.148 | 5.32 | 1.3e-14 [src: metal_fitness_atlas] |
| Tungsten | essential | 303 | 0.947 | +0.145 | 4.98 | 5.3e-14 [src: metal_fitness_atlas] |
| Mercury | toxic | 106 | 0.934 | +0.132 | 3.62 | 1.6e-04 [src: metal_fitness_atlas] |
| Selenium | essential | 134 | 0.933 | +0.131 | 3.59 | 2.9e-05 [src: metal_fitness_atlas] |
| Iron | essential | 651 | 0.919 | +0.116 | 3.07 | 8.5e-18 [src: metal_fitness_atlas] |
| Aluminum | toxic | 1,381 | 0.898 | +0.107 | 2.37 | 1.2e-26 [src: metal_fitness_atlas] |
| Copper | toxic | 2,139 | 0.867 | +0.090 | 1.91 | 3.8e-27 [src: metal_fitness_atlas] |
| Nickel | toxic | 1,760 | 0.877 | +0.088 | 1.93 | 3.0e-22 [src: metal_fitness_atlas] |
| Cobalt | toxic | 1,859 | 0.859 | +0.072 | 1.67 | 8.1e-16 [src: metal_fitness_atlas] |
| Chromium | toxic | 262 | 0.710 | +0.060 | 1.33 | 4.0e-02 [src: metal_fitness_atlas] |
| Uranium | toxic | 178 | 0.685 | +0.035 | 1.18 | 3.4e-01 [src: metal_fitness_atlas] |
| Cadmium | toxic | 92 | 0.522 | -0.010 | 0.96 | 9.2e-01 [src: metal_fitness_atlas] |

Manganese has all 30 important genes in the core. The earlier per-metal deltas for zinc, molybdenum, tungsten and iron are +0.151, +0.148, +0.145 and +0.116. Uranium and cadmium are the two null results in this table. [src: metal_fitness_atlas]

### Interpretation: core robustness and a two-tier model

The report reads core enrichment as showing that metal tolerance is fundamentally about core genome robustness rather than accessory gene acquisition. It proposes that survival under metal stress depends on cell envelope integrity, DNA repair, protein quality control and central metabolism rather than specialized resistance genes. These are interpretations by the report. It calls its two-tier model only partially supported and in need of reframing. Tier 1 is core general stress response, the majority of metal fitness genes, conserved because of essential functions beyond metal tolerance. Tier 2 is a smaller accessory fraction giving specific resistance through efflux, sequestration or enzymatic detoxification, visible only after controlling for general stress response. [src: metal_fitness_atlas]

The report places its results against the literature. Core enrichment aligns with Borchert et al. (2019). It contradicts the assumption that metal resistance is primarily accessory (Li et al. 2017; Peng et al. 2022), though those studies focused on annotated resistance genes such as efflux pumps and czc operons, which are indeed accessory. The 1,182 conserved families extend Price et al. (2018), and the report calls the atlas the first cross-species metal fitness atlas. [src: metal_fitness_atlas]

### Metal fitness magnitude and experimental coverage

The Fitness Browser contains 559 metal-related experiments (8.2% of 6,804 total) covering 16 metals. The atlas has metal data for 31 organisms, of which 24 have fitness matrices. The report describes 383,349 gene × metal fitness records across 24 organisms and 14 metals. Six metals have cross-species coverage of at least 3 organisms: cobalt (27), nickel (26), copper (23), aluminum (22), zinc (17) and iron (3). Aluminum, cobalt and nickel are the three USGS (United States Geological Survey) critical minerals with broad coverage. DvH is the most metal-profiled organism, with 149 experiments across 13 metals. [src: metal_fitness_atlas] See [[concepts/metal-fitness-breadth-and-magnitude-across-metals-and-organisms]].

Of all gene × metal records, 3.3% (12,838 / 383,349) show significant defects (fit < -1, |t| > 4). The strict category comprises 5,667 metal-important genes (1.5%). Iron and essential-metal limitation give the highest important-gene fractions (12.3% for Fe, 11.2% for Mo/W), while toxic metals cluster around 2.7-4.4%. DvH has 1,366 metal-important genes, 49.8% of its genome across 13 metals. The cyanobacterium *Synechococcus elongatus* (SynE) is notably metal-sensitive, with 33.6% of genes important across just 2 metals. [src: metal_fitness_atlas]

### Conserved gene families and novel candidates

Of 2,891 ortholog groups with metal phenotypes, 1,182 are conserved across ≥2 organisms and 601 across ≥3 organisms. The report presents the 1,182 families as cross-species functional markers for metal biology. The most broadly conserved family, OG00128, spans 17 organisms and 9 metals. Families with metal phenotypes in more organisms tend to have higher pangenome conservation (% core), consistent with fundamental cellular processes. [src: metal_fitness_atlas] See [[concepts/conserved-metal-phenotype-gene-families-and-novel-metal-tolerance-candidates]].

The atlas identifies 149 novel metal-biology candidates: families with conserved metal phenotypes across ≥2 organisms but without full annotation. They break down into 89 truly unknown families, 43 with DUF/UPF domains (known structural domain, unknown metal role), and 17 with partial functional hints such as "transporter" or "hydrolase". These function predictions rest solely on cross-species fitness data. [src: metal_fitness_atlas]

### Metal-responsive ICA modules

ICA means independent component analysis. NB05 analyzed 19,453 module × metal-experiment records across 31 organisms, with module profiles standardized per module across all experiments. Another statement of the same analysis describes the z-scoring as across all experiments per organism. The two descriptions differ in the unit of standardization, and I give both as stated. The analysis identified 600 metal-responsive module records at |z| > 2.0, out of 19,453 records (3.1%). DvH leads with 47 responsive modules across 12 metals, while psRCH2 has 11 modules across 6 metals. The 183 responsive modules with conservation data have a mean core fraction of 0.826, consistent with core enrichment of metal-fitness genes. Their median is 0.929, so most are predominantly core. An initial attempt using raw activity scores from module_conditions.csv produced 0 responsive modules, because raw scores (max 0.96) are on a different scale than z-scores. Per-experiment profiles with z-normalization resolved this. [src: metal_fitness_atlas] See [[concepts/metal-responsive-ica-fitness-modules]].

## Pangenome-Scale Prediction

A signature of 1,286 KEGG KO terms from the conserved metal gene families was used to score all 27,702 pangenome species. Without normalization, species with large open pangenomes (*K. pneumoniae*, *P. aeruginosa*) dominate, reflecting genome size rather than metal biology. With normalization (metal clusters / total KEGG-annotated clusters), specialist bioleaching organisms emerge. *Leptospirillum* ranks at the 91st percentile, *Acidithiobacillus* at the 77th, *Marinobacter* at the 75th and *Sulfobacillus* at the 71st. The report calls Leptospirillum the highest-scoring bioleaching genus after normalization. *Geobacter sulfurreducens*, described as a model metal-reducing bacterium, scores at the 53rd percentile (normalized). Bioleaching genera as a group are not significantly enriched over background (Mann-Whitney p=0.17). This suggests metal-tolerance genes are broadly distributed rather than concentrated in specialists. The repertoire prediction failed validation: simple gene presence/absence does not predict metal tolerance, and the report says a regulatory or expression-based model is needed. The report says this echoes Rosconi et al. (2022), because gene essentiality is context-dependent. [src: metal_fitness_atlas] See [[concepts/pangenome-scale-prediction-of-metal-tolerance-from-gene-content]].

## Proposed Experiments to Close Coverage Gaps

The report states that six metals on the USGS critical minerals list have been tested in only 1-2 organisms, and proposes 5+ organisms each to enable the cross-species conservation analysis. [src: metal_fitness_atlas] The proposals below are the report's, not results. See [[concepts/metal-coverage-gaps-and-proposed-validation-experiments]].

| Target | Current coverage and result | Proposed RB-TnSeq organisms or rationale |
|---|---|---|
| Manganese | 1 organism (DvH), 100% core enrichment (delta=+0.198) [src: metal_fitness_atlas] | MR-1, Keio, Cup4G11, Putida, Caulo. [src: metal_fitness_atlas] Mn is a USGS critical mineral, and *Shewanella* MR-1 can reduce Mn(IV), so it would test whether metal reducers differ [src: metal_fitness_atlas] |
| Chromium | 2 organisms (DvH, psRCH2) [src: metal_fitness_atlas] | MR-1, Cup4G11, Keio, pseudo3_N2E3. [src: metal_fitness_atlas] Cr is a DOE priority contaminant [src: metal_fitness_atlas] |
| Uranium | 2 organisms (DvH, psRCH2). [src: metal_fitness_atlas] Delta=+0.035 (p=0.34) is nonsignificant, leaving neutrality versus underpowering unresolved [src: metal_fitness_atlas] | MR-1, ANA3, PV4, Cup4G11. [src: metal_fitness_atlas] U is the central ENIGMA contaminant, and MR-1 can reduce U(VI) [src: metal_fitness_atlas] |
| Tungsten | 1 organism (DvH), strong core enrichment (delta=+0.145) [src: metal_fitness_atlas] | Methanococcus_S2, Methanococcus_JJ, Keio, to test whether W dependence is unique to sulfate reducers. [src: metal_fitness_atlas] W is a USGS critical mineral and an essential cofactor for some enzymes [src: metal_fitness_atlas] |

Oak Ridge FW300 *Pseudomonas* strains were isolated from chromium-contaminated groundwater but have never been tested against chromate. [src: metal_fitness_atlas]

No rare earth element (REE) experiments exist in the Fitness Browser. The report describes REEs as the most strategically important critical minerals, with bioleaching and biorecovery a rapidly growing field. It proposes lanthanum chloride at 0.1-1 mM in Putida, Cup4G11, Keio and Marino to identify the first genome-wide REE tolerance gene set. *Pseudomonas putida* and *Gluconobacter* are studied for REE biosorption. It also proposes cerium chloride at 0.1-1 mM on the same panel. Cerium is the most abundant REE, and comparing La and Ce profiles would show whether tolerance uses a shared or element-specific gene set. [src: metal_fitness_atlas] See [[entities/rare-earth-elements]].

Two organisms have 54 novel metal candidate genes each but have only been tested against iron. The report proposes a standard metal panel to validate or refute the predictions. *Methanococcus maripaludis* S2 has 54 novel ortholog groups and iron-only testing. The report proposes Ni, Co, Cu, Zn, W and Mo tests, noting archaea are underrepresented in metal tolerance studies. It is a methanogenic archaeon needing Ni for hydrogenase and W/Mo for formylmethanofuran dehydrogenase. *M. maripaludis* JJ also has 54 novel ortholog groups and iron-only testing. The report proposes the same panel to reveal strain-specific metal adaptation. [src: metal_fitness_atlas] See [[entities/methanococcus-maripaludis]].

*Pseudomonas putida* KT2440 (Putida) has Fitness Browser fitness matrices but zero metal experiments, and is the only Fitness Browser organism with no metal data. It is a workhorse for bioremediation and metabolic engineering. The report proposes testing Co, Ni, Cu, Zn, Al, Cr and U to link the atlas to the engineering literature. Putida has the 5th-highest metal gene repertoire score among Fitness Browser organisms (0.707), so testing would validate or refute that prediction. [src: metal_fitness_atlas] See [[entities/pseudomonas-putida]].

For bioleaching, the report notes that the atlas cannot validate predictions for organisms without RB-TnSeq libraries. It proposes creating libraries for key bioleaching species to bridge the gap to industrial applications. *Acidithiobacillus ferrooxidans* is described as the #1 bioleaching organism, and no TnSeq data exists for any *Acidithiobacillus* species. RB-TnSeq under Fe, Cu, Co, Ni and Zn would give the first genome-wide functional map of bioleaching gene requirements. In *Geobacter sulfurreducens*, RB-TnSeq under Fe(III), Mn(IV) and U(VI) reduction would identify genes for extracellular electron transfer and metal transformation. In *Leptospirillum ferrooxidans*, RB-TnSeq under Fe(II) oxidation and acid conditions would reveal why the genus specializes in bioleaching environments. [src: metal_fitness_atlas]

If all were performed, the report projects the atlas would grow from 14 to 16+ metals (adding REEs) and from 24 to 27+ organisms with fitness data. Critical-metal coverage would rise from 1-2 organisms to 5+. Cross-species power for manganese, chromium, uranium and tungsten would move from suggestive to definitive. The 149 novel gene candidates could be directly validated in organisms where they are predicted to be important. [src: metal_fitness_atlas]

## Data and Methods

The report uses the kescience_fitnessbrowser tables genefitness, expcondition, experiment and ortholog for fitness scores, experiment metadata and cross-organism orthologs. It uses the kbase_ke_pangenome tables gene_cluster and eggnog_mapper_annotations for core/accessory classification and annotation. [src: metal_fitness_atlas] Its main output tables are listed below.

| Dataset | Rows | Content |
|---|---|---|
| metal_experiments.csv | 559 | all metal experiments by metal, organism, concentration [src: metal_fitness_atlas] |
| metal_experiments_analysis.csv | 379 | analysis subset excluding Platinum/Cisplatin [src: metal_fitness_atlas] |
| metal_fitness_scores.csv | 383,349 | per-gene per-metal fitness summaries [src: metal_fitness_atlas] |
| metal_important_genes.csv | 12,838 | genes with significant metal fitness defects [src: metal_fitness_atlas] |
| metal_conservation_stats.csv | 14 | core fraction statistics per metal [src: metal_fitness_atlas] |
| organism_conservation_stats.csv | 22 | core fraction statistics per organism [src: metal_fitness_atlas] |
| conserved_metal_families.csv | 1,182 | ortholog families with conserved metal phenotypes [src: metal_fitness_atlas] |
| novel_metal_candidates.csv | 149 | novel families classified by novelty type [src: metal_fitness_atlas] |
| metal_modules.csv | 19,453 | module × metal-experiment z-scored activity records [src: metal_fitness_atlas] |
| metal_module_conservation.csv | 183 | metal-responsive module conservation stats [src: metal_fitness_atlas] |
| sensitivity_analysis.csv | 2 | phylogenetic sensitivity results [src: metal_fitness_atlas] |
| metal_functional_signature.csv | 1,287 | KEGG/PFAM terms in the metal gene signature [src: metal_fitness_atlas] |
| species_metal_scores.csv | 27,702 | metal tolerance scores for all pangenome species [src: metal_fitness_atlas] |

## Caveats and Open Work

The conservation analysis covers 22 of 31 metal-tested organisms (71%). The 9 excluded organisms (Putida, Keio, SynE, Miya, Kang, BFirm, Cola, Ponti, Dino) lack Fitness Browser–pangenome links. The report considers systematic bias unlikely because they are taxonomically diverse. Separately, only 22 of 48 organisms have pangenome links, so 26 lack FB-pangenome mappings. [src: metal_fitness_atlas]

The cadmium and uranium null results likely reflect limited organism coverage. Metal coverage is uneven: cobalt and nickel were tested in 27 organisms, but uranium, chromium, mercury, cadmium, selenium and manganese in only 1-2, so rare-metal cross-species patterns reflect DvH and psRCH2 biology. There is no dose-response normalization: concentrations vary across organisms (nickel 0.01-2.0 mM), and effects depend on concentration relative to each organism's tolerance threshold. The metal-important definition is broad (fit < -1 OR n_sick ≥ 1, about 3.3% of genes), and most of these genes are general stress genes rather than metal-specific. Putatively essential genes (about 14.3% of protein-coding genes, about 82% core) lack insertions and are excluded, which the report says makes the observed core enrichment a conservative estimate. Novel-candidate predictions rest only on cross-species fitness data. The atlas cannot validate predictions for organisms without RB-TnSeq libraries. [src: metal_fitness_atlas]

The report proposes these next analyses:

- Repeat conservation analysis using only genes important for metals but not other stresses, to separate the core stress response from metal-resistance gene evolution. [src: metal_fitness_atlas]
- Use PaperBLAST, InterPro and AlphaFold structural prediction on the 89 truly unknown and 43 DUF-domain families. [src: metal_fitness_atlas]
- Normalize fitness effects by metal concentration relative to MIC for fair cross-species comparison. [src: metal_fitness_atlas]
- Apply phylogenetic independent contrasts to control phylogenetic non-independence. [src: metal_fitness_atlas]
- Replace count-based pangenome metal scores with per-species hypergeometric enrichment tests controlling total functional annotation content. [src: metal_fitness_atlas]
