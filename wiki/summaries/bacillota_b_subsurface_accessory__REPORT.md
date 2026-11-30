---
type: "Summary"
description: "Summary of the project Subsurface Bacillota_B Specialization — What Distinguishes Deep-Clay Lineages from Soil Congeners?."
doc_type: "short"
full_text: "sources/bacillota_b_subsurface_accessory__REPORT.md"
---
# Subsurface Bacillota_B Specialization — What Distinguishes Deep-Clay Lineages from Soil Congeners?

This report asks what distinguishes deep-clay Bacillota_B genomes from soil-baseline Bacillota_B. It also re-checks an earlier clay project's iron-reduction (IR) result. It finds a large enriched gene set. It finds genome expansion rather than streamlining. It also finds a marker error that removes the earlier IR pattern. The comparisons use 10 anchor genomes against 62 baseline genomes. The report's Fisher's exact tests are adequate for large effects, and it says marginal effects need descriptive treatment. Its size comparisons use Wilcoxon and Cohen's d. The anchor is small and genus-clumped, so the report proposes per-genus and cross-phylum follow-ups. [src: bacillota_b_subsurface_accessory]

## Key Findings

### Accessory gene content: 547 enriched ortholog groups

Deep-clay Bacillota_B carries many enriched ortholog groups (OGs). A per-OG Fisher's exact test covered 14,109 Firmicutes-level eggNOG OGs, with anchor n=10 and baseline n=62. It used Benjamini-Hochberg false discovery rate (BH-FDR) correction, q<0.05, fold-difference≥3 and ≥3 positive anchor genomes. It found 547 enriched OGs. The same test left 27 OGs depleted in the anchor. The top hits had OR=∞, with 7–10 anchor genomes positive versus 0 baseline genomes. The report calls the 547 far above the H1 prediction of ≥10 and strongly supportive of H1. It presents the 547 annotated OGs as a concrete target list for future biochemistry, fitness-screen and cultivation work. [src: bacillota_b_subsurface_accessory]

Enriched OGs were assigned to pre-registered categories by keyword scanning of eggNOG and bakta annotations. [src: bacillota_b_subsurface_accessory] The counts were:

| Category | Enriched OGs |
|---|---|
| anaerobic respiration | 42 [src: bacillota_b_subsurface_accessory] |
| sporulation revival | 24 [src: bacillota_b_subsurface_accessory] |
| mineral attachment / EPS | 12 [src: bacillota_b_subsurface_accessory] |
| anaerobic regulators | 4 [src: bacillota_b_subsurface_accessory] |
| osmoadaptation | 3 [src: bacillota_b_subsurface_accessory] |
| other / unannotated | 462 [src: bacillota_b_subsurface_accessory] |

The keyword scan undercounts anaerobic signals. The report says the "other" bucket is misleading, because anaerobic-niche signals are encoded in gene-family or domain names rather than in the pre-registered keywords. The 462-OG bucket contains substantial anaerobic-respiration and electron-transfer signal that the scanner missed. Manual inspection of the top 15 OGs by p_BH found more anaerobic-respiration and electron-transfer hits. Missed signals include COG1977 molybdopterin, DsrEFH and 2-oxoglutarate ferredoxin oxidoreductase. [src: bacillota_b_subsurface_accessory]

- COG1977 (Mo-molybdopterin cofactor metabolic process, EC 2.8.1.12) occurred in 10/10 anchor genomes versus 11/62 baseline genomes. [src: bacillota_b_subsurface_accessory] The report notes that molybdopterin is a cofactor for nitrate reductase, formate dehydrogenase and DMSO reductase. [src: bacillota_b_subsurface_accessory] It reads 100% anchor recovery as a strong subsurface-niche signal. [src: bacillota_b_subsurface_accessory]
- OG 1UIFM, the DsrE/DsrF/DsrH-like family, occurred in 7/10 anchor genomes versus 0/62 baseline genomes. [src: bacillota_b_subsurface_accessory] The report describes DsrEFH as an intracellular sulfite-handling complex coupled to dissimilatory sulfite reductase. It says this extends the clay project's sulfate-reduction (SR) finding to a tighter dsr-pathway component. [src: bacillota_b_subsurface_accessory]
- OG 1VFGN (4Fe-4S dicluster, EC 1.2.7.3, 2-oxoglutarate:ferredoxin oxidoreductase) occurred in 8/10 anchor genomes versus 4/62 baseline genomes. [src: bacillota_b_subsurface_accessory]
- OG 1V0WU (KEGG K08177, a Major Facilitator Superfamily transporter) occurred in 9/10 anchor genomes versus 5/62 baseline genomes. The report calls it likely an osmoprotectant or solute uptake transporter. [src: bacillota_b_subsurface_accessory]

The report estimates that, after manual reclassification of the "other" bucket, the H1-relevant total is closer to 80–100 of 547. This estimate is the report's own. The keyword scanner counted 42. [src: bacillota_b_subsurface_accessory] See [[concepts/limits-of-keyword-and-marker-based-functional-annotation]].

The report reads its enriched categories (anaerobic respiration, regulators, sporulation) as matching the gene-content snapshot of Beller 2012 *Pelosinus* HCF1 at population scale. It describes that organism as a subsurface aquifer Firmicute with 2 [NiFe] + 4 [FeFe] hydrogenases, dissimilatory N-oxide reductase, Cr/Fe reductase and the methylmalonyl-CoA pathway. It also reads the sporulation-revival hits as replicating Vandieken 2017's description of Baltic Sea subsurface Desulfosporosinus as spore-forming with broad respiratory versatility. The anchor cohort includes 3 Desulfosporosinus genomes that contributed to the sporulation-OG signal. [src: bacillota_b_subsurface_accessory]

### Genome size: expansion, not streamlining

Deep-clay Bacillota_B genomes are significantly larger than soil-baseline genomes. The mean size difference is 35%, with ~25% more eggNOG OGs per genome. H2 is therefore rejected, in the opposite direction. All four size/OG-count metrics showed the anchor significantly larger (p ≤ 0.025), with Cohen's d ≥ +1.30. The report rejects the prediction of a smaller anchor because the result went the opposite way. The report states that anchor genomes are ~1 Mbp larger than baseline. [src: bacillota_b_subsurface_accessory]

| Metric | Anchor (n=10) | Baseline (n=62) | Cohen's d | Mann–Whitney p |
|---|---|---|---|---|
| genome size (bp) | 4,110,038 [src: bacillota_b_subsurface_accessory] | 3,046,124 [src: bacillota_b_subsurface_accessory] | +1.39 [src: bacillota_b_subsurface_accessory] | 0.025 [src: bacillota_b_subsurface_accessory] |
| genome size, CheckM-rescaled | 4,323,230 [src: bacillota_b_subsurface_accessory] | 3,233,715 [src: bacillota_b_subsurface_accessory] | +1.37 [src: bacillota_b_subsurface_accessory] | 0.013 [src: bacillota_b_subsurface_accessory] |
| eggNOG OGs | 2,630 [src: bacillota_b_subsurface_accessory] | 2,106 [src: bacillota_b_subsurface_accessory] | +1.30 [src: bacillota_b_subsurface_accessory] | 0.022 [src: bacillota_b_subsurface_accessory] |
| eggNOG OGs, CheckM-rescaled | 2,771 [src: bacillota_b_subsurface_accessory] | 2,233 [src: bacillota_b_subsurface_accessory] | +1.32 [src: bacillota_b_subsurface_accessory] | 0.009 [src: bacillota_b_subsurface_accessory] |
| GC % | 48.84 [src: bacillota_b_subsurface_accessory] | 47.76 [src: bacillota_b_subsurface_accessory] | +0.21 [src: bacillota_b_subsurface_accessory] | 0.44 [src: bacillota_b_subsurface_accessory] |
| CheckM completeness | 94.7% [src: bacillota_b_subsurface_accessory] | 94.3% [src: bacillota_b_subsurface_accessory] | +0.08 [src: bacillota_b_subsurface_accessory] | 0.93 [src: bacillota_b_subsurface_accessory] |

GC content did not differ significantly. Completeness was effectively identical between cohorts. The report concludes that the size difference cannot be a MAG-quality artefact. It says deep-clay Bacillota_B encode ~1 Mbp more genetic material at the same quality-control level. [src: bacillota_b_subsurface_accessory]

The report contrasts this with Tian et al. (2020)'s streamlining finding, which was specific to Patescibacteria/CPR (candidate phyla radiation) with ≤1 Mbp genomes and an episymbiotic lifestyle. It notes that H2 appears to contradict Tian 2020 at first glance, but Tian's finding was explicit to CPR and Tian notes that non-CPR phyla retain larger genomes. It reads its result as consistent with Tian's framing: streamlining is CPR-specific, and cultivable subsurface Firmicutes show the opposite pattern. It interprets deep-clay specialization in cultivable, free-living anaerobic Bacillota_B as correlating with gene-content expansion. It considers this consistent with Beaver & Neufeld (2024)'s self-sufficiency hypothesis. It also considers it consistent with Becraft et al. (2021)'s self-sufficient Ca. Desulforudis audaxviator genome. That genome retains full N-fixation, amino-acid biosynthesis and C-fixation without streamlining. Becraft 2021 (PMC8443664) says the assembled genome suggested complete self-sufficiency, with all genes for carbon and nitrogen fixation and all amino acid biosynthesis pathways. The report reads ~25% more orthogroups as consistent with a self-sufficiency adaptation, extending a single-lineage finding to a within-phylum comparison. It presents this as a statistically supported refutation of "subsurface = streamlining" within cultivable Firmicutes, with gene-content expansion as the signal. The genome GB_GCA_020725505.1 is in the anchor cohort. [src: bacillota_b_subsurface_accessory] See [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]].

### Correction of the clay project's iron-reduction markers

The report states that the clay project used K07811, K17324 and K17323 as IR markers. These KEGG orthologs (KOs) actually encode TMAO reductase (threshold 1336.87), glycerol ABC (ATP-binding cassette) ATP-binding protein (threshold 363.93) and glycerol ABC permease (threshold 318.27). KEGG has no canonical KO for Geobacter omcS or the Shewanella mtr multi-heme outer-surface cytochromes. The report identifies the correction as a real bug fix in PR #231. Corrected rates are saved for a separate correction commit on the clay project's branch. [src: bacillota_b_subsurface_accessory]

The report characterizes the clay project's IR-side H3 finding as artefactual while saying the SR-side stands. It proposes a correction notebook and a REPORT.md amendment to clay_confined_subsurface. [src: bacillota_b_subsurface_accessory]

The report attributes the clay project's "Mitzscherling rock-attached signature in shallow clay" to mismatched gene IDs combined with an eggNOG-mapper threshold that filters sequence similarity, not KO biological identity. [src: bacillota_b_subsurface_accessory]

The corrected detector scores a genome positive if any of three signals is present: PFAM PF02085 (Cytochrom_CIII), PFAM PF22678 (Cytochrom_c_NrfB-like), or a CXXCH heme-binding motif count ≥4. It was applied to the clay project cohort in the 06_clay_h3_correction notebook. Multi-heme cytochrome PFAMs are sparse in Bacillota_B, with only ~6 clusters total across all four PFAMs. CXXCH motif counting carried most of the IR signal, which is why corrected IR rates (40–56%) are far higher than PFAM-only detection would yield. PF14537 (Cytochrom_NNT) has 0 hits and 0 clusters; the report confirms it is silently absent, the documented plant_microbiome_ecotypes pitfall. [src: bacillota_b_subsurface_accessory] See [[entities/multi-heme-cytochrome-detector]] and [[concepts/reliability-of-kegg-ortholog-markers-for-multi-heme-cytochrome-iron-reduction]].

| Clay-project cohort | n | Original (wrong-KO) IR rate | Corrected IR rate |
|---|---|---|---|
| anchor_deep (Mont Terri Opalinus + bentonite) | 9 | 11.1% (1/9) [src: bacillota_b_subsurface_accessory] | 55.6% (5/9) [src: bacillota_b_subsurface_accessory] |
| anchor_shallow (Coalvale + Cerrado + agricultural) | 30 | 50.0% (15/30) [src: bacillota_b_subsurface_accessory] | 40.0% (12/30) [src: bacillota_b_subsurface_accessory] |
| soil_baseline | 149 | 20.1% (30/149) [src: bacillota_b_subsurface_accessory] | 40.9% (61/149) [src: bacillota_b_subsurface_accessory] |

After correction, no pairwise Fisher comparison is significant (all p ≥ 0.46). Deep versus shallow gave OR=1.88 (odds ratio) with p=0.46. Deep versus baseline gave OR=1.80, p=0.49. Shallow versus baseline gave OR=0.96, p=1.0. The original shallow-greater-than-deep pattern (the "Mitzscherling rock-attached IR-rich" reading) disappears. The IR comparison loses statistical significance entirely. [src: bacillota_b_subsurface_accessory]

The SR-side result stands. The deep cohort had 5/9 SR-positive genomes versus the Mitzscherling rock-attached null of 0.2% (binomial p=4×10⁻¹²). The SR markers K11180, K11181, K00394, K00395 and K00958 were correctly identified. The porewater-bias headline therefore holds through SR alone. The rock-attached versus porewater framing is unsupported on the corrected IR side. The report adds that its correction does not settle whether the original porewater-pattern narrative is fully recovered or partially undercut: the SR side is robust and the IR-side narrative loses force. [src: bacillota_b_subsurface_accessory] See [[concepts/iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities]].

## Claimed Contributions

The report claims the first quantitative gene-cluster-level characterization of subsurface Bacillota_B specialization, going beyond the clay project's curated marker dictionary to the full KBase Data Lakehouse pangenome accessory genome. It also proposes triple-signal multi-heme cytochrome detection (curated PFAMs PF02085 and PF22678 plus CXXCH motif counting on gene_cluster.faa_sequence) as a reusable method when KEGG KO assignment is unreliable. It says the pattern applies across the pangenome whenever iron-reduction or extracellular-electron-transfer questions arise. [src: bacillota_b_subsurface_accessory]

## Data and Methods

The deep-clay anchor has 10 genomes. Five come from the Mont Terri Opalinus borehole (Desulfosporosinus, BRH-c8a×2, BRH-c4a and one metagenomic Desulfosporosinus). Three are Mont Terri rock-porewater MAGs (metagenome assembled genomes). Two come from the Russian Beyelii Yar borehole: Ca. Desulforudis audaxviator and Ch130 Thermacetogeniaceae. BacDive expansion (kescience_bacdive isolation and taxonomy) yielded zero additional Bacillota_B in this run. The anchor came almost entirely from ncbi_env keyword search. [src: bacillota_b_subsurface_accessory]

The baseline has 62 phylum-matched soil/sediment genomes: Syntrophomonadales 29, Desulfitobacteriales 16, Moorellales 6, Thermacetogeniales 4, Ammonifexales 2, Carboxydocellales 2, Desulfotomaculales 1, Heliobacteriales 1 and Thermincolales 1. [src: bacillota_b_subsurface_accessory]

Within Bacillota_B, the pangenome holds 334 genomes in total. The report notes this is much smaller than the v1.1 plan's estimate of 6,700. Within Bacillota_B, PFAM hit counts were: PF02085.21 (Cytochrom_CIII) 4 hits in 4 clusters, and PF00034.26 (Cytochrom_C), PF13442.11 (Cytochrome_CBB3) and PF22678.1 (Cytochrom_c_NrfB-like) 1 hit in 1 cluster each. [src: bacillota_b_subsurface_accessory]

The analysis uses the kbase_ke_pangenome collection for the Bacillota_B universe, cohort metadata, per-cluster annotations and protein sequences for the CXXCH scan. Tables used were gtdb_taxonomy_r214v1, genome, gtdb_metadata, ncbi_env, gene, gene_genecluster_junction, gene_cluster, eggnog_mapper_annotations, bakta_pfam_domains and bakta_annotations. Orthology is hierarchical: Firmicutes-level eggNOG OGs (tax 1239) where present, falling back to Bacteria/root. [src: bacillota_b_subsurface_accessory]

Output tables, with row counts as the report gives them:

| File | Rows | Content |
|---|---|---|
| bacillota_b_universe.tsv | 314 | all Bacillota_B genomes with QC and isolation metadata [src: bacillota_b_subsurface_accessory] |
| cohort_assignments.tsv | 124 | anchor_deep_clay 10, soil_baseline 62, anchor_other_clay, unclassified [src: bacillota_b_subsurface_accessory] |
| cohort_summary.tsv | 13 | cohort × tax_order breakdown [src: bacillota_b_subsurface_accessory] |
| ir_pfam_availability.tsv | 4 | NB01 gate: PFAM hit counts for IR-detection PFAMs [src: bacillota_b_subsurface_accessory] |
| cohort_og_presence.parquet | 156,850 | per-genome × OG presence, 14,109 unique OGs [src: bacillota_b_subsurface_accessory] |
| og_enrichment.tsv | 547 | anchor-enriched OGs (q<0.05, fold≥3, n_anchor≥3) [src: bacillota_b_subsurface_accessory] |
| og_depletion.tsv | 27 | anchor-depleted OGs [src: bacillota_b_subsurface_accessory] |
| og_per_test.parquet | 14,109 | full per-OG Fisher results [src: bacillota_b_subsurface_accessory] |
| enriched_ogs_annotated.tsv | 547 | NB04 annotation (eggNOG, bakta, pre-registered category) [src: bacillota_b_subsurface_accessory] |
| h2_compactness.tsv | 6 | Wilcoxon and Cohen's d on size, OG count, GC, CheckM [src: bacillota_b_subsurface_accessory] |
| clay_h3_ir_corrected.tsv | 211 | per-genome corrected multi-heme cytochrome score, clay project's full cohort [src: bacillota_b_subsurface_accessory] |
| clay_h3_ir_corrected_fisher.tsv | 3 | pairwise Fisher on corrected rates [src: bacillota_b_subsurface_accessory] |
| clay_h3_ir_orig_vs_corrected.tsv | 5 | cohort-level original vs corrected IR rates, the headline correction table [src: bacillota_b_subsurface_accessory] |

The notebooks run in order: cohort assembly with the IR PFAM gate, OG presence matrix, per-OG Fisher tests with BH-FDR, OG annotation with the keyword scan, and the H2 Wilcoxon and Cohen's d analysis. A final notebook, 07_synthesis, generates the 4-panel summary figure. [src: bacillota_b_subsurface_accessory]

## Caveats and Open Work

- The enrichment test compared 10 anchor genomes with 62 baseline genomes. [src: bacillota_b_subsurface_accessory] Fisher's exact is adequate for large effects, and the report considers the 547 enriched OGs robust. Marginal effects with anchor counts of 3–5 should be treated descriptively, not inferentially. [src: bacillota_b_subsurface_accessory]
- The 10-genome anchor is genus-clumped: 3 BRH-c8a, 2 BRH-c4a, 2 Desulfosporosinus, Desulforudis, Ch130 and 1 other. [src: bacillota_b_subsurface_accessory]
- Genus-level phylogenetic confounding is partly mitigated, not eliminated, because the cohort spans four orders: Desulfotomaculales, Desulfitobacteriales, Ammonifexales and Thermacetogeniales. [src: bacillota_b_subsurface_accessory]
- The anchor is borehole/porewater-dominated by construction, so the comparison cannot test whether rock-attached Bacillota_B differ in gene content. [src: bacillota_b_subsurface_accessory]
- Some enriched OGs sit at the coarse root level. eggNOG has no Bacillota_B-specific tier because Bacillota_B is GTDB-defined while eggNOG uses NCBI taxonomy. [src: bacillota_b_subsurface_accessory]
- The keyword-based category counts miss anaerobic function. The 80–100 of 547 figure is a manual estimate. [src: bacillota_b_subsurface_accessory]
- The clay-project IR correction leaves no significant cohort comparison. The corrected deep cohort has 9 genomes. [src: bacillota_b_subsurface_accessory]
- The Phase 1 IR correction is robust for the multi-heme cytochrome signal. [src: bacillota_b_subsurface_accessory]

Next analyses the report proposes:

- A per-genus H1 analysis would separate genus-specific lineage-marker noise from enriched OGs recurrent across several subsurface-specialist genera, the genuine deep-clay signature. [src: bacillota_b_subsurface_accessory] With n=10 anchor this is at the limit of statistical resolution. More clay-isolated Bacillota_B from BacDive linkage, or future KBase Data Lakehouse pangenome ingests, would improve power. [src: bacillota_b_subsurface_accessory]
- Ask where the extra DNA goes: mobile-element-borne accessory operons (citing the Goff 2024 ORFRC mobilome paper), sporulation regulons or anaerobic-respiration accessories. A COG / KEGG-pathway breakdown of the extra gene fraction would localize the expansion functionally. [src: bacillota_b_subsurface_accessory]
- An LLM-based pass over the eggNOG Description and bakta product text would surface the missed anaerobic-niche signal in the 462-OG "other" bucket for accurate counting per category. [src: bacillota_b_subsurface_accessory]
- Retargeting the NB01–04 pipeline to within-Bacteroidota, within-Pseudomonadota and within-Acidobacteriota deep-clay versus soil comparisons. Each would test whether the H1 functional-category signal generalizes or is Bacillota_B-specific. [src: bacillota_b_subsurface_accessory]

Notebooks cited for this work: 03_og_enrichment, 04_og_annotation, 05_h2_compactness and 06_clay_h3_correction. [src: bacillota_b_subsurface_accessory]

## Slots Into

- [[concepts/accessory-gene-content-enrichment-in-subsurface-lineages-relative-to-soil-congeners]]: 547 OGs were enriched in deep-clay Bacillota_B, far above the ≥10 prediction. [src: bacillota_b_subsurface_accessory]
- [[concepts/limits-of-keyword-and-marker-based-functional-annotation]]: the keyword scanner missed anaerobic-niche signals, and the wrong IR KOs mislabelled the clay project's IR result. [src: bacillota_b_subsurface_accessory]
- [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]]: deep-clay genomes were larger, not streamlined. [src: bacillota_b_subsurface_accessory]
- [[concepts/reliability-of-kegg-ortholog-markers-for-multi-heme-cytochrome-iron-reduction]]: the original IR KOs were not iron-reduction markers. [src: bacillota_b_subsurface_accessory]
- [[concepts/iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities]]: the SR result is robust and the IR contrast disappears. [src: bacillota_b_subsurface_accessory]
- [[concepts/biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation]]: genome expansion fits the self-sufficiency hypothesis. [src: bacillota_b_subsurface_accessory]
