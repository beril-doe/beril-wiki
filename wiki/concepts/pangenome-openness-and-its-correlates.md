---
type: "Concept"
description: "Whether open versus closed pangenomes relate to AMR load, CAZyme density, pathway variation or environmental versus phylogenetic structuring of gene content, including limits of single-metric summaries; stops at species-level correlations."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Pangenome openness and its correlates

This page asks whether open pangenomes go with higher AMR (antimicrobial resistance) load, CAZyme (carbohydrate-active enzyme) density or pathway variation. It also asks whether they go with environmental or phylogenetic structuring of gene content. Pathway variability is the clearest correlate of openness, with a partial Spearman rho of 0.530 after controlling for genome count [src: pathway_capability_dependency], and the signal held across 18/21 phylogenetic groups. [src: discoveries] The AMR and CAZyme correlations are weaker and differ by lineage: the overall AMR correlation is near zero (rho=0.006) [src: amr_pangenome_atlas], and the CAZyme correlation is modest (ρ = 0.153) and sits beside a genome_count correlation with cloud_fraction of ρ = 0.913. [src: cazyme_pangenome_ecology] Openness does not predict whether environment or phylogeny dominates gene content. [src: pangenome_openness] Openness also correlates negatively with plant growth promoting (PGP) gene richness. [src: pgp_pangenome_ecology] See [[entities/pangenome-openness]] and [[entities/spearman-rank-correlation]] for the metric and the test.

## Literature Context

The two candidate papers are abstracts only, and both treat pangenome openness as a quantity that can be linked to biology. Neither tests the species-level correlates this page covers: AMR load, CAZyme density, pathway variation and environment versus phylogeny effects.

The Staphylococcus aureus study examined intra-species lineages, called clonal complexes (CCs). It reports that CCs differ widely in pangenome size, structure and gene flow, shaped by both genetic and ecological barriers to horizontal gene transfer (HGT) [PMID 41686637](https://pubmed.ncbi.nlm.nih.gov/41686637/). Openness for each CC varied remarkably and correlated strongly with host-species promiscuity. The CCs were also defined by horizontally acquired defense systems, and changes in type I restriction-modification repertoire were linked to subpopulation divergence [PMID 41686637](https://pubmed.ncbi.nlm.nih.gov/41686637/). Only the abstract was available, so effect sizes and sample sizes are not stated here. The authors name host ecology as a major driver of accessory genome variation.

PanBGC applies pangenome concepts to biosynthetic gene clusters. It treats each gene cluster family as a population and sorts genes into core, accessory and unique classes with openness metrics. It was applied to over 250 000 BGCs from more than 35 000 genomes, covering more than 80 000 families [PMID 41403705](https://pubmed.ncbi.nlm.nih.gov/41403705/). Most families had closed gene repertoires but high compositional variability. Gene reshuffling, not acquisition of new genes, was the dominant driver of diversity within families [PMID 41403705](https://pubmed.ncbi.nlm.nih.gov/41403705/).

The corpus's results sit as follows.

- **Ecology and openness.** The S. aureus result, with openness tracking host promiscuity, is partly consistent with the corpus's niche-breadth correlation (r=0.324) and its negative link to plant growth promoting gene richness (ρ = −0.195), which the report reads as stable specialized niches. The papers differ in scale: lineages within one species versus 11,272 species. This is therefore consistent in direction and does not directly test the same claim. It is in tension with the corpus null, where openness showed no significant relationship with the environment effect (rho=-0.05) or the phylogeny effect (rho=0.03). The two use different measures and units, so I do not resolve the difference. The S. aureus work suggests that ecological structure may show up within a species or lineage and not in cross-species summaries.
- **Defense systems.** The S. aureus finding that defense systems shape accessory variation is relevant to the proposed follow-up of stratifying by gene function, such as V (defense) and L (mobile) categories. It supports that follow-up as a hypothesis, but the corpus has not tested it.
- **Gene reshuffling.** The PanBGC finding that composition changes can outweigh gene acquisition parallels the corpus's null between openness and recent between-species gene gains. That null was attributed to the two measuring distinct phenomena. This is consistent in spirit only, because the PanBGC units are gene cluster families and the corpus units are genera and species.
- **Novel parts.** Neither paper addresses AMR load, CAZyme density, the sampling-depth confound (ρ = 0.913) or the pathway-variability correlation (rho=0.327). Those corpus findings are novel relative to these candidates.

## AMR load

Openness tracks AMR count within phyla but not across all bacteria. Overall, the correlation is near zero (rho=0.006), which the report reads as phylogeny dominating the signal. Within phyla, openness correlates positively with AMR count in 8/10 tested phyla. The strongest are Bacillota (rho=0.219, p=1.0e-16) and Bacillota_C (rho=0.374, p=3.1e-5). [src: amr_pangenome_atlas]

AMR load itself differs by lineage. Gammaproteobacteria contain 45% of all AMR clusters (37,752/83,008). Genus-level counts per species are Klebsiella 206, Salmonella 198, Citrobacter 134 and Enterobacter 93. The top hotspot families are Enterobacteriaceae (37.5 AMR/species) and Staphylococcaceae (37.3 AMR/species). Both are dominated by clinical pathogens. [src: amr_pangenome_atlas]

- Pseudomonadota: 4,992 species with AMR, 42,904 total AMR, 8.6 mean AMR/sp, 67.0% of species with AMR. [src: amr_pangenome_atlas]
- Bacillota: 1,401 species with AMR, 12,614 total AMR, 9.0 mean AMR/sp, 65.3% of species with AMR. [src: amr_pangenome_atlas]
- Actinomycetota: 2,036 species with AMR, 9,027 total AMR, 4.4 mean AMR/sp, 64.2% of species with AMR. [src: amr_pangenome_atlas]
- Bacillota_A: 2,254 species with AMR, 8,776 total AMR, 3.9 mean AMR/sp, 57.5% of species with AMR. [src: amr_pangenome_atlas]
- Bacteroidota: 1,835 species with AMR, 5,458 total AMR, 3.0 mean AMR/sp, 50.6% of species with AMR. [src: amr_pangenome_atlas]

AMR variability within species runs the other way. It weakly anti-correlates with openness (Spearman rho = -0.193, p = 2.2e-12). The report proposes that open-pangenome species accumulate rare or singleton AMR genes below the 5% threshold, which deflates the variability index. [src: amr_strain_variation, discoveries] This is a proposed explanation, not a tested one. The atlas report also proposes using phylogenetic tree distances to estimate AMR gene gain and loss rates, to ask whether acquired resistance genes are gained faster than lost. [src: amr_pangenome_atlas] A proposed pangenome rarefaction of AMR would need a species-level AMR table stratified by genome count. [src: microbeatlas_metal_ecology]

A prophage report adds a caveat on the link between prophages, AMR and openness. Its species-level H2 association does not prove phage-mediated AMR transfer, because species with open pangenomes may independently accumulate both prophages and AMR genes. [src: prophage_amr_comobilization]

## CAZyme density

CAZyme density has a modest positive correlation with pangenome cloud fraction across n = 9,347 species with ≥3 genomes (Spearman ρ = 0.153, p < 10^-50). After controlling for genome size and genome count, it drops to ρ = 0.101. The report calls the signal real but modest and concentrated in carbohydrate-specialist lineages. [src: cazyme_pangenome_ecology]

Within phyla, three show significant correlations after Benjamini-Hochberg (BH) correction, and the remaining 7/10 tested phyla do not. [src: cazyme_pangenome_ecology]

- Bacillota_A: 939 species, ρ = 0.288, BH p = 2.2 × 10^-18, significant. [src: cazyme_pangenome_ecology]
- Bacteroidota: 1,618 species, ρ = 0.147, BH p = 1.3 × 10^-8, significant. [src: cazyme_pangenome_ecology]
- Firmicutes_A: 1,625 species, ρ = 0.105, BH p = 7.8 × 10^-5, significant. [src: cazyme_pangenome_ecology]
- Pseudomonadota: 1,689 species, ρ = −0.013, BH p = 0.74, not significant. [src: cazyme_pangenome_ecology]
- Actinomycetota: 385 species, ρ = −0.094, BH p = 0.13, not significant. [src: cazyme_pangenome_ecology]
- Firmicutes: 364 species, ρ = 0.065, BH p = 0.30, not significant. [src: cazyme_pangenome_ecology]
- Actinobacteriota: 335 species, ρ = 0.071, BH p = 0.30, not significant. [src: cazyme_pangenome_ecology]
- Thermoplasmatota: 289 species, ρ = 0.112, BH p = 0.13, not significant. [src: cazyme_pangenome_ecology]
- Bacillota: 238 species, ρ = 0.022, BH p = 0.74, not significant. [src: cazyme_pangenome_ecology]
- Verrucomicrobiota: 215 species, ρ = −0.024, BH p = 0.74, not significant. [src: cazyme_pangenome_ecology]

The report suggests CAZymes belong to the accessory gene pool in particular lineages, especially Bacillota_A and Bacteroidota. It reads this as lineage-specific niche-adaptive accessory CAZymes, not a universal pattern. It proposes tracking CAZyme gain and loss across closely related species in different biomes, to distinguish adaptive acquisition from ancestral retention. [src: cazyme_pangenome_ecology]

## PGP gene richness

Species richer in PGP genes have more closed pangenomes. Openness, measured as singleton fraction, correlated negatively with PGP gene richness (Spearman ρ = −0.195, p = 2.0e-97, n = 11,272 species with ≥2 genomes). The report interprets this as consistent with stable, specialized niches rather than generalist HGT-driven (horizontal gene transfer) acquisition. It reads PGP-rich species as having more closed, stable genomes, the signature of ecological specialists rather than generalist HGT recipients. It relates the result to Sentausa & Fournier (2024, PNAS), who showed that plant-associated and host-associated lifestyles tend toward more closed pangenomes. [src: pgp_pangenome_ecology] The ecological reading is an interpretation of a correlation, not a tested mechanism.

## Pathway variation and niche breadth

Pathway variation is the strongest correlate of openness found, and it holds after controlling for genome count. The pathway_capability_dependency report covers 2,810 GTDB species with at least 10 genomes and 80 GapMind pathways (18 amino acid biosynthesis and 62 carbon source utilization). It defines variable pathways as present in 10-90% of genomes and openness as the fraction of accessory gene clusters. [src: pathway_capability_dependency]

### Earlier digest results

- Openness has a weak positive correlation with pathway completeness (r=0.107, p=3.6e-6). [src: discoveries] The correlation with pathway variability, measured as standard deviation, is r=0.066, p=0.004. [src: discoveries] The report suggests accessory genes enable metabolic heterogeneity within species. [src: discoveries]
- Openness correlates positively with niche breadth (r=0.324, p=5.6e-47). [src: discoveries] Core fraction correlates negatively with niche breadth (r=-0.445, p=1.4e-91). [src: discoveries] The report asserts that pangenome flexibility enables adaptation to diverse environments. [src: discoveries]
- In 2,810 species with ≥10 genomes each, variable pathways correlated with openness (Spearman rho=0.327, p=7.2e-71). [src: discoveries] After controlling for genome count, the partial Spearman rho was 0.530, p=2.83e-203. [src: discoveries] The signal held across 18/21 phylogenetic groups. [src: discoveries]
- More metabolic ecotypes correlated with openness (partial rho=0.322, p=8.0e-07). [src: discoveries]

### Pathway_capability_dependency report

The raw correlation is rho=0.327 (p=7.2e-71, n=2,810 species). Controlling for genome count strengthens it to partial rho=0.530 (p=2.83e-203). The report calls genome count a critical confounder, because more sequenced species may look more variable from sampling depth alone. It interprets the strengthening as evidence that the raw correlation was partially suppressed by confounding: species with many genomes tend to have high openness and variable pathways for sampling reasons, and the true biological relationship is stronger once this shared confound is removed. It reads the result as confirming hypothesis H1b, that species with more pathway variation have more open, fluid pangenomes. [src: pathway_capability_dependency]

Within genera, the signal is positive in 13 of 18 genera and significant at p<0.05 in 5 of 18. The five are Clostridium, Eubacterium, Mesorhizobium, Pseudomonas and Streptomyces. It is strongest in Clostridium (rho=0.534) and Eubacterium (rho=0.506). Small per-genus samples limit power for many groups. The report also says the relationship holds in the majority of genera with ≥20 species, which it takes to suggest a general dynamic rather than a clade-specific artifact. [src: pathway_capability_dependency] That claim sits beside the 5 of 18 significant genera, and the report states both.

Metabolic ecotype count correlates with openness at raw Spearman rho=0.262 (p=6.8e-05). After controlling for genome count the partial correlation is rho=0.322 (p=8.0e-07). The report says this survives the genome-count control, so species with genuinely more metabolic diversity tend to have more open pangenomes. [src: pathway_capability_dependency]

The report interprets these results as follows. Pathway gain and loss may be a major driver of pangenome dynamics. Openness may reflect the rate at which conditionally needed pathways are gained and lost. Pathway variation is offered as a mechanistically interpretable correlate that broader ecological and phylogenetic variables did not capture. It states that its pathway metric succeeds where broader ecological variables failed. These are interpretations. The report did not compute full phylogenetic independent contrasts, though it controlled for genome count and checked within taxonomic groups. [src: pathway_capability_dependency]

A separate clade-level test in metabolic_capability_dependency used 41 Fitness Browser organisms aggregated to 22 unique species clades, because strains of one clade share an openness value. The per-clade latent capability rate correlated positively with openness (ρ = 0.69, p = 0.0004, n = 22 clades). The report reads this as clade-level support for the Black Queen framework: clades with more fitness-neutral complete pathways have more dynamic pangenomes. [src: metabolic_capability_dependency]

## Environment versus phylogeny

Openness did not predict how strongly environment or phylogeny structures gene content. Across species with pangenome statistics and ecotype results, it had no significant relationship with the environment effect (rho=-0.05, p=0.54) or the phylogeny effect (rho=0.03, p=0.73). [src: discoveries, pangenome_openness] The report concludes that open versus closed does not predict which dominates. [src: pangenome_openness] The digest states that metabolic pathway variability is a much stronger predictor of openness than these null environmental and phylogenetic predictors. [src: discoveries] The pathway report cites the null as a contrast. [src: pathway_capability_dependency]

The pangenome_openness report offers explanations. Pangenome structure may be independent of ecological–phylogenetic dynamics, so open pangenomes need not mean environment-driven adaptation. HGT may not track environmental similarity, and acquisition may be opportunistic rather than niche-specific. Core/accessory classification may miss functional adaptation, because variable genes may not respond to environment. The open/closed distinction describes variability but not its drivers. [src: pangenome_openness] These are suggestions, not tests.

The same report proposes follow-up tests. It would stratify by gene function, asking whether open pangenomes show environment effects in L (mobile) or V (defense) categories. It would try auxiliary fraction, Heap's law alpha or pangenome fluidity as alternative openness metrics. It would test an openness x lifestyle interaction, such as open pathogens versus open environmental species. [src: pangenome_openness]

A prophage report shows that function matters here. Ubiquitous prophage modules (A, D, F) show minimal environmental variation, while structurally variable modules (B, C, G) carry the environmental signal. Four modules (A_packaging, D_lysis, E_integration, F_lysogenic_regulation) were NMDC-significant but not pangenome-enriched beyond phylogenetic expectation. The report attributes this to near-universal presence masking environment-specific variation in the pangenome analysis. [src: prophage_ecology]

This fits a wider pattern. For most species, phylogenetic history predicts gene content better than environmental similarity does. [src: ecotype_analysis] An earlier ecotype_analysis found AlphaEarth-based environment similarity a weak predictor of gene content, with median partial correlation 0.0025. [src: env_embedding_explorer] The ecotype report relates this to Polz et al. (2013), who argue that horizontal gene transfer shapes population structure at specific loci, not genome-wide. [src: ecotype_analysis] A reanalysis found that environmental species (n=37, median partial correlation 0.051) did not show stronger environment–gene content correlations than human-associated species (n=93, median 0.084) (U=1536, p=0.83, one-sided). [src: ecotype_env_reanalysis] Across 14,723 species, a separate report finds ecological niche is a strong predictor of AMR gene content. [src: amr_environmental_resistome] The essential_metabolome report lists whether pathway gaps cluster by phylogeny or ecology as open. [src: essential_metabolome]

### Openness versus lineage-level gene gain

Openness does not track genus-level KO (KEGG ortholog) gain attribution. The gene_function_ecological_agora report defined openness as 1 − no_core/no_gene_clusters, from motupan output. It started from 18,989 P1B-qualified species representatives and kept 10,856 with no_genomes ≥ 3. It cross-correlated openness with M22 recent-rank gain attribution per genus. [src: gene_function_ecological_agora]

- T1, atlas-wide openness vs log(recent gains), 894 genera: Pearson r = +0.017, Spearman r = −0.011, 95% CI (−0.08, +0.06), null. [src: gene_function_ecological_agora]
- T2, regulatory KOs only, n = 894: Pearson r = +0.023, Spearman r = −0.013, 95% CI (−0.08, +0.05), null. [src: gene_function_ecological_agora]
- T2, metabolic KOs only, n = 894: Pearson r = +0.010, Spearman r = −0.017, 95% CI (−0.08, +0.05), null. [src: gene_function_ecological_agora]
- T3a, Mycobacteriaceae × mycolic, n = 10: Pearson r = +0.46, Spearman r = +0.41, 95% CI (−0.43, +0.86), directional but underpowered. [src: gene_function_ecological_agora]
- T3b, Cyanobacteriia × PSII (photosystem II), n = 83: Pearson r = +0.11, Spearman r = +0.12, 95% CI (−0.10, +0.34), directional but underpowered. [src: gene_function_ecological_agora]

The report defines openness as within-species diversity, the fraction of non-core gene clusters across assemblies of one species. It treats M22 gains and openness as independent phenomena. So openness is not a valid cross-substrate validation of M22, despite the working assumption that they would correlate. The null suggests M22 detects lineage-level between-species gain attribution, not within-species strain diversity. The targeted tests were positive and consistent with earlier verdicts, but neither interval excludes zero. Multi-genome coverage was the limit: 289 species across 10 Mycobacteriaceae genera and 185 species across 83 Cyanobacteriia genera. Headline verdicts are unchanged, and cross-substrate validation of M22 stays open. [src: gene_function_ecological_agora]

## Limits of single-metric summaries

Openness is a single summary metric that may not capture the full complexity of pangenome structure. The environment and phylogeny effects come from partial correlations that may not fully disentangle confounded variables. The analysis is limited to species with both pangenome statistics and ecotype results, and the upstream ecotype analysis may have limited power for species with few genomes. [src: pangenome_openness]

Sampling effort drives much apparent openness. In the CAZyme dataset, genome_count correlates with cloud_fraction at ρ = 0.913. The report says openness there is largely a sampling artifact, which limits biological interpretation. It presents this as a caution for openness studies using MGnify-scale catalogs. Species with few sequenced genomes appear closed regardless of true gene flux. The CAZyme correlation falls from 0.153 to 0.101 after controlling for genome size and genome count together, so the drop cannot be assigned to either covariate alone. [src: cazyme_pangenome_ecology] In the pathway analysis, controlling for genome count raised the correlation instead, so the controls change the answer in both directions. [src: discoveries]

Environment labels are also coarse. Majority-vote species classification collapses within-species variation, so a "clinical" species may include environmental strains. A 60-90% threshold sensitivity analysis mitigates this. [src: amr_environmental_resistome] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Tensions

- AMR count rises with openness within 8/10 phyla [src: amr_pangenome_atlas], but AMR variability falls with openness (rho = -0.193). [src: amr_strain_variation] The report offers a threshold artifact as the explanation. [src: amr_strain_variation]
- Openness shows no relationship with environment or phylogeny effects [src: discoveries], yet it correlates with niche breadth [src: discoveries] and variable pathways. [src: discoveries] These use different metrics, and the reports do not reconcile them.
- The pathway report says the signal holds in the majority of genera with ≥20 species [src: pathway_capability_dependency], but it is significant at p<0.05 in only 5 of 18 genera tested. [src: pathway_capability_dependency]
- Openness is null against genus-level M22 gains [src: gene_function_ecological_agora], while pathway variability correlates with openness at species level. [src: pathway_capability_dependency] The M22 report treats the two as measuring distinct phenomena. [src: gene_function_ecological_agora]
- Controlling for genome count strengthens the pathway–openness correlation, which the report reads as removal of suppressing confounding. [src: pathway_capability_dependency] The CAZyme correlation weakens under similar controls. [src: cazyme_pangenome_ecology]

## Open Directions

- Re-run the AMR and CAZyme openness correlations with a fixed-size genome subsample per species. This would test how much of each signal survives removal of the genome_count confound.
- Vary the 5% frequency threshold in the AMR variability index. This would test whether rare-gene accumulation explains the negative correlation with openness.
- Estimate AMR gene gain and loss rates from phylogenetic tree distances. This would show whether acquired resistance genes are gained faster than lost.
- Track CAZyme gain and loss across related species in different biomes. This would separate adaptive acquisition from ancestral retention in Bacillota_A and Bacteroidota.
- Test whether pathway variability still predicts openness in a lineage-aware model with sampling depth as a covariate, using the 18/21 groups result as the baseline.
- Repeat the openness analysis with alternative openness metrics, gene-function strata and a lifestyle interaction, to test whether the null for environment and phylogeny effects depends on one metric.
- Test whether the negative PGP-richness correlation with openness survives control for genome count, as the singleton-fraction metric may carry the same sampling confound seen for CAZymes.
