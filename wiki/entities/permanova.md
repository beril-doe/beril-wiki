---
type: "Method"
description: "Permutational multivariate analysis of variance used to partition community or profile variance among factors; does not cover PERMDISP dispersion tests or db-RDA."
sources: ["summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
aliases: ["PERMANOVA-like test", "PERMDISP", "db-RDA", "distance-based redundancy analysis", "permutational multivariate analysis of variance"]
---
# PERMANOVA

Permutational multivariate analysis of variance used to partition community or profile variance among factors; does not cover PERMDISP dispersion tests or db-RDA.

## How the test was used

Projects ran it on Bray-Curtis distances in several designs. Harvard Forest used Bray-Curtis genus distances. [src: harvard_forest_warming] The lignin enrichment report used a 3-tier design with 999 permutations and Bray-Curtis distances. [src: lignin_community_enrichment] The prophage report used Bray-Curtis distances of prophage module composition on n=1,773 species with 99 permutations. [src: prophage_ecology] The plant microbiome report used PERMDISP and db-RDA (distance-based redundancy analysis) on 607 species with the refined 17-marker panel and Jaccard distance, with 999 permutations. [src: plant_microbiome_ecotypes] The NEON report paired PERMANOVA with PCoA (principal coordinates analysis) on habitat and soil chemistry. [src: neon_mag_functional_discovery] The Pseudomonas carbon report used a "PERMANOVA-like" permutation test (999 permutations) comparing within-group and between-group Euclidean distances. [src: pseudomonas_carbon_ecology]

## Results by project

### Subsurface sediment and groundwater (SSO)
In 37 sediment core segments, hydrogeological zone explained 27.5% of community variance (F = 4.05, p = 0.0001). Well identity explained 19.2% but was not significant (F = 0.80, p = 0.979). In the groundwater stability analysis the pattern differed: well explained R² = 49.9% (p = 0.001) and filter size 10.1% (p = 0.001). Depth explained 2.5% (p = 0.430) and date 0.8% (p = 0.998). [src: enigma_sso_asv_ecology]

### Harvard Forest warming
Horizon explained far more than treatment. Treatment R²=7.6% (p=0.069), horizon R²=30.6% (p=0.0002), and the treatment × horizon 4-cell R²=41% (p=0.0002). In the paired n=25 subset, treatment pseudo-F was 3.12 in DNA (R²=11.9%, p=0.020) and 0.76 in RNA (R²=3.2%, p=0.60). The direct-only sensitivity analysis, which removes the incubation confound, gave no significant result: DNA × mineral n=14, F=1.75, R²=12.7%, p=0.081; RNA × mineral n=11, F=1.15, R²=11.4%, p=0.254; RNA × organic n=14, F=1.33, R²=10.0%, p=0.190. [src: harvard_forest_warming]

### Lignin enrichment
Group explained most variance in bacteria and less in fungi. The list gives F, R², p for bacteria, then fungi.
- M1, Base vs R1: bacteria 394.42, 0.992, 0.008; fungi 6.92, 0.698, 0.003. [src: lignin_community_enrichment]
- M2, R2 factorial, group: bacteria 41.12, 0.939, 0.001; fungi 1.72, 0.424, 0.011. [src: lignin_community_enrichment]
- M3, all 7 groups: bacteria 111.35, 0.979, 0.001; fungi 3.02, 0.582, 0.001. [src: lignin_community_enrichment]

In the bacterial R2 factorial, R1 history gave F=14.31, R²=0.589, p=0.002, and R2 labile C gave F=4.85, R²=0.327, p=0.018. Pairwise PERMANOVA with 3 vs 3 samples has a permutation floor of p~0.10. [src: lignin_community_enrichment] See [[concepts/small-sample-limits-in-community-amplicon-statistics]].

### NEON functional gene content
Functional gene content partitioned by habitat with pseudo-F = 137, p = 0.001 (soil n=1,800; benthic n=618; water n=88). Within soil, pH bin (4 levels) had n = 1,700, pseudo-F = 32.5, R² = 5.4% and passed the 5% threshold. Soil horizon (O / M) had n = 1,800, pseudo-F = 40.5, R² = 2.2% and failed it. Both had p = 0.001, the smallest value attainable with 999 permutations. [src: neon_mag_functional_discovery]

### Plant compartments
The headline compartment effect shrank sharply under scrutiny. The original Phase 1 25-marker PERMANOVA gave R² = 0.527 (pseudo-F = 235.1, p = 0.001). Excluding the top-3 species per compartment dropped it to 0.072, an 86% loss, still significant at p = 0.001, leaving a small residual effect. The refined 17-marker panel on all 607 species gave R² = 0.071 (pseudo-F = 23.2). The report attributes the gap to marker panel and genome-count distribution, not sample size. It calls 0.527 an inflated artifact of a few genome-rich species. [src: plant_microbiome_ecotypes]

PERMDISP found dispersion heterogeneity (F = 15.6, p = 0.001); root was tightest (0.452), phyllosphere intermediate (0.503), rhizosphere most variable (0.528). db-RDA gave location-only R² = 0.060 (0.0595 in one statement), about 84% of the PERMANOVA R². The report concludes the residual effect is small but real and mostly location. Because PERMDISP was significant, it treats PERMANOVA R² as an upper bound. An earlier NB08 PERMDISP also found cohort dispersion heterogeneity (H=33.12, p=3.0e-7). The report uses PERMANOVA rather than logit as primary compartment test. [src: plant_microbiome_ecotypes] See [[concepts/compartment-specific-functional-differentiation-of-plant-associated-bacteria]].

### Prophage modules
Environment significantly predicted prophage module composition (F 30.04, p 0.01, 10 groups), as did host family phylogeny (F 6.17, p 0.01, 294 groups). Genome size quartile also predicted it (F 212.99, p 0.01, 4 groups); all three predictors were significant at p=0.01. The results file holds 3 rows of PERMANOVA results. [src: prophage_ecology]

### Pseudomonas carbon profiles
Among 54 free-living and plant-associated Pseudomonas species (>=5 genomes, >=60% majority environment agreement), carbon pathway profiles were associated with isolation environment (p = 0.006). Between-group mean distance was 2.054, above the within-group mean of 1.890. The between/within ratio was 1.087 (p = 0.006). The report reads this as evidence of metabolic niche partitioning, since pathway composition is non-randomly associated with environment even among free-living species. This is an interpretation, and the test is a PERMANOVA-like permutation test rather than a full PERMANOVA. [src: pseudomonas_carbon_ecology]

### Soil metals and community COG profiles (db-RDA)
The soil metal report used db-RDA, not PERMANOVA. It gave R² = 0.799, p = 0.005 (999 permutations), reported as metals explaining 80% of variance in community COG (clusters of orthologous groups) profiles after conditioning on batch/project effects. The report argues the association is not a statistical artefact of batch effects because project accession was conditioned out. It cautions that the R² may describe metals' explanation of residual rather than total variance if project effects account for most variance. The unconditional R² for metals alone is not reported and may be substantially lower. Reporting it is still pending. [src: soil_metal_functional_genomics]

### Related exploratory variance partitioning (not a PERMANOVA)
The metal ecology report did not run a PERMANOVA. It used an exploratory inverse RDA/variance partitioning on CLR (centered log-ratio) abundances of top-200 genera in n=5,000 subsampled MicrobeAtlas samples. All variables explained R²=0.110. Unique metals gave R²=0.064, unique pH+climate 0.041, shared 0.005. The report calls the metal fraction 58% larger, reversing the usual expectation. These R² are unadjusted, not permutation-tested, and descriptive. [src: comprehensive_metal_ecology]

## Open Directions
- Run PERMDISP alongside the Harvard Forest and SSO PERMANOVAs to check whether treatment or zone effects are location or dispersion.
- Add permutation tests and adjusted R² to the metal variance partitioning.
- Re-run lignin pairwise tests with more replicates to get below the p~0.10 floor.
- Report the unconditional soil db-RDA R² for metals alone next to the conditional 0.799.
- Run a full PERMANOVA with a dispersion check on the Pseudomonas carbon profiles.
