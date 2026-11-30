---
type: "Summary"
description: "Summary of the project Self-Sufficiency, Anaerobic Toolkit, and Cultivation Bias in Clay-Confined Cultured Bacterial Genomes."
doc_type: "short"
full_text: "sources/clay_confined_subsurface__REPORT.md"
---
# Self-Sufficiency, Anaerobic Toolkit, and Cultivation Bias in Clay-Confined Cultured Bacterial Genomes

This report asked whether cultured bacterial genomes from clay-confined deep subsurface settings in the KBase Data Lakehouse show an anaerobic toolkit and biosynthetic self-sufficiency, and whether cultivation biases the picture. Its main answers: the deep cohort is enriched for sulfate-reduction (SR) markers, a cohort-level toolkit signal is largely a Bacillota_B lineage effect, and there is no self-sufficiency signal. The iron-reduction (IR) analysis was withdrawn after a correction. The evidence is a small, power-limited cohort (9 deep genomes), so it is modest. The report also proposes follow-up work that adds uncultivated deep-subsurface genomes. [src: clay_confined_subsurface]

## Key Findings

### Correction: the iron-reduction analysis is withdrawn

The report's correction notice withdraws its original shallow-versus-deep iron-reduction comparison, because the markers were misidentified. The KEGG orthologs (KOs) K07811, K17324 and K17323 are TMAO reductase and two glycerol ABC (ATP-binding cassette) transporter components, not iron-reduction genes. KEGG has no canonical KO for Geobacter omcS or the Shewanella mtr multi-heme outer-surface cytochromes, so the original analysis substituted unrelated genes. The report cites sister-project NB04 as independently flagging the same problem for niche genes such as omcS, mtrCAB and MGE-borne resistance cassettes. [src: clay_confined_subsurface] See [[concepts/reliability-of-kegg-ortholog-markers-for-multi-heme-cytochrome-iron-reduction]].

The corrected analysis uses a triple-signal multi-heme cytochrome detector: PFAM PF02085, PFAM PF22678, and at least 4 CXXCH heme-binding motifs. The original "shallow >> deep" pattern reverses. Deep is slightly higher than shallow, and no cohort comparison is significant (all Fisher p ≥ 0.46). [src: clay_confined_subsurface]

| Cohort | n | Original IR-marker rate | Corrected multi-heme rate |
|---|---|---|---|
| anchor_deep | 9 | 11.1% | 55.6% [src: clay_confined_subsurface] |
| anchor_shallow | 30 | 50.0% | 40.0% [src: clay_confined_subsurface] |
| soil_baseline | 149 | 20.1% | 40.9% [src: clay_confined_subsurface] |

The narrative that the Lakehouse clay cohort diverges from the Mitzscherling rock-attached community because shallow clay is IR-rich is withdrawn. The earlier 3.7-fold shallow IR enrichment versus soil (p=0.0025) is invalidated by the same correction. The SR-side finding stands, because the SR markers K11180, K11181, K00394, K00395 and K00958 were correctly identified. The porewater-bias headline therefore holds through SR alone. The rock-attached-versus-porewater dichotomy is only half supported. [src: clay_confined_subsurface]

### Sulfate reduction and cultivation bias

The deep clay cohort has 9 genomes: 8 from Mont Terri Opalinus boreholes and 1 from a bentonite formation. It is enriched for SR markers (5/9 = 56%). Five of the nine deep genomes carry the dissimilatory sulfate-reduction module (Sat, AprAB, DsrAB). Seven carry group 1 [NiFe]-hydrogenase markers, including direct hits on the BRH-c8a and Desulfosporosinus lineages. [src: clay_confined_subsurface]

The Mitzscherling et al. (2023) rock-attached null has SRB ~0.2% and IRB ~7% of the community. Mitzscherling reported a rock-attached profile with SRB <0.2% and IRB 4.3–10.2%, dominated by Geobacter and Geothrix. Against that null the SR enrichment has binomial p = 4.0×10⁻¹², with 5 observed versus 0.018 expected of 9 (n=9). The IR depletion test against the same null is not significant: n=9, observed 1, expected 0.63, p=0.87. The notebook `06_h3_porewater_bias.ipynb` applies these binomial tests and pairwise cohort Fisher tests on SR versus IR. [src: clay_confined_subsurface]

Pairwise Fisher comparisons of SR_complete across cohorts: anchor_deep versus anchor_shallow gives OR=∞, p=2×10⁻⁴; anchor_deep versus soil_baseline gives OR=33.8, p=5×10⁻⁵; anchor_shallow versus soil_baseline gives OR=0.0, p=0.59, which is not significant. The shallow-clay cohort is n=30 from Coalvale, Cerrado and agricultural soils. [src: clay_confined_subsurface]

The H3 marker-class breakdown labeled CheckM-filtered gives these counts of genomes:

| Cohort | IR_only | SR_only | both | neither |
|---|---|---|---|---|
| anchor_deep | 1 [src: clay_confined_subsurface] | 5 [src: clay_confined_subsurface] | 0 [src: clay_confined_subsurface] | 3 [src: clay_confined_subsurface] |
| anchor_shallow | 15 [src: clay_confined_subsurface] | 0 [src: clay_confined_subsurface] | 0 [src: clay_confined_subsurface] | 15 [src: clay_confined_subsurface] |
| soil_baseline | 29 [src: clay_confined_subsurface] | 4 [src: clay_confined_subsurface] | 1 [src: clay_confined_subsurface] | 106 [src: clay_confined_subsurface] |

These IR_only counts use the original IR markers, which the report later withdrew. [src: clay_confined_subsurface]

The report describes Bagnoud's porewater-cultured Mont Terri organisms as SR-rich and Mitzscherling's rock-attached communities as IR-rich. Bagnoud's Opalinus food web had Desulfobulbaceae c16a expressing the complete Wood–Ljungdahl pathway, group 1 [NiFe]-hydrogenase and Sat–AprAB–DsrAB, with three MAGs recurring across seven boreholes. Bagnoud (2016) reported protein-level expression of the toolkit modules. The report interprets H3 as directly replicating that porewater paradigm at population-genome level. All 8 Opalinus genomes are from the BRC-3 / BIC-A1 boreholes. The report reads the Desulfosporosinus and BRH-c8a lineage match to Bagnoud's three MAGs as cross-platform validation of indigeneity. It also interprets H3 as diverging from the rock-attached profile, and says this divergence shows what cultivation-accessible cohorts miss, because the Lakehouse has no genomes from rock-attached MAGs at Mont Terri. See [[concepts/cultivation-bias-toward-porewater-versus-rock-attached-subsurface-communities]]. Given the IR correction, only the SR half of this argument stands. [src: clay_confined_subsurface]

The report claims this is the first quantitative test of the porewater-versus-rock-attached dichotomy in cultured pangenome data. It says the dichotomy, described by Bagnoud and Mitzscherling at the in-situ community level, is preserved at genome-content level among cultured isolates, and that the cohort sits on the porewater side. That "unambiguous" reading predates the IR withdrawal and rests on SR alone. [src: clay_confined_subsurface]

### Anaerobic toolkit and the Bacillota_B confound

Deep clay isolates carry the Wood–Ljungdahl (WL), group 1 [NiFe]-hydrogenase and SR toolkit at higher rates than soil or shallow clay. Mean toolkit scores are 1.89 versus 0.39 versus 0.03 of 3 modules. Per-marker tests of deep clay versus soil baseline used Fisher's exact test with Benjamini–Hochberg false discovery rate (BH-FDR) adjustment. They are highly significant after adjustment: WL has OR=10.4 and p_BH=0.004, [NiFe]-hydrogenase has OR=10.5 and p_BH=0.004, and SR has OR=33.8. The SR p_BH is given as 2×10⁻⁴ in the summary statement and as 2.5×10⁻⁴ in the later table. [src: clay_confined_subsurface] The report states both values for the same result.

| Marker | Deep (of 9) | Soil baseline (of 140) | OR | p_BH |
|---|---|---|---|---|
| WL_complete | 5 | 15 | 10.4 | 0.004 [src: clay_confined_subsurface] |
| NiFe_complete | 7 | 35 | 10.5 | 0.004 [src: clay_confined_subsurface] |
| SR_complete | 5 | 5 | 33.8 | 2.5×10⁻⁴ [src: clay_confined_subsurface] |
| IR_complete | 1 | 30 | 0.46 | 0.69 [src: clay_confined_subsurface] |
| Nif_complete | 4 | 18 | 5.4 | 0.035 [src: clay_confined_subsurface] |

The IR_complete row uses the original, now-withdrawn IR markers. [src: clay_confined_subsurface]

A within-phylum control reveals a phylogenetic confound. Bacillota_B contains Desulfosporosinus, BRH-c4a and BRH-c8a, the lineages that dominate the deep anchor cohort. Bacillota_B carries WL and [NiFe]-hydrogenase at high background rates in soil, with a toolkit mean of 1.65. Within Bacillota_B, WL (5/5 vs 15/19, OR=∞, p=0.54, BH-adjusted p=1.0) and NiFe (5/5 vs 14/19, OR=∞, p=0.54, BH-adjusted p=1.0) do not differ significantly. Only SR (dsrAB-aprAB-sat) survives: 5/5 deep versus 4/19 baseline Bacillota_B (OR=∞, p=0.003, BH-adjusted p=0.044). The report calls the 5/5 SR enrichment striking, but cautions that the "n=5 vs 19" structure may hide granularity, because Desulfosporosinus, BRH-c8a and BRH-c4a may differ in which non-SR features they carry. It suggests a genus-level within-Bacillota_B pangenome analysis to surface the deep-clay-specific accessory genome. The report describes the cohort-level toolkit enrichment (1.89 vs 0.39) as real but mostly Bacillota_B-driven, with only SR enriched within phylum (5/5 vs 4/19, p_BH=0.04). It interprets the cohort-level depth signal as oversampling of toolkit-carrying Desulfotomaculales and Desulfitobacteriales in clay-confined habitats, not a habitat-specific toolkit. It says that at genome-content level the pattern is a phylum-level signature picked up by habitat sampling, not an in-situ adaptation beyond what phylum congeners encode. The within-phylum decomposition matches the Beaver & Neufeld (2024) prediction that Bacillota dominate deeper isolated fluids partly because they favor the Wood–Ljungdahl pathway and form spores. The report warns that phylum control changes which subsurface comparative-genomics signals survive. [src: clay_confined_subsurface] See [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]].

### Self-sufficiency: no positive signal

The report tests the Beaver & Neufeld (2024) synthesis, which proposes biosynthetic self-sufficiency as the canonical deep-subsurface adaptation, exemplified by Ca. Desulforudis audaxviator. Deep clay shows no excess of GapMind amino-acid pathway completeness. Tests were two-sided Mann–Whitney U with Cohen's d. [src: clay_confined_subsurface]

| Comparison | Filter | n_a / n_b | Mean a / b | d | p |
|---|---|---|---|---|---|
| deep vs baseline | unfiltered | 9 / 150 | 16.22 / 16.66 | −0.17 | 0.153 [src: clay_confined_subsurface] |
| shallow vs baseline | unfiltered | 30 / 150 | 17.87 / 16.66 | +0.52 | 0.006 [src: clay_confined_subsurface] |
| deep vs baseline | CheckM≥80 | 6 / 137 | 15.50 / 17.14 | −0.84 | 0.009 [src: clay_confined_subsurface] |
| shallow vs baseline | CheckM≥80 | 30 / 137 | 17.87 / 17.14 | +0.43 | 0.029 [src: clay_confined_subsurface] |
| deep vs baseline | within Bacillota_B | 4 / 19 | 16.50 / 16.79 | −0.13 | 0.073 [src: clay_confined_subsurface] |

Deep clay is lower than baseline after CheckM filtering (≥80% complete, ≤5% contamination). The shallow cohort's higher completeness is attributed, as "almost certainly", to cultivation-quality selection among agricultural isolates. The H1 negative result is consistent with prior critiques of streamlining or self-sufficiency as universal subsurface adaptations. Props et al. 2019 documents expansion and positive selection in oligotrophic engineered cooling water, and Cortez et al. 2022 shows streamlining is acidophile-specific. The report asserts the self-sufficiency archetype is real for uncultivated MAG/SAG-recovered lineages such as Ca. Desulforudis audaxviator (Becraft 2021) but does not propagate to the cultivable cohort the Lakehouse captures. [src: clay_confined_subsurface] See [[concepts/biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation]].

## Data and Methods

The cohort was built from kbase_ke_pangenome.ncbi_env using clay-related isolation_source and env_* keywords. It was joined to the pangenome via genome.ncbi_biosample_id. The report uses the kbase_ke_pangenome collection for cohort assembly, per-genome cluster mapping, KEGG/PFAM marker annotations and amino-acid pathway completeness. The quality filter was CheckM ≥80% / ≤5%. [src: clay_confined_subsurface] Cohort sizes before and after filtering:

- anchor_deep went from 9 to 6: Mont Terri Opalinus borehole 8 (BRC-3 and BIC-A1) and bentonite formation 1. [src: clay_confined_subsurface]
- anchor_shallow stayed at 30: Coalvale silty clay 8, Cerrado clay 1 and agricultural clay 21. [src: clay_confined_subsurface]
- soil_baseline went from 150 to 137. It is phylum-stratified soil/sediment with no clay mention: Pseudomonadota 50, Bacillota 40, Bacillota_B 20, Bacteroidota 20 and Actinomycetota 20. [src: clay_confined_subsurface]

Cohort toolkit values were: anchor_deep n=9, WL=0.556, NiFe=0.778, SR=0.556, mean 1.889; anchor_shallow n=30, WL=0.000, NiFe=0.033, SR=0.000, mean 0.033; soil_baseline n=140, WL=0.107, NiFe=0.250, SR=0.036, mean 0.393. [src: clay_confined_subsurface]

The deep genera include lineages Bagnoud (2016) identified as recurrent across 7 Mont Terri boreholes: Desulfosporosinus (×2), BRH-c8a (×2), BRH-c4a, Lutibacter, BRH-c54, Roseovarius and Stenotrophomonas. Stenotrophomonas is the bentonite isolate. BRH-c8a is Peptococcaceae c8a in Bagnoud's nomenclature, and BRH-c4a is Desulfotomaculales. Lutibacter and BRH-c54 are Bacteroidota, and Roseovarius is Rhodobacterales. [src: clay_confined_subsurface]

## Caveats and Open Work

- The IR analysis is withdrawn. The corrected multi-heme detector shows no significant cohort differences. [src: clay_confined_subsurface]
- H3 compartment results were robust to two stricter compartment definitions in sensitivity testing. [src: clay_confined_subsurface]
- The deep anchor cohort (n=9) is power-limited, and only large effects (Cohen's d > 0.7) are reliably detectable in unfiltered comparisons. [src: clay_confined_subsurface]
- Marginal p-values, such as the H1 within-Bacillota_B p=0.07, are treated as descriptive. [src: clay_confined_subsurface]
- The cohort is cultured-only, so conclusions apply to cultivable porewater-cultured deep-clay isolates, not the full Mont Terri / bentonite community. [src: clay_confined_subsurface] CPR / DPANN episymbionts and rock-attached Geobacter / Geothrix lineages are essentially absent. [src: clay_confined_subsurface] The report says MAG-augmented work is necessary to test whether the genuine clay-confined community matches literature predictions. [src: clay_confined_subsurface]
- The compartment field is keyword-inferred from isolation_source strings, and some bentonite or "rock" entries could be porewater or rock-attached. [src: clay_confined_subsurface]
- The self-sufficiency result is read as absence of extreme self-sufficient lineages from the cultured cohort. Those lineages are characteristically uncultivated MAGs (metagenome-assembled genomes) or single-cell genomes. The negative result does not contradict the synthesis in principle. [src: clay_confined_subsurface]
- The 18-pathway GapMind universe has a ceiling, because most cultured organisms reach 17–18/18 regardless of habitat. [src: clay_confined_subsurface] The report proposes a finer metric, such as presence of all standard amino-acid biosynthesis EC (Enzyme Commission) numbers in eggNOG, as a sensitivity check. [src: clay_confined_subsurface]
- eggNOG annotations propagate within ≥90% AAI clusters, so strain-level marker variants, such as a single non-functional dsrA in an otherwise complete operon, may be missed. [src: clay_confined_subsurface]
- Within Bacillota_B, deep-clay GapMind completeness is not significantly different from baseline (16.5 vs 16.8, p=0.07, d=−0.13). The unfiltered deep comparison is also non-significant (16.2/18 vs 16.7/18, p=0.15, d=−0.17). [src: clay_confined_subsurface]
- The Bacillota_B within-phylum comparisons rest on very few deep genomes (5 and 4). [src: clay_confined_subsurface]

### Next analyses the report proposes

- The strongest next step it names is to ingest deep-subsurface MAGs from Mont Terri, Olkiluoto, MX-80 bentonite and Oak Ridge into the pangenome, then re-run the H1/H2/H3 framework with the expanded cohort. This would test whether the self-sufficiency signal (H1) emerges once rock-attached and uncultivated lineages are present. [src: clay_confined_subsurface]
- An exploratory within-Mont-Terri comparison of the BRC-3 porewater and BIC-A1 borehole sub-cohorts, with 5 + 3 genomes per borehole, could test whether the Bagnoud-paradigm SR-rich pattern is borehole-specific or site-wide. [src: clay_confined_subsurface]
- Granite-hosted (Olkiluoto), basalt-hosted (Oak Ridge) and salt-cavern subsurface cohorts in the KBase Data Lakehouse or future ingests could be tested with the same SR/IR marker framework. [src: clay_confined_subsurface]
- For Lakehouse Opalinus genomes that match Bagnoud's MAGs by average nucleotide identity (ANI), a future project could ask whether the observed gene presence corresponds to expression-validated activity. [src: clay_confined_subsurface]
- The report proposes comparing cohort SR/IR marker rates with published rock-attached frequencies as a p-valued cultivation-bias diagnostic for future cohorts. [src: clay_confined_subsurface]

## Slots Into

- [[concepts/cultivation-bias-toward-porewater-versus-rock-attached-subsurface-communities]]: all 8 Opalinus genomes come from borehole sources, and SR enrichment against the rock-attached null is a porewater diagnostic. [src: clay_confined_subsurface]
- [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]]: WL and NiFe track Bacillota_B, and only SR survives the within-phylum control. [src: clay_confined_subsurface]
- [[concepts/biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation]]: no self-sufficiency signal in deep clay genomes. [src: clay_confined_subsurface]
- [[concepts/iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities]]: the SR side stands and the IR side is withdrawn. [src: clay_confined_subsurface]
- [[concepts/reliability-of-kegg-ortholog-markers-for-multi-heme-cytochrome-iron-reduction]]: misidentified KOs drove the original IR result. [src: clay_confined_subsurface]
