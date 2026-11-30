---
type: "Summary"
description: "Summary of the project Polyhydroxybutyrate Granule Formation Pathways — Distribution Across Clades and Environmental Selection."
doc_type: "short"
full_text: "sources/phb_granule_ecology__REPORT.md"
---
# Polyhydroxybutyrate Granule Formation Pathways — Distribution Across Clades and Environmental Selection

This report asks where polyhydroxybutyrate (PHB) synthesis genes occur across 27,690 species in the KBase Data Lakehouse pangenome, and whether they are enriched in feast/famine environments. Its main answer is that PHB pathways are widespread but concentrated in a few lineages, and that they are enriched in variable habitats, a result that holds within genome-size quartiles. The niche-breadth association, by contrast, weakens and reverses sign after the genome-size control. [src: phb_granule_ecology]

## Key Findings

### PHB pathways are common but phylogenetically concentrated
The 6,067 phaC-carrying species span 95 of 142 GTDB phyla but cluster in a few lineages. Across 27,690 GTDB species, 21.9% carry phaC and 21.7% have a complete PHB pathway. The report reads this near-identity as meaning that nearly all phaC carriers also have the upstream enzymes. Prevalence is very high in some Pseudomonadota orders and zero in several phyla. The evidence is strong as a description of annotated gene content. It depends on eggNOG KEGG ortholog (KO) calls, which are weak for some genes: phaR was absent from all species, and the "precursors-only" category likely overestimates partial capability. [src: phb_granule_ecology] See also [[concepts/phylogenetic-distribution-of-phb-synthesis-across-bacteria-and-archaea]].

### Environmental enrichment supports the feast/famine hypothesis
PHB presence is associated with environmental variability category (chi2 = 1,656.36, dof = 2), which the report says strongly supports H1a. Prevalence falls from plant (44%) and soil (43.6%) to clinical (7.4%) and animal (3.3%) habitats. The enrichment remains in all four genome-size quartiles, at 1.4–4.6x. The report nonetheless does not treat the hypothesis as necessarily the sole driver. The report notes that phylogenetically controlled analyses would further strengthen the findings by accounting for shared ancestry. [src: phb_granule_ecology] See [[concepts/environmental-variability-and-storage-polymer-pathway-enrichment-feast-famine-hypothesis]].

### Niche breadth is largely a genome-size artefact
The niche-breadth analysis uses AlphaEarth embeddings, 64-dimensional vectors of environmental context, for 2,008 species. The raw PHB comparison of embedding variance gives Mann-Whitney p = 1.88 x 10^-6, and PHB-positive species appear to occupy broader niches. They also have larger genomes, and genome size itself correlates with niche breadth. Controlling for genome size changes the Spearman association from rho = 0.106 to rho = -0.047, a 56.3% reduction with sign reversal. The report concludes that H1b is substantially confounded by genome size and cannot independently support the feast/famine hypothesis. This limits the feast/famine case: the stronger evidence is the habitat enrichment, which persists across genome-size quartiles. [src: phb_granule_ecology] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

### Within-phyla heterogeneity, horizontal transfer and metagenomic support
Family-level tests on 248 families (Fisher's exact, Bonferroni-corrected) show mixed results: enriched, depleted and non-significant families all occur. The report finds a putative horizontal gene transfer (HGT) signal for phaC, with 311 potential acquisition events in families with <20% phaC prevalence. This signal comes from a core/accessory proxy, not a gene tree, so it is indirect. NMDC metagenomes give significant but modest support (H1c). The genus-level comparison is stronger (693 genera matched, p = 8.41 x 10^-22) than the abiotic correlations (|rho| < 0.12). The genus test depends on mapping community taxa to pangenome genera. [src: phb_granule_ecology]

## Prevalence and phylogenetic distribution of PHB pathways

The 6,067 phaC-carrying species span 95 of 142 GTDB phyla but concentrate in a few lineages. Prevalence is very high in some Pseudomonadota orders and zero in several phyla. [src: phb_granule_ecology] The evidence comes from annotation-based gene detection (eggNOG KEGG orthologs, KOs), so it carries the annotation caveats given below.

### Overall prevalence

Across 27,690 GTDB species, 21.9% carry phaC, the PHA (polyhydroxyalkanoate) synthase that is the committed step of PHB biosynthesis. 21.7% have a complete PHB pathway, defined as phaC plus phaA/phaB. The report reads the near-identical figures as showing that virtually all phaC-carrying species also have the upstream biosynthetic enzymes. It describes 21.9% as the first precise estimate across the full tree. It frames the census as quantitative, extending Anderson & Dawes (1990), who catalogued PHB occurrence qualitatively across bacterial genera. [src: phb_granule_ecology]

### Gene discovery

Querying the pangenome eggNOG annotations for six PHB pathway KOs found 118,513 gene clusters across 19,496 species. Five of the six KOs were detected [src: phb_granule_ecology]:

| Gene | KO | Clusters | Species | Role |
|---|---|---|---|---|
| phaA | K00626 | 86,318 | 17,969 | beta-ketothiolase (pleiotropic) [src: phb_granule_ecology] |
| phaC | K03821 | 11,792 | 6,067 | PHA synthase [src: phb_granule_ecology] |
| phaB | K00023 | 9,617 | 6,977 | acetoacetyl-CoA reductase (pleiotropic) [src: phb_granule_ecology] |
| phaP | K14205 | 6,130 | 4,571 | phasin [src: phb_granule_ecology] |
| phaZ | K05973 | 4,656 | 3,151 | PHB depolymerase [src: phb_granule_ecology] |
| phaR | K18080 | 0 | 0 | transcriptional regulator [src: phb_granule_ecology] |

### Pathway completeness classes

Species fell into five classes: complete (6,005), synthase-only (62), precursors-only (12,869), accessory-only (555) and absent (8,199). [src: phb_granule_ecology]

Two caveats limit these classes.
- The large precursors-only class (46.5% of species) reflects phaA and phaB acting in general fatty acid and thiolase metabolism beyond PHB. [src: phb_granule_ecology] The report says it likely overestimates partial PHB capability. [src: phb_granule_ecology]
- phaR was absent from all 27K species. The report suggests poor annotation coverage or misassignment, so K18080 may be underrepresented in eggNOG. [src: phb_granule_ecology]

### Phylogenetic concentration

The 6,067 phaC-carrying species span 95 of 142 GTDB phyla but concentrate in a few lineages. Pseudomonadota alone accounts for 74.9% of them (4,544/6,067), driven by high prevalence across Alpha- and Gammaproteobacteria orders. The five most PHB-enriched phyla (Pseudomonadota, Myxococcota, Halobacteriota, Thermoproteota and Desulfobacterota) hold 4,544, 83, 89, 65 and 70 phaC-positive species respectively, while making up 30.4% of total species diversity. [src: phb_granule_ecology]

| Phylum | PHB prevalence |
|---|---|
| Pseudomonadota | 60.9% (4,544/7,456) [src: phb_granule_ecology] |
| Myxococcota | 52.9% (83/157) [src: phb_granule_ecology] |
| Halobacteriota | 34.4% (89/259) [src: phb_granule_ecology] |
| Thermoproteota | 27.9% (65/233) [src: phb_granule_ecology] |
| Desulfobacterota | 21.9% (70/319) [src: phb_granule_ecology] |
| Actinomycetota | 18.5% (587/3,172) [src: phb_granule_ecology] |
| Patescibacteria | 0.4% (4/981) [src: phb_granule_ecology] |

The report calls the Patescibacteria figure consistent with reduced genomes and limited metabolic capacity. [src: phb_granule_ecology]

Several major phyla lack PHB entirely: Campylobacterota (0/271), Gemmatimonadota (0/102), Nanoarchaeota (0/135) and Marinisomatota (0/90). [src: phb_granule_ecology]

Concentration is also strong at order level. 23 orders with more than 20 species exceed 50% phaC prevalence. The leaders are Azospirillales and Rhodospirillales (both 100%), Caulobacterales (99.3%) and Sphingomonadales (95.9%). In contrast, 117 orders fall below 10%. Within Pseudomonadota (60.9% overall), order-level prevalence runs from 100% in Azospirillales and Rhodospirillales down to several orders below 10%. [src: phb_granule_ecology]

### Relation to earlier literature

The report cites Pieja et al. (2011), who found lineage-specific PHB capacity in methanotrophs: all Type II positive and all Type I negative. The report also cites Han et al. (2010) for PHA synthase diversity in haloarchaea. It says its 34.4% phaC prevalence in Halobacteriota quantifies the scale of archaeal PHA capacity. [src: phb_granule_ecology]

## Environmental enrichment and the feast/famine hypothesis

The report asked whether polyhydroxybutyrate (PHB) pathway genes are enriched in temporally variable "feast/famine" environments. Across 27,690 species with classified primary environments, PHB presence is associated with environmental variability category, and the report states that this strongly supports its hypothesis H1a. The gradient runs from plant and soil habitats down to animal-associated ones. The report itself says the hypothesis is not necessarily the sole driver of PHB distribution. [src: phb_granule_ecology] For related cross-project context, see [[concepts/environmental-variability-and-storage-polymer-pathway-enrichment-feast-famine-hypothesis]].

### Environmental gradient in phaC prevalence

Environment metadata covered 293,050 genomes spanning all 27,690 species. The report harmonized NCBI isolation_source, env_broad_scale, env_local_scale and host fields into 11 environment categories. [src: phb_granule_ecology] The list gives phaC prevalence by primary environment, with the report's expected variability class.

- Plant-associated: 625 species, 44.0% phaC prevalence, high expected variability. [src: phb_granule_ecology]
- Soil: 1,484 species, 43.6%, high. [src: phb_granule_ecology]
- Wastewater/engineered: 1,124 species, 34.5%, high. [src: phb_granule_ecology]
- Freshwater: 3,263 species, 25.5%, moderate. [src: phb_granule_ecology]
- Sediment: 1,020 species, 20.1%, moderate. [src: phb_granule_ecology]
- Marine: 3,010 species, 18.7%, low. [src: phb_granule_ecology]
- Human associated: 1,237 species, 11.1%, low. [src: phb_granule_ecology]
- Human clinical: 2,472 species, 7.4%, low. [src: phb_granule_ecology]
- Animal associated: 3,711 species, 3.3%, low. [src: phb_granule_ecology]

PHB presence was associated with environmental variability category (chi2 = 1,656.36, p ~ 0, dof = 2). The report says this strongly supports H1a: PHB pathway genes are enriched in clades from temporally variable feast/famine environments and depleted in stable or host-associated ones. The report calls the gradient from high-variability plant (44%) and soil (43.6%) to low-variability clinical (7.4%) and animal (3.3%) environments a >10-fold difference in PHB prevalence. It restates the gradient with wastewater at 34.5% and marine at 18.7%. It also gives the plant-to-animal contrast (44% versus 3.3%) as a >10-fold difference. [src: phb_granule_ecology]

### Interpretation: the feast/famine hypothesis

The classical feast/famine hypothesis of Dawes & Senior (1973) proposes that PHB is most advantageous under temporal carbon fluctuation. The report calls its analysis the first pan-bacterial genomic test of this hypothesis, across 27,690 species, and says the data strongly support it. It interprets the pattern as genomic evidence that environmental variability has been a major selective driver of PHB pathway maintenance and acquisition. It describes this as an extension from experimental observations in individual species, such as *Cupriavidus necator* competition experiments, to a tree-of-life-scale pattern. It frames the plant-versus-animal contrast as evidence for the hypothesis at evolutionary timescales. [src: phb_granule_ecology]

### Literature context

- Mason-Jones et al. (2023) showed that intracellular carbon storage, including PHB, in soil is a significant carbon pool of 0.19-0.46x extractable microbial biomass. [src: phb_granule_ecology]
- Viljakainen & Hug (2021) mapped PHA (polyhydroxyalkanoate) depolymerase genes across 3,078 metagenomes. They found the highest frequency in wastewater and the lowest in marine environments. [src: phb_granule_ecology] The report says its synthesis-gene analysis shows the same environmental gradient from the production side. [src: phb_granule_ecology]
- Obruca et al. (2018, 2020) and Muller-Santos et al. (2021) documented that PHB confers multi-stress resistance (UV, osmotic, oxidative, temperature, freezing) beyond carbon storage. [src: phb_granule_ecology] From this the report proposes, as a hypothesis, that PHB may enable broader niche occupation through general stress protection, not just carbon buffering. [src: phb_granule_ecology]

### Limits on this result

The report assigns "other_unknown" as primary environment to 34.9% of species. It states that the enrichment results may therefore underestimate the true signal. PHB also serves functions beyond carbon storage, including stress resistance, redox balance and cryoprotection. [src: phb_granule_ecology]

## Niche breadth and the genome size confound

The report asked whether PHB (polyhydroxybutyrate)-positive species occupy broader environmental niches, and whether genome size explains that link. The raw association is significant, but it largely disappears after controlling for genome size. The report concludes that the niche-breadth result (H1b) cannot independently support the feast/famine hypothesis. The separate environmental-enrichment result (H1a) holds within every genome-size quartile. The report's evidence is correlational, drawn from species-level analyses. [src: phb_granule_ecology]

### Raw niche-breadth association

Niche breadth was measured with [[entities/alphaearth-environmental-embeddings]], which are 64-dimensional vectors capturing environmental context. The analysis covers 2,008 species with sufficient genome representation, defined as a minimum of 5 genomes per species with embeddings. The report uses within-species embedding variance as a proxy for niche breadth. [src: phb_granule_ecology]

PHB-positive species (phaC present) had median embedding variance 0.3295 (n = 531). PHB-negative species (phaC absent) had 0.2472 (n = 1,477). The Mann-Whitney test gave U = 446,546 and p = 1.88 x 10^-6. The difference persisted when the analysis was restricted to phyla containing both PHB-positive and PHB-negative species. [src: phb_granule_ecology]

### Genome size explains most of the association

PHB-positive species have much larger genomes than PHB-negative species. The medians are 4.34 Mbp and 2.44 Mbp, with rank-biserial r = -0.592. Genome size also correlates with niche breadth (rho = 0.302, p = 1.5e-43). This is a **limit** on the raw result. The report notes that larger genomes encode more metabolic pathways in general, and PHB is one of many pathways enriched in larger-genome species. [src: phb_granule_ecology]

Partial Spearman correlation controlling for genome size moved the PHB–niche breadth association from rho = 0.106 (p = 1.77e-06) to rho = -0.047 (p = 0.037). That is a 56.3% reduction with a sign reversal. The report therefore calls the apparent association largely a genome-size artefact. It names genome size, not PHB specifically, as the primary correlate of niche breadth. Niche breadth measured by embedding variance scales with genome size (rho = 0.302). [src: phb_granule_ecology]

The report also proposes a causal chain: environment variability → genome size → metabolic pathway count → PHB presence. On this view PHB presence is partly a downstream consequence of genome size, not an independent adaptation. This is the report's interpretation, not a tested result. It describes the collapse of the association as consistent with this framework. [src: phb_granule_ecology] See also [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

### Environmental enrichment survives genome-size stratification

The report treats H1a, enrichment of PHB in high-variability environments, as the more direct test of the feast/famine hypothesis. [src: phb_granule_ecology] It tested H1a within genome-size quartiles. Enrichment was positive in all four quartiles (phaC prevalence in high- versus low-variability environments):

| Quartile | Genome size (Mbp) | High-variability | Low-variability | Enrichment | p | Claim |
|---|---|---|---|---|---|---|
| Q1 (smallest) | 0.4 – 1.8 | 10.7% | 2.5% | 4.4x | 1.18 x 10^-11 | [src: phb_granule_ecology] |
| Q2 | 1.8 – 2.5 | 18.5% | 4.0% | 4.6x | 3.25 x 10^-47 | [src: phb_granule_ecology] |
| Q3 | 2.5 – 3.7 | 34.3% | 10.9% | 3.1x | 4.17 x 10^-70 | [src: phb_granule_ecology] |
| Q4 (largest) | 3.7 – 14.0 | 50.9% | 37.4% | 1.4x | 3.21 x 10^-14 | [src: phb_granule_ecology] |

Fold enrichment ranged from 1.4 to 4.6x, with all p ≤ 1.18 x 10^-11. The report concludes that this signal is independent of genome size. It interprets the result as environmental selection for PHB beyond the general genome-size effect, supporting feast/famine selection as a specific force rather than a mere consequence of metabolic versatility. The enrichment is weakest in the largest quartile (1.4x). [src: phb_granule_ecology] See [[concepts/environmental-variability-and-storage-polymer-pathway-enrichment-feast-famine-hypothesis]].

### Literature context

The report cites outside work to frame the confound.
- Genome size scales linearly with metabolic enzyme count (r > 0.9; Vieira-Silva & Rocha 2010). [src: phb_granule_ecology]
- Genome size predicts habitat breadth in soil bacteria (Barberán et al. 2014). [src: phb_granule_ecology]
- Fluctuating environments select for larger genomes (Bentkowski et al. 2015). [src: phb_granule_ecology]
- Stable oligotrophic environments select for streamlined genomes that shed optional pathways including PHB, glycogen and polyphosphate storage (Giovannoni et al. 2005, 2014). [src: phb_granule_ecology]
- Gibbons et al. (2021) showed that metabolically flexible habitat generalists dominate frequently disturbed ecosystems. [src: phb_granule_ecology]

The report proposes that PHB may contribute to metabolic flexibility enabling environmental generalism. It made this proposal in the context of the raw, unadjusted result. The genome-size control above limits that reading. [src: phb_granule_ecology]

### Coverage and confounding limits

- Only 28% of genomes (83K/293K) have AlphaEarth embeddings. This may skew the niche-breadth analysis toward better-sampled lineages. [src: phb_granule_ecology]
- The 2,008 species analyzed represent 7.2% of total species diversity. [src: phb_granule_ecology]
- PHB presence correlates with phylogeny and genome size (PHB-positive median 4.34 Mbp versus PHB-negative median 2.44 Mbp). [src: phb_granule_ecology]
- The median genome sizes of PHB-positive and PHB-negative species are 4.34 and 2.44 Mbp, a difference of 1.9 Mbp. [src: phb_granule_ecology]

## Family-level enrichment and horizontal transfer of phaC

Within phyla, PHB (polyhydroxybutyrate) prevalence differs across families, with some families enriched and others depleted. The report also finds a putative horizontal gene transfer (HGT) signal for phaC. The family-level result comes from Fisher's exact tests on 248 families. The HGT signal rests on a core/accessory proxy rather than a gene tree, so it is indirect evidence. [src: phb_granule_ecology]

### Family-level enrichment

Fisher's exact tests with Bonferroni correction at alpha = 0.05 covered 248 families with at least 10 species. Of these, 41 were enriched, 62 were depleted and 145 were not significant. [src: phb_granule_ecology]

Enriched families are concentrated in Pseudomonadota. The report lists these Pseudomonadota families: Burkholderiaceae, Burkholderiaceae_B, Rhodocyclaceae, Caulobacteraceae, Sphingomonadaceae, Xanthobacteraceae, Rhodanobacteraceae and Legionellaceae. [src: phb_granule_ecology] Enriched families also occur in other phyla:
- Actinomycetota: Mycobacteriaceae and Nocardioidaceae. [src: phb_granule_ecology]
- Halobacteriota: Haloarculaceae and Natrialbaceae. [src: phb_granule_ecology]
- Thermoproteota: Nitrosopumilaceae. [src: phb_granule_ecology]
- Cyanobacteriota: Microcystaceae. [src: phb_granule_ecology]
- Bacillota: Bacillaceae_G. [src: phb_granule_ecology]

Enriched families skew toward freshwater (5/41) and wastewater (3/41). Depleted families skew toward marine (18/62) and host-associated (12/62) environments. This reading is limited because the "other_unknown" category dominates (30/41 enriched, 26/62 depleted). The report attributes this to sparse environmental metadata. [src: phb_granule_ecology]

### Signal of horizontal transfer

The report identifies 311 potential phaC acquisition events. These are species that carry phaC although their family has under 20% phaC prevalence. It also identifies 278 potential loss events, which are species lacking phaC in families with over 80% prevalence. [src: phb_granule_ecology]

The report uses pangenome status as a proxy. A gene cluster is core if it is present in more than 90% of genomes within a species, and accessory otherwise. Among the 311 discordant species, 60.1% carry phaC as accessory, against 32.3% across all phaC-carrying species. The report reads this as strong support for horizontal acquisition, because recently transferred genes may not yet be fixed in the core genome. Overall, 5,371 species carry core phaC and 1,959 carry accessory phaC. Some species carry both types of copy. [src: phb_granule_ecology]

The report gives these families as examples of putative acquisitions, with their family phaC prevalence:
- Lachnospiraceae: 38 putative acquisitions, family prevalence 3.1%. [src: phb_granule_ecology]
- Chitinophagaceae: 22 putative acquisitions, family prevalence 12.4%. [src: phb_granule_ecology]
- Pelagibacteraceae: 13 putative acquisitions, family prevalence 5.3%. [src: phb_granule_ecology]
- Enterobacteriaceae: 11 putative acquisitions, family prevalence 2.3%. [src: phb_granule_ecology]
- Planococcaceae: 10 putative acquisitions, family prevalence 12.8%. [src: phb_granule_ecology]

The report states that the high accessory fractions in SAR324, Bacillota_A and Eremiobacterota suggest these lineages are active recipients of phaC. It reads the spread across Lachnospiraceae, Chitinophagaceae, Pelagibacteraceae and Enterobacteriaceae as showing that HGT is widespread. [src: phb_granule_ecology]

### Relation to the literature

Kalia et al. (2007) and Catone et al. (2014) documented phaC HGT in individual species. The report treats its pangenome result as consistent with those case studies. Cai et al. (2011) showed distinct HGT patterns for different PHA (polyhydroxyalkanoate) pathway genes in Halomonas. The report describes its 311 events, with the 60.1% accessory rate against 32.3% overall, as the first systematic quantification of phaC HGT frequency. It also calls this the first systematic pan-bacterial quantification of ongoing phaC transfer. [src: phb_granule_ecology]

### Limits and proposed work

Core/accessory status is a proxy for transfer. The report proposes reconstructing a phaC gene tree and comparing it with the species tree. That would identify incongruent HGT branches directly. [src: phb_granule_ecology] See also [[concepts/horizontal-transfer-of-storage-pathway-genes-inferred-from-pangenome-core-accessory-status]].

## NMDC metagenomic cross-validation of PHB patterns

The report asked whether PHB (polyhydroxybutyrate) patterns seen in pangenomes also appear in NMDC metagenomes. It found significant but modest support, labelled H1c supported. The genus-level test is stronger than the abiotic correlations. The inference rests on mapping community taxa to pangenome genera, so it is indirect. [src: phb_granule_ecology]

### Taxonomy mapping and PHB scores

The report mapped 3,014/3,492 (86.3%) NMDC taxon columns to GTDB genera with known PHB status. Tier 1 used a gtdb_metadata NCBI taxid-to-GTDB-genus bridge for 2,336 columns. Tier 2 used direct genus matching through taxonomy_dim for 678 additional columns. The bridge used the table kbase_ke_pangenome.gtdb_metadata. For each of 6,365 NMDC metagenomic samples, the PHB inference score was the abundance-weighted sum of genus-level phaC prevalence. A median 87.2% of taxonomic abundance was matched to pangenome genera. The report drew on the nmdc_arkin tables study_table, abiotic_features, taxonomy_features, taxonomy_dim, kegg_ko_terms, metabolomics_gold, trait_features and embedding_metadata. [src: phb_granule_ecology]

### Genus-level cross-validation

The genus-level test gave the stronger support. In it, 693 genera matched between pangenomes and NMDC metagenomes. PHB-high genera (at least 50% phaC prevalence) were more abundant in NMDC samples than PHB-low genera (Mann-Whitney p = 8.41 x 10^-22). The top PHB-high genera by NMDC abundance were Mycobacterium, Pseudomonas, Cupriavidus, Burkholderia and Methylobacterium. The report describes all five as well-characterized PHB producers. [src: phb_granule_ecology]

### Abiotic correlations

Inferred PHB capacity correlated significantly with several abiotic variables, but every effect was small (|rho| < 0.12). [src: phb_granule_ecology] The values below are Spearman correlations.

| Variable | rho | p |
|---|---|---|
| Depth | -0.119 | 1.14 x 10^-21 [src: phb_granule_ecology] |
| Temperature | +0.088 | 1.86 x 10^-12 [src: phb_granule_ecology] |
| Maximum depth | +0.076 | 1.15 x 10^-9 [src: phb_granule_ecology] |
| Minimum depth | -0.055 | 1.05 x 10^-5 [src: phb_granule_ecology] |
| pH | +0.049 | 7.95 x 10^-5 [src: phb_granule_ecology] |
| Ammonium nitrogen | +0.044 | 4.49 x 10^-4 [src: phb_granule_ecology] |

The report restates the depth and temperature results in its feast/famine discussion: rho = -0.12 (p = 1.1e-21) for depth and rho = 0.09 (p = 1.9e-12) for temperature. [src: phb_granule_ecology] See [[concepts/environmental-variability-and-storage-polymer-pathway-enrichment-feast-famine-hypothesis]].

The report reads the negative depth correlation as consistent with the feast/famine hypothesis. Its reasoning is that surface environments have more variable carbon inputs than the deep subsurface, and shallower communities carry higher inferred PHB capacity. It reads the positive temperature correlation as consistent with higher metabolic turnover and more dynamic carbon cycling in warmer environments. [src: phb_granule_ecology] These are interpretations, not direct tests.

### Caveats and proposed work

- The report attributes the modest effect sizes to NMDC abiotic measurements being point-in-time snapshots, not measures of temporal variability. [src: phb_granule_ecology] This also limits direct tests of the feast/famine hypothesis. [src: phb_granule_ecology]
- NMDC studies are biased toward terrestrial and soil environments. They underrepresent the full environmental gradient. [src: phb_granule_ecology]
- Under its Future Directions, the report proposes using the study_table ecosystem columns (ecosystem, ecosystem_category, ecosystem_type, ecosystem_subtype, specific_ecosystem) and env_triads_flattened ENVO terms for richer environmental classification of NMDC samples. [src: phb_granule_ecology]

## Scope, novelty, methods and limits of the PHB survey

The survey covers 27,690 species from the KBase Data Lakehouse pangenome and calls itself the first comprehensive pangenome-scale survey of PHB (polyhydroxybutyrate) pathway distribution across the bacterial tree of life. Its main stated limits are a failed PHA (polyhydroxyalkanoate) synthase class analysis, no phylogenetic control of the environmental enrichment, and mixed genome quality. [src: phb_granule_ecology]

### Scope and novelty

The report integrates phylogenetic distribution, environmental ecology, niche breadth and HGT (horizontal gene transfer) dynamics in one framework. It says prior work was qualitative, limited to individual clades, focused on degradation rather than synthesis, or confined to single-species HGT case studies. The report takes its methods from earlier studies. Mendler et al. (2019, AnnoTree) supplied the framework for GTDB-based functional trait mapping, and Szabo et al. (2023) supplied the framework for pangenome core/accessory analysis. The study applies both to one metabolic pathway. [src: phb_granule_ecology] These novelty statements are the report's own. See [[concepts/phylogenetic-distribution-of-phb-synthesis-across-bacteria-and-archaea]] for the distribution results.

### Data sources

PHB gene identification, taxonomy, environment metadata and environmental embeddings come from the `kbase_ke_pangenome` tables `eggnog_mapper_annotations`, `gene_cluster`, `gtdb_species_clade`, `pangenome`, `genome`, `ncbi_env` and `alphaearth_embeddings_all_years`. [src: phb_granule_ecology] See also [[entities/kbase-ke-pangenome]].

### Limits

- **PHA synthase classes.** This analysis failed. The code expected Pfam accession IDs (identifiers) PF00561 and PF07167. The eggNOG PFAMs column instead gives domain names, Abhydrolase_1 and PhaC_N. All 11,792 phaC clusters therefore fell into "other_pfam". The report says this remains a limitation. [src: phb_granule_ecology] The class results are therefore unavailable. This is an annotation-format problem; see [[concepts/annotation-based-gene-detection-limits-in-pangenome-trait-surveys]].
- **Phylogenetic control.** The H1a environmental enrichment is robust to genome size stratification. The report says phylogenetically controlled analyses, such as phylogenetic logistic regression, would strengthen the findings by accounting for shared ancestry. [src: phb_granule_ecology]
- **Genome quality.** The pangenome includes both complete genomes and MAGs, which may have variable gene detection rates. [src: phb_granule_ecology]

### Proposed next analyses

- Map PF00561 to Abhydrolase_1 (Class I/II) and PF07167 to PhaC_N (Class III/IV). This would allow proper classification of the 11,792 phaC clusters. [src: phb_granule_ecology]
- Apply phylogenetic logistic regression or phylogenetic independent contrasts to separate environmental selection from phylogenetic inertia in PHB distribution. [src: phb_granule_ecology]
- Query the Fitness Browser in the KBase Data Lakehouse for phaC mutant fitness phenotypes. The test is whether phaC confers measurable fitness advantages under carbon-variable conditions. [src: phb_granule_ecology]
- Use the full 64-dimensional AlphaEarth embeddings, not just variance, with dimensionality reduction. This would map PHB+ and PHB- species in environmental space and identify the axes that differentiate them. [src: phb_granule_ecology]

## Data files, notebooks and scripts

The report provides data tables and notebooks covering gene discovery through NMDC cross-validation. [src: phb_granule_ecology]

### Data tables

The tables sit at gene-cluster, species, order, family and genus level. The gene-cluster table, `data/phb_gene_clusters.tsv`, has 118,513 rows of PHB-related gene clusters with KEGG ortholog (KO), species and core/accessory status. The species-level table, `data/phb_species_summary.tsv`, has 19,496 rows and records pathway status as complete, partial or absent. `data/phb_by_taxonomy.tsv` has 27,690 rows and merges taxonomy with PHB status. `data/phb_by_order.tsv` has 1,058 rows of prevalence by order. `data/subclade_enrichment.tsv` has 248 rows of family-level Fisher's exact test results. [src: phb_granule_ecology]

Environment and confounder tables:
- `data/species_environment.tsv` has 27,690 rows. [src: phb_granule_ecology]
- `data/phb_embedding_analysis.tsv` has 2,008 rows with AlphaEarth embedding variance, genome size and PHB status. [src: phb_granule_ecology]
- `data/species_genome_size.tsv` has 27,690 rows. [src: phb_granule_ecology]

NMDC cross-validation tables:
- `data/nmdc_phb_prevalence.tsv` has 6,365 rows of sample PHB inference scores. [src: phb_granule_ecology]
- `data/nmdc_abiotic_correlations.tsv` has 21 rows of Spearman correlations. [src: phb_granule_ecology]
- `data/pangenome_vs_metagenome.tsv` has 693 rows at genus level. [src: phb_granule_ecology]

`data/phaC_class_distribution.tsv` has 6,067 rows, and all of them are labelled "other_pfam". [src: phb_granule_ecology]

### Notebooks

Notebooks 01 to 05 cover gene discovery, phylogenetic mapping, environmental correlation, NMDC cross-validation and subclade enrichment. `01b_fix_remaining_cells.ipynb` completes the NB01 cells that errored on first run. [src: phb_granule_ecology]

## Caveats and Open Work

- **Failed PHA synthase class analysis:** all 11,792 phaC clusters were classified "other_pfam", because eggNOG gives domain names, not Pfam accession IDs. The report says this remains a limitation. [src: phb_granule_ecology]
- **Metadata sparsity:** 34.9% of species have "other_unknown" as primary environment, so enrichment may underestimate the true signal. [src: phb_granule_ecology]
- **AlphaEarth coverage:** only 28% of genomes (83K/293K) have embeddings, which may skew niche breadth toward better-sampled lineages. [src: phb_granule_ecology]
- **NMDC limits:** its abiotic values are point-in-time measurements rather than measures of temporal variability, which limits direct testing of the feast/famine hypothesis. NMDC studies are also biased toward terrestrial/soil environments. [src: phb_granule_ecology]
- **Genome quality:** the pangenome mixes complete genomes and MAGs, which may differ in gene detection rates. [src: phb_granule_ecology]
- **Proposed next steps:** phylogenetic logistic regression or independent contrasts for the environmental analysis [src: phb_granule_ecology], and a phaC gene tree to identify incongruent HGT branches directly. [src: phb_granule_ecology]

## Slots Into

- [[concepts/phylogenetic-distribution-of-phb-synthesis-across-bacteria-and-archaea]]: phaC is found in 95 of 142 phyla but is concentrated, with Campylobacterota, Gemmatimonadota, Nanoarchaeota and Marinisomatota entirely lacking PHB. [src: phb_granule_ecology]
- [[concepts/environmental-variability-and-storage-polymer-pathway-enrichment-feast-famine-hypothesis]]: PHB is enriched in variable habitats, robust to genome-size quartiles. [src: phb_granule_ecology]
- [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]]: the niche-breadth association reverses sign after controlling for genome size. [src: phb_granule_ecology]
- [[concepts/horizontal-transfer-of-storage-pathway-genes-inferred-from-pangenome-core-accessory-status]]: the putative phaC HGT signal rests on a core/accessory proxy. [src: phb_granule_ecology]
- [[concepts/metagenome-based-cross-validation-of-genomic-trait-predictions]]: NMDC genus-level abundance supports the pangenome pattern. [src: phb_granule_ecology]
- [[concepts/annotation-based-gene-detection-limits-in-pangenome-trait-surveys]]: phaR is absent from the annotations and the PHA synthase class analysis failed. [src: phb_granule_ecology]
