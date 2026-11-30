---
type: "Concept"
description: "How a species' isolation environment, clinical fraction of genomes and environmental embeddings relate to the number, accessory fraction and conservation of its AMR gene clusters; stops at mechanisms of transfer and at the distribution of AMR genes across strains within a species."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md"]
aliases: ["Environmental and clinical distribution of antimicrobial resistance", "Environmental structuring of antimicrobial-resistance gene content"]
---
# Environmental and clinical distribution of antimicrobial resistance gene content

Across 14,723 bacterial species, a species' isolation environment predicts how many AMR (antimicrobial resistance) gene clusters it carries. Clinical and human gut species carry the most, and the excess is almost entirely accessory. The evidence is correlational, and the environment effect on AMR composition is modest (2-13% of variance), with phylogeny likely explaining much more of that composition. [src: amr_environmental_resistome] Most results come from one report, amr_environmental_resistome. A second report, amr_pangenome_atlas, gives its own clinical contrast with different categories and values [src: amr_pangenome_atlas], and amr_strain_variation reports the same direction with two environment classifiers. [src: amr_strain_variation] See [[summaries/amr_environmental_resistome__REPORT]].

## Literature Context

The candidate papers broadly support the idea that resistance is shaped by isolation environment and antibiotic exposure, though most are reviews or single-species studies and not pan-bacterial surveys. Reviews describe the environment as the largest source of resistance genes, and they note that the extent of its contribution to resistance evolution is still under investigation [PMID 37258869](https://pubmed.ncbi.nlm.nih.gov/37258869/). They also describe resistance as a natural feature of diverse ecosystems. Not all resistance genes are likely to disseminate geographically or phylogenetically, but the ones that do pose a serious threat [PMID 28392565](https://pubmed.ncbi.nlm.nih.gov/28392565/). A commentary on a soil study reports little evidence of horizontal gene transfer (HGT) in soil. It suggests this may reflect weak selective pressure there [PMID 25213620](https://pubmed.ncbi.nlm.nih.gov/25213620/).

Single-species genomic studies mostly agree that clinical isolates carry more resistance. In 125 *Pseudomonas aeruginosa* isolates, antimicrobial resistance was seen only in clinical isolates and not in environmental ones. The authors attribute this to antibiotic exposure-driven selection. Genomic diversity did not track isolation source, so the species' breadth of niches appeared to rest on a broadly conserved genome and not on niche-specific accessory genes [PMID 41641989](https://pubmed.ncbi.nlm.nih.gov/41641989/), [PMID 41040319](https://pubmed.ncbi.nlm.nih.gov/41040319/). In *Acinetobacter johnsonii*, clinical isolates accumulated more genes for β-lactamase and defence mechanisms and carried resistance islands, while environmental isolates were enriched in genes for substance degradation [PMID 34600047](https://pubmed.ncbi.nlm.nih.gov/34600047/). A Ghanaian *Klebsiella* One Health study found that ESBL, carbapenemase and virulence genes were predominantly present only in hospital samples. Several other AMR gene classes were relatively frequent in non-clinical sources [PMID 37858320](https://pubmed.ncbi.nlm.nih.gov/37858320/). In Norwegian *K. pneumoniae* species complex isolates, human isolates carried higher overall plasmid burdens and most AMR-encoding plasmids. Plasmid clusters were also shared across human, animal and marine sources [PMID 41712274](https://pubmed.ncbi.nlm.nih.gov/41712274/).

The corpus findings are consistent with this picture. The 10.6 AMR clusters per clinical species in amr_pangenome_atlas, the 2.5× clinical excess in amr_environmental_resistome and the high accessory share of *K. pneumoniae* resistance all point the same way as the single-species studies. The *Klebsiella* plasmid work fits the report's interpretation that the near-entirely accessory *K. pneumoniae* resistome reflects HGT in clinical settings [PMID 41712274](https://pubmed.ncbi.nlm.nih.gov/41712274/). That interpretation is not tested by the report itself. The *P. aeruginosa* result partly contrasts with a species-level view. It reports no source-linked accessory signature, while the corpus finds less-core AMR in diverse environments. This is a different measure, so it is not a direct conflict. The *P. aeruginosa* study is also small, at 125 isolates.

The corpus extends this literature mainly in scale and in its continuous predictors. It links clinical genome fraction (rho = 0.465 across 823 species) and AlphaEarth embeddings to AMR across thousands of species. None of the candidate papers tests these predictors, so that part is novel relative to this evidence. The Ghanaian finding that some AMR classes occur outside hospitals is a reminder that the corpus's species-level environment labels cover only 53.2% of AMR-carrying species. Sampling bias toward pathogens also remains unaddressed. Metagenomic reviews on resistome methods and source tracking are relevant to the proposed community-level follow-up [PMID 28673041](https://pubmed.ncbi.nlm.nih.gov/28673041/), [PMID 33086465](https://pubmed.ncbi.nlm.nih.gov/33086465/).

## Species-level environment effect

Clinical species have a median of 5 AMR gene clusters, against 2 for soil, aquatic and host-associated species (Kruskal-Wallis H = 781.9, p = 9.4×10⁻¹⁶⁷, η² = 0.056). Human gut species are similar to clinical, with a median of 5. Of 15 pairwise environment comparisons, 13 are significant after FDR (false discovery rate) correction, and the largest effect is clinical versus aquatic (rank-biserial r = −0.49). The effect holds at 50%, 60%, 75% and 90% majority-vote thresholds (η² = 0.044–0.056). [src: amr_environmental_resistome]

The amr_pangenome_atlas report gives separate figures. It reports 10.6 AMR clusters per Human/Clinical species (n=2,248), against 4.6 for Soil/Terrestrial (n=2,469), 3.9 for Aquatic (n=1,827) and 3.0 for Animal (n=959). The difference among these classified environments is significant (Kruskal-Wallis H=440, p=7.0e-93). It characterizes clinical species as carrying 2.7x more AMR and more acquired resistance. [src: amr_pangenome_atlas] The two reports use different categories and statistics, so their numbers are stated separately and not compared.

The amr_strain_variation report finds that host-associated species consistently carry more AMR genes per genome than terrestrial or aquatic species, under both a rule-based classification approximating BacDive categories and an NCBI keyword-based annotation (Kruskal-Wallis, p < 0.05). Both methods agree in direction, with human-clinical isolates showing the highest AMR burden. [src: amr_strain_variation]

The amr_environmental_resistome report presents its work as a 50× scale-up of Gibson et al. (2015), which found ecology-clustered resistomes in ~6,000 genomes. [src: amr_environmental_resistome, discoveries] It describes this as the largest genomic analysis of environmental AMR distribution, covering 293K genomes across 14,723 species. It also names efflux and metal resistance as the most environment-discriminating mechanisms. [src: amr_environmental_resistome] The digest states that all its findings survive family-level phylogenetic control, with 20/141 families significant. [src: discoveries] The amr_pangenome_atlas report says its clinical–environmental comparison extends Hua et al. (2020), a US isolate comparison, to 7,838 species with text-classified isolation sources. [src: amr_pangenome_atlas]

## Accessory fraction and conservation

Clinical AMR is less conserved than environmental AMR. In amr_pangenome_atlas, clinical AMR is 30.8% core, against 58.1% for soil and 63.1% for plant; the report reads this as clinical selection for acquired or mobile resistance, with environmental AMR predominantly intrinsic. It pairs the 2.7x higher clinical AMR density with the lower core fraction (30.8% vs 58.1%) and interprets the gradient as antibiotic-exposed environments selecting acquired resistance while environmental species keep mainly intrinsic defenses. The report claims novelty for showing clinical AMR is more acquired and less core. [src: amr_pangenome_atlas] The amr_environmental_resistome digest gives the same direction in accessory terms: 68% accessory (acquired) AMR in clinical species versus 43% in soil. [src: discoveries] See [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]].

A related report separates two scales. For metal tolerance genes, core enrichment describes the within-species pattern, while between-species variation in total gene counts creates the environmental signal. That report cautions that without genome-size normalization the environmental signal could partly reflect genome size rather than metal gene content. [src: bacdive_metal_validation]

## Clinical fraction within species

A species-level proxy tests whether species with mostly clinical-source genomes carry more AMR than species with mostly environmental-source genomes. [src: amr_environmental_resistome] Among 823 species with genomes in ≥2 environments (≥5 genomes each), clinical fraction predicts total AMR cluster count (Spearman rho = 0.465, p = 2.2×10⁻⁴⁵). [src: amr_environmental_resistome, discoveries] The report calls this its strongest evidence that AMR accumulation tracks antibiotic exposure at the strain level. [src: amr_environmental_resistome]

Clinical-dominated species have 4.4× more AMR clusters (mean 72.9 vs 16.4, MWU (Mann-Whitney U) p = 2×10⁻¹⁸). They also have a higher accessory AMR fraction in the grouped comparison (93.6% vs 81.7%, MWU p = 0.004). That grouped result is limited by a null: the continuous correlation of clinical fraction with percent accessory is borderline (rho = 0.065, p = 0.064). [src: amr_environmental_resistome]

The report concludes that AMR accumulation varies within species depending on where strains are found. The analysis is only a species-level proxy. A true per-genome comparison would need billion-row joins, which were too costly to run. The report ties this proxy and the species case studies to notebook 03_within_species.ipynb. [src: amr_environmental_resistome]

## Species case studies

Five species with many genomes, listed as genomes / AMR clusters / core / accessory / dominant environment:

- *K. pneumoniae*: 13,637 / 1,115 / 7 / 1,108 (99%) / Clinical (80%) [src: amr_environmental_resistome]
- *S. aureus*: 13,274 / 642 / 9 / 633 (99%) / Clinical (85%) [src: amr_environmental_resistome]
- *S. enterica*: 10,097 / 836 / 11 / 825 (99%) / Host-associated (31%) [src: amr_environmental_resistome]
- *S. pneumoniae*: 7,944 / 59 / 1 / 58 (98%) / Clinical (99.6%) [src: amr_environmental_resistome]
- *M. tuberculosis*: 6,673 / 44 / 4 / 40 (91%) / Clinical (98%) [src: amr_environmental_resistome]

The report reads the nearly all-accessory *K. pneumoniae* resistome as massive within-species variation driven by horizontal gene transfer (HGT) in clinical settings. [src: amr_environmental_resistome] The report states this as an interpretation of the pattern. See [[entities/klebsiella-pneumoniae]].

## Environmental embeddings

Among 2,659 species with AMR data and AlphaEarth embeddings, 52 of 64 embedding dimensions correlate with AMR diversity (FDR < 0.05). The top dimension is A34 (rho = +0.24). A Mantel test finds that embedding cosine distance predicts Bray-Curtis distance of AMR mechanism fractions (r = 0.098, p = 0.001). The coupling is strongest in clinical species (r = 0.177), moderate in soil (r = 0.129) and weakest in aquatic species (r = 0.061). See [[entities/alphaearth-environmental-embeddings]]. The report ties this analysis to notebook 04_alphaearth_analysis.ipynb. [src: amr_environmental_resistome]

This analysis confirms the discrete results but adds little interpretability. The dimensions are opaque and genome coverage is 28%. [src: amr_environmental_resistome] The amr_pangenome_atlas report also notes that only 28% of genomes have embeddings, biased toward genomes with geographic metadata. [src: amr_pangenome_atlas]

The amr_pangenome_atlas report analyses 2,684 species with ≥3 genomes and embeddings. It finds that environmental diversity strongly predicts AMR count (Spearman rho=0.466, p=1.6e-144). Species sampled from more diverse environments also have less-core AMR genes (rho=-0.173, p=1.8e-19). The report suggests the hypothesis that niche breadth enables resistance accumulation through more horizontal-transfer opportunities, and says this aligns with the environmental reservoir hypothesis (Larsson & Flach, 2022). It claims novelty in linking AlphaEarth diversity to AMR accumulation. [src: amr_pangenome_atlas] This is a hypothesis, not a tested mechanism.

## Data scope

The dataset holds 82,908 AMR gene clusters across 14,723 of 27,700 species. Of 280,337 genomes with ncbi_env data, 93.5% were classified per genome. Majority-vote assignment covers 95% of species (13,981). 884 species qualify for within-species analysis in data assembly. The within-species table reports 823 qualifying species. The report states both figures. The species-level resistome–environment results are tied to notebook 02_resistome_vs_environment.ipynb. [src: amr_environmental_resistome]

## Caveats and Tensions

- The report observes correlation, not causation. Clinical species may carry more AMR because of antibiotic exposure, or may be clinical because they carry more AMR (virulence-resistance co-selection). [src: amr_environmental_resistome]
- All tests are highly significant, but effects are modest (η² = 0.02–0.13), so environment explains 2-13% of variance in AMR composition. Phylogeny likely explains much more. [src: amr_environmental_resistome] A separate ecotype report concludes that for most species phylogenetic history predicts gene content better than environmental similarity. [src: ecotype_analysis]
- Genome databases over-represent clinical pathogens, which inflates AMR counts for human-associated species. [src: amr_pangenome_atlas] Of 14,723 AMR-carrying species, only 7,838 (53.2%) had a classified environment, and the Kruskal-Wallis test used only these across 6 categories. [src: amr_pangenome_atlas] The Other/Unknown bin holds 46.8% of species because free-text isolation_source metadata in NCBI BioSample is sparse and inconsistent. [src: amr_pangenome_atlas]
- Clinical sampling bias in embeddings was known for genomic databases but had not been quantified for satellite-derived embeddings. [src: env_embedding_explorer] In the ecotype reanalysis, environmental species (n=37, median partial correlation 0.051) did not show stronger environment–gene content correlations than human-associated species (n=93, median 0.084; one-sided Mann-Whitney U=1536, p=0.83). [src: ecotype_env_reanalysis] That report concludes the bias, though real for embedding analyses, does not confound the ecotype relationship. [src: ecotype_env_reanalysis]
- PCoA (principal coordinates analysis) ordination, PERMANOVA (permutational multivariate analysis of variance), environment-specific gene identification, MAG (metagenome assembled genomes) versus isolate assessment, and archaea-specific analysis were planned but not executed. [src: amr_environmental_resistome]
- The amr_fitness_cost report suggests that conservation of AMR genes reflects how and when they were acquired, not their fitness cost. [src: amr_fitness_cost] See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]].

## Proposed validation in communities

The amr_environmental_resistome report proposes using nmdc_arkin metagenome taxonomic profiles to infer community AMR load from species AMR profiles, which would validate the species-level findings in real environmental communities. [src: amr_environmental_resistome] The amr_pangenome_atlas report proposes NMDC/MGnify integration to test whether accessory AMR genes seen in isolate genomes are also prevalent in community DNA. [src: amr_pangenome_atlas]

## Open Directions

- Infer community AMR load from nmdc_arkin metagenome profiles and compare it with species-level predictions, to test the environment effect outside isolate genomes.
- Run the per-genome Fisher's exact test within species instead of the species-level proxy. This would settle the borderline accessory-fraction result.
- Run the unexecuted PERMANOVA and a phylogeny-controlled model to separate environment from phylogeny.
- Re-run the niche-breadth correlation (rho=0.466) with clinical-genome fraction as a covariate, to test whether embedding diversity adds to the clinical effect.
