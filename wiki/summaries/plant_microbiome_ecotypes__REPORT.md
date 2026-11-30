---
type: "Summary"
description: "Summary of the project Plant Microbiome Ecotypes — Compartment-Specific Functional Guilds and Their Genetic Architecture."
doc_type: "short"
full_text: "sources/plant_microbiome_ecotypes__REPORT.md"
---
# Plant Microbiome Ecotypes — Compartment-Specific Functional Guilds and Their Genetic Architecture

This report asks how plant compartments shape the functional gene content of plant-associated bacteria, how beneficial and pathogenic genes sit in the pangenome, and how well marker-based cohorts hold up under adversarial review. Its main answer is that most effects are smaller or narrower than the first-phase results suggested. Plant compartments shift functional profiles by about 6% of variance. Most plant-associated species carry both beneficial and pathogenic markers. Only a few markers and two species-level host associations survive the strictest tests. The genome census behind the study covered 293,059 GTDB r214 genomes. [src: plant_microbiome_ecotypes]

## Key Findings

### Phase 1 headline magnitudes were inflated and the report replaced them

Several early effect sizes did not survive review. The compartment PERMANOVA R² of 0.527 fell to a refined location-only R² of 0.060 (permutation p = 0.001, 999 permutations, 607 plant-compartment species). The combined location-plus-dispersion R² is 0.071, and about 84% of that effect is genuine centroid shift. H1 is judged weakly supported, and the per-function enrichments are not contradicted. The genus-pair complementarity effect, Cohen's d = −7.54, became |d| ≈ 0.4 in the corrected analysis. Most of that change came from the formula, and the redundancy direction is unchanged. The corrected genus pairs remain slightly less complementary than random pairs (permutation p < 0.001). In the same pattern, the circular 92.7% genus-level validation was replaced by an 18-species curated panel. [src: plant_microbiome_ecotypes]

### Beneficial genes are mostly core, pathogenic genes sit nearer baseline, and HGT evidence is mixed

Beneficial gene clusters were 64.6% core, against 45.2% for pathogenic clusters (p=3.4e-125) and a genome-wide baseline of 46.8%. T4SS, coronatine toxin and effector clusters were strongly singleton-enriched. The report explains this with positive selection and host-pathogen arms races, which are suggestions only. Loper et al. found Pseudomonas biocontrol traits largely accessory, which contrasts with this result. The report suggests taxonomic scope as the reason. The HGT (horizontal gene transfer) proxies point both ways. Transposase co-occurrence is strong (OR=15.95). Markers have a singleton enrichment ratio of only 0.78. MGnify genera that are plant-associated carry more mobile elements (median 3.7 vs 2.8 per genome). The report labels H4 partial and says proxies limit what it can conclude. Cross-species context variation did not differ significantly between pathogenic and beneficial markers (Kruskal-Wallis p=0.122). [src: plant_microbiome_ecotypes]

### Plant-enriched gene families: most signal is taxonomic, a small core is not

Of 5,671 ortholog groups tested, 5,341 were significantly associated with plant status. The report reads that near-saturation as taxonomic divergence, not plant-specific enrichment. After phylum-level control, 50 OGs remained significant. Of these, 48 remained after adding genome size. Family-level control was intractable, and genus-level effects were not run. All 50 OGs are annotated and none is hypothetical. The report reads their themes as rhizosphere metabolic competitiveness, but it has no mechanism-level proposals. [src: plant_microbiome_ecotypes]

### Dual-nature is common, but the label does not discriminate

Most plant-associated species carry both beneficial (PGP) and pathogenic markers, and the refined 17-marker panel gave 78.7% dual-nature. The report reads this as biologically real. The rate depends on method. Across all species, not only plant-associated ones, the rate was 60.3% under NB02 (15,474/25,660 species) and 25.2% under NB07. The report says the NB02 rate overestimates genuine duality and that the NB07 rate depends on arbitrary weights. The rate also depends on genome size. Plant species in the bottom genome-size quartile are 54% dual-nature, against 87% in the top three quartiles. At species level, all 14 beneficial and pathogenic ground-truth species were labeled dual-nature, so the categorical label cannot separate them. Only the continuous pathogenicity ratio separates them weakly (medians 0.50 vs 0.60, Mann-Whitney p = 0.027, N = 7 vs 7). The report calls this a small effect at a small sample size. [src: plant_microbiome_ecotypes]

### Few markers and few species-level signals survive strict phylogenetic controls

Standard genus fixed-effects logistic regression did not converge. A genus-cluster-robust GLM without L1 shrinkage then found 8 of 14 markers significant at q<0.05, and it agreed with the L1 model on 13 of 14. Within-genus shuffling kept only 3 of 15 markers: nitrogen fixation, ACC deaminase and T3SS. T3SS is marginal, because 200 permutations under-resolve the p-value and no multiple-testing correction was applied. MGnify independently supports T3SS enrichment in rhizosphere biomes. Within species, 5 of 17 testable species (29%) show subclade segregation (H7, weak support). Two of 9 species show robust host specialization: Xanthomonas campestris on Brassica and Xanthomonas vasicola on Zea mays. An earlier null for H7 came from a genome-ID mismatch. [src: plant_microbiome_ecotypes]

### Annotation and data gaps

Of 22 marker Pfams audited, 12 are absent from `bakta_pfam_domains` despite abundance in InterProScan. The report gives a reduced Pfam profile set in bakta as the likely cause. The original zero-hit query had a separate cause, which was versioned Pfam IDs. The report closed its five adversarial-review issues on 2026-04-25. [src: plant_microbiome_ecotypes]

## Compartment effects on functional profiles of plant-associated bacteria

Plant compartments shift the functional profiles of plant-associated bacteria by a small but real amount. The refined analysis puts the location-only effect at about 6% of variance. The report judges hypothesis H1 weakly supported. The original PERMANOVA R² of 0.527 was largely an artifact of a few genome-rich species, and the report replaced it with the refined estimate. The per-function enrichments stand. [src: plant_microbiome_ecotypes]

### Earlier headline result and its replacement

An earlier result held that the compartment-specific enrichment (R²=0.53) fit plant compartments acting as ecological filters. The report replaced it. The original NB04 PERMANOVA on the Phase 1 25-marker panel gave R² = 0.527 (pseudo-F = 235.1, p = 0.001). NB14 then excluded the top-3 genome-rich species per compartment. R² fell to 0.072, an 86% loss, and stayed significant at p = 0.001. The report calls the original value an inflated-magnitude artifact of the Phase 1 panel and of the few genome-rich species that dominated the distance matrix. The dominant clades were rhizobial and Pseudomonas. [src: plant_microbiome_ecotypes]

The refined analysis covered all 607 root, rhizosphere and phyllosphere species. It used the refined 17-marker v2 panel and Jaccard distance. PERMANOVA gave pseudo-F = 23.2, p = 0.001 (999 permutations) and R² = 0.071. This matches NB14's exclude-top-3 result of 0.072. The report attributes the drop from 0.527 to the marker panel and genome-count distribution, not to sample size. [src: plant_microbiome_ecotypes]

### Location versus dispersion

Most of the residual effect is a true shift in centroid location. db-RDA on PCoA scores gave location-only R² = 0.060 (permutation p = 0.001, 999 permutations). A further claim gives the value as 0.0595. The location fraction was 0.060 / 0.071 = 84%. The report concludes that the 0.071 effect is real and not mainly a dispersion artifact. About 84% is genuine location shift and 16% is dispersion heterogeneity. [src: plant_microbiome_ecotypes]

PERMDISP confirmed dispersion heterogeneity among compartments (F = 15.6, p = 0.001). [src: plant_microbiome_ecotypes] Mean centroid distances were:

| Compartment | Mean centroid distance |
|---|---|
| Root (tightest) | 0.452 [src: plant_microbiome_ecotypes] |
| Phyllosphere (intermediate) | 0.503 [src: plant_microbiome_ecotypes] |
| Rhizosphere (most variable) | 0.528 [src: plant_microbiome_ecotypes] |

The report states that root, rhizosphere and phyllosphere are functionally distinct in centroid terms, with a small effect of ~6% of variance. Because PERMDISP was significant, it treats PERMANOVA R² as an upper bound. An earlier NB08 PERMDISP test also found significant between-cohort dispersion heterogeneity (H=33.12, p=3.0e-7). That meant the R²=0.53 might partly reflect variance differences. [src: plant_microbiome_ecotypes]

### Per-function enrichments

The report describes 1,136 plant-associated species. They span the four named compartments plus Plant_other. The named compartments hold root 292, rhizosphere 160, phyllosphere 157 and endophyte 29. [src: plant_microbiome_ecotypes] In NB04, Fisher's exact tests found 69 of 96 marker × compartment combinations significant (q<0.05). [src: plant_microbiome_ecotypes] In that original framework, root species showed these enrichments:

- ACC deaminase, OR (odds ratio) = 69.3. [src: plant_microbiome_ecotypes] The report links this to ethylene modulation in root colonization. [src: plant_microbiome_ecotypes]
- T3SS (type III secretion system), OR = 65.6. [src: plant_microbiome_ecotypes]
- Nitrogen fixation, OR = 14.5. [src: plant_microbiome_ecotypes]
- Quorum sensing, OR = 24.1. [src: plant_microbiome_ecotypes]

Phyllosphere species were enriched in T3SS with OR=10.7. The report says T3SS serves both pathogenic injection and beneficial symbiotic signaling, such as rhizobial Nod factor delivery. It states that the revised decomposition does not contradict these per-function enrichments. Only the headline magnitude of the multivariate R² was inflated. The compartment effect remains supported by the 69/96 Fisher result. The same NB14 run found that only 3/15 markers survived the strict within-genus label-shuffling null. These were nitrogen fixation, ACC deaminase and T3SS. [src: plant_microbiome_ecotypes]

### Literature consistency and prediction

Sphingomonas and Methylobacterium dominated the phyllosphere. The report says this matches Knief et al. (2012), who identified methylotrophy as the defining phyllosphere function. Rhizobium, Mesorhizobium and Bradyrhizobium were root-dominant genera and well-characterized nitrogen fixers. The report says this validates its compartment classification pipeline. It says its H1 signatures align with Trivedi et al. (2020) and Knief et al. (2012) and extend them to a genome-scale analysis of 1,136 species. Thirty plant-associated genera were profiled in detail. A Random Forest using 25 binary markers predicted compartment (root, rhizosphere, phyllosphere) with 64.4% accuracy. This is above the 33% random baseline but far from deterministic, which the report reads as compartment being one of several factors shaping marker profiles. [src: plant_microbiome_ecotypes]

### Limits

- The planned genus-level logistic-regression phylogenetic control was not completed because of a code error (undefined `logit` import). The H1 enrichments are therefore not phylogenetically controlled beyond the PERMANOVA test. [src: plant_microbiome_ecotypes] The report documents this issue and uses PERMANOVA rather than logit as the primary compartment-profiling test. [src: plant_microbiome_ecotypes]
- GapMind pathway completeness was 0% at the core level across all compartments. The report suggests the core-level threshold is too stringent for this broad taxonomic comparison. [src: plant_microbiome_ecotypes]

## Core versus accessory architecture of beneficial and pathogenic genes

Beneficial plant-growth-promoting (PGP) gene clusters are mostly core-genome, while pathogenic gene clusters sit near the genome-wide baseline for core fraction. Several specific functions, including T4SS, coronatine toxin and effectors, are strongly accessory or singleton-enriched. The report treats this as support for its hypothesis H2. The statistics are direct measurements across pangenome species, but the report offers the selection and arms-race explanations as suggestions, and one earlier study disagrees. [src: plant_microbiome_ecotypes]

### Core fractions by cohort

Beneficial clusters had a 64.6% core fraction. That exceeds both the genome-wide baseline of 46.8% and the pathogenic clusters' 45.2%. The baseline is the fraction of all gene clusters across all pangenome species that their own species pangenomes classify as core. The report's table gives each cohort's core and singleton percentages. Pathogenic clusters had a lower singleton percentage (31.0) than the baseline (35.3), so the cohort-level table does not show singleton enrichment for pathogenic clusters overall. [src: plant_microbiome_ecotypes]

| Cohort | Core % | Singleton % | Clusters |
|---|---|---|---|
| Beneficial | 64.6 | 20.7 | 60,590 [src: plant_microbiome_ecotypes] |
| Colonization | 66.6 | 20.8 | 153,092 [src: plant_microbiome_ecotypes] |
| Pathogenic | 45.2 | 31.0 | 374,416 [src: plant_microbiome_ecotypes] |
| Genome-wide baseline | 46.8 | 35.3 | not given [src: plant_microbiome_ecotypes] |

All chi-square tests of the cohorts against this baseline were significant (p≈0). [src: plant_microbiome_ecotypes]

### Species-level test

The report added a per-species Mann-Whitney U test. It compared beneficial and pathogenic core fractions within each species that had at least 3 markers of each type. The test gave U=83,567,419 (p=3.38e-125). The bootstrap 95% confidence interval (CI) for the beneficial-pathogenic difference was [0.089, 0.106]. The report summarises this as beneficial exceeding pathogenic across the full bacterial tree of life, with bootstrap CIs. [src: plant_microbiome_ecotypes]

### Specific functions

Four functions had the highest core fractions among the specific functions: [src: plant_microbiome_ecotypes]

- Biofilm: 83.3% core. [src: plant_microbiome_ecotypes]
- IAA biosynthesis: 78.1%. [src: plant_microbiome_ecotypes]
- Nitrogen fixation: 72.3%. [src: plant_microbiome_ecotypes]
- Phosphate solubilization: 70.9%. [src: plant_microbiome_ecotypes]

Three functions were strongly accessory or singleton-enriched: [src: plant_microbiome_ecotypes]

- T4SS: 48.5% singleton. [src: plant_microbiome_ecotypes]
- Coronatine toxin: 45.2% singleton. [src: plant_microbiome_ecotypes]
- Effectors: 39.8% singleton. [src: plant_microbiome_ecotypes]

The report's Phase 2 extended the architecture-function analysis to 50 novel ortholog groups (OGs) with 60.1–83.1% core fractions. [src: plant_microbiome_ecotypes]

### Interpretation and literature

The report suggests that beneficial functions are under strong positive selection once acquired and become fixed in the core genome. It reads pathogenic functions (T3SS, effectors, toxins) as more dynamic, consistent with an arms-race model of host-pathogen coevolution. Both statements are the report's interpretations of the pattern. [src: plant_microbiome_ecotypes]

The report says the pattern aligns with Levy et al. (2018), who found plant-associated bacteria enriched in core metabolic functions but depleted in mobile elements. It contrasts with Loper et al. (2012), who found Pseudomonas biocontrol traits largely accessory. The report suggests taxonomic scope may explain the discrepancy. Its analysis spans 25,660 species, while Loper et al. studied 10 strains within a single species group. [src: plant_microbiome_ecotypes]

## Horizontal gene transfer proxies and mobilome signals

The report's horizontal gene transfer (HGT) evidence gives a mixed picture. The pangenome analysis rests on indirect proxies (transposase/integrase singletons) rather than direct mobile-element annotation. The MGnify analysis adds direct mobilome counts at genus level, but those counts are not direct proof of HGT. Transposase/integrase co-occurrence with plant markers is strong, but markers are not enriched among singletons. Genus-level mobilome counts in MGnify are higher in plant-associated genera, which the report says contrasts with genome-level literature. The report labels its HGT proxy results for hypothesis H4 as "partial". The proxy limits are stated in. [src: plant_microbiome_ecotypes] See also [[concepts/mobile-elements-and-horizontal-transfer-of-plant-interaction-genes]].

### Transposase/integrase co-occurrence proxy

The proxy used 986,464 transposase/integrase singleton clusters (722,674 transposase plus 263,790 integrase). Among 1,136 plant-associated species, those carrying singleton marker gene clusters were 16× more likely to carry transposase/integrase singletons (Fisher's exact OR=15.95, p=8.8e-20). [src: plant_microbiome_ecotypes]

This signal is mixed. The overall singleton enrichment ratio for plant-interaction markers was 0.78, meaning markers are less mobile than the genomic average (Wilcoxon p<1e-300). The report reads this as common individual HGT events, with markers as a class under stronger purifying selection than average, likely because they are functionally important once acquired. It also says this mix shows the limits of proxy approaches. [src: plant_microbiome_ecotypes]

The report defines cross-species context variation as an ortholog group (OG) being core in one species and singleton in another. It was higher for pathogenic markers (0.534) than beneficial markers (0.450), but the difference was not significant (Kruskal-Wallis p=0.122). [src: plant_microbiome_ecotypes]

### Per-marker and contig co-location results

In the per-marker analysis, plant growth promoting (PGP) markers showed the strongest transposase co-occurrence: DAPG biocontrol OR=8.75, ACC deaminase OR=6.43 and nitrogen fixation OR=3.76. Among pathogenic markers, T4SS had OR=3.23, T6SS OR=2.66 and effectors OR=2.67. The report calls these enrichments significant. [src: plant_microbiome_ecotypes]

Contig co-location analysis found 498,677 marker-transposase pairs on shared contigs across 18,569 species. T4SS had the most co-located pairs (84,411) and the closest median distance (238 genes). Fifteen pairs were immediately adjacent (gene-number distance 1). They spanned effectors, T6SS, type III secretion system (T3SS), quorum sensing, cellulase and T4SS, in species including Rhizobium ecuadorense, Phytobacter ursingii and Burkholderia puraquae. [src: plant_microbiome_ecotypes]

### MGnify mobilome cross-validation

In the MGnify soil mobilome analysis, 17,323 mobilome entries were detected by ISEScan, ICEfinder and geNomad across 563 pangenome genera with data. Element types included IS110, IS701, IS1634, IS256 and IS3 elements, plasmids, prophages, terminal inverted repeats and viral sequences. Plant-associated genera carried significantly more mobile elements per genome than non-plant genera (median 3.7 vs 2.8; Mann-Whitney U p=1.49×10⁻⁵). [src: plant_microbiome_ecotypes]

### Conflict with genome-level literature

This genus-level result appears to contradict Levy et al. (2018) and Bograd et al. (2025), who report fewer mobile elements in plant-associated genomes. The report notes a likely cause: rhizosphere/soil genera, where HGT is frequent, differ from the endosphere-focused genome-level comparisons. It calls the mobilome signal scale-dependent (genus versus genome level). [src: plant_microbiome_ecotypes]

The report hypothesizes that plant-adapted strains may shed mobile elements as beneficial functions stabilize into the core genome, consistent with its 64.6% core fraction for PGP genes. At genus level, accessory-element diversity across strains would inflate aggregate counts. It suggests plant adaptation involves HGT-mediated accessory gene acquisition followed by core genome stabilization. [src: plant_microbiome_ecotypes] This is an interpretation, not a direct test.

The genus-level enrichment agrees with Rajabal et al. (2024), who describe the rhizosphere as an HGT hotspot. The partial H4 proxy results align with Ghaly et al. (2024), who found integrons as HGT hotspots in plant-associated bacteria. They also align with Pinto-Carbo et al. (2016), who demonstrated HGT between obligate plant symbionts. [src: plant_microbiome_ecotypes]

### Limits and proposed work

The pangenome HGT analysis used transposase/integrase singletons as proxies, and the MGnify mobilome aggregates give genus-level counts rather than direct evidence of transfer. The report proposes adding direct mobile-element annotations when GeNomad mobile-element predictions become available in the KBase Data Lakehouse. That would strengthen H4 conclusions and help resolve the genus-versus-genome signal. [src: plant_microbiome_ecotypes]

## Functional redundancy versus complementarity among co-occurring genera

The large Phase 1 effect size of d = −7.54 was replaced by a small but stable effect of |d| ≈ 0.4, and the report attributes most of the change to a formula error. The direction of the result is robust at the resolution of 80 GapMind pathways. [src: plant_microbiome_ecotypes] See also [[concepts/functional-redundancy-versus-complementarity-among-co-occurring-genera]].

### The corrected effect size

The report replaced the early Phase 1 emphasis on d = −7.54 as a dramatic effect with a small but stable effect of |d| ≈ 0.4. It calls the earlier emphasis an artifact. Likewise, the earlier statement that NB06's max-aggregated species-to-genus scores inflated d to −7.54 was replaced by the NB14 re-test, which gave d = −0.39, described as credible in magnitude and in the same direction. [src: plant_microbiome_ecotypes]

The main cause was the formula. NB06 divided the mean difference by the SD (standard deviation) of permutation means, which shrinks toward zero by the central limit theorem. The correct denominator is the raw pair-level SD, which NB14 uses. [src: plant_microbiome_ecotypes]

Recomputing NB06's max-aggregated complementarity with a consistent formula on the same data gave d ≈ −0.43. Max-aggregation means binary pathway presence or absence per genus. Prevalence-weighting uses the fraction of species with the pathway. Switching to prevalence-weighting reduced |d| from ≈0.43 to 0.39, about a 10% effect. The report therefore attributes the apparent 20× reduction in effect magnitude to about 90% formula correction and about 10% aggregation correction. The direction held under both methods. [src: plant_microbiome_ecotypes]

### Original NB06 numbers

The NMDC taxonomy bridge matched 260 of 322 genera (80.7%) to GTDB. All 69 genera in 348 soil/rhizosphere samples had GapMind data across 80 pathways. The 1,048 co-occurring genus pairs had mean complementarity of 10.72. The permutation null, from 1,000 iterations preserving richness, gave 12.74±0.27. [src: plant_microbiome_ecotypes]

### Interpretation

The report states that the result is consistent with Louca et al. (2018), who argued that functional redundancy is an emergent property of microbial systems. It adds that the corrected effect size is now within the range typical of comparable analyses. It also calls the result consistent with Puente-Sanchez et al. (2024). Puente-Sanchez et al. found that complementarity can drive genome streamlining in some contexts. [src: plant_microbiome_ecotypes]

The report proposes, as an explanation rather than a measurement, that environmental filtering for the same functions is the likely dominant assembly mechanism, not niche partitioning. BacDive metabolite utilization cross-validated GapMind predictions at 83.1% consistency. The report reads this as confirming that the pathway completeness scores are reliable. [src: plant_microbiome_ecotypes] See [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

### The C-score test of PGP–pathogen exclusion

The C-score test of exclusion between PGP (plant growth promoting) and pathogen genera could not be run on the NMDC data. The original data held 0 PGP-dominant and 2 pathogen-dominant genera, and the other 67 were dual-nature. The Phase 2b re-test on refined cohorts gave 0 PGP-dominant, 3 pathogen-dominant and 66 dual-or-mixed genera among 69 NMDC co-occurring genera. Verification #12, which required at least 5 PGP-only genera, was not met. This did not change H3. Dual-nature genera dominate under both the Phase 1 25-marker panel and the Phase 2 17-marker panel. The report therefore concludes the test is structurally underpowered in this dataset, not a marker-panel artifact. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

### Caveats and open work

- **Unmatched genera.** The taxonomy bridge lost 62 genera (19.3%), and sensitivity analysis of this loss was deferred to future work. [src: plant_microbiome_ecotypes] The effect on H3 is unknown. If the unmatched genera include key complementary partners, the redundancy signal could be artifactual. [src: plant_microbiome_ecotypes] See [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits]].
- **Resolution.** The complementarity signal may exist at a finer metabolic resolution than the 80 GapMind pathway categories can detect. [src: plant_microbiome_ecotypes] The report states the direction of redundancy is robust at pathway resolution. [src: plant_microbiome_ecotypes] The report proposes reaction-level or substrate-specific complementarity analysis to reveal patterns that pathway-level aggregation masks. [src: plant_microbiome_ecotypes]
- **Core-level threshold.** Core-level completeness scoring yielded 0% across all compartments, which suggests the threshold is too stringent for broad taxonomic comparisons. [src: plant_microbiome_ecotypes] The threshold remains a separate open question. [src: plant_microbiome_ecotypes]

## Plant-enriched ortholog groups and their phylogenetic and genome-size controls

Genome-wide testing found that 5,341 of 5,671 tested ortholog groups (OGs) were significantly associated with plant versus non-plant species. Most of that signal reflects taxonomic divergence. A small subset of 50 OGs survives phylum-level control, and 48 of those 50 also survive a per-species regression that adds genome size. Family-level and genus-level controls were not achieved, so phylogenetic confounding remains only partly resolved. [src: plant_microbiome_ecotypes]

### Genome-wide enrichment is near-saturated

The NB03 enrichment analysis aggregated 93M eggNOG annotations on the server. It gave OG-level prevalence for 5,671 OGs that passed a 5% prevalence filter. Fisher's exact tests with Benjamini-Hochberg false discovery rate (BH-FDR) correction found 5,341 of these (94.2%) significantly associated with plant status (q<0.05). Of the 5,341, 3,840 showed strong enrichment (OR>2, where OR is the odds ratio). [src: plant_microbiome_ecotypes]

The report reads this near-saturation as genome-wide compositional difference between plant-associated and non-plant bacteria. It does not read it as plant-specific functional enrichment. The raw Fisher test effectively detects taxonomic divergence, and the report treats the phylum-controlled subset as the meaningful signal. [src: plant_microbiome_ecotypes]

The top NB03 enriched OGs were COG3569 (OR=8.92), COG1764 (OR=9.29), COG5343 (OR=7.74), COG0654 (OR=12.66) and COG1845 (OR=14.47). [src: plant_microbiome_ecotypes]

### Phylum-level control leaves 50 OGs

All 50 top OGs survived phylum-level logistic regression with 28 large phyla as fixed effects. Odds ratios attenuated. For COG3569 the Fisher OR of 8.92 fell to a phylo-controlled OR of 6.01. COG3569 was the top hit (q=7.7e-242). It occurred in 54% of plant-associated species and 12% of non-plant species. [src: plant_microbiome_ecotypes]

Two limits apply to this result. All of the NB03 phylum-controlled models showed convergence warnings, likely from quasi-separation when a phylum is entirely plant-associated or entirely non-plant. The report therefore treats the p-values and odds ratios as approximate. The attenuation also indicates partial phylogenetic confounding, because plant-associated species cluster taxonomically. The report states that a substantial ecological signal persists. [src: plant_microbiome_ecotypes]

The report concludes that the phylogenetic null is partially rejected. It describes the 50 OGs as candidates for previously unrecognized plant-interaction functions. It cites Saati-Santamaria et al. (2025), who found numerous uncharacterized genes upregulated during root colonization. It also cites Zhou et al. (2025), who reported that >99% of phyllosphere antimicrobial peptides were previously uncharacterized. The report later reframed the term "novel OGs", which it judged overstated, as "enriched gene families". [src: plant_microbiome_ecotypes] See [[concepts/functional-characterization-of-plant-enriched-gene-families]] and [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

### Finer phylogenetic control was not achieved

Family-level logistic regression (NB08) found insufficient within-family variation for all 10 OGs tested. The report takes this to mean that plant association is taxonomically clustered at the family level. The planned genus-level fixed effects were not run because of computational constraints. [src: plant_microbiome_ecotypes]

The report interprets the enrichment as real but partly confounded by phylogeny. It says it is hard to tell whether the genes cause plant association or whether plant-associated clades simply retain them. It proposes phylogenetic independent contrasts or phylogenetically informed mixed models to resolve this. [src: plant_microbiome_ecotypes]

### Genome-size control (NB14, Phase 2b)

An earlier Phase 2b draft tested each OG with a prevalence-based Bernoulli simulation. Paired adversarial review flagged that test as circular by construction. The report replaced it with the real per-species OG matrix from NB03 and re-ran the analysis. [src: plant_microbiome_ecotypes] See [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

The new test regressed each of the 50 per-species presence vectors from top50_og_species.csv on is_plant, log₁₀(genome_size) and top-10 phylum dummies. It used 22,384 species with complete covariates, of which 1,134 were plant-associated and 21,250 non-plant. The models were unpenalized statsmodels Logit with Wald inference and BH-FDR across the 50 OGs. [src: plant_microbiome_ecotypes]

After phylum and genome-size control, 48 of 50 OGs (96%) kept a positive plant-association coefficient. Each was large (|coef| > 0.2) and significant at BH-FDR q < 0.05. Controlled odds ratios for the top 10 ranged from 4.4 (COG5516) to 6.6 (COG1845, cytochrome oxidase ctaE). The report gives q-values as small as 10⁻⁹⁶ (COG3569). [src: plant_microbiome_ecotypes]

The genome-size coefficient was strongly positive, with a median of 3.4 on the log₁₀ scale. The report concludes that plant-associated species genuinely have larger genomes. That effect is absorbed by the genome-size term and does not explain away the plant effect, because both coefficients stay large and positive. [src: plant_microbiome_ecotypes]

The two OGs that did not fit were COG2351 and COG5343. Their design matrices were singular, possibly from perfect separation by a phylum dummy. Their raw prevalence gaps were 62% vs 23% and 64% vs 21%. The report calls these numerical failures rather than biological rejections, since the raw signals are 3× higher in plant than non-plant species. On this basis the report closes the genome-size confound (its item C4). A later limitations statement says all 50 OGs keep positive coefficients once genome size is included. That wording differs from the 48/50 significance result above. The 48/50 figure is the one reported at q<0.05. [src: plant_microbiome_ecotypes]

## Functional annotation of the 50 plant-enriched ortholog groups

All 50 plant-enriched ortholog groups (OGs) from Phase 1 were annotated, and none is a hypothetical protein. The dominant themes are electron transport, iron-sulfur cluster biosynthesis and inorganic ion transport. The report reads these as support for rhizosphere metabolic competitiveness, not plant-specific signaling. This is an annotation-based interpretation. The report notes that mechanism-level proposals are still missing. [src: plant_microbiome_ecotypes] See also [[concepts/functional-characterization-of-plant-enriched-gene-families]].

### Annotation coverage

The annotation used eggNOG descriptions, InterProScan domain hits across 18 databases, GO terms and MetaCyc pathways. Coverage was 50/50 OGs for eggNOG descriptions and 50/50 for InterProScan domains. GO terms covered 48/50 OGs, with 699 unique terms. MetaCyc pathways covered 39/50 OGs. The 1,206,652 gene clusters carrying these OGs span 14,329–16,166 species per OG. [src: plant_microbiome_ecotypes]

### Functional categories

Unknown function (S) is the largest COG category, followed by energy production (C) and inorganic ion transport (P). [src: plant_microbiome_ecotypes] The categories are below.

| COG category | OGs |
|---|---|
| Unknown function (S) | 19/50 (38%) [src: plant_microbiome_ecotypes] |
| Energy production (C) | 7/50 (14%) [src: plant_microbiome_ecotypes] |
| Inorganic ion transport (P) | 6/50 (12%) [src: plant_microbiome_ecotypes] |
| Carbohydrate metabolism (G) | 4/50 (8%) [src: plant_microbiome_ecotypes] |
| Secondary metabolite biosynthesis (Q) | 3/50 (6%) [src: plant_microbiome_ecotypes] |

The 19 unknown-function OGs have characterized domains but no clear plant-interaction mechanism. The report treats them as candidates for experimental characterization. [src: plant_microbiome_ecotypes]

### Electron transport and iron-sulfur biosynthesis

Electron transport and energy metabolism account for 7/50 (14%) of the OGs. They include cytochrome c oxidase subunits, NADH dehydrogenase COG0649 and ubiquinol-cytochrome c reductase COG0723. The oxidase COG1845/ctaE has an odds ratio (OR) of 14.5 and occurs in 93.2% of plant-associated species versus 48.7% of non-plant-associated species (Key Findings §7, "Novel OGs are functionally characterized"). COG0843/ctaD has an OR of 13.7. [src: plant_microbiome_ecotypes]

The report calls the enrichment of high-affinity oxidases consistent with Preisig et al. (1996). That work showed that cbb3-type oxidases enable respiration in microaerobic root nodules. The report also cites Colburn-Clifford & Allen (2010) for such oxidases enabling respiration in microaerobic root nodules and xylem. It says this explains why energy-metabolism genes are among the strongest plant-association signals. It describes Preisig et al. as characterizing high-affinity cbb3 oxidase as essential for symbiotic nitrogen fixation. From this the report suggests that microaerobic adaptation is a key niche axis. [src: plant_microbiome_ecotypes]

The iron-sulfur cluster biosynthesis OG COG0316/iscA occurs in 94.3% of plant-associated species (Key Findings §7, "Novel OGs are functionally characterized"). The report describes iron-sulfur clusters as essential cofactors for nitrogenase, respiratory chain complexes and oxidative stress defense. It cites Fuangthong et al. (2015) for a link between IscR-mediated Fe-S cluster regulation and both pathogenicity and oxidative stress resistance in plant-associated bacteria. [src: plant_microbiome_ecotypes]

Inorganic ion transport is consistent, in the report's view, with the nutrient-acquisition demands of rhizosphere colonization. [src: plant_microbiome_ecotypes]

### Genomic context

All 50 OGs had core gene fractions of 60.1–83.1%, against a baseline of 46.8%. The report reads this as reinforcing stable inheritance of plant-enriched functions in the core genome. A cross-reference with MGnify rhizosphere KEGG modules confirmed that 8 modules from the novel OGs are present in rhizosphere species. [src: plant_microbiome_ecotypes]

### Limits and proposed work

The 50 OGs have annotated function but lack mechanism-level proposals. For the top novel OGs (COG3569, COG1845, COG0843 and COG0316), the report proposes AlphaFold structural prediction or cross-referencing with biochemical pathway databases. The aim is testable hypotheses about their plant-interaction roles. To test the microaerobic-adaptation hypothesis, it proposes measuring oxygen tolerance ranges in plant-associated versus non-plant strains. [src: plant_microbiome_ecotypes]

## Dual-nature prevalence under the marker survey and composite scoring

The report finds that most plant-associated bacteria carry both plant growth-promoting (PGP) and pathogenic markers, but the size of the dual-nature group depends strongly on the scoring method. The binary marker survey (NB02) gives 60.3% dual-nature species. The composite score (NB07) gives 25.2%. The report itself says the inclusive rate overestimates genuine duality and that the refined rate depends on arbitrary weights. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]] for the wider question.

### Marker survey (NB02)

The binary method classifies a species as dual-nature if it carries at least one PGP marker and at least one pathogenic marker. NB02 searched a curated set of 91 marker genes (39 PGP, 44 pathogenic, 9 colonization). It used bakta annotations, Pfam domains, KEGG KOs and product descriptions. It found 588,098 marker gene clusters across 25,660 species. [src: plant_microbiome_ecotypes]

By this rule 15,474 of 25,660 species (60.3%) are dual-nature. The report puts the share at 65–85% per compartment. Elsewhere it gives a range of 60–85% across plant-associated bacteria. [src: plant_microbiome_ecotypes]

The most prevalent functional categories were general bacterial functions:

| Category | Clusters |
|---|---|
| T6SS products | 80,324 [src: plant_microbiome_ecotypes] |
| Chemotaxis | 69,986 [src: plant_microbiome_ecotypes] |
| Quorum sensing | 57,201 [src: plant_microbiome_ecotypes] |
| T3SS (type III secretion system) products | 52,247 [src: plant_microbiome_ecotypes] |
| T4SS | 48,145 [src: plant_microbiome_ecotypes] |

Among PGP functions, the most common were phosphate solubilization (23,876 clusters), phenazine (12,727), biofilm (7,512) and nitrogen fixation (6,139). [src: plant_microbiome_ecotypes]

### Composite scoring (NB07)

The composite score weights PGP markers at 40%, core fraction at 20%, complementarity at 15%, metabolic breadth at 10% and a pathogen penalty at 15%. Adaptive thresholds, set at the median of non-zero scores, sort species into four cohorts. This is more stringent. It classifies 38.0% of species as neutral, 29.5% as pathogenic, 25.2% as dual-nature and 7.3% as beneficial. [src: plant_microbiome_ecotypes]

### Why the two schemes differ

The report attributes the inclusive NB02 result to the broad prevalence of general functions, such as flagella, chemotaxis and T6SS, that span both marker categories. It explains the 35 percentage point gap between schemes as the difference between carrying both marker types and scoring highly on both axes. The weighting covers genomic architecture and metabolic context. The report calls NB02 more inclusive and NB07 more discriminating but more assumption-laden. [src: plant_microbiome_ecotypes]

Example dual-nature genera:

- *Pseudomonas_E* has 358 species. Its PGP markers are HCN, phenazine and phosphate solubilization. Its pathogenic markers are T2SS, T3SS, T6SS and effectors. [src: plant_microbiome_ecotypes]
- *Bradyrhizobium* has 73 species. Its PGP markers are nitrogen fixation and ACC deaminase. Its pathogenic markers are T3SS, T4SS and CWDE. [src: plant_microbiome_ecotypes]
- *Streptomyces* has 261 species. Its PGP markers are phenazine and phosphate solubilization. Its pathogenic markers are CWDE and T3SS. [src: plant_microbiome_ecotypes]

### Interpretation and literature context

The report says genomic markers alone cannot sort bacteria into beneficial or pathogenic. As its example, the same T3SS delivers pathogenic effectors in *Pseudomonas syringae* and facilitates beneficial nodulation signaling in *Rhizobium*. It states that host genotype, environmental conditions and community composition determine the outcome. [src: plant_microbiome_ecotypes]

The report relates this to Drew et al. (2021), who described a parasite-mutualist continuum using shared molecular machinery. It also cites Etesami (2025), who documented the paradoxical dual nature of PGPB. It says its prevalence figures corroborate both. It calls its analysis the first genome-scale quantification across 25,660 species. It says the finding challenges the binary classification used in most PGPB screening programs. [src: plant_microbiome_ecotypes]

### Caveats

- The report says the NB02 rate of 60.3% substantially overestimates genuine plant-adapted duality. It gives two causes: nonspecific markers and genome-size confounding. Many species count as dual-nature simply because they are typical bacteria with general motility and secretion capabilities. [src: plant_microbiome_ecotypes] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].
- NB07 partly addresses this by weighting genomic architecture and metabolic context. The refined 25.2% still depends on arbitrary scoring weights. [src: plant_microbiome_ecotypes]

## Species-level validation of beneficial, pathogenic and dual-nature cohorts

The report's species-level check found that the categorical cohort labels do not separate beneficial from pathogenic species, while a continuous pathogenicity ratio separates them weakly. The evidence is a single 18-species panel, so it is modest. [src: plant_microbiome_ecotypes] See also [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

### The validation panel

The panel replaces an earlier genus-level agreement figure. It holds 18 model organisms with experimentally confirmed phenotypes: 7 beneficial, 7 pathogenic and 4 neutral non-plant controls. The report ran it in notebook NB13, and all 18 species were found in the refined cohort data. [src: plant_microbiome_ecotypes]

- Beneficial: P. simiae WCS417, P. protegens CHA0, B. velezensis FZB42, A. brasilense Sp245, R. leguminosarum, P. phytofirmans PsJN and S. meliloti. [src: plant_microbiome_ecotypes]
- Pathogenic: P. syringae, R. solanacearum, X. campestris, A. tumefaciens, E. amylovora, P. carotovorum and C. michiganensis. [src: plant_microbiome_ecotypes]

### Replaced earlier validations

The report rejects the earlier Phase 1 figure of 92.7% genus-level agreement as tautological, because cohorts are defined from marker presence. NB13's species-level pathogen-ratio Mann-Whitney comparison supersedes the genus-level validation. An earlier Phase 2b draft reported a 77.8% relaxed accuracy (14/18). It counted dual-nature as correct for both beneficial and pathogenic species, so it could not fail for any dual-nature assignment. The report calls it arithmetically 14/18 but methodologically tautological, with no discriminative information. In the same way, Random Forest cohort prediction reached 99.9% accuracy only trivially, since cohorts are defined by marker presence. [src: plant_microbiome_ecotypes]

### The categorical label fails at species level

All 14 beneficial and pathogenic ground-truth species were assigned to the dual-nature class. The categorical cohort label therefore cannot discriminate beneficial from pathogenic ground truth. This held from R. leguminosarum and A. brasilense at the beneficial end to P. syringae and X. campestris at the pathogenic end. [src: plant_microbiome_ecotypes]

All 4 neutral controls were also misclassified:

- E. coli K-12 as dual-nature. [src: plant_microbiome_ecotypes]
- M. tuberculosis as dual-nature. [src: plant_microbiome_ecotypes]
- D. radiodurans as beneficial. [src: plant_microbiome_ecotypes]
- T. thermophilus as pathogenic. [src: plant_microbiome_ecotypes]

The report attributes these errors to the generality of the marker set, not to a failure to detect plant adaptation. Flagella, secretion, chemotaxis and biofilm markers overlap with "beneficial" or "pathogenic" markers in all bacteria. [src: plant_microbiome_ecotypes]

### The continuous pathogenicity ratio

The only discriminative signal is continuous. The ratio n_pathogen / (n_pgp + n_pathogen) is lower in known beneficial species (median 0.50) than in known pathogens (median 0.60). The Mann-Whitney test gave U = 9, p = 0.027 on N = 7 vs 7. The report calls this a small effect at a small sample size, though statistically consistent. [src: plant_microbiome_ecotypes]

In a separate check from the NB08 revision, the PGP (plant growth promoting) versus pathogen score scatter placed B. subtilis, R. leguminosarum, B. japonicum and S. meliloti in the expected quadrants. [src: plant_microbiome_ecotypes]

### Practical implication

The report says to treat the refined cohort labels as a coarse screen, not a species-level classifier. The continuous pathogenicity ratio is what discriminates within the dual-nature class. [src: plant_microbiome_ecotypes]

For a stronger follow-up, the report proposes adding near-pure beneficial organisms (Methylobacterium extorquens) and near-pure pathogens (Xylella fastidiosa). These would help establish a more defensible panel. [src: plant_microbiome_ecotypes]

## Refined 17-marker panel, negative controls and genome-size gradient

The Phase 2 refined 17-marker panel removed ubiquitous bacterial functions, and the negative controls improved. Plant-associated species still stayed mostly dual-nature (78.7%). The report describes this as persistent marker co-occurrence under the stricter panel. This section does not treat it as established biological duality. It also finds a genome-size gradient that the headline rate hides. [src: plant_microbiome_ecotypes]

### Why the panel was refined

The Phase 1 91-marker panel included ubiquitous bacterial functions (flagella, chemotaxis, T6SS, biofilm, quorum sensing, T2SS). These classified even *Escherichia* and *Salmonella* as 100% dual-nature. NB08 negative controls showed the same for non-plant genera: *Escherichia*, *Salmonella* and *Clostridioides* were 100% dual-nature, and *Staphylococcus* was 98%. The report attributes this to markers such as flagella, chemotaxis, biofilm, quorum sensing and secretion systems being ubiquitous across bacteria. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

### The refined panel

Phase 2 reduced the panel to 17 plant-specific markers (9 PGP, plant growth promoting, and 8 pathogenic). It also applied KEGG module completeness gating to multi-gene systems. The removed categories were flagella, chemotaxis, T6SS, biofilm, quorum sensing and T2SS, which had only 1.2–2.4× enrichment in plant versus non-plant species. [src: plant_microbiome_ecotypes] The gates were:

| Module | System | Minimum genes |
|---|---|---|
| M00175 | nitrogen fixation | ≥2 [src: plant_microbiome_ecotypes] |
| M00332 | T3SS (type III secretion system) | ≥3 [src: plant_microbiome_ecotypes] |
| M00333 | T4SS | ≥3 [src: plant_microbiome_ecotypes] |

Gating had very different effects by system:
- T3SS: positive species fell from 10,300 to 1,661 (−8,855 false positives, 86% reduction). [src: plant_microbiome_ecotypes]
- Nitrogen fixation: nif-positive species fell by 346 (14% reduction). [src: plant_microbiome_ecotypes]
- T4SS: the impact was minimal, because most hits were already multi-gene. [src: plant_microbiome_ecotypes]

The report documents T3SS as having a dual interpretation, so its classification is context-dependent. [src: plant_microbiome_ecotypes]

### Refined classification and controls

Across the refined cohort of 25,660 species, 12,463 (48.6%) were dual-nature, 6,272 (24.4%) pathogenic, 3,394 (13.2%) beneficial and 3,531 (13.8%) neutral. Among the 1,115 plant-associated species, 878 (78.7%) were dual-nature, 108 (9.7%) pathogenic, 94 (8.4%) beneficial and 35 (3.1%) neutral. [src: plant_microbiome_ecotypes]

The negative controls improved. Escherichia, which was ubiquitously dual-nature in Phase 1, was 25% PGP-only. Salmonella was 0% PGP-only, Staphylococcus 18% and Mycobacterium 6%. Positive controls were mostly beneficial or dual-nature: Rhizobium 97%, Bradyrhizobium 100%, Azospirillum 100% and Mesorhizobium 99%. [src: plant_microbiome_ecotypes]

### Dual-nature persists under the stricter panel

Under the refined panel, 878 of 1,115 plant-associated species (78.7%) were dual-nature. The report explains this by the remaining markers co-occurring in plant-associated genomes. Their prevalences among plant-associated genomes were phosphate solubilization 57.9%, CWDE cellulase 63%, phenazine 63% and T4SS 45.8%. [src: plant_microbiome_ecotypes] This explanation is the report's interpretation of those prevalences.

### Sensitivity to secretion-system classification

Reclassifying T3SS, T6SS and T2SS from "pathogenic" to "colonization" markers changed 16.4% of dual-nature species to PGP-only. Plant-associated species still stayed 86.0% dual-nature, so the finding does not rest only on secretion-system annotations. [src: plant_microbiome_ecotypes]

In the marker-driver analysis, the most prevalent pathogenic markers in dual-nature species were T6SS products (64%), T2SS (55%), chemotaxis (52%) and T3SS products (50%). The most prevalent PGP markers were quorum sensing (49%), flagella (40%) and phenazine (34%). Chemotaxis and flagella are general motility functions, and they contribute substantially to the dual-nature classification. [src: plant_microbiome_ecotypes]

### Genome-size gradient

Genome size, measured as gene cluster count, correlates moderately with total marker count (r=0.44, p<1e-300). Larger genomes therefore accumulate more markers by chance. Among plant-associated species, the dual-nature rate was 54% in the bottom genome-size quartile and 87% in the top three quartiles, measured directly on refined cohort data. The adversarial-review disposition table separately records a quartile analysis of 54% dual-nature in the bottom quartile versus 87% in the "top" group, and calls the observational genome-size gradient confirmed. [src: plant_microbiome_ecotypes]

Genome-size normalization shifts 33% of dual-nature species to neutral. This is meaningful but does not eliminate the dual-nature pattern. The report states the shift as ~33% and concludes that the 78.7% headline masks a real gradient, and that the gradient is observational rather than model-dependent. [src: plant_microbiome_ecotypes] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Genus-cluster-robust and L1 models of marker association with plant hosts

A genus-cluster-robust generalized linear model (GLM) found 8 of 14 markers significantly associated with plant hosts at q<0.05 after Benjamini-Hochberg false discovery rate (BH-FDR) correction. It agreed with an L1-penalized model on 13 of 14 markers. The report treats this as a practical stand-in for a full phylogenetic mixed model, which it could not run. [src: plant_microbiome_ecotypes]

### Why the first approach failed

The research plan specified genus-level fixed effects, but Phase 1 used phylum-level control because of computational cost. NB10's statsmodels logit with genus fixed effects failed to converge for all 14 markers (0/14 converged). The report attributes this to plant association being heavily confounded with genus-level taxonomy. [src: plant_microbiome_ecotypes]

### L1 model (NB14)

NB14 used scikit-learn L1-penalized logit (saga, C=1.0) with top-20 genus dummies, log₁₀(genome_size) and a 100-replicate bootstrap. In the main Phase 2b account, 9/14 markers had bootstrap 95% CIs excluding zero. The Limitations section reports the same fits as 9/17 markers. The report cautions that L1 bootstrap CIs are biased near zero and that 100 bootstrap replicates is small. A reviewer had called the L1-bootstrap version suggestive rather than confirmatory. [src: plant_microbiome_ecotypes]

### Cluster-robust GLM

The model was an unpenalized statsmodels binomial GLM. It used top-10 phylum fixed-effect dummies and log₁₀(genome_size), with cluster-robust covariance over 7,555 genus clusters across 24,554 species. It gives proper Wald inference without L1 shrinkage. The report closed issue C1 with it. The report also says the result supports separate species-level, cassette-level and not-robust signal tiers. [src: plant_microbiome_ecotypes]

Eight markers survived BH-FDR q<0.05 with |coef|>0.2. [src: plant_microbiome_ecotypes] Each line gives coefficient, odds ratio (OR), 95% Wald CI and q.

- acc_deaminase: coef 2.08, OR 8.01, CI [4.19, 15.32], q 2.1×10⁻⁹. [src: plant_microbiome_ecotypes]
- t3ss: coef 1.00, OR 2.71, CI [1.94, 3.80], q 2.6×10⁻⁸. [src: plant_microbiome_ecotypes]
- nitrogen_fixation: coef 1.00, OR 2.71, CI [1.54, 4.78], q 1.3×10⁻³. [src: plant_microbiome_ecotypes]
- phenazine: coef 0.75, OR 2.12, CI [1.69, 2.64], q 5.9×10⁻¹⁰. [src: plant_microbiome_ecotypes]
- cwde_cellulase: coef 0.63, OR 1.87, CI [1.46, 2.40], q 2.5×10⁻⁶. [src: plant_microbiome_ecotypes]
- phosphate_solubilization: coef 0.52, OR 1.68, CI [1.20, 2.35], q 4.8×10⁻³. [src: plant_microbiome_ecotypes]
- cwde_pectinase: coef 0.46, OR 1.59, CI [1.25, 2.01], q 3.4×10⁻⁴. [src: plant_microbiome_ecotypes]
- effector: coef 0.30, OR 1.35, CI [1.09, 1.67], q 1.2×10⁻². [src: plant_microbiome_ecotypes]

Six markers were not significant:

- dapg_biocontrol: coef −0.02, OR 0.98, CI [0.41, 2.33], q 0.96. [src: plant_microbiome_ecotypes]
- t4ss: coef −0.02, OR 0.98, CI [0.72, 1.34], q 0.96. [src: plant_microbiome_ecotypes]
- hydrogen_cyanide: coef −0.04, OR 0.96, CI [0.52, 1.76], q 0.96. [src: plant_microbiome_ecotypes]
- iaa_biosynthesis: coef −0.09, OR 0.91, CI [0.40, 2.06], q 0.96, labeled an L1 false positive. [src: plant_microbiome_ecotypes]
- siderophore: coef −0.33, OR 0.72, CI [0.44, 1.17], q 0.26. [src: plant_microbiome_ecotypes]
- acetoin_butanediol: coef −0.38, OR 0.69, CI [0.46, 1.03], q 0.11. [src: plant_microbiome_ecotypes]

### The one disagreement

IAA biosynthesis was the only discordant marker. The L1 model gave coef = 0.61 (significant), while the cluster-robust model gave coef = −0.09, p = 0.82. The report calls this the kind of L1-shrinkage-near-zero artifact the adversarial review flagged. It counts it as one L1 false positive. [src: plant_microbiome_ecotypes]

### Limits

A full phylogenetic generalized linear mixed model (PGLMM) with a GTDB-tree-derived random-effect covariance would be stronger than genus clustering. The report considers its 25K × 25K dense covariance matrix intractable in memory. It proposes sparse approximations or species subsampling as the practical path. PGLMMs with the full GTDB tree remain future work. [src: plant_microbiome_ecotypes]

## Within-genus permutation and the three-tier marker verdict

Within-genus label shuffling, which the report calls the strictest species-level null, kept only 3 of 15 testable plant-association markers: nitrogen fixation, ACC (1-aminocyclopropane-1-carboxylate) deaminase and T3SS (type III secretion system). Combined with the cluster-robust GLM (generalized linear model), this gives a three-tier verdict. The evidence is one permutation test on one marker panel, and the report lists caveats about its resolution and multiple testing. [src: plant_microbiome_ecotypes]

### The test

For each marker, the test permutes plant/non-plant labels within genus, which preserves the genus-level plant-association rate. It then compares the observed Fisher odds ratio with the null distribution. The report links this approach to "phylogenetic permulations", which combine phylogenetic simulation and permutation to give unbiased empirical p-values when standard parametric nulls are confounded. [src: plant_microbiome_ecotypes]

### Which markers survive

Three markers survive: nitrogen fixation (perm p < 0.001), ACC deaminase (perm p < 0.001) and T3SS (perm p = 0.005). The other 12 fail. They are phenazine, IAA biosynthesis, CWDE (cell wall degrading enzyme) cellulase, CWDE pectinase, effector, DAPG biocontrol, hydrogen cyanide, siderophore, acetoin/butanediol, phosphate solubilization, T4SS (type IV secretion system) and phytotoxin. Their plant enrichment is statistically consistent with reshuffling labels within each genus. The three survivors are the nif nitrogen-fixation operon, the ACC deaminase enzyme and the hrp/hrc T3SS structural cluster. Specific plant-associated species within genera carry them, and non-plant species in those genera do not reliably have them. [src: plant_microbiome_ecotypes]

### The three-tier verdict

The combined verdict is 3 markers robust at species level, 5 cassette-level (genus-acquired but not species-distinguishing) and 6 not robust under any test. The report says this breakdown supersedes the earlier "9/17 survive L1" framing. [src: plant_microbiome_ecotypes]

| Tier | Markers | Basis |
|---|---|---|
| 1: species-level robust | nitrogen fixation, ACC deaminase, T3SS | Large coefficients, Wald CIs (confidence intervals) that do not cross zero, and survival of within-genus permutation [src: plant_microbiome_ecotypes] |
| 2: cassette-level | phenazine, CWDE cellulase, CWDE pectinase, phosphate solubilization, effector | Robust under the cluster-robust GLM but fail the within-genus shuffle [src: plant_microbiome_ecotypes] |
| 3: not robust | DAPG biocontrol, T4SS, hydrogen cyanide, IAA biosynthesis, siderophore, acetoin/butanediol | Not significant in any test. L1-bootstrap had suggested IAA, and the others were known weak signals [src: plant_microbiome_ecotypes] |

For tier 2, the report reads the signal as real after accounting for within-genus correlation. When a genus is plant-associated, the cassette tends to be acquired, but it is not species-specific within the genus. The report calls this ecologically meaningful genus-acquired plant adaptation, but not a species-level distinguisher. [src: plant_microbiome_ecotypes]

### Interpretation

The report concludes that most marker-level plant-association signals are genus-scale, not species-scale. Plant adaptation is largely a property of which genera happen to be plant-associated, and within those genera marker presence does not reliably separate plant-associated from non-plant species. This does not invalidate the H1/H2 compartment and architecture findings, which already operate at genus, family and phylum scale. The headline dual-nature rate (78.7%) and the compartment-specific marker enrichments should be read as genus-level genomic backgrounds of plant-associated lineages, not as species-level functional evidence of plant adaptation. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]] and [[concepts/compartment-specific-functional-differentiation-of-plant-associated-bacteria]].

### Caveats

- The shuffle used n = 200 permutations, which is under-resolved for p ≤ 0.005. The T3SS result is therefore marginal. [src: plant_microbiome_ecotypes]
- The report applied no multiple-testing correction across the 15 markers. A Bonferroni α of 0.0033 would demote T3SS, while nitrogen fixation and ACC deaminase would stay significant. [src: plant_microbiome_ecotypes]
- The within-genus partition suits signal suspected to be genus-scale. The report names a permulation-style test against the full GTDB tree as the stricter follow-up. [src: plant_microbiome_ecotypes]

## Plant-association subclade segregation within species

Within species, plant association segregates onto phylogenetic subclades in only a minority of testable species. The report's final verdict (H7) is weak support: 5 of 17 testable species (29%) pass Bonferroni-corrected Fisher's exact test, and the signal is strongest in Xanthomonas and Pseudomonas. An earlier 5-species draft result was replaced by this verdict. [src: plant_microbiome_ecotypes] The evidence comes from one genome-based scan, and the report gives caveats on the small-cell tests. See also [[concepts/within-species-subclade-segregation-of-plant-association-and-host-specialization]].

### Results of the full scan

Among 17 species with at least 3 plant and 3 non-plant genomes and at least 2 subclades, 5 pass Bonferroni-corrected Fisher's exact test at α = 0.05/17 = 0.0029. Three of them also satisfy Cochran's rule for the parametric chi² test. The five species are Xanthomonas vasicola (p = 1.6×10⁻⁴), Mesorhizobium sp002294985 (p = 1.1×10⁻⁴), Agrobacterium pusense (p = 4.5×10⁻⁴), Pseudomonas_E avellanae (p = 7.3×10⁻⁴) and Xanthomonas campestris (p = 1.0×10⁻³). Twelve testable species show no such clustering. The 5/17 figure comes from the full 18-species scan, which widened the candidate pool beyond the first five species. A later limitations note states the same result as a scan of 65 candidate species. [src: plant_microbiome_ecotypes]

| Species | N genomes | Plant genomes | Best subclade % plant | Fisher p | BH-FDR q | Cochran-valid chi² |
|---|---|---|---|---|---|---|
| Xanthomonas vasicola | 101 | 30 | 71% | 1.6×10⁻⁴ | 0.0013 | yes [src: plant_microbiome_ecotypes] |
| Mesorhizobium sp002294985 | 84 | 78 | 97% | 1.1×10⁻⁴ | 0.0013 | no, small cells (Fisher only) [src: plant_microbiome_ecotypes] |
| Agrobacterium pusense | 80 | 13 | 100% | 4.5×10⁻⁴ | 0.0026 | no, small cells (Fisher only) [src: plant_microbiome_ecotypes] |
| Pseudomonas_E avellanae | 319 | 68 | 31% | 7.3×10⁻⁴ | 0.0031 | yes [src: plant_microbiome_ecotypes] |
| Xanthomonas campestris | 128 | 42 | 42% | 1.0×10⁻³ | 0.0034 | yes [src: plant_microbiome_ecotypes] |

BH-FDR is the Benjamini-Hochberg false discovery rate. All five pass Bonferroni. [src: plant_microbiome_ecotypes]

### Robustness

X. vasicola, P. avellanae and X. campestris also satisfy Cochran's rule and are the most robust results. The other two pass only through Fisher's exact test, which is exact and not subject to the small-cell constraint. The report places the pattern mainly in Xanthomonas and Pseudomonas, which are known for pathovar-level host specialization, with additional cases in Mesorhizobium and Agrobacterium. [src: plant_microbiome_ecotypes]

### Earlier five-species draft

The first analysis chose five species with ≥175 genomes and high plant-associated fractions. It used phylogenetic distance-based agglomerative clustering. [src: plant_microbiome_ecotypes] The species were:

- X. euvesicatoria: 332 genomes, 169 (51%) plant-associated, 3 subclades. [src: plant_microbiome_ecotypes]
- P. avellanae: 319 genomes, 68 (21%) plant-associated, 3 subclades. [src: plant_microbiome_ecotypes]
- S. meliloti: 241 genomes, 191 (79%) plant-associated, 2 subclades. [src: plant_microbiome_ecotypes]
- P. amygdali: 239 genomes, 32 (13%) plant-associated, 3 subclades. [src: plant_microbiome_ecotypes]
- R. laguerreae: 175 genomes, 139 (79%) plant-associated, 2 subclades. [src: plant_microbiome_ecotypes]

The draft flagged P. amygdali on chi² alone (p = 0.031). That result fails Cochran's rule and Fisher's 2×2 collapse, and it does not survive Bonferroni in the larger scan. After the genome-ID (identifier) fix and the statistical validity checks, downstream H7 support remained weak, in 1/5 species. [src: plant_microbiome_ecotypes]

### Interpretation

The report's earlier statement of a null H7 result, with no subclade-level segregation, is replaced by the weak-support verdict above. That earlier statement was framed as consistent with Melnyk et al. (2019). They found that plant-lifestyle transitions in Pseudomonas are driven by convergent gain/loss of accessory genomic islands rather than core-genome phylogeny. The report also cites Satterwhite & Bergelson (2025), who found local host adaptation in 3/5 P. syringae pathovars but only 1/5 locally dominant. [src: plant_microbiome_ecotypes]

The report offers these readings as interpretation, not as measured results:

- Within-species plant adaptation is predominantly accessory-driven. In specific genera, notably Xanthomonas, accessory cassettes have stratified onto core-phylogenetic subclades. [src: plant_microbiome_ecotypes]
- Pathovar designations in those genera have a real phylogenetic basis at the within-species level. [src: plant_microbiome_ecotypes]
- Plant adaptation may be mediated by horizontal acquisition of accessory gene clusters that can appear in any phylogenetic background, rather than by vertical inheritance along specific clonal lineages. [src: plant_microbiome_ecotypes]
- Accessory genome profiling is therefore important where adaptation is predominantly accessory-driven. Core-genome phylotyping can still be informative in the specific genera, notably Xanthomonas, where accessory cassettes have stratified onto core-phylogenetic subclades. The null-phase conclusion that strain-level prediction requires accessory profiling rather than core-genome phylotyping was superseded by the weak-support verdict. [src: plant_microbiome_ecotypes]

### Caveats

Mesorhizobium sp002294985 and Agrobacterium pusense rest on Fisher's exact test alone, because small cells rule out the chi² test. The report also notes that 47/65 candidate species lack phylogenetic tree coverage in the data platform, which limits the scan. Host-by-subclade extensions are outside this section's claims, apart from one mention: 2/9 species showed robust pathovar-host segregation (X. campestris × Brassica, X. vasicola × Zea mays). [src: plant_microbiome_ecotypes]

## Subclade-by-host specialization and pathovar associations

Two of the nine testable species show robust subclade-by-host specialization: Xanthomonas campestris on Brassica and Xanthomonas vasicola on Zea mays. Both pass within-species and across-species Bonferroni correction. The report treats these two results as the robust ones. [src: plant_microbiome_ecotypes] See [[concepts/within-species-subclade-segregation-of-plant-association-and-host-specialization]] for the wider concept.

### Scope of the test

Nine species had enough plant-host annotation for a subclade × host test. The thresholds were at least 5 host-annotated genomes, at least 2 hosts and at least 2 subclades. The subclade scan on the full 18-species set was extended to host association on 2026-04-25, with within-species Bonferroni correction for the (subclade × host) pair search and a correction across species. Two species passed both corrections. [src: plant_microbiome_ecotypes]

### The two robust associations

*Xanthomonas campestris* segregates to Brassica hosts. In subclade 2, 46 of 47 genomes are on Brassica. The raw p is 2.7×10⁻¹², and it is 3.3×10⁻¹¹ after within-species pair-search Bonferroni. The report gives the same value for the Bonferroni-within and Bonferroni-across corrections. [src: plant_microbiome_ecotypes]

*Xanthomonas vasicola* segregates to *Zea mays*. The report gives 47/52 in subclade 0. The raw p is 1.4×10⁻¹¹, and the corrected p is 1.7×10⁻¹⁰. [src: plant_microbiome_ecotypes]

The report calls both canonical pathovar-host specializations, confirmed at the genomic level. It notes they are biologically expected. *X. campestris* pv. campestris is the canonical (textbook) Brassica pathogen. *X. vasicola* pv. vasculorum is a known maize/sugarcane pathogen. [src: plant_microbiome_ecotypes]

### Near miss

*Ralstonia solanacearum* passes the BH-FDR correction but not the across-species Bonferroni. Its values are p = 5.9×10⁻³ within species and q-BH 1.8×10⁻². [src: plant_microbiome_ecotypes] It therefore does not count among the robust associations.

### Genus-level synthesis

Among the 30 dossier genera, 4 contain at least one species with significant subclade × plant-association segregation. These are *Pseudomonas_E* (via *P. avellanae*), *Mesorhizobium* (via sp002294985), *Xanthomonas* (via *X. campestris* and *X. vasicola*) and *Agrobacterium* (via *A. pusense*). [src: plant_microbiome_ecotypes]

*Xanthomonas* is the only one of these genera with both H7 subclade segregation and H6 host segregation. The report concludes that strain-level plant adaptation there is both phylogenetically structured and host-specialized at the genomic level. [src: plant_microbiome_ecotypes]

The report's limitations section restates the H6 result as robust pathovar-host segregation in 2 of 9 species. Its future-directions section names the same two pairs, *X. campestris* × Brassica and *X. vasicola* × maize. [src: plant_microbiome_ecotypes]

## MGnify rhizosphere cross-validation, biome catalogue and biosynthetic gene clusters

The report cross-validated its pangenome-derived plant classification against the MGnify genome catalogue (20,473 species across 4 biomes). MGnify independently supported T3SS (type III secretion system) enrichment in rhizosphere biomes and yielded host-specific and core genus lists. Concordance of plant-associated genus lists was low (11.7% Jaccard), and the report says this limits the strength of its cross-validation conclusions. [src: plant_microbiome_ecotypes] See [[entities/kescience-mgnify]] and [[concepts/isolation-metadata-versus-metagenomic-cross-validation-of-plant-associated-taxa]].

### Biome catalogue and taxonomy bridge

The taxonomy bridge linked 20,473 MGnify species across 4 biomes to 1,185 pangenome genera, with 9,603 MGnify species in matched genera. The report integrates KBase Data Lakehouse pangenome data (293K genomes) with this catalogue. [src: plant_microbiome_ecotypes] Biome composition was uneven, and soil dominated:

- Soil: 19,472 species in 4,229 genera. [src: plant_microbiome_ecotypes]
- Tomato rhizosphere: 579 species in 309 genera. [src: plant_microbiome_ecotypes]
- Maize rhizosphere: 336 species in 212 genera. [src: plant_microbiome_ecotypes]
- Barley rhizosphere: 86 species in 52 genera. [src: plant_microbiome_ecotypes]

### T3SS and KEGG module enrichment

MGnify independently confirmed T3SS as a plant-association marker. Prevalence was roughly 2× higher in rhizosphere biomes (tomato 24.0%, maize 21.6%, barley 22.3%) than in bulk soil (12.3%). KEGG module M00332 (T3SS) was enriched in all 3 rhizosphere biomes (22–24%) over soil (12.3%). Modules M00238, M00769, M00136, M00615 and M00438 were each 2–3× enriched in rhizosphere. The report says this agrees with Gonzalez-Vallina et al. (2024), who found family-specific T3SS/T6SS (type VI secretion system) enrichment in rhizosphere metagenomes. It also cites Tampakaki (2022), who found T3SS widespread in both beneficial and pathogenic plant bacteria. The report states that the integration independently validates T3SS enrichment, mobilome patterns and core rhizosphere genera. [src: plant_microbiome_ecotypes]

### Host specificity and core genera

MGnify detected 17 genera across all 3 crop rhizospheres, including Pseudomonas_E, Streptomyces, Variovorax, Telluria and Acidovorax. It found 117 genera unique to tomato, 54 to maize and 5 to barley. The report calls the 17 shared genera a candidate core rhizosphere microbiome for crop-agnostic biocontrol. It calls host-specific genera candidates for crop-specific biocontrol formulations. It proposes targeted isolation of crop-specific protective genera, optionally screened against the matching H6 pathovars, and expects this to yield more effective biocontrol agents than generalist approaches. [src: plant_microbiome_ecotypes]

### Low classification concordance

Only 11.7% Jaccard overlap separated pangenome-derived plant genera (487) from MGnify rhizosphere genera (438). Pangenome classification uses cultivation metadata on where a strain was isolated. MGnify records where a genome is detected metagenomically. The report attributes the low overlap to these different data sources and to sampling biases, not to classification error. It suggests the 390 pangenome-only genera likely include opportunistic soil bacteria isolated from plants rather than rhizosphere specialists. It suggests the 341 MGnify-only genera may include uncultured lineages absent from GTDB. MGnify soil contained 93 pangenome plant genera that were absent from MGnify rhizosphere. The report reads this as broader environmental associations. [src: plant_microbiome_ecotypes]

### Biosynthetic gene clusters (BGCs)

In the MGnify integration, 84 plant-associated genera produce NRP/siderophore BGCs. Top producers were Mycobacterium (406), Pseudomonas_E (125) and Streptomyces (113). The report calls this consistent with the known importance of siderophore-mediated iron acquisition in plant colonization. It regards these genera as prime candidates for synthetic community design. It also proposes genus dossiers, core genera and BGC profiles as inputs to plant-growth-promoting synthetic communities, following Song et al. (2026) for Bacillus SynComs. [src: plant_microbiome_ecotypes]

The soil BGC analysis covered 579 pangenome genera with data. It classified 17,608 BGCs into MiBIG categories [src: plant_microbiome_ecotypes]:

- Polyketide: 23.1%. [src: plant_microbiome_ecotypes]
- NRP: 13.9%. [src: plant_microbiome_ecotypes]
- Saccharide: 13.2%. [src: plant_microbiome_ecotypes]
- RiPP: 12.6%. [src: plant_microbiome_ecotypes]
- Terpene: 12.7%. [src: plant_microbiome_ecotypes]

Average BGC-to-MiBIG similarity scores ranged from 0.38–0.89. [src: plant_microbiome_ecotypes]

### Limits on the MGnify comparisons

MGnify BGC, mobilome and defense annotations exist only for the soil biome. They are not available for the tomato, maize or barley rhizosphere biomes. The mobilome and BGC analyses therefore compare soil-dwelling plant-associated genera with soil-dwelling non-plant genera. They do not compare rhizosphere with bulk soil. The BGC genus results above carry this limit. The T3SS comparison does use rhizosphere biomes against soil. [src: plant_microbiome_ecotypes]

## Genome-ID mismatch and phylogenetic-tree coverage limits on subclade analysis

The report found two limits on its within-species subclade analysis: a genome-ID mismatch that produced a false null, and sparse phylogenetic-tree coverage that cannot be fixed inside the project. The ID mismatch was diagnosed and corrected, and the result was rerun. The tree-coverage gap is a database limit that the report calls irreducible for now. [src: plant_microbiome_ecotypes] See also [[concepts/within-species-subclade-segregation-of-plant-association-and-host-specialization]] and [[concepts/join-key-validity-and-identifier-format-mismatches]].

### The genome-ID mismatch and its correction

The report's first null result for within-species plant-association subclades came from a join failure, not from biology. NB12 reported 0/5 significant species for H7, and the report traced this to a genome-ID format mismatch. The table phylogenetic_tree_distance_pairs stores bare NCBI accessions (GCA_..., GCF_...). The file genome_environment.csv uses GTDB prefixes (GB_GCA_..., RS_GCF_...). After the merge, the is_plant_associated column was entirely NaN. In the Phase 2 pass, all 5 species therefore showed 0 testable subclade × plant-association enrichments, because the plant-associated subset dropped to zero. [src: plant_microbiome_ecotypes]

NB13 fixed this by prepending GB_ to GCA_ accessions and RS_ to GCF_ accessions. Matching went from 0 to 1306/1306 genomes. The fix recovered 599 plant-associated genomes across the 5 originally tested species, which NB12 had silently dropped. With the fix, the original 5-species set shows 1/5 significant under all metrics. The corrected result replaces the earlier 0/5 null. [src: plant_microbiome_ecotypes]

### Too few species in the original subset

The report also concludes that the original NB12 subset of 5 species, chosen by genome count, was too small for honest H7 conclusions. It reran the analysis on all 65 plant-associated species with ≥20 genomes, with output in data/subclade_full_scan.csv. That scan resolved the genome-ID linkage and ran the 18 species that had tree data. Of 17 testable species, 5 pass Bonferroni-Fisher, and 3 of those are also Cochran-valid. [src: plant_microbiome_ecotypes]

### Phylogenetic-tree coverage

Only 18 of the 65 plant-associated species with ≥20 genomes (28%) have any distance data in kbase_ke_pangenome.phylogenetic_tree_distance_pairs. The report used this table, which has 22.6M rows, to build within-species distance matrices for MDS visualization and clustering. [src: plant_microbiome_ecotypes]

The other 47 species are absent from the tree. [src: plant_microbiome_ecotypes] The report lists major plant-associated taxa among them:

- *Bradyrhizobium japonicum* and *B. diazoefficiens* [src: plant_microbiome_ecotypes]
- *Mesorhizobium ciceri* and *Sinorhizobium medicae* [src: plant_microbiome_ecotypes]
- *Burkholderia glumae* and *Methylobacterium extorquens* [src: plant_microbiome_ecotypes]
- *Streptomyces scabiei*, *Xylella taiwanensis* and *Clavibacter michiganensis* [src: plant_microbiome_ecotypes]

The report calls this a database-coverage limitation, not a project methodology issue. It says the gap bounds H7 power regardless of method. The true H7 effect across all 65 candidate species cannot be estimated until the GTDB tree is more completely populated in the KBase Data Lakehouse. The report notes this in docs/pitfalls.md under a new entry on phylogenetic-tree availability. [src: plant_microbiome_ecotypes]

### Proposed next steps

The report proposes expanding tree coverage, which would directly increase the power of any within-species phylogenetic analysis. It also lists two outstanding items. The first is accessory-gene presence/absence profiling as an alternative subclade definition, because the current method is core-phylogeny-based. The second is comparing gene-content trees with species trees to identify HGT-driven incongruences. Both need larger gene-cluster-by-genome data pulls than this project executed. [src: plant_microbiome_ecotypes]

## Pfam annotation gaps between bakta and InterProScan

The `bakta_pfam_domains` table undercounts Pfam domains compared with `interproscan_domains`. A direct audit of 22 marker Pfams found 12 absent from bakta and abundant in InterProScan. The Phase 1 zero-hit query had a separate, narrower cause: versioned Pfam IDs. The report's cause for the broader gap is a proposed explanation, not a tested one. [src: plant_microbiome_ecotypes] See also [[concepts/reference-database-table-choice-and-pfam-versioning-in-lakehouse-queries]], [[entities/bakta-pfam-domains]] and [[entities/interproscan-domain-annotation]].

### The zero-hit query and its fix

The Phase 1 NB02 query used exact IDs such as `WHERE pfam_id IN ('PF00771', …)` and returned zero rows. The cause was that `bakta_pfam_domains` stores versioned Pfam IDs (for example `PF13629.12`) instead of bare accessions. After the zero-hit query, that step fell back to gene-name keyword matching. An earlier account of NB02 said no Pfam hits were found, likely because of the query format. The report replaced it with the recovery result below. NB13 Cell 3 resolved the problem with a `LIKE 'PF00771%'` pattern. [src: plant_microbiome_ecotypes]

Re-running with LIKE patterns on the 10 Phase 2b marker Pfams recovered 19,364 domain hits across 7,962 species. Five of the 10 produced hits, and the other five returned 0 hits. [src: plant_microbiome_ecotypes] Per-Pfam results, as hits, species and core fraction:

- Nitrogenase NifH PF00142: 6,632 hits, 4,040 species, 32.4% core. [src: plant_microbiome_ecotypes]
- Cellulase GH5 PF00150: 6,898 hits, 3,234 species, 25.9% core. [src: plant_microbiome_ecotypes]
- Pectate lyase 3 PF12708: 4,149 hits, 2,283 species, 24.6% core. [src: plant_microbiome_ecotypes]
- Pectate lyase PF00544: 1,115 hits, 546 species, 20.8% core. [src: plant_microbiome_ecotypes]
- T6SS VgrG PF05943: 570 hits, 343 species, 10.9% core. [src: plant_microbiome_ecotypes]

The report considers the higher core-genome fraction of NifH (32.4%) than of the CWDEs (21–26%) consistent with its H2 pattern. [src: plant_microbiome_ecotypes]

### The 22-Pfam audit

After the paired adversarial review flagged a T3SS narrative inconsistency, the report audited all 22 marker Pfams queried across NB02 and NB10. Twelve of the 22 are completely absent from `bakta_pfam_domains` although abundant in `interproscan_domains`. [src: plant_microbiome_ecotypes] The absent set is dominated by secretion-system components. InterProScan hit counts:

- T3SS: PF00771 (18.6K), PF01313 (13.6K), PF01514 (15.0K), PF02579 (16.8K), PF04610 (15.6K), PF07916 (8.4K), PF09599 (0.3K), PF01312 (22.0K). [src: plant_microbiome_ecotypes]
- T4SS: PF03135 (11.0K), PF03743 (17.5K). [src: plant_microbiome_ecotypes]
- T6SS: PF05936 (7.5K, Hcp tube), PF04183 (7.5K). [src: plant_microbiome_ecotypes]

The 10 Pfams that are present in bakta, mostly nitrogen fixation and CWDEs, return only 10–35% of the InterProScan hit count. They are therefore undercounted but not absent. The report proposes, as a likely cause, that bakta uses a reduced "core" Pfam profile set while InterProScan uses the full Pfam-A release. [src: plant_microbiome_ecotypes]

### Effect on the project's conclusions

NB10 already used the `signature_acc` field of `interproscan_domains` for T3SS, T4SS, T6SS and CWDE markers. The report therefore judges its 280,193-hit InterProScan recovery correct and the refined cohort assignments unaffected. It also states that, because NB10 already uses InterProScan, the project's biological claims are unaffected. That recovery covered 24,595 species and added 2,804 species with CWDE domains (PF00150, PF00544) that the Phase 1 bakta-only search missed. NB13 Cell 3's LIKE recovery confirms, rather than expands, the InterProScan numbers for secretion-system Pfams. [src: plant_microbiome_ecotypes]

For nitrogen fixation and CWDEs, the LIKE recovery did add markers: 4,217 species gained at least one new marker that InterProScan had missed. These were 2,872 species for nitrogen fixation, 1,082 for CWDE pectinase and 811 for CWDE cellulase. The report describes these as cases where bakta and InterProScan diverge. [src: plant_microbiome_ecotypes]

### Recommendation

For future Lakehouse projects, the report advises treating `bakta_pfam_domains` as a supplement to `interproscan_domains`, not a substitute. It also advises cross-checking any Pfam-based query against the InterProScan table before concluding that a function is missing. [src: plant_microbiome_ecotypes]

## Genus dossiers and mechanism hypotheses for plant-associated genera

The genus dossiers integrate refined cohorts, cluster-robust marker survivors, MGnify mobilome and biosynthetic gene cluster (BGC) profiles, and species-level H7/H6 significance for 30 top plant-associated genera. Their main result is that these genera nearly all carry both plant growth promoting (PGP) and pathogenic markers, and every genus in the table below is assigned to the dual-nature cohort. The evidence is descriptive per-genus tabulation. See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]] for the cohort question. [src: plant_microbiome_ecotypes]

### The dossier deliverable

The refreshed file `genus_dossiers_v2.csv` has 30 genera × 23 columns. It joins the refined cohort distribution, a continuous PGP ratio, the top-3 PGP and pathogen markers per genus, and the genus-scale cluster-robust GLM survivors from NB14. It also holds MGnify mobilome and BGC profiles and species-level H7/H6 significance. Soil-biome MGnify data exist for 19/30 genera. [src: plant_microbiome_ecotypes]

Column definitions:
- PGP ratio is sum(n_pgp) / sum(n_pgp + n_pathogen) across plant-associated species in the genus. Values below 0.5 mark a genus as more pathogen-marker-rich, for example Xanthomonas at 0.28 and Chryseobacterium at 0.23. [src: plant_microbiome_ecotypes]
- Cluster-robust markers survive the cluster-robust GLM at q < 0.05 BH-FDR. [src: plant_microbiome_ecotypes]
- MGnify BGC counts come from the soil biome only. A dash means the genus is absent from MGnify soil. [src: plant_microbiome_ecotypes]

### Genus table

Each row gives plant-associated species, PGP ratio, MGnify soil BGCs, H7-significant species, H6-significant species–host pairs, and cluster-robust markers. A dash means none was listed, or no BGC data. Every genus is dual-nature. [src: plant_microbiome_ecotypes]

| Genus | Species | PGP ratio | Soil BGCs | H7 | H6 | Cluster-robust markers |
|---|---|---|---|---|---|---|
| Pseudomonas_E | 82 | 0.53 | 424 | P. avellanae | — | ACC, cellulase, pectinase, effector, phenazine, phosphate-sol, T3SS [src: plant_microbiome_ecotypes] |
| Rhizobium | 52 | 0.34 | 39 | — | — | ACC, cellulase, pectinase, effector, N-fix, phenazine, phosphate-sol, T3SS [src: plant_microbiome_ecotypes] |
| Mesorhizobium | 47 | 0.52 | 14 | M. sp002294985 | — | ACC, cellulase, pectinase, effector, N-fix, phenazine, phosphate-sol, T3SS [src: plant_microbiome_ecotypes] |
| Bradyrhizobium | 44 | 0.49 | 488 | — | — | ACC, cellulase, pectinase, effector, N-fix, phenazine, phosphate-sol, T3SS [src: plant_microbiome_ecotypes] |
| Streptomyces | 35 | 0.44 | 593 | — | — | cellulase, pectinase, effector, phenazine, phosphate-sol [src: plant_microbiome_ecotypes] |
| Microbacterium | 19 | 0.50 | 84 | — | — | cellulase, effector, phenazine, phosphate-sol [src: plant_microbiome_ecotypes] |
| Sphingomonas | 19 | 0.42 | 33 | — | — | cellulase, pectinase, effector, phenazine, phosphate-sol [src: plant_microbiome_ecotypes] |
| Methylobacterium | 17 | 0.41 | — | — | — | cellulase, pectinase, effector, phenazine, phosphate-sol [src: plant_microbiome_ecotypes] |
| Paraburkholderia | 14 | 0.49 | 61 | — | — | ACC, cellulase, pectinase, effector, N-fix, phenazine, phosphate-sol, T3SS [src: plant_microbiome_ecotypes] |
| Curtobacterium | 13 | 0.40 | 10 | — | — | cellulase, pectinase, phenazine [src: plant_microbiome_ecotypes] |
| Xanthomonas | 12 | 0.28 | — | X. campestris; X. vasicola | X. campestris × Brassica; X. vasicola × Zea mays | cellulase, pectinase, effector, phenazine, phosphate-sol, T3SS [src: plant_microbiome_ecotypes] |
| Rathayibacter | 11 | 0.43 | — | — | — | cellulase, pectinase, effector, phenazine, phosphate-sol [src: plant_microbiome_ecotypes] |
| Chryseobacterium | 11 | 0.23 | 8 | — | — | cellulase, pectinase, effector, phenazine [src: plant_microbiome_ecotypes] |
| Frankia | 10 | 0.60 | — | — | — | cellulase, pectinase, N-fix, phenazine, phosphate-sol [src: plant_microbiome_ecotypes] |
| Agrobacterium | 10 | 0.32 | — | A. pusense | — | cellulase, pectinase, effector, phenazine, phosphate-sol [src: plant_microbiome_ecotypes] |

These rows are the genera given for this section; the dossier covers 30 genera in total. Xanthomonas is the only genus here with H6-significant species–host pairs. [src: plant_microbiome_ecotypes]

Among the genera listed here, Streptomyces has the most soil BGCs (593), followed by Bradyrhizobium (488) and Pseudomonas_E (424). Methylobacterium, Xanthomonas, Rathayibacter, Frankia and Agrobacterium have no soil BGC data. The BGC counts cover the soil biome only, so they do not describe rhizosphere biomes. [src: plant_microbiome_ecotypes] See [[entities/kescience-mgnify]] for the data source.

### Mechanism hypotheses and confidence

The report grades mechanism hypotheses by cohort and confidence, as listed below. [src: plant_microbiome_ecotypes]

| Mechanism | Cohort | Confidence |
|---|---|---|
| Nitrogen fixation (nifHDK) | Beneficial | High [src: plant_microbiome_ecotypes] |
| Siderophore iron acquisition | Beneficial | High [src: plant_microbiome_ecotypes] |
| T3SS effector injection | Pathogenic | High [src: plant_microbiome_ecotypes] |
| Cell wall degradation (CWDE) | Pathogenic | High [src: plant_microbiome_ecotypes] |
| ACC deaminase stress relief | Beneficial | Medium [src: plant_microbiome_ecotypes] |
| Biocontrol antimicrobials (DAPG/phenazine) | Beneficial | Medium [src: plant_microbiome_ecotypes] |
| Context-dependent T6SS | Dual-nature | Medium [src: plant_microbiome_ecotypes] |
| PGP + secretion system co-occurrence | Dual-nature | Medium [src: plant_microbiome_ecotypes] |

Related pages: [[entities/bacterial-nitrogen-fixation-nif-genes]] and [[entities/acc-deaminase-acds]].

## Genome census, compartment assignment and plant host species

The genome census asked how many of 293,059 GTDB r214 genomes are plant-associated, which plant compartment each belongs to, and which host species they come from. It found 7,995 plant-associated genomes in 1,136 species, with the root and the unspecific Plant_other class largest and the endophyte class too small for the study's threshold. The evidence is metadata-based, so it depends on the quality of NCBI isolation_source records. [src: plant_microbiome_ecotypes]

### Census sources and classification

Plant association came from three sources: NCBI isolation_source regex matching (primary), ncbi_env EAV table cross-validation, and BacDive isolation records. The ncbi_env cross-validation upgraded 695 genomes. BacDive identified 2,482 plant strains but gave 0 new upgrades. The report reads this as complete overlap between BacDive and ncbi_env for the plant-associated genome set. Species-level classification used majority vote with mean confidence 0.88. [src: plant_microbiome_ecotypes]

Only 7,995 of 293,059 genomes (2.7%) had plant-associated annotations. The census counted 1,136 plant-associated species and 7,995 plant-associated genomes, against 25,375 known non-plant species and 285,064 known non-plant genomes. [src: plant_microbiome_ecotypes]

### Compartment assignment

Compartment assignments, as species and genomes:

- Root: 292 species, 2,446 genomes. [src: plant_microbiome_ecotypes]
- Rhizosphere: 160 species, 941 genomes. [src: plant_microbiome_ecotypes]
- Phyllosphere: 157 species, 1,334 genomes. [src: plant_microbiome_ecotypes]
- Endophyte: 29 species, 291 genomes. [src: plant_microbiome_ecotypes]
- Plant_other: 498 species, 2,983 genomes. [src: plant_microbiome_ecotypes]

Rhizobia dominate the root compartment: Rhizobium has 47 species, Mesorhizobium 45 and Bradyrhizobium 41. The phyllosphere is dominated by Sphingomonas (16 species), Methylobacterium (13) and Pseudomonas_E (13). Pseudomonas_E is the only genus with significant presence across all compartments. [src: plant_microbiome_ecotypes]

The endophyte class, at 29 species, fell below the study's 30-species threshold. The report proposes more targeted isolation to expand it, which would allow a full four-way compartment comparison. [src: plant_microbiome_ecotypes]

### Plant host species

The report parsed 11,852 genomes with identifiable plant hosts from NCBI isolation_source. Species-level aggregation gave 1,307 species across 19 testable hosts, each with at least 10 species. Rice (Oryza sativa) is the most common host. [src: plant_microbiome_ecotypes] Species counts per host:

- rice: 286 [src: plant_microbiome_ecotypes]
- Arabidopsis thaliana: 184 [src: plant_microbiome_ecotypes]
- wheat: 122 [src: plant_microbiome_ecotypes]
- maize: 98 [src: plant_microbiome_ecotypes]
- soybean: 84 [src: plant_microbiome_ecotypes]
- potato: 58 [src: plant_microbiome_ecotypes]
- tomato: 57 [src: plant_microbiome_ecotypes]
- sugarcane: 47 [src: plant_microbiome_ecotypes]
- lettuce: 34 [src: plant_microbiome_ecotypes]
- banana: 30 [src: plant_microbiome_ecotypes]
- pepper: 25 [src: plant_microbiome_ecotypes]
- cotton: 24 [src: plant_microbiome_ecotypes]
- grape: 22 [src: plant_microbiome_ecotypes]
- strawberry: 18 [src: plant_microbiome_ecotypes]
- peanut: 17 [src: plant_microbiome_ecotypes]
- citrus: 14 [src: plant_microbiome_ecotypes]
- tea: 13 [src: plant_microbiome_ecotypes]
- tobacco: 12 [src: plant_microbiome_ecotypes]
- apple: 10 [src: plant_microbiome_ecotypes]

### Limits

Compartment classification rests on NCBI isolation_source metadata of variable quality and coverage. [src: plant_microbiome_ecotypes]

## Adversarial-review closure, data sources and study limitations

The report closed its adversarial-review issues in follow-up notebooks and a close-out commit. It also lists the data tables it used and states several limits that remain. The closure is the report's own account of its work. [src: plant_microbiome_ecotypes]

### Adversarial-review closure

Three fixable issues were resolved in notebooks NB13–NB15. They were the tautological genus-level validation, the original zero-hit Pfam query (documented as a limitation), and the NB12 subclade genome-ID mismatch. Four statistical controls that the research plan specified but Phase 1 had not run were also completed: C1, C4, I1, and within-genus label shuffling. The report states that all five issues from the paired adversarial review of 2026-04-24 were closed on 2026-04-25. NB08 separately reports twelve additional analyses that addressed concerns raised during adversarial review. [src: plant_microbiome_ecotypes]

For the wider review framework, see [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

### Close-out of research-plan deviations

Four gaps between the plan and its execution were closed in commit `8f9086e`. The report states that all four are formally closed and that the plan is fully reconciled with execution. [src: plant_microbiome_ecotypes]

- NB04's genus-level logistic-regression cell called bare `logit(...)`, but the import was `import statsmodels.formula.api as smf`, so the call should have been `smf.logit(...)`. The cell now points readers to NB14's cluster-robust GLM as the canonical Phase 2b answer. The original code is kept verbatim in a fenced block for chronology. [src: plant_microbiome_ecotypes]
- NB13 was planned as a co-occurrence network expansion. It was re-scoped to validation, Pfam and subclade fixes when the review found higher-priority methodological issues. [src: plant_microbiome_ecotypes]
- The complementarity sub-item (`complementarity_v2.csv`) was kept and run in NB14 Cell 5, which closed H3's I1 issue. [src: plant_microbiome_ecotypes]
- The remaining NB13 sub-items are deferred as exploratory enhancements. The H3 verdict does not depend on them. [src: plant_microbiome_ecotypes]

### Novelty claim

The report describes its classification of 25,660 bacterial species into plant-interaction cohorts, using pangenome-scale marker genes, as the first systematic classification at this scale. It contrasts this with earlier studies of tens to hundreds of genomes. [src: plant_microbiome_ecotypes]

### Data sources

The report drew on the following tables.

| Database | Tables | Use |
|---|---|---|
| `kbase_ke_pangenome` | `genome`, `gene_cluster`, `pangenome`, `gtdb_taxonomy_r214v1`, `gtdb_metadata`, `bakta_annotations`, `bakta_pfam_domains`, `eggnog_mapper_annotations`, `gapmind_pathways` | Core pangenome data, functional annotations, pathway predictions [src: plant_microbiome_ecotypes] |
| `kbase_ke_pangenome` | `ncbi_env` | Environmental metadata for genome classification [src: plant_microbiome_ecotypes] |
| `kbase_ke_pangenome` | `interproscan_domains`, `interproscan_go`, `interproscan_pathways` | InterProScan domain hits, GO terms and MetaCyc pathways for novel ortholog group (OG) annotation (Phase 2) [src: plant_microbiome_ecotypes] |
| `kbase_ke_pangenome` | `phylogenetic_tree`, `phylogenetic_tree_distance_pairs` | Within-species phylogenetic distances for subclade clustering (Phase 2) [src: plant_microbiome_ecotypes] |
| `kescience_mgnify` | `species`, `genome`, `gene_mobilome`, `gene_bgc`, `genome_kegg_module`, `genome_cog` | MGnify rhizosphere/soil genome catalogue: mobilome, biosynthetic gene cluster (BGC) and KEGG profiles (Phase 2) [src: plant_microbiome_ecotypes] |
| `kescience_bacdive` | `isolation`, `sequence_info`, `metabolite_utilization` | Strain-level isolation source and metabolic phenotypes [src: plant_microbiome_ecotypes] |
| `nmdc_arkin` | `taxonomy_features`, `study_table` | Community ecology co-occurrence data [src: plant_microbiome_ecotypes] |

### Limitations

- The marker set remains literature-curated. [src: plant_microbiome_ecotypes]
- Phylogeny versus ecology variance decomposition remains future work. [src: plant_microbiome_ecotypes]
- The dual-nature classification rests on gene presence. [src: plant_microbiome_ecotypes] Presence of both PGP and pathogenic markers does not show that both are expressed. Transcriptomic or experimental validation is needed to tell genuine lifestyle flexibility from annotation artifacts. One example is T6SS genes serving inter-bacterial competition rather than pathogenicity. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

### Proposed follow-up

The report proposes RNAseq under beneficial versus pathogenic conditions. This would show whether the two gene sets are co-expressed or differentially regulated. The NB11 17-genera core rhizosphere set and the species-level Tier-1 markers (nitrogen fixation, ACC deaminase, type III secretion system, T3SS) offer candidate organisms and gene targets for such experiments. [src: plant_microbiome_ecotypes]

## Data files from the genome census to the phase 1 synthesis

The report provides its outputs as CSV tables in `data/`. They cover compartment classification, marker hits, enrichment, genus-level abundances, genus-pair complementarity scores and annotations of the 50 plant-enriched ortholog groups (OG). [src: plant_microbiome_ecotypes]

### Files a result depends on

- Compartment classification: `data/genome_environment.csv` has 293,059 rows of per-genome compartment classification. [src: plant_microbiome_ecotypes] `data/species_compartment.csv` has 26,511 rows of species-level assignments by majority vote. [src: plant_microbiome_ecotypes]
- Marker detection: `data/bakta_marker_hits.csv` (387,822 rows) [src: plant_microbiome_ecotypes] and `data/kegg_marker_hits.csv` (39,640 rows, KEGG ortholog marker hits) [src: plant_microbiome_ecotypes] hold hits. `data/pfam_marker_hits.csv` has 0 rows because no Pfam domain hits were found. [src: plant_microbiome_ecotypes]
- Cohorts: `data/cohort_assignments.csv` holds the final composite cohort assignments, 25,660 rows. [src: plant_microbiome_ecotypes]
- Enrichment: `data/enrichment_results.csv` holds OG-level results in 5,671 rows. [src: plant_microbiome_ecotypes] `data/logistic_phylo_controlled.csv` holds 50 rows of phylo-controlled logistic regression results. [src: plant_microbiome_ecotypes]
- Novel plant-enriched OGs: `data/novel_plant_markers.csv` has 50 rows of novel plant-enriched OGs. [src: plant_microbiome_ecotypes] Annotations include eggNOG per-gene-cluster annotations (1,206,652 rows) [src: plant_microbiome_ecotypes], InterProScan domain hits (4,455 rows) [src: plant_microbiome_ecotypes] and Bakta gene/product annotations (12,580 rows). [src: plant_microbiome_ecotypes]
- Genus abundances: `data/nmdc_genus_abundance.csv` holds 40,271 rows of genus-level abundances. [src: plant_microbiome_ecotypes]
- Complementarity: `data/complementarity_network.csv` holds 2,346 genus-pair scores. [src: plant_microbiome_ecotypes]

## Data files from the refined analyses and phase 2b corrections

The report supplies CSV outputs and notebooks for its refined analyses and Phase 2b corrections. [src: plant_microbiome_ecotypes]

The full host–subclade scan is stored in data/h6_host_subclade_full.csv. The report calls it the new Phase 2b evidence behind the revised H6 verdict, which is recorded in data/hypothesis_verdicts_final.csv. Genome-level subclade assignments for the 18 species with phylogenetic data are in data/species_subclade_definitions_full.csv. The full subclade scan is in data/subclade_full_scan.csv. [src: plant_microbiome_ecotypes]

The Phase 2b robustness controls are stored as separate files. L1 phylogenetic controls are in data/regularized_phylo_control.csv. Within-genus shuffling is in data/sensitivity_shuffle.csv. Cluster-robust GLM results are in data/c1_cluster_robust.csv. The compartment results are in data/sensitivity_results.csv, data/h1_dbrda_results.csv and data/h1_compartment_dispersions.csv. [src: plant_microbiome_ecotypes]

The corrected complementarity analysis is documented in 14_deferred_controls.ipynb and data/complementarity_v2.csv. The Pfam recovery analysis is documented in 13_validation_pfam_subclade.ipynb, with its hit, impact and audit tables. [src: plant_microbiome_ecotypes]

## Notebooks and scripts

The report provides fifteen numbered analysis notebooks and four standalone scripts. The notebooks cover genome census, marker survey, enrichment, compartment profiling, genomic architecture, complementarity, synthesis, adversarial revisions, MGnify integration, subclade analysis and final verdicts. [src: plant_microbiome_ecotypes]

Several results depend on specific files:

- `14_deferred_controls.ipynb` holds the L1-regularized logit, genome-size covariate, within-genus shuffling and prevalence-weighted complementarity controls. [src: plant_microbiome_ecotypes]
- `_run_c1_cluster_robust.py` fits a cluster-robust GLM (clustered by genus) for 17 markers. It gives Wald inference without L1 shrinkage (item 18, 2026-04-25). [src: plant_microbiome_ecotypes]
- `_run_subclade_full_scan.py` runs the full 65→18 species subclade × plant-association scan. It uses Bonferroni and BH-FDR correction (item 19, 2026-04-25). [src: plant_microbiome_ecotypes]
- `_run_h6_host_subclade.py` runs the 18-species subclade × host plant scan. It applies Bonferroni correction within and across species. [src: plant_microbiome_ecotypes]
- `_run_h1_dbrda.py` decomposes H1 location versus dispersion with PERMANOVA, PERMDISP and db-RDA (item 20, 2026-04-25). [src: plant_microbiome_ecotypes]
- `13_validation_pfam_subclade.ipynb` fixes the subclade genome IDs. `12_subclade_og_analysis.ipynb` is kept for figure provenance of the 5-species subset. [src: plant_microbiome_ecotypes]
- `11_mgnify_integration.ipynb` documents the MGnify analysis. [src: plant_microbiome_ecotypes]
- The adversarial issue disposition table points to notebooks 13, 14 and 15. [src: plant_microbiome_ecotypes]
- `15_final_synthesis.ipynb` gives the final H0–H7 verdicts, integrating Phase 2b corrections. [src: plant_microbiome_ecotypes]

## Caveats and Open Work

- Plant-compartment classification rests on NCBI isolation_source metadata of variable quality, and only 7,995 of 293,059 genomes (2.7%) are plant-annotated. [src: plant_microbiome_ecotypes]
- Many markers (flagella, chemotaxis, biofilm, quorum sensing, secretion systems) are ubiquitous across bacteria and not plant-specific. [src: plant_microbiome_ecotypes]
- Chemotaxis and flagella contribute substantially to dual-nature classification. [src: plant_microbiome_ecotypes]
- The C-score PGP–pathogen exclusion test is structurally underpowered in the NMDC data. The report says dual-nature genera dominate under both marker panels, so it is not a panel artifact. [src: plant_microbiome_ecotypes] Only 80.7% of NMDC genera matched, and sensitivity to that loss was deferred. [src: plant_microbiome_ecotypes]
- GapMind core-level completeness scored 0% across all compartments, suggesting the threshold is too stringent. [src: plant_microbiome_ecotypes]
- 47 of 65 candidate species lack phylogenetic-tree coverage. The report calls this a database limit that leaves the H7 effect across all 65 species unestimable. [src: plant_microbiome_ecotypes]
- L1 bootstrap confidence intervals are biased near zero, and 100 bootstraps is small. [src: plant_microbiome_ecotypes] A full phylogenetic mixed model was intractable at 25K x 25K, so the genus-level GLM is a practical stand-in. [src: plant_microbiome_ecotypes] A permulation-style test against the full GTDB tree is the stricter follow-up. [src: plant_microbiome_ecotypes]
- Accessory-gene presence/absence subclade definitions and gene-content trees remain outstanding. [src: plant_microbiome_ecotypes]
- The report treats the T3SS dual interpretation as a context-dependent classification. [src: plant_microbiome_ecotypes]

## Slots Into

- [[concepts/compartment-specific-functional-differentiation-of-plant-associated-bacteria]]: the refined compartment effect is a location-only R² of 0.060, about 6% of variance [src: plant_microbiome_ecotypes], whereas the original Phase 1 R² of 0.527 was an inflated artifact. [src: plant_microbiome_ecotypes]
- [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]]: dual-nature rates range from 25.2% to 78.7% by method, and the label fails at species level. [src: plant_microbiome_ecotypes]
- [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]]: beneficial clusters are 64.6% core, against 45.2% for pathogenic clusters. [src: plant_microbiome_ecotypes]
- [[concepts/within-species-subclade-segregation-of-plant-association-and-host-specialization]]: 5 of 17 species show segregation, and 2 of 9 show host specialization. [src: plant_microbiome_ecotypes]
- [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]]: adversarial review replaced inflated and circular results. [src: plant_microbiome_ecotypes]
- [[concepts/domain-based-marker-detection-and-annotation-method-bias]]: 12 of 22 marker Pfams are absent from bakta but abundant in InterProScan. [src: plant_microbiome_ecotypes]
