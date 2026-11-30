---
type: "Summary"
description: "Summary of the project Pan-Bacterial AMR Gene Landscape."
doc_type: "short"
full_text: "sources/amr_pangenome_atlas__REPORT.md"
---
# Pan-Bacterial AMR Gene Landscape

This report asks where antimicrobial resistance (AMR) genes sit in bacterial pangenomes and which taxa and environments carry them. Its main answer is that AMR genes are less conserved than the average gene (30.3% core vs 46.8% baseline) and concentrate in clinical Enterobacteriaceae and Staphylococcaceae. Evidence comes from one atlas of AMRFinderPlus hits, with tests at the gene, species and phylum level. The report claims its 14,723-species analysis shows the OR=0.49 depletion of AMR from the core genome is a universal bacterial pattern, not one specific to individual pathogens. [src: amr_pangenome_atlas] The report states several caveats, placed next to the results they limit. See [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]] for the wider topic.

## Key Findings

### AMR genes are mostly accessory, with mechanism-specific exceptions

AMR genes are less conserved than the pangenome average, and the depletion holds across species. Only 30.3% are core versus 46.8% baseline (OR=0.49, chi-squared=23,117, p≈0). The auxiliary genome is 2.2x enriched for AMR genes (33.6% vs 15.3%). In a paired test of 4,252 species with ≥5 AMR clusters each, 63.7% showed AMR less core than their species baseline (Wilcoxon p=1.1e-130, mean difference -0.102). [src: amr_pangenome_atlas]

Conservation differs by mechanism. Beta-lactamases are 54.9% core (p=7.7e-74 for enrichment vs baseline), which the report describes as intrinsic resistance in the chromosomal backbone. Regulatory genes are only 6.5% core. The known mobile elements blaTEM, tet(C) and ant(2'')-Ia are 0% core, being fully accessory/singleton. Efflux pumps split: intrinsic pumps such as emhABC are >95% core, while acquired efflux genes are accessory. [src: amr_pangenome_atlas]

The report interprets intrinsic resistance genes (ampC beta-lactamases, emhABC efflux systems, rox rifampin monooxygenases) as core residents, vertically inherited and present in >95% of genomes within a species. It states that they impose negligible fitness costs and represent the species' baseline defensive repertoire. It characterizes acquired resistance genes (blaTEM, tet cassettes, ant(2'')-Ia) as fully accessory, often 0% core, appearing as singletons or in a minority of genomes. It describes these as horizontally transferred elements spreading under antibiotic selection pressure. The report says the accessory enrichment agrees with pangenome studies of Neisseria gonorrhoeae, Salmonella and Corynebacterium striatum, and claims to confirm a universal pattern across 27K species. It also claims novelty in demonstrating the mechanism-specific intrinsic–acquired dichotomy at pan-bacterial scale. [src: amr_pangenome_atlas]

### Catalogue and mechanism census

The bakta_amr table holds 83,008 AMRFinderPlus hits on cluster representatives. They cover 82,908 distinct clusters across 14,723 species, which is 53.2% of the 27,690 pangenome species. The report claims to be the first to quantify AMR conservation across 14,723 species simultaneously using uniform Bakta + AMRFinderPlus annotation. Hit detection methods were HMM (51.5%), BLASTP (22.7%), EXACTP (13.0%), PARTIALP (9.7%) and ALLELEP (3.0%). The hits span 1,939 distinct AMR gene families and 2,079 AMR products. The top families include bla (beta-lactamases, 6,115 hits), merA (mercury reductase, 4,506), arsD (arsenic metallochaperone, 2,611), merP (mercury binding protein, 2,222) and vanR (vancomycin response regulator, 1,929). [src: amr_pangenome_atlas]

Heavy-metal resistance genes in the mer and ars families are prominent, which the report attributes to the NCBI Reference Gene Catalog's broad AMR definition including stress response genes. Mercury genes (merA, merP, merC, merE, merF, merR, merD, merB, merT) account for ~15,000 hits, or 18% of all AMR annotations. Arsenic genes (arsD, arsN1, arsN2, arsC) add ~6,000. The report also says heavy metal and antibiotic resistance are genomically intertwined, often co-located on mobile elements, as reflected in the COG P enrichment. Because of this scope, the 83K hits are not all antibiotic resistance. [src: amr_pangenome_atlas]

The mechanism census gives hits, share of hits and percent core:

| Mechanism | Hits | Share | Core | Claim |
|---|---|---|---|---|
| Other/Unclassified | 18,448 | 22.2% | 24.0% | [src: amr_pangenome_atlas] |
| Enzymatic inactivation | 15,755 | 19.0% | 28.2% | [src: amr_pangenome_atlas] |
| Efflux | 14,338 | 17.3% | 30.9% | [src: amr_pangenome_atlas] |
| Beta-lactamase | 12,824 | 15.4% | 54.9% | [src: amr_pangenome_atlas] |
| Target modification | 6,955 | 8.4% | 19.6% | [src: amr_pangenome_atlas] |
| Oxidoreductase | 6,852 | 8.3% | 15.4% | [src: amr_pangenome_atlas] |
| Cell wall modification | 4,964 | 6.0% | 45.2% | [src: amr_pangenome_atlas] |
| Regulatory | 2,848 | 3.4% | 6.5% | [src: amr_pangenome_atlas] |

Mechanisms come from keyword matching against AMRFinderPlus product descriptions, not from the CARD Antibiotic Resistance Ontology (ARO). The 22.2% Other/Unclassified category holds products that match no keyword set, such as ribosomal protection proteins with non-standard names and novel mechanisms. The report proposes mapping `bakta_db_xrefs` cross-references to CARD ARO terms to classify these systematically. It notes the same limit as a caveat: the keyword approach leaves 22% as Other/Unclassified, and CARD ontology would improve this. It proposes replacing keyword-based classification with systematic CARD ARO mapping to reduce that 22% Other/Unclassified category. [src: amr_pangenome_atlas]

### Annotation depth

93.0% of AMR clusters have both Bakta product annotations and eggNOG hits (2 annotation sources), and the remaining 7.0% have Bakta annotations only. Zero AMR clusters have Pfam domain hits in bakta_pfam_domains; the report suggests AMRFinderPlus and Pfam HMM scans target non-overlapping sequence space for these families. Sparsely annotated (1-source) AMR clusters are enriched for singletons (55.4% vs 34.6%). The report cautions that some singleton AMR clusters may be annotation artifacts rather than true species-specific resistance genes. [src: amr_pangenome_atlas]

### Taxonomic hotspots

Klebsiella leads genera with 206 AMR clusters per species, followed by Salmonella (198), Citrobacter (134) and Enterobacter (93). Gammaproteobacteria contain 45% of all AMR clusters (37,752/83,008). The top hotspot families are Enterobacteriaceae (37.5 AMR/species) and Staphylococcaceae (37.3 AMR/species), both dominated by clinical pathogens. [src: amr_pangenome_atlas]

Phylum-level summaries, as species with AMR, total AMR, mean AMR per species and percent of species with AMR:

| Phylum | Species with AMR | Total AMR | Mean AMR/sp | % species with AMR | Claim |
|---|---|---|---|---|---|
| Pseudomonadota | 4,992 | 42,904 | 8.6 | 67.0% | [src: amr_pangenome_atlas] |
| Bacillota | 1,401 | 12,614 | 9.0 | 65.3% | [src: amr_pangenome_atlas] |
| Actinomycetota | 2,036 | 9,027 | 4.4 | 64.2% | [src: amr_pangenome_atlas] |
| Bacillota_A | 2,254 | 8,776 | 3.9 | 57.5% | [src: amr_pangenome_atlas] |
| Bacteroidota | 1,835 | 5,458 | 3.0 | 50.6% | [src: amr_pangenome_atlas] |

### Pangenome openness

Openness correlates positively with AMR count within 8/10 tested phyla. The strongest are Bacillota (rho=0.219, p=1.0e-16) and Bacillota_C (rho=0.374, p=3.1e-5). The overall correlation is near zero (rho=0.006), which the report interprets as phylogeny dominating the signal. The report says the per-gene and per-phylum tests are exploratory and hypothesis-generating. [src: amr_pangenome_atlas]

## Functional categories (COG, clusters of orthologous groups)

This analysis used 77K AMR clusters with eggNOG annotations against an 86M baseline. COG V (Defense mechanisms) is 7.05x enriched (14.9% vs 2.1%), which the report takes as confirming that AMR annotations target bona fide defense systems. COG P (Inorganic ion transport) is 1.93x enriched (10.7% vs 5.6%), reflecting the mercury merA, merP, merC and arsenic arsD, arsC families. COG J (Translation) is 1.50x enriched, consistent with ribosomal protection proteins erm and helR. Replication (L: 0.12x), lipid metabolism (I: 0.10x) and cell motility (N: 0.08x) are strongly depleted. [src: amr_pangenome_atlas]

## Environment and clinical context

The report concludes that clinical species carry 2.7x more AMR, and that it is more acquired. Species classified as Human/Clinical carry 10.6 AMR clusters per species (n=2,248). Soil/Terrestrial species carry 4.6 (n=2,469), Aquatic 3.9 (n=1,827) and Animal 3.0 (n=959). The difference is significant (Kruskal-Wallis H=440, p=7.0e-93). [src: amr_pangenome_atlas]

Clinical AMR is less core (30.8%) than soil AMR (58.1%) or plant AMR (63.1%). The report reads this as clinical selection for acquired/mobile resistance and mostly intrinsic environmental AMR. It interprets the 2.7x density and lower core fraction as an ecological gradient: antibiotic-exposed environments such as hospitals and animal husbandry select for acquired resistance, while environmental species keep mainly intrinsic defenses. It says the comparison extends Hua et al. (2020) to 7,838 species with text-classified isolation sources, and it claims novelty in showing clinical AMR is more acquired and less core. [src: amr_pangenome_atlas]

Caveats: of the 14,723 AMR-carrying species, 7,838 (53.2%) received a non-"Other/Unknown" classification, and the Kruskal-Wallis test used only these across 6 categories. The Other/Unknown bin holds 46.8% of species, reflecting sparse, inconsistent free-text isolation_source metadata in NCBI BioSample. Genome databases also over-represent clinical pathogens, inflating AMR counts for human-associated species. [src: amr_pangenome_atlas]

An AlphaEarth embedding analysis of 2,684 species with ≥3 genomes and embeddings found that environmental diversity strongly predicts AMR count (Spearman rho=0.466, p=1.6e-144). Species from more diverse environments have less-core AMR genes (rho=-0.173, p=1.8e-19). The report suggests the hypothesis that niche breadth enables resistance accumulation through more horizontal-transfer opportunities, and says this aligns with the environmental reservoir hypothesis. It claims novelty in linking AlphaEarth environmental diversity to AMR accumulation. Only 28% of genomes have AlphaEarth embeddings, biased toward genomes with geographic metadata. [src: amr_pangenome_atlas]

## Laboratory fitness cost

A DIAMOND-based Fitness Browser (FB)–pangenome link table (177,863 links at 100% sequence identity) identified 178 AMR genes across 37 FB organisms, yielding 29,386 fitness measurements. Surprisingly, AMR genes show slightly less fitness cost than the non-AMR baseline (median fitness -0.007 vs -0.012, Mann-Whitney p=3.7e-6). Beta-lactamases are nearly neutral (median -0.001), and singleton AMR genes are costliest (median -0.019). The report suggests that AMR genes in these predominantly environmental organisms are well-integrated intrinsic resistance genes, not recently acquired mobile elements. [src: amr_pangenome_atlas]

The report reads this as an exception to its prior core_gene_tradeoffs finding that core genes are more burdensome overall: core AMR genes appear less costly than non-AMR core genes. [src: amr_pangenome_atlas]

Three caveats limit this. The 100% identity threshold avoids paralog confusion but may undercount fitness effects of closely related variants, such as alleles differing by one synonymous substitution. FB organisms are mostly environmental isolates where intrinsic resistance predominates, so the cost of recently acquired mobile resistance in clinical pathogens may differ substantially. Only 37/48 FB organisms had AMR genes, so the analysis does not capture that cost. [src: amr_pangenome_atlas]

## Data and Methods

The report draws on two KBase Data Lakehouse collections. kbase_ke_pangenome supplies AMR annotations, conservation flags, functional context, taxonomy and environment (tables include bakta_amr, gene_cluster, bakta_annotations, eggnog_mapper_annotations, bakta_pfam_domains, gtdb_taxonomy_r214v1, ncbi_env and alphaearth_embeddings_all_years). kescience_fitnessbrowser supplies AMR fitness effects. [src: amr_pangenome_atlas]

Output tables include amr_census.csv (83,008 rows), amr_species_summary.csv (14,723 rows), amr_conservation_by_gene.csv (1,939 rows), amr_conservation_by_species.csv (14,723 rows), amr_cog_enrichment.csv (21 rows), amr_by_environment.csv (7,838 rows), amr_phylum_summary.csv (94 rows), amr_by_family.csv (1,209 rows), amr_by_genus.csv (4,257 rows) and amr_fitness.csv (29,386 measurements for 162 AMR genes in 36 FB organisms). [src: amr_pangenome_atlas]

## Caveats and Open Work

The six hypotheses involve many tests. The report applied no Bonferroni or false discovery rate (FDR) correction, arguing primary p-values were extreme (many < 1e-100) and correction would not change any conclusion. [src: amr_pangenome_atlas]

The report proposes these next analyses:

- NMDC/MGnify integration, to test whether accessory AMR genes seen in isolate genomes are also prevalent in environmental community DNA. [src: amr_pangenome_atlas]
- Phylogenetic tree distances to estimate AMR gene gain/loss rates and ask whether acquired genes are gained faster than lost. [src: amr_pangenome_atlas]
- Co-localization analysis, to test whether AMR genes cluster in genomic islands or co-localize with mobile element markers such as IS elements and integrons. [src: amr_pangenome_atlas]
- CARD ARO mapping to replace keyword-based mechanism classification (see the mechanism census above). [src: amr_pangenome_atlas]
- Cross-referencing AMR proteins with AlphaFold/PDB structures to identify novel resistance folds. [src: amr_pangenome_atlas]
- An expanded fitness analysis using the full FB-pangenome link table to test AMR fitness costs under antibiotic stress rather than only standard lab media, which would address the lab-media limit on the fitness result above. [src: amr_pangenome_atlas]

The notebook list covers the census, conservation, phylogeny, functional context, environment, fitness cross-reference and synthesis steps. [src: amr_pangenome_atlas]
