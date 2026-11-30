---
type: "Concept"
description: "Whether metal tolerance scores are higher for isolates from contaminated environments, and how small groups, culture-collection bias, taxonomy matching and tiny phenotype subsets limit that test."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/discoveries.md", "summaries/lab_field_ecology__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pitfalls.md"]
aliases: ["Validating metal-tolerance predictions against culture-collection metadata"]
---
# Isolation-environment validation of genome-predicted metal tolerance

BacDive isolates from contaminated environments have higher genome-predicted metal tolerance scores, and the difference grows with expected metal exposure. The evidence is thin at the top: the strongest group has only 10 isolates, and the phylum-stratified signal holds in two phyla but not in the other two. [src: bacdive_metal_validation, discoveries] A separate test at Fitness Browser species scale found no correlation (Spearman rho ~ -0.02, p > 0.8), but that test had an effective sample of 20 independent species and the report calls it underpowered. [src: metal_cross_resistance] The test uses [[entities/bacdive]] culture-collection metadata and the [[entities/metal-fitness-atlas]] score. See also [[summaries/bacdive_metal_validation__REPORT]].

## Literature Context

The candidate papers show that bacteria from metal-contaminated sites often carry metal resistance genes, but none tests the corpus's question directly. That question is whether a genome-predicted tolerance score is higher for culture-collection isolates from contaminated environments. Single-isolate genomic studies describe resistance in strains from contaminated sites. *Acinetobacter johnsonii* RB2-047 came from a gold mine. It showed minimum inhibitory concentrations of 500 mg/L for copper and nickel, 1,500 mg/L for lead and 250 mg/L for zinc. It had few metal resistance genes but many chromosomal efflux transporter genes, and inhibiting efflux lowered tolerance to Zn and Ni but not to Cu and Pb [PMID 37973678](https://pubmed.ncbi.nlm.nih.gov/37973678/). Two isolates from the Savannah River Site, Stenotrophomonas strain 3 and Pseudomonas strain 8, showed metal-specific growth profiles that matched genes such as copA, cnrA, NiCoT, zitB and czcA [PMID 42577006](https://pubmed.ncbi.nlm.nih.gov/42577006/). Eight Rhodanobacter strains from the Oak Ridge aquifer had diverse metal resistance genes, with 7 to 34% in genomic islands, which suggests horizontal gene transfer [PMID 35107332](https://pubmed.ncbi.nlm.nih.gov/35107332/). *Cupriavidus metallidurans* CH34 carries resistance operons on two megaplasmids [PMID 19582590](https://pubmed.ncbi.nlm.nih.gov/19582590/). Reviews describe the mechanisms and the genetic basis of resistance [PMID 31022608](https://pubmed.ncbi.nlm.nih.gov/31022608/), [PMID 26860944](https://pubmed.ncbi.nlm.nih.gov/26860944/).

Some candidates do compare conditions. A study of three estuaries with differing contamination found that Zn was the dominant filter on bacterial assemblages. Its 44 MAGs (metagenome-assembled genomes) carried genes including cusA, znuB and zntA, and the weight of efflux versus sulfate reduction differed between habitats [PMID 42575174](https://pubmed.ncbi.nlm.nih.gov/42575174/). A 120-day remediation study of lead-zinc smelter soils at three contamination levels found that resistance persisted. Bioavailable metals fell by 42%-65%, but resistance did not decline and metal and antibiotic resistance co-occurred [PMID 41848047](https://pubmed.ncbi.nlm.nih.gov/41848047/). These are community-level, gene-level or case-level observations. They do not use culture-collection metadata or a normalized genome score.

The corpus's main result is consistent with this literature in direction. BacDive isolates from contaminated environments score higher, and the effect grows from industrial (d=+0.20) to heavy metal contamination (d=+1.00). The candidate papers do not test that gradient, so the dose-response pattern is an extension. The heavy-metal estimate rests on only 10 isolates, and the corpus says power was barely sufficient. The overall contamination group (n=176) and the significant phylum strata (85 Pseudomonadota and 62 Actinomycetota contamination isolates) are larger. The null Bacillota and Bacteroidota strata (19 and 5 isolates) are small, so they cannot separate biology from power. The Actinomycetota and Pseudomonadota results fit the candidates, which describe mostly Pseudomonadota isolates (Acinetobacter, Pseudomonas, Stenotrophomonas, Rhodanobacter) and Bacillota only in a Lysinibacillus remediation strain [PMID 38575034](https://pubmed.ncbi.nlm.nih.gov/38575034/).

The corpus's cautions are novel relative to these papers. These include the 56.6% species-matching loss, the 20-species Fitness Browser null (rho ~ -0.02, p > 0.8) and the 24-record phenotype subset, which was inconclusive. The candidate papers also suggest that horizontal transfer and efflux, not only core gene content, shape tolerance. That sits in some tension with the corpus's explanation that between-species differences in core gene count drive the signal. The corpus does not resolve this.

## Isolation environment and score

Heavy metal contamination isolates score a full standard deviation above the environmental baseline (Cohen's d = +1.00, Mann-Whitney p=0.006, n=10). [src: bacdive_metal_validation, discoveries] The environmental baseline has median=0.187 and mean=0.195. [src: bacdive_metal_validation] The report reads this as validating the Metal Fitness Atlas prediction method. [src: bacdive_metal_validation, discoveries] It also concludes that isolates from metal-contaminated environments carry more metal tolerance gene content than isolates from uncontaminated environments. [src: bacdive_metal_validation] [[entities/cohen-s-d-effect-size]] is the effect-size measure used throughout.

The effect is dose-dependent: heavy metal (+1.00) > waste/sludge (+0.57) > all contamination (+0.43) > industrial (+0.20). [src: bacdive_metal_validation, discoveries] The report takes this as support that environments with higher expected metal concentrations produce isolates with higher predicted tolerance. Each comparison uses about 5,000 baseline isolates. [src: bacdive_metal_validation]

| Environment | n | Median score | Mean score | Median delta | Cohen's d | p |
|---|---|---|---|---|---|---|
| Heavy metal contamination | 10 | 0.240 | 0.236 | +0.053 | +1.00 | 0.006 [src: bacdive_metal_validation] |
| Waste/sludge | 305 | 0.219 | 0.218 | +0.032 | +0.57 | <0.0001 [src: bacdive_metal_validation] |
| All contamination | 176 | 0.215 | 0.211 | +0.028 | +0.43 | <0.0001 [src: bacdive_metal_validation] |
| Industrial | 796 | 0.199 | 0.202 | +0.012 | +0.20 | <0.0001 [src: bacdive_metal_validation] |
| Host-associated | 12,086 | 0.194 | 0.201 | +0.007 | +0.14 | <0.0001 [src: bacdive_metal_validation] |

The host-associated result contradicts the report's hypothesis H1d, which predicted lower scores for host-associated bacteria because of reduced metal exposure. Host-associated bacteria instead score slightly but significantly higher (d=+0.14, p<0.0001). [src: bacdive_metal_validation, discoveries] The report attributes this likely to genome-size confounding from large-genome Pseudomonadota pathogens such as Pseudomonas, Klebsiella and Acinetobacter. [src: bacdive_metal_validation] It proposes that these strains have more KEGG-annotated gene clusters, which inflates the normalized score. [src: discoveries] Normalizing by annotated clusters reduces but does not eliminate the effect, because metal tolerance functions correlate with total metabolic complexity. The report argues this does not undermine H1a-H1c, since the contamination signal (d=+0.43-1.00) is much larger than the host-associated one. The score is genome-size-normalized (`metal_score_norm`), which matters because Pseudomonadota tend to have larger genomes. Without normalization, the signal could partly reflect genome size. [src: bacdive_metal_validation] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Taxonomy control

Phylum-stratified analysis tests whether contamination isolates simply belong to phyla with higher scores. Within Pseudomonadota, the dominant phylum, contamination isolates still score higher than environmental isolates. [src: bacdive_metal_validation] The signal is real in Pseudomonadota and Actinomycetota but absent in Bacillota and Bacteroidota. [src: bacdive_metal_validation, discoveries]

| Phylum | Contamination n | Environmental n | Delta | p |
|---|---|---|---|---|
| Pseudomonadota | 85 | 5,655 | +0.040 | <0.001 [src: bacdive_metal_validation] |
| Actinomycetota | 62 | 772 | +0.035 | <0.001 [src: bacdive_metal_validation] |
| Bacillota | 19 | 492 | -0.012 | 0.285 [src: bacdive_metal_validation] |
| Bacteroidota | 5 | 156 | -0.008 | 0.456 [src: bacdive_metal_validation] |

The report says this shows the score captures metal adaptation beyond phylogenetic structure, at least in the two most-sampled phyla. The Bacillota and Bacteroidota groups are small. The report offers two explanations. Biology: Pseudomonadota and Actinomycetota include major soil bacteria exposed to metals, while Bacillota and Bacteroidota are primarily gut-associated. Power: contamination isolates from those phyla are rare in BacDive, which is biased toward Pseudomonadota. It says both fit the data and are not mutually exclusive. [src: bacdive_metal_validation] See also [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].

The report reconciles this with the finding that metal tolerance genes are 88% core. Core enrichment is a within-species pattern, whereas between-species variation in total metal gene count creates the environmental signal. It asserts that species with larger core genomes encoding more metal functions score higher and are more likely to occur in contaminated environments. [src: bacdive_metal_validation]

## Power and small groups

The heavy-metal group is small. For n=10 against about 5,000 baseline isolates, the minimum detectable effect at 80% power is approximately d=0.93. The observed d=1.00 barely exceeds this, so power was just enough. The effect-size estimate is therefore imprecise, and a larger heavy metal dataset is needed to estimate it precisely. [src: bacdive_metal_validation] The research plan referenced n=31 heavy metal isolates, but only 10 matched pangenome species with scores after the species-name bridge. [src: bacdive_metal_validation, pitfalls] The pitfalls digest draws the lesson that plans should not assume a full BacDive category will survive matching, and that post-matching sample sizes and power should be computed before interpreting results. [src: pitfalls]

## Culture-collection bias and matching loss

BacDive holds culturable, described strains, not the full diversity of environmental bacteria, and metal-tolerant extremophiles may be under-represented. Species-level matching left 55,107 strains (56.6%) unmatched. The report attributes this mainly to GTDB using different species boundaries than LPSN/DSMZ. [src: bacdive_metal_validation] See [[concepts/coverage-and-bias-in-linking-strain-phenotype-databases-to-pangenomes]] and [[concepts/linking-isolate-and-strain-records-to-reference-genome-databases]].

A related bias appears in subsurface work: the oak_ridge_cultivation_gap report identifies ~40% Patescibacteria representation in subsurface MAGs (metagenome assembled genomes) versus near-zero in cultured collections as the single largest taxonomic bias in cultivation-based subsurface genomics. [src: oak_ridge_cultivation_gap]

## Test at Fitness Browser species scale

A later report (metal_cross_resistance) tried the same validation with multi-metal tolerance scores for Fitness Browser (FB) organisms. The scores did not correlate with BacDive isolation from metal environments at the FB species scale (Spearman rho ~ -0.02, p > 0.8). This limits how far the positive BacDive result generalizes to small organism sets, though the report treats it as an expected null. [src: metal_cross_resistance]

The validation set was corrected to exclude 2 organisms without tier classification data, azobra and BFirm, which had <3 metals. It also collapsed multiple FB strains of a species into one entry, including 5 P. fluorescens strains sharing the same BacDive pool. After matching and collapsing, the effective sample size was 20 independent species, which the report considers far too small for a meaningful correlation test. Matching used genus+species substring search, which is imprecise for genus-only identifications such as Acidovorax sp., so fuzzy matches need caution. [src: metal_cross_resistance]

The report states that the earlier bacdive_metal_validation project showed metal-tolerance prediction needs pangenome-scale analysis (42K strains, Cohen's d = +1.0) to reach statistical power. It lists the FB-scale validation (n = 26) as underpowered against the Metal Fitness Atlas at 42K strains. A proper test would apply the KEGG/PFAM mapping approach to cross-resistance gene signatures across 27K species. The report proposes exactly this, validated against BacDive polymetallic isolation environments. [src: metal_cross_resistance]

## Phenotype subsets and other checks

Only 24 BacDive metal utilization records (iron, manganese, arsenate, chromate, cobalt, zinc) matched to strains with scores. With 8 positive and 16 negative results the comparison is underpowered (p=0.14, d=-0.57). Positive utilizers had lower scores, but this nonsignificant direction should not be over-interpreted. The report calls this phenotype validation inconclusive. It suggests the BacDive API (application programming interface) may hold further metal tolerance data, such as MIC and growth inhibition, absent from the current table. [src: bacdive_metal_validation]

A companion BacDive report finds H1a (Gram-negative species have higher scores) supported univariately (d = -0.61) but phylogenetically confounded. It calls H1f (H₂S producers tolerate Zn, Cu, Cd) unreliable, since only 8 negatives likely inflate d = -0.87. Taxonomy alone explains 35.4% of metal tolerance variance and phenotype alone 16.3%. Combined they give R² = 34.5%, slightly worse than taxonomy alone. Phenotype features add nothing beyond taxonomy (Delta R² = -0.009). Scores are genome-based predictions, so these associations are phenotype-to-genome, not phenotype-to-phenotype. [src: bacdive_phenotype_metal_tolerance] See [[summaries/bacdive_phenotype_metal_tolerance__REPORT]].

## Relation to field data

At Oak Ridge, lab metal tolerance from the Fitness Browser and field abundance correlated suggestively but not significantly (rho=0.50, p=0.095, n=11 genera). [src: bacdive_metal_validation] The lab_field_ecology report says the trend is in the predicted direction but power is limited by the small number of genera. [src: lab_field_ecology] The report calls the BacDive analysis stronger evidence for the same hypothesis at larger scale (n=10 for heavy metal, n=176 for all contamination, d=+0.43-1.00). It attributes the difference in significance to BacDive's larger sample size. [src: bacdive_metal_validation] See [[concepts/laboratory-fitness-as-a-predictor-of-field-abundance]].

In the microbeatlas_metal_ecology report, community weighted mean (CWM) metal diversity was significantly higher in contaminated FW wells at ENIGMA ORFRC (Oak Ridge Field Research Center) Track B (Kruskal-Wallis p=0.0001). The report calls this consistent with the hypothesis that contaminated subsurface environments select genera with broader metal resistance repertoires. It cannot test within-category heterogeneity, such as marine versus freshwater habitats, because MicrobeAtlas lacks finer environment classifications; that would need niche breadth recomputed with a revised taxonomy. [src: microbeatlas_metal_ecology]

## Open Directions

- Collect more heavy metal isolates, for example by expanding the species bridge beyond exact GTDB names. This would narrow the d=+1.00 estimate and recover some of the 31 planned isolates.
- Add more contamination isolates from Bacillota and Bacteroidota. This would separate the real-biology explanation from the power explanation for the null phyla.
- Pull MIC and growth-inhibition data from the BacDive API. This would give a larger direct phenotype test than the 24 matched records.
- Fit models with genome size and phylum as covariates, using the host-associated group as a negative control. This would test whether the genome-size inflation explains d=+0.14.
- Predict multi-metal tolerance across 27K species from cross-resistance signatures and test against BacDive polymetallic isolation sites. This would replace the 20-species FB-scale null with a powered test.
- Recompute MicrobeAtlas niche breadth with a finer environment taxonomy. This would test within-category heterogeneity.
