---
type: "Summary"
description: "Summary of the project Metabolic Capability vs Dependency."
doc_type: "short"
full_text: "sources/pathway_capability_dependency__REPORT.md"
---
# Metabolic Capability vs Dependency

This report asks whether a bacterium that encodes a complete metabolic pathway depends on it. It crosses GapMind pathway-completeness predictions with random barcode transposon sequencing (RB-TnSeq) fitness data from the Fitness Browser for 7 model bacteria, then extends to pan-bacterial pathway variation, pangenome openness and metabolic ecotypes. The central finding is that genomic capability and metabolic dependency are distinct, because a complete pathway does not guarantee the organism depends on it under a given condition. The organism-level evidence is limited to 7 well-studied organisms. The pan-bacterial correlations are statistically strong but are associations. The importance threshold is median-based, which limits how far the condition-type results can be pushed. [src: pathway_capability_dependency] See [[concepts/metabolic-capability-versus-fitness-dependency]] for the wider concept.

## Key Findings

### Capability versus dependency in 7 model bacteria

Only about a third of classified organism-pathway pairs are active dependencies. The analysis classified 161 organism-pathway pairs (7 Fitness Browser organisms, 23 GapMind pathways) into four categories. Only 7 of the 48 Fitness Browser organisms have matching GapMind genome data. The earlier essential_metabolome pilot likewise identified 7 Fitness Browser organisms with GapMind data and flagged that Escherichia coli is absent from GapMind coverage. The organisms were Desulfovibrio vulgaris Hildenborough, Shewanella oneidensis MR-1, Pseudomonas putida, Pseudomonas stutzeri, Caulobacter crescentus, Sinorhizobium meliloti and Azospirillum brasilense. [src: pathway_capability_dependency]

A pathway counts as complete when GapMind predicts it complete in >50% of conspecific genomes. It counts as fitness-important when its composite importance score exceeds the data-driven median threshold. The median threshold splits pathways approximately 50/50 into important and not-important by construction. [src: pathway_capability_dependency]

| Category | Definition | Share of 161 classified pairs |
|---|---|---|
| Active Dependency | complete pathway containing fitness-important genes; the organism needs and uses it [src: pathway_capability_dependency] | 35.4% (57/161) [src: pathway_capability_dependency] |
| Latent Capability | genomically complete, no significant fitness defects under standard conditions; encoded but dispensable under tested conditions [src: pathway_capability_dependency] | 41.0% (66/161), the largest category [src: pathway_capability_dependency] |
| Incomplete but Important | scored incomplete by GapMind, mapped genes fitness-important [src: pathway_capability_dependency] | 14.9% (24/161) [src: pathway_capability_dependency] |
| Missing | neither complete nor important; absent and unneeded [src: pathway_capability_dependency] | 8.7% (14/161) [src: pathway_capability_dependency] |

The report suggests that the Incomplete but Important pairs reflect annotation gaps or salvage routes. This is an explanation it proposes, not a result it measured. [src: pathway_capability_dependency]

The composite importance score weights essentiality (the fraction of pathway genes that are putative essentials) at 40%. It weights fitness breadth (the fraction of conditions with a significant phenotype) at 30%, and fitness magnitude (the severity of the worst fitness defect) at 30%. The breadth weight follows the fitness_effects_conservation finding that breadth predicts conservation better than magnitude. Fitness Browser genes were mapped to GapMind pathways through Fitness Browser-native KEGG annotations (besthitkegg to keggmember to EC (Enzyme Commission) to KEGG map to GapMind pathway). The pangenome link table was not used for this mapping. [src: pathway_capability_dependency]

The report places its Active Dependencies at the high end of the 16pp fitness-conservation gradient reported by conservation_fitness_synthesis, which establishes that conserved genes are functionally active, not inert. It calls them the metabolic instance of the general tendency of conserved genes to be fitness-important. It also says its Tier 2 analysis extends core enrichment of fitness-important genes from individual genes to whole pathways, showing that pathway completeness can depend on accessory genes. The cofitness_coinheritance result that 73% of accessory modules show co-inheritance with co-fitness is treated as validating pathway-level fitness aggregation. [src: pathway_capability_dependency]

### Latent capabilities are conditionally active

Stratifying fitness effects by nitrogen source, carbon source, stress and other conditions showed that all 66 Latent Capability pairs become fitness-important under at least one condition type. Nitrogen limitation, stress and carbon limitation most often triggered reclassification. The carbon/nitrogen/stress stratification was adopted from field_vs_lab_fitness, which found field-important genes to be 83.6% core versus a 76.3% baseline. [src: pathway_capability_dependency]

The report therefore reads "Latent Capability" as "conditionally active" rather than "genomic baggage". It argues the pathways are maintained because they are needed outside standard laboratory conditions. It reads this as showing at pathway level that laboratory fitness is an incomplete proxy for natural selection, since every latent pathway matters under some conditions. It interprets the 41% Latent Capability rate to suggest that nearly half of complete pathways are conditionally, but not permanently, dispensable. This agrees with the core_gene_tradeoffs finding, which the report cites, that 28,017 genes across the Fitness Browser are costly in the laboratory but conserved in nature. The report proposes that Black Queen Hypothesis gene loss may be constrained by the breadth of conditions a species meets, not just mean fitness under one condition. It further proposes that pathways dispensable under carbon-rich conditions may be essential under nitrogen limitation, and asserts that how often a species meets each condition type sets the selective pressure to keep the pathway. [src: pathway_capability_dependency]

A caution applies. With enough condition types and a median threshold applied to each subset, some pathways will inevitably cross the threshold, so "all Latent Capabilities become important under some condition" may partly reflect that. [src: pathway_capability_dependency]

Pangenome validation gave a small gap. Active Dependencies had mean core gene completeness of 0.986 and Latent Capabilities 0.975. The report attributes the small gap to the 7 model organisms having near-complete, well-annotated core genomes. It notes that the direction fits the metal_fitness_atlas finding of core-genome enrichment of fitness-important genes (OR (odds ratio) = 2.08 for metal-fitness genes; 87.4% of metal-fitness genes are core). The report adopted that project's OR-based conservation validation and cross-species aggregation. [src: pathway_capability_dependency]

## Pathway variation and pangenome openness across bacteria

Species with more variable pathways have more open pangenomes. The Tier 2 analysis covered 2,810 GTDB species with at least 10 genomes and 80 GapMind pathways (18 amino acid biosynthesis and 62 carbon source utilization), with data extracted from the KBase Data Lakehouse covering 293,000 genomes. Variable pathways were those present in 10-90% of genomes, and openness was the fraction of accessory gene clusters. The raw Spearman correlation was rho=0.327 (p=7.2e-71). Controlling for genome count strengthened it to partial rho=0.530 (p=2.83e-203). Genome count is a critical confounder, because species with more sequenced genomes may appear to have more variable pathways from sampling depth alone. The report reads the strengthening as the raw correlation being partly suppressed by confounding. The report takes this as confirming hypothesis H1b, that species with more pathway variation have more open, fluid pangenomes. It also calls the result consistent with the Black Queen Hypothesis prediction that pathway gene loss is ongoing. [src: pathway_capability_dependency]

The genus-level support is partial. The signal was significant at p<0.05 in 5 of 18 genera tested: Clostridium, Eubacterium, Mesorhizobium, Pseudomonas and Streptomyces. The direction was positive in 13 of 18. It was strongest in Clostridium (rho=0.534) and Eubacterium (rho=0.506). Smaller per-genus samples limit statistical power for many groups. Because the ecotype_analysis project found that phylogeny dominates gene content in 60.5% of species, the report added phylogenetic controls to all correlations and ecotype analyses and checked all correlations within GTDB genera. It states that the relationship holds in the majority of genera with at least 20 species, suggesting a general evolutionary dynamic rather than a clade-specific artifact. Full phylum-level stratification would need the GTDB taxonomy table from the KBase Data Lakehouse, so the report used genus-level grouping from species clade names as a conservative phylogenetic control. [src: pathway_capability_dependency]

The report notes that the pangenome_openness project found no correlation between openness and environment or phylogeny effect sizes. It concludes that pathway variation is a mechanistically interpretable correlate of openness that broader ecological and phylogenetic variables did not capture. In its complementary pathway-level conservation analysis, variability rather than breadth is the informative metric, which fits the module_conservation finding that module family breadth does not predict conservation. [src: pathway_capability_dependency]

## Amino acid pathways depend on the accessory genome

The report compared GapMind sequence_scope = 'core' (core pangenome genes only) with 'all' (all genes) to show which pathways depend on accessory genes. Amino acid biosynthesis pathways consistently show the largest gaps. Carbon source utilization pathways tend to show smaller gaps, which the report suggests may be because carbon catabolism genes are universally present or universally absent. The pathways with the greatest accessory dependence are all amino acid biosynthesis routes. [src: pathway_capability_dependency]

| Pathway | All genes | Core only | Gap |
|---|---|---|---|
| Leucine (leu) | 0.614 | 0.468 | 0.146 [src: pathway_capability_dependency] |
| Valine (val) | 0.614 | 0.468 | 0.146 [src: pathway_capability_dependency] |
| Arginine (arg) | 0.613 | 0.472 | 0.141 [src: pathway_capability_dependency] |
| Lysine (lys) | 0.804 | 0.664 | 0.140 [src: pathway_capability_dependency] |
| Threonine (thr) | 0.803 | 0.663 | 0.140 [src: pathway_capability_dependency] |

For these top 5 pathways, approximately 14% of species-level completeness comes from accessory genes. The report concludes that this is direct evidence that accessory genes contribute to pathway completeness, and that for a substantial fraction of bacteria amino acid pathway completeness depends on accessory pangenome genes. It interprets this as direct evidence for Black Queen dynamics, with synthesis capacity distributed across strains rather than universally maintained. Strain differences in biosynthetic capability are, in its words, a precondition for Black Queen dynamics in which metabolic functions become community-level public goods. It names leucine, valine, arginine and lysine as the most common candidates for community-level metabolic sharing. [src: pathway_capability_dependency]

## Metabolic ecotypes

Within-species pathway variation defines metabolic ecotypes. Among 225 species with 50+ genomes and 3+ variable pathways, hierarchical clustering of binary complete/incomplete profiles across 80 pathways (Jaccard distance) gave a median of 4 ecotypes per species and a maximum of 8. Ecotype counts came from cutting each dendrogram at 50% of maximum distance. Alistipes onderdonkii and Barnesiella intestinihominis, both gut commensals with substantial intraspecific metabolic diversity, had 8 ecotypes each. [src: pathway_capability_dependency]

Ecotype count correlates with pangenome openness. The raw Spearman rho was 0.262 (p=6.8e-05). After controlling for genome count, the partial correlation remained significant at rho=0.322 (p=8.0e-07). The report reads this as supporting hypothesis H2, that within-species metabolic variation is a real biological phenomenon linked to genome fluidity and not merely a sampling artifact. The planned analysis correlating ecotypes with AlphaEarth environmental niche breadth was not executed. AlphaEarth embeddings cover only 28% of genomes (83K/293K), which would significantly limit that sample size. [src: pathway_capability_dependency]

## Evolutionary interpretation

The report proposes, but does not test, a picture built on the metal_fitness_atlas finding of core enrichment (OR=2.08). Core genes encode universally needed functions such as central metabolism, metal tolerance and translation. Accessory genes encode conditionally needed functions, including specific biosynthetic pathways. Pangenome openness reflects the rate at which conditionally needed pathways are gained and lost, and the partial rho=0.530 suggests pathway gain and loss is a major driver of pangenome dynamics. The report reframes the Black Queen Hypothesis as a continuum of dependency that varies with environmental context, instead of a binary "needed versus genomic baggage" view. [src: pathway_capability_dependency]

## Data and Methods

The data came from the KBase Data Lakehouse through Spark on JupyterHub. Key tables were kbase_ke_pangenome.gapmind_pathways (305M rows), kescience_fitnessbrowser.genefitness (27M rows), kescience_fitnessbrowser.experiment (7.5K experiments) and kescience_fitnessbrowser.besthitkegg (KEGG annotations). About 3.9 GB was cached locally across all extracts. The authors are Dileep Kishore and Paramvir Dehal. [src: pathway_capability_dependency]

The Tier 1 analysis used 7 Fitness Browser organisms with GapMind pathway data: DvH (Desulfovibrio vulgaris Hildenborough), MR1 (Shewanella oneidensis MR-1), Putida (Pseudomonas putida KT2440), PS (Pseudomonas stutzeri RCH2), Caulo (Caulobacter crescentus), Smeli (Sinorhizobium meliloti) and azobra (Azospirillum brasilense). The notebooks were 01-05, executed 2026-02-19; NB01 ran on JupyterHub and NB02-05 locally. Notebook 02 covers the classification, condition-type analysis and conservation validation. Notebook 03 covers the pan-bacterial conservation and accessory-dependence analyses. Notebook 04 covers the ecotypes. [src: pathway_capability_dependency]

## Caveats and Open Work

- The conservation gap between Active Dependencies and Latent Capabilities is small, which the report attributes to near-complete, well-annotated core genomes in its 7 model organisms; only 7 of 48 Fitness Browser organisms have GapMind data. [src: pathway_capability_dependency]
- The median importance threshold splits pathways about 50/50 by construction, and the finding that all Latent Capabilities become important under some condition may partly reflect inevitable threshold crossing. Calibrating against an independent validation set, such as known essentials from essential_metabolome, would give a more defensible threshold. [src: pathway_capability_dependency]
- Genes without KEGG annotations, or with incorrect ones, are missed, which may underestimate the true number of genes per pathway. [src: pathway_capability_dependency]
- Condition-type stratification only partly addresses the fact that laboratory RB-TnSeq does not capture the full range of natural selective pressures. [src: pathway_capability_dependency]
- The report does not assess cofactor biosynthesis, lipid metabolism or secondary metabolism. [src: pathway_capability_dependency]
- Genome count confounds pathway-variation counts, so the partial correlations are the controlled estimates. Partial correlations mitigate but do not fully eliminate the sampling bias that species with more genomes show more pathway variation and ecotypes. [src: pathway_capability_dependency]
- Full phylogenetic independent contrasts were not computed, although correlations were controlled for genome count and checked within taxonomic groups. [src: pathway_capability_dependency]
- Metabolic ecotypes may partly reflect intra-species phylogenetic structure, given that phylogeny dominates gene content in 60.5% of species in ecotype_analysis. [src: pathway_capability_dependency]
- The fixed 50% distance threshold for ecotypes is a simplification, and other thresholds would give different counts. The median of 4 ecotypes per species is an order-of-magnitude estimate. [src: pathway_capability_dependency]
- Genus-level significance holds in only 5 of 18 genera, and small within-genus samples limit power. [src: pathway_capability_dependency]
- The annotation-gap and salvage-route explanation for Incomplete but Important pathways is a suggestion. [src: pathway_capability_dependency]
- The H2 ecotype analysis against AlphaEarth niche breadth was not executed, and the 28% genome coverage would limit it. [src: pathway_capability_dependency]

## Slots Into

- [[concepts/metabolic-capability-versus-fitness-dependency]]: only 35.4% (57/161) of classified pairs are Active Dependencies, and all 66 Latent Capability pairs become important under some condition type. [src: pathway_capability_dependency]
- [[concepts/pangenome-openness-and-its-correlates]]: variable pathway count has partial rho=0.530 with openness across 2,810 species. [src: pathway_capability_dependency]
- [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]]: leucine, valine, arginine, lysine and threonine completeness depends on accessory genes. [src: pathway_capability_dependency]
- [[concepts/within-species-metabolic-ecotypes-from-pathway-variation]]: 2-8 ecotypes per species, with ecotype count correlating with openness (partial rho=0.322). [src: pathway_capability_dependency]
