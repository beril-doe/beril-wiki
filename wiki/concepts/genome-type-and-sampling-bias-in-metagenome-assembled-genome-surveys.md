---
type: "Concept"
description: "Whether MAG incompleteness, isolate versus MAG composition, uneven biome sampling and limited power bias genome-resolved ecological comparisons."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Genome-type and sampling bias in metagenome-assembled genome surveys

Metagenome-assembled genomes (MAGs) are the main genome source in several of these reports. The reports flag three unresolved limits on genome-resolved ecological comparisons: incomplete or fragmented MAGs, uneven biome sampling and low power in small cohorts. They also test the isolate-versus-MAG difference directly and find little evidence that MAG quality drives their main signals. [src: cazyme_pangenome_ecology, comprehensive_metal_ecology] The same reports and others still flag absolute undercounting [src: cazyme_pangenome_ecology, oak_ridge_cultivation_gap], fragmentation artifacts [src: gene_copy_number_variation], skewed sampling [src: cazyme_pangenome_ecology, gc_ecotype_ecology] and rare or small groups [src: cazyme_pangenome_ecology, clay_confined_subsurface] as open limits.

## Literature Context

The one candidate paper is about a different kind of sampling bias from the ones in this hub. It does not study MAG completeness, isolate versus MAG composition, or biome coverage. It compares deep-seawater microbial communities collected with measures to limit pressure and temperature change against communities collected conventionally with Niskin bottles. Conventional collection lowered the total number of prokaryotic cells retrieved. It cut protein synthesis activity by more than 10%. It also shifted community composition [PMID 42391470](https://pubmed.ncbi.nlm.nih.gov/42391470/). The largest compositional change was a drop of more than 20% in metagenomic archaeal representation, in the TACK group (Thaumarchaeota, Nitrososphaerota) [PMID 42391470](https://pubmed.ncbi.nlm.nih.gov/42391470/). Bacterial groups responded in mixed ways. Pelagibacteraceae, Thioglobaceae and Chitinophagaceae were better represented when pressure was kept. Burkholderiaceae, Comamonadaceae and Oxalobacteraceae were better represented after decompression [PMID 42391470](https://pubmed.ncbi.nlm.nih.gov/42391470/). Incubations longer than 24 h also changed the original community composition [PMID 42391470](https://pubmed.ncbi.nlm.nih.gov/42391470/). This is an abstract-level result about deep-sea water, and it says nothing about soil, subsurface or host-associated genomes.

The corpus findings are consistent with this paper in one general respect. How a sample is obtained can change which taxa and functions appear in genome-resolved comparisons, and conclusions need to be bounded accordingly. The hub's biases arise at a different stage, after collection. They concern assembly and binning quality, the isolate or MAG origin of genomes, and uneven coverage of biomes or habitats. The paper does not test any of these, so it neither supports nor contradicts them.

The corpus claims are therefore novel relative to this candidate. The CAZyme report found no significant difference in total CAZyme counts between isolate and MAG genomes within biomes (all Cohen's d < 0.21) [src-free summary of hub]. The oak_ridge_cultivation_gap report warned that a mean completeness of 78.7% may hide KOs, so the 813 MAG-enriched KOs are probably conservative. The NEON H4b cohort of 73 MAGs is water-skewed. The deep-sea paper adds one point to these. A taxon-specific loss, such as the archaeal decline it reports, is a reason to check whether any sample-handling step also differs between genome types or habitats. In the corpus, that applies to the cultured collection, which comes mainly from ORFRC, and to the MAGs, which come from subsurface sites worldwide. The candidate does not show that such a handling difference exists there. That remains a hypothesis for future work. See [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts]].

## MAG incompleteness and genome type

In the bacterial CAZyme (carbohydrate-active enzyme) analysis, MAGs made up 96% of genomes. Within-biome Mann-Whitney tests found no significant difference in total CAZyme counts between isolate and MAG genomes (all Cohen's d < 0.21). The report treats this as validating that MAG incompleteness does not drive its biome patterns. It still cautions that incomplete MAGs may undercount CAZymes in absolute terms. [src: cazyme_pangenome_ecology]

In the metal-ecology analysis, an exploratory model used mean per-genus MAG completeness and contamination from kescience_mgnify.genome for 1,107 genera. Adding completeness left β(density) = −0.023 (p = 2.9×10⁻⁸), the same as baseline. The completeness coefficient was β = −0.003 (p = 0.43, not significant). Adding contamination gave β(density) = −0.023 (p = 5.4×10⁻⁸), with <1.2% change in β. The contamination coefficient was β = +0.007 (p = 0.042), a slight positive association of higher-contamination genera with broader niches. Restricting to high-quality MAGs (completeness ≥ 90%, contamination ≤ 5%, 511 genera) gave β = −0.018 (SE = 0.0063, p = 0.005). The report reads this as confirming the signal is not driven by low-quality MAGs. [src: comprehensive_metal_ecology]

Other reports flag incompleteness as a risk they did not rule out:
- In the Oak Ridge cultivation-gap cohort, mean MAG completeness was 78.7%, so some KOs (KEGG orthologs) scored absent may sit in the missing 20% of the genome. [src: oak_ridge_cultivation_gap] The report calls the 813 MAG-enriched KOs a conservative estimate. Some cultured-enriched KOs may be false positives. [src: oak_ridge_cultivation_gap]
- In the copy-number analysis, fragmented MAGs can split a paralog family across contigs, inflating multi-copy counts, or merge paralogs, deflating them. Contig artifacts enter the per-cluster-per-genome metrics linearly. [src: gene_copy_number_variation]
- That report does not condition on checkm_completeness or contig N50. It says a robustness pass on the tightest-quality genomes would strengthen its claim. [src: gene_copy_number_variation] It proposes restricting to checkm_completeness ≥ 95 and checkm_contamination ≤ 2 and rerunning NB03 to test whether fragmented assemblies inflate the L effect. [src: gene_copy_number_variation]

## Uneven sampling of biomes and sources

Sampling is uneven in every dataset that reports it, and the reports say it can confound ecological associations. [src: cazyme_pangenome_ecology, gc_ecotype_ecology, microbeatlas_metal_ecology]
- Soil (34%) and marine (23%) genomes dominate the CAZyme dataset. [src: cazyme_pangenome_ecology]
- The GC-content dataset has 57K clinical genomes versus 384 plant_microbiome genomes. [src: gc_ecotype_ecology] That report calls its result observational and associational. It cannot exclude hidden confounders such as geographic sampling bias correlated with isolation source. [src: gc_ecotype_ecology]
- The embedding report attributes the clinical bias among genomes with AlphaEarth embeddings to NCBI's pathogen-sequencing bias and the good geographic metadata of clinical isolates. [src: env_embedding_explorer] It says this bias is known in genomic databases but had not been quantified for satellite-derived embeddings. [src: env_embedding_explorer]
- AlphaEarth coverage is 28% of genomes (83K/293K) in one report, which would significantly limit a proposed niche-breadth sample. [src: pathway_capability_dependency] Another report gives 28.4% coverage skewed toward environmental isolates. [src: snipe_defense_system]
- MGnify biome labels covered 28% of species in 18 categories. That report did not query per-sample taxa-coverage matrices. [src: gene_function_ecological_agora]
- MicrobeAtlas detection across 13 environment categories confounds habitat use with sampling intensity, V3–V4 or V4 primer bias, and uneven geographic and temporal SRA/ENA contributions. [src: microbeatlas_metal_ecology]
- The Oak Ridge cultured collection spans 20+ years of ENIGMA isolation, mainly at ORFRC (Oak Ridge Field Research Center). The MAGs span global subsurface sites. Composition differences may therefore reflect geography as much as cultivation bias. [src: oak_ridge_cultivation_gap]
- Environmental MAG metal-resistance hotspots have not yet been checked after normalising by log(n_MAGs). [src: metal_resistance_global_biogeography]

### NEON subset bias

The NEON H4b cohort is a non-random 30% subset: 73 MAGs of a 246-MAG target, with 173 missing. It over-represents water habitats. Cyanobacteria have 100% per-gene KO coverage and soil 0–30%. The result therefore generalizes within a water-skewed sub-cohort. The photosystem-heavy enrichment list reflects that bias, not a feature unique to field-only KOs across all NEON MAGs. The sample size also did not allow a clean cross-domain comparison, so archaea remain a soil-only side panel. [src: neon_mag_functional_discovery]

## Statistical power

Small or rare groups limit power in several reports.
- In BacDive, 10 heavy-metal isolates against about 5,000 environmental baseline isolates give a minimum detectable effect of about d=0.93 at 80% power. [src: bacdive_metal_validation] Rare Bacillota and Bacteroidota contamination isolates and a culture-collection bias toward Pseudomonadota limit power as an alternative explanation for the phylum-specific results. [src: bacdive_metal_validation]
- The 9-genome clay-confined deep cohort reliably detects only large effects (Cohen's d > 0.7) in unfiltered comparisons. [src: clay_confined_subsurface]
- The Bacillota_B per-genus analysis with an n=10 anchor is at the limit of resolution. More clay-isolated genomes, from BacDive linkage or future KBase Data Lakehouse pangenome ingests, would help. [src: bacillota_b_subsurface_accessory]
- Rare CAZyme biomes (barley-rhizosphere n=74, zebrafish-fecal n=67) have limited power. [src: cazyme_pangenome_ecology]
- The upstream ecotype analysis may have limited power for species with few genomes. [src: pangenome_openness]
- The CAZyme report controlled phylogeny by within-phylum stratification, not formal regression such as PGLS (phylogenetic generalized least squares). PGLS would need a resolved tree for 9,347 species. [src: cazyme_pangenome_ecology]

## Open Directions

- Rerun the copy-number analysis (NB03) on genomes with checkm_completeness ≥ 95 and checkm_contamination ≤ 2. This would show whether fragmented assemblies inflate the L effect.
- Normalise the metal-resistance MAG hotspots by log(n_MAGs). This would test whether they survive sampling-effort correction.
- Query MGnify per-sample taxa-coverage matrices. This would replace the coarse biome labels with finer-grained ecological inference.
- Reweight or subsample the NEON H4b cohort by habitat. This would separate water-skew effects from field-only KO effects.
- Add clay-isolated Bacillota_B genomes. This would raise the power of the per-genus analysis.

Related pages: [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]], [[concepts/genome-size-and-taxonomic-composition-confounding-of-cultured-versus-mag-functional-comparisons]].
