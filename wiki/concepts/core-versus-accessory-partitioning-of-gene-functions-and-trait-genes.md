---
type: "Concept"
description: "Which functional categories and trait genes (COG, AMR, defense, plant-interaction, PGP) sit in the core versus accessory pangenome, and what that implies for horizontal acquisition versus vertical inheritance; stops at HGT-inference methods."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/cog_analysis__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Core versus accessory partitioning of gene functions and trait genes

Core genes carry conserved housekeeping functions. [src: cog_analysis] The report considers their higher sequence-database representation consistent with that view. [src: alphafold_msa_annotation] Accessory and singleton genes are enriched for mobile-element and defense functions [src: cog_analysis], and AMR (antimicrobial resistance) genes are enriched in the auxiliary genome. [src: amr_pangenome_atlas] Core genes also have deeper alignments. [src: alphafold_msa_annotation] The evidence comes from a COG (clusters of orthologous groups) analysis of 32 species, a pangenome-wide AMR atlas, and an AlphaFold analysis covering 293K species. [src: cog_analysis, amr_pangenome_atlas, alphafold_msa_annotation]

Newer claims add three points. Core enrichment in translation, nucleotide, coenzyme, amino acid and energy categories is reported with per-category consistency. [src: cog_analysis] Plant growth promoting (PGP) genes are mostly core, which the report reads as vertical inheritance. [src: discoveries] Metal-important genes are core-enriched in the metal fitness atlas, against the initial hypothesis. [src: metal_fitness_atlas] The recent-to-ancient gain ratio separates vertical from horizontal function classes. [src: discoveries, gene_function_ecological_agora]

A further set of claims sharpens the contrast. Six of seven anti-phage defense systems are strongly accessory-biased, which the phage defense report reads as defense islands moving by horizontal transfer. [src: phage_defense_arsenal] SNIPE defense clusters are 86.7% accessory plus singleton, which the SNIPE report reads as gain or loss and not vertical inheritance. [src: snipe_defense_system] Prophage marker and AMR clusters are mostly accessory. [src: prophage_amr_comobilization] PGP and plant-beneficial genes are mostly core, whereas T4SS (type IV secretion system), coronatine and effector genes are accessory or singleton-enriched. [src: plant_microbiome_ecotypes] The two single-gene exceptions noted by reports are pqqD among PGP genes and phaC among phaC-positive species that are discordant in another analysis. [src: pgp_pangenome_ecology, phb_granule_ecology]

## Literature Context

Several candidate papers describe the same broad pattern the hub reports: accessory gene content is rich in adaptive and poorly characterised functions, and horizontal gene transfer (HGT) is the usual explanation. In Aggregatibacter, 1,550 core genes and 1,670 variable genes were found across 31 A. actinomycetemcomitans and 2 A. aphrophilus strains. Accessory genes made up 14.1% to 23.2% of A. actinomycetemcomitans genomes, and most fell in poorly characterised COG categories. They were often organised into genomic islands (n = 387) with base-composition biases, which the authors say suggests acquisition by HGT [PMID 26420795](https://pubmed.ncbi.nlm.nih.gov/26420795/). In E. coli, core genes were the most highly expressed and slowest evolving. Putatively transferred genes were expressed at the lowest level and evolved fastest [PMID 18218112](https://pubmed.ncbi.nlm.nih.gov/18218112/). In Burkholderiaceae, secondary replicons were enriched in the accessory pangenome fraction. The authors link this to faster gene acquisition by HGT and to adaptation to novel environments [PMID 30608550](https://pubmed.ncbi.nlm.nih.gov/30608550/). In Gammaproteobacteria, secondary replicons had a very small core gene set and were enriched in antibiotic, biocide and metal resistance genes [PMID 37185344](https://pubmed.ncbi.nlm.nih.gov/37185344/). A Nocardia cyriacigeorgica study found 2,935 single-copy core genes under purifying selection. It also found that HGT and mobile elements contributed to genomic plasticity, and that clades differed in functional categories [PMID 35430877](https://pubmed.ncbi.nlm.nih.gov/35430877/).

The corpus's COG result, with core enrichment in translation and energy and novel-gene enrichment in mobile elements and defense, is consistent with this picture. So are its accessory-biased defense systems and its accessory-leaning AMR genes. The corpus's reading of accessory AMR as acquired is also consistent with the replicon studies that tie resistance genes to HGT-prone replicons [PMID 37185344](https://pubmed.ncbi.nlm.nih.gov/37185344/). Its scale is larger than these single-genus or single-species studies, because it spans many species and phyla. That makes the cross-phylum consistency a mild extension of them, not a replication.

A caution comes from the one candidate that measures HGT directly. A tree-topology method applied to 297 core orthologous clusters from 40 microbial genomes detected significant HGT in 33 clusters. It estimated a low mean genome-specific HGT rate of 2.0% [PMID 16122348](https://pubmed.ncbi.nlm.nih.gov/16122348/). That is a different approach from composition or core/accessory status, and the papers do not compare the two. They do not show that status-based inference is unreliable. The hub itself notes that its transfer readings rest on core/accessory status and that nucleotide identity between soil and clinical AMR genes was not tested. Direct tests of that kind remain open.

The corpus's plant growth-promoting (PGP) result is not addressed by any candidate. The hub finds PGP genes predominantly core and rejects HGT for them. The candidates offer no PGP-specific evidence that confirms or contradicts this, so that claim stands as novel relative to this evidence set. The candidates on infant gut resistomes [PMID 39134593](https://pubmed.ncbi.nlm.nih.gov/39134593/) and a single adult fecal sample [PMID 29185915](https://pubmed.ncbi.nlm.nih.gov/29185915/) use "core resistome" for metagenomic carriage. This is not pangenome core status, so they do not bear directly on the hub's claims.

## Functional categories: a two-speed genome

An analysis of 32 species across 9 phyla (357,623 genes) reports a consistent "two-speed genome". All 8 predictions from the initial N. gonorrhoeae analysis were confirmed across the 32 species. [src: cog_analysis, discoveries] The report calls this a fundamental organizing principle of bacterial pangenome structure. [src: cog_analysis] It states that the patterns hold across bacterial phyla, suggesting deep evolutionary constraint. [src: cog_analysis, discoveries]

Novel/singleton genes are enriched in these categories:
- COG L (mobile elements): +10.88%, with 100% consistency across species. This is the strongest signal. [src: cog_analysis, discoveries]
- COG V (defense mechanisms): +2.83%, with 100% consistency. [src: cog_analysis, discoveries]
- COG S (unknown function): +1.64%, with 69% consistency. [src: cog_analysis, discoveries]
- Composite LV (mobile+defense): +0.34%, with 76% consistency. [src: discoveries] The report says composite COG assignments such as LV are genuine multifunctional genes, not annotation artifacts, and suggests functional modules such as "mobile defense islands". [src: discoveries]

Core genes are enriched in the categories below (the report gives negative enrichment values for novel genes). [src: cog_analysis, discoveries]

| COG category | Enrichment | Consistency |
|---|---|---|
| J (Translation), strongest depletion | -4.65% | 97% [src: cog_analysis, discoveries] |
| F (Nucleotide metabolism) | -2.09% | 100% [src: cog_analysis, discoveries] |
| H (Coenzyme metabolism) | -2.06% | 97% [src: cog_analysis, discoveries] |
| E (Amino acid metabolism) | -1.81% | 81% [src: cog_analysis, discoveries] |
| C (Energy production) | -1.75% | 88% [src: cog_analysis, discoveries] |

The report reads core genes as an ancient metabolic engine covering translation, energy and biosynthesis. It reads novel genes as recent acquisitions for ecological adaptation. [src: cog_analysis, discoveries] It asserts that horizontal gene transfer (HGT), not vertical inheritance, is the primary innovation mechanism, and that the L enrichment suggests most genomic novelty comes from mobile elements. [src: discoveries] Core enrichment in translation (COG J) and energy production (COG C) matches Charlesworth & Jensen (2022) and the minimal-genome literature. [src: cog_analysis] The gradient of core housekeeping and accessory adaptive/defense functions also matches single-species studies of Pasteurella multocida, Lactococcus garvieae, Mycobacterium bovis and Lysinibacillus boronitolerans. [src: ecotype_functional_differentiation] A separate report suggests vertical inheritance dominates its gene-content signal. [src: ecotype_analysis]

In bacterial pangenomes, the gene copy number report finds the dosage-constraint × selection pattern is largely encoded in the core/accessory split, not the COG label. Core clusters are near-uniformly single-copy across COG categories (median rates 0.03–0.06%). Paralog expansion is accessory, and among accessory clusters it is 5× enriched in adaptive vs housekeeping COGs. [src: gene_copy_number_variation] The pathway capability report proposes that core genes encode universally needed functions, including central metabolism, metal tolerance and translation. Its core-only vs all-genes GapMind comparison finds the most accessory-dependent pathways are all amino acid biosynthesis routes. [src: pathway_capability_dependency] See [[entities/clusters-of-orthologous-groups-functional-categories]] and [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]].

## Prophage and phage-module conservation

Prophage marker clusters in the pangenome inventory are 83.8% accessory and 53.8% singleton, and AMR gene clusters there are 69.7% accessory and 36.1% singleton. [src: prophage_amr_comobilization] Within prophage modules, the prophage ecology report finds lysis module D 62.6% core and packaging module A 57.0% core. Integration module E is 59.3% singleton and head morphogenesis module B is 56.0% singleton. The report reads this as phage structural genes diversifying rapidly while regulatory and lysis genes are more conserved. [src: prophage_ecology]

## Anti-phage defense systems

Six of seven bacterial defense systems are strongly accessory-biased, consistent with the defense-island hypothesis. The report states that six of seven show highly significant auxiliary and singleton enrichment against a baseline of 46.8 % core and 37.9 % singleton across 132,531,501 gene clusters. Per-system core fractions differed from the 46.8 % baseline with χ² p ≈ 0 for all systems. The per-system values are below. [src: phage_defense_arsenal]

| System | Core % | Singleton % | Direction |
|---|---|---|---|
| Retron | 8.2 [src: phage_defense_arsenal] | 65.8 [src: phage_defense_arsenal] | Strong accessory |
| Gabija | 9.1 [src: phage_defense_arsenal] | 68.8 [src: phage_defense_arsenal] | Strong accessory |
| R-M Type II | 9.4 [src: phage_defense_arsenal] | 68.2 [src: phage_defense_arsenal] | Strong accessory |
| R-M Type I | 9.8 [src: phage_defense_arsenal] | 65.3 [src: phage_defense_arsenal] | Strong accessory |
| CBASS | 11.8 [src: phage_defense_arsenal] | 61.1 [src: phage_defense_arsenal] | Strong accessory |
| BREX | 20.7 [src: phage_defense_arsenal] | 55.8 [src: phage_defense_arsenal] | Moderate accessory |
| CRISPR-Cas | 27.4 [src: phage_defense_arsenal] | 47.2 [src: phage_defense_arsenal] | Mild accessory |
| DISARM | 40.6 [src: phage_defense_arsenal] | 42.3 [src: phage_defense_arsenal] | Near baseline |

The accessory-enriched systems have singleton fractions 1.5–1.8× above the 37.9 % background baseline. The report reads this as consistent with active horizontal transfer of defense loci through mobile genetic elements, a core prediction of the "defense islands" hypothesis of Rocha & Bikard 2022. The report notes that R-M enzymes have been known to be mobile since the 1990s, and says its R-M Type II result (9 % core and 68 % singleton) quantifies this at pangenome scale. It reads the Retron pattern (8 % core / 66 % singleton) as consistent with retrons being small-genetic-element hitchhikers. [src: phage_defense_arsenal]

The SNIPE report adds a further defense system. It interprets the combined 86.7% accessory+singleton fraction of SNIPE clusters as strong support for defense island mobility. Only 13.3% of SNIPE clusters are core within their species pangenome, which it reads as SNIPE being typically gained or lost and not vertically inherited. [src: snipe_defense_system]

DISARM is the exception, and the report limits that result. It attributes the near-baseline core fraction almost certainly to a detection artefact. The DrmB SNF2 helicase Pfam anchor (PF00176) is a widespread housekeeping-helicase domain that inflates the DISARM cluster set with non-mobile SNF2 helicases. The DISARM arms-race and syndrome results are unaffected, because they rely on species-level presence/absence and not per-cluster core/auxiliary calls. [src: phage_defense_arsenal] See [[concepts/pan-bacterial-prevalence-phylum-distribution-and-mobility-of-anti-phage-defense-systems]].

## Acquisition depth and function class

The gene_function_ecological_agora project used M22 Sankoff parsimony to attribute 17M gain events on the GTDB-r214 species tree to 5 acquisition-depth bins: recent, older_recent, mid, older and ancient. [src: discoveries] The recent-to-ancient ratio is itself a function-class signature. CRISPR-Cas has a 24.5× ratio, read as HGT-active. Strict housekeeping functions (RNAP core, tRNA-synth, ribosomal) have a ratio of ~1×, read as vertical inheritance. [src: discoveries, gene_function_ecological_agora] The report calls this ratio a substantive characterization of vertical-versus-horizontal dominance, separate from any pre-registered test. Mixed regulatory and metabolic pathway KOs (KEGG orthologs) have 2× the Innovator-Exchange rate of pure regulatory or pure metabolic KOs. [src: discoveries] See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].

Independent leaf_consistency analysis found species-with-KO fractions decreasing monotonically across depth bins, from recent 0.34 to ancient 0.20. A clade-level finding with low within-clade leaf consistency can be a mixture of positive sub-clades and negative members. An example is mycolic acid in Mycobacteriaceae. The family-rank producer Cohen's d was 0.31, supporting H2 Innovator-Isolated. Median leaf consistency for its KOs was LC=0.15, below the atlas reference 0.20. The report interprets this as gain events landing in clades where only ~15% of family members carry the KO panel. Restricting to the mycolic-positive sub-clade (10 of 13 genera, mean LC ≥ 0.5) gave producer d=+0.394 vs family-rank d=+0.309. [src: discoveries]

For the pre-registered mycolic, PSII (photosystem II) and Bacteroidota PUL (polysaccharide utilization locus) findings, three substrates converged: atlas Cohen's d, clade-by-biome Fisher's enrichment (p<10⁻¹¹), and BacDive phenotypes where coverage existed. The report argues this makes the clade-level verdict robust against single-substrate failure. [src: discoveries] See [[concepts/clade-level-innovation-signals-and-their-rank-dependence]].

## Plant-interaction and PGP genes

PGP genes are 64.6% core vs 45.2% for pathogenic genes (Mann-Whitney p=3.4e-125). [src: discoveries] The plant microbiome report gives the same comparison against the genome-wide baseline of 46.8%. That baseline is the fraction of all gene clusters classified as core by their respective species pangenomes. The plant microbiome report reports the 64.6% versus 45.2% result with p=3.4e-125 as supporting its H2. It also gives bootstrap confidence intervals across the full bacterial tree of life. The per-species Mann-Whitney U was 83,567,419 (p=3.38e-125), with a bootstrap 95% CI for the beneficial-pathogenic difference of [0.089, 0.106]. The beneficial cohort has 64.6 core % and 20.7 singleton % among 60,590 clusters. [src: plant_microbiome_ecotypes] The report suggests beneficial functions are under stronger purifying selection and more deeply embedded in bacterial evolutionary history. [src: discoveries]

### Cohort architecture against the genome-wide baseline

The colonization cohort had 66.6 core % and 20.8 singleton % among 153,092 clusters. The pathogenic cohort had 45.2 core % and 31.0 singleton % among 374,416 clusters. The genome-wide baseline was 46.8 core % and 35.3 singleton %. All chi-square tests against this baseline were significant (p≈0). The report also used a per-species Mann-Whitney U test of beneficial versus pathogenic core fractions, for species with ≥3 markers of each type, as a species-level view. [src: plant_microbiome_ecotypes]

The report suggests beneficial functions are under strong positive selection once acquired, becoming fixed in the core genome. It reads pathogenic functions (T3SS, effectors, toxins) as more dynamic, consistent with host-pathogen arms-race coevolution. Phase 2 extended the analysis to 50 novel OGs with 60.1–83.1% core. All 50 had core fractions of 60.1–83.1% against the 46.8% baseline, which the report reads as stable core-genome inheritance of plant-enriched functions. [src: plant_microbiome_ecotypes]

The report states this pattern is consistent with Levy et al. (2018), who found plant-associated bacteria enriched in core metabolic functions but depleted in mobile elements. It **contradicts** Loper et al. (2012), who found Pseudomonas biocontrol traits largely accessory. The report suggests the discrepancy may reflect taxonomic scope: its analysis spans 25,660 species, whereas Loper et al. studied 10 strains within a single species group. From a multi-scale mobilome analysis, it suggests plant adaptation involves HGT-mediated accessory gene acquisition followed by core genome stabilization. [src: plant_microbiome_ecotypes]

### Core fractions by plant-associated function

Within the plant-associated architecture analysis, biofilm (83.3% core), IAA biosynthesis (78.1%), nitrogen fixation (72.3%) and phosphate solubilization (70.9%) had the highest core fractions. In contrast, T4SS (48.5% singleton), coronatine toxin (45.2% singleton) and effectors (39.8% singleton) were strongly accessory/singleton-enriched. Plant-interaction markers overall had a singleton enrichment ratio of 0.78, so they are less mobile than the genomic average (Wilcoxon p<1e-300). [src: plant_microbiome_ecotypes] The report gives this overall ratio and the accessory-enriched T4SS, coronatine and effector groups side by side. The claims do not state how the two relate.

The report defines cross-species context variation as an ortholog group (OG) being core in one species and singleton in another. It was higher for pathogenic markers (0.534) than beneficial markers (0.450), but not significantly (Kruskal-Wallis p=0.122). [src: plant_microbiome_ecotypes]

A Pfam recovery in Phase 2b found 19,364 domain hits across 7,962 species for five of ten marker Pfams. The other five returned 0 hits. The core fractions for these markers are below. [src: plant_microbiome_ecotypes]

| Marker (Pfam) | Hits | Species | Core |
|---|---|---|---|
| Nitrogenase NifH (PF00142) | 6,632 [src: plant_microbiome_ecotypes] | 4,040 [src: plant_microbiome_ecotypes] | 32.4% [src: plant_microbiome_ecotypes] |
| Cellulase GH5 (PF00150) | 6,898 [src: plant_microbiome_ecotypes] | 3,234 [src: plant_microbiome_ecotypes] | 25.9% [src: plant_microbiome_ecotypes] |
| Pectate lyase 3 (PF12708) | 4,149 [src: plant_microbiome_ecotypes] | 2,283 [src: plant_microbiome_ecotypes] | 24.6% [src: plant_microbiome_ecotypes] |
| Pectate lyase (PF00544) | 1,115 [src: plant_microbiome_ecotypes] | 546 [src: plant_microbiome_ecotypes] | 20.8% [src: plant_microbiome_ecotypes] |
| T6SS VgrG (PF05943) | 570 [src: plant_microbiome_ecotypes] | 343 [src: plant_microbiome_ecotypes] | 10.9% [src: plant_microbiome_ecotypes] |

The report considers the higher core fraction of NifH (32.4%) against the CWDEs (cell wall degrading enzymes, 21–26%) consistent with its H2 pattern. The 72.3% core for nitrogen fixation clusters and the 32.4% core for NifH PF00142 [src: plant_microbiome_ecotypes] come from differently defined analyses. The claims do not say they are comparable, so they are stated side by side and not reconciled.

### The PGP pangenome report

In the PGP pangenome report, all 13 PGP genes had higher core fractions than the genome-wide 46.8% baseline (chi-square, BH-FDR (Benjamini-Hochberg false discovery rate) q < 0.05 for all). The mean accessory fraction across all PGP genes was 29.7%, compared with 53.2% genome-wide. [src: pgp_pangenome_ecology] The discoveries digest gives the same figures and reads this as rejecting the HGT hypothesis and indicating vertical inheritance. [src: discoveries] The PGP report itself rejects its HGT hypothesis (H3) and concludes that PGP genes are inherited vertically with the core genome. It notes that this runs counter to the HGT narrative that has dominated the PGPB literature. [src: pgp_pangenome_ecology]

Per-gene cluster classes, with q against the baseline:

| Gene | Core | Auxiliary | Singleton | q |
|---|---|---|---|---|
| pqqC | 81.5% [src: pgp_pangenome_ecology] | 7.8% [src: pgp_pangenome_ecology] | 10.7% [src: pgp_pangenome_ecology] | 0.0 [src: pgp_pangenome_ecology] |
| hcnA | 78.5% [src: pgp_pangenome_ecology] | 10.8% [src: pgp_pangenome_ecology] | 10.8% [src: pgp_pangenome_ecology] | 9.2e-37 [src: pgp_pangenome_ecology] |
| pqqB | 78.1% [src: pgp_pangenome_ecology] | 8.9% [src: pgp_pangenome_ecology] | 13.0% [src: pgp_pangenome_ecology] | 3.0e-247 [src: pgp_pangenome_ecology] |
| ipdC | 76.5% [src: pgp_pangenome_ecology] | 9.7% [src: pgp_pangenome_ecology] | 13.7% [src: pgp_pangenome_ecology] | 3.4e-19 [src: pgp_pangenome_ecology] |
| acdS | 70.4% [src: pgp_pangenome_ecology] | 13.4% [src: pgp_pangenome_ecology] | 16.2% [src: pgp_pangenome_ecology] | 7.9e-25 [src: pgp_pangenome_ecology] |
| nifH | 63.8% [src: pgp_pangenome_ecology] | 15.1% [src: pgp_pangenome_ecology] | 21.0% [src: pgp_pangenome_ecology] | 4.3e-71 [src: pgp_pangenome_ecology] |
| pqqD | 55.5% [src: pgp_pangenome_ecology] | 17.0% [src: pgp_pangenome_ecology] | 27.5% [src: pgp_pangenome_ecology] | 2.2e-86 [src: pgp_pangenome_ecology] |

The report finds the functional pqq operon, pqqB–pqqC as a unit, predominantly core. It reads the core-genome pqqC–acdS module as vertically inherited and a stable specialized rhizosphere niche adaptation, not a recently acquired multi-trait package. It aligns the acdS result with Nascimento et al. (2014), who found predominantly vertical acdS inheritance despite some HGT events, including in some Proteobacteria. For pqqC, its use as a phylogenetic marker (Meyer et al. 2011) also implies sufficient vertical inheritance for phylogenetic signal. [src: pgp_pangenome_ecology]

pqqD **limits** this pattern. It is the most widespread PGP gene, present in 11,040 species. It is an outlier at 55.5% core versus 63–81% for other PGP genes, with the highest singleton fraction (27.5%), which suggests it sometimes spreads horizontally as a standalone gene. The report calls it the most promiscuous pqq gene, a single-gene orphan in many species lacking other pqq genes. [src: pgp_pangenome_ecology] See [[entities/pyrroloquinoline-quinone-biosynthesis]] and [[entities/acc-deaminase-acds]].

Pangenome openness, measured as singleton fraction, correlated negatively with PGP gene richness (Spearman ρ = −0.195, p = 2.0e-97, n = 11,272 species with ≥2 genomes). The report reads this as PGP-rich species having more closed, stable genomes, the signature of ecological specialists and not generalist HGT recipients. It relates the correlation to Sentausa & Fournier (2024, PNAS), who found plant- and host-associated lifestyles tend toward more closed pangenomes. [src: pgp_pangenome_ecology] See [[concepts/pangenome-openness-and-its-correlates]].

### Mobile-element acquisition

The report suggests recently acquired plant-interaction genes arrive by HGT on mobile genetic elements. [src: discoveries] The PGP core result and the singleton–mobile-element association are reported separately, and the claims do not show how they relate. See [[concepts/mobile-elements-and-horizontal-transfer-of-plant-interaction-genes]].

## Storage-pathway genes: phaC

Among 311 discordant phaC-positive species, 60.1% carry phaC as accessory genome, compared with 32.3% across all phaC-carrying species. The report reads this as strong support for horizontal acquisition, because recently transferred genes have not yet been fixed in the core genome. Overall, 5,371 species carry core phaC and 1,959 carry accessory phaC, and some species carry both types of copy. [src: phb_granule_ecology] This is a per-species-set result for one gene and is not extended to other storage genes here. See [[concepts/horizontal-transfer-of-storage-pathway-genes-inferred-from-pangenome-core-accessory-status]].

## Metal genes

The atlas contradicts the initial H1a hypothesis of accessory enrichment for toxic-metal genes, which was based on a prior DvH finding of 71.2% core for condition-specific heavy-metal genes. The report's central finding is that metal-important genes are core-enriched, not accessory-enriched, and it reads this as metal tolerance reflecting core genome robustness rather than accessory acquisition. [src: metal_fitness_atlas] All gene specificity categories are significantly core-enriched above baseline. Metal-specific genes are the least enriched, consistent with a modest accessory tendency for specialized resistance. [src: metal_specificity] The DvH resistance-gene conservation pattern, in contrast, suggests resistance functions are disproportionately accessory, consistent with recently acquired traits on mobile elements. [src: field_vs_lab_fitness]

Across 293,059 prokaryotic genomes, the core fraction at the 95% prevalence threshold is 0 for all five metal functional categories, because no metal KO meets the near-universal threshold. The category conditional PGLS (phylogenetic generalized least squares) analysis therefore concludes coreness cannot explain functional specificity. [src: comprehensive_metal_ecology] The module conservation report hypothesizes that accessory module families may be horizontally transferred functional units or niche-specific operons. [src: module_conservation] See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]].

## Annotation and sequence-database depth

Core gene clusters have a median MSA (multiple sequence alignment) depth of 15,308. That is 2.89× the auxiliary+singleton median of 5,299 and 2.77× the auxiliary non-singleton median of 5,527. The report interprets this as genes under long-term purifying selection in core genomes having more evolutionary relatives and better sequence-database representation. The gap is largest at the low end: the 10th-percentile depth is 334 for core genes and 25–32 for accessory genes. The report concludes that even the worst-represented core genes are better characterised than the typical accessory gene. [src: alphafold_msa_annotation]

| Class | n clusters | Median MSA depth | p10 | Hypothetical |
|---|---|---|---|---|
| Core | 25,571,299 | 15,308 | 334 | 979,912 (3.8%) [src: alphafold_msa_annotation] |
| Aux non-singleton | 5,384,900 | 5,527 | 32 | 622,748 (11.6%) [src: alphafold_msa_annotation] |
| Aux + singleton | 7,095,643 | 5,299 | 25 | 979,300 (13.8%) [src: alphafold_msa_annotation] |

Core genes are far less likely to be hypothetical. The chi-square statistic is above 500,000, with odds ratios of 0.25 (core vs aux+singleton) and 0.31 (core vs aux non-singleton). [src: alphafold_msa_annotation]

The report also treats the gradient as consistent with the classic view that core genes do housekeeping and accessory genes encode adaptive traits. It says prior analyses had not quantified this gradient at structural-novelty resolution using a database of 241M AlphaFold entries. [src: alphafold_msa_annotation]

The report separates two drivers of the annotation gap. One is MSA depth, which applies to all classes. The other is a pangenome-class effect: accessory and singleton genes carry more hypothetical proteins independent of depth. The report tentatively attributes the second to horizontal transfer, rapid evolution and narrow taxonomic distribution. This is a hypothesis, not a transfer measurement. The gap is concentrated in accessory genes and in a subset of highly conserved core genes. The structural novelty signal appears within every class. [src: alphafold_msa_annotation]

A caveat: the lower hypothetical rate in core genes appeared to contradict hypothesis H2 as stated. The report says a census of "paradox" proteins resolves this. Core genes with MSA depth below 10 are 68.9% hypothetical, against 3.8% for all core genes. [src: alphafold_msa_annotation] See [[concepts/shallow-alphafold-msa-depth-and-annotation-of-conserved-core-genes]].

## Antimicrobial resistance genes

AMR genes are under-represented in the core. In the atlas, 30.3% are core against a 46.8% baseline (OR = 0.49). The auxiliary genome is 2.2× enriched for AMR, at 33.6% versus 15.3%. In a paired test of 4,252 species, 63.7% had AMR less core than their own baseline. [src: amr_pangenome_atlas] Mechanism strongly predicts conservation status (χ² = 69.3). [src: amr_fitness_cost]

Within species, atlas core AMR genes are 77.3% fixed and 22.7% variable. Auxiliary AMR genes are 57.3% variable and 42.7% rare. Singleton AMR genes are 78.7% rare. [src: amr_strain_variation]

Core AMR percentage differs by environment (KW (Kruskal-Wallis) H = 506.0, η² = 0.036). Clinical and human gut species have the lowest core shares in the table below. [src: amr_environmental_resistome] The table gives mean percentages per species.

| Environment | Core AMR | Accessory AMR |
|---|---|---|
| Soil | 57.1% [src: amr_environmental_resistome] | 42.9% [src: amr_environmental_resistome] |
| Aquatic | 54.4% [src: amr_environmental_resistome] | 45.6% [src: amr_environmental_resistome] |
| Host-associated | 49.7% [src: amr_environmental_resistome] | 50.3% [src: amr_environmental_resistome] |
| Other environmental | 40.4% [src: amr_environmental_resistome] | 59.6% [src: amr_environmental_resistome] |
| Clinical | 32.4% [src: amr_environmental_resistome] | 67.6% [src: amr_environmental_resistome] |
| Human gut | 19.7% [src: amr_environmental_resistome] | 80.3% [src: amr_environmental_resistome] |

Clinical species are 68% accessory against 43% in soil. Clinical and gut species carry 2.5× more AMR clusters than soil or aquatic species, with the excess almost entirely accessory. [src: amr_environmental_resistome]

The report reads this as intrinsic chromosomal resistance in soil and acquired resistance in the clinic. It reads soil as an ancient baseline resistome. It asserts that clinical and gut species acquired their AMR largely through HGT. It says this confirms Jiang et al. (2024) river-metagenome observations. Efflux and target-modification genes are more often accessory in clinical and gut bacteria, which the report reads as recent HGT-driven accumulation. Metal-resistance genes in soil and aquatic bacteria are more often core, which it reads as ancient adaptation. [src: amr_environmental_resistome]

The report links this to the earlier finding that metal resistance is 44% accessory and efflux 13% core. It explains efflux as constitutive service to host-associated organisms and metal resistance as variable environmental exposure. [src: amr_environmental_resistome] These are interpretations, not tests. See [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]] and [[concepts/accessory-conservation-of-metal-and-antibiotic-resistance-genes]].

The report proposes four follow-ups. It would identify AMR clusters shared by soil and clinical species as candidates for recent cross-niche HGT, citing Forsberg et al. 2012. It would test whether the accessory AMR fraction has risen over time in species sampled across decades, such as S. aureus and K. pneumoniae. It would combine the environment-AMR profiles with amr_fitness_cost to ask whether clinically enriched AMR genes cost more from recent acquisition or less from strong selection. It would test whether accessory AMR clusters in clinical species associate with plasmids, transposons or integrative elements once genomad_mobile_elements is available in the KBase Data Lakehouse. [src: amr_environmental_resistome]

## Tensions

- The AMR report reads core AMR as intrinsic and accessory AMR as acquired in particular environments. [src: amr_environmental_resistome] The 95% core threshold depends on species genome count, and many species have few genomes, so labels are imprecise. [src: amr_environmental_resistome]
- Nucleotide identity between soil and clinical resistance genes was not tested, so cross-niche transfer is not shown. [src: amr_environmental_resistome]
- Core genes have lower hypothetical rates overall, yet include a subset of very shallow-MSA genes that are mostly hypothetical. [src: alphafold_msa_annotation]
- The COG report asserts HGT is the primary innovation mechanism [src: discoveries], while the ecotype report suggests vertical inheritance dominates gene-content signal [src: ecotype_analysis], and PGP genes are mostly core, read as vertical inheritance. [src: discoveries, pgp_pangenome_ecology]
- PGP genes are read as vertically inherited [src: pgp_pangenome_ecology], yet pqqD, with 55.5% core and 27.5% singleton, is read as occasionally spreading horizontally on its own. [src: pgp_pangenome_ecology] The phaC result is read the other way: 60.1% accessory phaC among 311 discordant species is read as horizontal acquisition. [src: phb_granule_ecology]
- Plant-interaction markers are less mobile than the genomic average overall (singleton ratio 0.78) [src: plant_microbiome_ecotypes], while T4SS, coronatine and effector clusters are strongly accessory/singleton-enriched. [src: plant_microbiome_ecotypes]
- The plant microbiome report finds beneficial genes core across 25,660 species, which it says contradicts Loper et al. (2012) on largely accessory Pseudomonas biocontrol traits; it suggests taxonomic scope as the cause. [src: plant_microbiome_ecotypes] It also suggests HGT-mediated acquisition followed by core stabilization [src: plant_microbiome_ecotypes], so acquisition and core status are not exclusive in its reading.
- Metal genes: the DvH pattern suggests accessory, mobile resistance [src: field_vs_lab_fitness], while the atlas finds metal-important genes core-enriched. [src: metal_fitness_atlas] At the 95% threshold no metal KO is core. [src: comprehensive_metal_ecology]
- The DISARM near-baseline core fraction (40.6%) departs from the other defense systems [src: phage_defense_arsenal], but the report attributes it to a detection artefact and not to biology. [src: phage_defense_arsenal]
- Core/accessory classification may not capture functional adaptation, because variable genes may not be those responding to environment. [src: pangenome_openness]

## Open Directions

- Find AMR gene clusters present in both soil and clinical species, and test their nucleotide identity. This would test the acquisition reading directly.
- For species sampled across decades, test whether the accessory AMR fraction has increased over time.
- Combine the environment-AMR profiles with amr_fitness_cost to ask whether clinically enriched AMR genes cost more because they are recent, or less because of strong selection.
- When genomad_mobile_elements is available, test whether accessory AMR clusters in clinical species associate with mobile elements.
- Repeat the core/accessory comparisons with species restricted to large genome counts, to remove the threshold imprecision.
- Compare the recent-to-ancient gain ratio of PGP genes and metal KOs with the CRISPR-Cas and housekeeping controls, to test the vertical-inheritance reading of core PGP genes.
- Rerun the DISARM cluster classification with a Pfam anchor that excludes housekeeping SNF2 helicases, to see whether DISARM falls in the accessory group with the other defense systems.
- Test whether standalone pqqD copies sit on mobile elements or in recent-gain clades, to check the horizontal-spread reading of that outlier.
- Compute the plant-marker core fractions with one marker definition (cluster-based and Pfam-based), to explain why nitrogen fixation is 72.3% core in one analysis and NifH PF00142 is 32.4% core in another.
- Rerun the plant-cohort core/accessory comparison within single genera such as Pseudomonas, to test whether taxonomic scope explains the disagreement with Loper et al.
