---
type: "Concept"
description: "Whether apparent enrichment of anaerobic markers (Wood–Ljungdahl, [NiFe]-hydrogenase, sulfate reduction) in deep habitats survives control for phylum composition; covers the deep clay cohort versus soil baseline."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/discoveries.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Phylum-level confounding of habitat-specific anaerobic gene content

This page asks whether the apparent enrichment of anaerobic markers (Wood–Ljungdahl, [NiFe]-hydrogenase, sulfate reduction) in deep habitats survives control for phylum composition. In the clay_confined_subsurface report, the cohort-level signal is strong, but within [[entities/bacillota-b]] only sulfate reduction (SR) remains enriched. The evidence comes from one cohort of nine deep-clay genomes, so it is small-sample evidence. [src: clay_confined_subsurface]

## Literature Context

The candidate papers are mostly metagenomic or isolate descriptions of deep and anoxic habitats. None of them tests whether habitat enrichment of anaerobic markers survives control for phylum. They give context on which lineages carry these traits in deep environments.

A 2.6 km deep Siberian thermal aquifer was anoxic and dominated by sulfate-reducing Firmicutes and Deltaproteobacteria. It also held uncultured Chloroflexi, Ignavibacteriae and Aminicenantes. A Chloroflexi bacterium in that aquifer had the Wood-Ljungdahl pathway [PMID 30101334](https://pubmed.ncbi.nlm.nih.gov/30101334/). That fits the idea that a few lineages carry the pathway in deep settings. It is a metagenome with 25 genomes of more than 90% completeness, so it does not compare habitats. In Gulf of Mexico seep sediments, deep-biosphere taxa such as Atribacteria, Aminicenantes and Thermoprofundales were enriched in gas-positive sediments. They were predicted to be anaerobic heterotrophs, and the authors link this to upward dispersal from the subsurface [PMID 32354993](https://pubmed.ncbi.nlm.nih.gov/32354993/). Taxon identity shaped the community there, which parallels the phylum-composition issue. A Scotian Basin seep study found that anaerobic hydrocarbon oxidizers were not necessarily tied to sulfate reduction [PMID 33203858](https://pubmed.ncbi.nlm.nih.gov/33203858/). Other work describes a deep-subsurface clostridial family in anaerobic glycine betaine metabolism [PMID 31464644](https://pubmed.ncbi.nlm.nih.gov/31464644/). It also reports a hydrogen-producing anaerobe isolated from deep shale groundwater [PMID 40465470](https://pubmed.ncbi.nlm.nih.gov/40465470/). Both show that anaerobic traits are spread across several lineages in deep habitats. Crystal Geyser and Colorado River aquifer metagenomes likewise show deep fluids populated by many lineages with hydrogen and anaerobic carbon metabolism [PMID 25727367](https://pubmed.ncbi.nlm.nih.gov/25727367/), [PMID 25702576](https://pubmed.ncbi.nlm.nih.gov/25702576/).

The corpus finding is that in the deep clay cohort, Wood-Ljungdahl and [NiFe]-hydrogenase enrichment against soil baseline (odds ratios of 10.4 and 10.5) disappears within Bacillota_B (5/5 vs 15/19 and 5/5 vs 14/19, BH-adjusted p=1.0). Only sulfate reduction stays enriched within phylum (5/5 vs 4/19, p_BH=0.04). This is consistent with the literature above, where deep anoxic communities are shaped by particular taxa, including sulfate-reducing Firmicutes [PMID 30101334](https://pubmed.ncbi.nlm.nih.gov/30101334/). It extends that picture with an explicit within-phylum control, which the candidate papers do not run. The within-phylum sulfate-reduction result is small (n=5 vs 19) and sits near the significance threshold. The candidate papers neither confirm nor contradict it.

The phylum-controlled comparison of habitat against soil baseline appears novel relative to these candidates. The clay conclusion is also limited to one cohort of 9 deep isolates.

## Cohort-level signal

Deep-confined clay isolates have a mean anaerobic toolkit score of 1.89, against 0.39 in soil baseline and 0.03 in shallow clay. The score counts three modules: Wood–Ljungdahl, group 1 [NiFe]-hydrogenase and dissimilatory sulfate reduction. The cohort table gives n=9 for anchor_deep, n=30 for anchor_shallow and n=140 for soil_baseline. [src: clay_confined_subsurface] The discoveries digest repeats this as a strong "deep-clay vs soil" signal. [src: discoveries]

Per-marker Fisher tests with Benjamini-Hochberg false discovery rate (BH-FDR) adjustment compared anchor_deep with soil_baseline. See [[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]]. Wood–Ljungdahl had OR=10.4 and p_BH=0.004, and [NiFe]-hydrogenase had OR=10.5 and p_BH=0.004. Sulfate reduction had OR=33.8. The report states its p_BH as 2×10⁻⁴ in one place and as 2.5×10⁻⁴ in its detailed table. [src: clay_confined_subsurface]

- WL_complete: 5 of 9 anchor_deep versus 15 of 140 soil_baseline genomes, OR=10.4, p_BH=0.004. [src: clay_confined_subsurface]
- NiFe_complete: 7 of 9 versus 35 of 140, OR=10.5, p_BH=0.004. [src: clay_confined_subsurface]
- SR_complete: 5 of 9 versus 5 of 140, OR=33.8, p_BH=2.5×10⁻⁴ in the table. [src: clay_confined_subsurface]
- IR_complete: 1 of 9 versus 30 of 140, OR=0.46, p_BH=0.69, which is not significant. [src: clay_confined_subsurface]
- Nif_complete: 4 of 9 versus 18 of 140, OR=5.4, p_BH=0.035. [src: clay_confined_subsurface]

## Phylum control

The lineages dominating the anchor cohort (Desulfosporosinus, BRH-c4a and BRH-c8a) all sit in Bacillota_B. This phylum carries Wood–Ljungdahl and [NiFe]-hydrogenase at high background rates even in soil, with a toolkit mean of 1.65 in the Bacillota_B baseline. [src: clay_confined_subsurface, discoveries]

Within Bacillota_B, the deep-versus-baseline comparisons are not significant for two markers. Wood–Ljungdahl is 5/5 versus 15/19 (p=0.54) and [NiFe]-hydrogenase is 5/5 versus 14/19 (p=0.54). Both BH-adjusted p-values are 1.0. The report concludes that these markers track the Bacillota_B lineage, not deep-clay habitat per se. [src: clay_confined_subsurface, discoveries]

Sulfate reduction (dsrAB-aprAB-sat) is the exception. It is carried by 5/5 deep Bacillota_B isolates versus 4/19 soil-baseline Bacillota_B isolates, with p=0.003 and p_BH=0.04 (0.044 in the detailed table). [src: clay_confined_subsurface, discoveries] See [[entities/dissimilatory-sulfate-reduction-pathway]].

The report reads the cohort-level depth signal as oversampling. Clay-confined habitats systematically over-sample lineages, namely Bacillota_B Desulfotomaculales and Desulfitobacteriales, that already carry the toolkit. It calls the pattern real but, at the genome-content level, a phylum-level signature picked up by habitat sampling. It does not see an in-situ adaptation beyond what phylum congeners already encode. [src: clay_confined_subsurface] It presents this as a methodological warning: phylum control changes which signals survive. [src: clay_confined_subsurface, discoveries]

## Related literature and cross-project context

The report says the within-phylum decomposition matches Beaver & Neufeld's (2024) prediction that Bacillota dominate deeper isolated fluids partly because they favor the Wood–Ljungdahl pathway and form spores. [src: clay_confined_subsurface] A separate report cites Jungbluth et al. (2017) for Wood-Ljungdahl, hydrogenotrophy and sulfate reduction as core deep-subsurface metabolisms. [src: oak_ridge_cultivation_gap]

Other projects show that phylum control does not always erase a signal.
- Within Acidobacteriota, soil-sediment xoxF enrichment survives (OR=2.16, p_BH=2.2 × 10⁻⁵). [src: lanthanide_methylotrophy_atlas]
- Bacillota_A is an exception to overall nifH depletion, with soil enrichment (OR = ∞, q = 2.5e-4). [src: pgp_pangenome_ecology]
- For the plant-association signal of COG3569, the odds ratio attenuated from 8.92→6.01 after phylum-level control. [src: plant_microbiome_ecotypes]

A different design, the ENIGMA cultured-isolate versus subsurface-MAG comparison, gave a mixed picture. MAG means metagenome assembled genomes. Wood-Ljungdahl (5 KOs) had mean log2 ratio -1.58, was MAG-enriched, and had 4/5 significant KOs, matching predicted depletion. NiFe-hydrogenase (2 KOs) had mean log2 ratio +6.26, was cultured-enriched, and had 2/2 significant KOs, contrary to predicted depletion. Sulfate reduction (5 KOs) had mean log2 ratio +0.79, was mixed, and had 4/5 significant KOs, a partial match with heterogeneity within the category. The report suggests the two sulfate-reduction subsystems have different taxonomic distributions. [src: oak_ridge_cultivation_gap]

## Tensions

- Cohort-level tests show Wood–Ljungdahl and [NiFe]-hydrogenase enrichment (OR 10.4 and 10.5, p_BH=0.004). [src: clay_confined_subsurface] Within Bacillota_B the same markers are not significant (p=0.54). [src: clay_confined_subsurface]
- The deep-clay anchor set is only 5 genomes within Bacillota_B (n=5 versus 19). The report says this structure may hide finer differences among Desulfosporosinus, BRH-c8a and BRH-c4a. [src: clay_confined_subsurface]

## Caveats

eggNOG annotations propagate within ≥90% AAI clusters. Strain-level variants, such as a single non-functional dsrA in an otherwise complete operon, may therefore be missed. [src: clay_confined_subsurface]

In the related Bacillota_B accessory-genome work, 42 enriched OGs were classed as anaerobic respiration. COG1977 (Mo-molybdopterin cofactor metabolic process) was in 10/10 deep-clay anchor genomes versus 11/62 baseline genomes. The report interprets the enriched categories as matching Beller's Pelosinus HCF1 gene-content snapshot at population scale. That work proposes retargeting its NB01–04 gene-cluster enrichment pipeline to within-Bacteroidota, within-Pseudomonadota and within-Acidobacteriota deep-clay versus soil comparisons, to test whether the signal generalizes beyond Bacillota_B. [src: bacillota_b_subsurface_accessory]

## Open Directions

- Run the within-phylum test inside Bacteroidota, Pseudomonadota and Acidobacteriota, to see whether enrichment survives outside Bacillota_B.
- Run a genus-level Bacillota_B pangenome analysis separating Desulfosporosinus, BRH-c8a and BRH-c4a. This would show whether the 5-versus-19 comparison hides lineage structure.
- Check sulfate-reduction operon integrity at strain level, for example dsrA functionality, to test the annotation-propagation caveat.
- Add genomes from more deep sites to increase the n=5 anchor set within Bacillota_B.
