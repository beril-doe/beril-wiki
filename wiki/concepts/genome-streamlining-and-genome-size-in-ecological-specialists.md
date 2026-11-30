---
type: "Concept"
description: "Whether subsurface or specialist lineages have smaller or larger genomes than relatives, and how streamlining inflates per-Mb density of conserved gene sets and breaks housekeeping nulls; stops at specific gene function contrasts."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Genome streamlining and genome size in ecological specialists

Streamlining (smaller genomes in specialists) is not a general rule for subsurface or specialist lineages. In cultivable deep-clay Bacillota_B, genomes are larger than soil relatives. [src: bacillota_b_subsurface_accessory] The central digest also states that the Patescibacteria/CPR (candidate phyla radiation) streamlining pattern of Tian et al. 2020 does not generalize to cultivable subsurface Firmicutes. [src: discoveries] In a prokaryote-wide niche-breadth analysis, specialists with smaller genomes inflate per-Mb density for conserved near-universal gene sets. The pre-specified housekeeping negative controls then did not sit near zero, so they fail as nulls. [src: comprehensive_metal_ecology] The evidence is direct measurement within one phylum plus one large cross-genus analysis, with literature context from other reports. The page stops short of individual gene-function contrasts. See also [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Literature Context

The candidate papers mostly support the idea that ecological specialism goes with smaller genomes. In plant-associated bacteria, host specificity across 329 tree species was negatively correlated with bacterial genome size and local host abundance, and the authors tie this to genome streamlining [PMID 38844351](https://pubmed.ncbi.nlm.nih.gov/38844351/). Cryoconite specialists with smaller genome size and lower gene redundancy were more abundant under high radiation stress, which the authors read as streamlined genomes being better adapted [PMID 37848997](https://pubmed.ncbi.nlm.nih.gov/37848997/). In 317 cyanobacterial MAGs, genome minimization (<3 Mbp) was linked to dominance under phosphorus scarcity [PMID 41271554](https://pubmed.ncbi.nlm.nih.gov/41271554/). A free-living Polynucleobacter population had a small genome (2.1 Mb) and a passive lifestyle. The authors warn against generalizing from this one lineage [PMID 22448227](https://pubmed.ncbi.nlm.nih.gov/22448227/). Streamlining also appears in Endozoicomonadaceae symbionts, where a sister clade shows reduced genome size and fewer orthogroups, consistent with host specialization [PMID 42338645](https://pubmed.ncbi.nlm.nih.gov/42338645/). It appears in Antarctic endophytic fungi too, with reduced genome size (~26.3 Mb on average) and small secretomes [PMID 41921590](https://pubmed.ncbi.nlm.nih.gov/41921590/). A pesticide-gradient study suggests that selective pressure may push bacteria to streamline their average genome size [PMID 39786931](https://pubmed.ncbi.nlm.nih.gov/39786931/). Within Thermosipho, genome size varied among species, and the more widely distributed generalist T. africanus had the largest genomes and the most carbohydrate metabolism genes, although all genomes showed streamlining [PMID 30239713](https://pubmed.ncbi.nlm.nih.gov/30239713/). The tomato russet mite shows the same pattern in an animal, with an extremely reduced environmental-response gene repertoire in line with specialization theory [PMID 33095158](https://pubmed.ncbi.nlm.nih.gov/33095158/).

The corpus's genus-level finding is consistent with this literature. Specialists carry smaller genomes, so conserved gene sets such as ribosomal proteins, amino acid biosynthesis and DNA repair become denser per Mb (β from −0.029 to −0.034). The corpus reads these as a streamlining baseline rather than true nulls. The Thermosipho result fits its carbohydrate reading. Generalists with larger genomes carry more carbohydrate genes, which matches the opposite signs of per-Mb density and GapMind breadth. The Thermosipho paper does not test that reconciliation, and the corpus itself calls it exploratory. The papers above do not test housekeeping controls as a baseline. That framing, and the coreness-matched permutation (emp_p = 0.298), have no counterpart in the candidates. They are best treated as a methodological extension.

The corpus's deep-clay Bacillota_B result sits in tension with a simple streamlining-by-specialism reading. Anchor genomes (n=10) were about 1 Mbp larger than soil relatives (4,110,038 bp versus 3,046,124 bp). None of the candidates examines subsurface Firmicutes, so this within-phylum expansion is novel relative to them. The candidates are also mostly correlative, and several are single-lineage or abstract-level findings. They show that streamlining is common among specialists across lineages and habitats, not universal. The report's own reading is that the Bacillota_B expansion reflects a lineage-specific exception, and that conclusion remains unresolved.

## Larger genomes in deep-clay Bacillota_B

Deep-clay [[entities/bacillota-b]] genomes are significantly larger than soil-baseline genomes, which is the opposite of the streamlining prediction. All four size and OG-count metrics favour the anchor (p ≤ 0.025, Cohen's d ≥ +1.30). [src: bacillota_b_subsurface_accessory] The anchor cohort is n=10 deep-clay organisms, including Mont Terri Opalinus and Ca. Desulforudis audaxviator. The baseline is n=62 phylum-matched soil organisms. [src: discoveries]

| Metric | Anchor (n=10) | Baseline (n=62) | Cohen's d | Mann–Whitney p |
|---|---|---|---|---|
| genome size (bp) | 4,110,038 | 3,046,124 | +1.39 | 0.025 [src: bacillota_b_subsurface_accessory] |
| genome size, CheckM-rescaled | 4,323,230 | 3,233,715 | +1.37 | 0.013 [src: bacillota_b_subsurface_accessory] |
| eggNOG OGs | 2,630 | 2,106 | +1.30 | 0.022 [src: bacillota_b_subsurface_accessory] |
| eggNOG OGs, CheckM-rescaled | 2,771 | 2,233 | +1.32 | 0.009 [src: bacillota_b_subsurface_accessory] |

The discoveries digest gives the rescaled figures as 4.3 Mbp versus 3.2 Mbp, with the anchor 35% larger. It gives the rescaled OG count as 2,771 versus 2,233 (d=+1.32, p=0.009). [src: discoveries]

Two controls are null. GC % was 48.84 versus 47.76 (d +0.21, p 0.44). CheckM completeness was 94.7% versus 94.3% (d +0.08, p 0.93). The report concludes the size gap cannot be a MAG-quality artefact and that anchor genomes carry ~1 Mbp more genetic material. [src: bacillota_b_subsurface_accessory] The digest repeats the completeness result (94.7 vs 94.3, p=0.93) and says the expansion is not a MAG-quality artefact. [src: discoveries] The report reports ~25% more orthogroups per genome in deep clay. The report proposes COG/KEGG breakdown of the extra fraction to localize the expansion. It names mobile-element accessory operons, sporulation regulons and anaerobic-respiration accessories as candidates. [src: bacillota_b_subsurface_accessory]

### Relation to the streamlining literature

The report presents this as a refutation of "subsurface = streamlining" within cultivable Firmicutes, with expansion as the signal. It reads the result as consistent with self-sufficiency ([[concepts/biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation]]). That reading cites Beaver & Neufeld (2024) and Becraft et al. (2021), whose *Ca.* Desulforudis audaxviator genome keeps full N-fixation, amino-acid biosynthesis and C-fixation without streamlining. [src: bacillota_b_subsurface_accessory] The digest states the same interpretation: streamlining is a Patescibacteria/CPR-specific adaptation to episymbiotic life, and cultivable subsurface Firmicutes show the opposite pattern. [src: discoveries] See [[entities/candidatus-desulforudis-audaxviator]].

The apparent conflict with Tian et al. (2020) is limited in scope. Tian's finding concerned Patescibacteria/CPR, with ≤1 Mbp genomes and an episymbiotic lifestyle. Tian notes that non-CPR phyla retain larger genomes. Cultivable, free-living anaerobic Bacillota_B show gene-content expansion with deep-clay specialization. The report therefore reads streamlining as CPR-specific. [src: bacillota_b_subsurface_accessory] See [[entities/patescibacteria]].

Another report cites other critiques of streamlining as a universal subsurface adaptation. Props et al. 2019 documents expansion and positive selection in oligotrophic engineered cooling water. Cortez et al. 2022 shows streamlining is acidophile-specific. [src: clay_confined_subsurface] A further report cites Chaudhari et al. (2024) as demonstrating streamlining in Parcubacteria moving from soil to groundwater, with smaller genomes and higher pseudogene fractions in groundwater variants. [src: oak_ridge_cultivation_gap]

## Genome size in other specialist and cohort contrasts

Marine literature cited by the metal-ecology report supports streamlining in specialists. Leu et al. (2022) report average genome sizes of 3.0–4.5 Mb in free-living oligotrophic specialists and 4.5–5.2 Mb in particle-associated generalists, a 24–35% size difference. Lauro et al. (2009) found comparable reductions in SAR11 and Prochlorococcus specialists, with gene loss concentrated in regulation and secondary metabolism. Rastogi et al. (2023) is cited as finding deterministic selection of 54.1% for specialist niches versus 62.8% stochastic assembly for generalists. Szukics et al. (2024) is cited as finding generalist-to-specialist transitions in soil Thaumarchaeota at a 6-fold higher rate than the reverse, consistent with versatility being harder to reacquire than to lose. [src: comprehensive_metal_ecology]

Genome size also confounds cohort comparisons. In the Oak Ridge cultivation-gap report, cultured mean genome size is 5.8 Mbp and MAG genome size ~1.5 Mbp (median). The report attributes the median MAG size to CPR dominance and calls the 4-fold difference the dominant driver of the bias distribution. It did not run a genome-size-normalized analysis to separate cultivation selection from streamlining. [src: oak_ridge_cultivation_gap]

In other reports, genome size is the main confound. In the PHB (polyhydroxybutyrate) report, genome size, not PHB specifically, is the primary correlate of niche breadth. PHB+ species have 1.9 Mbp larger genomes on average, and size largely explains the PHB–niche breadth association. [src: phb_granule_ecology] In the microbeatlas report, genome size is independently positively associated with niche breadth, and the metal-type effect survives control for it. The log(n_species) effect loses significance (p = 0.37) once genome size is added, which the report reads as partial mediation by genome size. [src: microbeatlas_metal_ecology] In the plant-microbiome report, gene-cluster count correlates moderately with total marker count (r=0.44, p<1e-300), so larger genomes accumulate more markers by chance. [src: plant_microbiome_ecotypes] In the prophage report, residual genome-size confounding cannot be excluded despite stratification and partial correlations. [src: prophage_ecology]

Copy-number and essentiality reports give size context. Pseudomonadota had the highest adaptive-to-housekeeping copy-number ratio and the largest, most mobile accessory genomes. Campylobacterota had the lowest ratio and the smallest, most streamlined accessory genomes. [src: gene_copy_number_variation] The essential-genome report's 859 universally essential families exceed Gil et al. (2004)'s ~206-gene minimal set. It attributes this to including free-living bacteria with larger genomes, not only obligate symbionts. [src: essential_genome]

## Streamlining inflates per-Mb density and breaks housekeeping nulls

In the niche-breadth analysis, 14/19 KEGG functional categories show significantly negative per-Mb density associations with niche breadth (β range −0.035 to −0.010). The report interprets this as pervasive streamlining: specialist genera have smaller genomes, so any conserved near-universal gene set is denser per Mb. [src: comprehensive_metal_ecology]

The pre-specified negative controls were expected to sit near zero but did not. Ribosomal proteins, amino acid biosynthesis and DNA repair all showed highly significant negative associations. Their β values are −0.029, −0.034 and −0.033, the same or greater magnitude than the metal-gene set. The NB17 rows give ribosomal proteins as 52 KOs, 1,073 genera, λ = 0.791, β = −0.029, p = 7.6×10⁻¹⁰. DNA repair is 24 KOs, 1,073 genera, λ = 0.789, β = −0.033, p = 4.0×10⁻¹². The bacterial metal-gene Tier 1+2 analysis is 140 KOs, 1,574 genera, λ = 0.757, β = −0.021, p = 2.1×10⁻⁸. One passage of the report describes the three pre-specified named negative controls together with the full functional landscape as establishing which gene categories are immune to the streamlining signal, serving as genuine negative controls. [src: comprehensive_metal_ecology] That wording conflicts with the control results above, and this page does not resolve it.

Selected category results (per-Mb density versus niche breadth) are below.

| Category | KOs | Genera | β | q_BH |
|---|---|---|---|---|
| Replication and repair | 60 | 1,073 | −0.035 | 1.0×10⁻¹¹ [src: comprehensive_metal_ecology] |
| Nucleotide metabolism | 123 | 1,073 | −0.032 | 2.3×10⁻¹⁰ [src: comprehensive_metal_ecology] |
| Translation (ribosome) | 206 | 1,073 | −0.030 | 1.2×10⁻⁹ [src: comprehensive_metal_ecology] |
| Protein folding/degradation | 49 | 1,073 | −0.030 | 1.4×10⁻¹⁰ [src: comprehensive_metal_ecology] |
| Secondary metabolism | 2,326 | 1,073 | −0.028 | 3.1×10⁻¹⁰ [src: comprehensive_metal_ecology] |
| Transcription (RNA polymerase) | 66 | 1,071 | −0.028 | 6.3×10⁻⁸ [src: comprehensive_metal_ecology] |
| Carbohydrate metabolism | 387 | 1,073 | −0.026 | 3.1×10⁻⁹ [src: comprehensive_metal_ecology] |
| Quorum sensing | 283 | 1,073 | −0.017 | 1.1×10⁻³ [src: comprehensive_metal_ecology] |
| Xenobiotics biodegradation | 1,449 | 1,073 | −0.017 | 1.1×10⁻³ [src: comprehensive_metal_ecology] |
| Energy metabolism | 224 | 1,073 | −0.015 | 3.5×10⁻³ [src: comprehensive_metal_ecology] |

The report defines a streamlining baseline of β ≈ −0.029 to −0.035 for housekeeping and information-processing categories. It argues this baseline, not zero, is the appropriate null for the metal-gene signal. [src: comprehensive_metal_ecology]

### Carbohydrate genes: opposite signs from density versus breadth

Two metrics for carbohydrate capacity point in opposite directions. Carbohydrate KO density is negatively associated with niche breadth (β = −0.026, p = 1.3 × 10⁻⁹). GapMind carbon breadth is positively associated (β = +0.142, SE = 0.033, p = 1.9 × 10⁻⁵). The report calls these geometrically consistent. Per-Mb density has genome length in the denominator, so streamlining raises density even as the absolute carbohydrate gene complement shrinks. This reconciliation is exploratory. It compares independently computed cross-study metrics and needs an integrated genome-size-partitioned analysis. [src: comprehensive_metal_ecology]

### Where the metal-gene signal sits

The metal-gene β = −0.021 ranks 11th of 19, roughly tied with lipid metabolism, and is 30–60% weaker than the housekeeping baseline. A coreness-matched permutation (1,000 KO sets, matched on count and coreness decile) gives null β median −0.018 (range −0.039 to +0.012) and emp_p = 0.298. The overall metal-gene association is therefore not distinguishable from matched conserved gene sets. This does not support uniqueness of the metal gene set among conserved categories. The report reads it as part of the streamlining landscape, not a metal-specific phenomenon. It places the distinctiveness of the metal set in its internal functional split, not its overall magnitude. [src: comprehensive_metal_ecology]

This null result does not negate the housekeeping gap, because the two tests ask different questions. The report interprets the gap as a genuine content signal: specialists retain more metal-processing genes than uniform compaction predicts. It describes this as small-genome specialists investing a disproportionately high fraction of their genomes in metal processing beyond what genome size predicts. [src: comprehensive_metal_ecology] That is an interpretation, not a direct test. See [[concepts/metal-gene-density-and-ecological-niche-breadth]].

A separate atlas analysis points the same way. Genome-size-normalized scoring across 27,702 species shows metal tolerance genes broadly distributed, not concentrated in specialists. Bioleaching genera as a group are not significantly enriched over background (Mann-Whitney p=0.17). [src: metal_fitness_atlas]

### Genome size as a covariate

Genome size is the only true confounder: adding it gives β = −0.0110, p = 0.006, a −46.7% attenuation. The report says this shows the metal-gene association is not simply a proxy for the small-genome specialist pattern. It states that genome size explains 46.7% of β while the association survives correction (p = 0.006). The correction attenuates the association by 46.7% but does not eliminate it. The report says this attenuation is within the expected range for streamlining indicators, not an outlier needing special explanation. It calls the attenuation permutation comparison only weak evidence, with a wide interval (95% CI [43.9%, 318.2%]). [src: comprehensive_metal_ecology]

Adding annotation depth (n_ko_ann_z) gives β = −0.0304, p = 7.9×10⁻¹¹ and +46.7% amplification, labelled a suppressor effect. That covariate and ko_breadth_z are perfectly collinear, since both derive from n_ko_primary. [src: comprehensive_metal_ecology]

One related null: across 293,059 prokaryotic genomes, the core fraction at the 95% prevalence threshold is 0 for all five metal functional categories, because no metal KO meets the near-universal threshold. NB23 reports the same result, so coreness cannot explain functional specificity. [src: comprehensive_metal_ecology]

## Open Directions

- Partition the extra ~1 Mbp in deep-clay Bacillota_B by COG and KEGG pathway, flagging mobile elements, sporulation and anaerobic respiration. This would show where the expansion lies functionally.
- Repeat the within-phylum size comparison in other cultivable subsurface phyla and in non-CPR uncultivated lineages. This would test whether expansion is general or specific to Bacillota_B (one phylum, n=10 anchors).
- Rerun per-Mb density tests with a size-matched genus pairing instead of a zero null. This would separate density inflation from real content enrichment.
- Narrow the genome-size attenuation estimate (95% CI [43.9%, 318.2%]) with more genera or a different permutation design.
- Run the genome-size-partitioned analysis that would reconcile carbohydrate KO density with GapMind carbon breadth.
- Compare cultured and MAG cohorts within size-matched phyla to separate cultivation selection from streamlining.
