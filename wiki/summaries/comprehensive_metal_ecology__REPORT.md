---
type: "Summary"
description: "Summary of the project Metal-Gene Density Predicts Ecological Niche Breadth in Prokaryotes."
doc_type: "short"
full_text: "sources/comprehensive_metal_ecology__REPORT.md"
---
# Metal-Gene Density Predicts Ecological Niche Breadth in Prokaryotes

This report asks whether bacteria that carry more metal genes per megabase (Mb) occupy narrower ecological niches. Its main answer is yes, but the effect is small. In 1,574 bacterial genera, per-Mb metal-gene density was negatively associated with standardised Levins' niche breadth (β = −0.021, p = 2.1×10⁻⁸, r² = 0.046). The archaeal replication has the same sign but is not significant (n = 95, β = −0.014, p = 0.119). Several analyses are labelled exploratory in the claims below. [src: comprehensive_metal_ecology]

## Key Findings

### A small, robust negative association that is not specific to metal genes

The primary bacterial association survives the confounder checks and most sensitivity analyses. Genome size is the only covariate that attenuated it substantially (46.7%, below the pre-specified 50% threshold; the association survives at p = 0.006). Isolation source attenuated it by 14.5%. Adding latitude amplified the coefficient (0.021 → 0.031). The report reads this as removing a between-latitude composition effect. [src: comprehensive_metal_ecology]

The effect is small and the report says breadth is multidimensionally determined. The report also shows the signal is not unique to metal genes. Pre-specified housekeeping "negative controls" were themselves significantly negative, which the report reads as a pervasive genome-streamlining baseline. In the 19-category functional landscape, 14 categories were significantly negative, and the metal-gene signal ranked 11th. A coreness-matched permutation did not single out the metal-gene set (emp_p = 0.298). A predictor permutation did separate it from zero, at 7.14 SD below the null mean. The report therefore argues that the appropriate null is the housekeeping β, not zero. Five non-metal categories show no association and serve as true-negative controls. [src: comprehensive_metal_ecology] See [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]] and [[concepts/robustness-and-replication-of-niche-breadth-associations]].

### Replication is weak outside the primary dataset

The Australian replications are mixed. The Australia-only NGSA replication P3 is near zero (β = −0.002, p = 0.755). P4, the soil-metal-concentration analysis, is classed only as a partial replication. The P5 AusMicrobiome result is not independent, because its 482 genera are a subset of P1 and it uses the same predictor. The independent Earth Microbiome Project (EMP) niche metric gives a similar effect size (β = −0.019) that is not significant (p = 0.099, n = 539). Within-phylum results are consistent: Proteobacteria are significant after FDR correction (q = 0.00018). [src: comprehensive_metal_ecology]

### Internal structure: resistance genes null, cofactor genes strongest

Inside the metal-gene set, resistance/detoxification KOs (KEGG orthologs) show no association (β ≈ 0, p = 0.66). Cofactor biosynthesis shows the strongest signal (β = −0.033, FDR p = 5.2×10⁻⁹), equal to the housekeeping baseline. The effect is negative across all nine metals tested. The report calls this split distinctive to metal genes. Caution applies because the cofactor category rests on 7 KOs. [src: comprehensive_metal_ecology] See [[concepts/constitutive-versus-inducible-gene-classes-in-niche-breadth-associations]].

### Horizontal transfer, environment and co-occurrence (exploratory)

These exploratory analyses are hypothesis-generating. Thirteen "double-signal" KOs are candidates for horizontal gene transfer (HGT). The report's summary describes them as resistance, transport and sensing genes, but its table also labels some of them Other. They have higher Fritz & Purvis D than controls. [src: comprehensive_metal_ecology] The plasmid evidence has two parts. The focused comparison of double-signal resistance KOs against background resistance KOs is marginally significant in both databases (NCBI p = 0.045; BV-BRC p = 0.044, with a BV-BRC confirmatory p = 0.047). The report calls it underpowered and driven mainly by merD. [src: comprehensive_metal_ecology] The broader resistance-versus-non-resistance comparison does not replicate. It gives NCBI p = 0.020 and BV-BRC p = 0.118. [src: comprehensive_metal_ecology] Metal-gene density predicts a narrower soil pH niche and a narrower composite environmental gradient, but not temperature range. The co-occurrence analysis regressed positive-partner counts per genus on metal-gene density. Its positive-partner signal is relative enrichment within a near-saturated network. Niche breadth correlates with partner count, so this signal may not be independent of the primary axis. [src: comprehensive_metal_ecology] See [[concepts/horizontal-transfer-signatures-of-metal-resistance-genes]] and [[concepts/co-occurrence-network-structure-and-metal-tolerance-guilds]].

### Mechanism tests do not remove the signal

Across nine latitude-mechanism models, β_metal stayed between −0.019 and −0.023. Soil redox does not mediate the bedrock chromium signal. Contemporary soil metal hazard quotients did not predict niche breadth (p = 0.291). [src: comprehensive_metal_ecology] See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]].

## Primary metal-gene density and niche breadth: sensitivity, archaea and clade consistency

The report finds that higher metal-gene density goes with narrower niche breadth in bacteria. The association is significant in the primary test, holds under most pre-specified sensitivity checks, and has the same sign in all four large phyla. The archaeal replication is not significant. The effect is small (r² = 0.046). [src: comprehensive_metal_ecology]

### Primary bacterial test

In 1,574 bacterial genera matched across the GTDB phylogeny and global MGnify MAG (metagenome assembled genomes) data, per-Mb Tier 1+2 metal-gene KO density was negatively associated with standardised Levins' niche breadth. The estimates were β = −0.021, SE = 0.0037, t = −5.63, p = 2.1×10⁻⁸, FDR joint p = 6.4×10⁻⁸, Pagel's λ = 0.757, ΔAIC = −29.4 and r² = 0.046. The set contained 140 KOs. The report states that the pre-registered hypothesis H1 (β < 0) is confirmed. It reports that the result survives correction for genome size, GC content, isolation source and dominant biome. [src: comprehensive_metal_ecology]

The report reads the moderate λ as showing that shared ancestry explains the relationship only in part. Levins' B_std came from MicrobeAtlas Env_Level_1 habitat categories, not soil chemistry. This keeps the niche-breadth and metal-concentration axes independent. Metal-gene density explains only a small fraction of genus-level niche-breadth variance, and the report says breadth is multidimensionally determined. [src: comprehensive_metal_ecology]

The confirmatory tests were pre-specified with directional hypotheses and decision rules before data inspection. Exploratory analyses embedded in some findings were not pre-specified. Finding 9 and the NB17–NB24 exploratory analyses were designed after the P1 result was seen. They inform mechanism only and cannot shift the H1 classification. [src: comprehensive_metal_ecology]

### Sensitivity analyses

Across the 8 pre-specified sensitivity analyses, all listed checks are directionally consistent with H1. All have β < 0 and 5 are significant at p < 0.05. The p-values are raw, with one test per check and no within-family multiplicity correction. [src: comprehensive_metal_ecology]

- S1, λ = 0 (OLS): β = −0.032, raw p ≈0, stronger. [src: comprehensive_metal_ecology]
- S2, λ = 1 (Brownian): β = −0.018, raw p = 3.7×10⁻⁶, consistent. [src: comprehensive_metal_ecology]
- S3, archaea, min n=5: β = −0.018, raw p = 0.084, directionally consistent but underpowered. [src: comprehensive_metal_ecology]
- S4/S5, min n=50/150: β = −0.021, raw p = 2.1×10⁻⁸, identical to primary. [src: comprehensive_metal_ecology]
- S6, raw Levins' B: β = −0.286, raw p = 1.1×10⁻¹¹, stronger. [src: comprehensive_metal_ecology]
- S8, Northern hemisphere: β = −0.030, raw p = 3.2×10⁻⁶, stronger. [src: comprehensive_metal_ecology]
- Soil-restricted: β = −0.033, raw p = 0.007, stronger. [src: comprehensive_metal_ecology]

The λ = 0 and λ = 1 results lead the report to conclude that the signal is not an artefact of any single phylogenetic correction assumption. [src: comprehensive_metal_ecology]

The evidence-tier sensitivity checks vary the KO set:

- The primary Tier 1+2 set (140 KOs, 1,574 genera) gives β = −0.021 and p = 2.1×10⁻⁸. [src: comprehensive_metal_ecology]
- The all-non-ambiguous set T1.4 (444 KOs, 1,073 genera) gives β = −0.027 and p = 5.0×10⁻⁸, significant. [src: comprehensive_metal_ecology]
- The BacMet-only set T1.5 (188 KOs, 1,073 genera) gives β = −0.011 and p = 0.050, which the report classes as borderline. [src: comprehensive_metal_ecology]

### Archaea

The archaeal replication (P2, GTDB archaeal tree, n = 95) gave β = −0.014 (p = 0.119). It is directionally consistent with P1 but not significant. The primary archaeal test gave λ = 0.726, SE = 0.0087 and joint-FDR p = 0.178. The report suggests the null likely reflects low power at n = 95 combined with the small effect size. This is a suggested explanation, not a tested one. The archaeal sensitivity check with min n=5 was likewise non-significant (β = −0.018, p = 0.084). [src: comprehensive_metal_ecology]

### Consistency within clades

Within-phylum PGLS in the four most speciose bacterial phyla tests whether inter-phylum contrasts drive the overall signal. Proteobacteria and Actinobacteria are significant after FDR correction, while Firmicutes and Bacteroidetes are not. [src: comprehensive_metal_ecology]

- Proteobacteria: n = 677, λ = 0.778, β = −0.021, 95% CI [−0.031, −0.011], q_BH = 0.00018, significant. [src: comprehensive_metal_ecology]
- Actinobacteria: n = 204, λ = 0.779, β = −0.035, 95% CI [−0.057, −0.014], q_BH = 0.0025, significant. [src: comprehensive_metal_ecology]
- Firmicutes: n = 334, λ = 0.629, β = −0.015, CI [−0.031, +0.000], q_BH = 0.073, borderline and not significant. [src: comprehensive_metal_ecology]
- Bacteroidetes: n = 183, λ = 0.917, β = −0.009, CI [−0.029, +0.011], q_BH = 0.397, not significant. [src: comprehensive_metal_ecology]

All four estimates are negative. Cochran's Q = 3.60 (df = 3, p = 0.309, I² = 16.6%) shows no statistically significant heterogeneity across phyla. The report reads this as an association not confined to one clade and consistent with a common underlying effect. [src: comprehensive_metal_ecology]

### Soil specialists

Among MicrobeAtlas soil-specialist genera (n = 162, more than 50% of OTUs with a soil or agricultural dominant environment), the association strengthened. The estimates were β = −0.033, SE = 0.012, p = 0.007 and λ = 0.471. The report calls this consistent with the predecessor project's independent MicrobeAtlas result (β = −0.023, n = 603, p = 0.0002). It also states that the signal is stronger in Northern hemisphere genera (β = −0.030) and in soil specialists (β = −0.033). It proposes that soil's greater chemical complexity and metal heterogeneity, relative to the global MGnify MAG corpus, likely explains the stronger effect. [src: comprehensive_metal_ecology] This is a proposed explanation, not a measured one.

## Australian soil and AusMicrobiome replications (P3-P5)

The Australian analyses give a mixed picture. The soil-concentration replication (P3) is near-zero, the five-metal soil replication (P4) is only partial, and the AusMicrobiome genomic-density analysis (P5) is strongly significant but is not an independent replication. [src: comprehensive_metal_ecology]

### P3: Australia-only NGSA replication

P3 found no association between soil metal concentration and niche breadth. It used n = 482, λ = 0.346, β = −0.002, SE = 0.0055, and raw and joint-FDR p = 0.755. The Australia-only sensitivity check (S7) gave the same β = −0.002 and p = 0.755. The report calls this directionally consistent with H1 but null. The report says this null reduces confidence in the universality of the soil-concentration predictor. [src: comprehensive_metal_ecology]

The report offers three probable explanations:
- Australia's relative geological stability produces lower cross-biome variation in metal-gene investment. [src: comprehensive_metal_ecology]
- NGSA soil geochemistry covers a narrower chemical gradient. [src: comprehensive_metal_ecology]
- All P3 genera also appear in P1, which reduces independent information without adding new signal. [src: comprehensive_metal_ecology]

The report reads P5 as showing that the P3 null reflects the soil-concentration predictor rather than the genus panel. P5 uses the same genera with a genomic predictor and recovers a strong signal. The report proposes a northern-hemisphere soil amplicon-survey replication to strengthen this explanation. [src: comprehensive_metal_ecology]

### P4: soil metal concentrations

The report classifies P4 as a partial replication. P4 tests only the five metals available in NGSA geochemistry: Cu, Zn, Pb, Ni and Co. Cu and Zn were significant after Benjamini-Hochberg false discovery rate (BH-FDR) correction, with q = 0.041 each. λ was 0.32–0.35, substantially lower than in P1. [src: comprehensive_metal_ecology]

| Metal | n | β | p (q) | λ | Result |
|---|---|---|---|---|---|
| Cu (soil concentration) | 482 | −0.011 | 0.016 (q=0.041) | 0.319 | significant [src: comprehensive_metal_ecology] |
| Zn | 482 | −0.011 | 0.016 (q=0.041) | 0.318 | significant [src: comprehensive_metal_ecology] |
| Pb | 482 | −0.009 | 0.034 (q=0.057) | 0.326 | not significant, q > 0.05 [src: comprehensive_metal_ecology] |
| Ni | 482 | −0.009 | 0.049 (q=0.061) | 0.354 | not significant, q > 0.05 [src: comprehensive_metal_ecology] |
| Co | 482 | +0.001 | 0.776 | 0.353 | not significant, wrong direction [src: comprehensive_metal_ecology] |

### P5: AusMicrobiome genomic density

P5 confirms the primary direction. It is a phylogenetic generalized least squares (PGLS) model on the 482 AusMicrobiome genera. It uses the same per-Mb KEGG ortholog (KO) density as P1, z-scored within the subset. The results were β = −0.052, SE = 0.0063, t = −8.20, p = 2.2×10⁻¹⁵, partial R² = 0.194, ΔAIC = −61.2 and λ = 0.734. [src: comprehensive_metal_ecology]

The report classifies P5 as consistent within-dataset, not as an independent replication. All 482 genera are a subset of P1, and the density predictor is identical. Both analyses use per-Mb density from the same MGnify metagenome-assembled genome (MAG) dataset, so the predictor is consistent by construction. [src: comprehensive_metal_ecology]

### Why P5's coefficient is larger

The P5 β is 2.5× larger than P1's, with z ≈ 4.1 and p < 0.001. The report says soil enrichment alone cannot explain this difference. A separate z-test gave P5 > P1-full with z = −4.24 and p = 2.2×10⁻⁵. P5 also differs from P3-soil, with z = −2.29 and p = 0.022. [src: comprehensive_metal_ecology]

The exploratory NB21 diagnostics point to phylogenetic composition:
- **Response variable:** B_std is identical in P1 and P5 because both use the same MicrobeAtlas Env_Level_1 computation. This rules out a response-variable artefact. [src: comprehensive_metal_ecology]
- **Intersecting genera:** Restricting P1 to the 482 shared genera gives β = −0.052 (SE = 0.0063, n = 482), identical to P5. The report attributes the larger β entirely to the phylogenetic composition of the continental subset. [src: comprehensive_metal_ecology]
- **Phylum composition:** The subset is Proteobacteria-enriched and Firmicutes-depleted relative to P1. This reduces effective phylogenetic diversity and concentrates the signal. [src: comprehensive_metal_ecology]

The report's likely explanation is that reduced phylogenetic diversity concentrates the signal among closely related specialist/generalist genus pairs and amplifies β. It reads the lower λ in P5 (0.734 vs 0.757 in P1) as slightly less residual phylogenetic structure after controlling for the predictor. [src: comprehensive_metal_ecology]

## Niche-breadth metric validation and pending independent replications

The report's niche-breadth checks support Levins' B_std as the response variable. Bootstrap and sample-depth sensitivity checks leave the primary metal-gene-density association unchanged. Two independent niche metrics agree only weakly with B_std, and the independent replications are mostly nonsignificant or pending. The sensitivity work is labelled exploratory (NB24). [src: comprehensive_metal_ecology] See also [[concepts/robustness-and-replication-of-niche-breadth-associations]].

### Sensitivity of Levins' B_std to measurement choices

**OTU aggregation.** The report bootstrapped each genus's mean B_std 100 times. Each draw took n_otus values from N(mean, SD) and clipped them to [0, 1]. Genera with a single OTU kept a fixed point estimate. The bootstrap mean correlated almost perfectly with the original estimate (Pearson r = 0.99869). The largest per-genus change was 0.064, driven by boundary effects in extreme-valued genera. Re-running the primary bacterial PGLS (phylogenetic generalized least squares) on the bootstrap mean gave β = −0.01987 (SE = 0.00365, p = 6.1×10⁻⁸, λ = 0.756, n = 1,574). That differs from P1 by |Δβ| = 0.00083 (4.0%). The report concludes the signal is not sensitive to OTU-level aggregation uncertainty. [src: comprehensive_metal_ecology]

**Sample depth.** The report flagged that genera detected in few MicrobeAtlas samples may have less reliable niche-breadth estimates. [src: comprehensive_metal_ecology] It restricted the primary bacterial PGLS to genera above three sample thresholds:

| Minimum samples | n genera | β | SE | p |
|---|---|---|---|---|
| ≥10 | 1,572 | −0.021 | 0.00368 | 1.38×10⁻⁸ [src: comprehensive_metal_ecology] |
| ≥20 | 1,570 | −0.021 | 0.00368 | 1.69×10⁻⁸ [src: comprehensive_metal_ecology] |
| ≥50 | 1,559 | −0.021 | 0.00370 | 2.22×10⁻⁸ [src: comprehensive_metal_ecology] |

The signal is unchanged across all thresholds. The report concludes that genera with sparse MicrobeAtlas detection do not drive the primary result. [src: comprehensive_metal_ecology]

### Independent niche-breadth metrics

**MGnify MAG biome diversity.** The report built a genome-based metric, the Shannon entropy of biome_name across MGnify MAGs (metagenome assembled genomes) per genus. It covered 1,006 genera that also had B_std. Specialists by B_std tended to have lower MAG biome entropy (Spearman ρ = +0.063, p = 0.046, n = 1,006). The distinct-biome-count metric gave a concordant but nonsignificant trend (ρ = +0.044, p = 0.165). The report attributes the weak correlation to the expected imprecision of mapping a 16S survey onto MAGs. [src: comprehensive_metal_ecology]

**Earth Microbiome Project (EMP) niche breadth.** EMP-derived and MicrobeAtlas B_std niche breadth were significantly correlated across 539 overlapping genera (Spearman ρ = 0.211, p = 7.7×10⁻⁷). The report reads this as confirming that B_std captures genuine ecological breadth rather than database bias. [src: comprehensive_metal_ecology] This is an interpretation, and the correlation is modest.

### Independent replications

The EMP PGLS used EMPO level-2 habitat categories for 539 genera. It gave β = −0.019 (SE = 0.012, p = 0.099, λ = 0.055), which is not significant at α = 0.05. The report notes the effect size is virtually identical to P1 (−0.019 vs −0.021). It labels the replication nonsignificant but directionally consistent. The near-zero λ suggests limited phylogenetic signal in EMPO-2 niche breadth at this coarse habitat resolution. [src: comprehensive_metal_ecology]

The ENIGMA FRC within-site Spearman analysis (29 MAGs, 3 wells) gave burden ρ = −0.41 (p = 0.029). The report classes it as uninformative because of a data coverage failure. The data cover only 3 wells, which is too few to inform. The notebook is described as having limited data coverage. [src: comprehensive_metal_ecology]

### Pending work and limits

- The BacDive NB09 culture-based geographic niche-breadth replication is pending execution. [src: comprehensive_metal_ecology] Its schema is confirmed but the main analysis is pending. [src: comprehensive_metal_ecology] Schema discovery is complete, but the country-count aggregation and PGLS have not run. [src: comprehensive_metal_ecology]
- B_std from 16S OTUs may carry noise from coarse OTU–genus matching and MicrobeAtlas annotations. [src: comprehensive_metal_ecology]

The report proposes these next steps:
- BacDive culture-based cosmopolitanism would give a fully independent, non-16S-derived replication. [src: comprehensive_metal_ecology]
- Access ENIGMA geochemistry beyond ddt_brick0000007 to get groundwater chemistry for the remaining 18 wells with MAG data. [src: comprehensive_metal_ecology]
- Replace the 16S OTU–genus bridge with niche breadth computed directly from MGnify metagenomic genus-level classifications. [src: comprehensive_metal_ecology]
- Use ENIGMA longitudinal MAG data to test whether genera with higher metal-gene density show lower occupancy turnover across time points. [src: comprehensive_metal_ecology]

## Genome-streamlining baseline, housekeeping controls and permutation nulls

The report tested whether the metal-gene signal stands apart from housekeeping gene sets and from permutation nulls. It found that the pre-specified negative controls were not nulls, and that a coreness-matched permutation does not single out the metal-gene set. A predictor permutation does separate the metal-gene signal from zero. The evidence comes from named gene-set regressions and permutation tests in one report. [src: comprehensive_metal_ecology]

### Housekeeping controls show a streamlining baseline

The three pre-specified negative controls (ribosomal proteins, amino acid biosynthesis, DNA repair) all showed highly significant negative associations with niche breadth. The report had expected near-zero associations. The report reads this as a pervasive genome-streamlining baseline: specialist genera have smaller genomes, so any conserved, near-universal gene set is denser per Mb. It therefore calls these sets streamlining indicators, not true negative controls. A valid control would need a per-Mb density that does not scale with specialisation. [src: comprehensive_metal_ecology] See also [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]].

The NB17 housekeeping-control results below each use 1,073 genera. [src: comprehensive_metal_ecology]

| Category | KOs | λ | β | SE | p | Claim |
|---|---|---|---|---|---|---|
| Ribosomal proteins | 52 | 0.791 | −0.029 | 0.00474 | 7.6×10⁻¹⁰ | [src: comprehensive_metal_ecology] |
| Amino acid biosynthesis | 38 | 0.794 | −0.034 | 0.00427 | 9.5×10⁻¹⁵ | [src: comprehensive_metal_ecology] |
| DNA repair | 24 | 0.789 | −0.033 | 0.00476 | 4.0×10⁻¹² | [src: comprehensive_metal_ecology] |

All three controls show the streamlining signature at the same or greater magnitude as the metal-gene set. The report summarises their β range as −0.029 to −0.034. [src: comprehensive_metal_ecology]

### Predictor permutation supports a signal beyond chance

In 1,000 predictor permutations, the null β had mean ≈ 0 and SD = 0.0029. The observed β = −0.0207 lay 7.14 SD below the null mean, with empirical p = 0/1000 (< 0.001). The report interprets this as confirming that the primary signal is not a phylogenetic artefact. [src: comprehensive_metal_ecology]

### Coreness-matched permutation: no metal-specific magnitude

This is a null result that limits the primary finding. The NB20 test used 1,000 KO sets matched on KO count and pan-genome prevalence (coreness) decile distribution. Its null β had median −0.018 (range −0.039 to +0.012). The observed β = −0.021 gave emp_p = 0.298, so 29.8% of null KO sets produced β ≤ −0.021. [src: comprehensive_metal_ecology]

The overall metal-gene association is therefore not distinguishable in magnitude from randomly selected conserved gene sets with equal coreness structure. The report states that the test does not support uniqueness of the metal gene set among conserved gene categories. It calls β = −0.021 not unusual for a conserved gene set of this size and prevalence structure. It reads the overall association as part of the pervasive streamlining landscape, not a metal-specific phenomenon. [src: comprehensive_metal_ecology]

The report says this contextualises the primary result and does not invalidate it. It locates the mechanistically distinctive finding in the internal functional split (its Finding 4). The permutation results are saved in `data/coreness_permutation_results.csv` (emp_p = 0.298). [src: comprehensive_metal_ecology]

### Genome-size attenuation comparison is weak evidence

In NB20 Block 4, the observed 46.7% genome-size attenuation fell within the permuted 95% CI [43.9%, 318.2%], with permuted median 94.9%. The observed attenuation is not inconsistent with the permuted null. The CI is wide, and the report calls the test only weak evidence. [src: comprehensive_metal_ecology]

## Functional landscape across 19 KEGG categories

The functional-landscape analysis (NB18, exploratory) found that negative niche-breadth associations of per-Mb gene density are widespread across KEGG categories. The metal-gene signal sits in the lower-middle of that landscape. The evidence is correlational and exploratory. [src: comprehensive_metal_ecology]

### Landscape of 19 KEGG categories

NB18 tested 19 KEGG functional categories at the same per-Mb density resolution as the metal analysis, with BH-FDR (Benjamini-Hochberg false discovery rate) correction. Of these, 14/19 categories had significantly negative niche-breadth associations (q < 0.05), with β from −0.035 to −0.010. The report reads this as a pervasive genome-streamlining effect. It explains that ecological specialists reduce their genomes across the board, so any conserved gene set becomes denser per Mb. [src: comprehensive_metal_ecology] See [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]] for the wider topic.

Each row of the table gives the category, its KO count, its genus count, β and q_BH, with the claim behind it. [src: comprehensive_metal_ecology]

| Category | KOs | Genera | β | q_BH |
|---|---|---|---|---|
| Replication and repair | 60 | 1,073 | −0.035 | 1.0×10⁻¹¹ [src: comprehensive_metal_ecology] |
| Nucleotide metabolism | 123 | 1,073 | −0.032 | 2.3×10⁻¹⁰ [src: comprehensive_metal_ecology] |
| Amino acid metabolism | 242 | 1,073 | −0.031 | 3.7×10⁻¹² [src: comprehensive_metal_ecology] |
| Translation (ribosome) | 206 | 1,073 | −0.030 | 1.2×10⁻⁹ [src: comprehensive_metal_ecology] |
| Protein folding/degradation | 49 | 1,073 | −0.030 | 1.4×10⁻¹⁰ [src: comprehensive_metal_ecology] |
| Cofactors and vitamins | 382 | 1,073 | −0.029 | 1.4×10⁻¹⁰ [src: comprehensive_metal_ecology] |
| Secondary metabolism | 2,326 | 1,073 | −0.028 | 3.1×10⁻¹⁰ [src: comprehensive_metal_ecology] |
| Transcription (RNA polymerase) | 66 | 1,071 | −0.028 | 6.3×10⁻⁸ [src: comprehensive_metal_ecology] |
| Carbohydrate metabolism | 387 | 1,073 | −0.026 | 3.1×10⁻⁹ [src: comprehensive_metal_ecology] |
| Lipid metabolism | 84 | 1,069 | −0.021 | 5.8×10⁻⁶ [src: comprehensive_metal_ecology] |
| Metal Tier 1+2 (P1 reference) | 140 | 1,574 | −0.021 | not supplied [src: comprehensive_metal_ecology] |
| Quorum sensing | 283 | 1,073 | −0.017 | 1.1×10⁻³ [src: comprehensive_metal_ecology] |
| Xenobiotics biodegradation | 1,449 | 1,073 | −0.017 | 1.1×10⁻³ [src: comprehensive_metal_ecology] |
| Energy metabolism | 224 | 1,073 | −0.015 | 3.5×10⁻³ [src: comprehensive_metal_ecology] |
| Terpenoids and polyketides | 66 | 665 | −0.010 | 4.9×10⁻² [src: comprehensive_metal_ecology] |
| ABC transporters (non-metal) | 475 | 1,073 | −0.006 | 0.457 [src: comprehensive_metal_ecology] |
| AMR (beta-lactam) | 112 | 1,073 | −0.004 | 0.505 [src: comprehensive_metal_ecology] |
| Glycan biosynthesis (peptidoglycan) | 73 | 1,050 | +0.001 | 0.767 [src: comprehensive_metal_ecology] |
| Cell motility | 153 | 1,063 | +0.004 | 0.505 [src: comprehensive_metal_ecology] |
| Two-component systems | 521 | 1,073 | +0.006 | 0.457 [src: comprehensive_metal_ecology] |

The five categories from ABC transporters to two-component systems were non-significant. [src: comprehensive_metal_ecology]

### Where the metal-gene signal sits

The report treats housekeeping and information-processing categories as a streamlining baseline of β ≈ −0.029 to −0.035. It ranks the metal-gene P1 association (β = −0.021) 11th of 19, roughly tied with lipid metabolism. It calls that 30–60% weaker than the housekeeping baseline, not anomalously strong. The report therefore argues that the appropriate null for the metal-gene signal is the housekeeping β, not zero. [src: comprehensive_metal_ecology]

The report interprets the gap as selective retention. Specialists do not compact all genes equally. They keep higher per-Mb metal-gene density than uniform compaction would predict. It further reads the gap as a genuine content signal, with specialists enriched in metal-processing genes beyond genome-size-driven compaction. This is an interpretation, not a direct test. The report states that the evidence supports metal-content enrichment above compaction, but causality remains unresolved. [src: comprehensive_metal_ecology]

The report separates the housekeeping comparison from the coreness permutation. The permutation asks whether the overall β is extreme within the null. Its negative result (emp_p = 0.298) does not negate the housekeeping gap. [src: comprehensive_metal_ecology] For related material see [[concepts/constitutive-versus-inducible-gene-classes-in-niche-breadth-associations]] and [[concepts/metal-gene-density-and-ecological-niche-breadth]].

### Carbohydrate metabolism: density versus GapMind breadth

Carbohydrate KO density and GapMind carbon breadth point in opposite directions. Carbohydrate KO density was negatively associated with niche breadth (β = −0.026, p = 1.3 × 10⁻⁹). In microbeatlas_metal_ecology NB07, GapMind carbon breadth was positively associated (β = +0.142, SE = 0.033, p = 1.9 × 10⁻⁵). [src: comprehensive_metal_ecology] See [[entities/gapmind]].

The report calls these geometrically consistent. Per-Mb density is a ratio with genome length in the denominator. Streamlining shrinks the denominator and raises density even as the absolute carbohydrate gene complement falls. GapMind completeness instead counts whether full pathways are present. That is a qualitative repertoire metric that grows with generalism. Specialists therefore show high carbohydrate KO density per Mb and low GapMind breadth, and generalists show the converse. [src: comprehensive_metal_ecology]

This reconciliation is exploratory. It compares independently computed cross-study metrics and needs an integrated genome-size-partitioned analysis. [src: comprehensive_metal_ecology]

## True-negative control categories

The report finds five non-metal functional categories that show no association with niche breadth. It uses them as true-negative controls for the metal-gene signal. The evidence is two analyses of the same values: the NB18 functional landscape and a standalone PGLS rerun. Both give the same non-significant results. [src: comprehensive_metal_ecology]

### The five categories

The report says NB18 and three pre-specified named negative controls (NB17) together show which gene categories are immune to the streamlining signal. All five categories have |β| < 0.006 and q > 0.45. The report describes them as variable, inducible or horizontally acquired gene sets. It says they are not constitutively coupled to genome size. [src: comprehensive_metal_ecology]

| Category | KOs | β | q_BH | Report's characterisation |
|---|---|---|---|---|
| ABC transporters (non-metal) | 475 | −0.006 | 0.457 | Inducible; substrate-specific [src: comprehensive_metal_ecology] |
| AMR (beta-lactam) | 112 | −0.004 | 0.505 | HGT-mobile; condition-acquired [src: comprehensive_metal_ecology] |
| Glycan biosynthesis (peptidoglycan) | 73 | +0.001 | 0.767 | Near-universal; niche-independent [src: comprehensive_metal_ecology] |
| Cell motility | 153 | +0.004 | 0.505 | Environment-dependent expression [src: comprehensive_metal_ecology] |
| Two-component systems | 521 | +0.006 | 0.457 | Inducible regulatory network [src: comprehensive_metal_ecology] |

### Standalone PGLS confirmation

The report reran each category as a standalone PGLS against niche breadth. All five are not significant (p > 0.36; |β| < 0.006). The report says these results match the NB18 values exactly. [src: comprehensive_metal_ecology]

| Category | KOs | Genera | β | SE | Raw p | NB18 q (FDR-19) |
|---|---|---|---|---|---|---|
| abc_transporters | 475 | 1,073 | −0.00546 | 0.00628 | 0.385 | 0.457 [src: comprehensive_metal_ecology] |
| amr | 112 | 1,073 | −0.00387 | 0.00546 | 0.478 | 0.505 [src: comprehensive_metal_ecology] |
| glycan_biosyn | 73 | 1,050 | +0.00119 | 0.00402 | 0.767 | 0.767 [src: comprehensive_metal_ecology] |
| cell_motility | 153 | 1,063 | +0.00397 | 0.00545 | 0.466 | 0.505 [src: comprehensive_metal_ecology] |
| two_component | 521 | 1,073 | +0.00592 | 0.00651 | 0.364 | 0.457 [src: comprehensive_metal_ecology] |

The report concludes that these five categories confirm the specificity of the metal-gene signal. It uses them as true-negative controls in sections 3.7 and 4.3 of its manuscript. [src: comprehensive_metal_ecology]

### Resistance and detoxification genes

Metal resistance/detoxification genes (β ≈ 0) are an additional near-null category within the metal-gene set (its Finding 4). They are not one of the five controls above. They share the controls' character: the report describes them as variable, inducible, HGT-mobile gene sets with no constitutive coupling to genome size. [src: comprehensive_metal_ecology]

The report says these genes do not sit between the streamlining baseline and the true null. Its later limitations qualify its earlier wording that the null is precise. The confidence intervals do not exclude small effects. The null indicates no substantial phylogenetically conserved association, not a precise absence of effects. [src: comprehensive_metal_ecology]

## Resistance versus cofactor biosynthesis within the metal-gene set

Within the metal-gene set, the report finds a split. Resistance/detoxification genes show no association with niche breadth. Cofactor-biosynthesis genes show the strongest association, and it matches the housekeeping baseline. The evidence comes from one regression framework on bacterial MGnify MAGs (metagenome assembled genomes), a leave-one-KO-out jackknife and an overlap audit. The cofactor result rests on few KOs (KEGG orthologs), so it needs caution. [src: comprehensive_metal_ecology]

### Category results

In the bacterial global MGnify MAG niche-breadth analysis, four metal categories have negative, significant associations, and Resistance/Detoxification is the null. [src: comprehensive_metal_ecology] FDR is false discovery rate and SE is standard error.

- Resistance/Detoxification (106 KOs): β = +0.003, SE = 0.006, FDR p = 0.656. [src: comprehensive_metal_ecology]
- Transport/Homeostasis (213 KOs): β = −0.022, SE = 0.005, FDR p = 2.8×10⁻⁵. [src: comprehensive_metal_ecology]
- Sensing/Regulation (48 KOs): β = −0.018, SE = 0.005, FDR p = 9.1×10⁻⁴. [src: comprehensive_metal_ecology]
- Cofactor Biosynthesis (7 KOs): β = −0.033, SE = 0.005, FDR p = 5.2×10⁻⁹. [src: comprehensive_metal_ecology]
- Metal-dependent Metabolism (54 KOs): β = −0.021, SE = 0.005, FDR p = 1.2×10⁻⁴. [src: comprehensive_metal_ecology]

The report calls the internal split, not the overall β magnitude, the distinctive feature of the metal-gene set. It states that this contrast is not a general feature of functionally heterogeneous gene categories. Its split-magnitude test found that no random partition of the metal gene set into groups of matching size exceeded the observed split (0 of 1,000 permutations). [src: comprehensive_metal_ecology]

### Resistance genes: a null

Resistance genes (106 KOs) show β ≈ 0 and p = 0.66. The report explains this by their ubiquity and susceptibility to horizontal gene transfer (HGT). HGT decouples resistance-gene content from ecological specialisation and from vertical inheritance. It also classes them as true negatives. [src: comprehensive_metal_ecology]

The report limits this null itself. Its confidence intervals do not exclude small effects. It therefore reads the null as absence of a substantial phylogenetically conserved association. [src: comprehensive_metal_ecology] See [[concepts/horizontal-transfer-signatures-of-metal-resistance-genes]] for related transfer evidence.

### Cofactor biosynthesis: the strongest signal

The cofactor effect (β = −0.033) is the largest of the metal categories. It equals the housekeeping baseline. The 7 KOs encode Fe–S cluster assembly, molybdopterin synthesis and cobalamin pathway genes. Organisms that depend on metal-cofactor chemistry need these genes constitutively. The core functions named are nitrogen fixation, anaerobic respiration and methanogenesis. The report reads the match to the baseline as constitutive, irreversible genomic investment. It also links the signal to Fe–S cluster assembly being among the most conserved, vertically inherited gene sets in prokaryotes. It treats metal-cofactor dependence, not stress-response capacity, as the driver most consistent with its patterns. [src: comprehensive_metal_ecology] This is the report's interpretation, not a tested mechanism. See [[concepts/constitutive-versus-inducible-gene-classes-in-niche-breadth-associations]].

### Jackknife robustness

Three of the seven cofactor KOs were absent from the MGnify MAG dataset and contributed zero density. The exploratory jackknife therefore used only four KOs (K01772, K02225, K03635, K22225). Every three-KO remainder stayed significant. β ranged from −0.016 to −0.029, all p < 0.001, with no sign changes. No single KO drives the association. [src: comprehensive_metal_ecology]

- K01772 excluded: β = −0.016, SE = 0.00441, p = 0.000222. [src: comprehensive_metal_ecology]
- K02225 excluded: β = −0.027, SE = 0.00444, p = 1.4×10⁻⁹. [src: comprehensive_metal_ecology]
- K03635 excluded: β = −0.029, SE = 0.00443, p = 1.3×10⁻¹⁰. [src: comprehensive_metal_ecology]
- K22225 excluded: β = −0.028, SE = 0.00478, p = 8.2×10⁻⁹. [src: comprehensive_metal_ecology]

The report concludes the signal is spread across the Fe–S cluster, molybdopterin and cobalamin pathway rather than sitting in one gene. [src: comprehensive_metal_ecology]

### Cofactor/vitamin overlap audit

The audit checks whether KEGG cofactor KOs used as a non-metal comparison overlap the metal-gene lists. It cross-referenced all 382 KOs in the KEGG "cofactors and vitamins" category against the 730-KO curated metal list (all 5 evidence tiers), BacMet2 and Pfam metal-binding clan coverage. It found 83 shared KOs. Twelve are in the primary 140 and were already excluded from the 370-KO non-metal cofactor comparison set. The other 71 are from Tiers 3–5 or BacMet2. They cover heme (hemA/B/C/D/E/G/H/J/L/N, hemQ), cobalamin/cobamide (cobA–Q, cbiA–T), molybdopterin (moaA/C) and biotin (bioA/B/D/F/I/U/W) biosynthesis. [src: comprehensive_metal_ecology]

The report classes these 71 as mechanistically non-metal cofactors. They produce cofactors for other enzymes and do not process environmental metals directly. It says their presence in the comparison set does not alter interpretation. β is −0.029 for both the full 382-KO set and the 370-KO set. The report concludes the comparison is valid and the overlap is expected from KEGG category design. [src: comprehensive_metal_ecology]

### Caveats

The cofactor result rests on only 7 KOs, and four were testable in the jackknife. It is statistically robust (ΔAIC = −35.4), but the narrow biological definition warrants caution. The overall metal association is part of the streamlining landscape. [src: comprehensive_metal_ecology] See [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]].

The report proposes a causal-pathway test. It would regress niche breadth on cofactor density, controlling for overall primary-set density. A partial R² test would show whether cofactor genes drive the association or are collinear with broader metal-gene investment. [src: comprehensive_metal_ecology]

## Metal-gene set structure: subcategories, individual metals and gene-list validation

In the bacterial global MGnify MAG (metagenome-assembled genome) niche-breadth analysis, the metal-gene signal is structured. Metal cofactor genes carry a negative association, with a jackknife-stable cofactor signal. Most resistance and regulatory subcategories are positive and nonsignificant, and AMR efflux pumps are the one significant positive exception. The effect is negative for all nine metals tested. The report calls the resistance-null, constitutive-significant split distinctive to metal genes. The evidence is exploratory subcategory analysis and a permutation test, plus a structural domain audit of the gene list. The permutation result is that the observed split exceeded all 1,000 random splits. [src: comprehensive_metal_ecology]

### Resistance and regulatory subcategories versus metal cofactor genes

Every AMR (beta-lactam) and two-component-system (TCS) subcategory is positive, which the report describes as inducible/horizontal-gene-transfer (HGT) character. Only AMR efflux pumps are significant (β = +0.018, q = 0.016). Enzymatic inactivation (β = +0.006, q = 0.21) and target modification (β = +0.009, q = 0.19) are positive but nonsignificant. Among TCS, sensor kinases (β = +0.008, q = 0.25), response regulators (β = +0.009, q = 0.25) and phosphotransfer (β = +0.003, q = 0.68) are also positive and nonsignificant. [src: comprehensive_metal_ecology]

Among ABC transporters, the only significantly negative subcategory is Lipid/LPS export (16 KOs, β = −0.030, q = 3.3×10⁻⁵). The report calls this comparable to the metal cofactor biosynthesis signal and likely to reflect constitutive outer-membrane lipid maintenance, which is its interpretation. All other ABC substrates are near-zero or positive (q > 0.25). [src: comprehensive_metal_ecology]

The report reads this resistance-null, constitutive-significant split as specific to metal genes. It proposes that the split needs constitutive metabolic coupling to the predictor category, which inducible resistance and regulatory gene sets lack. [src: comprehensive_metal_ecology] This is an interpretation. See [[concepts/constitutive-versus-inducible-gene-classes-in-niche-breadth-associations]].

### Split-magnitude permutation test

The exploratory permutation test drew 1,000 random partitions of the 140-KO metal-gene set into groups of 106 and 7, matching the resistance and cofactor group sizes. The observed Δβ = 0.035259 exceeded all 1,000 null splits (p < 0.001; null median Δβ = −0.006, SD = 0.007; about 6 SD above null). The report concludes the contrast is not an artefact of unequal group sizes or sampling variance. A jackknife in the same report found the cofactor signal robust to removing any single KO (all 4 KOs stable, β range −0.016 to −0.029, all p < 0.001). [src: comprehensive_metal_ecology]

The comparison families have smaller internal splits than the metal set (Δβ = 0.035). ABC transporters (Lipid/LPS versus all others) give Δβ = 0.032, AMR gives 0.012 and TCS gives 0.006. The summary also states comparison-family Δβ < 0.033. The report therefore says the metal set has the largest internal split. It also says the metal contrast (Δβ ≈ 0.036 across five functional subcategories) is not reproduced at the same resolution in AMR, TCS or ABC families. The AMR and TCS subcategories share one positive direction. On this basis it names metal-cofactor dependence, not stress-response capacity, as the driver most consistent with the patterns. Note that the ABC Lipid/LPS split (0.032) is close to the metal value. [src: comprehensive_metal_ecology]

### Individual metals

Every metal-specific KO set has a significant negative association with niche breadth. The panel covers all metals with ≥34 KOs: Cu, Zn, Fe, Ni, Co, Mn, Tl, Al and S. [src: comprehensive_metal_ecology]

| Metal | KOs | β | BH-FDR p |
|---|---|---|---|
| Tl | 45 | −0.027 | 1.1×10⁻⁸ [src: comprehensive_metal_ecology] |
| Fe | 98 | −0.025 | 1.2×10⁻⁷ [src: comprehensive_metal_ecology] |
| Ni | 84 | −0.025 | 1.9×10⁻⁷ [src: comprehensive_metal_ecology] |
| Zn | 67 | −0.023 | 1.1×10⁻⁶ [src: comprehensive_metal_ecology] |
| Al | 34 | −0.023 | 8.8×10⁻⁶ [src: comprehensive_metal_ecology] |
| Co | 101 | −0.022 | 3.9×10⁻⁶ [src: comprehensive_metal_ecology] |
| S | 74 | −0.021 | 4.9×10⁻⁵ [src: comprehensive_metal_ecology] |
| Cu | 71 | −0.019 | 7.7×10⁻⁵ [src: comprehensive_metal_ecology] |
| Mn | 34 | −0.017 | 3.8×10⁻⁴ [src: comprehensive_metal_ecology] |

The report argues that this uniformity across chemically diverse metals argues against any single element driving the signal. It describes the effect as consistent with metal-gene investment as a general genomic specialisation strategy. Two inclusion notes apply. Sulfur-associated KOs predominantly encode Fe–S cluster biogenesis proteins (iscS, iscU, sufB, nifU), which are metal-cofactor systems. Aluminum is included because of documented bacterial toxicity and dedicated resistance systems. [src: comprehensive_metal_ecology] See [[concepts/single-metal-dominance-versus-distributed-metal-type-diversity-effects]] and [[entities/iron-sulfur-cluster-biogenesis]].

### Structural validation of the gene list

A KEGG REST → UniProt → InterPro audit of all 140 primary KOs found metal-binding clan membership or metal-binding singleton Pfams in 10 of 140 KOs (7.1%). The clans were HMA CL0704, 4Fe-4S CL0344, Fer2/2Fe-2S CL0486, C2H2-zf CL0361 and MBB CL0193. The other 130 KOs had Pfam annotations but no metal-coordination clan. Of these, 113 carry ABC transporter scaffolds (PF00005/PF00950/PF01032), MerR/CusR/ZntR sensor Pfams and outer-membrane efflux proteins. The report describes these as mechanistically correct metal-processing proteins whose domains are substrate-binding or transport scaffolds, not metal-coordination sites. [src: comprehensive_metal_ecology]

Two examples illustrate the gap. ZnuA (K02035) is a Zn²⁺ ABC importer substrate-binding component annotated with PF13377/PF12838 Zn-binding clusters but not in a curated metal-binding InterPro clan. MntH (K03322) is a Mn²⁺/Fe²⁺ NRAMP transporter with a PF07690 MFS scaffold and no metal-coordination residue motif in its Pfam family record. The report treats the missing clan evidence for these well-characterised importers as an annotation gap for substrate-binding metal transporters, not a gene-list problem. It concludes that this expected pattern validates the gene-list architecture. Only 7.1% of KOs carry direct metal-binding domain evidence, so the validation rests on this reading of the other KOs. [src: comprehensive_metal_ecology] See [[concepts/validity-of-curated-metal-gene-annotation]].

## Confounder checks: genome size, GC, annotation depth and MAG quality

The report tested whether the negative link between metal-gene density and niche breadth survives genome size, GC content, isolation source, biome, annotation depth and MAG (metagenome assembled genome) quality. In every test the association survived. Genome size is the only covariate that attenuated it substantially, by 46.7%, just under the pre-specified 50% threshold. The evidence comes from regression sensitivity analyses within one report. The MAG-quality analysis is labelled exploratory. [src: comprehensive_metal_ecology]

### Pre-specified covariates

Finding 7 of the report tests five pre-specified covariates. Four were classified robust, and mean latitude was classified as amplifying the signal. [src: comprehensive_metal_ecology] The table gives the metal-gene coefficient magnitude change for the four robust covariates.

| Covariate | Coefficient change | Attenuation | p |
|---|---|---|---|
| Genome size | 0.021 → 0.011 | 46.7% | 0.006 [src: comprehensive_metal_ecology] |
| GC content | 0.021 → 0.016 | 23.7% | 7.5×10⁻⁵ [src: comprehensive_metal_ecology] |
| Isolation source | 0.021 → 0.018 | 14.5% | 3×10⁻⁶ [src: comprehensive_metal_ecology] |
| Dominant biome | 0.021 → 0.020 | 5.8% | <10⁻⁴ [src: comprehensive_metal_ecology] |

### Genome size: partial confounding

Genome size controls the metal-gene β by 46.7%, just below the pre-specified 50% threshold, and the association survives at p = 0.006. The report reads this as evidence that the association is not simply a proxy for the small-genome specialist pattern. It also reads it as consistent with streamlining. On that reading, small-genome specialists invest a disproportionately high fraction of their genomes in metal processing, beyond what genome size alone predicts. This is the report's interpretation, not a direct test. The report adds that 46.7% is within the expected range for streamlining indicators, so it is not an outlier needing special explanation. See [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]]. In the conditional PGLS (phylogenetic generalized least squares), the baseline is β (ko_per_mb_z) = −0.0207, p = 2.1×10⁻⁸. Adding genome size gives β = −0.0110, p = 0.006, a true attenuation of −46.7%. The report calls genome size the only true confounder, with the 46.7% attenuation lying within the coreness-permutation CI (confidence interval). It lists this as a limitation: correction attenuates the association but does not eliminate it. The data file category_conditional_models.csv records the same 46.7% attenuation. [src: comprehensive_metal_ecology]

### Annotation depth: a suppressor, not a confounder

Annotation depth amplifies the association. Adding n_ko_ann_z gives β = −0.0304, p = 7.9×10⁻¹¹, a +46.7% change from baseline, which the report labels a suppressor effect. The report explains that genera with richer annotations have fewer apparent metal-gene specialists, so controlling for annotation bias strengthens the signal. It classes annotation depth as a suppressor variable rather than a confounder. One caveat applies. The covariates n_ko_ann_z and ko_breadth_z are perfectly collinear, because both derive from n_ko_primary, so either gives the same conditional result. [src: comprehensive_metal_ecology] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

### Core fraction

The core fraction at the 95% prevalence threshold is 0 for all five metal functional categories across 293,059 genomes, because no metal KO (KEGG ortholog) meets the near-universal threshold. The report concludes that coreness cannot explain functional specificity. [src: comprehensive_metal_ecology]

### MAG quality (NB22, exploratory)

MAG quality does not explain the signal. The analysis used mean completeness and mean contamination per genus from kescience_mgnify.genome, for n = 1,107 genera with quality metadata. The report states the concern: per-Mb density may be affected by MAG incompleteness that is not randomly distributed across taxa. [src: comprehensive_metal_ecology] The tests below address that concern.

- **Completeness:** adding it left β(density) = −0.023 (p = 2.9×10⁻⁸), the same as baseline β = −0.023. [src: comprehensive_metal_ecology] The completeness coefficient was β = −0.003 (p = 0.43, NS, not significant). [src: comprehensive_metal_ecology]
- **Contamination:** adding it gave β(density) = −0.023 (p = 5.4×10⁻⁸), with <1.2% change in β. [src: comprehensive_metal_ecology] The contamination coefficient was β = +0.007 (p = 0.042). The report reads this as a slight positive association of higher-contamination genera with broader niches. It does not attenuate the metal-density signal. [src: comprehensive_metal_ecology]
- **High-quality MAGs only:** restricting to completeness ≥ 90% and contamination ≤ 5% (n = 511 genera) gave β = −0.018 (SE = 0.0063, p = 0.005). The report says this confirms the signal is not driven by low-quality MAGs. [src: comprehensive_metal_ecology] It treats the concern as addressed. [src: comprehensive_metal_ecology]

See also [[concepts/genome-type-and-sampling-bias-in-metagenome-assembled-genome-surveys]].

## Phylogenetic randomness and environmental enrichment of HGT-candidate metal KOs

The report asks which metal-gene KEGG orthologs (KOs) look horizontally transferred. It combines two phylogenetic-signal measures and finds 13 "double-signal" KOs, all resistance, transport or sensing genes. The evidence is exploratory: the report calls Fritz & Purvis D an indirect proxy for gene-tree/species-tree discordance. Environmental enrichment data cover only 8 of the 13 KOs. [src: comprehensive_metal_ecology]

### Two-scale framework

The report applies Fritz & Purvis D at the genome level, on a GTDB 18,961-tip tree, to 309 KOs with ≥20 genomes. D = 1 means random or HGT-like (horizontal gene transfer), and D = 0 means Brownian motion or vertical inheritance. It also applies Pagel's λ at the genus level, using genus-level PGLS (phylogenetic generalized least squares) on 275 KOs. λ = 1 means strong phylogenetic signal, and λ = 0 means none. [src: comprehensive_metal_ecology]

Across the 275 KOs in both datasets, D and λ are weakly negatively correlated, but not significantly (Spearman ρ = −0.041, p = 0.49). The report reads this as the two metrics capturing partially independent signals. In its discoveries digest it calls them near-orthogonal and says this validates their independence. [src: comprehensive_metal_ecology]

### The 13 double-signal KOs

A KO is double-signal if D > 0.2 (random genome distribution) and λ < 0.3 (no conserved genus-level signal). The report names thirteen such KOs [src: comprehensive_metal_ecology]:

| KO | Gene | Category | D | λ | n genomes |
|---|---|---|---|---|---|
| K07785 | nrsD | Resistance | 0.821 | 0.089 | 59 [src: comprehensive_metal_ecology] |
| K19059 | merE | Resistance | 0.728 | 0.102 | 154 [src: comprehensive_metal_ecology] |
| K19057 | merD | Resistance | 0.701 | 0.165 | 156 [src: comprehensive_metal_ecology] |
| K19594 | gesB | Resistance | 0.597 | 0.156 | 89 [src: comprehensive_metal_ecology] |
| K08356 | aoxB | Resistance | 0.562 | 0.000 | 259 [src: comprehensive_metal_ecology] |
| K19595 | gesA | Resistance | 0.458 | 0.161 | 103 [src: comprehensive_metal_ecology] |
| K25119 | shp | Resistance | 0.385 | 0.000 | 123 [src: comprehensive_metal_ecology] |
| K03897 | iucD | Other | 0.354 | 0.237 | 362 [src: comprehensive_metal_ecology] |
| K19592 | golS | Sensing | 0.265 | 0.135 | 144 [src: comprehensive_metal_ecology] |
| K05908 | doxDA | Other | 0.254 | 0.000 | 241 [src: comprehensive_metal_ecology] |
| K08170 | norB | Other | 0.239 | 0.033 | 315 [src: comprehensive_metal_ecology] |
| K14974 | nicC | Transport | 0.224 | 0.000 | 382 [src: comprehensive_metal_ecology] |
| K15585 | nikB | Transport | 0.202 | 0.000 | 448 [src: comprehensive_metal_ecology] |

The report says all 13 are resistance, transport or sensing genes. No cofactor-biosynthesis KO is in the set. The report reads this as consistent with cofactor genes being constitutively required and vertically inherited. [src: comprehensive_metal_ecology]

As a contrast, the report lists high-λ control KOs: cusA, cusC, cobN, cobT, zntR, oprJ, mexI, cnrR, cbiH60 and fre. All have λ > 0.7 and D < 0.3. They are dominated by metal homeostasis and cofactor-related genes. [src: comprehensive_metal_ecology]

The report ties this to its category-level null result for resistance genes (β ≈ 0, p = 0.66). It reads the highest-D resistance genes as the most likely to have been horizontally acquired. In its view this further decouples their abundance from ecological specialisation history. [src: comprehensive_metal_ecology]

### Environmental metal enrichment in MGnify

Five of the 8 double-signal KOs with MGnify data are significant for metal-environment association at FDR (false discovery rate) q < 0.1. [src: comprehensive_metal_ecology] These KOs and their q values are:

- nicC, q = 5.6×10⁻⁵ [src: comprehensive_metal_ecology]
- nikB, q = 2.8×10⁻⁵ [src: comprehensive_metal_ecology]
- gesA, q = 9.4×10⁻⁵ [src: comprehensive_metal_ecology]
- iucD, q = 1.1×10⁻⁴ [src: comprehensive_metal_ecology]
- norB, q = 7.1×10⁻² [src: comprehensive_metal_ecology]

The median |ρ| (Spearman, double-signal KO presence versus bioavailable metals) is 0.034. Five double-signal KOs (nrsD, merE, merD, shp, doxDA) are absent from the MGnify enrichment dataset and cannot be assessed this way. [src: comprehensive_metal_ecology]

### Limits

D is an indirect proxy for gene-tree/species-tree discordance. The report lists direct HGT gene-tree validation as future work. [src: comprehensive_metal_ecology]

## Plasmid and mobile-element evidence for horizontal transfer of resistance KOs

The report's exploratory horizontal gene transfer (HGT) analysis compared 13 double-signal metal KEGG orthologs (KOs) with 10 high-λ control KOs across four evidence lines. The evidence is modest. The phylogenetic-randomness result is strong, the plasmid-enrichment results sit at marginal significance, and the cross-database comparisons do not fully replicate. The report reads cofactor KOs as consistent with strict chromosomal location, but its resistance-versus-cofactor test was underpowered and not significant. [src: comprehensive_metal_ecology]

### Design and the strongest evidence line

The report characterised 13 double-signal metal KOs (D > 0.2, λ < 0.3) across four independent evidence lines. It compared them with 10 high-λ control KOs (λ > 0.7, D < 0.3). Double-signal KOs had higher Fritz & Purvis D than controls (median 0.385 vs −0.077; Mann-Whitney U (MWU) U = 123, p = 1.81×10⁻⁴). The report treats this as its strongest HGT evidence. D was measured on the same GTDB tree as the primary phylogenetic generalized least squares (PGLS) analysis, and the report says it reflects genome-level phylogenetic randomness equivalent to gene-tree/species-tree discordance. [src: comprehensive_metal_ecology]

### Plasmid enrichment in double-signal resistance KOs

Double-signal resistance KOs have higher plasmid fractions than background resistance KOs in two databases, but both tests are marginal. Both rest on very few KOs. [src: comprehensive_metal_ecology]

- NCBI Entrez (n_total ≥ 50): double-signal n = 3 vs background n = 51, medians 0.0042 vs 0.0004, p = 0.045. [src: comprehensive_metal_ecology]
- BV-BRC (84,446 plasmid accessions): double-signal n = 2 vs background n = 48 after arsC KO deduplication, medians 0.0049 vs 0.0005, p = 0.044. [src: comprehensive_metal_ecology]

A BV-BRC confirmatory test gave U = 84, p = 0.047 (n = 2 vs n = 49), which the report calls consistent with p = 0.044. [src: comprehensive_metal_ecology]

The NCBI plasmid fractions were merD 4.3%, aoxB 0.4% and norB 0.1%. In BV-BRC they were merD 7.2% and norB 0.3%. The report says the result is driven mainly by merD, in the Tn21-family mer operon (see [[entities/mercury-resistance-mer-genes]]). It also calls the test underpowered, because few double-signal resistance KOs have n ≥ 50. gesA and gesB (n = 1 in both databases) and nrsD (n = 16) are untestable. [src: comprehensive_metal_ecology]

Two limits qualify these results. golS meets the double-signal threshold but is effectively chromosomal in both databases (NCBI fraction 0.000017). The report suggests its HGT may have occurred chromosomally. Meanwhile, high-plasmid background KOs pcoB (6.8%), merA (4.5%) and tetA (4.1%) fail the D or λ threshold. The report says this makes the plasmid test conservative. [src: comprehensive_metal_ecology]

### Mobile-element co-annotation

NCBI mobile-element co-annotation was directionally consistent but not significant. Double-signal KOs (n = 13) were compared with controls (n = 10), with MWU p = 0.062 and a median of 0.000 in both groups. [src: comprehensive_metal_ecology]

### Cross-category plasmid gradient

NCBI plasmid fractions were higher for resistance KOs than for other metal-KO categories. All 275 KOs were queried and comparisons were restricted to n_total ≥ 50. Resistance exceeded metal-dependent metabolism (n = 54 vs 14; medians 0.00043 vs 0.00016; p = 0.023). It also exceeded all non-resistance KOs (n = 54 vs 86; medians 0.00043 vs 0.00022; p = 0.020). [src: comprehensive_metal_ecology]

NCBI median plasmid fractions by category:

- Resistance/Detoxification: n = 54, 0.00043. [src: comprehensive_metal_ecology]
- Transport/Homeostasis: n = 48, 0.00021. [src: comprehensive_metal_ecology]
- Sensing/Regulation: n = 21, 0.00020. [src: comprehensive_metal_ecology]
- Metal-dependent Metabolism: n = 14, 0.00016. [src: comprehensive_metal_ecology]
- Cofactor Biosynthesis: n = 2, 0.00012. [src: comprehensive_metal_ecology]

The report says this gradient mirrors the λ ordering. The cofactor group has only hemH and MOCS2B at n ≥ 50. cobC1 (n = 45) and ahbAB (n = 2) were excluded. The resistance-versus-cofactor comparison was underpowered and not significant (p = 0.082). The report reads cofactor plasmid fractions of ≤ 0.023% as consistent with strict chromosomal location. It also reports near-zero cofactor plasmid fractions in both NCBI and BV-BRC, with hemH ≤ 0.07%. [src: comprehensive_metal_ecology]

#### BV-BRC does not replicate the cross-category signal

The BV-BRC cross-category dataset has 154 rows (66 original resistance KOs and 88 non-resistance KOs). Large-n genes were estimated by 4-page sampling. Resistance did not significantly exceed all non-resistance KOs (U = 2347, p = 0.118, n = 51 vs 82; medians 0.00057 vs 0.00052). It also did not exceed metabolism (p = 0.129), sensing (p = 0.103) or transport (p = 0.271). The report says this does not replicate the NCBI p = 0.020 signal. [src: comprehensive_metal_ecology]

BV-BRC median plasmid fractions by category (n ≥ 50):

- Resistance/Detoxification: n = 51, 0.00057. [src: comprehensive_metal_ecology]
- Transport/Homeostasis: n = 46, 0.00052. [src: comprehensive_metal_ecology]
- Sensing/Regulation: n = 21, 0.00055. [src: comprehensive_metal_ecology]
- Metal-dependent Metabolism: n = 12, 0.00033. [src: comprehensive_metal_ecology]
- Cofactor Biosynthesis: n = 2, 0.00035. [src: comprehensive_metal_ecology]

Only hemH (n = 346,821) and cobT met n ≥ 50 in the BV-BRC cofactor group. The report attributes the discordance partly to inflation of the BV-BRC Transport/Homeostasis group by functional resistance genes. These include aph at 7.1% and czcA/czcB from the original 66-KO dataset, which collapse the Transport–Resistance median gap. It also names noise from sampling estimates for large-n genes. [src: comprehensive_metal_ecology]

### Interpretation and proposed follow-up

Ten of the 13 double-signal KOs are resistance, transport or sensing KOs. The other three (iucD, doxDA, norB) are classified as Other, and none is classified as cofactor biosynthesis. This composition is consistent with the category-level null result, in which resistance genes show no niche-breadth association (β ≈ 0, p = 0.66). The report therefore interprets HGT-mobile resistance genes as decoupled from ecological specialisation at both the category level and the individual-KO level. For the top-5 double-signal KOs (nrsD, merE, aoxB, shp, golS), the report proposes direct single-gene phylogenies against the GTDB species tree. It would use IQ-TREE and the approximately unbiased test to confirm HGT at placement-level resolution once assembly data are available. [src: comprehensive_metal_ecology] See also [[concepts/horizontal-transfer-signatures-of-metal-resistance-genes]].

## pH and temperature niche axes and per-KO environmental drivers

Metal-gene density predicts a narrower soil pH niche and a narrower composite environmental gradient across genera, but it does not predict temperature range. A separate per-KO (KEGG ortholog) analysis finds that emrB has the most significant responses of the nine KOs tested (11, against 8 or fewer for the others), with a modest metal-match signal across KO–metal pairs. The report labels both analyses exploratory, so these results are hypothesis-generating. [src: comprehensive_metal_ecology]

### pH and temperature niche axes (exploratory PGLS)

The report tested z-scored primary KO density (ko_per_mb_primary_z, as in P1) as a predictor of niche breadth on specific physicochemical axes, using phylogenetic generalized least squares (PGLS). pH niche width is max(soil pH) − min(soil pH) across [[entities/microbeatlas]] 16S sampling sites for each genus (pH units, range 0–14). Temperature range is max(mean annual temperature °C) − min(mean annual temperature °C) across sites. The composite gradient is the first principal component of standardised pH, temperature and precipitation site coordinates. [src: comprehensive_metal_ecology]

Metal-gene density predicts a narrower pH niche and a narrower composite gradient, but not temperature range. The same results appear in the report's discoveries digest. [src: comprehensive_metal_ecology]

| Response | n genera | β | SE | p | λ |
|---|---|---|---|---|---|
| Soil pH niche width (pH units) [src: comprehensive_metal_ecology] | 1,195 | −0.760 | 0.233 | 0.001 | 0.11 |
| Temperature range (°C) [src: comprehensive_metal_ecology] | 1,195 | +0.079 | 0.886 | 0.929 | — |
| Composite environmental gradient [src: comprehensive_metal_ecology] | 1,172 | −0.064 | 0.017 | <0.001 | — |

The report calls the composite gradient the strongest result, narrower across all axes. [src: comprehensive_metal_ecology]

The report interprets the pattern as follows. These are proposed explanations, not measurements:
- pH specificity is mechanistically interpretable because metal speciation depends strongly on pH, for example Cr(VI)/Cr(III) redox and Cu²⁺/CuOH⁺ hydrolysis. Metal-specialist genera would then be constrained to pH conditions where their gene complement provides effective homeostasis. [src: comprehensive_metal_ecology]
- The temperature null contrasts with the report's primary thermal-stability framework. [src: comprehensive_metal_ecology] The report states that temperature tolerance is primarily determined by membrane composition and chaperone repertoire rather than metal-processing capacity. [src: comprehensive_metal_ecology]
- The pH and mafic-geology signals may reflect a shared soil-chemistry axis that independently structures genus-level niche breadth. Serpentine/ultramafic soils are Mg/Ca-rich, Ca-dominated and often alkaline. [src: comprehensive_metal_ecology]
- Pagel's λ for pH niche (0.11–0.20) is substantially lower than for Levins' B_std (0.757). The report reads this as environmental-axis niches being mostly shaped by ecology rather than phylogeny. [src: comprehensive_metal_ecology]

The report limits the pH result. The pH signal (β = −0.760) may be partially mediated by soil organic matter (SOM) availability. In high-SOM acidic soils such as boreal peatlands, SOM–metal chelation may confound a direct pH → speciation → specialist-selection interpretation. [src: comprehensive_metal_ecology]

For follow-up, the report predicts that metal-gene-rich genera cluster at lower pH, where Cr(VI)/Cu²⁺ speciation is most reactive. It proposes overlaying genus pH optima on metal-speciation pH curves to test this mechanistically. [src: comprehensive_metal_ecology]

### Per-KO environmental drivers (exploratory)

The analysis tested the frequency of 9 TIER1 KOs detectable in the KBase Data Lakehouse pangenome against 22 environmental niche-breadth responses. These responses are environmental metal concentrations from GeoROC, NGSA-ICP and NGSA-MMI, tested by PGLS. [src: comprehensive_metal_ecology]

The 198 models (9 KOs × 22 responses) gave 32 significant at p < 0.05 (16.2%) and 28 at false discovery rate (FDR) q < 0.1. [src: comprehensive_metal_ecology]

The per-KO results, one per KO, are below.
- emrB (K03446): 11 significant responses; strongest association Ni (GeoROC), β = 8.45, t = 5.01, p = 6.0×10⁻⁷. [src: comprehensive_metal_ecology]
- copA (K17686): 8 significant responses. [src: comprehensive_metal_ecology]
- cusA (K07787): 6 significant responses; strongest association Hg (NGSA-MMI), t = 3.14, p = 0.002. [src: comprehensive_metal_ecology]
- nrsD (K07785): 3 significant responses; strongest association Cr (NGSA-MMI), t = 4.36, p = 1.4×10⁻⁵. [src: comprehensive_metal_ecology]
- cusR (K07665): 2 significant responses. [src: comprehensive_metal_ecology]
- ACR3 (K03325): 1 significant response. [src: comprehensive_metal_ecology]
- czcA (K15726): 1 significant response. [src: comprehensive_metal_ecology]
- gesB (K19594): 0 significant responses. [src: comprehensive_metal_ecology]
- gesA (K19595): 0 significant responses. [src: comprehensive_metal_ecology]

Metal-match specificity: KO–metal pairs whose environmental response metal matches the KO's annotated target metal had higher t-statistics than mismatched pairs. The matched mean t was 0.263 and the mismatched mean t was −0.253 (Mann-Whitney U test, p = 0.035). The report describes this as a modest but detectable metal-specific signal beyond the overall non-specific effect. [src: comprehensive_metal_ecology]

The report calls emrB, listed as a Cu/Tl transporter, an unexpected top performer across 11 responses including Ni and Cr. It encodes a multi-drug efflux pump with broad substrate range. The report suggests that its diverse metal associations likely reflect the broad chemical selectivity of RND/MFS efflux systems rather than primary metal resistance, and that its prevalence may track metal-stress environments non-specifically. [src: comprehensive_metal_ecology]

The report cautions that 6 TIER1 KOs are missing from the pangenome database: cusB/K07798, merR/K08365, czcC/K15725, czcB/K15727, czcD/K16264 and cueR/K19591. They include core Cu efflux and Hg sensing components, so their absence limits the interpretation of per-KO environmental specificity. [src: comprehensive_metal_ecology]

## Co-occurrence networks and partners of metal-gene-rich genera

In this report's exploratory analysis, genera with more metal genes had more significant positive co-occurrence partners in all three MicrobeAtlas strata, and the soil partners of the most metal-gene-rich genera were themselves richer in metal genes and skewed toward Firmicutes. The evidence is exploratory. The networks are near-saturated, and the partner-count signal correlates with niche breadth, so it may not be independent of the primary specialisation axis. [src: comprehensive_metal_ecology]

### Partner counts across strata

The report used [[entities/microbeatlas]] co-occurrence networks of 3,149–3,389 genera in three strata: all samples (n = 462,716), environmental (n = 382,483) and soil (n = 162,022). It tested pairs with hypergeometric tests (Veech 2013, false discovery rate, FDR, < 5%) and phi coefficients. It regressed the number of significant positive partners per genus on z-scored metal-gene KEGG ortholog (KO) density (`ko_per_mb_primary`), using phylogenetic generalized least squares (PGLS). [src: comprehensive_metal_ecology]

Metal-gene density positively predicted positive partner count in every stratum. [src: comprehensive_metal_ecology]

| Stratum | Genera | β | SE | t | p | λ | Claim |
|---|---|---|---|---|---|---|---|
| ALL | 3,389 → 1,572 | 138.4 | 13.7 | 10.08 | 3.4×10⁻²³ | 0.599 | [src: comprehensive_metal_ecology] |
| ENV | 3,382 → 1,572 | 134.0 | 13.8 | 9.74 | 8.5×10⁻²² | 0.625 | [src: comprehensive_metal_ecology] |
| SOIL | 3,149 → 1,547 | 210.5 | 15.3 | 13.78 | 8.2×10⁻⁴¹ | 0.570 | [src: comprehensive_metal_ecology] |

The effect was also significant for weighted phi-degree (β = 15.2–16.5, p = 3.5×10⁻³²–9.9×10⁻³²). It was significant for negative partners as well (all β = 27–45, p = 1.6×10⁻⁵–2.2×10⁻⁴). [src: comprehensive_metal_ecology]

Soil showed the strongest positive-partner effect, with β = 210.5 against 138.4 for all samples. The negative-partner coefficient was lowest in soil (27.4, against 39.5 for all and 45.3 for environmental). The report reads this as converging with the primary soil enrichment (Finding 10; β = −0.033, p = 0.007). It suggests that metal-gene-rich genera sit in more cooperative, less competitive soil networks. This is an interpretation, not a direct test. [src: comprehensive_metal_ecology]

### Network saturation limits the signal

All three networks were extremely dense, with 38–42% significant positive pairs and a mean of at least 1,200 partners per genus. This made clustering coefficients, betweenness centrality and MPD/SES analysis degenerate, so the report did not use them. The positive-partner signal therefore reflects relative enrichment within an already highly connected genus-level network, not exclusive associations. Weighted phi-degree and partner count remain informative. [src: comprehensive_metal_ecology]

### Confounding with niche breadth

Niche breadth (B_std) correlated with positive partner count (Spearman ρ = 0.33–0.37, p < 10⁻⁴⁰). The co-occurrence association may therefore not be independent of the primary specialisation axis. The report says partial analyses controlling for B_std are needed before reading the signal as independent of that axis. [src: comprehensive_metal_ecology] For related context, see [[concepts/co-occurrence-network-structure-and-metal-tolerance-guilds]].

### Partners of soil focal genera

The report compared the top-50 soil focal genera by `ko_per_mb_primary` (mean 20.32 ko/Mb) with 50 phylum-matched controls of similar density (±0.5 SD of median = 7.95). Strong partners were those with φ > 0.3. Only 0.91% of significant positive pairs passed this cut, which the report takes as confirming near-saturation for moderate associations. [src: comprehensive_metal_ecology]

Partners of the focal genera were richer in metal genes than partners of controls, as the rows below show. [src: comprehensive_metal_ecology]

- Mean partner ko/Mb: 12.776 ± 3.884 for top-50 focal genera, against 8.903 ± 1.792 for Control-50. [src: comprehensive_metal_ecology]
- Partners in the top quartile: 56.1% for focal genera, against 26.3% for controls. [src: comprehensive_metal_ecology]
- Dominant partner phylum: Firmicutes (40.4%) for focal genera, against Proteobacteria (39.9%) for controls. [src: comprehensive_metal_ecology]

Partner ko/Mb was higher for focal genera in a Mann-Whitney U (MWU) test (U = 2005, p = 1.98×10⁻⁷). Partner phylum distributions differed (χ² = 113.74, p = 2.77×10⁻¹³). Across all 100 focal and control genera, focal ko/Mb correlated with mean partner ko/Mb (Spearman ρ = 0.604, p = 2.82×10⁻¹¹). [src: comprehensive_metal_ecology]

The Firmicutes bias stands out because Proteobacteria make up 43% of genera in the full PGLS table. The report notes that Firmicutes such as Bacillus and Clostridium are well represented in metal-contaminated soils and carry substantial metal-resistance gene arsenals. It calls this consistent with a metal-tolerance guild interpretation, in which genera that invest heavily in metal processing co-occur with similarly adapted neighbours. [src: comprehensive_metal_ecology]

The guild is not strictly assortative. Within the top-50 focal genera the focal–partner correlation was weaker (ρ = 0.284, p = 0.045) than across all 100 genera (ρ = 0.604). Some high-KO focal genera therefore still associate with lower-KO partners. [src: comprehensive_metal_ecology]

### Proposed follow-up

The report proposes regressing partner count on KO density with B_std as a covariate. This would show whether the co-occurrence signal is independent of niche breadth or mediated by it. It also suggests the Firmicutes bias points to non-random assembly. It proposes comparing mean focal-to-partner phylogenetic distance with a random null from the same network to test whether the guild is phylogenetically structured. [src: comprehensive_metal_ecology]

## Latitude, climate and geological-proxy mechanism tests

Latitude did not remove the metal-gene signal; it strengthened it. Adding latitude as a covariate amplified the metal-gene coefficient. Follow-up phylogenetic generalized least squares (PGLS) models then tested bedrock geochemistry (H4a) and climate stability (H4b) as explanations for this suppressor effect. Across the nine latitude-mechanism models, the metal-gene coefficient stayed stable. The report treats H4a and H4b as supported, but the evidence is correlational. The soil-temperature model and the ore-proximity cross-references are weak, as noted below. [src: comprehensive_metal_ecology]

### Latitude as a suppressor

Adding mean latitude changed the metal-gene coefficient from 0.021 to 0.031. The table gives −51.8% attenuation (amplified), with p <10⁻⁴. The report calls this the opposite of confounding. It reads the result as latitude and metal-gene density being collinear in a way that partly suppresses the unadjusted coefficient. Its interpretation is that metal-gene-rich genera are disproportionately found at lower latitudes, and that lower-latitude genera are also more ecologically specialised. The report presumes the cause is higher geochemical heterogeneity and stable climate, which let narrow-niche specialists persist without metabolic versatility. This is a hypothesis. Controlling for latitude removes a between-latitude composition effect and reveals a stronger within-latitude association. The report considers this consistent with its streamlining interpretation. In that reading, metal-homeostasis specialists track geochemically diverse low-latitude environments, and geographic composition partly masks the genomic-investment/niche-breadth relationship. [src: comprehensive_metal_ecology]

### Mechanism models (H4a, H4b)

Nine PGLS models tested whether the suppressor effect is explained by bedrock geochemistry or climate stability. The analysis used genus-level covariates from arkinlab_microbeatlas: 10,040 genera were returned and 1,224 matched the PGLS input. GeoROC bedrock Cu/Ni/Zn/Co/Pb/Cr concentrations were joined for n=9,954 non-null genera. CMMI ore-deposit proximity was pre-joined for n=1,161 genera. [src: comprehensive_metal_ecology] The table below lists the nine models reported for genus niche breadth. Each model includes absolute latitude.

| Model | Added covariate | n | β_metal (p) | β_covariate (p) |
|---|---|---|---|---|
| A | none (metal + abs. latitude) | 1,224 | −0.0207 (6.6×10⁻⁸) | latitude −0.0017 (0.577) [src: comprehensive_metal_ecology] |
| B | GeoROC bedrock metals (H4a) | 1,221 | −0.0193 (4.6×10⁻⁷) | +0.0120 (2.2×10⁻⁴) [src: comprehensive_metal_ecology] |
| C | ERA5 temperature range (H4b) | 1,223 | −0.0206 (6.5×10⁻⁸) | +0.0136 (9.6×10⁻⁵) [src: comprehensive_metal_ecology] |
| D | CMMI proximity | 1,161 | −0.0213 (5.9×10⁻⁸) | −0.0030 (0.375) [src: comprehensive_metal_ecology] |
| E | CSU PF1 bioavailable mobility (H4a) | 1,108 | −0.0209 (1.7×10⁻⁷) | +0.0040 (0.227) [src: comprehensive_metal_ecology] |
| F | Sci2025 soil metal hazard quotients | 1,088 | −0.0208 (2.3×10⁻⁷) | +0.0037 (0.291) [src: comprehensive_metal_ecology] |
| G | SoilTemp range −10cm (H4b) | 207 | −0.0194 (0.074) | +0.0238 (0.0085) [src: comprehensive_metal_ecology] |
| H | Ecotapestry mafic score (H4a) | 975 | −0.0233 (2.2×10⁻⁸) | +0.0088 (0.013) [src: comprehensive_metal_ecology] |
| I | USGS REE deposit proximity | 1,224 | −0.0208 (5.6×10⁻⁸) | +0.0031 (0.318) [src: comprehensive_metal_ecology] |

Latitude was not significant in any of the nine models (p = 0.20–0.78). The report concludes that latitude alone is not an independent predictor once metal genes are controlled. β_metal ranged from −0.019 to −0.023 across all nine. The report calls the 7% attenuation in Model B the largest reduction. It says the slight amplification in Model H, a geographically restricted sample of 975 genera, brackets the upper end. It concludes the primary finding is robust to all geochemical and climate covariates tested. [src: comprehensive_metal_ecology]

### H4a: bedrock geochemistry

The report considers H4a supported by two independent bedrock proxies. One is the GeoROC total metal concentration index (β = +0.012, p = 2.2×10⁻⁴). The other is the Ecotapestry mafic/felsic score (β = +0.009, p = 0.013, n = 975). β_metal attenuates by ≤13% in both models and stays highly significant. In the generated results, the GeoROC composite is driven by Cr (BH p=6.7×10⁻⁹) and Co (BH p=0.0084). [src: comprehensive_metal_ecology]

Contemporary measures were null. Soil metal hazard quotients (Model F, p = 0.291) and CSU PF1 mobility fractions (Model E, p = 0.227) did not predict niche breadth. CMMI ore-deposit proximity (p = 0.375) and USGS REE deposit proximity (p = 0.318) did not either. The report suggests that significant bedrock associations alongside null contemporary soil-metal associations reflect deep evolutionary or long-term ecological filtering rather than contemporary exposure. [src: comprehensive_metal_ecology]

### H4b: climate stability

The report considers H4b supported by two independent temperature metrics, ERA5 temperature range and SoilTemp measured soil temperature range. In the full-sample Model C, temperature leaves β_metal fully unchanged. Climate variability predicts niche breadth independently but does not explain the metal-gene association. [src: comprehensive_metal_ecology]

### Geological proxies and caveats

- Model G had only 94 0.5° bins and 207 matched genera. β_metal lost significance (p = 0.074), so the model is underpowered and confirms direction only. [src: comprehensive_metal_ecology]
- Exploratory cross-referencing of metal KO density against ore-deposit proximity in n = 18–19 regions (CMMI database) gave weak, non-significant correlations. Cu had r = 0.34 (p = 0.17), Zn r = 0.34 (p = 0.17) and Pb r = 0.01 (p = 0.99). [src: comprehensive_metal_ecology]

The generated results file also records the following. Sci2025 hazard quotients were not significant. ERA5 temperature gave β=+0.014, p=9.6×10⁻⁵. The mafic score gave β=+0.009, p=0.013. The GeoROC composite gave β=+0.012, p=2.2×10⁻⁴. Soil pH was positive and significant in all K models, with p ≤ 0.003. Cr and Co associations were unattenuated by soil moisture. Soil organic matter (SOM) was independently negative (β=−0.016, p=6.8×10⁻⁵). [src: comprehensive_metal_ecology]

## Per-metal bedrock geochemistry models

### Model set-up and collinearity

The models use genus-level medians of log(ppm+1) queried from Spark. Each model is niche_breadth ~ metal_z + lat_abs_z + georoc_X_z, with an optional pH term. The variance inflation factors (VIFs) were Cu 1.16, Ni 1.87, Zn 1.14, Co 1.26, Pb 1.12 and Cr 1.83. The report concludes that bedrock metals are near-independent at genus scale because all VIFs are below 2. It therefore treats per-metal and joint models as valid without regularisation. [src: comprehensive_metal_ecology]

### Single-metal models (J, without pH; K, with pH)

In the J models, metal-gene density keeps a negative coefficient of about −0.02 in every model. Among the bedrock terms, only Co and Cr are significant after Benjamini-Hochberg (BH) correction. Cu, Ni, Zn and Pb have p_BH of 0.333, 0.614, 0.333 and 0.333. [src: comprehensive_metal_ecology] Each row below gives n genera, then the J bedrock β and p_raw (p_BH), then the K bedrock β and p, then the K pH β (p).

- Cu: 1,212; −0.0036, 0.235 (0.333); −0.0024, 0.437 (NS); pH +0.0110 (7.9×10⁻⁴). [src: comprehensive_metal_ecology]
- Ni: 1,220; +0.0015, 0.614 (0.614); +0.0017, 0.557 (NS); pH +0.0117 (2.7×10⁻⁴). [src: comprehensive_metal_ecology]
- Zn: 1,213; −0.0034, 0.278 (0.333); −0.0033, 0.289 (NS); pH +0.0114 (4.3×10⁻⁴). [src: comprehensive_metal_ecology]
- Co: 1,214; +0.0091, 2.8×10⁻³ (8.4×10⁻³); +0.0072, 0.020; pH +0.0100 (2.3×10⁻³). [src: comprehensive_metal_ecology]
- Pb: 1,220; +0.0042, 0.181 (0.333); +0.0027, 0.392 (NS); pH +0.0113 (5.3×10⁻⁴). [src: comprehensive_metal_ecology]
- Cr: 1,220; +0.0187, 1.1×10⁻⁹ (6.7×10⁻⁹); +0.0176, 1.0×10⁻⁸; pH +0.0095 (3.0×10⁻³). [src: comprehensive_metal_ecology]

The J-model metal-gene density coefficients ranged from −0.0203 (Cr) to −0.0215 (Co), with p values from 1.9×10⁻⁸ to 8.2×10⁻⁸. [src: comprehensive_metal_ecology]

The report calls Cr the dominant driver of the composite signal. Its Cr effect is unchanged after pH control. The report interprets Cr enrichment as mafic/ultramafic bedrock (peridotite, dunite, ophiolite), consistent with its ecotapestry mafic-score model. It explains the lack of pH attenuation by saying Cr speciation is redox-dominated rather than pH-dominated. The report calls Co a secondary contributor. Its Co effect is attenuated but survives pH control, and Co is also enriched in mafic rocks and komatiites. This agrees with an earlier composite finding that Cr and Co bedrock enrichment, both associated with mafic geology, positively predicts niche breadth after controlling for metal genes. [src: comprehensive_metal_ecology]

The report finds Cu, Ni, Zn and Pb not significant in FDR-corrected J models. It concludes that common ore-forming metals do not drive the composite GeoROC signal. [src: comprehensive_metal_ecology]

### Joint model (M) and PCA

The joint M model includes all six bedrock metals at once (n = 1,207). Its metal-gene density coefficient is β = −0.022 (p = 6×10⁻⁹). [src: comprehensive_metal_ecology]

- Cr: β +0.0301, p 9.5×10⁻¹³, described as dominant. [src: comprehensive_metal_ecology]
- Ni: β −0.0164, p 5.5×10⁻⁵, described as reversing sign (suppressor vs Cr). [src: comprehensive_metal_ecology]
- Pb: β +0.0072, p 0.030, described as positive. [src: comprehensive_metal_ecology]
- Co: β +0.0046, p 0.171, NS in the joint model. [src: comprehensive_metal_ecology]
- Cu: β −0.0011, p 0.736, NS. [src: comprehensive_metal_ecology]
- Zn: β −0.0016, p 0.630, NS. [src: comprehensive_metal_ecology]

The report advises cautious reading of the negative Ni term. It describes a partial-regression effect consistent with Cr and Ni sharing a mafic-rock association, and it labels the result exploratory. Co, significant alone, is not significant once the other metals are included. [src: comprehensive_metal_ecology]

In the PCA models, PC1 (principal component 1) loads positively on all metals and explains 47% of variance (β = +0.009, p = 0.0025). PC2 is a contrast axis explaining 22% (β = −0.007, p = 0.029). The report calls both significant. [src: comprehensive_metal_ecology]

### The pH term

pH was positive in every K model, with β from +0.0095 to +0.0117 and model-specific p values from 2.7×10⁻⁴ to 3.0×10⁻³ (see the rows above). The report's data summary states p < 0.001 for these models, but the Co and Cr K-model p values (2.3×10⁻³ and 3.0×10⁻³) are above that threshold. The report first read this as a genuine speciation and ecology signal distinct from geological metal effects. The report later replaced that reading. It now treats the pH signal as largely mediated through, or confounded with, soil organic matter (SOM). It notes that high-SOM boreal and peatland environments tend to be acidic. It proposes that SOM may affect metal speciation through DOM chelation more directly than pH does. [src: comprehensive_metal_ecology]

## Redox proxies and soil organic matter controls

Soil moisture and soil organic matter (SOM) were tested as redox proxies for the bedrock chromium and cobalt niche-width signals. Neither proxy explains the bedrock signals, so the chromium result is not mediated by soil redox. SOM instead shows an independent negative association with niche width and absorbs the pH association. These are genus-level correlations and regression models, and the report calls the SOM result incidental. [src: comprehensive_metal_ecology]

### Proxies and data limits

The report used two globally comprehensive soil proxies from `enriched_metadata_gee`. Soil moisture stands for waterlogging, anaerobic conditions and immobile Cr(III). SOM at 0 cm stands for microbial oxygen drawdown and reducing capacity. Direct Cr(VI) measurements do not exist globally. The CSU speciation table has all-null BCR fraction fields, and WoSIS holds only pH, organic carbon and texture. GEMAS is Europe-only (4,343 pts), and NGSA mobile chromium data are Australia-only (1,315 pts). [src: comprehensive_metal_ecology] The proxies are therefore indirect.

### Proxy–bedrock correlations

The genus-level correlations use n ≈ 1,213–1,218. Soil moisture is not significantly correlated with bedrock chromium (r = −0.050, p = 0.083). It is negatively correlated with bedrock cobalt (r = −0.140, p = 9.3×10⁻⁷). SOM (0 cm) is not significantly correlated with bedrock chromium (r = −0.015, p = 0.597) or cobalt (r = −0.047, p = 0.103). The report reads bedrock chromium as near-orthogonal to both proxies. It reads cobalt-rich bedrock as modestly drier, which it takes to mean slightly more oxidizing mafic terrain. [src: comprehensive_metal_ecology]

### Niche-breadth models with a redox proxy

Adding soil moisture leaves the bedrock effects in place, and moisture itself is not significant. [src: comprehensive_metal_ecology]

- N_Cr (+ moisture), 1,219 genera: bedrock chromium β = +0.0175 (p = 1.2×10⁻⁸); pH β = +0.0117 (p = 5.4×10⁻³); moisture β = +0.003 (p = 0.44, NS). [src: comprehensive_metal_ecology]
- N_Co (+ moisture), 1,213 genera: bedrock cobalt β = +0.0072 (p = 0.021); pH β = +0.0120 (p = 5.2×10⁻³); moisture β = +0.003 (p = 0.50, NS). [src: comprehensive_metal_ecology]

The report concludes that the bedrock chromium signal is not mediated by soil redox. β_Cr is unchanged to three decimal places between N_Cr and K_Cr (0.0175 vs 0.0176). Moisture is not significant after controlling for bedrock chromium. The report says this rules out the "Cr(VI) via reducing/waterlogged soils" pathway. Its generated results file likewise records Cr and Co as unattenuated by soil moisture. [src: comprehensive_metal_ecology]

The report proposes two possible mechanisms for the redox-independent signal. One is chronic Cr(III)/Ni/Mg stress in serpentine soils. The other is that ultramafic terrain selects niche specialists through several correlated factors: Ca/Mg ratio, soil structure and slow weathering. [src: comprehensive_metal_ecology] These are proposals, not tested results.

### SOM: narrower niches and the pH association

SOM is independently negative for niche width in both models. [src: comprehensive_metal_ecology]

- N_Cr_som, 1,218 genera: bedrock chromium β = +0.0187 (p = 1.3×10⁻⁹); pH β = +0.003 (p = 0.39, NS); SOM β = −0.0155 (p = 6.8×10⁻⁵). [src: comprehensive_metal_ecology]
- N_Co_som, 1,213 genera: bedrock cobalt β = +0.0075 (p = 0.016); pH β = +0.005 (p = 0.21, NS); SOM β = −0.0134 (p = 6.6×10⁻⁴). [src: comprehensive_metal_ecology]

The report summarizes the Cr-model SOM effect as β = −0.016, p = 6.8×10⁻⁵. It states that high-SOM soils have narrower niches independently of bedrock metal type. It calls this an incidental finding that was not in the original model set. [src: comprehensive_metal_ecology]

With SOM included, pH drops from significant (p ≈ 0.003 in K models) to not significant (p = 0.39). The report interprets the positive pH–niche-width association as largely mediated through or confounded with SOM. It notes that high-SOM boreal and peatland environments tend to be acidic. It also suggests that SOM may affect metal speciation through DOM chelation more directly than pH does. [src: comprehensive_metal_ecology] See [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]] and [[entities/chromium]] for related context.

## Community variance partitioning and inverse models of niche range

Two exploratory analyses in this report ask whether metals structure whole communities and whether environment can predict community metal-gene density. In the community variance partitioning, unique metal variance (R²=0.064) exceeds unique pH plus climate variance (R²=0.041), and all environmental variables together explain R²=0.110. Environment-to-metal-gene-density prediction transfers poorly across geographic blocks. A third, exploratory inverse PGLS model finds that niche range positively predicts metal-gene density. The report describes the NB28 variance-partitioning results as descriptive. [src: comprehensive_metal_ecology]

### Community variance partitioning (NB28)

NB28 partitioned CLR-transformed abundances of the top-200 genera in n=5,000 subsampled MicrobeAtlas samples. The axes were metals (Cu, Zn, Pb, Ni log-ppm) and pH plus climate (pH, temperature, precipitation). All environmental variables together explain R²=0.110 of CLR community variance. [src: comprehensive_metal_ecology]

Unique metal variance, conditional on pH plus climate, is R²=0.064. Unique pH plus climate variance is R²=0.041, and shared variance is R²=0.005. The report states that the metal-unique fraction is 58% larger than the pH plus climate fraction. It calls this a reversal of the conventional expectation that pH dominates community composition. [src: comprehensive_metal_ecology]

The report limits this result. The R² values are unadjusted and come from a linear model without permutation testing, so the report treats them as descriptive. [src: comprehensive_metal_ecology]

### Predicting community-weighted metal-gene density from environment (NB29)

Environment predicts community-weighted mean (CWM) metal-gene density poorly in held-out regions, although metal features carry much of the model's attribution. NB29 trained XGBoost with spatial 5-fold block CV. The target was RA-weighted mean_n_metal_clusters, with trait mean=12.7 and SD=8.2. Predictors were pH, temperature, precipitation, elevation, NDVI, clay, latitude and longitude, and log Cu, Zn, Pb and Ni. [src: comprehensive_metal_ecology]

Mean CV RMSE is 11.89, ranging from 6.20 (Block 3) to 19.37 (Block 0). The report describes this as comparable to the within-sample SD, and it calls spatial generalisation poor. [src: comprehensive_metal_ecology]

Cu, Zn, Pb and Ni together contribute 45.9% of mean |SHAP|. The top predictor is log_Ni_ppm, with mean |SHAP|=2.23. [src: comprehensive_metal_ecology]

The report reads this as consistent with NB28. In its interpretation, metals structure community composition, but spatial heterogeneity means environment-to-CWM transfer generalises poorly across regions. It calls its hypothesis only partially supported. Metals contribute beyond pH plus climate in SHAP, but overall predictive power is low (RMSE ≈ SD). [src: comprehensive_metal_ecology]

### Inverse PGLS of niche range (NB27)

The exploratory inverse PGLS reverses the usual direction and asks whether niche range predicts per-Mb metal-gene density. Niche-range breadth (biomes occupied, temperature and metal-concentration range) is a positive predictor. The number of biomes is dominant (n_biomes β=0.215, p≈0). All niche-range predictors are positive. Temperature and metal range effects are positive, mean concentrations are weak, and the multi-predictor model has R²=0.063. [src: comprehensive_metal_ecology]

The report says this result warrants confirmatory pre-registration before further inference. [src: comprehensive_metal_ecology]

## Data sources, literature context and scope of the study

The report sets its results against published work on niche breadth and genome size. It states that no earlier study combines per-megabase metal-gene density with a phylogenetically controlled niche-breadth analysis across genera. The novelty claims rest on the report's own literature search. [src: comprehensive_metal_ecology]

### Data sources

The report lists seven [[entities/kbase-data-lakehouse|KBase Data Lakehouse]] collections and what each contributes. Not all of this is finished work: the BacDive entry is pending, and the ore-deposit entry is exploratory. [src: comprehensive_metal_ecology]

| Collection | Tables or content | Use |
|---|---|---|
| `kbase_ke_pangenome` | `eggnog_mapper_annotations`, `gene_genecluster_junction`, `gene_cluster`, `genome`, `gtdb_taxonomy_r214v1` | KO density per genus from metagenome assembled genome (MAG) pangenomes [src: comprehensive_metal_ecology] |
| `kescience_mgnify` | OTU × sample abundance matrix, via MicrobeAtlas | Levins' niche breadth calculation [src: comprehensive_metal_ecology] |
| `arkinlab_microbeatlas` | `sample_metadata` | pH, temperature and biome metadata for confounder checks [src: comprehensive_metal_ecology] |
| `kescience_bacdive` | `isolation`, `strain`, `taxonomy` | Geographic niche breadth, pending NB09 execution [src: comprehensive_metal_ecology] |
| `enigma_genome_depot_enigma` | `browser_genome`, `browser_gene`, `browser_protein_kegg_orthologs`, `browser_kegg_ortholog`, `browser_sample` | ENIGMA FRC MAG KO content [src: comprehensive_metal_ecology] |
| `enigma_coral` | `ddt_brick0000007` | Oak Ridge FRC groundwater metal concentrations [src: comprehensive_metal_ecology] |
| `arkinlab_envdbs` | `cmmi_ores` | Ore deposit proximity, exploratory [src: comprehensive_metal_ecology] |

### Literature context

The report cites four studies on niche breadth, genome size and gene loss.

- Rastogi et al. (2023) quantified Levins' B across marine bacterioplankton. Generalists (B = 11.5) and specialists (B = 8.9) differ by ~29% in niche breadth. [src: comprehensive_metal_ecology]
- In the same study, specialist niches show deterministic selection of 54.1%, against 62.8% stochastic assembly for generalists. [src: comprehensive_metal_ecology]
- Szukics et al. (2024) applied a modified Levins' B to soil Thaumarchaeota. They found the generalist-to-specialist transition occurs at a 6-fold higher rate than the reverse. [src: comprehensive_metal_ecology]
- Leu et al. (2022) reported average marine genome sizes of 3.0–4.5 Mb for free-living oligotrophic specialists and 4.5–5.2 Mb for particle-associated generalists, a 24–35% size difference. [src: comprehensive_metal_ecology]
- Generalists in that study carry 2–5-fold more carbohydrate-active enzymes (CAZymes) and 8+ substrate-class transporters per genome. [src: comprehensive_metal_ecology]
- Lauro et al. (2009) found comparable size reductions in SAR11 and *Prochlorococcus* specialists. Gene loss was concentrated in regulation and secondary metabolism. [src: comprehensive_metal_ecology]

The report's confounder analysis is consistent with this literature. Genome size explains 46.7% of β, but the metal-gene density association survives correction (p = 0.006). The report reads this as metal-gene density tracking specialisation beyond what genome size alone predicts. [src: comprehensive_metal_ecology] See [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]].

Gios et al. (2025) add a point on horizontal gene transfer (HGT). In Patescibacteria, per-Mb HGT rates are independent of genome size, at 1.1 HT genes/Mb regardless of genome scale. Metal-linked ABC cation transporters are preferentially acquired. The report interprets a constant per-Mb HGT rate as making resistance-gene abundance track current selective pressure rather than long-term ecological specialisation. It says this predicts the null signal it observes. [src: comprehensive_metal_ecology] See [[concepts/horizontal-transfer-signatures-of-metal-resistance-genes]].

### Novelty and scope

The report states that no published study systematically quantifies Fe–S or molybdopterin gene variation by ecological niche type. It therefore calls the strong categorical signal for these genes the project's novel observation. Its systematic literature search found no paper that quantifies per-megabase metal-gene KO density across prokaryotic genera and correlates it with standardised Levins' B_std using phylogenetically controlled analysis. [src: comprehensive_metal_ecology]

Leu et al. (2022) is the closest prior work. It examines metal transporter presence/absence by ocean lifestyle, without per-Mb densities or PGLS. [src: comprehensive_metal_ecology]

Earlier microbial ecology studies of metal tolerance explained variation among metal-contaminated sites or strains within species. The report claims a cross-genus, phylogenetically controlled relationship between genomic metal-gene investment and global ecological breadth. [src: comprehensive_metal_ecology] See [[concepts/metal-gene-density-and-ecological-niche-breadth]].

### Scope of later analyses

The 2026-07 manuscript reviewer-response analyses addressed four questions. They aimed to sharpen specificity, audit a comparison set, reconcile a cross-project finding and test a mechanistic hypothesis. The report labels all of these new analyses exploratory. [src: comprehensive_metal_ecology]

### Proposed extension

The report proposes separating streamlining-driven from metal-content-specific effects. The plan is to regress niche breadth on a composite compaction index built from the true-negative category densities. The second term is metal-gene density residualised against that index. [src: comprehensive_metal_ecology]

## Data files and scripts for the primary and robustness analyses

The report provides scripts, notebooks and CSV result tables for its primary and robustness analyses. [src: comprehensive_metal_ecology]

### Primary results

Primary phylogenetic generalized least squares (PGLS) results for bacteria and archaea (P1, P2) are in `data/01_primary_pgls_results.csv`. Joint Benjamini-Hochberg (BH) false discovery rate (FDR) correction across P1/P2/P3 is in `data/02_joint_fdr.csv`. The curated metal-gene KEGG ortholog (KO) list is `data/curated_mrg_ko_ids_v2.csv`, with 730 rows covering 5 tiers and 24 metals. [src: comprehensive_metal_ecology]

### Replication and robustness

- Notebooks `12_ngsa_proper_replication.ipynb` (P4), `15_ausmicrobiome_density_replication.ipynb` (P5) and `21_aus_beta_comparison.ipynb` (β diagnostic) hold the replication analyses. [src: comprehensive_metal_ecology]
- Negative controls, the coreness permutation and the attenuation profile are in `data/negative_control_pgls_results.csv`, `data/coreness_permutation_results.csv` and `data/attenuation_profile_comparison.csv`. [src: comprehensive_metal_ecology]
- The Q1 null-category PGLS is marked complete, with `scripts/null_category_pgls.py` and `data/null_category_pgls_results.csv`. [src: comprehensive_metal_ecology]
- The Q2 cofactor/vitamin KO overlap audit is marked complete, with `scripts/cofactor_overlap_audit.py` and `data/cofactor_overlap_audit.csv`. [src: comprehensive_metal_ecology]
- Further robustness results: `data/cofactor_jackknife_results.csv`, `data/split_magnitude_permutation.csv` and `data/mag_quality_sensitivity.csv`. [src: comprehensive_metal_ecology]

### Later analyses

Latitude mechanism tests use `scripts/latitude_mechanism_tests.py`. Phylogenetic D is computed by `scripts/fritz_purvis_d_analysis.py`. [src: comprehensive_metal_ecology]

## Covariate tables, notebooks and analysis scripts

The report provides covariate tables, results tables, numbered analysis notebooks and analysis scripts. Together they cover the primary and replication analyses, the confounder and sensitivity checks, and the horizontal gene transfer (HGT), niche-breadth and co-occurrence analyses. [src: comprehensive_metal_ecology]

Data tables include a 10,040-row genus-level covariate table for the latitude and environment question. It holds GeoROC metals, ERA5 temperature range, soil moisture and soil organic matter, among others. A 28-row table holds the latitude mechanism PGLS results. The results tables include an HGT synthesis table covering 13 double-signal and 10 control KOs. They also include a 198-row table of per-KO environmental-response PGLS results for 9 TIER1 KOs across 22 responses. [src: comprehensive_metal_ecology]

Notebooks run from gene-list profiling through primary PGLS in bacteria and archaea and NGSA replication. Later ones cover confounder checks, sensitivity analyses, clade-stratified PGLS and negative controls. One notebook, the BacDive niche-breadth analysis, is marked as having its schema confirmed but its main analysis pending. The ENIGMA FRC replication is marked as limited by data coverage. [src: comprehensive_metal_ecology]

Scripts cover HGT direct evidence, co-occurrence partner characterisation and network construction. They also cover environmental niche-breadth PGLS and the per-KO driver screen. [src: comprehensive_metal_ecology]

## Caveats and Open Work

- The association is correlational, and causality remains unresolved. [src: comprehensive_metal_ecology]
- Explicit genome-size correction attenuates the association by 46.7% but does not eliminate it. [src: comprehensive_metal_ecology]
- The archaeal sensitivity check with min n = 5 (β = −0.018, p = 0.084) is described as underpowered. [src: comprehensive_metal_ecology]
- The report proposes Australia's relative geological stability as one probable explanation for the near-zero Australia-only result. [src: comprehensive_metal_ecology]
- Fritz & Purvis D is only an indirect proxy for gene-tree/species-tree discordance, and the report lists HGT gene-tree validation as future work. [src: comprehensive_metal_ecology]
- The plasmid enrichment test is underpowered. [src: comprehensive_metal_ecology] The resistance-versus-cofactor comparison was not significant (p = 0.082, n_cofactor = 2). [src: comprehensive_metal_ecology] Five double-signal KOs were absent from the MGnify enrichment data. [src: comprehensive_metal_ecology]
- Six TIER1 KOs missing from the pangenome database limit the per-KO environmental analysis. [src: comprehensive_metal_ecology]
- Ore-deposit cross-references are weak and non-significant (Cu r = 0.34, p = 0.17; n = 18–19 regions). [src: comprehensive_metal_ecology]
- Co-occurrence analyses need partial controls for B_std before the signal can be called independent. [src: comprehensive_metal_ecology]
- An exploratory inverse PGLS (phylogenetic generalized least squares) found that niche range predicts metal-gene density, and the report says this warrants confirmatory pre-registration. [src: comprehensive_metal_ecology]

## Slots Into

- [[concepts/metal-gene-density-and-ecological-niche-breadth]]: the primary association (β = −0.021, r² = 0.046) and its internal resistance/cofactor split. [src: comprehensive_metal_ecology]
- [[concepts/robustness-and-replication-of-niche-breadth-associations]]: sensitivity, confounder and replication results, including the non-independent P5. [src: comprehensive_metal_ecology]
- [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]]: housekeeping controls were significantly negative, and genome size attenuated the signal by 46.7%. [src: comprehensive_metal_ecology]
- [[concepts/horizontal-transfer-signatures-of-metal-resistance-genes]]: 13 double-signal KOs, with marginal plasmid evidence. [src: comprehensive_metal_ecology]
- [[concepts/co-occurrence-network-structure-and-metal-tolerance-guilds]]: exploratory positive-partner signal in a near-saturated network, possibly not independent of niche breadth. [src: comprehensive_metal_ecology]
- [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density]]: narrower pH niche but no temperature association. [src: comprehensive_metal_ecology]
