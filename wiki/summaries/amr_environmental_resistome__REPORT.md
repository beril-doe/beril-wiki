---
type: "Summary"
description: "Summary of the project Environmental Resistome at Pangenome Scale."
doc_type: "short"
full_text: "sources/amr_environmental_resistome__REPORT.md"
---
# Environmental Resistome at Pangenome Scale

This report asks how antimicrobial resistance (AMR) gene content varies with environment across bacterial species in the pangenome collection. Its central finding is that ecological niche is a strong predictor of AMR gene content across 14,723 bacterial species. Clinical and human gut species carry more AMR gene clusters, about 2.5× more than soil or aquatic species, and the excess is almost entirely accessory. Clinical species also have more accessory (acquired) AMR than soil species, and human gut species have the highest accessory share in the report's table. Mechanism composition also differs by environment, and the report states that the environment effect persists within phyla and families. The evidence comes from species-level statistics over 14,723 species. Effect sizes are modest, the data are confounded by sampling, and several explanations are interpretations, not tests. Some planned analyses were not executed. [src: amr_environmental_resistome]

## Key Findings

### Clinical and gut species carry more AMR diversity

Clinical species have a median of 5 AMR gene clusters, against 2 for soil, aquatic and host-associated species (Kruskal-Wallis H = 781.9, p = 9.4×10⁻¹⁶⁷, η² = 0.056). Human gut species are similar to clinical ones, with a median of 5. Of 15 pairwise environment comparisons, 13 are significant after false discovery rate (FDR) correction, and the largest effect is clinical versus aquatic (rank-biserial r = −0.49). The effect holds at 50%, 60%, 75% and 90% majority-vote classification thresholds (η² = 0.044–0.056). The report presents this as extending Gibson et al. (2015, ISME J), who studied ~6,000 genomes, to 14,723 species across 293K genomes, a 50× increase in scale. The report also says soil species average 2 AMR clusters, mostly core. [src: amr_environmental_resistome]

### Clinical species have more accessory AMR

Clinical species have 68% accessory (acquired) AMR versus 43% in soil species (Kruskal-Wallis H = 506.0, p = 4×10⁻¹⁰⁷, η² = 0.036). [src: amr_environmental_resistome] Mean core and accessory shares by environment:

| Environment | Core AMR | Accessory AMR | Claim |
|---|---|---|---|
| Soil | 57.1% | 42.9% | [src: amr_environmental_resistome] |
| Aquatic | 54.4% | 45.6% | [src: amr_environmental_resistome] |
| Host-associated | 49.7% | 50.3% | [src: amr_environmental_resistome] |
| Other environmental | 40.4% | 59.6% | [src: amr_environmental_resistome] |
| Clinical | 32.4% | 67.6% | [src: amr_environmental_resistome] |
| Human gut | 19.7% | 80.3% | [src: amr_environmental_resistome] |

The report reads this as confirming, at pangenome scale, the pattern Jiang et al. (2024) saw in river metagenomes: a chromosomally encoded, intrinsic core resistome and a mobile, acquired rare/accessory resistome. It also asserts that clinical and human gut species acquired their AMR overwhelmingly through horizontal gene transfer (HGT), while soil and aquatic species keep more ancient chromosomal resistance. [src: amr_environmental_resistome] These are interpretations of the core/accessory split.

### Mechanism composition differs by environment

The assembled resistome contains 26,220 enzymatic-inactivation, 22,223 metal-resistance, 11,067 target-modification and 5,224 efflux gene clusters. All four AMR mechanisms show significant environment-dependent composition (all q ~ 0 after Benjamini-Hochberg FDR). [src: amr_environmental_resistome] Kruskal-Wallis results by mechanism:

| Mechanism | H | p | η² | Claim |
|---|---|---|---|---|
| Metal resistance | 1498.4 | ~0 | 0.107 | [src: amr_environmental_resistome] |
| Target modification | 1394.9 | 1.7×10⁻²⁹⁹ | 0.100 | [src: amr_environmental_resistome] |
| Efflux | 768.0 | 9.8×10⁻¹⁶⁴ | 0.055 | [src: amr_environmental_resistome] |
| Enzymatic inactivation | 266.0 | 2.0×10⁻⁵⁵ | 0.019 | [src: amr_environmental_resistome] |

Metal resistance has the largest effect (η² = 0.107): it is 45% of aquatic AMR and 44% of soil AMR, but 6% of human gut AMR. Target modification is 44% of human gut AMR, 28% of clinical and 6% of aquatic (η² = 0.100). [src: amr_environmental_resistome] Fractions by environment:

| Mechanism | Clinical | Human gut | Host-assoc. | Soil | Aquatic | Other env. | η² | Claim |
|---|---|---|---|---|---|---|---|---|
| Efflux | 6.1% | 7.0% | 3.7% | 2.0% | 1.1% | 2.7% | 0.055 | [src: amr_environmental_resistome] |
| Enzymatic inactivation | 28.2% | 24.1% | 44.1% | 34.3% | 41.2% | 33.6% | 0.019 | [src: amr_environmental_resistome] |
| Metal resistance | 19.7% | 6.1% | 12.7% | 44.0% | 45.0% | 24.9% | 0.107 | [src: amr_environmental_resistome] |
| Target modification | 27.5% | 43.6% | 22.8% | 10.1% | 6.2% | 25.1% | 0.100 | [src: amr_environmental_resistome] |

The report concludes that different ecological niches select fundamentally different resistance strategies. It reads soil and aquatic metal resistance (44-45% of AMR) as reflecting natural heavy-metal exposure, and suggests the more often core status of these genes means ancient adaptation. It reads clinical and gut efflux (15-21%) and target modification (19-29%) as reflecting antibiotic selection pressure, and the more often accessory status of these genes as recent HGT-driven accumulation. It describes enzymatic inactivation, including beta-lactamases, as the most uniformly distributed mechanism, present in all environments but dominant in none. [src: amr_environmental_resistome]

The report links this to the amr_fitness_cost finding that mechanism predicts conservation, with metal resistance 44% accessory and efflux 13% core. It asserts that efflux is core because it serves host-associated organisms constitutively, while metal resistance is accessory because it varies with environmental metal exposure. [src: amr_environmental_resistome] Both are explanations, not measured results.

Two classification choices limit these fractions. The mechanism fractions exclude 18.7% of AMR clusters (15,550) that could not be classified from gene names or product annotations. Tetracycline-resistance genes are split: tet(A-E,K,L) count as efflux and tet(M,O,Q,W) ribosomal protection proteins count as target modification. [src: amr_environmental_resistome]

### Clinical exposure within species (proxy)

The report states that AMR accumulation varies within bacterial species depending on where strains are found. This analysis is a species-level proxy, not a true per-genome within-species comparison, which would need billion-row joins. The planned per-genome Fisher's exact test was replaced by the proxy because of the computational cost of billion-row joins. It tests whether species with mostly clinical-source genomes carry more AMR than species with mostly environmental-source genomes. Among 823 species with genomes in ≥2 environments (≥5 genomes each), clinical genome fraction predicts total AMR cluster count (Spearman rho = 0.465, p = 2.2×10⁻⁴⁵). The report calls this its strongest evidence that AMR accumulation tracks antibiotic exposure at the strain level. Clinical-dominated species have 4.4× more AMR clusters (mean 72.9 vs 16.4, Mann-Whitney U (MWU) p = 2×10⁻¹⁸). They also have a higher accessory AMR fraction in a grouped comparison (93.6% vs 81.7%, MWU p = 0.004). The continuous correlation of clinical fraction with percent accessory AMR is only borderline (rho = 0.065, p = 0.064), and not significant. [src: amr_environmental_resistome]

Case-study species:

| Species | Genomes | AMR clusters | Core | Accessory | Dominant environment | Claim |
|---|---|---|---|---|---|---|
| K. pneumoniae | 13,637 | 1,115 | 7 | 1,108 (99%) | Clinical (80%) | [src: amr_environmental_resistome] |
| S. aureus | 13,274 | 642 | 9 | 633 (99%) | Clinical (85%) | [src: amr_environmental_resistome] |
| S. enterica | 10,097 | 836 | 11 | 825 (99%) | Host-associated (31%) | [src: amr_environmental_resistome] |
| S. pneumoniae | 7,944 | 59 | 1 | 58 (98%) | Clinical (99.6%) | [src: amr_environmental_resistome] |
| M. tuberculosis | 6,673 | 44 | 4 | 40 (91%) | Clinical (98%) | [src: amr_environmental_resistome] |

The report interprets the nearly entirely accessory *Klebsiella pneumoniae* resistome as massive within-species AMR variation driven by HGT in clinical settings. [src: amr_environmental_resistome] See [[entities/klebsiella-pneumoniae]].

### The environment effect is not just phylogeny

Five of 6 major phyla (Pseudomonadota, Bacillota_A, Actinomycetota, Bacteroidota, Bacillota) show significant within-phylum environment effects on AMR. Chloroflexota is the only non-significant phylum. Bacteroidota has the largest within-phylum effect (η² = 0.130). At family level, 20 of 141 testable families (14%) show significant effects after FDR correction. The top families are Enterobacteriaceae (q = 3×10⁻²¹), Bacteroidaceae (q = 1.3×10⁻¹⁷), Lachnospiraceae (q = 2.5×10⁻¹²) and Pseudomonadaceae (q = 3.9×10⁻¹²). The report concludes that the environment–AMR relationship is not simply a proxy for phylogeny, since species in different environments differ in AMR profile even within one family. This conclusion is limited: environment and phylogeny remain deeply entangled, and some families, including many Enterobacteriaceae, are almost entirely clinical. The report regards the 14% of families with significant effects as its most convincing evidence, but most families span too few environments to test. [src: amr_environmental_resistome]

### AlphaEarth embeddings (supplementary)

Among 2,659 species with AMR data and AlphaEarth environmental embeddings, 52 of 64 embedding dimensions correlate significantly with AMR diversity (FDR < 0.05), with A34 the top dimension (rho = +0.24). A Mantel test finds that cosine distance of embeddings predicts Bray-Curtis distance of AMR mechanism fractions (r = 0.098, p = 0.001). Coupling is strongest in clinical species (r = 0.177), moderate in soil (r = 0.129) and weakest in aquatic (r = 0.061). The report says this analysis confirms the discrete findings but adds limited interpretability, because the dimensions are opaque and genome coverage is 28%. [src: amr_environmental_resistome] See [[entities/alphaearth-environmental-embeddings]].

## Relation to Prior Literature

The report places its results alongside six earlier studies.
- Gibson, Forsberg & Dantas (2015, PMID 25003965) found resistomes cluster by ecology in ~6,000 genomes. The report replicates this at 50× scale and says efflux and metal resistance are the most environment-discriminating mechanisms. [src: amr_environmental_resistome]
- Forsberg et al. (2014, PMID 24847883) showed soil resistomes are structured by phylogeny with rare mobility elements. The report says its predominantly core soil AMR and accessory clinical AMR align with this, as chromosomal natural resistance versus mobile clinical resistance. [src: amr_environmental_resistome]
- Jiang et al. (2024, PMID 38039820) found a chromosomal core resistome and a plasmid-associated rare resistome in river metagenomes. The report confirms core=intrinsic/accessory=acquired across 14,723 species and shows it varies by environment (clinical 68% accessory vs soil 43%). [src: amr_environmental_resistome]
- Surette & Wright (2017, PMID 28657887) established the environment as the largest resistance reservoir. The report reads fewer but more intrinsic soil AMR genes as an ancient baseline resistome, with clinical enrichment above it reflecting anthropogenic antibiotic selection. [src: amr_environmental_resistome]
- Van Goethem et al. (2018, PMID 29471872) found resistance genes in pristine Antarctic soils. The report calls its soil average of 2 mostly core AMR clusters consistent with a baseline ancestral resistome maintained without antibiotic exposure. [src: amr_environmental_resistome]
- Forsberg et al. (2012, PMID 22936781) found soil resistance genes with perfect nucleotide identity to clinical pathogen genes. The report's pangenome framework could identify such shared clusters, but it did not test nucleotide identity. [src: amr_environmental_resistome]

## Data and Methods

The dataset has 82,908 AMR gene clusters across 14,723 of 27,700 total species. Of the genomes, 280,337 have ncbi_env data, and 93.5% are classified per genome. Majority-vote species-level environment assignment covers 95% of species (13,981). In data assembly, 884 species qualify for within-species analysis (≥5 genomes in ≥2 environments). The within-species analysis table reports 823 qualifying species. [src: amr_environmental_resistome]

The data come from the KBase Data Lakehouse collection kbase_ke_pangenome, using its bakta_amr, gene_cluster, pangenome, ncbi_env, genome, gtdb_taxonomy_r214v1 and alphaearth_embeddings_all_years tables. These supply AMR gene clusters, species structure, environment metadata, phylogeny and continuous environment embeddings. [src: amr_environmental_resistome] See [[entities/kbase-ke-pangenome]].

The report generated these output tables:

| File | Rows | Content | Claim |
|---|---|---|---|
| data/species_amr_profiles.csv | 14,723 | Species-level AMR summary, environment and taxonomy | [src: amr_environmental_resistome] |
| data/species_environment.csv | 26,715 | Species majority-vote environment classification | [src: amr_environmental_resistome] |
| data/genome_environment.csv | 280,337 | Per-genome environment classification from ncbi_env | [src: amr_environmental_resistome] |
| data/pairwise_environment_comparisons.csv | 15 | Pairwise MWU tests between environments | [src: amr_environmental_resistome] |
| data/mechanism_by_environment.csv | 4 | KW test results per mechanism | [src: amr_environmental_resistome] |
| data/stratified_phylum_results.csv | 6 | Within-phylum environment tests | [src: amr_environmental_resistome] |
| data/family_level_environment_test.csv | 141 | Within-family environment tests | [src: amr_environmental_resistome] |
| data/within_species_amr_environment.csv | 823 | Within-species clinical fraction versus AMR | [src: amr_environmental_resistome] |
| data/alphaearth_amr_correlations.csv | 64 | Per-dimension embedding-AMR correlations | [src: amr_environmental_resistome] |

The analysis ran in four notebooks. The first covers Spark extraction, environment classification, mechanism classification and validation. The second covers H1-H3: species-level AMR versus environment, phylogenetic control and sensitivity analysis. The third covers H4: within-species AMR variation by clinical fraction, with case studies. The fourth is supplementary and gives continuous embedding-AMR correlations and a Mantel test. [src: amr_environmental_resistome]

## Caveats and Open Work

- The clinical-exposure result is a species-level proxy, and the percent-accessory trend is borderline. [src: amr_environmental_resistome]
- PCoA (principal coordinates analysis) ordination, PERMANOVA (permutational multivariate analysis of variance), environment-specific gene identification, MAG (metagenome assembled genomes) or isolate assessment, and archaea-specific analysis were planned in RESEARCH_PLAN v2 but not executed. [src: amr_environmental_resistome]
- Mechanism fractions leave out 18.7% of AMR clusters (15,550); this could bias results if unclassified genes are non-randomly distributed across environments. [src: amr_environmental_resistome]
- The AlphaEarth analysis covers 28% of genomes and has opaque dimensions. [src: amr_environmental_resistome]
- The HGT, selection-pressure and efflux/metal explanations are the report's interpretations. [src: amr_environmental_resistome]
- NCBI overrepresents clinical isolates and undersamples soil and aquatic species, so the finding that clinical species carry more AMR partly reflects that clinical species get sequenced because they have AMR. [src: amr_environmental_resistome]
- Majority-vote classification collapses within-species variation, so a "clinical" species may include environmental strains; the 60-90% threshold sensitivity analysis mitigates this. [src: amr_environmental_resistome]
- AMRFinderPlus focuses on known resistance genes and may underestimate novel resistance in environmental bacteria, biasing results toward more AMR in clinical species. [src: amr_environmental_resistome]
- The 95% prevalence threshold for core depends on species genome count, so core/accessory labels are imprecise for species with few genomes. [src: amr_environmental_resistome]
- The report observes correlation, not causation: clinical species may carry more AMR because of antibiotic exposure, or may be clinical because virulence-resistance co-selection gives them more AMR. [src: amr_environmental_resistome]
- All tests are highly significant (p ~ 0), but effect sizes are modest (η² = 0.02–0.13). Environment explains 2-13% of variance in AMR composition, and phylogeny likely explains much more. [src: amr_environmental_resistome]
- Environment and phylogeny stay entangled despite family-level control, and most families span too few environments to test. [src: amr_environmental_resistome]
- The report did not test nucleotide identity between soil and clinical resistance genes. [src: amr_environmental_resistome]

### Proposed next analyses

- Identify AMR gene clusters present in both soil and clinical species as candidates for recent cross-niche HGT (cf. Forsberg et al. 2012). [src: amr_environmental_resistome]
- For species sampled across decades, such as S. aureus and K. pneumoniae, test whether the accessory AMR fraction has increased over time. [src: amr_environmental_resistome]
- Combine the environment-AMR profiles with amr_fitness_cost to test whether clinically enriched AMR genes are costlier (recently acquired) or cheaper (under strong selection). [src: amr_environmental_resistome]
- Use nmdc_arkin metagenome taxonomic profiles to infer community AMR load from species AMR profiles, validating the species-level findings in environmental communities. [src: amr_environmental_resistome]
- When genomad_mobile_elements becomes available in the KBase Data Lakehouse, test whether accessory AMR clusters in clinical species associate with plasmids, transposons or integrative elements. [src: amr_environmental_resistome]

## Slots Into

- [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance]]: clinical and gut species have a median of 5 AMR clusters versus 2 elsewhere. [src: amr_environmental_resistome]
- [[concepts/environment-dependent-resistance-mechanism-composition]]: all four mechanisms vary by environment, with metal resistance largest (η² = 0.107). [src: amr_environmental_resistome]
- [[concepts/phylogenetic-confounding-of-environment-amr-associations]]: effects persist within 5 of 6 phyla and 20 of 141 families. [src: amr_environmental_resistome]
- [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]]: clinical species are 68% accessory AMR versus 43% in soil. [src: amr_environmental_resistome]
- [[concepts/within-species-variation-of-antimicrobial-resistance-gene-content]]: *K. pneumoniae* has 7 core of 1,115 AMR clusters. [src: amr_environmental_resistome]
- [[concepts/sampling-bias-and-metadata-sparsity-in-amr-resistome-surveys]]: NCBI overrepresentation of clinical isolates partly confounds the clinical AMR excess. [src: amr_environmental_resistome]
